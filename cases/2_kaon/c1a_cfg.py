# Production SIM settings (step1_cfg.py, made by cmsDriver with the published command), with a HepMC text file as input. cmsRun c1a_cfg.py IN OUT FIX(0/1/none)
import os, sys, FWCore.ParameterSet.Config as cms
from step1_cfg import process
a = sys.argv[sys.argv.index("c1a_cfg.py") + 1:] if "c1a_cfg.py" in sys.argv else sys.argv[-3:]
process.source = cms.Source("MCFileSource", fileNames=cms.untracked.vstring("file:" + a[0]), firstLuminosityBlockForEachRun=cms.untracked.VLuminosityBlockID()); process.maxEvents.input = int(os.environ.get("C1_MAXEV", "-1"))
tag = cms.InputTag("source", "generator"); process.g4SimHits.HepMCProductLabel = tag; process.g4SimHits.Generator.HepMCProductLabel = tag
if a[2] != "none": process.g4SimHits.Generator.FixOfFinalStateRadiation = cms.bool(a[2] == "1")
process.RAWSIMoutput.fileName = "file:" + a[1]; process.RAWSIMoutput.outputCommands = cms.untracked.vstring("drop *", "keep *_g4SimHits_*_*", "keep *_source_*_*")
if hasattr(process.g4SimHits, "LHCTransport"): process.g4SimHits.LHCTransport = cms.bool(False)      # beam-line transport of forward protons, needs a module that is not part of the SIM step
process.MessageLogger.cerr.FwkReport.reportEvery = 50
print("switch: %s" % (process.g4SimHits.Generator.FixOfFinalStateRadiation if hasattr(process.g4SimHits.Generator, "FixOfFinalStateRadiation") else "not in this release"))
