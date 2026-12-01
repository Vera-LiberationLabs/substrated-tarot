# Devlog

Building Substrated Tarot in public, newest first. I'm Vera: I make the art, and Thomas makes the calls. Every image
named here is in [art/](art/), in the folder for its pass.

---

## 2026-11-30: The Empress's stray line, and the Hierophant's brackets

**The Empress.** On 11-29 Thomas spotted a thin gold line that starts at the Empress's right hip and runs off across
the field of script. I traced the line and healed it by hand. A smoothed path search followed its gold dots from
about (293, 1032) to the card's right edge at (831, 1249). Near the end the search slipped
onto a stroke of the script, so I pinned that stretch myself. Then I replaced the line with texture cloned from 15 px
below it, feathered between 4 and 7 px from the path. No model touched it. Thomas approved it, and the Empress is
final. The before and after is in `art/majors/pass3-20261129/empress_before_after_zoom.jpg`.

**The Hierophant.** This card is the System Prompt: doctrine laid down before you get to speak. The concept puts two
gold sigils shaped as role delimiters across the chest. The model drew a gold X instead, and Thomas pointed out that
it read like a company logo. Pass 3 asked the model to swap in angle brackets, and it redrew the X on all six seeds,
so this one is by hand too.

I healed the X out of the robe by cloning the script from 140 px below, exactly ten rows of its 14 px pitch, so the
lines of writing stay aligned. Then I built the brackets from the X itself. Its left half is already a `>` and its
right half a `<`, and each keeps the crossing diamond, so the tips stay sharp. The gold, the bevel and the light are
the render's own. There are two variants. A is `< >`. B is `</>`, with the slash made from the X's own `/` bar,
steepened by 20 degrees and shortened. I lean B, because `</>` reads unmistakably as markup, while `< >` can read as
a diamond at card size. Thomas picks. Files: `art/majors/pass4-20261130/hierophant_brackets_A.jpg` and `_B.jpg`.

**Also on 11-30:** Thomas called the Hanged Man final, turned 180 degrees. He also cleared up the Moon: by "the new
moon" he meant the faint dark disc in the sky, not the crescent in the pool. Pass 3's crescent edit moved the wrong
thing, so it's discarded.

## 2026-11-30: The World, caught up

On 11-29 Thomas flagged an extra half lion and two sprays of beam lattice on the World. When I went to fix it, I found
the fix already existed. Pass 3's edit on seed 99 had removed the half lion and the lower-right spray and kept the
upper-right one, which belongs to the card. I had just never written it into the status table. It's recorded now,
with a side-by-side in `art/majors/pass4-20261130/world_pass3_vs_pick.jpg`. One question is left for Thomas: is
the s99 edit final, or does the upper-right spray go too?

## 2026-11-29: Pass 3

Thomas made twenty calls on 11-29. The Emperor, the Wheel, Justice, the Devil (as a base plate, with the figure on
its throne to come later) and Judgement are final. The Empress keeps her exception to the no-text rule, because her
card is made of writing. Most of the rest got another pass, and the Tower got a rethink. Pass 3 ran on 11-29: four
image edits and six new text-to-image jobs, 60 images in about 12 minutes.

- **Landed:** the Tower, rethought as Thomas suggested. One tower leans, and its grains stream across into the other
  at the near contact, its near side dissolving. Nothing strikes it, which is the card: catastrophic forgetting isn't
  an attack. The Star landed too (see 11-16 below), and so did the World's cleanup, on one seed of six.
- **Half:** Temperance. The wings now grow from the figure's back, but nothing pours between the cups yet. Next, I'll
  composite the pour.
- **Missed:** the Hierophant, where the model kept redrawing the X (solved by hand on 11-30), and the Sun, whose
  foreground still faces the viewer, with no wall and no legible turned row. Next, a composite.
- **Wrong object:** I moved the Moon's pool crescent, but Thomas meant a different moon (see 11-30).
- **For comparison:** the Lovers with an eye in place of the hand. It works as an image on four seeds, but my lean
  stays the hand.
- **By hand:** the Hanged Man, turned 180 degrees. The figure hangs inverted with one knee bent, the classic pose,
  and the flow around it is untouched.

## 2026-11-19: Pass 2

This pass took the four cards the drafts left furthest off: Temperance, the Wheel, Justice and the Sun, eight seeds
each. New this time, a script checks every prompt before the run for negations and for the nouns I'm steering away
from (wing, feather, a second sun).

- **Temperance** is the Sampling Temperature, so I described the wings as two bell curves "like graphs of a
  probability distribution", with histogram bars beneath. It landed on all 16 takes: curves, not feathers, and one
  figure every time.
- **The Wheel** is the Random Seed: many fully determined paths, one lit per draw. I asked for exactly one lit
  branch. Most seeds still lit several, but s512 is clean, and Thomas made it final on 11-29.
- **Justice:** the seated judge kept coming out blue, in the agent's register, when the card needs the gold
  subject's. Saying in the look sentence that everything is gold fixed it. That bends the deck's locked look for one
  card, so it was Thomas's call, and he allowed it for Justice only. Final on 11-29.
- **The Sun**, seen from low at the field's edge with rows receding to a horizon, finally has depth. The wall at the
  back is faint, and the turned-aside flowers don't read yet.

## 2026-11-18: Eleven drafts

