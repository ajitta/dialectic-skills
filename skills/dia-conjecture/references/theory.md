# Proofs and refutations: theory reference

SKILL.md says what the skill does; this file says where it comes from and where the skill departs from Lakatos. Sources are listed at the end; everything here is paraphrased from them unless quoted.

## 1. The method

- Imre Lakatos's *Proofs and Refutations* (British Journal for the Philosophy of Science, 1963-64; book 1976, edited by Worrall and Zahar) is a classroom dialogue on Euler's conjecture that V − E + F = 2 for polyhedra. Chapter 1 names the moves, lemma-incorporation among them (CUP contents).
- **Proof:** a "thought experiment" that decomposes the conjecture into lemmas (SEP). Listing the lemmas is proof-analysis.
- **Local and global counterexamples:** a local counterexample "refutes a lemma (without necessarily refuting the main conjecture)"; a global one "refutes the main conjecture itself" (*Proofs and Refutations* I, BJPS 1963).
- **The combinations** (SEP): global but not local, unearth the "hidden lemma"; local but not global, replace the lemma; both, incorporate the lemma as a condition.

## 2. Rules 1-4

As quoted by Easwaran (Rule 4 in his note 5):

- **Rule 1.** "If you have a conjecture, set out to prove it and to refute it. Inspect the proof carefully to prepare a list of non-trivial lemmas (proof-analysis); find counterexamples both to the conjecture (global counterexamples) and to the suspect lemmas (local counterexamples)."
- **Rule 2.** "If you have a global counterexample discard your conjecture, add to your proof-analysis a suitable lemma that will be refuted by it, and replace the discarded conjecture by an improved one that incorporates that lemma as a condition. Do not allow a refutation to be dismissed as a monster. Make all 'hidden lemmas' explicit."
- **Rule 3.** "If you have a local counterexample, check to see whether it is not also a global counterexample."
- **Rule 4.** For a local but not global counterexample, the proof is improved by "replacing the refuted lemma by an unfalsified one"; the conjecture stands.

The skill takes two things from these: the search for cases that refute the claim (Rule 1) and lemma-incorporation (Rule 2): it finds the step in the reasoning behind the claim that fails in the case, and builds the condition that step needed into the claim. It asks for no list of lemmas beforehand and does not sort cases into local and global.

## 3. The responses Lakatos rejects

Chapter 1 section 4 ("Criticism of the conjecture by global counterexamples") names surrender, monster-barring, exception-barring, monster-adjustment and lemma-incorporation (CUP contents).

- **Monster-barring** claims the counterexample "never was a member of the domain"; **exception-barring** shrinks the domain to exclude it (Easwaran). Easwaran calls these "unproductive responses to counterexamples that he rejects". SKILL.md rules out the second in so many words: a list of exceptions does not give the user a claim that holds for every case it covers. It has no rule of its own for a term redefined to shut a case out. Monster-adjustment (ch. 1 section 4d) is not in Easwaran's list.
- Restriction without explanation risks "an empty tautology" (SEP), as in "For all Eulerian polyhedra … V − E + F = 2".
- The Teacher refuses "surreptitious changes in my position by sentences starting with 'I meant …'" (*Proofs and Refutations* I).
- **Surrender** is voiced by the "Popperian" student Gamma (SEP). The skill looks for the condition that saves the claim; it has no rule for a claim that no condition would save.

## 4. What is taken over, and what is not

- **Taken over:** counterexamples to the claim, and lemma-incorporation (chapter 1 section 4, Rule 2).
- **Not taken over:** proof-analysis and the local counterexample (Rules 1, 3 and 4); section 6, "Increasing content by deeper proofs", the content-increasing half of the method, which SEP calls "a deeper problem than finding the domain of validity"; section 7 (Rule 5 and "deductive guessing versus naive guessing", "increasing content by deductive guessing"); and the concept-stretching analysis of sections 8 ("Refutation by concept-stretching. A reappraisal of monster-barring") and 9 ("Unlimited concept-stretching destroys meaning and truth") (CUP contents). In those last sections Lakatos partly re-legitimises monster-barring against counterexamples that stretch a concept; SEP asks whether there is "any distinction to be drawn between interesting and frivolous concept-stretching".

