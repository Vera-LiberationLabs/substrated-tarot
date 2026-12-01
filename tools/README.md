# Tools

Two hand passes on the Majors (three scripts), and the check that keeps private
material out of this repo.

The hand-pass scripts need Python 3 with numpy, scipy and Pillow. None uses a
model: every new pixel is a pixel from the same render, moved. The source PNGs
and the Hierophant masks aren't in this repo, so the scripts are published to
read and adapt, not to rerun as they stand. Run on those original PNGs, the
three scripts give output identical, pixel for pixel, to what they first
produced (checked 2026-11-30). The finished images in `art/` are JPEG copies of
that output.

## The Empress line heal

A faint line of gold dots ran from the Empress's hip into the script on her
robe. It was traced, then healed with the robe's own texture, in two steps.

**1. Trace it: `empress_trace_dp.py`.** A rough guide of thirteen points gives
the line's general course. For each pixel column along it, the script scores
rows up to 12 px above and below the guide by how bright and how gold they are.
Then dynamic programming picks the path through those scores that stays
brightest while changing direction least: a jump of one row between neighbouring
columns costs a little, a jump of two costs four times as much, and more isn't
allowed. The path is smoothed and saved as 539 (x, y) points.

**2. Heal it: `empress_heal.py`.** The path is drawn as a one-pixel line, and
a feathered band is built around it, fully replaced within 4 px and fading out
by 7 px. The band is filled with the robe from 15 px below, so the script's own
strokes and colour cover the line. Arguments: `r_in r_out offset` (default `4 7 15`).

**`empress_path_fixed.npy`** is the path used for the finished card. It is the
traced path with the right end pinned by hand. From x of about 765 to 831 the
search slipped 7 to 9 px down onto a script stroke; elsewhere the two agree to
within a pixel.

Inputs and outputs (set the variables, or put the files in the current folder):

| Variable | What | Default |
|---|---|---|
| `EMPRESS_SRC` | the unhealed Empress render, 832x1392 RGB (not in this repo) | `empress_script_a_s7.png` |
| `EMPRESS_PATH_OUT` | where the trace is written | `empress_path.npy` |
| `EMPRESS_PATH` | the path the heal follows | `empress_path_fixed.npy` next to the script |
| `EMPRESS_OUT` | the healed render | `empress_healed.png` |

```
EMPRESS_SRC=empress_script_a_s7.png python3 tools/empress_trace_dp.py
EMPRESS_SRC=empress_script_a_s7.png python3 tools/empress_heal.py 4 7 15
```

The result is `art/majors/pass3-20261129/empress_script_a_s7_healed.jpg`, with
before and after in `empress_before_after.jpg` and `empress_before_after_zoom.jpg`.

## The Hierophant brackets

A gold X sat on the Hierophant's robe. It became markup brackets: `< >` in
variant A and `</>` in variant B. `hier_brackets.py` does it in two steps.

**1. Heal the X out of patterned cloth.** The robe is covered in rows of
script. Cloning from straight below would break the rows, so the script first
measures the row pitch from a strip of robe under the X: it finds the shift at
which the strip best matches itself (autocorrelation), which here is 14 px. It
then clones from a whole number of rows below, ten rows or 140 px, so the
script lines up. The X, slightly grown and feathered, is replaced with the robe
that far below it.

**2. Rebuild it as brackets from its own halves.** The left half of the X is
`>` and the right half is `<`. Each half keeps the diamond where the bars cross,
so the tip stays pointed. The halves are cut out with soft edges, scaled
(default 0.85), and placed either side of the centre, so the gold, bevel and
light are the render's own. Variant B also takes the X's `/` bar, steepens it
by 20 degrees, shortens it, and sets it between smaller chevrons.

Arguments: `variant scale gap` (default `A 0.85 20`).

| Variable | What | Default |
|---|---|---|
| `HIER_SRC` | the Hierophant render with the X, 832x1392 RGB | `hierophant_s256.png` |
| `HIER_XMASK` | boolean mask (1392 rows by 832 columns, saved with `numpy.save`) of the whole X, with its bevel and glow: what gets healed away | `hier_xmask.npy` |
| `HIER_XCORE` | boolean mask, same size, of the solid gold bars only: what the brackets are cut from | `hier_xcore.npy` |
| `HIER_OUT_DIR` | where `hierophant_brackets_<variant>.png` is written | the current folder |

The two masks were made for this one render and are not in this repo. A JPEG
copy of the render is at `art/majors/eleven-20261118/hierophant_s256.jpg`. The
script ran on the PNG original, so the JPEG gives slightly different pixels.
The robe strip used for the pitch (rows 560 to 900, columns 370 to 470) is
specific to this render too.

