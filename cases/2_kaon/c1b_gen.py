# GEN step with the published settings (gen_cfg.py). cmsRun c1b_gen.py OUT.root NEVENTS SEED
import os, sys, FWCore.ParameterSet.Config as cms
from gen_cfg import process
out, n, seed = sys.argv[-3], int(sys.argv[-2]), int(sys.argv[-1])
process.externalLHEProducer.args = cms.vstring("/cvmfs/cms.cern.ch/phys_generator/gridpacks/2017/13TeV/madgraph/V5_2.6.5/QCD_HT_LO_MLM/newPR/QCD_HT1000to1500_slc7_amd64_gcc700_CMSSW_10_6_19_tarball.tar.xz")     # HT 1000 to 1500 GeV, record 63076 (PREREG amendment 1)
process.maxEvents.input = n; process.externalLHEProducer.nEvents = n; process.RAWSIMoutput.fileName = "file:" + out
for m in ("externalLHEProducer", "generator", "VtxSmeared"): getattr(process.RandomNumberGeneratorService, m).initialSeed = seed + {"e": 0, "g": 1, "V": 2}[m[0]]
process.source.firstRun = cms.untracked.uint32(1); process.source.firstLuminosityBlock = cms.untracked.uint32(seed)
process.schedule.remove(process.LHEoutput_step) if hasattr(process, "LHEoutput_step") else None
process.MessageLogger.cerr.FwkReport.reportEvery = 100
if os.environ.get("LHE_FILE"): process.externalLHEProducer.scriptName = cms.FileInPath("Configuration/GenProduction/data/copy_lhe.sh"); process.externalLHEProducer.args = cms.vstring(os.environ["LHE_FILE"])
