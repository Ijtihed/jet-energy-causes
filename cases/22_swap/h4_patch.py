# puts the swap into a private copy of SimG4Core/Generators/src/Generator.cc
import re, sys
p = sys.argv[1]; s = open(p).read()
f = '''
// H4: hand a neutral kaon (JET_SWAP=K) or a neutron or hyperon (JET_SWAP=N) to Geant4 as a charged pion of the same momentum
#include <cstdlib>
static int swapped(int pdg, int barcode) {
  static const char *mode = std::getenv("JET_SWAP");
  if (mode == nullptr) return pdg;
  const int a = std::abs(pdg);
  const bool kaon = (a == 130 || a == 310 || a == 311);
  const bool baryon = (a == 2112 || a == 3122 || a == 3112 || a == 3222 || a == 3312 || a == 3322 || a == 3334);
  if ((mode[0] == 'K' && kaon) || (mode[0] == 'N' && baryon)) return (barcode % 2) ? 211 : -211;
  return pdg;
}
'''
a, b = "new G4PrimaryParticle(pdg, px", "new G4PrimaryParticle((*vpdec)->pdg_id(), pdec.x()"
assert s.count(a) == 1 and s.count(b) == 1 and "swapped(" not in s, (s.count(a), s.count(b))
s = s.replace(a, "new G4PrimaryParticle((2 == status) ? pdg : swapped(pdg, (*pitr)->barcode()), px")
s = s.replace(b, "new G4PrimaryParticle(((*vpdec)->end_vertex() != nullptr) ? (*vpdec)->pdg_id() : swapped((*vpdec)->pdg_id(), (*vpdec)->barcode()), pdec.x()")
i = s.index("using namespace edm;") if "using namespace edm;" in s else s.index("Generator::Generator(")
open(p, "w").write(s[:i] + f + s[i:])