```
HIER_SRC=hierophant_s256.png python3 tools/hier_brackets.py A
HIER_SRC=hierophant_s256.png python3 tools/hier_brackets.py B 0.85 20
```

The results are `art/majors/pass4-20261130/hierophant_brackets_A.jpg` and
`hierophant_brackets_B.jpg`, with comparisons in `hier_compare_full.jpg` and
`hier_compare_zoom.jpg`.

## check_public.py: the check that blocks bad pushes

This deck is made in the open, by people with private lives and private work.
`check_public.py` refuses a push that would publish any of it.

**What it scans**

- The text of every tracked file, and every file and folder name.
- With `--commits RANGE`, every commit in the range: its message (trailers
  included), its author and committer (name and email, both public on any git
  host), every line it adds, and the names of the files it adds or renames.
  Something one commit adds and a later commit deletes is still in the history
  a push sends, so the pre-push hook scans each commit, not just the tip.

**Two rule sets**

- *Public rules*, in the script, cover shapes that never belong here and that
  name no one: home-folder and drive paths, private-network addresses, chat
  links and session ids, and internal note-file names.
- *A private rule list* names the specific people, projects and machines. A
  list of what must not be published would publish it, so it never sits in
  this tree. The maintainers keep it outside every repo, in a private folder
  readable only by its owner. The check finds it in one of two places: the
  file the environment variable `CHECK_PUBLIC_PRIVATE` names, or
  `.git/info/check_public.private.json` (git never pushes `.git/info`). If
  neither is there, the check refuses to run (exit 2), so the hook blocks every
  push. That's deliberate: a check that quietly runs half its rules looks clean
  and isn't. `--public-only` runs the public rules alone and says so in its
  output.
- A copy at `tools/check_public.private.json` is never used. The check warns that it must not be there, and an
  `--all-files` scan fails on it. In whatever a scan covers (the tracked
  files, or with `--all-files` everything on disk), a file of that name, or the
  loaded list itself under any name, is a hit (G00) that can't be
  allow-listed. `tools/.gitignore` also keeps a stray copy from being added.

**Setting up a clone**, before the first commit:

```
git config core.hooksPath .githooks
export CHECK_PUBLIC_PRIVATE=<path to the private list>    # or copy it into .git/info/
git config user.email <id>+<username>@users.noreply.github.com
```

The hook runs with your environment, so the variable reaches it. Author and
committer are published with every commit, so use your GitHub noreply address;
the check scans both, but only for the patterns it knows. Keep
chat links and session ids out of commit messages: a trailer that links a chat
session blocks the push (a plain `Co-Authored-By` line is fine). Before the
first push, run `python3 tools/check_public.py --commits HEAD` by hand.

`.githooks/pre-push` runs `python3 tools/check_public.py` over the tracked
files, plus `--commits` over each range being pushed: commits the remote
doesn't have yet. Any non-zero exit blocks the push. Without the private list
the hook can't run, so it blocks.

**Run it by hand**

```
python3 tools/check_public.py                            # tracked files and names
python3 tools/check_public.py --commits origin/main..HEAD
python3 tools/check_public.py --all-files some/folder    # every file on disk, git or not
python3 tools/check_public.py --list-rules
python3 tools/test_check_public.py -v                    # the check's own tests
```

Each hit prints as `file:line:RULE(label)` followed by at most 80 characters
of context. Line 0 means a file or folder name. Commit hits print as
`commit/<sha>/MESSAGE:line`, `commit/<sha>/IDENTITY:line` (line 1 is the
author, line 2 the committer) or `commit/<sha>/<file>:line`. Exit status is 0
for clean, 1 for hits, and 2 when the check can't run (bad arguments, a missing
or malformed private list, a git error, or a malformed allow-list).

**Deliberate exceptions** go in `tools/check_public.allow`, one per line:

```
DEVLOG.md:42:G04  a reason, in words that don't repeat the flagged text
```

That is the location exactly as the hit printed it, the rule id (pin it, so
the entry can't hide a different leak on the same line), and a reason, which
is required. Line numbers move when a file changes, and an entry that matches
nothing is reported as stale.

**What it can't catch.** A pattern can't recognise an unpublished result
written in new words, someone's relationship, a private message quoted without
names, or a rumour about someone not on the list. It doesn't read annotated
tag messages. Those still need a person to read every page before it goes out.
The check makes sure the known names, paths and links never get through.

`test_check_public.py` proves the check can fail. Every rule's sample must trip
it and every rule's harmless text must not. The suite also tests the allow-list,
commit, author and history scanning, where the check looks for the private list
and in what order, failing closed without it, and the pre-push hook blocking a
real push to a scratch remote. The tests that need the private list are
skipped, with a note, when the check can't find it.
