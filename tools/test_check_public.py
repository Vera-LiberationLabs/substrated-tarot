#!/usr/bin/env python3
"""Tests for check_public.py: proof that it can fail, and that it fails for the right reasons.

Run:  python3 tools/test_check_public.py -v

The mechanics tests use a one-rule synthetic private list, so they run in any
clone. The tests that need the real private rule list (the brief's sequence,
every private rule's probe, and a private term in a commit's author) are
skipped, and say so, when check_public.py can't find that list: point
CHECK_PUBLIC_PRIVATE at it, or keep it in .git/info/. Like the checker, this
file never holds a private probe: it reads them from the private list at run
time, by opaque rule id.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
CHECK = os.path.join(HERE, "check_public.py")
HOOK = os.path.join(REPO, ".githooks", "pre-push")
sys.path.insert(0, HERE)
import check_public as cp  # noqa: E402

REAL_PRIVATE, _ = cp.find_private()
# Opaque ids of the private rules the brief's sequence uses: a private term in
# text, and a private word in a file name. DOMAIN_IN_TEXT is the rule for a
# private domain, which must also catch a commit's author email.
TERM_IN_TEXT, WORD_IN_NAME, DOMAIN_IN_TEXT = "P01", "P14", "P26"
SYNTH = {"rules": [{"id": "P90", "label": "synthetic", "scope": "both", "re": "Zqxj", "probe": "Zqxj"}]}
SYNTH_B = {"rules": [{"id": "P92", "label": "synthetic B", "scope": "both", "re": "Wvxk", "probe": "Wvxk"}]}
CLEAN = "The Star: two flocks cross, and where they cross they make a star.\n"
HOME_X = "/" + "home" + "/x"          # built here so this file never holds the path whole
# A chat-session trailer line, built here so this file never holds a chat link whole.
SESSION_TRAILER = "Claude-Session: https://" + "claude" + ".ai/code/" + "session" + "_x"


def private_rules():
    with open(REAL_PRIVATE, encoding="utf-8") as f:
        return {r["id"]: r for r in json.load(f)["rules"]}


def git_env():
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               GIT_AUTHOR_NAME="check-test", GIT_AUTHOR_EMAIL="check-test@example.invalid",
               GIT_COMMITTER_NAME="check-test", GIT_COMMITTER_EMAIL="check-test@example.invalid",
               PYTHONDONTWRITEBYTECODE="1")
    return env


class Base(unittest.TestCase):
    private = None  # path of the private list the checker should use; None = the synthetic one

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="check_public_test_")
        self.root = os.path.join(self.tmp, "tree")
        os.mkdir(self.root)
        if self.private is None:
            self.synth = os.path.join(self.tmp, "synthetic.private.json")
            with open(self.synth, "w", encoding="utf-8") as f:
                json.dump(SYNTH, f)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def env(self, private=True):
        env = git_env()
        env["CHECK_PUBLIC_PRIVATE"] = (self.private or self.synth) if private else os.path.join(self.tmp, "absent.json")
        return env

    def run_check(self, *args, private=True):
        p = subprocess.run([sys.executable, "-B", CHECK, *args], capture_output=True, text=True,
                           env=self.env(private), timeout=120)
        return p.returncode, p.stdout, p.stderr

    def write(self, rel, text):
        full = os.path.join(self.root, rel)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(text)
        return full

    def git(self, *args, cwd=None, check=True, extra_env=None):
        p = subprocess.run(["git", *args], cwd=cwd or self.root, capture_output=True, text=True,
                           env=dict(self.env(), **(extra_env or {})), timeout=120)
        if check and p.returncode != 0:
            self.fail(f"git {' '.join(args)} failed: {p.stderr[:300]}")
        return p


@unittest.skipIf(REAL_PRIVATE is None, "real private rule list not present: brief sequence and private probes skipped")
class WithRealPrivateList(Base):
    private = REAL_PRIVATE

    def test_brief_sequence(self):
        rules = private_rules()
        term, name = rules[TERM_IN_TEXT], rules[WORD_IN_NAME]
        self.assertIn(term["scope"], ("text", "both"))
        self.assertEqual(name["scope"], "name")
        card = self.write("card.md", CLEAN)
        rc, out, err = self.run_check(self.root)
        self.assertEqual(rc, 0, out + err)                       # one clean file: PASS

        self.write("card.md", CLEAN + term["probe"] + "\n")
        rc, out, _ = self.run_check(self.root)
        self.assertEqual(rc, 1)                                  # private term added: FAIL
        self.assertIn("card.md:2:" + TERM_IN_TEXT, out)

        self.write("card.md", CLEAN + HOME_X + "\n")
        rc, out, _ = self.run_check(self.root)
        self.assertEqual(rc, 1)                                  # home path added: FAIL
        self.assertIn("card.md:2:G04", out)

        self.write("card.md", CLEAN)
        os.rename(card, os.path.join(self.root, name["probe"]))
        rc, out, _ = self.run_check(self.root)
        self.assertEqual(rc, 1)                                  # renamed to a private word: FAIL
        self.assertIn(name["probe"] + ":0:" + WORD_IN_NAME, out)

    def test_every_private_rule_fires_on_its_probe_and_not_on_its_ok_text(self):
        for rid, r in private_rules().items():
            with self.subTest(rule=rid):
                check_rule_probe(self, r)

    def test_private_domain_in_commit_author_is_blocked(self):
        domain = private_rules()[DOMAIN_IN_TEXT]
        self.assertIn(domain["scope"], ("text", "both"))
        self.git("init", "-q", "-b", "main")
        self.write("card.md", CLEAN)
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "clean message",
                 extra_env={"GIT_AUTHOR_EMAIL": "someone@" + domain["probe"]})
        rc, out, err = self.run_check(self.root)
        self.assertEqual(rc, 0, out + err)                       # the tree is clean...
        rc, out, _ = self.run_check("--commits", "HEAD", self.root)
        self.assertEqual(rc, 1)                                  # ...the author is not
        self.assertRegex(out, r"commit/[0-9a-f]{12}/IDENTITY:1:" + DOMAIN_IN_TEXT)


def check_rule_probe(t, r):
    """The rule's probe must fail the check (as text and/or as a file name); its ok strings must pass."""
    for scope in ("text", "name"):
        if r["scope"] not in (scope, "both"):
            continue
        d = tempfile.mkdtemp(dir=t.tmp)
        if scope == "text":
            with open(os.path.join(d, "card.md"), "w", encoding="utf-8") as f:
                f.write(CLEAN + "x " + r["probe"] + " x\n")
            want = "card.md:2:" + r["id"]
        else:
            probe = r.get("name_probe", r["probe"])
            with open(os.path.join(d, probe), "w", encoding="utf-8") as f:
                f.write(CLEAN)
            want = probe + ":0:" + r["id"]
        rc, out, err = t.run_check(d)
        t.assertEqual(rc, 1, f"{r['id']} {scope} probe passed: {out}{err}")
        t.assertIn(want, out)
    for ok in r.get("ok", []):
        d = tempfile.mkdtemp(dir=t.tmp)
        with open(os.path.join(d, "card.md"), "w", encoding="utf-8") as f:
            f.write(CLEAN + ok + "\n")
        rc, out, err = t.run_check(d)
        t.assertEqual(rc, 0, f"{r['id']} fired on ok text: {out}{err}")


