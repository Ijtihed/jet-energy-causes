import FWCore.ParameterSet.Config as cms
from Configuration.Generator.Pythia8CommonSettings_cfi import *
from Configuration.Generator.MCTunes2017.PythiaCP5Settings_cfi import *
generator = cms.EDFilter("Pythia8GeneratorFilter", maxEventsToPrint=cms.untracked.int32(0), pythiaPylistVerbosity=cms.untracked.int32(0), filterEfficiency=cms.untracked.double(1), pythiaHepMCVerbosity=cms.untracked.bool(False), comEnergy=cms.double(13000.0),
    PythiaParameters=cms.PSet(pythia8CommonSettingsBlock, pythia8CP5SettingsBlock, processParameters=cms.vstring("HardQCD:gg2gg = on", "PhaseSpace:pTHatMin = 80.", "PhaseSpace:pTHatMax = 300."), parameterSets=cms.vstring("pythia8CommonSettings", "pythia8CP5Settings", "processParameters")))
