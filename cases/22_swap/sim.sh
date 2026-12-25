# sim.sh START COUNT ARM     ARM: base, K, N, or plain (unchanged CMSSW_10_6_49, for check b)
source /cvmfs/cms.cern.ch/cmsset_default.sh; cd $HOME/..; C=$PWD; export CMS_PATH=$C/site; H=$C/h4; T=$H/s_$3_$1; mkdir -p $T; [ -f $T/sim.root ] && exit 0; mkdir $T/claim 2>/dev/null || { until [ -f $T/sim.root ] || [ -f $T/failed ]; do sleep 5; done; exit 0; }
A=SWAP49; [ $3 = plain ] && A=CMSSW_10_6_49; unset JET_SWAP; case $3 in K|N) export JET_SWAP=$3;; esac
while :; do for i in 1 2 3; do exec 9> $C/lock/sim$i; flock -n 9 && [ $(awk '/MemAvailable/ {print int($2/1024)}' /proc/meminfo) -gt 3500 ] && break 2; exec 9>&-; done; sleep $((5 + RANDOM % 5)); done
cd $A/run && eval `scram runtime -sh`; cp $H/h4_sim.py .; date; cmsRun h4_sim.py $H/pick.json $1 $2 $T/part.root > $T/sim.log 2>&1 && mv $T/part.root $T/sim.root; e=$?; [ $e = 0 ] || touch $T/failed; echo "sim exit $e"; date; exit $e
