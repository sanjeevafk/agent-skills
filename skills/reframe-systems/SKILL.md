---
name: reframe-systems
description: "Use when reframing a codebase or spec through formal methods, automata, compilers, PL theory, abstract interpretation, and concurrency invariants, then rewriting the description with those exact terms (/reframe-systems)."
disable-model-invocation: true
metadata:
  author: sanjeevafk <230678117+sanjeevafk@users.noreply.github.com>
---

# Reframe Systems

Teach the operator the formal-methods and systems vocabulary for what they are building. Start from their actual files, code, and description—not a summary.

If their description could name more than one problem, first list the 2–3 problems it could be, each with the one term that names it and the observable sign that distinguishes it. Then teach the words for the most likely one and explain why.

Probe the codebase along these six axes (plus core systems invariants: `liveness`, `deadlock freedom`, `linearizability`, `vacuously true`), selecting only terms that genuinely fit the code—never force-fit:

- **Formal methods:** coinductive reasoning, rely-guarantee reasoning, logical relations, proof-carrying code, counterexample-guided abstraction refinement (CEGAR)
- **Automata & state machines:** Büchi automata, parity games, modal mu-calculus, Myhill-Nerode equivalence, stuttering simulation
- **Compilers & IRs:** sea-of-nodes IR, equality saturation, translation validation, partial redundancy elimination, defunctionalization
- **Language theory:** full abstraction, normalization by evaluation (NbE), algebraic effects, Reynolds abstraction theorem, game semantics
- **Abstract interpretation:** Galois connections, widening operators, octagon domains, size-change termination
- **Concurrency & distributed systems:** linearizability, hazard pointers, dynamic partial-order reduction (DPOR), quorum intersection, FLP impossibility
- **Verification & test-harness engineering:** specification-model vs. code-transcription separation, explicit spec ambiguity (`must`/`may`/verbatim rule anchors), differential oracle / agreement testing, deterministic concurrency control (virtual clocks, manual executors, in-memory byte links), boundary attribution, vacuity witnesses, adversarial spec mutation / planted bugs, liveness-before-cleanup

1. Give 8 to 12 terms, ranked by how much each would change what gets built or verified. For each, give:
   - the term and its meaning in one plain sentence,
   - the exact file/mechanism/part of their description it names,
   - one real project, paper, or system that uses it that way, with a link,
   - what concrete invariant, architecture, or check it lets them ask an agent for.
2. Pick 2 or 3 neighboring fields that solved the same shape of problem under other names. For each, say what carries over, where the analogy breaks, and which terms come back.
3. Name the unstated failure modes, verification gaps, or invariants they didn't mention (e.g., vacuous assertions/proofs needing concrete witnesses, weak specs surviving adversarial code mutations, missing liveness-before-timeout checks, unmodeled layer boundaries/shims, non-linearizable races, spurious counterexamples) that they should care about.
4. Rewrite their description/spec using the new words.

Open every link and confirm it uses the term that way. Cut any citation you can't confirm. No padding.
