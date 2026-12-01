#!/usr/bin/env python3
"""check_public: keep what should stay private out of the public repo.

What it scans
  - The text of every tracked file, and every tracked file and folder name.
    If the folder is not a git repo, or with --all-files, every file on disk
    instead (the .git folder excepted).
  - With --commits RANGE (repeatable): each commit's message, its author and
    committer (name and email), every line it adds, and the names of the files
    it adds or renames. RANGE is anything `git log` takes, such as
    "origin/main..HEAD" or "<sha> --not --remotes=origin". A leak that one
    commit adds and a later commit deletes is still in history, so checking
    the tip alone is not enough.

Two rule sets
  - Public rules (PUBLIC_RULES below) cover shapes that never belong here and
    that name no one: home-folder and drive paths, private-network addresses,
    chat links and session ids, and memory-file names.
  - A private rule list names the specific people, projects and machines. A
    list of what must not be published would publish it, so it lives outside
    the public tree. Lookup order: the file $CHECK_PUBLIC_PRIVATE names; then
    .git/info/check_public.private.json in the repo this script lives in
    (git never pushes .git/info). If neither is there the check stops with
    exit 2 rather than pass on half its rules. --public-only runs the public
    rules alone and says so.
  - A copy at the old place, check_public.private.json next to this script,
    is never used: the check warns that it must not be there. Among the files
    a scan covers (tracked, or everything on disk with --all-files), a file of
    that name, or the loaded list itself under any name, is a hit (G00) that
    no allow-list entry can cover.

Allow-list (tools/check_public.allow in the scanned tree, or --allow FILE)
  Each line is one deliberate exception:  LOCATION:LINE[:RULE]  reason
  LOCATION:LINE is exactly what a hit prints; line 0 means a file or folder
  name. An entry for path:line also covers that line in commit diffs. Pin the
  RULE id so the entry can't hide a different leak on the same line. Every
  entry needs a reason. Entries that match nothing are reported as stale.

Exit status: 0 clean; 1 hits; 2 could not run (bad arguments, missing or
malformed private list, git error, malformed allow-list).
"""
import argparse
import bisect
import codecs
import json
import os
import re
import shlex
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PRIVATE_NAME = "check_public.private.json"
CONTEXT = 80          # most characters of context printed per hit
SNIFF = 8192          # bytes read to decide whether a file is binary


def _j(*parts):
    """Join probe text at runtime, so this file never holds a probe whole and never trips its own rules."""
    return "".join(parts)


# Each rule: id, label, scope (text | name | both), re; optional near + window
# (re counts only within `window` characters of a match for near); probe (text
# that must trip the rule) and ok (text that must not). The test suite runs
# every probe and every ok.
PUBLIC_RULES = [
    {"id": "G01", "label": "chat link", "scope": "text",
     "re": r"claude\.ai\b", "probe": _j("artifact on claude", ".ai, id x"), "ok": ["claude dot ai", _j("claude", ".aim")]},
    {"id": "G02", "label": "session id", "scope": "both",
     "re": r"session_0[1][A-Za-z0-9]", "probe": _j("session_0", "1AbCdEf"), "ok": ["session_02x", "session 01"]},
    {"id": "G03", "label": "private-network address", "scope": "text",
     "re": r"(?<![\d.])100\.\d{1,3}\.\d{1,3}\.\d{1,3}(?!\d)", "probe": _j("10", "0.64.1.2"),
     "ok": [_j("110", "0.5.6.7"), "v100.2"]},
    {"id": "G04", "label": "home-folder path", "scope": "text",
     "re": r"/hom[e]/", "probe": _j("/ho", "me/x"), "ok": ["homepage/x"]},
    {"id": "G05", "label": "drive path", "scope": "text",
     "re": r"\b[A-Z]:[\\/](?=[A-Za-z0-9_.$])", "probe": _j("C", ":\\AI\\x"),
     "ok": ["Note: see", "ratio 3:1", "https://example.org"]},
    {"id": "G06", "label": "home-relative path", "scope": "text",
     "re": r"~[/][A-Za-z0-9_.\-]", "probe": _j("~", "/.config"), "ok": ["about ~5%", "~ /x"]},
    {"id": "G07", "label": "mount or user-folder path", "scope": "text",
     "re": r"/mnt/[a-z]/|/Users/[A-Za-z]", "probe": _j("/mn", "t/c/x"), "ok": ["/mnt/data", "/users/x"]},
    {"id": "G08", "label": "memory-file name", "scope": "both",
     "re": r"(?<![A-Za-z0-9])(?:project|feedback|reference)_[a-z0-9_]+\.md\b",
     "probe": _j("project", "_notes.md"), "ok": ["project notes.md", "projects.md"]},
]
TRACKED_PRIVATE = {"id": "G00", "label": "private rule list in the tree"}