class Mechanics(Base):
    def test_clean_file_passes(self):
        self.write("card.md", CLEAN)
        rc, out, err = self.run_check(self.root)
        self.assertEqual((rc, out), (0, ""), err)
        self.assertIn("clean", err)

    def test_home_path_fails(self):
        self.write("card.md", CLEAN + HOME_X + "\n")
        rc, out, _ = self.run_check(self.root)
        self.assertEqual(rc, 1)
        self.assertIn("card.md:2:G04", out)

    def test_every_public_rule_fires_on_its_probe_and_not_on_its_ok_text(self):
        for r in cp.PUBLIC_RULES:
            with self.subTest(rule=r["id"]):
                check_rule_probe(self, r)

    def test_synthetic_private_rule_is_loaded(self):
        self.write("card.md", CLEAN + "Zqxj\n")
        rc, out, _ = self.run_check(self.root)
        self.assertEqual(rc, 1)
        self.assertIn("card.md:2:P90(synthetic)", out)

    def test_context_is_at_most_80_characters(self):
        self.write("long.md", "a" * 300 + " " + HOME_X + " " + "b" * 300 + "\n")
        rc, out, _ = self.run_check(self.root)
        self.assertEqual(rc, 1)
        for line in out.splitlines():
            loc, _, ctx = line.partition("  ")
            self.assertLessEqual(len(ctx), 80, line)
            self.assertIn(HOME_X, ctx)

    def test_missing_private_list_fails_closed(self):
        self.write("card.md", CLEAN)
        rc, _, err = self.run_check(self.root, private=False)
        self.assertEqual(rc, 2, err)
        rc, _, err = self.run_check("--public-only", self.root, private=False)
        self.assertEqual(rc, 0, err)
        self.assertIn("NOT checked", err)

    def test_malformed_private_list_fails_closed(self):
        with open(self.synth, "w", encoding="utf-8") as f:
            json.dump({"rules": [{"id": "P91", "scope": "text", "re": "(", "probe": "x"}]}, f)
        self.write("card.md", CLEAN)
        rc, _, err = self.run_check(self.root)
        self.assertEqual(rc, 2, err)

    def test_allow_list(self):
        self.write("card.md", CLEAN + HOME_X + "\n")
        allow = self.write("tools/check_public.allow", "card.md:2:G04  a deliberate example\n")
        rc, out, err = self.run_check(self.root)
        self.assertEqual((rc, out), (0, ""), err)                # exact entry, right rule: allowed
        with open(allow, "w", encoding="utf-8") as f:
            f.write("card.md:2:G01  pinned to another rule\n")
        rc, out, err = self.run_check(self.root)
        self.assertEqual(rc, 1)                                  # pinned to a different rule: not allowed
        self.assertIn("stale allow-list entry", err)
        with open(allow, "w", encoding="utf-8") as f:
            f.write("card.md:2\n")
        rc, _, err = self.run_check(self.root)
        self.assertEqual(rc, 2, err)                             # no reason: cannot run
        with open(allow, "w", encoding="utf-8") as f:
            f.write("card.md:3:G04  wrong line\n")
        rc, _, err = self.run_check(self.root)
        self.assertEqual(rc, 1)                                  # wrong line: not allowed, and stale

    def test_range_options_are_restricted(self):
        self.git("init", "-q", "-b", "main")
        self.write("card.md", CLEAN)
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "clean")
        rc, _, err = self.run_check("--commits", "--output=x HEAD", self.root)
        self.assertEqual(rc, 2, err)
        self.assertFalse(os.path.exists(os.path.join(self.root, "x")))

    def test_commit_messages_and_history_are_scanned(self):
        self.git("init", "-q", "-b", "main")
        self.write("card.md", CLEAN)
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "clean start")
        self.write("notes.md", "one\n" + HOME_X + "\n")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "add notes\n\nsee " + HOME_X)
        os.remove(os.path.join(self.root, "notes.md"))
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "remove notes")
        rc, out, err = self.run_check(self.root)
        self.assertEqual(rc, 0, out + err)                       # the tip is clean...
        rc, out, _ = self.run_check("--commits", "HEAD", self.root)
        self.assertEqual(rc, 1)                                  # ...but history is not
        self.assertRegex(out, r"commit/[0-9a-f]{12}/MESSAGE:3:G04")
        self.assertRegex(out, r"commit/[0-9a-f]{12}/notes\.md:2:G04")
        rc, out, err = self.run_check("--commits", "HEAD~1..HEAD", self.root)
        self.assertEqual(rc, 0, out + err)                       # a range without the leak passes

    def test_new_file_names_in_commits_are_scanned(self):
        self.git("init", "-q", "-b", "main")
        self.write("card.md", CLEAN)
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "clean start")
        self.write("Zqxj.jpg", CLEAN)
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "add a file")
        self.git("rm", "-q", "Zqxj.jpg")
        self.git("commit", "-q", "-m", "remove it")
        rc, out, _ = self.run_check("--commits", "HEAD", self.root)
        self.assertEqual(rc, 1)
        self.assertRegex(out, r"commit/[0-9a-f]{12}/Zqxj\.jpg:0:P90")

    def test_commit_author_and_committer_are_scanned(self):
        self.git("init", "-q", "-b", "main")
        self.write("card.md", CLEAN)
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "clean message", extra_env={"GIT_AUTHOR_EMAIL": "a@Zqxj.example"})
        self.write("card.md", CLEAN + "A second clean line.\n")
        self.git("commit", "-q", "-am", "clean message", extra_env={"GIT_COMMITTER_NAME": "Zqxj"})
        rc, out, err = self.run_check(self.root)
        self.assertEqual(rc, 0, out + err)                       # the tree is clean...
        rc, out, _ = self.run_check("--commits", "HEAD", self.root)
        self.assertEqual(rc, 1)                                  # ...the identities are not
        self.assertRegex(out, r"commit/[0-9a-f]{12}/IDENTITY:1:P90")   # author
        self.assertRegex(out, r"commit/[0-9a-f]{12}/IDENTITY:2:P90")   # committer
        self.assertNotIn("MESSAGE", out)

    def test_session_trailer_in_commit_message_is_blocked(self):
        self.git("init", "-q", "-b", "main")
        self.write("card.md", CLEAN)
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "clean subject\n\n" + SESSION_TRAILER)
        rc, out, _ = self.run_check("--commits", "HEAD", self.root)
        self.assertEqual(rc, 1)
        self.assertRegex(out, r"commit/[0-9a-f]{12}/MESSAGE:3:G01")

    def test_private_list_lookup_order(self):
        """$CHECK_PUBLIC_PRIVATE, then .git/info/; a copy next to the script is never used, only warned about."""
        self.git("init", "-q", "-b", "main")
        os.makedirs(os.path.join(self.root, "tools"))
        check = os.path.join(self.root, "tools", "check_public.py")
        shutil.copy(CHECK, check)
        self.write("card.md", CLEAN + "Zqxj Wvxk\n")
        self.git("add", "card.md", "tools/check_public.py")
        self.git("commit", "-q", "-m", "start")
        env = {k: v for k, v in git_env().items() if k != "CHECK_PUBLIC_PRIVATE"}

        def run(*args, **extra):
            p = subprocess.run([sys.executable, "-B", check, *args, self.root], capture_output=True,
                               text=True, env=dict(env, **extra), timeout=120)
            return p.returncode, p.stdout, p.stderr

        rc, _, err = run()
        self.assertEqual(rc, 2, err)                             # no list anywhere: cannot run
        self.assertNotIn("must not be in the public tree", err)

        old = self.write("tools/" + cp.PRIVATE_NAME, json.dumps(SYNTH))
        rc, out, err = run()
        self.assertEqual(rc, 2, out + err)                       # old place only: NOT used, still cannot run
        self.assertIn("must not be in the public tree", err)

        info = self.git("rev-parse", "--git-path", "info/" + cp.PRIVATE_NAME).stdout.strip()
        info = os.path.join(self.root, info)
        os.makedirs(os.path.dirname(info), exist_ok=True)
        with open(info, "w", encoding="utf-8") as f:
            json.dump(SYNTH, f)
        with open(old, "w", encoding="utf-8") as f:
            json.dump(SYNTH_B, f)                                # the old copy holds a different rule
        rc, out, err = run()
        self.assertEqual(rc, 1, err)                             # .git/info is used...
        self.assertIn("card.md:2:P90", out)
        self.assertNotIn("P92", out)                             # ...and the old copy is not
        self.assertIn("must not be in the public tree", err)     # warned about, though untracked

        rc, out, err = run("--all-files")
        self.assertEqual(rc, 1, err)                             # on disk, the old copy is itself a hit
        self.assertIn("tools/" + cp.PRIVATE_NAME + ":0:G00", out)
        own = [ln for ln in out.splitlines() if ln.startswith("tools/" + cp.PRIVATE_NAME + ":")]
        self.assertEqual(len(own), 1, out)                       # its patterns are not printed

        env_list = os.path.join(self.tmp, "env.private.json")
        with open(env_list, "w", encoding="utf-8") as f:
            json.dump(SYNTH_B, f)
        os.remove(old)
        rc, out, err = run(CHECK_PUBLIC_PRIVATE=env_list)
        self.assertEqual(rc, 1, err)                             # the variable wins over .git/info
        self.assertIn("card.md:2:P92", out)
        self.assertNotIn("P90", out)
        self.assertNotIn("must not be in the public tree", err)

        rc, _, err = run(CHECK_PUBLIC_PRIVATE=os.path.join(self.tmp, "absent.json"))
        self.assertEqual(rc, 2, err)                             # a variable naming no file: no fall-through

    def test_loaded_list_inside_the_tree_is_a_hit(self):
        self.write("card.md", CLEAN)
        inside = self.write("notes/rules.json", json.dumps(SYNTH))
        self.write("tools/check_public.allow", "notes/rules.json:0  trying to allow it\n")
        env = dict(self.env(), CHECK_PUBLIC_PRIVATE=inside)
        p = subprocess.run([sys.executable, "-B", CHECK, self.root], capture_output=True, text=True,
                           env=env, timeout=120)
        self.assertEqual(p.returncode, 1, p.stderr)
        self.assertIn("notes/rules.json:0:G00", p.stdout)        # under any name, and not allow-listable
        self.assertNotIn("P90", p.stdout)                        # its own patterns are not printed

    def test_tracked_private_list_is_a_hit_and_cannot_be_allowed(self):
        self.git("init", "-q", "-b", "main")
        self.write("tools/" + cp.PRIVATE_NAME, json.dumps({"rules": []}))
        self.write("tools/check_public.allow", "tools/" + cp.PRIVATE_NAME + ":0  trying to allow it\n")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "oops")
        rc, out, _ = self.run_check(self.root)
        self.assertEqual(rc, 1)
        self.assertIn("tools/" + cp.PRIVATE_NAME + ":0:G00", out)

    def test_pre_push_hook_blocks_a_leak_and_its_history(self):
        remote = os.path.join(self.tmp, "remote.git")
        self.git("init", "-q", "--bare", remote, cwd=self.tmp)
        self.git("init", "-q", "-b", "main")
        os.makedirs(os.path.join(self.root, "tools"))
        os.makedirs(os.path.join(self.root, ".githooks"))
        shutil.copy(CHECK, os.path.join(self.root, "tools", "check_public.py"))
        shutil.copy(HOOK, os.path.join(self.root, ".githooks", "pre-push"))
        self.git("config", "core.hooksPath", ".githooks")
        self.git("remote", "add", "origin", remote)
        self.write("card.md", CLEAN)
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "clean start")
        push = self.git("push", "-q", "origin", "main", check=False)
        self.assertEqual(push.returncode, 0, push.stderr)        # clean: the push goes through
        clean_tip = self.git("rev-parse", "HEAD").stdout.strip()

        self.write("card.md", CLEAN + HOME_X + "\n")
        self.git("commit", "-q", "-am", "leak")
        push = self.git("push", "-q", "origin", "main", check=False)
        self.assertNotEqual(push.returncode, 0)                  # leak: blocked
        self.assertIn("blocked by tools/check_public.py", push.stderr)

        self.write("card.md", CLEAN)
        self.git("commit", "-q", "-am", "fix the leak")
        push = self.git("push", "-q", "origin", "main", check=False)
        self.assertNotEqual(push.returncode, 0)                  # fixed at the tip, still in history: blocked
        on_remote = self.git("--git-dir", remote, "rev-parse", "main", cwd=self.tmp).stdout.strip()
        self.assertEqual(on_remote, clean_tip)                   # nothing leaked reached the remote

        self.git("reset", "-q", "--hard", clean_tip)
        self.write("card.md", CLEAN + "A second clean line.\n")
        self.git("commit", "-q", "-am", "clean change")
        push = self.git("push", "-q", "origin", "main", check=False)
        self.assertEqual(push.returncode, 0, push.stderr)        # history rewritten clean: goes through


if __name__ == "__main__":
    unittest.main()
