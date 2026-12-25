# Which comparison may be made with which?

My gluon number is much smaller than the one CMS uses. Is it wrong, or does it compare something else? Here are all numbers side by side. Percent of the response, one program minus the other.

## The numbers
| | Programs | Gluon minus u, d, s jets, 50 to 100 GeV | 100 to 200 GeV |
|---|---|---|---|
| **A. In use at CMS** | Herwig++ 2.3 (EE3C) minus Pythia 6.4 (Z2*) | +1.85 | +1.38 |
| **B. My method on such programs** | Herwig++ (CUETHS1) minus Pythia 6 (Z2*) | +1.99 ± 0.26 | +2.20 ± 0.63 |
| **C. CMS files of 2018** (`Summer16_07Aug2017_V15_Flavor`) | "Herwig" minus "Pythia8" | +2.50 | +2.13 |
| **D. My method on such programs** | Herwig++ (CUETHS1) minus Pythia 8 (CUETP8M1) | +2.08 ± 0.24 | +2.36 ± 0.71 |
| **E. Today's programs, my method** | Herwig 7 (CH3) minus Pythia 8 (CP5) | +0.62 ± 0.07 | +0.56 ± 0.07 |
| **F. Today's programs, a CMS thesis** (A. Potrebko, Riga 2025, Figure 6.17) | Herwig 7 (CH3) minus Pythia 8 (CP5) | +0.43 | +0.43 |

A goes with B, C goes with D, and E goes with F. **The gluon number became small when Herwig++ was replaced by Herwig 7.** In gluon jets Herwig++ makes fewer kaons than Pythia, Herwig 7 makes more ([case 18](cases/18_older_programs/RESULT.md)).

## What is the same and what is not
| | A | B, D | C | E | F |
|---|---|---|---|---|---|
| Simulated year | 2012, 8 TeV | 2015, 13 TeV | 2016, 13 TeV | 2016, 13 TeV, final version | 2016 to 2018, 13 TeV, final version |
| Jets | R = 0.5 | R = 0.4 | R = 0.4 | R = 0.4 | R = 0.4 |
| Quantity | mean response; the paper defines it relative to the jet opposite a Z boson | mean | fitted corrections; not stated in the files | mean | **median,** fitted curves |
| What counts as a gluon jet | older parton label of CMS ("physics definition") | nearest parton of the hard event | parton label of CMS, by the thesis | true label from the hard event, top pairs | parton label of CMS |
| Events | multijet, Z + jet | multijet | not stated in the files | top pairs | multijet, top pairs, Z + jet |
| Errors | not public | statistical | not public; V10 and V15 differ by up to 0.4 | statistical | bands in the figure, not read |

**Allowed:** gluon minus light-quark jets, or b minus light-quark jets, in one step of momentum. The zero point drops out of these differences. **Not allowed:** a single number of one column against a single number of another without its zero point; b jets of multijet events against b jets of top pairs, because gluons that split into two b quarks count differently.

## Which Herwig is in the files of 2018?
The files say "Herwig" and no version. Two independent reasons speak for Herwig++.

**1. The numbers.** Five numbers of the files against both pairs of programs, with 0.3% as assumed error of the files (`python -m jetscope.comparisons`):

| Minus u, d, s jets | Gluon, 50 to 100 | Gluon, 100 to 200 | b, 50 to 100 | b, 100 to 200 | b, 200 to 300 GeV | Chi-square for 5 |
|---|---|---|---|---|---|---|
| CMS files of 2018 | +2.50 | +2.13 | +0.06 | +0.53 | +1.11 | |
| Herwig++ minus Pythia 8 | +2.08 | +2.36 | −0.06 | +0.76 | +1.67 | **4.6** (probability 0.47) |
| Herwig 7 minus Pythia 8 | +0.62 | +0.56 | +0.41 | +0.82 | +2.10 | **75.5** |

All values were known before I calculated this, so it is a calculation and not a test with a rule.

**2. The documents.** The thesis says that "a private set of corrections using herwig++ and pythia 8 was derived with early Run 2 samples", and cites R. C. Aggleton, A. Karavdina and A. Hinzmann, "Flavour-dependent jet energy corrections for 2016 Monte Carlo", CMS note AN-2018/109, May 2018 (its reference 310). The public files came online on 10 May 2018 (V10, commit 663a5b743c of `cms-jet/JECDatabase`) and 5 November 2018 (V15, commit c7bc581e40, "Herwig sample with more stats"). The account that added both is `karavdin`. The thesis also speaks of a "pythia 8/herwig++ analysis" for the version called Autumn18.

INFERENCE: the files of 2018 were made with Herwig++. I have not seen the note, it is internal. **One sentence from the group settles it.**

## What stays unexplained
- Light-quark jets of 50 to 100 GeV in multijet events: my median is 4 errors away from the thesis. In top pairs it is not. Not understood.
- C against D for b jets of 200 to 300 GeV: +1.11 against +1.67 ± 0.17, 1.6 errors. In the samples of 2015 most of this number is the double simulation, so the way b jets are chosen matters.
- Whether the number in use should be replaced is not for me to say. It is larger than what today's programs give for gluon jets, and smaller than what they give for b jets.