class Stop(Exception):
    """Cannot run: exit 2."""


def compile_rules(raw, origin):
    rules, seen = [], set()
    for i, r in enumerate(raw):
        if not isinstance(r, dict):
            raise Stop(f"{origin}: rule #{i + 1} is not an object")
        rid = r.get("id")
        if not isinstance(rid, str) or not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", rid) or rid in seen:
            raise Stop(f"{origin}: rule #{i + 1} needs a unique id of letters, digits and _")
        seen.add(rid)
        if r.get("scope") not in ("text", "name", "both"):
            raise Stop(f"{origin}: rule {rid}: scope must be text, name or both")
        if not isinstance(r.get("probe"), str) or not r["probe"]:
            raise Stop(f"{origin}: rule {rid}: needs a probe (text that must trip it)")
        try:
            pat = re.compile(r["re"])
            near = re.compile(r["near"]) if r.get("near") else None
        except (re.error, TypeError, KeyError) as e:
            raise Stop(f"{origin}: rule {rid}: bad pattern ({e})")
        window = r.get("window", 0)
        if near is not None and (not isinstance(window, int) or window <= 0):
            raise Stop(f"{origin}: rule {rid}: a near rule needs a positive integer window")
        rules.append({"id": rid, "label": str(r.get("label", rid))[:40], "scope": r["scope"],
                      "re": pat, "near": near, "window": window})
    return rules


OLD_PRIVATE = os.path.join(HERE, PRIVATE_NAME)   # never used; only warned about


def find_private():
    """Return (path, where) of the private rule list, or (None, reason).

    1. $CHECK_PUBLIC_PRIVATE. If it is set but names no file, that is the
       answer (no fall-through), so a mistyped path fails loudly.
    2. .git/info/check_public.private.json in the repo this script lives in.
    The old place next to this script is never returned: see stray_private().
    """
    env = os.environ.get("CHECK_PUBLIC_PRIVATE")
    if env:
        return (env, "$CHECK_PUBLIC_PRIVATE") if os.path.isfile(env) else (None, "$CHECK_PUBLIC_PRIVATE names no file")
    try:
        p = subprocess.run(["git", "-C", HERE, "rev-parse", "--git-path", "info/" + PRIVATE_NAME],
                           capture_output=True, text=True, timeout=30)
        if p.returncode == 0 and p.stdout.strip():
            cand = os.path.join(HERE, p.stdout.strip())
            if os.path.isfile(cand):
                return cand, ".git/info/" + PRIVATE_NAME
    except (OSError, subprocess.SubprocessError):
        pass
    return None, "not found"


def stray_private():
    """A warning if a copy of the private list sits at the old place next to this script, else None."""
    if os.path.lexists(OLD_PRIVATE):
        return ("tools/" + PRIVATE_NAME + " must not be in the public tree. It was NOT used. Move it out:"
                " point CHECK_PUBLIC_PRIVATE at it, or keep it in .git/info/" + PRIVATE_NAME + ".")
    return None


def is_private_list(full, priv_path):
    """True if full is the loaded private list (same file, by any name or link)."""
    try:
        return bool(priv_path) and os.path.isfile(full) and os.path.samefile(full, priv_path)
    except OSError:
        return False


def load_private(path):
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError) as e:
        raise Stop(f"private rule list unreadable ({type(e).__name__})")
    raw = data.get("rules") if isinstance(data, dict) else None
    if not isinstance(raw, list) or not raw:
        raise Stop("private rule list has no rules")
    return compile_rules(raw, "private rule list")


def printable(s):
    return "".join(ch if ch.isprintable() else " " for ch in s)


