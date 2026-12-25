# cmsRun r8_cfg.py GENERATOR PROCESS NEVENTS SEED     GENERATOR: T Herwig 7 top order (0.118), M Herwig 7 multijet order (0.1244), P Pythia 8 CP5. PROCESS: G gg to gg, U quark quark to quark quark
import sys, FWCore.ParameterSet.Config as cms
name, proc, n, seed = sys.argv[-4], sys.argv[-3], int(sys.argv[-2]), int(sys.argv[-1])
process = cms.Process("GEN")
process.load("Configuration.StandardSequences.Services_cff"); process.load("SimGeneral.HepPDTESSource.pythiapdt_cfi"); process.load("FWCore.MessageService.MessageLogger_cfi")
process.load("PhysicsTools.HepMCCandAlgos.genParticles_cfi"); process.load("RecoJets.Configuration.GenJetParticles_cff"); process.load("RecoJets.Configuration.RecoGenJets_cff")
process.MessageLogger.cerr.FwkReport.reportEvery = 1000
process.source = cms.Source("EmptySource"); process.maxEvents = cms.untracked.PSet(input=cms.untracked.int32(n)); process.RandomNumberGeneratorService.generator.initialSeed = seed
from Configuration.Generator.Herwig7Settings.Herwig7_7p1SettingsFor7p2_cfi import *
from Configuration.Generator.Herwig7Settings.Herwig7StableParticlesForDetector_cfi import *
from Configuration.Generator.Herwig7Settings.Herwig7CH3TuneSettings_cfi import *
CH3 = ["herwig7CH3PDF", "herwig7CH3AlphaS", "herwig7CH3MPISettings", "herwig7StableParticlesForDetector"]
order = {"P": [], "T": ["hw_7p1SettingsFor7p2"] + CH3, "M": CH3 + ["hw_7p1SettingsFor7p2"], "C": CH3 + ["hw_7p1SettingsFor7p2", "back"]}[name]
element = ["set MEQCD2to2:Process " + {"G": "gg2gg", "U": "qq2qq"}[proc], "insert SubProcess:MatrixElements 0 MEQCD2to2"]
process.generator = cms.EDFilter("Herwig7GeneratorFilter", herwig7CH3SettingsBlock, herwig7StableParticlesForDetectorBlock, herwig7p1SettingsFor7p2Block, configFiles=cms.vstring(), crossSection=cms.untracked.double(1), filterEfficiency=cms.untracked.double(1), dataLocation=cms.string("${HERWIGPATH:-6}"), generatorModule=cms.string("/Herwig/Generators/EventGenerator"), eventHandlers=cms.string("/Herwig/EventHandlers"), repository=cms.string("${HERWIGPATH}/HerwigDefaults.rpo"), run=cms.string("R7"), runModeList=cms.untracked.string("read,run"), seed=cms.untracked.int32(seed),
    pp=cms.vstring("cd /", "read snippets/PPCollider.in", "cd /Herwig/Generators", "set EventGenerator:EventHandler:LuminosityFunction:Energy 13000.0", "cd /"),
    back=cms.vstring("cd /", "set /Herwig/Shower/AlphaQCD:AlphaIn 0.118"),
    hard=cms.vstring(*(["cd /Herwig/MatrixElements"] + element + ["cd /", "set /Herwig/Cuts/JetKtCut:MinKT 80*GeV", "set /Herwig/Cuts/JetKtCut:MaxKT 300*GeV", "set /Herwig/Cuts/Cuts:MHatMin 160*GeV"] + ["get " + x for x in ("/Herwig/Shower/AlphaQCD:AlphaIn", "/Herwig/Shower/ShowerHandler:MaxPtIsMuF", "/Herwig/Shower/ShowerHandler:EvolutionScheme", "/Herwig/Hadronization/HadronSelector:PwtSquark", "/Herwig/Hadronization/ColourReconnector:ReconnectionProbability", "/Herwig/UnderlyingEvent/MPIHandler:pTmin0", "/Herwig/Particles/p+:PDF")])),
    parameterSets=cms.vstring(*(["pp"] + order + ["hard"])))
if name == "P":
    from Configuration.Generator.Pythia8CommonSettings_cfi import *
    from Configuration.Generator.MCTunes2017.PythiaCP5Settings_cfi import *
    process.generator = cms.EDFilter("Pythia8GeneratorFilter", maxEventsToPrint=cms.untracked.int32(0), pythiaPylistVerbosity=cms.untracked.int32(0), filterEfficiency=cms.untracked.double(1), pythiaHepMCVerbosity=cms.untracked.bool(False), comEnergy=cms.double(13000.0),
        PythiaParameters=cms.PSet(pythia8CommonSettingsBlock, pythia8CP5SettingsBlock, processParameters=cms.vstring({"G": "HardQCD:gg2gg = on", "U": "HardQCD:qq2qq = on"}[proc], "PhaseSpace:pTHatMin = 80.", "PhaseSpace:pTHatMax = 300."), parameterSets=cms.vstring("pythia8CommonSettings", "pythia8CP5Settings", "processParameters")))
process.genParticles.src = cms.InputTag("generator", "unsmeared")
process.out = cms.OutputModule("PoolOutputModule", fileName=cms.untracked.string("file:gen.root"), compressionLevel=cms.untracked.int32(1), compressionAlgorithm=cms.untracked.string("ZLIB"), outputCommands=cms.untracked.vstring("drop *", "keep *_genParticles_*_*", "keep *_ak4GenJetsNoNu_*_*"))
process.p = cms.Path(process.generator * process.genParticles * process.genParticlesForJetsNoNu * process.ak4GenJetsNoNu); process.e = cms.EndPath(process.out)
