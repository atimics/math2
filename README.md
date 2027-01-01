# math2 2.0 — programmable mathematics

**Condense theorems into mathematical operators that can be composed.**

[![Lean](https://github.com/atimics/math2/actions/workflows/lean.yml/badge.svg)](https://github.com/atimics/math2/actions/workflows/lean.yml)

Math is a corpus of results. **math2 is the programmable layer:** a small,
reusable collection of proof-producing functions distilled from
[openai/math](https://github.com/openai/math), with premises made explicit.
Rather than re-proving or cataloguing every manuscript, we look for
common representations, invariants, witness transformations and
bounds that connect otherwise separate results.

## Use math2

```sh
lake exe cache get
lake build Math2
lake env lean scripts/ProgramExamples.lean
python3 scripts/primitives.py list
python3 scripts/primitives.py plan approximation.pi_mobius
```

The public Lean entry point is `import Math2`. For example, a mathematical
invariant is a reusable object, and equality proofs compose:

```lean
import Math2

example (h : OAIHyp.PiExponentMain) {a b c d : ℚ}
    (hd : a * d - b * c ≠ 0) :
    Math2.approximationSpectrum
      (((a : ℝ) * Real.pi + b) / ((c : ℝ) * Real.pi + d)) =
      Set.Iic 2 :=
  (Math2.approximationSpectrum_mobius irrational_pi hd).trans
    (Math2.pi_spectrum h)
```

This program combines a general invariant transport rule with a conditional
source theorem. The result has the same explicit family-017 assumption.
Nothing here computes an irrational number's spectrum from numerical samples.

Another composition takes a one-sided inverse, transports its group-ring
witness to an admitted target field, and turns it into a nontrivial projection.
The local algebraic transformation works without the corpus; the application
to an existential OpenAI counterexample still requires the actual source
premise.

## Core primitives

| Operator | Changes | Requires |
|---|---|---|
| [Möbius transport](Math2/Approximation.lean) | Real coordinates → invariant approximation spectrum | Irrational input, nonzero rational determinant |
| [Source specialization](Math2/Approximation.lean) | π → exact spectrum → all rational Möbius images | Explicit family-017 premise |
| [Split inverse → projection](Math2/Algebra.lean) | One-sided inverse → nontrivial idempotent and nonzero annihilated complement | Ring and actual local witness |
| [Base change → projection](Math2/Algebra.lean) | Family-197 witness → projection in target group ring | Explicit family-197 premise and target field map |
| [Zero-gap specialization](Corollaries/SevenEighths.lean) | Zero-free region → real-zero gap, explicit Siegel constant and modulus-one zeta region | Explicit family-003 premise |
| [Cone/representation transfer](Fidelity/ExtensionComplexity.lean) | Orthant lift → PSD lift of same size → LP lower bound | Formal lift model; source PSD bound for the last step |
| [Algebra → dynamics](Fidelity/Surjunctivity.lean) | Strict one-sided group-ring inverse → injective, non-surjective cellular map | Field, group and actual local witness |
| [Logical equivalence](Fidelity/Redundancies.lean) | Two apparently distinct theorem interfaces → equivalent propositions | Their formal definitions, not proofs of the propositions |
| [Algebraic geometry → Ramsey](EndToEnd/AlgebraicRamsey.lean) | Algebraic configuration → equivalence of Ramsey and spherical | Finite injective full-span configuration; family-172 proofs rebuilt |

The machine-readable [primitive index](catalog/primitives.json) gives selected
theorem names, modules, inputs, outputs, source families, evidence status and
named composition routes. `scripts/primitives.py show <id>` returns one record;
`plan <id>` returns its dependency order and unproved upstream obligations.
Neither command discovers proofs or decides mathematical propositions: the
actual types and proof composition are checked by Lean.

## Proof boundary

The point of programmable mathematics is that a successful composition never
turns an assumed input into a proven input.

| Evidence label | Meaning |
|---|---|
| `kernel-general` | A general mathematical operator proved from its explicit local hypotheses, with no unproved OpenAI result |
| `kernel-conditional` | A kernel-checked implication with a named, unproved upstream proposition as a parameter |
| `kernel-end-to-end` | A composition whose needed upstream proof is rebuilt and audited here; ordinary local hypotheses still apply |

The source pin for this library is
[`openai/math@adc7f12`](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a).
The core imports Mathlib and the conditional propositions in
[`OAIHyp`](Corollaries/Hypotheses.lean), not the upstream comparator proof bodies.
The `Fidelity` adapters use verbatim comparator definitions to match source
types; their vendored comparator proofs contain `sorry` and are **not**
allowed as proof dependencies by the axiom audits. Import `EndToEnd`
separately from `Fidelity`/its conflicting comparator namespaces; it includes
the rebuilt family-172 proof. Older `Corollaries`, `Fidelity` and `FidelityAlt`
interfaces remain available.

```sh
lake build Math2 Corollaries Fidelity FidelityAlt UpstreamEuclideanRamsey EndToEnd
lake env lean scripts/ProgramExamples.lean
lake env lean scripts/Axioms.lean
lake env lean scripts/AxiomsAlt.lean
lake env lean scripts/AxiomsEndToEnd.lean
python3 scripts/primitives.py check
```

CI checks the old source pin byte-for-byte, the new public consumer examples,
the selected index, and the existing independent axiom audits. Only the usual
Lean axioms are permitted: `propext`, `Classical.choice`, `Quot.sound`.
A declaration counts as checked only on a green build of the corresponding
commit. Existence proofs and classical theorem composition are not necessarily
executable algorithms or decision procedures.

## Research and provenance

- [The 2.0 release notes](docs/RELEASE_2_0.md) explain how to add new operators.
- [Full corollary catalogue](docs/COROLLARIES.md): 50 previously refereed
  entries, distinguishing checked implications, written derivations and leads.
- [Expert-review packets](docs/review/README.md): source premises, derivations,
  questions for specialists, limitations and reproducers.
- [Research priorities](docs/RESEARCH_PRIORITIES.md) and
  [CDC research agenda](docs/CDC_RESEARCH_AGENDA.md): precise follow-up questions.
- [December 31 frontier claims](docs/DECEMBER_31_2026_CLAIMS.md): separate
  upstream release dossier, not silently imported as verified mathematics.
- [Engineering selection](docs/ENGINEERING_SELECTION.md),
  [Curveball](experiments/curveball/README.md),
  [quota reductions](experiments/quota/README.md), and
  [CDC](experiments/cdc/README.md): scoped experiments, not substitutes for proofs.
- [Previous repository overview](https://github.com/atimics/math2/blob/c648bbc2f1313abff6921e48756b492524ee92fc/README.md)
  preserves the original coverage and correction record.
  [Chapter 1](media/math2-tale.mp4) · [Chapter 2](media/math2-chapter2.mp4).

A new paper belongs in the core when it yields a verifiable operation with a
clear input, usable output and explicit provenance. A source claim by itself
belongs in the evidence layer; an unproved composition belongs in a research
lead. The goal is a small, powerful calculus, not an ever-growing headline list.

## License

Apache-2.0. Files under `Fidelity/Vendor/`, `FidelityAlt/Vendor/` and `OAI/`
are © OpenAI, from `openai/math`, and unmodified under Apache-2.0.
