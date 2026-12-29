# What changed from main_codex.tex to main_codex_edited.tex

main.tex (v3.5) is untouched. The new file uses the same figures, tables, bibliography, links and appendix code list, so it builds the same way (`pdflatex main_codex_edited`, `bibtex main_codex_edited`, then `pdflatex` twice). It compiles cleanly to 20 pages, with no undefined references or overfull boxes.

## 1. Tone (the main job)

The Codex draft is accurate in most places, but it reads as AI-written for three reasons. I changed all three throughout.

- **Choppy sentences.** Most paragraphs were strings of 10–15-word sentences, each stating one fact ("We measured X. This gave Y. Y differed from Z."). I joined related facts into longer sentences with ordinary connectives (because, so, whereas, which, then). That is how a physics paper usually moves between a result and what it means.
- **Rhetorical questions and detective narration.** I removed nearly all of them: "Why would an error of about 4.4% persist…?", "Could we calculate that relation…?", "Which cells should contribute…?", "The magnitude gave us a clue", "An important detail emerged", "We had identified the correction", "These calculations return us to the reason for studying a discrete vacuum". Each one became a plain statement of the motivation or the result.
- **Tense.** Codex put everything in the past tense. I used the past tense for what we did and the present tense for results that still hold ("the force falls as d^-2.007", "the two charges converge"), which is the normal convention.

I also restored a short motivating sentence at the start of the Introduction: the question of what lies underneath curvature. Codex had opened on "a question about particles", which loses the reason the programme exists.

## 2. Errors corrected

| Where | Codex text | Problem | Fix |
|---|---|---|---|
| Sec. 8, "Which modes determine the magnitude?" | "The corrected stiffness varied approximately in proportion to r" | Not what the records show. Halving r gives κ ratios of 0.76 (GC227), 0.78 (GC231) and 0.66 (GC233), so the dependence is weaker than proportional. GC227's own forecast of linear dependence failed for this reason. | "depends on r: halving r lowers it by roughly a quarter to a third" |
| Sec. 1.2 | Carlip cited alongside Puthoff/Haisch/Rueda as one of the "earlier studies" | Carlip (1993) is a critique of that work, not a contribution to it | Says that Carlip identified an error in the derivation |
| Eq. (1) and the appendix Green-function equation | Equations ended in a comma followed by a new sentence | Punctuation | Ended with periods |
| Table 2 (absolute force) | Used `\hline` | Every other table uses booktabs rules | Changed to `\toprule/\midrule/\bottomrule` |
| Sec. 4 | "g = exp(h), where h here denotes a matrix perturbation" | h is already the lattice spacing in Sec. 3 | Renamed it H, "a small symmetric matrix" |
| Sec. 8 | "Dirac–Kähler" and "Kähler–Dirac" both used for the same field | Inconsistent | Dirac–Kähler throughout |
| Sec. 8 field-by-field | The Wilson-fermion-versus-scalar comparison had been dropped | Restored from v3.5, with the qualifier the record needs: "six scalars" holds with exactly curved cells (GC206). On flat-built cells the ratio is about 3. | "with exactly curved cells one fermion outweighs about six scalars (GC206)" |
| Sec. 2 | Said only that the DK fermion needs no Wilson term | Didn't say why that matters | One clause added: regulator–curvature coupling can flip the sign, as Sec. 8 shows |
| Acknowledgments | Codex "prepared this revision" | No longer the full story | Adds that Claude edited this version, and Codex prepared the revision it is based on |

I checked every number in the draft against main.tex v3.5 or, for the GC202–235 material that v3.5 doesn't contain, against the study notes in Model-Gc `results/`. These all match: 0.00582(4), 0.0060(8), 0.1077(5), 0.120(10), 1.12 ± 0.10, 1.05 ± 0.14, 0.1072/0.1073, 1604 of 5120, and 31%.

## 3. Small structural changes

- Section titles now name the topic instead of describing an activity: "The vacuum response", "Gravitational waves and a single Newton constant", "The static geometry chosen by the vacuum", "Time-dependent sources", "Cells built from randomly placed events", "Curvature in 2+1 dimensions", "The curvature term in the regulator", "Curvature from the network itself", "What sets the magnitude", "A vertex-counting test in 2+1 dimensions". Sec. 9.1 is renamed "Next steps", the name you set as standing style in v3.
- The planar section now explains the earlier failed linear-extrapolation test right where the charge profile is introduced, as v3.5 did.
- At the end of the dissimilar-knot section I added one sentence saying what the convergence of the two charges means: they approach each other as GR requires.
- The abstract now opens with the question and the model in two sentences, then gives the static results and the spinor and random-network results in one paragraph each.

## 4. Points for you to decide (not changed)

- **Planck length.** "At the masses used here the induced Planck length is several lattice spacings" appears both here and in v3.5. For the static Dirac–Kähler vacuum, G = 1/(4πK) ≈ 0.016 in lattice units, which gives a Planck length of about 0.13 spacings, so the sentence seems to describe the spinor designs, not the static one. It is worth either qualifying the sentence or checking it.
- The Codex draft dropped v3.5's Assumptions list (Euclidean signature, declared coupling, subtraction and so on). I followed the Codex structure and did not restore it. Some of that content still appears inline.
- **Code links.** These still point to the same pinned commits as main.tex.

## 5. Added 2026-12-29 at Richard's request

Two sentences were added at the start of the abstract's second paragraph and as a new second paragraph of the Discussion: "The CVM shows that gravitational attraction can arise as the response of the matter vacuum to energy on a discrete spacetime of counted events, with no gravitational action assumed. The idea is Sakharov's; what is new is the demonstration that it works on a discrete substrate, with forecasts made in advance."

## 6. Codex review corrections (2026-12-29)

- The Planck-length sentence was removed from the appendix (G = 1/(4πK) = 0.0164 gives about 0.13 lattice spacings in the static vacuum).
- Abstract: "the same vacuum carries tensor waves" is now "Extending the CVM to lattice spinors, we find that the vacuum carries…", since the static and tensor calculations use different matter.
- Abstract: "required by the Lichnerowicz identity" is now "motivated by", because extending the identity to this Wilson regulator is a modeling choice.
- Knot section: the 4.4% shortfall is now qualified as "nearly constant for d ≥ 8 and independent of coupling"; at d = 6 the ratio is 0.969–0.971.
- Discussion: the passive charge is measured in "an independently imposed clock-rate gradient", not a gradient "imposed by the other" body.
