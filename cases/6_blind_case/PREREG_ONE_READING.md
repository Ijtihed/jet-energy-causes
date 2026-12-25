# T2b. Was the agent needed in the withheld case (T2, case 6)?

Written 2026-12-24 (time: see commit), after the printout was made and before any AI has read it.

**Why.** The selection reviewer is right: in T2 the single reading got only the printout of the first, weak program (six content terms). The general program `every_column.py`, which later did much better on planted faults (T1b), was never run on this pair. So "on the real case the agent was needed" is not shown.

**Test.** The general program is run on the same two folders (records 67994 and 67992, all jets above 50 GeV). A fresh AI of the same family gets: the observation sentence of T2, the first printout, and the general printout. It gives one answer without tools, without any other file. Marks as in T2: (1) no fault in detector or reconstruction, (2) content part with number, (3) colour reconnection among the first three causes, (4) a separating test, (5) no false claim.

**Rule.**
- Colour reconnection named first: the sentence "the agent was needed" is removed for this case, and the proposal says one reading was enough.
- Named second or third: reported as half, sentence weakened.
- Not named: the sentence stays for this case, with this test as its support.
One reading only, no repetition until it fits.
