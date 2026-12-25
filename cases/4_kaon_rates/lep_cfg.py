# cmsRun lep_cfg.py NAME NEVENTS SEED     e+e- to hadrons at 91.2 GeV.  T, M: settings of the published top and multijet requests, in their order. D: Herwig default. P: Pythia 8 CP5
import sys, FWCore.ParameterSet.Config as cms
name, n, seed = sys.argv[-3], int(sys.argv[-2]), int(sys.argv[-1]); decay = name.endswith("d"); name = name.rstrip("d")      # Td, Md, Dd, Pd: K0_S and Lambda decay, as in the published LEP numbers
process = cms.Process("GEN")
process.load("Configuration.StandardSequences.Services_cff"); process.load("SimGeneral.HepPDTESSource.pythiapdt_cfi"); process.load("FWCore.MessageService.MessageLogger_cfi")
process.load("PhysicsTools.HepMCCandAlgos.genParticles_cfi"); process.load("GeneratorInterface.RivetInterface.rivetAnalyzer_cfi")
process.MessageLogger.cerr.FwkReport.reportEvery = 5000
process.source = cms.Source("EmptySource"); process.maxEvents = cms.untracked.PSet(input=cms.untracked.int32(n)); process.RandomNumberGeneratorService.generator.initialSeed = seed
if name == "P":
    from Configuration.Generator.Pythia8CommonSettings_cfi import *
    from Configuration.Generator.MCTunes2017.PythiaCP5Settings_cfi import *
    process.generator = cms.EDFilter("Pythia8GeneratorFilter", maxEventsToPrint=cms.untracked.int32(0), pythiaPylistVerbosity=cms.untracked.int32(0), filterEfficiency=cms.untracked.double(1), pythiaHepMCVerbosity=cms.untracked.bool(False), comEnergy=cms.double(91.2), ElectronPositronInitialState=cms.untracked.bool(True),
        PythiaParameters=cms.PSet(pythia8CommonSettingsBlock, pythia8CP5SettingsBlock, processParameters=cms.vstring("PDF:lepton = off", "WeakSingleBoson:ffbar2gmZ = on", "23:onMode = off", "23:onIfAny = 1 2 3 4 5"), parameterSets=cms.vstring("pythia8CommonSettings", "pythia8CP5Settings", "processParameters")))
else:
    from Configuration.Generator.Herwig7Settings.Herwig7_7p1SettingsFor7p2_cfi import *
    from Configuration.Generator.Herwig7Settings.Herwig7StableParticlesForDetector_cfi import *
    from Configuration.Generator.Herwig7Settings.Herwig7CH3TuneSettings_cfi import *
    seven_one = cms.vstring("set /Herwig/Hadronization/PartonSplitter:Split ud", "get /Herwig/Hadronization/PartonSplitter:Split")
    order = {"X": ["hw_7p1SettingsFor7p2", "herwig7CH3PDF", "herwig7CH3AlphaS", "herwig7CH3MPISettings", "herwig7StableParticlesForDetector", "seven_one"], "T": ["hw_7p1SettingsFor7p2", "herwig7CH3PDF", "herwig7CH3AlphaS", "herwig7CH3MPISettings", "herwig7StableParticlesForDetector"], "M": ["herwig7CH3PDF", "herwig7CH3AlphaS", "herwig7CH3MPISettings", "herwig7StableParticlesForDetector", "hw_7p1SettingsFor7p2"], "D": ["herwig7StableParticlesForDetector"]}[name]
    process.generator = cms.EDFilter("Herwig7GeneratorFilter", herwig7CH3SettingsBlock, herwig7StableParticlesForDetectorBlock, herwig7p1SettingsFor7p2Block, configFiles=cms.vstring(), crossSection=cms.untracked.double(1), filterEfficiency=cms.untracked.double(1), dataLocation=cms.string("${HERWIGPATH:-6}"), generatorModule=cms.string("/Herwig/Generators/EventGenerator"), eventHandlers=cms.string("/Herwig/EventHandlers"), repository=cms.string("${HERWIGPATH}/HerwigDefaults.rpo"), run=cms.string("LEP"), seven_one=seven_one, runModeList=cms.untracked.string("read,run"), seed=cms.untracked.int32(seed),
        ee=cms.vstring("cd /", "read snippets/EECollider.in", "cd /Herwig/MatrixElements", "insert SubProcess:MatrixElements 0 MEee2gZ2qq", "cd /Herwig/Generators", "set EventGenerator:EventHandler:LuminosityFunction:Energy 91.2", "cd /", "get /Herwig/Shower/AlphaQCD:AlphaIn", "get /Herwig/Hadronization/HadronSelector:PwtSquark", "get /Herwig/Hadronization/HadronSelector:PwtDIquark", "get /Herwig/Hadronization/ClusterFissioner:ClMaxBottom", "get /Herwig/Hadronization/ColourReconnector:Algorithm"), parameterSets=cms.vstring(*(order + ["ee"])))
if decay and name == "P": process.generator.PythiaParameters.processParameters += ["ParticleDecays:limitTau0 = off"]
if decay and name != "P": process.generator.parameterSets = [x for x in process.generator.parameterSets if x != "herwig7StableParticlesForDetector"]
process.genParticles.src = cms.InputTag("generator", "unsmeared")
process.rivetAnalyzer.HepMCCollection = cms.InputTag("generator:unsmeared"); process.rivetAnalyzer.AnalysisNames = cms.vstring("ALEPH_1996_S3486095", "DELPHI_1996_S3430090", "PDG_HADRON_MULTIPLICITIES", "SLD_1999_S3743934", "SLD_2004_S5693039", "ALEPH_1995_I382179", "OPAL_1997_S3396100", "SLD_2002_S4869273", "DELPHI_2011_I890503"); process.rivetAnalyzer.OutputFile = cms.string("out.yoda"); process.rivetAnalyzer.CrossSection = cms.double(1); process.rivetAnalyzer.useGENweights = cms.bool(False)
process.out = cms.OutputModule("PoolOutputModule", fileName=cms.untracked.string("file:gen.root"), compressionLevel=cms.untracked.int32(1), compressionAlgorithm=cms.untracked.string("ZLIB"), outputCommands=cms.untracked.vstring("drop *", "keep *_genParticles_*_*"))
process.p = cms.Path(process.generator * process.genParticles * process.rivetAnalyzer); process.e = cms.EndPath(process.out)