def clip(line, start, end):
    """At most CONTEXT characters of the line, centred on the match."""
    s = printable(line)
    if len(s) > CONTEXT:
        lo = max(0, min((start + end) // 2 - CONTEXT // 2, len(s) - CONTEXT))
        s = s[lo:lo + CONTEXT]
    return s.strip()


def scan_text(text, rules, first_line=1):
    """Yield (line_no, context, rule) for every rule hit in text, once per line per rule."""
    nls = [m.start() for m in re.finditer("\n", text)]
    seen = set()
    for r in rules:
        if r["near"] is not None:
            partners = [m.start() for m in r["near"].finditer(text)]
            if not partners:
                continue
        for m in r["re"].finditer(text):
            if r["near"] is not None:
                i = bisect.bisect_left(partners, m.start() - r["window"])
                if i >= len(partners) or partners[i] > m.end() + r["window"]:
                    continue
            k = bisect.bisect_left(nls, m.start())
            if (k, r["id"]) in seen:
                continue
            seen.add((k, r["id"]))
            ls = nls[k - 1] + 1 if k else 0
            le = nls[k] if k < len(nls) else len(text)
            yield k + first_line, clip(text[ls:le], m.start() - ls, m.end() - ls), r


def read_text(full):
    """Text of a file, or None if binary. Symlinks are read as their target string."""
    if os.path.islink(full):
        return os.readlink(full)
    with open(full, "rb") as f:
        data = f.read()
    if b"\0" in data[:SNIFF]:
        return None
    return data.decode("utf-8", "replace")


def list_tracked(root):
    p = subprocess.run(["git", "-C", root, "ls-files", "-z"], capture_output=True, timeout=120)
    if p.returncode != 0:
        raise Stop("git ls-files failed: " + printable(p.stderr.decode("utf-8", "replace"))[:CONTEXT])
    return [x for x in p.stdout.decode("utf-8", "replace").split("\0") if x]


def list_all(root):
    """(files, folders) on disk under root, relative, the .git folder excepted. Nothing else is skipped."""
    files, dirs = [], []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d != ".git")
        for d in dirnames:
            dirs.append(os.path.relpath(os.path.join(dirpath, d), root).replace(os.sep, "/"))
        for fn in sorted(filenames):
            files.append(os.path.relpath(os.path.join(dirpath, fn), root).replace(os.sep, "/"))
    return files, dirs


def name_hits(paths, rules, prefix=""):
    """Check each file and folder name once (by its last component), reported at line 0."""
    out, done = [], set()
    for path in paths:
        parts = path.split("/")
        for n in range(1, len(parts) + 1):
            sub = "/".join(parts[:n])
            if sub in done:
                continue
            done.add(sub)
            for _, ctx, r in scan_text(parts[n - 1], rules):
                out.append((prefix + sub, 0, r, clip(sub, 0, len(sub)), sub + ":0"))
            if parts[n - 1] == PRIVATE_NAME:
                out.append((prefix + sub, 0, TRACKED_PRIVATE, sub, sub + ":0"))
    return out


SAFE_RANGE_OPT = re.compile(r"--not|--all|--(?:remotes|branches|tags)(?:=\S+)?")


def range_args(spec):
    try:
        toks = shlex.split(spec)
    except ValueError as e:
        raise Stop(f"bad --commits range ({e})")
    for t in toks:
        if t.startswith("-") and not SAFE_RANGE_OPT.fullmatch(t):
            raise Stop(f"--commits: option {t[:30]!r} not allowed in a range")
    if not toks:
        raise Stop("--commits: empty range")
    return toks


def unquote(p):
    if len(p) >= 2 and p[0] == p[-1] == '"':
        return codecs.escape_decode(p[1:-1].encode("utf-8"))[0].decode("utf-8", "replace")
    return p


def scan_commits(root, spec, text_rules, name_rules, seen):
    """Hits in the messages, author and committer, added lines and new file names of every commit in the range."""
    # Fields: sha, identity (line 1 author, line 2 committer, as stored, no
    # mailmap), message. Author and committer are public on any git host.
    cmd = ["git", "-C", root, "-c", "core.quotePath=false", "-c", "log.showRoot=true",
           "log", "--no-color", "--no-ext-diff", "--no-textconv", "--no-show-signature",
           "--src-prefix=a/", "--dst-prefix=b/", "-M", "--raw", "-p", "--unified=0",
           "--diff-merges=first-parent",
           "--format=%x00%x01%H%x00%x03author %an <%ae>%ncommitter %cn <%ce>%x00%x03%B%x00%x02"
           ] + range_args(spec) + ["--"]
    p = subprocess.run(cmd, capture_output=True, timeout=600)
    if p.returncode != 0:
        raise Stop("git log failed: " + printable(p.stderr.decode("utf-8", "replace"))[:CONTEXT])
    hits, count = [], 0
    for chunk in p.stdout.decode("utf-8", "replace").split("\0\x01")[1:]:
        head, _, body = chunk.partition("\0\x02")
        fields = head.split("\0\x03", 2)
        if len(fields) != 3:
            raise Stop("git log output not understood")
        sha, ident, msg = fields
        if sha in seen:
            continue
        seen.add(sha)
        count += 1
        tag = "commit/" + sha[:12] + "/"
        for ln, ctx, r in scan_text(ident, text_rules):
            hits.append((tag + "IDENTITY", ln, r, ctx, None))
        for ln, ctx, r in scan_text(msg, text_rules):
            hits.append((tag + "MESSAGE", ln, r, ctx, None))
        new_names, cur, newno, in_hunk = [], None, 0, False
        for line in body.split("\n"):
            if line.startswith("diff --git "):
                cur, in_hunk = None, False
            elif not in_hunk and line.startswith(":") and "\t" in line:
                meta, *paths = line.split("\t")
                if paths and not meta.split()[-1].startswith("D"):
                    new_names.append(unquote(paths[-1]))
            elif not in_hunk and line.startswith("+++ "):
                name = unquote(line[4:].rstrip("\t"))
                cur = name[2:] if name.startswith("b/") else None
                if cur is not None and cur.rsplit("/", 1)[-1] == PRIVATE_NAME:
                    cur = None   # its name is already a G00 hit; don't print its patterns
            elif line.startswith("@@"):
                m = re.match(r"@@ -\d+(?:,\d+)? \+(\d+)", line)
                newno, in_hunk = (int(m.group(1)) if m else 0), True
            elif in_hunk and cur is not None and line.startswith("+"):
                for _, ctx, r in scan_text(line[1:], text_rules):
                    hits.append((tag + cur, newno, r, ctx, f"{cur}:{newno}"))
                newno += 1
            elif in_hunk and line.startswith(" "):
                newno += 1
        hits.extend(name_hits(new_names, name_rules, prefix=tag))
    return hits, count


ALLOW_LINE = re.compile(r"^(?P<loc>.+?):(?P<line>\d+)(?::(?P<rule>[A-Za-z][A-Za-z0-9_]*))?(?:\s+(?P<reason>.*))?$")


def load_allow(path):
    entries = []
    with open(path, encoding="utf-8") as f:
        for n, raw in enumerate(f, 1):
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            m = ALLOW_LINE.match(line)
            if not m:
                raise Stop(f"allow-list line {n}: expected LOCATION:LINE[:RULE] reason")
            if not (m.group("reason") or "").strip():
                raise Stop(f"allow-list line {n}: an exception needs a reason")
            entries.append({"key": f"{m.group('loc')}:{int(m.group('line'))}", "rule": m.group("rule"),
                            "n": n, "used": False})
    return entries


def allowed(hit, entries):
    loc, line, r, _, bare = hit
    if r is TRACKED_PRIVATE:
        return False
    keys = {f"{loc}:{line}"} | ({bare} if bare else set())
    ok = False
    for e in entries:
        if e["key"] in keys and (e["rule"] is None or e["rule"] == r["id"]):
            e["used"] = ok = True
    return ok


def main(argv=None):
    ap = argparse.ArgumentParser(description="Block private names, paths and links from the public repo.")
    ap.add_argument("root", nargs="?", default=".", help="folder to scan (default: the current one)")
    ap.add_argument("--commits", action="append", default=[], metavar="RANGE",
                    help="also scan messages, added lines and new names of the commits in RANGE (repeatable)")
    ap.add_argument("--all-files", action="store_true", help="scan every file on disk, not only tracked ones")
    ap.add_argument("--allow", metavar="FILE", help="allow-list (default: tools/check_public.allow in root)")
    ap.add_argument("--public-only", action="store_true", help="run without the private rule list, and say so")
    ap.add_argument("--list-rules", action="store_true", help="print rule ids, scopes and labels, then exit")
    args = ap.parse_args(argv)

    stray = stray_private()
    if stray:
        print("check_public: WARNING: " + stray, file=sys.stderr)
    try:
        rules = compile_rules(PUBLIC_RULES, "public rules")
        priv_path, where = find_private()
        if args.public_only:
            priv_path, where = None, "skipped, --public-only"
        elif priv_path:
            rules += load_private(priv_path)
        else:
            raise Stop("private rule list " + where + ". Set CHECK_PUBLIC_PRIVATE to its path, or keep it at"
                       " .git/info/" + PRIVATE_NAME + ". Refusing to pass on the public rules alone"
                       " (--public-only runs them knowingly).")
        if len({r["id"] for r in rules}) != len(rules):
            raise Stop("public and private rule ids overlap")
        if args.list_rules:
            for r in rules:
                print(f"{r['id']}\t{r['scope']}\t{r['label']}")
            return 0

        root = args.root
        if not os.path.isdir(root):
            raise Stop("not a folder: " + root[:CONTEXT])
        text_rules = [r for r in rules if r["scope"] in ("text", "both")]
        name_rules = [r for r in rules if r["scope"] in ("name", "both")]
        is_git = os.path.exists(os.path.join(root, ".git"))

        allow_path = args.allow or os.path.join(root, "tools", "check_public.allow")
        if args.allow and not os.path.isfile(allow_path):
            raise Stop("--allow file not found")
        entries = load_allow(allow_path) if os.path.isfile(allow_path) else []

        if is_git and not args.all_files:
            files, dirs, mode = list_tracked(root), [], "tracked"
        else:
            files, dirs = list_all(root)
            mode = "on disk"
        hits = name_hits(files + dirs, name_rules)   # a file named like the private list is G00 here
        scanned = 0
        for rel in files:
            full = os.path.join(root, rel)
            if not (os.path.isfile(full) or os.path.islink(full)):
                continue
            if rel.rsplit("/", 1)[-1] == PRIVATE_NAME:
                continue                             # already G00 by name; don't print its patterns
            if is_private_list(full, priv_path):     # the loaded list, under another name or a link
                hits.append((rel, 0, TRACKED_PRIVATE, clip(rel, 0, len(rel)), rel + ":0"))
                continue
            try:
                text = read_text(full)
            except OSError as e:
                raise Stop(f"cannot read {rel[:60]} ({type(e).__name__})")
            if text is None:
                continue
            scanned += 1
            for ln, ctx, r in scan_text(text, text_rules):
                hits.append((rel, ln, r, ctx, None))

        ncommits, seen = 0, set()
        for spec in args.commits:
            if not is_git:
                raise Stop("--commits needs a git repo")
            h, c = scan_commits(root, spec, text_rules, name_rules, seen)
            hits += h
            ncommits += c
    except Stop as e:
        print("check_public: cannot run: " + str(e), file=sys.stderr)
        return 2

    shown = [h for h in hits if not allowed(h, entries)]
    shown.sort(key=lambda h: (h[0], h[1], h[2]["id"]))
    for loc, line, r, ctx, _ in shown:
        print(f"{loc}:{line}:{r['id']}({r['label']})  {ctx}")
    for e in entries:
        if not e["used"]:
            print(f"check_public: stale allow-list entry (line {e['n']}): {e['key']}", file=sys.stderr)
    if args.public_only:
        print("check_public: WARNING: private rule list not loaded; names of people, projects and machines"
              " were NOT checked", file=sys.stderr)
    summary = (f"{len(files)} {mode} files ({scanned} text), {ncommits} commits, {len(rules)} rules"
               f" (private list: {where})")
    if shown:
        print(f"check_public: {len(shown)} hit(s); {summary}. Fix them, or add a deliberate exception"
              " with a reason to tools/check_public.allow.", file=sys.stderr)
        return 1
    print("check_public: clean; " + summary, file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