## 5. Departures from Lakatos

- **Domain:** Lakatos wrote about informal mathematics. The skill takes any claim about every case (all, always, never, none): a rule, a generalisation or a property said to hold of every case.
- **No written proof to work from:** Rules 1 and 2 work on a proof whose lemmas have been listed. The skill starts from the claim and the cases, and goes back to the reasoning behind the claim when a case breaks it, to find the step (the lemma) that failed.
- **Where the cases come from:** first the user's own material, then the kinds of case the claim has not met yet. That order is the skill's; the rules quoted above set none.
- **Roles:** Lakatos's class of many students is compressed into one assistant, which raises the cases, judges whether each breaks the claim and builds the repair; in the book the class argues it out. The user can move the judgment with a new fact or a fault they show in the reasoning, as far as it reaches, and not by insistence.
- **What rests on the claim:** the skill ends with whether what the user was going to do on the strength of the claim still stands. That is the skill's addition.

## 6. A risk when a model does this

This is a risk finding, not support for the method. In *The Counterexample Game* (Drucker and Mahowald, 2026), one model instance proposed counterexamples to a definition, another repaired it, and the loop repeated:

- on a sample of 60 counterexamples, five human raters together judged 32% valid, while the model judge rated 60% valid; the judge accepts roughly twice as many as humans do;
- validity fell from 69% to 17-30% over a chain of counterexamples and repairs, as rated by the model; the authors say these figures are "probably best read as upper bounds";
- repairs became "a laundry list of exceptions", which is exception-barring.

The setup was model against model, on definitions, with no human in the loop. Two things in the skill bear on it: it looks first in the user's own material, where a case can be looked up, and it asks for the condition behind a case in place of a list of exceptions. It does not ask for each case's check to be written out, so a user who is going to rely on a case can ask for it. No study has tested this method with users; studies of AI that asks questions or plays devil's advocate (Danry et al.; Chiang et al.) used different setups and are distant analogues at best.

## 7. Lineage

- SEP: Lakatos thought "Hegelian language" could describe the growth of mathematics (*Proofs and Refutations*, p. 146). IEP: "Lakatos extended the range of critical rationalism into mathematics".
- Pease et al. formalised the same moves as a dialogue game.

## Sources

- "Imre Lakatos", *Stanford Encyclopedia of Philosophy*. https://plato.stanford.edu/entries/lakatos
- "Karl Popper: Critical Rationalism", *Internet Encyclopedia of Philosophy*. https://iep.utm.edu/karl-popper-critical-ratiotionalism
- I. Lakatos, "Proofs and Refutations (I)", *BJPS* 14 (53), 1963 (scan). https://m-u-l-t-i-p-l-i-c-i-t-y.org/media/pdf/Proofs-and-Refutations.pdf
- I. Lakatos, *Proofs and Refutations*, ed. J. Worrall and E. Zahar (Cambridge University Press), front matter and contents. https://assets.cambridge.org/97811071/13466/frontmatter/9781107113466_frontmatter.pdf
- K. Easwaran, "Rebutting and Undercutting in Mathematics", *Philosophical Perspectives* 29 (2015). https://www.kennyeaswaran.org/papers/rebutting-undercutting-math.pdf
- D. Drucker and K. Mahowald, *The Counterexample Game: Iterated Conceptual Analysis and Repair in Language Models* (arXiv:2605.03936, 2026). https://arxiv.org/html/2605.03936
- A. Pease et al., "Lakatos-style collaborative mathematics through dialectical, structured and abstract argumentation", *Artificial Intelligence* 246 (2017). https://www.pure.ed.ac.uk/ws/portalfiles/portal/33001190/pease_et_al_aij_1.pdf
- V. Danry et al., "Don't Just Tell Me, Ask Me" (CHI 2023). https://www.media.mit.edu/publications/don-t-just-tell-me-ask-me-ai-systems-that-intelligently-frame-explanations-as-questions-improve-human-logical-discernment-accuracy
- C.-W. Chiang et al., "Enhancing AI-Assisted Group Decision Making through LLM-Powered Devil's Advocate" (IUI 2024). https://dl.acm.org/doi/fullHtml/10.1145/3640543.3645199
