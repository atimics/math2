# December 31, 2026 — extraordinary claims, practical research agenda

**Status: upstream claims with selected Lean artifacts; not independently proved by math2.**

OpenAI's [December 31 release](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/history.md#december-31-2026) adds four
families that, if correct, would change several areas of mathematics and mathematical
physics. This dossier tracks the [exact upstream snapshot](https://github.com/openai/math/tree/a2bbc6fd79ca59f967fa6599169d1e688ca75185)
(`a2bbc6f`), rather than silently replacing math2's older audited corpus.
It is a set of research leads and verification targets, not additional entries in
the Lean-checked corollary catalogue.

The [upstream repository](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/README.md) describes manuscripts at different stages of
verification. The [updated formalization catalogue](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/formalization.yaml)
does include formal artifacts for headline statements in all four families.
We inspected the source and comparator configuration identified below but have
**not run their full dependency builds, compared the formal statements against
the conventional mathematical formulations, or audited their transitive axioms**.
A proof script in a repository, an axiom allow-list in a verification config, a
successful independent kernel check, and a theorem matching the intended
mathematics are four distinct things.

The Clay Mathematics Institute's [December 23 update](https://www.claymath.org/news/millennium-prize-problems-update-2/)
discusses the November RH announcement and December BSD proposal with formal
verification, as well as its earlier September statement on Navier–Stokes.
It emphasizes the still-needed rigorous human understanding, rather than
certifying these later December 31 manuscripts. Its [September announcement](https://www.claymath.org/news/navier-stokes-announcement/)
is about earlier work, not this specific cascade proof.

## 389 — Arithmetic tensor curve: one framework for number theory

**Claim.** A 39-paper programme (29 numbered papers and 10 lettered companions)
claims the Grand Riemann Hypothesis for standard and Rankin–Selberg automorphic
L-functions of general linear groups, generalized Ramanujan, and global Langlands
reciprocity/functoriality over number fields. It further claims applications to
Artin, Hasse–Weil, restricted-weight Fontaine–Mazur and the order-of-vanishing
part of Bloch–Kato. The revolutionary part would be a *reusable geometric
construction*, not simply another proof of RH. Some of the component results
were also claimed in earlier releases or by other groups.

Primary materials: [family 389](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/CONTENTS.md#family-389),
[reading guide and table of papers](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/guide/README.md),
[Paper VII (GRH/Ramanujan)](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VII/README.md),
[Paper VIII (reciprocity and functoriality)](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VIII/README.md).

**Formal artifacts.**
[`grandRiemannHypothesis`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/NumberTheory/Langlands/Challenges/GrandRiemannHypothesis.lean)
([comparator](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/ComparatorChallenges/GrandRiemannHypothesis.json)),
[`generalizedRamanujan`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/ComparatorChallenges/GeneralizedRamanujan.json),
[`globalLanglandsGroup`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/ComparatorChallenges/GlobalLanglandsGroup.json),
[`langlandsFunctoriality`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/ComparatorChallenges/LanglandsFunctoriality.json).
The GRH solution states the existence of an atlas of representations with
specified properties, and proves a property of incomplete Euler products.
A specialist must check that the atlas covers the intended conventional
automorphic representations and that its local factors and normalization
recover the standard and Rankin–Selberg L-functions; matching the comparator
alone is not enough.

**Practical lead A: certified computational algebraic number theory.**
PARI/GP's
[`bnfinit` and `bnfcertify`](https://pari.math.u-bordeaux.fr/dochtml/html/General_number_fields.html)
and Sage's
[`class_group(proof=False)`](https://doc.sagemath.org/html/en/reference/number_fields/sage/rings/number_field/number_field.html)
provide a concrete way to benchmark computation that presently uses GRH.
The narrower Dedekind-zeta RH is already an upstream claim in
[family 384](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/CONTENTS.md#family-384); it should not be incorrectly attributed as a novel
corollary first obtained by family 389. See also the
[independent extended RH formalization materials](https://math.mit.edu/~drew/erh/index.html).
Construct a fixed, reproducible set of number fields spanning degrees and
discriminants, compare conditional versus certified class groups and units,
record runtime/peak memory/certificate success, and retain certification
until the exact theorem needed is independently validated.
A mathematical proof would discharge an existing hypothesis, not necessarily
make the conditional algorithm itself any faster.

Other existing algorithmic uses include
[effective Chebotarev bounds](https://www.sciencedirect.com/science/article/pii/S0022314X19300174)
and [Miller's primality test under ERH](https://www.cs.cmu.edu/~glmiller/Publications/b2hd-Mi76.html).
Neither implies a general efficient factoring algorithm or breaks RSA or
elliptic-curve cryptography.

**Practical lead B: sparse arithmetic expanders.** Generalized Ramanujan is
relevant to spectral bounds for specific arithmetic graph constructions:
see the existing [golden-gate work](https://arxiv.org/abs/1810.04710).
Choose a construction where the conjecture-to-spectral-bound bridge is explicit;
compare it to random regular graphs at equal vertex count and degree. Measure
spectral gap, mixing, dissemination and construction cost. A new universal
temperedness result would broaden which constructions can be certified only
if the group, local representation and graph hypotheses actually match.
No improved routing or quantum compilation performance is established here.

## 388 — Navier–Stokes: robust singularities despite viscosity

**Claim.** On unforced three-dimensional incompressible Navier–Stokes in
Euclidean space, for every positive viscosity there is smooth compactly
supported, divergence-free initial data with open neighborhoods of breakdown in
the relevant Sobolev, bounded and critical spaces. The singular event varies
Hölder-continuously in the specified metrics. Papers I–III build the preparation
and pressure mechanism; IV claims stability; V claims infinitely many
returning rescaled profiles. This is stronger than an isolated counterexample.

Primary materials: [family 388](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/CONTENTS.md#family-388),
[Paper IV](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-IV-Stability-of-a-self-sustaining-cascade-December-28-2026/README.md),
[Paper V](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-V-Returning-profiles-and-control-across-viscosities-December-28-2026/README.md).

**Formal artifact.**
[`stable_first_singularities`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/MathematicalPhysics/NavierStokes/WholeSpace/StableFirstSingularities.lean)
([comparator config](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/ComparatorChallenges/NavierStokesStableBlowup.json)).
The stated conclusion gives solenoidal balls in H³, L∞ and L³ with a common
center. Review how the formal predicates for strong, mild, critical breakdown
and maximal evolution correspond to standard fluid PDE definitions. The
configuration permits the three standard axioms but disables nanoda in this
challenge; check what each verification runner actually establishes.

**Practical lead: adversarial CFD validation.** If the construction survives
review and can be made numerically accessible, build a benchmark of its initial
fields and small perturbations, vary positive viscosity and resolution, and
compare independent discretizations with conservation checks. Record peak
vorticity, kinetic energy, divergence residuals, convergence on the regular
time interval, and whether the identified pressure-feedback cascade persists
under mesh refinement. Treat uncertain post-breakdown results as unresolved,
not as numerical proof of blowup. The [NASA Turbulence Modeling Resource](https://www.nasa.gov/nasa-turbulence-modeling-resource/)
is a useful example of a verification/validation practice, not evidence that
this whole-space construction predicts turbulence in aircraft or pipes.
No faster CFD solver, improved industrial design, or physically infinite
fluid velocity follows automatically.

## 390 — Cosmic censorship: classical spacetime can lose predictability

**Claim.** An open set of smooth vacuum initial data in four spacetime
dimensions is asserted to violate both weak and strong cosmic censorship:
singular behavior is visible and the maximal Cauchy development has inequivalent
smooth extensions. Paper I asserts no black hole forms in its construction;
Paper VI instead asserts coexistence of black-hole formation and visible
arbitrarily large curvature. These are distinct cases, not contradictory claims.

Primary materials: [family 390](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/CONTENTS.md#family-390),
[Paper I](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/README.md),
[Paper VI](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-VI-Black-hole-formation-and-the-concealment-of-vacuum-singularities-December-30-2026/README.md).

**Formal artifact.**
[`cosmicCensorship`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/MathematicalPhysics/VacuumCollapse/CosmicCensorship/CosmicCensorship.lean)
([comparator](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/ComparatorChallenges/CosmicCensorship.json)).
Review the precise openness topology, asymptotic flatness, maximality,
light-ray visibility, and regularity of the proposed extension against
the conventional conjectures. The formalization states properties including
past completeness, visibility, curvature singularities and smooth extension.

**Practical lead: testbeds for numerical relativity.** Reconstruct accessible
initial data with independent constraint solving. Compare invariant curvature
growth and null-geodesic tracing across resolution and gauge choices, track the
asymptotic arrival-time diagnostics, and distinguish apparent/event horizons
from visibility at infinity. Compare waveforms only after deriving actual
predictions under explicit data and observation assumptions. A counterexample
in mathematical vacuum general relativity is not evidence for an astrophysical
population of naked singularities, observed signals, or a solution of quantum
gravity. This is a physics testbed, not a near-term engineering product.

## 391 — Newtonian gravity can encode an uncomputable survival probability

**Claim.** In Newtonian point-mass dynamics, the family asserts positive-measure
finite-time escape for six or more masses and positive-measure superlinear
escape for five or more. In particular, with at least six equal masses in
the plane or space and independent Gaussian initial positions and velocities,
the probability of surviving to time one is claimed to equal the halting
probability of a universal prefix-free machine. Paper V relates the
semiclassical detector threshold problem to halting and claims divergent
entanglement in a specified limit. The remarkable implication concerns
the exact ensemble statistic, not generic short-horizon numerical prediction.
Compare [Xia's earlier five-body noncollision singularity](https://annals.math.princeton.edu/1992/135-3/p01);
the new claim is about positive measure and computation, not the first
finite-time escape example.

Primary materials: [family 391](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/CONTENTS.md#family-391),
[Paper I](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Sharp-phase-volume-thresholds-for-Newtonian-explosion-and-superhyperbolic-escape-December-29-2026/README.md),
[Paper IV](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Universal-computation-and-algorithmic-randomness-in-Newtonian-gravity-December-29-2026/README.md),
[Paper V](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Newtonian-explosions-and-superlinear-escape-in-the-semiclassical-limit-December-29-2026/README.md).

**Formal artifact.**
[`gaussianHaltingProbability`](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/MathematicalPhysics/NewtonianGravity/Four/NewtonianHaltingProbability.lean)
([comparator](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/ComparatorChallenges/NewtonianHaltingProbability.json)).
The actual statement quantifies over dimensions 2 or 3, number of bodies at least
six, and one specified position or velocity coordinate; it asserts both a
survival measure identity and the distribution of a decoded output. The decoder
operates on exact real coordinates; the dynamics are ideal Newtonian point
masses. The assertion does not give an algorithm that reads arbitrarily many
reliable bits of a physically measured coordinate, or an operational
hypercomputer. The standard halting-probability consequence requires an
effectively universal prefix-free machine and the stated precise probability
measure.

**Practical lead: reliability of orbital simulation.** Make reproducible
stress tests with eccentric encounters, repeated flybys and escaping trajectories,
comparing [IAS15](https://arxiv.org/abs/1409.4779) and
[AR-CHAIN](https://arxiv.org/abs/0709.3367). Use [validated integration](https://arxiv.org/abs/2010.07097)
on bounded trajectory segments where the method applies. Track energy and
angular-momentum residuals, time reversal, agreement across precision levels,
runtime, and an explicit unresolved class rather than labeling failed integrations
as collisions, escapes or non-survival. Test the first six-body examples from
the papers if their input data can be faithfully instantiated; compare ordinary
well-conditioned systems as controls. It is reasonable to target finite,
certified subsets of trajectories. No finite experiment can demonstrate the
exact uncomputability of the survival probability or yield a universal
certification algorithm.

## Research queue — concrete next steps

| Priority | Deliverable | Acceptance criterion |
|---|---|---|
| 1 | Upstream verification packet for each of 388–391 | Pinned inputs; comparator execution log; exact theorem statement; transitive axiom inventory; semantic review by domain specialist; mark failures and omissions explicitly |
| 2 | Number-field computations, proof-on vs proof-off | Reproducible inputs, timings, memory, certificates; same output invariants; no removed safeguards |
| 3 | N-body numerical reliability stress suite | Independent integration methods and validated bounded segments; publish accuracy/cost and unresolved cases; retain known control cases |
| 4 | Arithmetic expander pilot | Explicit theorem-to-construction bridge; equal-size/degree spectral and mixing baselines |
| 5 | Fluid and vacuum-collapse numerical testbeds | Reproducible initial data, constraint/residual tests, resolution sweeps and cautious interpretation; no claims of validating singularities numerically |

### Producing a review packet

Use **Actions → Frontier review packet → Run workflow**. Start with family
388. The workflow uses the exact release above and records every family in
[the review manifest](../catalog/frontier.json), including those left unrun.
Each selection checks the named headline declarations only. Family 389 runs
its four configurations separately. Configurations requiring nanoda run it
in addition to the built-in kernel. The 388 configuration disables nanoda.

Download the review artifact even if a job failed. Check `job-status.txt`,
`packet.json`, the tool pins in the saved workflow, and the individual
comparator and statement logs. Compare the full Lean types and hypotheses
with the conventional statements. Record an expert's assessment, remaining
assumptions and review reference separately. No workflow result changes the
domain review status, earlier upstream pin or checked-corollary index.
A null inventory means no report was available. An empty list means the
named declaration was reported axiom-free. Inspect the stage result too.

For an offline inventory run `python3 scripts/frontier.py 388` in math2.
This writes `packet/packet.json` with every check unrun. Use
`python3 scripts/test_frontier.py` to exercise the failure cases without
a build. The full manual job requires Linux, systemd, Landlock, sufficient
runner disk and RAM, and the pinned tools. Hosted jobs use the system manager
to start a restricted service as the unprivileged runner. Local runs use the
user manager. Comparator itself builds both modules before the Lean probe. A setup failure leaves the
checks unrun. An interrupted run can leave partial logs.

For formal review, follow
[upstream Comparator instructions](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/ComparatorChallenges/README.md)
from a checkout pinned to the release. Build only the required libraries;
the current `math2` Lean CI still checks the earlier vendored snapshot.
Run the comparator for one theorem at a time, record the exact command,
versions and results, inspect permitted and actually used axioms, and check
that the theorem has the intended strength. The named configs for the four
principal artifacts all list `propext`, `Quot.sound` and `Classical.choice`
as permitted axioms, but the presence of the list is not an audit result.
Do not increase the checked-corollary count until a specific implication has
actually been checked. Do not claim end-to-end verification until rebuilt
premises and the derived theorem pass the independent audit.

**Bottom line:** these are exciting because they propose general construction
methods, adversarial examples and rigorous limits of prediction. The immediate
opportunity is reproducible verification and carefully scoped experiments,
rather than declaring new physics or an instant commercial algorithm.
