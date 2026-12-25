# extra.sh      two more blocks at a time, from the last one backwards; sim.sh makes sure that no block runs twice
cd $HOME/../h4; for ((s=460; s>=0; s-=20)); do for a in base K N; do while [ $(jobs -rp | wc -l) -ge 2 ]; do sleep 2; done; [ -d s_${a}_$s/claim ] || [ -f s_${a}_$s/sim.log ] || bash sim.sh $s 20 $a & done; done; wait; echo EXTRA_DONE
