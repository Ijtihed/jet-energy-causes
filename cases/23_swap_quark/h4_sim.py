# cmsRun h4_sim.py PICK.json START COUNT OUT.root      detector simulation, production settings of 2016. The swap is chosen with JET_SWAP
import sys, json, FWCore.ParameterSet.Config as cms
from step1_cfg import process
pick, start, count, out = sys.argv[-4], int(sys.argv[-3]), int(sys.argv[-2]), sys.argv[-1]
P = json.load(open(pick))["picked"][start:start + count]
process.source.fileNames = cms.untracked.vstring(*["file:" + str(f) for f in sorted(set(p["file"] for p in P))]); process.source.eventsToProcess = cms.untracked.VEventRange(*["%d:%d:%d-%d:%d:%d" % (2 * (p["run"], p["lumi"], p["ev"])) for p in P])
process.source.duplicateCheckMode = cms.untracked.string("noDuplicateCheck"); process.maxEvents.input = -1
process.RandomNumberGeneratorService.g4SimHits.initialSeed = 700000 + start      # the same in all arms
process.RAWSIMoutput.fileName = "file:" + out; process.MessageLogger.cerr.FwkReport.reportEvery = 5
