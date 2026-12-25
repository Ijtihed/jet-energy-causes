Two public simulated samples of the same kind of proton collisions, called a (or A) and b (or B), went through the same analysis. They may differ in the settings of the event generator, in the detector simulation or in the reconstruction; which is not told.

Observation: central jets, 50 to 300 GeV. Mean response (reconstructed / generated momentum), sample a minus sample b: gluon jets +1.10 +- 0.18 %, light-quark jets +0.28 +- 0.12 %, b jets +0.02 +- 0.08 %.

Printout of the standard comparison:
# gluon
jets: 8783 and 30009; 6 provenance features tested
difference of the mean response in %: total +1.10 +- 0.18 = content +0.77 +- 0.08 + unexplained +0.33 +- 0.15
split in %, slopes of B (slopes of A)
  total                      +1.10 +- 0.18   (+1.10)
  content                    +0.77 +- 0.08   (+0.76)
  unexplained                +0.33 +- 0.15   (+0.34)
  A part named by species and distance is a suspect, not a cause: a fault and a hidden difference of content look the same here.
# uds
jets: 19451 and 67326; 6 provenance features tested
difference of the mean response in %: total +0.28 +- 0.12 = content +0.23 +- 0.05 + unexplained +0.05 +- 0.10
split in %, slopes of B (slopes of A)
  total                      +0.28 +- 0.12   (+0.28)
  content                    +0.23 +- 0.05   (+0.22)
  unexplained                +0.05 +- 0.10   (+0.06)
  A part named by species and distance is a suspect, not a cause: a fault and a hidden difference of content look the same here.


Printout of a second, general program that compares every column (all jets above 50 GeV, all flavours together; flavour codes 1 to 5 = d, u, s, c, b, 21 = gluon, 0 = none):

jets 84017 and 288575
  mean response: +0.24 +- 0.05 % (A minus B)
  mean raw response: +0.23 +- 0.05 % (A minus B)
  mean raw charged over generated pT: +0.13 +- 0.10 % (A minus B)
  mean raw neutral over generated pT: -0.13 +- 0.04 % (A minus B)
  mean raw photon over generated pT: +0.13 +- 0.07 % (A minus B)
tails of the response, share of jets in %, A / B: below 0.5: 0.23 / 0.23, below 0.6: 0.66 / 0.67, below 0.7: 1.80 / 1.95, below 0.8: 5.76 / 6.07, above 1.2: 4.99 / 5.00, above 1.3: 1.31 / 1.29
distributions, largest differences (KS strength; above 1.9 is rarer than 1 in 1000):
    19.1  position in the file: largest gap at 1.99e+04; mean 2.307e+04 / 2.129e+04 (+34.1 sigma)
     4.6  number of kaons: largest gap at 2; mean 2.07 / 2.152 (-12.0 sigma)
     4.1  number of neutral hadrons: largest gap at 1; mean 1.499 / 1.559 (-10.7 sigma)
     4.1  share of neutral hadrons: largest gap at 0.026; mean 0.1388 / 0.144 (-7.9 sigma)
     3.7  share of baryons: largest gap at 0.0303; mean 0.08356 / 0.08796 (-7.2 sigma)
     3.7  particles below 0.5 GeV: largest gap at 3; mean 3.703 / 3.616 (+9.2 sigma)
     3.5  share of kaons: largest gap at 0.196; mean 0.1949 / 0.2005 (-7.4 sigma)
     2.8  number of baryons: largest gap at 1; mean 0.9294 / 0.9601 (-6.2 sigma)
     2.7  share of decayed strange hadrons: largest gap at 0.0123; mean 0.1175 / 0.1205 (-4.1 sigma)
A minus B in %, in steps of another column, least even first (strength; above 4 is rare):
     6.6  raw neutral over generated pT against parton flavour: [-inf,1):+0.35 [1,2):-0.27 [2,4):-0.43 [4,5):+0.18 [5,21):-0.18 [21,inf):+0.02
     6.2  response against parton flavour: [-inf,1):+0.25 [1,2):+0.40 [2,4):+0.26 [4,5):+0.36 [5,21):+0.04 [21,inf):+0.71
     5.6  response against number of leptons: [0,1):+0.34 [1,inf):+0.02
     5.6  raw response against parton flavour: [-inf,1):+0.32 [1,2):+0.41 [2,4):+0.20 [4,5):+0.30 [5,21):+0.05 [21,inf):+0.66
     5.6  response against number of decayed b hadrons: [0,1):+0.41 [1,2):+0.04 [2,inf):+0.04
     5.2  raw neutral over generated pT against energy fraction, neutral: [0,0.0167):-0.01 [0.0167,0.0285):+0.00 [0.0285,0.0444):+0.03 [0.0444,0.065):+0.01 [0.065,0.0928):+0.03 [0.0928,0.134):+0.01 [0.134,0.213):+0.02 [0.213,inf):+0.19
     5.1  response against farthest origin of b hadrons, cm: [0,0.191):+0.41 [0.191,0.192):+0.00 [0.192,0.193):-0.13 [0.193,0.193):-0.09 [0.193,inf):+0.28
