# reco.sh GROUP ARM STARTS...    reconstruction without pileup of some blocks (one at a time, needs 3.9 GB), then one row per jet
source /cvmfs/cms.cern.ch/cmsset_default.sh; cd $HOME/..; C=$PWD; export CMS_PATH=$C/site; H=$C/h4; g=$1; a=$2; shift 2; T=$H/r_${a}_$g; mkdir -p $T; exec 9> $C/lock/reco; flock 9
while [ $(awk '/MemAvailable/ {print int($2/1024)}' /proc/meminfo) -lt 4800 ]; do sleep 5; done
I=$(for s in "$@"; do echo file:$H/s_${a}_$s/sim.root; done | paste -sd,); cd CMSSW_10_6_49/run && eval `scram runtime -sh`; date
[ -f $T/reco.root ] || { cmsRun c1b_reco.py "$I" $T/part.root > $T/reco.log 2>&1 && mv $T/part.root $T/reco.root; }; echo "reco exit $?"; date; cd $H && python h4_meas.py $T/jets.json $T/reco.root
