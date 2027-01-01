# math2 2.0 — the programmable layer

The first edition mined the older openai/math corpus for claims that could be
combined and, where feasible, checked the implications in Lean. The second
edition makes the reusable transformations the main interface: what is the
input, what invariant or certificate do we produce, and what other operator
can consume it?

The old research catalogue and theorem namespaces are preserved. The
[frontier claims dossier](DECEMBER_31_2026_CLAIMS.md) is reference material;
the December 31 upstream manuscripts are not installed as proved premises.

## What ships

- Public `import Math2` entry point on the earlier Mathlib-only core.
- [Approximation operators](../Math2/Approximation.lean): an exact spectrum,
  a general rational Möbius transport theorem, a conditional π specialization,
  and their checked composition.
- [Algebra operators](../Math2/Algebra.lean): a general strict-one-sided-inverse
  to projection/kernel-witness theorem, and its conditional composition with
  the existing group-ring base-change transfer.
- [Fourteen selected primitive contracts](../catalog/primitives.json) with
  exact source pin, Lean declaration, import boundary, input requirements,
  output, limits, named dependency edges and evidence classification.
- [JSON introspection](../scripts/primitives.py) with dependency ordering,
  explicit upstream obligations, missing/cyclic dependency checks and tests
  against laundering a dependency's unproved premise.
- [Consumer examples](../scripts/ProgramExamples.lean) and integration with
  the existing exact-declaration axiom audits and Lean CI.

## Extend the calculus, not the headline count

1. Identify the generic operation: transport, specialize, construct a witness,
   change representation, compose, or prove equivalence.
2. State all mathematical input requirements in Lean. Use the existing
   `OAIHyp` propositions or the exact starter types of the source comparator
   as *parameters* if an upstream result is not rebuilt.
3. Prove the operation with Mathlib and earlier operators. When possible, split
   an assumption-free bridge from the application to an upstream result.
4. Demonstrate that another proof can consume its output. Keep only useful
   interfaces in the public module and use separate adapters for comparator
   namespaces that would conflict with rebuilt proofs.
5. Add the declaration to the appropriate `scripts/Axioms*.lean` exact-name
   audit and the selected machine-readable index. Test from the documented
   import, not only from the implementation module.
6. Preserve source commit, family, evidence tier, local premises and every
   unproved upstream obligation. Keep written derivations and unproved
   candidates outside the audited index.

The index is a semantic navigation aid, not an automatic proof search engine
or a full dependency graph of Lean's import environment. A JSON `plan` is a
proposed order among named operators, not proof synthesis; the Lean theorem
is the authoritative contract. A noncomputable construction or existential
result must not be advertised as a numerical implementation. When an upstream
proof becomes available, rebuild it in a separate audited dependency boundary
before changing a conditional contract's evidence tier.

## Compatibility

The audited upstream pin remains `adc7f1241b42e322a6451854ab7e4b4c146bf78a`.
No old theorem statement, vendored comparator body, existing proof, or historical
catalogue entry has been rewritten. The original corpus scope and corrections
remain in [COROLLARIES.md](COROLLARIES.md) and the
[previous README](https://github.com/atimics/math2/blob/c648bbc2f1313abff6921e48756b492524ee92fc/README.md).
The new operators receive their own exact-name audit checks, and the new index
does not inflate the count of historical catalogue entries.

The package is still an ordinary Lean Lake package with Mathlib at the original
pin. The 2.0 interface adds `Math2` alongside the original target names.
`Fidelity` and `FidelityAlt` remain independent comparator-backed layers;
`EndToEnd` remains the separate rebuilt upstream proof layer.
