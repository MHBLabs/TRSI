# State reversibility and temporal identity

**Parent question** · Does reversing every transition restore an earlier state or produce a new instance with identical properties? [Original formulation](https://mhblabs.github.io/TRSI/#origin) · [FSR discussion](https://mhblabs.github.io/FSR/#trsi)

This is a retrospective reconstruction from the founding notes and the v1 registers, not a claim of prior registration. The parent stays fixed. RQ04 tests direct state equality on retracing, RQ05 asks about occurrences, RQ10 asks what restoration leaves observable and RQ23 records underdetermination. These are parts of one inquiry, not replacements for it.

**Working proposition** · Under appropriate dynamics the configuration path may be retraced. Recovering a full state may additionally require reversing momentum again or restoring records. Equality of that state alone does not establish a return to the same event. FSR H9 carries this synthesis. In TRSI it is decomposed into H02–H05 and H15. It is not a seventeenth independent test.

|Historical alias|Registered TRSI entry|Change of meaning|
|---|---|---|
|Opening H1|H01|Repeated outputs as a sufficient condition. Refuted by one hidden-state collision.|
|Opening H2|H02|Spatial retracing now conditional on the flow, intervention and parity.|
|Opening H3|H06 and H08|A changed record makes the joint state unequal. Detecting this requires an accessible and reliable memory or environmental trace.|
|Opening H4|H07|An internal observer requires identical observation and transition laws and no outside channel for indistinguishability.|

## Scope and ownership

* **Identity and reversal** · RQ01–08, RQ10–11, RQ22–23. H03 addresses momentum parity, H04 snapshot completeness, H05 the logical consequence of a history convention and H15 the choice of convention itself. H05 and H15 share an example and do not supply independent evidence.
* **Time and change** · RQ16–21 and RQ24. H11 concerns a correlation clock, H12 matching predictions, H13 periodic readings and H14 accumulated change. Constructing a clock cannot settle the origin of time (FSR H2).
* **Information and direction** · RQ09 and RQ12–15. H06–08 distinguish record channels, H09 concerns perturbations, H10 limited access and H16 direction cues. FSR H7 concerns the definition of total restoration, H12 changed initial information, and H14 subjective time. Recognizing an old position and identifying temporal direction are different tasks.

Use the project prefix. FSR H1 is about cosmic expansion, opening H1 is an alias for TRSI H01. For a state tuple U, unequal components mean different states. Equal tuples can occur at distinct history vertices. Identifying those vertices is a further convention, not a measurement. The simulation index is external. If a counter is accessible it becomes a component of U.

## Current review

Use [the question audit](QUESTION_AUDIT.csv) for the scope of each answer. [The original matrix](EVIDENCE_MATRIX.csv) records the historical hypothesis verdicts and remains a v1 artifact. Its 33 links are not 33 independent experiments. The audit replaces those links for interpreting questions. RQ18 uses the frozen control, RQ19 compares three reversals, RQ20 and RQ24 are open, and RQ22 separates measurable traces from event identity. RQ07 is the position-specific instance of RQ01. Existing IDs and citations remain stable.

For future revisions preserve the original wording, record the parent, new scope, falsifier and supporting control, and assign a fresh identifier only to a distinct test. Cross-link an existing claim rather than registering a translation again.

## Reproduction and limits

Run `PYTHONPATH=src python -m fsr_trsi.followup` and `python -m pytest -q`. No v1 measurements are rewritten. STANDARD reproduction uses the original phase 02 and 05 modules in `src/fsr_trsi/v1` matched to the historical manifest hashes. The local dashboard and QUICK or EXTENDED runs use revised code. Phases 04 and 06 remain explicitly constructed controls. The following independent checks are exploratory and do not change the v1 verdicts.

* One full turn, 1,001 equally spaced samples including both endpoints. Maximum amplitude differences from ideal reversal at 2π are 0, 2 and 0.06279052 (1% faster). At π/2 the forward branch agrees to roundoff. This differs from the v1 0.1% position perturbation.
* Unit oscillator, T=4, initial (0.8, 0.3). RK4 maximum position errors for 100/200/400 steps were 3.97e−8, 2.46e−9 and 1.53e−10. At 400 steps reversed position RMS was 2.21e−12 and direct momentum RMS 1.0885. At 1,000 steps position RMS was 2.26e−14.
* A ring walker records five visited sites and footprints. On 17 balanced pairs a revisit rule scores 100% in A–C and 50% in D. Every free lap is a false positive. This measures familiarity, not intervention specificity or natural cognition.
* Seeds 32–39, 10 labelled spring particles, unit spatial cells, first exit then first reentry within 160 steps. Flip at 80 versus free control. First reentries are 155, 159, 151, 4, 159, 155, 160, 160. Only seed 35 reenters freely at 4. The paired post-turn difference is 7/8. This does not test a Poincaré limit or hard collisions.
* Two uncoupled oscillators with irregular shared sampling, known frequencies, phase unwrapping and no step index in the predictor. Fit 128 pairs, hold out 384. Position RMSE below 1e−10 in the clean case, about 0.028 with noise, 0.815 for a frozen clock and 1.075 under drift. Missed intervals and loss of sign also degrade it. Unwrapping uses sample order and a small-gap assumption. No claim about fundamental time.
* Bibliographic checks only for [S6](https://www.nature.com/articles/nature10872) and [S7](https://arxiv.org/abs/1310.4691). The v1 registry has seven unverified leads. A complete literature review, novelty assessment and physical measurements A–E remain outstanding.
