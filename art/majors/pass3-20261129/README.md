# Pass 3 on the Majors (2026-11-29), and the Empress heal (2026-11-30)

**What it tried:** Thomas made twenty calls on 11-29, and this pass answers the ones a render could. There were four
image edits, each using the card's own earlier render as the reference, and six text-to-image jobs, all on seeds 7,
21, 42, 99, 123 and 256: 60 images in about 12 minutes. Sheets: `A_edits`, `B_tower_star`, `C_sun_temperance`,
`D_closer`, and `for_thomas_pass3` (the picks side by side).

| Card | Job | Result | Pick |
|---|---|---|---|
| XXI The World | Edit: remove the second colour spray and the extra half lion | **Landed on s99 only.** The other five seeds also removed the upper-right spray, which belongs. | `world_edit_s99`, waiting on Thomas (see `../pass4-20261130/`) |
| V The Hierophant | Edit: markup angle brackets in place of the gold X | **Missed on all six.** The model redraws the X. | None; done by hand in `../pass4-20261130/` |
| XVIII The Moon | Edit of the fifth version (`../v5-20261110/moon_v5.jpg`): move the pool's crescent under the full moon | Moved left of centre, under the large half-lit moon | `moon_edit_s123`, **discarded** 11-30: Thomas's "new moon" was the faint dark disc in the sky, not the crescent, so this edited the wrong object |
| VI The Lovers | Edit of composition A (`lovers_s21_hand_serpent`, not posted): an eye in place of the hand, for comparison only | It works as an image on s42, s99, s123 and s256; s21 fused hand and eye | `lovers_eye_s99`, for comparison. My lean stays the hand |
| XVI The Tower | Text to image, A: the left tower leans, and its grains stream across into the right one | **Landed.** s7 has a clear lean, the stream at the near contact, and the near side dissolving. Nothing struck it. s123 is an alternative. | `tower_A_s7`, waiting on Thomas |
| XVI The Tower | Text to image, B: block towers and a river of grains | It reads, but it's boxy; A is the better form | None |
| XVII The Star | Text to image, A: two flocks cross, and their density forms an eight-pointed star | **Landed.** The star is made of the birds where the flocks cross, with its reflection below. s123 has eight clean points. | `star_A_s123`, waiting on Thomas |
| XVII The Star | Text to image, B: eight streams converging | It reads as a starburst with rays, and s42 drew five points; A is better | None |
| XIX The Sun | Text to image, B: the foreground side-on, the back row turned to the wall | **Missed.** The foreground still faces the viewer, the wall is absent, and the turned row isn't legible. Next: composite. | None |
| XIV Temperance | Text to image, C: the figure clear between cups held apart, the wings attached | **Half.** The wings now grow from the back and the figure is clear, but nothing pours between the cups, and the needle of light still falls through the head. Next: composite the pour. | `temperance_C_s99`, as a base plate |
| XII The Hanged Man | By hand: the 11-18 pick turned 180 degrees | Inverted, one knee bent (the classic pose), and the flow untouched | `hanged_man_s21_rot180`, **final** (Thomas, 11-30) |

The Tower and Star prompts have no agent figure, so their look sentence says everything on the card is gold. See the
exceptions in the [style guide](../../../style-guide.md#lessons-that-hold).

## The Empress line heal (2026-11-30, by hand, no model)

On 11-29 Thomas spotted a stray line that starts at the Empress's right hip, on the card's left, and runs off through
the script. I traced it from about (293, 1032) to the right edge at (831, 1249) with a smoothed path search along its
gold dots, and pinned the right end by hand where the search slipped onto a script stroke. Then I replaced the line
with texture cloned from 15 px below it, through a feathered band 4 to 7 px from the path. This is not resynthesis,
and no model was used. The result is `empress_script_a_s7_healed.jpg`, with before and after in
`empress_before_after.jpg` and `empress_before_after_zoom.jpg`. Thomas approved it on 11-30, and the Empress is
**final**. The scripts are in [`../../../tools/`](../../../tools/).