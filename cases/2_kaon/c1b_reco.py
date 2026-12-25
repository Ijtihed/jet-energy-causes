# Digitisation without pileup and standard reconstruction, plus corrected jets. cmsRun c1b_reco.py file:IN.root[,file:IN2.root] OUT.root
import sys, FWCore.ParameterSet.Config as cms
from reco_cfg import process
process.source.fileNames = cms.untracked.vstring(*sys.argv[-2].split(",")); process.maxEvents.input = -1
process.load("JetMETCorrections.Configuration.JetCorrectors_cff")
process.jetsCorr = cms.EDProducer("CorrectedPFJetProducer", src=cms.InputTag("ak4PFJetsCHS"), correctors=cms.VInputTag("ak4PFCHSL1FastL2L3Corrector"))
process.jcor = cms.Path(process.ak4PFCHSL1FastL2L3CorrectorChain + process.jetsCorr); process.schedule.insert(-2, process.jcor)
process.AODSIMoutput.fileName = "file:" + sys.argv[-1]; process.AODSIMoutput.outputCommands = cms.untracked.vstring("drop *", "keep *_jetsCorr_*_*", "keep recoPFJets_ak4PFJetsCHS_*_*", "keep recoPFJets_ak4PFJets_*_*", "keep *_ak4GenJetsNoNu_*_*", "keep *_genParticles_*_*", "keep *_fixedGridRhoFastjetAll_*_*", "keep recoPFCandidates_particleFlow__*")
process.MessageLogger.cerr.FwkReport.reportEvery = 10
