# Style guide

## The locked look

Thomas chose point cloud as the deck's style on 2026-10-07, and the look was refined on 10-08. Every current Majors
render starts from this look sentence, on FLUX.2 [klein] 4B (Apache-2.0), at 4 steps, guidance 1.0 and 832x1392. The
cards that differ from it are listed under the exceptions lesson below.

> A vertical full-bleed illustration, edge to edge, on a deep navy ground. {concept} Rendered in luminous points:
> the main subject is a richly detailed, almost photographic cloud of millions of tiny gold points; the agent figure
> is far more abstract, sparse pale-blue points and thin geometric light lines. Every mark on the card is part of the
> picture itself.

Until 11-18 the last sentence was "No text, no letters, no numbers." A test that day found no difference between the
two (see the no-text lesson below), and every pass since has used the positive sentence.

So there are two registers: the subject is photographic gold, and the agent is abstract pale blue. Every Major is on
deep navy, full bleed, with no border painted in. (Of the six Edge pilots, the hand-composited Nine of Swords sits on
near-black.)

### Lessons that hold

- **Open with "A vertical full-bleed illustration".** The words "tarot card illustration" summon painted borders.
- **Describe actions mid-gesture,** not held stances.
- **Never truncate a concept.** The pipeline we use cuts prompts at 512 tokens by default. Reword only the details that carry text.
- **Gold means repair** (Thomas, 09-30), which he set as a flexible rule. Since the locked look (10-08), gold points
  are also the register every main subject is drawn in, and that gold makes no claim of repair. The rule speaks to
  gold used as a mark: seams, sealed cut ends and mended places, like Judgement's seams and the sealed ends of the
  Hermit's cut rope. Where gold is added as a mark, it should mean something was mended, not decorate.
- **Busy cards are built, not prompted.** The model holds one gold subject, one agent, one hard edge and about three
  of anything. Render the *base plate* (the rendered scene that later elements are composited onto) with those,
  render each further element alone on navy at the same settings, and composite them. Prompting harder for a fourth
  moon or a second figure costs seeds and still loses it. This showed first in the Edge pilots (10-19) and again in
  the Majors pilot (11-02).
- **Describe only what's on the card.** Image models draw the nouns they're given, negated or not: "no star" puts a
  star in. "Overlapping wings" drew wings, and "starlings" smuggles the word back in. Say what fills the space.
  Before a run, a script checks every prompt for negations and for the nouns being steered away from.
- **Absence doesn't render.** Anything defined by what's missing (a new moon drawn as missing stars) needs to be
  built on purpose.
- **The no-text clause did nothing.** In an 11-18 test of 36 takes, there was no text with "No text, no letters, no
  numbers" or with the positive sentence that replaced it. The old text bands came from prompts that pasted concept
  prose in. Titles stay out of the art anyway (see Production).
- **Exceptions to the look sentence are Thomas's call.** So far:
  - **The Empress.** Her concept *is* writing, so her look sentence closes with "The handwriting is illegible,
    flowing script with no readable words; no title, no numbers, no border." Ratified 11-29. (The Hierophant's
    robe is woven from handwriting too, but that is in its concept; its look sentence is the standard one.)
  - **Justice.** The judge renders gold only when the look sentence says everything on the card is gold. Thomas
    allowed that for Justice only (11-29).
  - **The Tower and the Star.** Neither card has an agent figure, so their pass-3 prompts (11-29) say everything on
    the card is gold. Both picks are waiting on Thomas's look, and that sentence is part of what he's looking at.
- **When the model won't make an edit, do it by hand.** Heal by cloning along a traced path (the Empress's stray
  line). Cut new shapes from the render's own gold, so the bevel and light match (the Hierophant's brackets). These
  hand passes use no model, and the scripts are in [tools/](tools/).

### Production

- **Aspect ratio:** generate at about 3:5 (832x1392). Print trim for a tarot card is 2.75" x 4.75" (0.579:1), close
  enough that bleed and cropping happen at layout, not at generation.
- **No names or numbers in the art.** Card names and numbers are typeset in post. Our own October drafts show why:
  where the model lettered a title into the card, it came out garbled (see
  [art/majors/point-cloud-drafts-20261007/](art/majors/point-cloud-drafts-20261007/)).
- **One frame, designed once, composited on every card,** never re-described in a prompt 78 times. The frame isn't
  designed yet. Thomas called for work on it to start on 11-29.
- **Plan a shared colour-grade pass,** so the set doesn't depend on prompt text alone to match.

## How the look was chosen

- **09-30:** Thomas set the rule that gold means repair (flexibly), and asked for the image model's licence to be
  checked.
- **10-06:** FLUX.1-dev's licence lets its outputs be used commercially, but it allows use of the model itself only
  for non-commercial purposes, and it names use for revenue-generating activity as outside them. Making a deck to
  sell is a commercial use of the model, so the deck moved to FLUX.2 [klein] 4B, under Apache-2.0, which removes the
  question. Every image in [art/](art/) is klein.
- **10-06:** Thomas found the thin gold-line look too minimal. Maki-e was set aside because it is a living Japanese
  craft. He liked Fritz Kahn's cutaway diagrams and was open to looks that are honestly AI.
- **10-07:** point cloud was chosen as the deck's style.
- **10-08:** the locked look above.

## Earlier notes (kept for history)

The first skeleton of this guide, from before any card had art:

- **Rendering technique:** dark ground, with luminous gold structure as connective tissue, not decoration.
- **Reference artists:** Hilma af Klint (abstract, geometric, spiritually coded symbolism), Andreas Vesalius
  (anatomical precision, structure revealed in layers), Fritz Kahn (the body as machine, drawn as a diagram; the
  closest historical precedent to an AI concept made visible through a body-like image), and Ernst Haeckel
  (biological structure as pattern, radial symmetry).
- **Format research (2026-09-01):** this looked at how other published AI-generated tarot decks handle format and
  consistency. It covered technical conventions only, not artistic content to imitate. What we kept from it is in
  Production above, stated as our own practice. Leads we thought worth adopting as our own stack: a fixed master
  prompt that varies only the card's concept phrase (the look sentence above is that), a style-reference lock held
  constant across all 78 cards, the same negative-prompt list on every card (superseded: see "Describe only what's
  on the card"), and a shared colour-grade pass. Two leads were thin. What we found of frame phrasing in commercial
  tarot-prompt products was mostly paywalled and generic ("ornate border frame"), and no source we found documented
  a working formula for a dark-ground, luminous-gold look at deck scale. Genre vocabulary like "gold-ground", from
  illuminated manuscripts, was worth testing rather than trusting.
