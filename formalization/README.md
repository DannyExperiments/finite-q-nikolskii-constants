# Partial Lean verification

Lean verifies that a nonempty finite list has an entry at most a given threshold when its summed errors are bounded by the threshold times the length. Applying this to a list of pairs gives a common sample at which both nonnegative errors are at most the bound. This is the equal-weight finite analogue of the selection step in the analytic proof. The continuous integral identity and bandwidth estimates are established in the manuscript.

Replay from this directory with Lean 4.30.0 and its bundled standard library.

    lean -DwarningAsError=true Simultaneous.lean

The reported axioms are in ../receipts/lean-axioms.txt.
