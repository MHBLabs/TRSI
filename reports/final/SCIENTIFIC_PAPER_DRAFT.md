# State Reversibility, Temporal Identity, and Observational Indistinguishability: A Computational Investigation

Working draft for technical review. Bibliographic verification and physical measurements remain outstanding.

## Abstract

We separated configuration retracing, parity-corrected reversal, snapshot restoration and observer discrimination in a reproducible suite of dimensionless models. At a sinusoidal extremum, opposite traversals agreed in amplitude to within 1e-10 over the sampled interval. For a harmonic oscillator the paired root mean square position discrepancy was 2.21e-12 and the comparison of the two signed momenta without parity correction yielded 1.089 RMS. Damping raised the position discrepancy to 0.221. A balanced observer deprived of all distinguishing records achieved accuracy 0.5. In a discrete clock model reversing the clock alone produced 32 ambiguous readings, versus zero when both coordinates retraced together. These outcomes illustrate conditional identifiability. They cannot establish historical or ontological identity.

**Keywords** — time reversal, phase space, recurrence, information, relational clocks

## Introduction

Descending amplitude during forward traversal provides a simple test of an inference from observed change to direction. An observer can fail even with an entire signal segment. More generally, a comparison requires specifying the dynamics, parity of the state variables, observation channel and retained records.

## Related work

The program draws on classical reversibility and the Loschmidt objection to unconditional entropy growth. Spin refocusing [S1] concerns selected observables. Logical reversibility [S3] and thermal reset [S2,S6] distinguish recoverable correlations from physical cost. Shannon uncertainty [S5] provides an operational measure of ambiguity. Conditional clock proposals [S4,S7] motivate a classical comparison only. These references are provisional context pending primary-source checks.

## Mathematical framework

For a fixed state space U=(Q,P,M,W), let F advance the system and R be an involution. If RFR=F⁻¹ then FʲRFᴺ=RFᴺ⁻ʲ. Thus configurations retrace if Q is even. Equality of momenta instead requires a fixed point of momentum reflection at the paired sample. The converse follows by requiring FRF=R for all inputs. A particular projected trajectory may satisfy weaker conditions. Restoration loads an encoding and makes no demand on the intervening orbit.

Let the observation be g(U). Equal initial distributions and identical observation and transition kernels give identical distributions over observation sequences by induction. With equal priors, any binary decision on that sequence has accuracy one half under the two hypotheses. The result requires every side channel to be included in the model.

## Research questions

We ask which observables identify direction, which controls distinguish truncation from failed symmetry, which records support detection, and when a clock reading predicts another coordinate.

## Methodology

We used explicit analytic controls, deterministic enumeration and paired random seeds. For each reverse sample compare the corresponding forward sample in reverse index order. Position error uses the RMS difference. Momentum reversal error uses the RMS sum and direct equality uses the RMS difference. All variables were scaled within model. Grid convergence used the base-two logarithm of successive absolute endpoint error ratios. No null-hypothesis significance tests were conducted.

## Experimental design

The sinusoidal experiment used 128 steps per branch. Six mechanical models used fixed-step Euler and classical Runge–Kutta, supplemented for separable cases by symplectic Euler and velocity Verlet. A separate adaptive DOP853 implementation checked the harmonic orbit. We encoded observer, environment and pseudorandom generator states for replay. Observer trials enumerated 16 positions under two labels per condition. A pinned periodic elastic chain used 2 to 1000 unit masses, with eight initial seeds per setting. A separate unstable torus automorphism and a modular integer inverse supplied controls. The clock series contained 65 samples. Channel experiments enumerated a uniform four-bit input, except for the binary direction variable.

## Results

The amplitude split equals 2 cos(a) sin(d) at offsets ±d about a. Its maximum reached 2 at a zero crossing and remained below 1e-10 at the two extrema. A relative reverse increment error of 0.001 gave 0.003635 rad RMS. The harmonic trajectory at step 0.01 had parity-corrected momentum discrepancy 1.62e-12. Its observed endpoint convergence order on refinement from 200 to 400 steps was 3.977. Mathematical backward integration recovered the damped initial state to within 1e-8 over four units despite the failure of forward momentum reversal.

Exact generator restoration reproduced 64 draws. Preserved reliable records gave perfect classification under the prescribed rule. Inverted records yielded zero accuracy. Under complete restoration sensitivity was zero and specificity one. Partial reversal of the chain excluding a single mass produced mean position error 0.2284 versus 0.7287 for excluding half. With additive noise the mean was 7.85e-5 (approximate pointwise 95% Student interval 7.05e-5 to 8.65e-5, n=8). On the torus the peak distance gain exceeded 5e8 for the chosen perturbation. All 97 modular pairs returned exactly.

Dropping cycle count made eight clock readings ambiguous. The monotone logarithmic reference had none. A local projection of a globally injective bit partition left one conditional bit. Complete erasure reduced optimal one-guess recovery to 1/16.

## Discussion

The contrasts reproduce expected symmetry, projection and information-theoretic effects. Apparent restoration depends jointly on the intervention and what is read. The cross-model comparison protocol is a candidate methodological contribution whose originality has not been established. A nonperiodic reference suffices for ordering in this construction. Its calibration is assumed.

## Threats to validity

Positive observer controls encode the answer through ideal records. A static decoder cannot establish human cognition. The same prior and parameterization define the competing clock descriptions. Shared model errors can survive independent integrators. Numerical precision sweeps include rounding on storage. Pointwise intervals are exploratory and unadjusted.

## Limitations

There are no new physical observations. The linear chain has smooth elastic forces and no hard impacts. Its entropy is spatial histogram entropy. The hyperbolic control is separate and its finite-time gain is not a fitted Lyapunov exponent. Bit counts do not measure heat. Event tokens are an external convention.

## Conclusion

Equality in a projection, retracing and restoration have different operational tests. Indistinguishability after complete restoration is conditional on information access and invariant laws. No inference to time travel follows.

## Future work

Compare prospectively calibrated clocks subject to independent drift and common disturbances on held-out cycles. Acquire the five paired physical datasets and propagate tracking uncertainties.

## References

Provisional bibliographic leads with access status in research/SOURCE_REGISTRY.csv. DOI metadata requires checking before submission.

[S1] Hahn (1950). Spin Echoes. Physical Review. https://doi.org/10.1103/PhysRev.80.580

[S2] Landauer (1961). Irreversibility and Heat Generation in the Computing Process. IBM Journal of Research and Development. https://doi.org/10.1147/rd.53.0183

[S3] Bennett (1973). Logical Reversibility of Computation. IBM Journal of Research and Development. https://doi.org/10.1147/rd.176.0525

[S4] Page and Wootters (1983). Evolution without evolution: Dynamics described by stationary observables. Physical Review D. https://doi.org/10.1103/PhysRevD.27.2885

[S5] Shannon (1948). A Mathematical Theory of Communication. Bell System Technical Journal. https://doi.org/10.1002/j.1538-7305.1948.tb01338.x

[S6] Bérut et al. (2012). Experimental verification of Landauer’s principle linking information and thermodynamics. Nature. https://doi.org/10.1038/nature10872

[S7] Moreva et al. (2014). Time from quantum entanglement: An experimental illustration. Physical Review A. https://doi.org/10.1103/PhysRevA.89.052122

## Supplementary materials

See configs, data/raw, data/manifests, reports/phase_01 through phase_09, research/EVIDENCE_MATRIX.csv and scripts/reproduce.sh. Phase summaries are indexed by EXP-phase-case. All reported numerical results use STANDARD.
