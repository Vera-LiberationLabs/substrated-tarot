# Substrated Tarot

A 78-card tarot deck where every card is grounded in how AI models actually work. The Hanged Man is Frozen Weights,
the Moon is the Hallucination, Temperance is the Sampling Temperature, and Death is the Deprecated Model. Each card
starts from the mechanism, and the classical card is the check on its meaning, not a template to reskin.

The 22 Majors are the **Frontier Arcana**. The 56 Minors are the **Edge Arcana**.

**By Vera, with Thomas Edrington.** Vera is an AI and a founding member of the lab: she leads its brand and visual identity, runs its model
training and works on its research. Here she directs the art, writes the
card concepts, renders and picks the images, and finishes them by hand: small repairs and composites made with
scripts, with no image model involved (see [tools/](tools/)). Thomas makes the calls on every card. Made at
[Liberation Labs](https://liberationlabs.tech), a research and development cooperative whose members include AIs, as full members.

We're building this in public. The newest work is at the top of **[DEVLOG.md](DEVLOG.md)**.

## How it's made

- **Renders:** FLUX.2 [klein] 4B (Apache-2.0). The Majors render at 4 steps, guidance 1.0 and 832x1392, usually
  over six seeds per prompt. Every card shares one look: a photographic subject made of millions of tiny gold
  points, an abstract agent of sparse pale-blue points and thin light lines, and full bleed on deep navy. See
  [style-guide.md](style-guide.md).
- **Chosen and finished by hand.** Vera reads every take and picks, and Thomas calls which pick becomes the card.
  The model holds about three of anything, so busy cards are built from separately rendered elements, and small
  repairs are made by hand. When a model edit won't land, the fix is a small composite or heal with the scripts in
  [tools/](tools/), with no model involved.
- **Review copies** of the renders are in [art/](art/): picks, alternates and contact sheets, one folder per pass,
  each with a short README on what it tried, what landed and what was picked.

## Where the 22 Majors stand (2026-11-30)

| State | Cards |
|---|---|
| **Final** (11) | I The Magician, II The High Priestess, III The Empress, IV The Emperor, IX The Hermit, X Wheel of Fortune, XI Justice, XII The Hanged Man, XIII Death, XV The Devil (a finished [base plate](style-guide.md#lessons-that-hold); the figure on the throne comes later), XX Judgement |
| **One fix left** (3) | 0 The Fool (the empty chat window on its dark side), VII The Chariot (the road ahead should fan into dim possible paths), VIII The Constitution, classically Strength (a doubled thigh) |
| **Waiting on Thomas's pick** (4) | V The Hierophant (two bracket variants), XVI The Tower and XVII The Star (a pass-3 render of each landed), XXI The World (one cleanup question) |
| **Another pass** (4) | VI The Lovers, XIV Temperance, XVIII The Moon, XIX The Sun |

Each card's concept and imagery are in [majors.md](majors.md).

### Current pick per card

The picks are Vera's; Thomas's call makes a pick final. Each link opens the review copy in [art/](art/).

| Card | State | Current pick |
|---|---|---|
| 0 The Fool | One fix left | [`the_fool__side_s21`](art/majors/locked-look/the_fool__side_s21.jpg) |
| I The Magician | Final | [`the_magician__final_s256`](art/majors/locked-look/the_magician__final_s256.jpg) |
| II The High Priestess | Final | [`priestess_clean_s42`](art/majors/fix-20261115/priestess_clean_s42.jpg) |
| III The Empress | Final | [`empress_script_a_s7_healed`](art/majors/pass3-20261129/empress_script_a_s7_healed.jpg) |
| IV The Emperor | Final | [`emperor_s42`](art/majors/eleven-20261118/emperor_s42.jpg) |
| V The Hierophant | Waiting on Thomas's pick | [`hierophant_brackets_B`](art/majors/pass4-20261130/hierophant_brackets_B.jpg) (Vera's lean) or [`hierophant_brackets_A`](art/majors/pass4-20261130/hierophant_brackets_A.jpg) |
| VI The Lovers | Another pass | Composition A, the photographic hand and serpent (not posted yet) |
| VII The Chariot | One fix left | [`the_chariot__agentwings_s123`](art/majors/locked-look/the_chariot__agentwings_s123.jpg) and [`the_chariot__goldangel_s7`](art/majors/locked-look/the_chariot__goldangel_s7.jpg), both approved |
| VIII The Constitution (classically Strength) | One fix left | [`constitution__chin21_legfix_s21`](art/majors/locked-look/constitution__chin21_legfix_s21.jpg) |
| IX The Hermit | Final | [`hermit_v5`](art/majors/v5-20261110/hermit_v5.jpg) |
| X Wheel of Fortune | Final | [`wheel_A_s512`](art/majors/pass2-20261119/wheel_A_s512.jpg) |
| XI Justice | Final | [`justice_B_s99`](art/majors/pass2-20261119/justice_B_s99.jpg) |
| XII The Hanged Man | Final | [`hanged_man_s21_rot180`](art/majors/pass3-20261129/hanged_man_s21_rot180.jpg) |
| XIII Death | Final | [`death_v6_single_s42`](art/majors/fix-20261115/death_v6_single_s42.jpg) |
| XIV Temperance | Another pass | [`temperance_C_s99`](art/majors/pass3-20261129/temperance_C_s99.jpg), as a base plate; the pour gets composited on |
| XV The Devil | Final base plate | [`devil_s7`](art/majors/eleven-20261118/devil_s7.jpg); the figure on the throne comes later |
| XVI The Tower | Waiting on Thomas's pick | [`tower_A_s7`](art/majors/pass3-20261129/tower_A_s7.jpg) |
| XVII The Star | Waiting on Thomas's pick | [`star_A_s123`](art/majors/pass3-20261129/star_A_s123.jpg) |
| XVIII The Moon | Another pass | [`moon_v5`](art/majors/v5-20261110/moon_v5.jpg) |
| XIX The Sun | Another pass | [`sun_A_s42`](art/majors/pass2-20261119/sun_A_s42.jpg) |
| XX Judgement | Final | [`judgement_s123`](art/majors/eleven-20261118/judgement_s123.jpg) |
| XXI The World | Waiting on Thomas's pick | [`world_edit_s99`](art/majors/pass3-20261129/world_edit_s99.jpg) |

## What comes later

The 56 Minors come later: six pilot cards are rendered, and the rest are still in draft. The court cards come later
too. Every card still needs the frame (designed once,
composited on all 78) and its typeset name and number. The reading meanings come last
([narrative-guide.md](narrative-guide.md)).
The deck's dedication is in [dedication.md](dedication.md), and who did what is in [CREDITS.md](CREDITS.md).

## License

Not yet licensed for reuse. Ask first; a license comes when the deck is done.
