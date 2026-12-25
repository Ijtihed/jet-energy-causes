# H4: note on check (a), written before the result was looked at

Check (a) asks for no K0_L or K0_S among the particles handed over in the K arm. Over all 480 events 11,480 of 11,482 neutral kaons were exchanged and 2 were not. In the N arm all 8,959 neutrons and hyperons were exchanged.

**Cause** (`h4_two.py`): both come from a D meson that decayed 3.3 and 7.6 cm from the beam. There the generator writes "K0 that becomes a K0_S (or K0_L)", and my change of `Generator.cc` leaves particles alone that already carry a decay. The two events are 962 and 1458 (kaons of 18.8 and 40.0 GeV).

**What I do with it.** The rule is applied to all events, as written. In addition A for K is given without these two events. If the verdict differs between the two, the verdict is UNCLEAR.
