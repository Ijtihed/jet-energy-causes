# Changes to the CMS Herwig settings (T), one group each. Values from Herwig 7.2.2 defaults and, for V, from the files of Herwig 7.1
H = "/Herwig/Hadronization/"
LIGHT = lambda a, b, c: ["set %sClusterFissioner:%s %s" % (H, k, v) for k, v in (("ClMaxLight", a), ("ClPowLight", b), ("PSplitLight", c))]
UD = ["set %sPartonSplitter:Split ud" % H]
MODS = {
    "T": [],
    "S": ["set %sHadronSelector:PwtSquark 0.291717" % H],
    "X": UD,
    "V": UD + LIGHT(3.002538, 1.424265, 0.847541) + ["set %s%s" % (H, x) for x in (
        "ClusterFissioner:ClMaxBottom 3.911", "ClusterFissioner:ClPowBottom 0.6375", "ClusterFissioner:PSplitBottom 0.5306", "ClusterDecayer:ClSmrBottom 0.0204", "HadronSelector:SingleHadronLimitBottom 0.0",
        "ClusterFissioner:ClMaxCharm 3.638218", "ClusterFissioner:ClPowCharm 2.331856", "ClusterFissioner:PSplitCharm 1.233994", "ClusterDecayer:ClSmrCharm 0.0", "HadronSelector:SingleHadronLimitCharm 0.0",
        "HadronSelector:PwtSquark 0.665563", "HadronSelector:PwtDIquark 0.439018")] + ["set /Herwig/Shower/PTCutOff:pTmin 1.222798*GeV"],
    "L": LIGHT(3.649, 2.780, 0.899),
    "B": ["set %sColourReconnector:Algorithm Baryonic" % H, "set %sColourReconnector:ReconnectionProbabilityBaryonic 0.7" % H, "set %sColourReconnector:ReconnectionProbability 0.95" % H],
    "H": ["read snippets/EvolutionScheme-DotProduct.in", "set /Herwig/Shower/AlphaQCD:AlphaIn 0.1186", "set /Herwig/Shower/PTCutOff:pTmin 0.958*GeV"],
    "F": ["read snippets/EvolutionScheme-DotProduct.in", "set /Herwig/Shower/AlphaQCD:AlphaIn 0.1244"],      # shower as in the public merged multijet samples (RESULT_T3)
}
ASK = ["get " + x for x in ("/Herwig/Shower/AlphaQCD:AlphaIn", "/Herwig/Shower/PTCutOff:pTmin", "/Herwig/Shower/ShowerHandler:EvolutionScheme", H + "HadronSelector:PwtSquark", H + "HadronSelector:PwtDIquark", H + "PartonSplitter:Split", H + "PartonSplitter:SplitPwtSquark", H + "ClusterFissioner:ClMaxLight", H + "ColourReconnector:Algorithm", H + "ColourReconnector:ReconnectionProbability")]
