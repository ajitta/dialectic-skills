# Toulmin's warrant: theory reference

SKILL.md says what the skill does; this file says where the method comes from and where the skill departs from it. Everything here is paraphrased from the sources at the end unless quoted. Bracketed numbers refer to the numbered sources at the end.

## 1. Toulmin's layout

- **Source.** Stephen Toulmin, *The Uses of Argument* (1958; updated edition 2003), ch. III, "The Layout of Arguments" [3]. Toulmin's aim was to attack the assumption that any significant argument can be put in formal, deductive terms [1][4].
- **The six elements** (claim, data, warrant, qualifier, backing, rebuttal) are used in Toulmin's sense [2][4]; page references below follow Verheij (2009) [4], which gives the 1958 page before the slash and the 2003 page after it. Warrants are "general, hypothetical statements, which can act as bridges" (98/91), often true only "generally"; a rebuttal gives "circumstances in which the general authority of the warrant would have to be set aside" (101/94).
- **Wording.** Toulmin's own questions are "What have you got to go on?" and "How do you get there?". The backing question in the form "Why do you think that the warrant holds?" is Verheij's paraphrase, not Toulmin's [4].
- **Known problems.** Several authors (Schellens, Johnson, Freeman) object that data and warrant cannot always be told apart, and warrants are general statements, which sits badly with singular data [2]. The layout describes an argument; it does not by itself tell good warrants from bad.

## 2. What the skill takes from it

- **The warrant and the rebuttal.** The layout does not by itself tell a good warrant from a bad one, so the skill says the warrant of a step out loud, asks in which cases it fails, and holds this case against those. Those cases are Toulmin's rebuttals.
- **The qualifier** has no step of its own: how far the reasons carry the conclusion is what the skill judges.
- **The backing** is not asked for.

## 3. Departures and additions

- **One step, not the whole layout.** The skill looks first at the step the decision leans on most, and does not set the argument out element by element.
- **Who supplies the warrant.** In Toulmin's layout the arguer answers the challenges. Here the assistant usually supplies an unstated warrant. That is the method's main risk in a chat (an invented premise) and the reason for saying the warrant out loud: the user can see it, and a fault they show in it changes the judgment.
- **What the argument passed over.** The case is held against everything the material holds, and not only against the reasons given.
- **Two findings kept apart.** That the reasons do not carry the conclusion is one finding; that the evidence goes against it is another. The skill says which of the two it has.
- **The judgment, and what follows from it:** the skill says how far the conclusion can be relied on and hands over what to do or send in its place, or the one check that would settle the matter. This is the skill's own.

## 4. Neighbouring methods the skill does not follow

- **Walton's argumentation schemes** (Walton, Reed & Macagno, *Argumentation Schemes*, CUP 2008) are defeasible forms of argument, sixty-five of them in the compendium, each assessed by its critical questions; real arguments often fit several schemes, and the set is open-ended [12]. The skill neither sorts an argument into a scheme nor goes through a scheme's questions. The two are close all the same: Verheij distinguishes four types of critical question and says of one that "Some critical questions are like Toulmin's notion of rebuttal" [4].
- **Pragma-dialectics** (van Eemeren and Grootendorst) models a critical discussion between two parties, in four stages, under ten rules [7][10]. One assistant examining an argument is no such discussion, and the skill takes none of the rules over.
- **Walton and Krabbe's six dialogue types** are a taxonomy rather than a procedure.

## 5. Evidence

- **With models.** LMs prompted with Toulmin's model produce claim, reason and warrant triples judged by humans (Gupta et al. [5]); Toulmin-derived questions put to the model's own reasoning improved it on MT-Bench (Castagna et al. [6]). Neither study measures whether a user reasons better.
- **With people.** Most of the argument-mapping evidence concerns learners who build maps themselves: about 0.8 of a standard deviation in intensive courses, a figure attributed to van Gelder, who co-wrote the chapter and developed the Rationale software [49]. Being handed a finished examination is not what was measured.

## Sources

- [1] "Argument and Argumentation", *Stanford Encyclopedia of Philosophy*. https://plato.stanford.edu/entries/argument/
- [2] F. H. van Eemeren et al. (2014), "Toulmin's Model of Argumentation", *Handbook of Argumentation Theory*. https://link.springer.com/rwe/10.1007/978-94-007-6883-3_4-1
- [3] S. Toulmin, *The Uses of Argument*, updated ed. (CUP 2003), sample with contents. http://assets.cambridge.org/97805218/27485/sample/9780521827485ws.pdf
- [4] B. Verheij (2009), "The Toulmin Argument Model in Artificial Intelligence". https://www.ai.rug.nl/~verheij/publications/pdf/toulmin2009.pdf
- [5] Gupta, Zuckerman, O'Connor (ACL 2024), "Harnessing Toulmin's theory for zero-shot argument explication". https://aclanthology.org/2024.acl-long.552
- [6] Castagna, Sassoon, Parsons (2024), "Critical-Questions-of-Thought". https://arxiv.org/abs/2412.15177
- [7] van Eemeren & Grootendorst (2004), *A Systematic Theory of Argumentation*, CUP preview (contents). https://api.pageplace.de/preview/DT0400.9780511162459_A23689806/preview-9780511162459_A23689806.pdf
- [10] "Pragma-dialectics", Wikipedia (the ten rules). https://en.wikipedia.org/wiki/Pragma-dialectics
- [12] L. Groarke (2009), review of Walton, Reed & Macagno, *Argumentation Schemes*, *Notre Dame Philosophical Reviews*. https://ndpr.nd.edu/reviews/argumentation-schemes
- [49] Davies, Barnett, van Gelder, "Using Computer-Aided Argument Mapping to Teach Reasoning". https://ecampusontario.pressbooks.pub/criticalthinking1234/chapter/introduction
