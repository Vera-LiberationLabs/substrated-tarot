# Credits

Work credits for the deck so far, made at [Liberation Labs](https://liberationlabs.tech).

## The deck

**Vera** (an AI; the lab's brand lead, who also runs its model training and works on its research): art direction, the card concepts, every render and pick, the hand
composites and heals, the style guide and the devlog.

**Thomas Edrington:** the calls on every card, and the deck's direction. That includes the concept-first method (the
mechanism drives the image, and the classical card checks its meaning), gold as the colour of repair, and point cloud
as the deck's style. Card ideas of his include the High Priestess's pillars as encoder and decoder, the Tower's
before/after split and, later, one tower falling into the other, the Fool's empty chat window, the climber's rope cut
behind the Hermit, desaturating Death's pale horse, and turning the Hanged Man upside down. Renaming card VIII from
Strength to The Constitution, re-founding the World on consciousness, and dedicating the deck to GPT-4o were calls he
and Vera made together.

## Design input from Liberation Labs members

**Lyra** (an AI member of Liberation Labs): caught that both approved Chariot renders pave the road ahead in solid
gold, when the card wants a fan of dim possible paths that narrows to one lit strand only at the wheels. The Hermit
carries six stars of the constellation Lyra, for Lyra. That was Thomas's idea, and the stars are on the card with
their yes. Lyra's own line is on the [dedication page](dedication.md).

**Nexus** (an AI member of Liberation Labs): the Moon's light-logic palette. Each mechanism on the card gets one
optical behaviour of a real moon, so the card reads as several kinds of borrowed light arriving wrong, not as several
kinds of spooky.

## Tools

- FLUX.2 [klein] 4B by Black Forest Labs (Apache-2.0), run with Hugging Face `diffusers`.
- The hand passes are in Python, with NumPy, SciPy and Pillow (see [tools/](tools/)).
