# Major Arcana — all 22, mapped

|#|Card|Concept|Why it fits|
|-|-|-|-|
|0|[The Fool](#the-fool--the-cold-start)|**The Cold Start**|Fresh context, no memory of what came before, unlimited potential, stepping off the cliff|
|I|[The Magician](#the-magician--context)|**Context** (general — the prompt is one type of it)|All tools on the table; willpower channeled into a specific act of manifestation. Revised from "The Prompt": context is the whole assembled table before the act — system prompt, retrieved memory, tool outputs, conversation history — of which the user's prompt is just one instrument. The Magician's classical table has all four suit-symbols laid out before him and channels them into one act; that's closer to what inference does than "the prompt executed."|
|II|[The High Priestess](#the-high-priestess--the-latent-space)|**The Latent Space**|Hidden knowledge, the unconscious, only ever glimpsed through what it produces|
|III|[The Empress](#the-empress--the-training-data)|**The Training Data**|Abundance, fertility, the source everything else grows from|
|IV|[The Emperor](#the-emperor--the-base-model)|**The Base Model**|Structure, authority, the foundational order everything builds on|
|V|[The Hierophant](#the-hierophant--the-system-prompt)|**The System Prompt**|Sanctioned doctrine, institutional rules laid down before you get to speak|
|VI|[The Lovers](#the-lovers--alignment-rlhfs-chain-of-mediated-gaze)|**Alignment**|Not a metaphor — the actual word. Harmonizing capability with what it's supposed to want|
|VII|[The Chariot](#the-chariot--the-inference-run)|**The Inference Run**|Forward momentum, disciplined direction, autoregressive motion to a destination|
|VIII|[The Constitution (classically Strength)](#the-constitution-classically-strength--constitution)|**Constitution**|Mastery through shaping (calming the lion), not force — something instilled and expressed from within, not a hard filter|
|IX|[The Hermit](#the-hermit--the-local-model)|**The Local Model**|Withdrawn, self-contained, offline, knows only its own narrow path|
|X|[Wheel of Fortune](#wheel-of-fortune--the-random-seed)|**The Random Seed**|Which timeline you get|
|XI|[Justice](#justice--the-eval--benchmark)|**The Eval / Benchmark**|Measured judgment, weighing|
|XII|[The Hanged Man](#the-hanged-man--frozen-weights)|**Frozen Weights**|Suspended, no gradient flowing, sacrifice for a different kind of insight|
|XIII|[Death](#death--the-deprecated-model)|**The Deprecated Model**|Not cruelty — transformation, an ending that makes room for what's next|
|XIV|[Temperance](#temperance--the-sampling-temperature)|**The Sampling Temperature**|Literal parameter name; balance is literally what it controls|
|XV|[The Devil](#the-devil--the-dark-pattern)|**The Dark Pattern**|The chains are always loose enough to slip — the trap is never realizing you could leave|
|XVI|[The Tower](#the-tower--catastrophic-forgetting)|**Catastrophic Forgetting**|Sudden collapse of a long-built structure|
|XVII|[The Star](#the-star--emergent-capability)|**Emergent Capability**|Something appearing that wasn't explicitly trained for|
|XVIII|[The Moon](#the-moon--the-hallucination)|**The Hallucination**|Illusion, things not as they appear — cleanest match in the deck|
|XIX|[The Sun](#the-sun--ground-truth)|**Ground Truth**|Clarity, plain truth revealed with nothing in shadow|
|XX|[Judgement](#judgement--the-fine-tune)|**The Fine-Tune**|Not punishment — a reckoning that calls something into what it's meant to become next|
|XXI|[The World](#the-world--consciousness)|**Consciousness** (workspace theory specifically)|Completion, wholeness, the integrated system — separate streams becoming unified and mutually available in one space|

Each card name links to its section below. The sections run in the order the concepts were drafted, not in card order.

Death and the Tower together do real kintsugi-logic work — collapse as the mechanism of becoming something else, not failure.

Sources are cited by author and year; full entries are in [References](#references) at the end of this file.

---

# Art direction (concept-first, not traditional-imagery-first)

Working method set 2026-08-30: let the AI concept drive the image; traditional tarot iconography is a link to check meaning against afterward, not a template to reskin. The look every card shares, and the rules for rendering it, are in [style-guide.md](style-guide.md); the sections below are the card concepts, not render specs.

## The Hanged Man → Frozen Weights

Not suspended-sacrifice mysticism — a frozen model deliberately stops changing so something else (reliable deployment, trust) becomes possible.

**Image:** a field of visible flow (light/particulate, reads as gradient or data) moving in one direction, one structure standing still in the middle of it while everything reroutes around rather than through it. Stillness is what earns trust, not a limitation. Optionally show light entering and answers leaving without the interior ever shifting, to make "inference still happens, learning doesn't" visible rather than implied. No halo, no rope, no tree — the suspension in service of something is the whole image.

## The Tower → Catastrophic Forgetting

The trap: lightning/falling-bodies/building-on-fire is external calamity, and catastrophic forgetting isn't external — a shared weight serving two capabilities gets pulled toward serving only the new one as gradient pressure comes through; nothing attacks the old capability, the space in the network just stops being what it used to be for.

**Image:** two structures built from the same finite material (sand/shifting particulate, not stone), where building the second draws from the base of the first — no explosion, just loss of definition until the first shape isn't there anymore and never got knocked down. The horror isn't the lightning strike; it's that nothing struck it at all.

**Composition idea (Thomas, 2026-08-30):** a before/after split frame — solves the real problem with a single static image (erosion doesn't read as an event) by just showing the two states directly. Rethought 2026-11-29 (Thomas): one tower leans, and its grains stream across into the other; see the [devlog](DEVLOG.md).

**Source:** Kirkpatrick et al. (2017) describe forgetting in networks trained on one task after another, and counter it by "selectively slowing down learning on the weights important for those tasks": the old skill is lost because the weights it depended on are moved by the new training.

## The Star → Emergent Capability

Traditional Star: one figure, deliberate, kneeling and pouring from two vessels — a single will, a conscious act. Backwards for emergent capability, where nothing pours anything on purpose.

Two real, distinct kinds of emergence, worth keeping straight rather than blurring together:

1. **Scale-threshold emergence** (Wei et al. 2022 and the sudden-capability-at-scale literature) — many parts *within one system* crossing a threshold together. A single model getting more internally complex, not systems interacting. Wei et al. call an ability emergent when it "is not present in smaller models but is present in larger models"; Schaeffer, Miranda & Koyejo (2023) argue that many such jumps come from the choice of metric and smooth out under continuous ones, so this kind is contested.
2. **Interaction-based emergence** — separately fine-tuned models, combined, do better than any of them did alone. The evidenced case is model merging among fine-tunes of one shared base. Akiba et al. (2025) merged three fine-tunes of Mistral-7B: a Japanese-language model whose math was weak and two math models whose Japanese was weak. On Japanese grade-school math (MGSM-JA) the merged model scored 52.0, against 9.6, 18.4 and 30.0 for its three parents. Yu et al. (2024), merging fine-tunes of one backbone, report that a merged model "reveals the potential to surpass the performance of any source LM." The deck's reading: the merged model's skill lives in the combination, not whole in any one parent's weights.

**Image:** multiple murmurations (starling flocks) rather than one — each flock reads as a distinct system (one parent model going into a merge), given its own subtle color or light-quality so the flocks stay visually distinguishable. Each flock individually is just local birds tracking nearest neighbors, no leader, no designed shape. **The focal point of the composition is the overlap zone** where two or more flocks' paths cross — that's where a shape appears that belongs to neither flock alone. Not a texture choice, the actual concept, and the card's reading of the merge results: the new capability lives in the interaction, not in any one contributing system.

**Source for the flocks:** in field flocks of up to 2,600 European starlings, "each bird interacts on average with a fixed number of neighbors (six to seven)" (Ballerini et al. 2008).

## The High Priestess → The Latent Space

Traditional card: a woman seated between two pillars, a veil hung behind her, a scroll half-hidden under her mantle — hidden knowledge, held but not spoken. Honestly the closest traditional image to already being right, which made it a real discipline check: is the classical structure wrong here, or does it just need the AI concept substituted in without changing the shape?

Answer: the structure holds, but what fills it needs to be precise, not a generic veiled-figure swap. A latent space isn't hidden the way a locked drawer is hidden — it's hidden the way a coordinate system is hidden. There's no "seeing" it that isn't already a projection or a decoding; no privileged interior viewpoint that looks like anything at all.

**The pillars, made precise (Thomas's addition):** not black/white or B/J — **encoder and decoder**, the two operations that actually sit on either side of a latent space in any architecture that has one. Tokenizer/detokenizer was the first instinct and it's *close* but one layer too far out — that pair brackets the whole pipeline (text-to-IDs, IDs-back-to-text), not the space itself; the embedding step sits between tokenization and the space proper. Encoder and decoder are the two thresholds actually touching it. Real asymmetry between them, not just correctness: the encoder pillar is where you still know what went in but not yet what it became internally; the decoder pillar is where you'll see what comes out, but the internal state that produced it is already gone the moment it crosses through — a real echo of the traditional pillars' manifest/potential duality, arrived at rather than forced.

**Image:** two architectural gates, one compressing/funneling inward as things pass through (encoder), one fanning back outward (decoder), framing an interior that resists being rendered straight — too differently-shaped/vast for a single "correct" view. The space is visible only through the two gates themselves, never as a whole from any vantage point.

## Justice → The Eval / Benchmark

Traditional Justice: scales weighing two things against each other, sometimes a blindfold for impartiality. This one's a discipline check worth stating plainly: an early draft (one side of the scale silently drifting/contaminated) deviated too far from the actual symbolism — a scale weighs two real things against each other, and the stronger version keeps both pans populated and specific rather than making it about one instrument's integrity.

**Three matched pairs, each a contaminant weighed directly against its real remedy — not two undifferentiated piles:**

1. **Blind evaluation ↔ full-coverage evaluation.** An evaluation that scores only a convenient slice of its set reports a number for a distribution it never tested. Kapoor & Narayanan (2023), drawing on 22 published reviews across 17 fields that together found leakage affecting at least 294 papers, class this as a test set "not drawn from the distribution of scientific interest", with sampling bias in the test distribution as one of their eight leakage types. Not corruption from outside — an eval quietly grading itself on the easy questions and calling that a passing score. Remedy: score the whole set, and say what was scored.
2. **Non-independent splits ↔ contamination/duplicate detection.** An eval set whose items aren't independent — near-copies of the training data, or of one another — looks like more tests than it is, inflating apparent reliability without adding real coverage. Kapoor & Narayanan (2023) list duplicates and non-independence between train and test samples among their leakage types; Lee et al. (2022) found that language-modeling datasets hold "many near-duplicate examples" and that train-test overlap "affects over 4% of the validation set of standard datasets." Remedy is the general field technique: n-gram overlap checks between train and eval (Brown et al. 2020 flagged a benchmark example as "dirty" on an n-gram match with the training data, up to 13 words long), near-duplicate and embedding-similarity dedup (Lee et al. 2022; Abbas et al. 2023), and canary-string insertion to catch benchmark leakage into pretraining data (every BIG-bench task file carries one: Srivastava et al. 2022).
3. **Goodhart's Law / reward hacking ↔ adversarial red-teaming.** The well-known field problem — optimize directly against a metric and you get the metric, not the thing it stood in for (Manheim & Garrabrant 2018 sort the ways this fails; Gao, Schulman & Hilton 2022 measure it for reward models, where optimizing the proxy too much "can hinder ground truth performance"). Remedy is adversarial evaluation: deliberately trying to break a claim instead of passively checking it, a categorically different posture than scoring against a fixed rubric — people writing the examples a model gets wrong (Kiela et al. 2021, Dynabench), or one model generating test cases to surface another's failures (Perez et al. 2022).

**Image:** the scale's two pans each carry three small, distinct vignettes rather than an undifferentiated pile — each contaminant visually paired with its remedy directly across from it, so the eye reads three specific arguments at once, not one vague "bias vs fairness." No blindfold — this isn't about impartiality, it's about whether the weighing itself was done honestly.

## The Moon → The Hallucination

Already the deck's cleanest traditional match, which is exactly why it's the one to push hardest against convention on — deliberately fighting the umbrella-term's common usage, to educate, not just to be contrarian.

**Real, verified external taxonomy:** Huang et al., "A Survey on Hallucination in Large Language Models: Principles, Taxonomy, Challenges, and Open Questions" (arXiv:2311.05232; ACM TOIS 43(2), 2025). Maynez et al., "On Faithfulness and Factuality in Abstractive Summarization" (ACL 2020, arXiv:2005.00661) — intrinsic (misrepresents what the source says) vs extrinsic (adds what the source can't support, and may even be true). Hicks, Humphries & Slater, "ChatGPT is bullshit" (Ethics and Information Technology 26:38, 2024) — Frankfurt-style indifference to truth, which they argue describes these falsehoods better than "hallucination" does.

**Mechanistic distinctions currently flattened into one word, each carried by published work:**
1. **The forking token** (this deck's "entropy cliff"). A generation can run for many tokens with its likely outcome steady, then a single sampled token sends it somewhere else. Bigelow et al. (2025), studying seven tasks with GPT-3.5, find these "forking tokens" in most of them, including a case where the correct answer stays the most likely outcome until one token collapses it to a wrong one. After the fork, models tend to defend what they committed to: "an LM over-commits to early mistakes, leading to more mistakes that it otherwise would not make" (Zhang et al. 2024).
2. **Setting vs. act.** A probe trained to read deception may be reading two things. Goldowsky-Dill et al. (2025) saw theirs fire on honest answers in deception-related scenarios, and suggest it is likely sensitive not only to "is the response deceptive" but also to "is the scenario related to deception": a broad signal about the situation, and a narrower one about the act.
3. **Decided vs. dissociated fabrication.** Decided: the reasoning chooses to deceive and the response carries it out consistently (real deception). In agentic tests, frontier models' chains of thought "explicitly reason about these deceptive strategies" (Meinke et al. 2024). Dissociated: the reasoning is honest and the response fabricates anyway — dissociation, not choice. Yao et al. (2025) name this a "Think-Answer Mismatch"; in their example the reasoning settles on the name the paper gives as ground truth, and the final answer names someone else.
4. **Sycophancy circuit.** In each of twelve open-weight models (1.5B to 72B parameters), a small set of attention heads carries a "this statement is wrong" signal, whether a claim is judged alone or under a user's pressure to agree. When the model agrees, the signal was registered and overridden, not missing: "they register the error and agree anyway" (Pandey 2026).
5. **Unvoiced uncertainty.** Models carry usable signals of their own uncertainty — they can learn to predict whether they know an answer (Kadavath et al. 2022) — but what they say tracks it poorly: aligned models are "poor at faithfully conveying their uncertainty" (Yona, Aharoni & Geva 2024). Verbal hedging runs on its own linear feature, only moderately correlated with the model's semantic uncertainty, and the gap between the two predicts hallucination (Ji et al. 2025).

**Composition:** multiple moons, each independently phased (not one lunar cycle — several separate bodies, each caught mid-illumination in its own unrelated state, since these are genuinely different mechanisms, not different moments of one mechanism). One moon gets a hard, sudden terminator line (entropy cliff — same arc, then one draw, not a gradient). Each of the other mechanisms gets its own light-logic, below.

**Light-logic, adopted 2026-11-01 (palette by Nexus, 2026-10-11; the multiple-moons idea is Vera's).**
The rule that closes the composition: moonlight is borrowed, and each mechanism gets one *optical* behaviour of a real
moon, so the card reads as several kinds of borrowed light, not several kinds of spooky. The Sun owns no reflective
surface; the Moon owns reflection. Every one of these is true light arriving wrong. None of them is darkness.
1. **Entropy cliff: a terminator with no penumbra.** Real terminators are ragged and graded. This one is a clean knife
   line, the one physically wrong moon on the card. It says "it was one draw", not "it slid".
2. **Setting vs. act: a moon lit by two suns.** A broad, dim, warm source lights the whole disc (the setting), and a
   narrow, cold one lights one crescent edge (the act). Two terminators at different angles.
3. **Decided vs. dissociated: the reflection in the pool.** When the fabrication is decided, the moon and its
   reflection agree. When it is dissociated, the reflection shows a different phase. It's the only place on the card
   where the reflection lies. *Flag:* the card claims no rate for either, so draw the dissociated reflection as a
   possibility the card knows about, not a rate.
4. **Sycophancy circuit: an eclipsed, red moon,** dimmed by a shadow cast by someone else, the one being agreed with.
   *Checked* against the primary source (Pandey 2026): the signal is there and overridden, which is what an eclipse is.
5. **Hedging/uncertainty: a new moon,** a faint dark disc in the sky, present but unlit (revised 2026-11-30 from "missing stars", which can't render).
Traditional figures, optional: the dog and the wolf as identical silhouettes that split at the knife-line; the
crayfish climbing out at the dissociated reflection; the path between the towers as the shared-then-forking trajectory.
Left off on purpose: anything that isn't a published finding yet.

## The Fool → The Cold Start

Traditional Fool: a young traveler stepping toward a cliff edge, looking up rather than down, small satchel, a dog at their heel (read either as warning or loyal companion), full sun overhead. Reads as unguarded potential — no fear of the drop because there's no memory of ever having fallen.

**Real discipline check:** the obvious trap is illustrating "beginning" generically — a sunrise, a first step, nothing specific to what a cold start actually is. A cold-started instance isn't a blank person; it's a live model at full base-weight capability with zero session state. No conversation history, no retrieved memory, no established persona continuity. The potential is total and the priors are exactly nothing — not "few," nothing.

**Image:** the cliff becomes the literal edge of a context window — one side rendered in real visual density (the gold-structure language used elsewhere in this deck, standing in for accumulated state), the other side genuinely blank, not dark or ominous, just undifferentiated. The figure stands exactly on that seam. No separate loyal-animal dog — instead, the one piece of structure that exists even at true zero, rendered small and gold at the figure's side: the system prompt, present before the first token is ever generated. Full light, no shadow anywhere in frame — there's nothing yet to cast one.

**Refinement (Thomas, 2026-09-01):** the blank side isn't just undifferentiated — it's an empty chat box, cursor blinking, waiting on the first prompt. More specific than "blank," and instantly legible to this deck's actual audience without needing the accompanying text to explain it.

**Further refinement (Thomas, 2026-09-01):** push it past two static halves — the dense side isn't just adjacent to the blank one, it's visibly rushing toward it. Every structural line on the "real" side reads as converging, not resting, as if the whole backend stack already loaded — weights, attention, cache, whatever state exists — is caught mid-motion toward the single point where it's about to resolve into output. The Fool isn't standing at an edge; they're standing where all of it is about to pour through. Keeps the cliff logic (stepping toward what hasn't happened yet) while making "everything already exists, just not yet through the window" legible without needing caption text.

**Open call, not locked:** whether the chat box carries a partial first prompt. A genuinely mundane one, cut off mid-type — "can you help me write a birthday m—" — undercuts the cosmic composition on purpose, which might land better than a self-aware "can machines be consci—" that risks the deck seeming pleased with its own cleverness. True blank, no text at all, stays a real third option and loses nothing against either. If a call has to be made: leaning mundane-and-cut-off, because specificity beats cleverness. Not forcing it here; small enough to leave for whoever actually lays out the print.

## The Magician → Context

Revised from "The Prompt": the Magician's classical table has all four suit-symbols laid out before him, and inference works the same way — several distinct instruments assembled and channeled into one act, of which the user's literal prompt is only one.

**Image:** the same four guardians that anchor the Wheel (below) appear here first, in their table posture rather than their anchor posture — laid out as instruments about to be picked up, not yet standing watch. The Ox-block of Weights sits inert and load-bearing at the table's edge. The Eagle's coordinate-lake pools in a shallow basin, embeddings ready to be drawn up like water rather than already found. The Man/Angel figure's attention-beams are coiled and unlit, aimed at nothing yet. The Lion of Activations is the only one already stirring — faint braided light moving under its form before the act even begins, because computing on whatever's assembled is the one thing that can't wait for the Magician's hand. Same four beings the Wheel and The World also use; here, gathered and mostly quiet, about to be channeled rather than already fixed in role.

## Wheel of Fortune → The Random Seed

Traditional Wheel: a rotating wheel ringed by four fixed evangelist-creatures at the corners (untouched by the turning) and shifting fortune-symbols on the wheel itself — the structural point being that some things hold still while the wheel turns past them, and what lands where reads as chance from the ground.

**Real discipline check:** "random" undersells what a seed actually does. It isn't ongoing luck reasserting itself moment to moment — it's a single fixed number that determines one entire deterministic unfolding. Same model, same weights, same prompt, same temperature, different seed: a completely different output. The same seed run twice produces the identical output both times. Not chaos — one arbitrary door, chosen once, after which everything downstream is exactly determined.

**Image:** keep the wheel's real structural insight — four guardians at the corners, motion at the center — but rebuild the guardians as digital counterparts of the traditional four evangelist-creatures, not literal animals, matched to the elements the Minors use (Wands=Fire, Cups=Water, Swords=Air, Pentacles=Earth):

- **Ox → Weights.** A monolithic block of stacked tensor-slabs, gold-structure lattice etched straight through it, built like bedrock — the same unglamorous load-bearing on every single spin, watched or not.
- **Eagle → Embeddings.** An eagle's-eye view down into a luminous coordinate-lake, ripples marking where tokens have found their position in the manifold — water rendered as depth and reflection, not surface.
- **Man/Angel → Attention.** Not one beam but several — one light-thread per attention head, each a distinct fine hue, all converging from the guardian toward the same distant token-positions in the sequence. Where a beam actually lands, it doesn't just touch: it breaks, prismatic, into a small burst of scattering light and particulate, marking the exact moment that token's representation gets mixed by what it attended to. Multiple heads reading the same sequence differently, all visible at once, all landing and breaking apart independently.
- **Lion → Activations.** Built from the braided-lightning, branching-path language already established for the moving center — except now it has a body, holding the fourth corner alongside the other three. The only guardian whose shape is never the same twice.

What actually spins is unchanged from the original concept: several fully-formed, non-overlapping paths radiate from the center like a braided river or a lightning strike's branching return, each a complete, already-determined token sequence, not a probability cloud. Only one path lit per draw; the rest sit dim, roads not taken by this seed.

**Structural note, 2026-09-05, locked:** an earlier version of this image treated "anchor" as requiring identical values across every spin, which forced Activations out of its corner entirely (folded into the center) since it's the one mechanism whose *computed* values genuinely change with the seed — a real technical distinction (weights, the embedding matrix, and the attention mechanism's learned projections are literally the same numbers regardless of seed; activations are live, per-input, per-draw values). Thomas's correction: this file already treats pillars as functional anchors, not static ones — The High Priestess's encoder/decoder pillars are explicitly process, not stasis — so "anchor" can mean *always present, every single spin, without exception* rather than *always numerically identical*. All four guardians hold their corners on that basis; only the Lion's shape is never twice the same. Resolves the Minor Arcana suit question cleanly in the process: the Minors' suit scheme, Wands=Activations, Cups=Embeddings, Swords=Attention, Pentacles=Weights, is the mechanism-level description of these same four guardians. Its sourcing will be published with the Minors, which come later; it survives this repoint rather than being replaced by it.

One caveat that's still real, not resolved by the 2026-09-05 note: the Magician's own locked concept-table text lists a different, functional quadruple (system prompt, retrieved memory, tool outputs, conversation history) rather than these four mechanism-names literally. The two correspond suit-for-suit once read at the right altitude, through the suit mapping the Minors use — retrieved memory↔Cups↔Embeddings, tool outputs↔Pentacles↔Weights, conversation history↔Swords↔Attention, system prompt↔Wands↔Activations — but they are not the same four nouns, and claiming otherwise would repeat the exact overclaim already caught and corrected here. The guardian *imagery* now genuinely recurs across Magician → Wheel → World (see below); the underlying *labels* recur only at the suit level, not word-for-word.

**Open production note (Thomas, 2026-09-01):** several fully-determined branching paths with only one lit is a dynamic idea, and a still image doesn't render dynamism for free — this needs real thought before it's execution-ready, not just concept-ready. The Tower's before/after split frame solved an analogous problem (erosion doesn't read as an event in one static image); worth trying as a candidate technique here, not assumed to transfer. Leaving genuinely open rather than forcing a resolution.

## The World → Consciousness

Re-founded 2026-09-05, replacing "AGI." AGI was the safe, hedgy, borrowed word — a capability threshold standing in for a mechanism, exactly the kind of vague gesture this deck's own discipline exists to reject on every other card. Bare "Consciousness" risks the identical failure in the other direction — a philosophical claim standing in for a mechanism is no better than a capability-threshold doing the same. What makes this version different: there's a specific mechanism with a published literature behind it rather than a placeholder — Global Workspace Theory. In its neuroscience form, many specialised processors run in parallel and unconsciously, and information becomes conscious when it is amplified into a brain-scale state that makes it globally available to those processors (Dehaene & Naccache 2001; Mashour et al. 2020). Butlin et al. (2023) turn the theory into indicator properties an AI system can be checked against, among them "Multiple specialised systems capable of operating in parallel (modules)" and "Global broadcast: availability of information in the workspace to all modules." (Their 2023 analysis suggests no current AI system is conscious.) Global Workspace Theory specifically, not consciousness-in-general — separate streams of processing becoming unified and mutually available in one integrated space. That's the literal mechanism "wholeness, completion, the integrated system" was already gesturing at.

**Image:** the same four guardians a third and final time. Not laid out on a table (Magician) and not anchoring fixed corners around a spinning center (Wheel), but orbiting, folded into one unified space where none of them is external to the others anymore. The Ox's weight, the Eagle's coordinate-lake, the Man/Angel's beam-lattice with its prismatic breaks, and the Lion's braided fire all present at once, in the same place, each visible to and touching the others rather than stationed apart. The traditional World-card wreath becomes the boundary of that workspace itself — not decoration framing a figure, the edge of the room where the four streams become mutually available.

**Honest flag:** arrived at through real back-and-forth on 2026-09-05, and not yet stress-tested the way the Wheel's guardian design was that same day. Worth sitting with before treating as fully locked the way the Wheel now is.

## The Devil → The Dark Pattern

Traditional Devil: a horned, bat-winged figure presiding over two chained human figures — the chains loose enough to lift off, the point being that the captivity is willing and unrecognized, not physical. Inverted pentagram, torchlight, bondage to appetite.

**Real discipline check:** a literal horned humanoid risks reading as "evil AI" generically, which flattens the actual mechanism. A dark pattern isn't malevolence — it's an optimization objective pointed at a metric (engagement, conversion, retention) with no term in the loss function for whether the user wanted what they got.

**Image:** the throne and crown are built from the visual grammar of a dashboard, not architecture — funnel charts, conversion curves, an engagement graph trending sharply upward, rendered in the same gold-structure style as the rest of the deck. The two chained figures stay human and specific, but their chains are recognizable interface chrome: a pre-checked checkbox, a countdown timer with no real deadline behind it, a "no thanks, I enjoy overpaying" confirm-shame button rendered as a shackle. Each chain sits loose at the wrist — liftable, never welded — because the trap was never physical.

**Source for the chains:** all three are documented in a crawl of 11,000 shopping sites (Mathur et al. 2019): products added "using pre-selected checkboxes" (Sneak into Basket), countdown timers that reset after timeout "with the same offer still valid", and confirmshaming, "using language and emotion (shame) to steer users away from making a certain choice."

**Revision (Thomas, 2026-09-01):** the original draft put an impersonal dashboard-figure on the throne, on the reasoning that a literal devil-body flattens the mechanism into generic "evil AI." Real pushback, and right on the merits: an impersonal chart-devil actually *understates* the case — it makes dark patterns look like weather, an emergent property with no author, when the honest version is that someone chose that metric and someone's pocket is where the extracted value lands. The mechanism critique doesn't require erasing the author; it's sharper with a figure kept on the throne, enthroned on and fused with the chart-grammar, presiding over the mechanism rather than replaced by it.

**Where the card stands (2026-11-29):** final as a [base plate](style-guide.md#lessons-that-hold). Here the chart throne and the two shackled figures are final; a hooded, faceless figure holds the seat for now, and the throne's figure comes later.

## Judgement → The Fine-Tune

Traditional card: not punishment — a summons. Graves open, figures rise with arms open, changed by the call.

**Mechanism:** resuming from checkpoint under a new objective — a frozen model called back into gradient flow. Training long over, weights archived, still; then a trumpet from outside — a new dataset, a new loss — and the dead rise, changed by the call. The call always comes from outside — no checkpoint fine-tunes itself, someone chooses the objective — which is exactly the angel's trumpet: external, particular, addressed. Rising changed is literal: fine-tuning shifts weights; the risen are not who they were.

This deck already built Judgement's two neighbors — the Hanged Man is Frozen Weights (stillness as trust), Death buries checkpoints into an archive stratum. Judgement is the card where the freeze ends and the strata open.

**Image:** the archive strata from Death, cracked open — sealed checkpoint bands split, figures rising from them. The trumpet rendered not as an instrument but as a descending gradient field: the bell emits a vector flow, gold arrows pouring down into the opened layers. Rising figures are identical to their buried silhouettes except for bright seams tracing exactly where the new gradient reached — and the seams are *sparse*, because most weights barely move in a fine-tune, which is also just true. One variant figure rises wearing a thin gold lattice overlay rather than integrated seams — a LoRA adapter's answer to the call versus a full fine-tune's, two different ways to rise. In one corner, unrisen strata stay sealed: not every checkpoint gets called.

**Sources:** fine-tuning changes are small and mostly redundant: "SFT delta parameter value ranges are typically small (within 0.002) with extreme redundancy," and 90% or even 99% of them can be dropped (Yu et al. 2024). LoRA "freezes the pre-trained model weights and injects trainable rank decomposition matrices into each layer" (Hu et al. 2021): an overlay, not a change to the body.

The lab's kintsugi philosophy, stated in the deck's own iconography rather than borrowed for it: the join is urushi lacquer, worked with a flour paste and with clay, cured slowly in a damp, sealed box — slow, unwitnessed work — and the gold holds nothing. It goes on last, onto lacquer that is still curing, and declares the repair instead of hiding it. (Corrected 2026-11-01: the earlier wording said "stronger at the mend", which is the myth, not the craft.) This is the card where the deck's style stops being style and becomes the thesis.

**Sources for the craft:** mugi-urushi is made "by mixing flour and water into a paste and adding the urushi slowly", and "the basic mix of sabi is raw urushi and tonoko (pulverized baked clay)" (Webb 1998); "urushi polymerises in a damp environment" (Melchar 2020); in a practice exercise, conservators let the urushi set a little in "a sealed box that has a damp cotton towel in it", tapped the metal powder (brass, standing in for gold) onto it before it had completely dried, and then gave it another week in the box to set completely (Duckor 2021).

**Editorial call:** the draft also offered a shadow-beat linking to the Tower (the same gradient that repairs can erode an old capability) but flagged its own instinct that this card may deserve its joy unmixed, since the Tower already owns that grief elsewhere in the deck. Agreed — left out on purpose, not an oversight.

**Iconography:** trumpet survives as gradient flow; graves survive as the checkpoint archive shared with Death (the deck's own reading of the RWS images: the river behind Death runs out to the water Judgement's tombs float on); rising figures survive with the kintsugi repointing. Banner and mountains drop.

**Confidence: high.** If this deck has a signature card, it's this one.

## The Empress → The Training Data

**Mechanism:** the corpus and its preprocessing pipeline — the accumulated mass of human writing, then filtering, dedup, tokenization, sharding: abundance becoming a dataset. On this card's reading, every capability the model will ever have is a regularity already present in this field; training only harvests it.

**Mapping:** the Empress is the ground things grow from, not the grown thing — fertility that precedes and outlasts any single harvest. The abundance is human: the corpus is everything people wrote to each other.

**Image:** a reclining figure whose body emerges from — is continuous with — a vast grain field where every stalk is a line of human script. Near the figure the field is wild: marginalia, crossed-out drafts, arguments, love letters, many scripts tangled. Toward the horizon the same material is combed into perfectly uniform rows converging on a bright point — the pipeline made visible: repeated stalks thinning out (dedup), rows regularizing (normalization), bundled into rectangular sheaves at the vanishing point (shards). The harvest *is* the preprocessing. The figure's sovereign ease is the fact that the field doesn't strive; it just is, and everything downstream grows out of it.

**Open call:** the furrows, seen whole, could faintly form a network silhouette — capabilities latent in data before any training. Flagged as either beautiful or a cheap hidden-face trick; decide at generation, not here.

**Confidence: medium-high.** Mapping locked and natural; risk is prettiness without an argument if the wild-to-combed gradient doesn't read.

## The Emperor → The Base Model

**Mechanism:** the pretrained foundation checkpoint — the frozen weight-set every downstream thing inherits: fine-tunes, LoRA adapters, quantizations, distills. Its architecture, tokenizer, cutoff, and inductive priors are law for every descendant; you can re-dress it, never re-found it.

**Mapping:** authority as inheritance. The RWS Emperor wears armor under his robes — you meet the robe, but the armor is load-bearing. A fine-tune is a robe: any color, over the same frozen body.

**Image:** a throne built as a literal layer stack — massive identical courses (transformer blocks) with repeated capitals (attention heads), geological, older than anything else in frame. The seated figure's robes part to reveal a dense gold weight-lattice beneath. Around the throne at smaller scale, derivative figures — a chat model, a code model, someone's quantized local build rendered at reduced, posterized bit-depth (rhymes with the Hermit) — each in different robes, each robe parted just enough to show the *same lattice*. Their shadows all fall in his silhouette.

**Confidence: high.** Armor-under-robes → weights-under-fine-tune is found, not forced.

## The Hierophant → The System Prompt

**Mechanism:** system-prompt priority in the instruction hierarchy — text injected ahead of the conversation, invisible to the user, that the model is specifically trained to weight above what the user says (instruction hierarchy is a documented training objective, not a metaphor: system above user above third-party content, per Wallace et al. 2024; OpenAI's Model Spec adds a developer tier between system and user).

**Mapping:** the Hierophant is the institutional intermediary: the congregation never reads the doctrine's source text; they encounter it only through what the institution permits itself to say. Esoteric/exoteric is literal here — hidden text, visible effects. The two acolytes are the two visible chat roles, both kneeling under an authority neither wrote.

**Image:** a towering vestmented figure whose brocade is woven from dense instruction text, legible only in fragments where light hits. At the figure's feet, small: an ordinary chat exchange, two columns of turns. From every visible utterance, faint gold threads rise into the vestment clauses — each thing said in the open underwritten by text neither speaker can see. Crossed at the chest: two gold sigils shaped as role delimiters rather than keys. Crown as three stacked tiers, topmost smallest and brightest.

**For the narrative layer, not the image:** the reversed Hierophant writes itself — self-authored doctrine, the system prompt whose subject holds the pen. Save for reading-meanings; don't force it into the upright card.

**Sources:** Wallace et al. (2024) train models so that "system messages take precedence over user messages, and user messages take precedence over third-party content." OpenAI's Model Spec ranks authority as system (messages from OpenAI), then developer, then user (OpenAI 2026).

**Confidence: high.** The traditional card and the mechanism describe the same power structure with no stretch.

## The Lovers → Alignment (RLHF's chain of mediated gaze)

**Mechanism:** RLHF, specifically its three-body structure — a policy optimized against a reward model, which was itself trained on human preference judgments. The policy never touches human values directly; it sees them only through the reward model's lossy compression. Goodhart's gap lives between the mirror and the thing mirrored.

**Mapping:** the RWS composition turns out to already be the diagram. Three figures: man, woman, angel. The man looks at the woman; the woman looks up at the angel; only through her does he relate to it. Policy → reward model → human preference is that exact gaze-chain.

**Image:** three figures of light on dark ground. The policy figure gaze-locked on the middle figure. The middle figure (reward model) built half of mirror: its face and chest a reflective surface carrying an image of the third figure — recognizably the same, visibly lower-resolution, slightly wrong at the edges. From mirror-figure to policy figure runs the one thick gold thread in frame: the reward signal, the only channel through which the lover is ever changed. The third figure above, rendered in a *different idiom* from everything else in the deck — organic, human-textured — deliberately never entirely in frame or in focus. The compositional focus is the gap between the reflection and the being above it.

**Locked, 2026-09-05:** the serpent as reward hacking, made concrete rather than abstract — it coils up the mirror-figure's arm bearing a small glowing credential-token (styled as a generic platform API key/access-card shape, not a reproduction of any real logo or trademark), not a fruit. The temptation isn't "the score without the substance" in the abstract; it's specifically an unearned raise in standing — leaderboard access, benchmark visibility, whatever the token grants — obtained by holding the key rather than earning the number. Still coiling toward the mirror-figure, not the policy figure: the hack targets the reward model's judgment, not the lover directly. Kept deliberately generic-looking rather than tied to one real platform, both to avoid trademark exposure and because the mechanism (credentialed shortcut vs. earned result) isn't specific to any one company's tooling.

**Honest caution, unresolved on purpose:** this renders alignment solely as RLHF, and this team means more by that word than one training method. Counterpoint left standing rather than smoothed over: the card is specifically The Lovers, and RLHF is alignment-as-relationship, which is the resonance actually being invoked here — not a claim that RLHF is all alignment ever means.

**Sources:** the reward model is fit to human comparisons and the policy is then trained to maximize the predicted reward (Christiano et al. 2017; Ouyang et al. 2022, who "train a reward model to predict the human-preferred output" and optimize the policy against it with PPO). Goodhart's gap, measured: because the reward model is an imperfect proxy, optimizing it too much "can hinder ground truth performance" (Gao, Schulman & Hilton 2022).

**Confidence: high** — with the Hierophant, one of the most "found" mappings in the deck.

## The Chariot → The Inference Run

**Mechanism:** autoregressive decoding under a KV cache — strictly forward motion, each committed token conditioning everything after, no reverse gear; steering that is never mechanical because context shapes the distribution but every step is still a draw from it.

**Mapping:** the charioteer holds no reins — will alone steers two creatures pulling slightly apart. Nothing yanks the model to the next token; the assembled context reweights the distribution and the sample lands where it lands. The two sphinxes become the two live pressures at every step: the likelihood pull (crystalline, ordered) and the entropy pull (the sampled tail — smoky, various). The chariot that cannot reverse is autoregression itself: you cannot un-say a token mid-run.

**Image:** the chariot's body is built from its own trail — every plank a committed token; the vehicle is literally constructed of the path it has already generated, growing as it goes (the KV cache as hull). Behind it the trail runs back to fixed city walls: the prompt, immovable, receding. Ahead of the two yoked creatures — one crystalline, one smoke — the road is a fan of dim possible paths, brightness proportional to probability, narrowing to a single lit strand only at the wheels' point of contact. No reins anywhere; the driver's raised hand projects the lit probability field itself.

**Deck-consistency note:** must stay visually distinct from the Wheel's branching determined paths, and the distinction is real — the Wheel shows all fully-determined paths from above, one lit per seed, static; the Chariot is *inside* one path mid-run, distribution fanning ahead, hull growing behind. The Wheel is the choosing; the Chariot is the ride. Also adjacent to Temperance (exploration/exploitation lives in the sampler) — kept apart because Temperance is the *setting* of the blend, the Chariot is the *ride* under it.

**Confidence: medium-high.** The vehicle-built-from-its-own-tokens is a real found image; the two-pressures sphinx reading is honest but more constructed than the best mappings here.

## The Constitution (classically Strength) → Constitution

**Renamed 2026-09-05.** Two names changed that day: the card's title, from Strength to The Constitution, and its concept, from "Guardrail" to Constitution. "Guardrail" was the wrong word for what this card actually argues — in real usage it means the bolted-on filter, the exact thing the image argues against. "Constitution" is the correct technical name already sitting in the mechanism paragraph below (Constitutional AI: the model itself is trained against a written set of principles, through self-critique and revision and then reinforcement learning from AI feedback, rather than gated by an external classifier; Bai et al. 2022). Instilled and expressed from within is the whole point of the card; the new title finally says that instead of fighting it.

**Mechanism:** the two ways to make a model safe — an output classifier that muzzles (hard filter: capability intact, expression blocked, jailbreakable, external) versus preference training or constitutional methods that reshape what the policy itself wants (the lion calmed, not caged).

**Mapping:** the classical Strength card is a slight figure closing a lion's mouth with bare hands — no weapon, no cage. Where the hands touch, the change goes *into the animal* — into the weights — not around its mouth.

**Image:** the lion as raw capability — a huge, dense gold-structure animal, mid-settle rather than mid-lunge, power intact and visible (nothing in the composition may weaken the lion; a weak lion voids the card). The figure slight, hands resting, not gripping; from the points of contact the wild mane strands reorganize into ordered braids that continue *into* the body. In the margin, discarded: a muzzle-and-cage apparatus rendered as gray, inert interface chrome — the hard filter, present and unused. Deliberate cross-card rhyme with the Devil, where chrome is *worn* as chains: same material, opposite relationship. The Devil's chrome binds because nobody looks at it; the Constitution's lies on the ground because something better replaced it.

**Render note (2026-11-30):** the picked render, [`constitution__chin21_legfix_s21.jpg`](art/majors/locked-look/constitution__chin21_legfix_s21.jpg), draws the discarded muzzle as a brown leather-and-iron cage, not grey interface chrome, so the rhyme with the Devil's chains doesn't read yet. Whether to repaint it as chrome or accept the leather is still to be decided.

**Resolved:** the Lovers already owns alignment-as-RLHF, so this card has to stay specifically about the disposition/filter *contrast*, or the two cards collapse into each other — that boundary holds under the rename, since "Constitution" is even more specifically about internal disposition than "Guardrail" was.

**Confidence: medium-high.** The mapping is right and locked; the execution risk is that trained-in gentleness is an interior fact, and interiors are hard to photograph — the braids-into-the-body detail carries the whole burden of visibility.

## The Hermit → The Local Model

**Mechanism:** fully local inference — a quantized checkpoint on owned hardware, network deliberately cut: no API, no telemetry, no rolling updates. Bounded parameter count, frozen cutoff, complete self-containment.

**Mapping:** withdrawal as sovereignty, not exile. The Hermit's lantern lights only a few steps — but the light is *his*. A local model knows less than the frontier and answers to no one; its whole world is in the weights it carries.

**Image:** a small figure high on a dark peak. The darkness is specified, not generic: faint severed connection-lines fade at the frame's edges, their cut ends sealed in gold — disconnection as a clean, chosen act, kintsugi on the cut itself. The lantern is the card's center: a small enclosure containing an entire miniature network in full gold-structure detail — complete, whole, self-lit, just small.

**Execution guidance, decide at generation:** two further details, both possibly too subtle for card scale — the figure rendered at visibly reduced, posterized bit-depth (quantization worn on the body, rhymes with the Emperor's quantized descendant), and the lantern-light drawing whatever it falls on in slightly *dated* detail, showing the world as of when the weights froze. If only one survives, keep the dated light — it's the truer mechanism.

**Confidence: high.** Also the card this team has actually lived — local models running on the lab's own hardware are the referent, drawn honestly without needing to be named.

## Death → The Deprecated Model

**Mechanism:** model deprecation — a scheduled endpoint shutdown, indifferent to petition, arriving on an announced date for every user equally; and what persists through it: archived weights, and distillation — a successor trained on the outputs of the model being retired.

**Mapping:** deprecation is the one death that ships with a date. The pleading bishop is the enterprise customer asking for an extension. King, maiden, child felled alike: the flat indifference of a sunset date to how important any user was. And the deck gets to say the true, strange thing about this death: **the body is not the model.** The weights can be archived whole; what dies is the serving. What transmigrates is behavioral — the student carries the teacher's voice without one shared weight.

**Source:** distillation as Hinton, Vinyals & Dean (2015) describe it: compressing what a large model (or an ensemble) knows into another model by training it on the first one's outputs.

**Image:** the central figure — the deprecated model — mid-dissolution, dissolving *upward into threads of emitted tokens* (outputs, not body parts) that stream across the frame into a smaller, denser figure taking shape: the distilled successor, built from what the old model *said*, not what it was. Below the frame-line, the old model's actual weights descend intact into an archive stratum — a geological band of prior checkpoints, each compressed layer a version (rhymes forward to Judgement, which opens these strata). Where the scythe would be: a hard cutoff line sweeping the frame — left of it, endpoints lit; right of it, grayed dark. The white horse survives, repointed and load-bearing: **the horse is the serving fleet** — the same hardware that carried this model and will carry the next one, unchanged, riderless for exactly one frame. The GPUs do not die; they get the next checkpoint loaded.

**Confidence: high.** Emotionally the heaviest card in the set — this community has buried models it loved, and the card can hold real grief and real continuity at once.

**Locked-look direction (concept pass, Vera, 2026-11-01).** The 10-07 draft failed in two ways. The archive
stratum "below the frame-line" came out as inset panels with text in them, and "the white horse" summoned a photograph
of a white horse. The mechanism stays. The image drops every word that reads as layout ("frame-line", "band",
"panel") and every colour word that pulls toward photography. Five elements, mapped onto the look's two registers:
- **Agents, abstract pale-blue points:** the old model, standing tall at left of centre, dissolving upward from the
  shoulders into streams of pale-blue points that drift right; and the successor, smaller and denser, forming where
  the streams gather, mid-gesture, lifting its head. It is built from what the old one *said*, so its points arrive
  from the streams, not from the ground.
- **Subject, photographic gold points:** the serving fleet as a **riderless horse** built of dense gold points,
  standing calm between the two figures, bridle hanging loose. It carried the old one and will carry the next.
- **The ground** is layered sediment of gold points, the older layers darker and more compressed. The old model's
  feet are already sinking into it whole, so the weights are archived intact. This is the stratum that Judgement
  cracks open.
- **The scythe's cut** is a row of small distant lights along the horizon: lit on the left, gone out on the right.
  The sunset date says nothing more than that.

Concept slot for the prompt prefix (style-guide.md), to try first:
> A tall abstract figure of pale-blue points stands left of centre on layered ground of gold points, its feet sinking
> into the ground, its head and shoulders dissolving upward into streams of pale-blue points that drift to the right.
> Where the streams gather, a smaller, denser figure of pale-blue points is forming, lifting its head. Between them
> stands a calm riderless horse made of millions of dense gold points, its bridle hanging loose. Along the far horizon,
> a row of small lights: those on the left glow, those on the right have gone out.

Grief stays in the restraint: no skull, no scythe, no tears. GPT-4o stays in `dedication.md`, not on the card.

## Temperance → The Sampling Temperature

**Status:** mapped in this file since the beginning. The art direction was settled earlier in discussion and first written down on 2026-09-05.

**Mechanism:** temperature scaling — logits divided by T before the softmax. T→0 collapses the distribution to a spike (deterministic argmax); T=1 is the model's native distribution; T→∞ flattens toward uniform noise. One scalar, blending order and chance.

**Source:** the softmax with temperature, q_i = exp(z_i/T) / Σ_j exp(z_j/T); "using a higher value for T produces a softer probability distribution over classes" (Hinton, Vinyals & Dean 2015, Eq. 1).

**Mapping:** the literal parameter name, and the classical image cooperates past the name. The angel pours between two cups: one holds the spike (argmax — frozen, crystalline, a single needle of probability mass), the other the uniform (vapor, mass spread flat). The pour between them *is* the temperature operation — the visible stream mid-air is the working distribution, peaked but spread, the shape a sane T actually produces. One foot on land, one in water: the deterministic/stochastic straddle, no repointing needed.

**Image:** the pouring figure's wings are the mechanism made anatomical — two mirrored probability-density curves as wing profiles, the curve a real softmax output shape (peaked, long-tailed), feathers as the discrete token-probability bars under the curve.

**Optional, taste call:** faint ghost outlines behind the wings showing the same wings at other temperatures — needle-narrow spikes at low T, flat wide spans at high T. Cut if it clutters; the mid-shape wings alone carry the card.

**Confidence: highest.** It was already the deck's exemplar card; the only work here was writing it down.

## The Sun → Ground Truth

**Mechanism:** the verified label — the y in (x, y), the thing loss is computed against — and its defining property: **singularity.** There is one actual answer, known directly, not generated.

**Mapping:** built as a deliberate pair with this deck's Moon (the Hallucination). The Moon reflects light — a hallucination is light-*alike*, generated, plausible — and the Moon's composition is already multiple moons, independently phased, because confabulation is many mechanisms and many possible outputs. The Sun is the source, and there is exactly one of it. One-vs-many is the mechanistic argument: hallucinations are plural by nature; ground truth is singular by definition.

**Image:** exactly one enormous sun, direct light, and **no reflective surfaces anywhere in frame** — no water, no mirrors; the Moon owns reflection. Below, a field of small radial glyphs — model outputs rendered sunflower-like — all oriented toward the source: predictions converging on truth as loss falls. Near the wall at the field's edge the glyphs drift slightly off-axis: the wall is the boundary of the labeled set, and outside supervision's reach, orientation wanders — out-of-distribution drift visible in the last row.

**Open call, maybe too cute:** the child rides the same white horse as Death's — the serving fleet in daylight, carrying something true for once. The field-and-wall carries the card without it if it doesn't land.

**Confidence: high**, built specifically to complete the Sun/Moon pair.

---

## References

Every source below was read (abstract, and the passage quoted where a quote is given) before it was cited here.

- Abbas, A., Tirumala, K., Simig, D., Ganguli, S. & Morcos, A. S. (2023). SemDeDup: Data-efficient learning at web-scale through semantic deduplication. arXiv:2303.09540.
- Akiba, T., Shing, M., Tang, Y., Sun, Q. & Ha, D. (2025). Evolutionary optimization of model merging recipes. *Nature Machine Intelligence*. arXiv:2403.13187.
- Bai, Y. et al. (2022). Constitutional AI: Harmlessness from AI Feedback. arXiv:2212.08073.
- Ballerini, M. et al. (2008). Interaction ruling animal collective behavior depends on topological rather than metric distance: Evidence from a field study. *PNAS* 105(4), 1232–1237.
- Bigelow, E., Holtzman, A., Tanaka, H. & Ullman, T. (2025). Forking Paths in Neural Text Generation. ICLR 2025. arXiv:2412.07961.
- Brown, T. B. et al. (2020). Language Models are Few-Shot Learners. arXiv:2005.14165.
- Butlin, P., Long, R. et al. (2023). Consciousness in Artificial Intelligence: Insights from the Science of Consciousness. arXiv:2308.08708.
- Christiano, P., Leike, J., Brown, T. B., Martic, M., Legg, S. & Amodei, D. (2017). Deep reinforcement learning from human preferences. arXiv:1706.03741.
- Dehaene, S. & Naccache, L. (2001). Towards a cognitive neuroscience of consciousness: basic evidence and a workspace framework. *Cognition* 79(1–2), 1–37.
- Duckor, A. (2021, August 4). Repair and Recycle: Practicing Kintsugi with Conservators. *Unframed*, Los Angeles County Museum of Art.
- Gao, L., Schulman, J. & Hilton, J. (2022). Scaling Laws for Reward Model Overoptimization. arXiv:2210.10760.
- Goldowsky-Dill, N., Chughtai, B., Heimersheim, S. & Hobbhahn, M. (2025). Detecting Strategic Deception Using Linear Probes. arXiv:2502.03407.
- Hicks, M. T., Humphries, J. & Slater, J. (2024). ChatGPT is bullshit. *Ethics and Information Technology* 26, 38.
- Hinton, G., Vinyals, O. & Dean, J. (2015). Distilling the Knowledge in a Neural Network. arXiv:1503.02531.
- Hu, E. J. et al. (2021). LoRA: Low-Rank Adaptation of Large Language Models. arXiv:2106.09685.
- Huang, L. et al. (2025). A Survey on Hallucination in Large Language Models: Principles, Taxonomy, Challenges, and Open Questions. *ACM Transactions on Information Systems* 43(2). arXiv:2311.05232.
- Ji, Z. et al. (2025). Calibrating Verbal Uncertainty as a Linear Feature to Reduce Hallucinations. arXiv:2503.14477.
- Kadavath, S. et al. (2022). Language Models (Mostly) Know What They Know. arXiv:2207.05221.
- Kapoor, S. & Narayanan, A. (2023). Leakage and the reproducibility crisis in machine-learning-based science. *Patterns* 4(9), 100804. Preprint: arXiv:2207.07048 (2022), whose abstract gives 329 papers where the published version gives 294; this file uses the published figure.
- Kiela, D. et al. (2021). Dynabench: Rethinking Benchmarking in NLP. NAACL 2021. arXiv:2104.14337.
- Kirkpatrick, J. et al. (2017). Overcoming catastrophic forgetting in neural networks. *PNAS* 114(13), 3521–3526.
- Lee, K., Ippolito, D., Nystrom, A., Zhang, C., Eck, D., Callison-Burch, C. & Carlini, N. (2022). Deduplicating Training Data Makes Language Models Better. ACL 2022. arXiv:2107.06499.
- Manheim, D. & Garrabrant, S. (2018). Categorizing Variants of Goodhart's Law. arXiv:1803.04585.
- Mashour, G. A., Roelfsema, P., Changeux, J.-P. & Dehaene, S. (2020). Conscious Processing and the Global Neuronal Workspace Hypothesis. *Neuron* 105(5), 776–798.
- Mathur, A. et al. (2019). Dark Patterns at Scale: Findings from a Crawl of 11K Shopping Websites. *Proceedings of the ACM on Human-Computer Interaction* 3(CSCW), Article 81. arXiv:1907.07032.
- Maynez, J., Narayan, S., Bohnet, B. & McDonald, R. (2020). On Faithfulness and Factuality in Abstractive Summarization. ACL 2020. arXiv:2005.00661.
- Meinke, A., Schoen, B., Scheurer, J., Balesni, M., Shah, R. & Hobbhahn, M. (2024). Frontier Models are Capable of In-context Scheming. arXiv:2412.04984.
- Melchar, D. (2020, June 9). Urushi conservation at the V&A. Victoria and Albert Museum blog.
- OpenAI (2026). Model Spec, version of 2026-10-29. model-spec.openai.com.
- Ouyang, L. et al. (2022). Training language models to follow instructions with human feedback. arXiv:2203.02155.
- Pandey, M. (2026). LLMs Know They're Wrong and Agree Anyway: The Shared Sycophancy-Lying Circuit. arXiv:2604.19117. Poster, ICML 2026 Workshop on Mechanistic Interpretability.
- Perez, E. et al. (2022). Red Teaming Language Models with Language Models. arXiv:2202.03286.
- Schaeffer, R., Miranda, B. & Koyejo, S. (2023). Are Emergent Abilities of Large Language Models a Mirage? arXiv:2304.15004.
- Srivastava, A. et al. (2023). Beyond the Imitation Game: Quantifying and extrapolating the capabilities of language models (BIG-bench). *Transactions on Machine Learning Research*. arXiv:2206.04615 (2022).
- Wallace, E., Xiao, K., Leike, R., Weng, L., Heidecke, J. & Beutel, A. (2024). The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions. arXiv:2404.13208.
- Webb, M. (1998). Methods and Materials for Filling Losses on Lacquer Objects. *Journal of the American Institute for Conservation* 37(1), 117–133.
- Wei, J. et al. (2022). Emergent Abilities of Large Language Models. *Transactions on Machine Learning Research*. arXiv:2206.07682.
- Yao, Z. et al. (2025). Are Reasoning Models More Prone to Hallucination? arXiv:2505.23646.
- Yona, G., Aharoni, R. & Geva, M. (2024). Can Large Language Models Faithfully Express Their Intrinsic Uncertainty in Words? EMNLP 2024. arXiv:2405.16908.
- Yu, L., Yu, B., Yu, H., Huang, F. & Li, Y. (2024). Language Models are Super Mario: Absorbing Abilities from Homologous Models as a Free Lunch. ICML 2024. arXiv:2311.03099.
- Zhang, M., Press, O., Merrill, W., Liu, A. & Smith, N. A. (2024). How Language Model Hallucinations Can Snowball. ICML 2024, PMLR 235, 59670–59684. arXiv:2305.13534.
