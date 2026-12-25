#!/bin/bash
# host side: setup, generation, merge, then the simulation (three at a time) and the reconstruction per 80 events
cd ~/research/cern-jet-research/cms; W=$PWD; q() { echo "$2" > queue/$1.tmp && mv queue/$1.tmp queue/$1.sh; }
q h5a_setup 'bash $HOME/../h5/setup.sh'; until [ -f queue/h5a_setup.done ]; do sleep 2; done
for s in 1 2 3; do q h5b_gen$s "bash \$HOME/../h5/gen.sh $s 1500"; done
until [ -f queue/h5b_gen1.done ] && [ -f queue/h5b_gen2.done ] && [ -f queue/h5b_gen3.done ]; do sleep 2; done
python3 h5/h5_merge.py || exit 1; N=$(python3 -c "import json; print(len(json.load(open('h5/pick.json'))['picked']))")
for ((s=0; s<N; s+=20)); do for a in base K N; do q h5c_$(printf %03d $s)_1$a "bash \$HOME/../h5/sim.sh $s 20 $a"; done; done
for ((g=0; g<N/80; g++)); do for a in base K N; do S=""; for ((k=0; k<4; k++)); do S="$S $((g*80+k*20))"; done; ( for s in $S; do until [ -f h5/s_${a}_$s/sim.root ]; do [ -f queue/STOPFEED5 ] && exit; sleep 5; done; done; q h5b_r_${g}_$a "bash \$HOME/../h5/reco.sh $g $a $S" ) & done; done; wait; echo FEED_DONE
