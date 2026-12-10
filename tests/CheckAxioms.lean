import StrongPNT

-- Fail if the main theorem ever acquires sorryAx or another additional axiom.
/-- info: 'Strong_PNT' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms Strong_PNT
