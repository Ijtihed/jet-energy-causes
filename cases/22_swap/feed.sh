#!/bin/bash
# host side: merges the picks, queues 24 blocks of 20 events in three arms (and block 0 with the unchanged program), then the reconstruction per 80 events
cd ~/research/cern-jet-research/cms; H=h4
until [ -f queue/h4b_gen1.done ] && [ -f queue/h4b_gen2.done ] && [ -f queue/h4b_gen3.done ]; do sleep 3; done
python3 - <<'P'
import json
out, read, jets = [], 0, 0
for s in (1, 2, 3):
    d = json.load(open("h4/pick_%d.json" % s)); out += d["picked"]; read += d["read"]; jets += d["jets"]
print("picked", len(out), "of", read, "events,", jets, "jets"); json.dump(dict(read=read, jets=jets, picked=out[:480]), open("h4/pick.json", "w")); assert len(out) >= 480
P
[ $? = 0 ] || exit 1
echo "bash \$HOME/../h4/sim.sh 0 20 plain" > queue/h4c_000_0plain.sh
for ((s=0; s<480; s+=20)); do for a in base K N; do echo "bash \$HOME/../h4/sim.sh $s 20 $a" > queue/h4c_$(printf %03d $s)_1$a.sh; done; done
for ((g=0; g<6; g++)); do for a in base K N; do S=""; for ((k=0; k<4; k++)); do S="$S $((g*80+k*20))"; done; ( for s in $S; do until [ -f h4/s_${a}_$s/sim.root ]; do [ -f queue/STOPFEED4 ] && exit; sleep 5; done; done; echo "bash \$HOME/../h4/reco.sh $g $a $S" > queue/h4b_r_${g}_$a.sh ) & done; done; wait; echo FEED_DONE
