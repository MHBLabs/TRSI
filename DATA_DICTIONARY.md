RQ and H numbers follow protocol v2. S denotes an unverified bibliographic lead.

Each data/raw/NN.json is an ordered array of cases. Match id to research/EXPERIMENT_REGISTRY.csv. Each case includes a principal scalar (metric/value) and data. Configuration case order defines model dispatch. Preserve it when adjusting parameters. Manifests carry SHA-256, byte count, module digest, phase runtime in seconds, Python, NumPy, platform, mode, configuration and reproduction command. Runtime covers model computation, excluding rendering. It is shared by the batch. The registry gives phase-level candidate associations. Use EVIDENCE_MATRIX for specific inference. Earlier versions at the corresponding Git tags.

1. d or forward is offset in radians. signal, continued and reverse are dimensionless. equal rows compare amplitude, position, position/velocity, amplitude/slope, full, full with path sum.
2. F and R columns q,v per coordinate. E uses model units. Sweep q, velocity, p and direct are paired RMS of coordinate difference, velocity sum, canonical momentum sum and canonical momentum difference. drift is maximum absolute departure from initial energy. back uses dimensionless state RMS, final uses position only. phase in radians. Default initial and drive parameters in simulate.
3. comparison order q, p, qp, |q|, MW, M, history, event, bytes. history contains selected q,p. Random streams are digits.
4. trials columns truth, decision, predicted q, memory bit count, trace, second reader, external label, q, working, episode, semantic, trace. delta is accuracy minus 0.5. disagreement compares readers. External label is a privileged reference.
5. example stores first seed, values one endpoint RMS per seed. half95 is t half-width. Error RMS over particles and coordinates. Fidelity exp(-RMS²) uses unit reference length. Recurrence uses floor cells of side 1, includes intervention. Entropy is a spatial 8×8 histogram in [-5,5]² divided by N, no overflow correction. Frames only for N≤10. Torus error shortest wrapped Euclidean distance. Modular result counts mismatches.
6. reading, phase, second clock aux, target system. paths keys 0–4 are variation of sine, doubled, cubed, decimated and alternating perturbation. Ambiguity counts readings with multiple targets, not events.
7. H, MI and conditional in bits. recovery normalized by source entropy, accuracy from most likely preimage with deterministic ties.
8. Adaptive differences, analytic errors, duplicate observer decisions, optimal decoder accuracy, CNOT pairs.
9. Link counts by question and hypothesis. No additional physical measurement.

SQLite records use (kind,id) plus JSON payload. Rows include registries, phase manifests, parameters, model paths, runs, observations and validation scalars. Export includes only generated data. Consult RESEARCH_STATE for test outcomes. Source and Git history supply defaults, prior runs and corrections. No database IDs enter physics.