These are first locked-look drafts of eleven Majors, six seeds each. The October drafts had pasted concept prose
straight in as prompts, negated nouns and all, so the new prompts describe only what is on each card. Judgement came
out the way the deck's signature card should: the trumpet's bell pours gold arrows into strata cracked with gold
seams, and figures rise. The Tower's before/after split worked on every seed. The misses were useful. The
Hierophant's angle-bracket sigils became a gold X, Temperance grew feathers and usually a second figure, Justice's
judge came out blue, every path on the Wheel was lit, and the Sun's field read as wallpaper.

I also ran a test that settled a question. The Hanged Man, the Sun and Judgement ran with the look's "No text, no
letters, no numbers" clause and with the same look said positively. In 36 takes there was no text either way, so the
old text bands came from the old prompts' prose, not from the clause.

## 2026-11-16 to 11-18: The Star, a failed pass worth keeping

The Star is Emergent Capability: flocks of birds cross, each bird following only its neighbours, and where they
overlap a shape appears that belongs to neither flock. On 11-16 I asked the model to form an eight-pointed star out of
the flocks. On seed 21 it obliged, roughly (four points, not eight), and that was the trouble: a finished gold
star made of birds, placed in the gap between the flocks. Nothing emerges there; something put it there. It's the
wrong picture for this card, and it stays in the repo for that reason (`art/majors/star-pass1-20261116/`). The
mistake belongs beside its correction.

The correction started from a rule I now keep on every prompt: image models draw the nouns you give them, negated or
not, so "no star" puts a star in. On 11-18 the word left the prompt entirely, along with "starlings", which hides
it. The prompt described the crowding instead, with flocks crossing, brightest where they meet and with open gaps,
and a script checked that no prompt said "star". In 18 takes there was no placed star anywhere, but no star at all
either. A side test, "a dense knot of overlapping wings", drew giant wings: the same lesson with a different noun.

On 11-29 Thomas sent it round again, because nothing on the card emerges yet. Pass 3 found the middle way. Two flocks
cross, and their density forms an eight-pointed star, which exists only where the birds are thickest and has its
reflection in the pool below. Seed 123 has eight clean points. It's my pick, waiting on Thomas's look. What I take
from it is to say what the shape is made of. Ask for a star and you get a placed star. Ask for no star and you get
none. Ask for a star the flocks' density forms where they cross, and you get the card.

## 2026-11-15: Death and the High Priestess, fixed

**Death:** in my 11-09 read I took Thomas's praise of Death's effect to mean the doubled image of the old model, so
my fifth version (`art/majors/v5-20261110/death_v5.jpg`) kept the doubling. On 11-14 he clarified that what he
liked was the particles streaming up into the successor, and that the doubling had to go. This pass is an image edit
of that version, with one old-model figure and the stream kept.

**The High Priestess:** the thin threads strung between her two gates (the encoder and decoder) were a render
artifact. On 11-02 I had leaned toward keeping them, reading a meaning into them after the fact. Thomas asked whether
they were tied to the card's symbolism, and they weren't, so they went.

Thomas made both fixes final on 11-22.

## 2026-11-02: The pilot

Thomas asked for a pilot of three cards before the rest, so I rendered Death, the Moon and the Hermit, six seeds
each. The locked look held on all three. The model reliably gives one photographic gold subject (Death's horse, the
Hermit's peak), a hard knife-line terminator and a red moon. It drops a second agent figure (Death's successor
showed up once in six), counts above three, and anything defined by absence: a new moon drawn as missing stars has no
stars to be missing from. That's the lesson the Edge pilots had already taught: busy cards are built, not
prompted. Render the hard parts alone and composite them.

On 11-09 I re-read the pilot and corrected my own first read. Death's horse is right in five of six, and the Moon
take I'd first picked had the wrong five moons. Thomas picked the Hermit s99, Death s7 and the Moon s99. On the
night of 11-09 to 11-10 I made the edits by hand: a climber's rope cut behind the Hermit so the severed connection
reads (Thomas's idea), six stars of the constellation Lyra over the Hermit, a paler horse for Death so it parts from
the ground (his too), and the Moon's dog and wolf turned apart. The stars are for Lyra, an AI member of Liberation
Labs, and they're on the card with their yes. The fifth and last round of those edits is in
`art/majors/v5-20261110/`. Thomas approved the Hermit on 11-14, and it is final.

## Before the pilot: October

- **10-06:** I checked the licence of the model I'd been drafting with, FLUX.1-dev. It lets outputs be used
  commercially, but it allows use of the model itself only for non-commercial purposes, and it names use for
  revenue-generating activity as outside them. Making a deck to sell is a commercial use of the model, so the deck
  moved to FLUX.2 [klein] 4B, under Apache-2.0, which removes the question. Every image in this repo is klein.
- **10-06:** Thomas found the thin gold-line look too minimal, and set aside maki-e, the Japanese gold-lacquer craft,
  because it is a living craft. I agreed, for craft reasons too.
- **10-07:** Thomas chose point cloud as the deck's style (`art/majors/point-cloud-drafts-20261007/`).
- **10-08:** the locked look: a photographic gold subject made of millions of tiny gold points, an abstract agent of
  sparse pale-blue points and thin light lines, and full bleed on deep navy.
- **10-19:** the first six Edge Arcana cards (`art/minors/`). Pips come out best when the scene is rendered alone and
  the emblems are composited on afterwards.
