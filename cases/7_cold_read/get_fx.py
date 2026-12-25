# published merged configuration plus print-outs of the final settings
from c1b_gen import process
H = "/Herwig/Shower/"
process.generator.hw_user_settings += ["get %s%s:%s" % (H, h, k) for h in ("FxFxHandler", "ShowerHandler") for k in ("EvolutionScheme", "IntrinsicPtGaussian", "MaxPtIsMuF", "RestrictPhasespace", "PDFARemnant", "PDFBRemnant", "SpinCorrelations")] + ["get " + H + "AlphaQCD:AlphaIn", "get " + H + "KinematicsReconstructor:ReconstructionOption", "get " + H + "KinematicsReconstructor:InitialStateReconOption", "get /Herwig/Hadronization/PartonSplitter:Split", "get /Herwig/Hadronization/HadronSelector:PwtSquark"]
