# Detector simulation of picked generator events, production settings. cmsRun c1b_sim.py PICK.json START COUNT OUT.root FIX(0/1)
import sys, json, FWCore.ParameterSet.Config as cms
from step1_cfg import process
pick, start, count, out, fix = sys.argv[-5], int(sys.argv[-4]), int(sys.argv[-3]), sys.argv[-2], sys.argv[-1]
P = json.load(open(pick))["picked"][start:start + count]; files = sorted(set(p["file"] for p in P))
process.source.fileNames = cms.untracked.vstring(*["file:" + str(f) for f in files]); process.source.eventsToProcess = cms.untracked.VEventRange(*["%d:%d:%d-%d:%d:%d" % (2 * (p["run"], p["lumi"], p["ev"])) for p in P])
process.source.duplicateCheckMode = cms.untracked.string("noDuplicateCheck"); process.maxEvents.input = -1; process.g4SimHits.Generator.FixOfFinalStateRadiation = cms.bool(fix == "1")
process.RandomNumberGeneratorService.g4SimHits.initialSeed = 900000 + start      # the same in both arms
process.RAWSIMoutput.fileName = "file:" + out; process.MessageLogger.cerr.FwkReport.reportEvery = 10
print("%d events, switch %s" % (len(P), fix))
