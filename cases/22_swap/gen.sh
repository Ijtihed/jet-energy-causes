# gen.sh SEED NEVENTS      events of the test, and the list of those that pass the selection
source /cvmfs/cms.cern.ch/cmsset_default.sh; cd $HOME/..; C=$PWD; export CMS_PATH=$C/site; H=$C/h4; cd CMSSW_10_6_30_patch1/src && eval `scram runtime -sh`; mkdir -p $H/g_$1 && cd $H/g_$1 && cat > run_cfg.py <<X
import sys; sys.path.insert(0, "$H")
from h4_gen_cfg import process
import FWCore.ParameterSet.Config as cms
process.maxEvents.input = $2; process.RAWSIMoutput.fileName = "file:gen.root"; process.source.firstLuminosityBlock = cms.untracked.uint32($1); process.MessageLogger.cerr.FwkReport.reportEvery = 500
process.RandomNumberGeneratorService.generator.initialSeed = 7000 + $1; process.RandomNumberGeneratorService.VtxSmeared.initialSeed = 8000 + $1
X
date; cmsRun run_cfg.py > cms.log 2>&1; echo "cmsRun exit $?"; date; ls -la gen.root; python $H/h4_pick.py $H/pick_$1.json $H/g_$1/gen.root
