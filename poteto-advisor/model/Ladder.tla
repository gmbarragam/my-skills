---- MODULE Ladder ----
EXTENDS Naturals
VARIABLES rung, decision, exp, reverts
vars == <<rung, decision, exp, reverts>>
AutoMerge == exp \in {"running", "passed"}

Init == rung = 0 /\ decision = "none" /\ exp = "off" /\ reverts = "low"

Climb == rung < 5 /\ rung' = rung + 1 /\ UNCHANGED <<decision, exp, reverts>>
Propose == rung = 5 /\ decision = "none" /\ exp \in {"off", "stopped"}
           /\ decision' = "pending" /\ UNCHANGED <<rung, exp, reverts>>
Approve == decision = "pending" /\ rung = 5 /\ decision' = "approved" /\ exp' = "running"
           /\ reverts' = "low" /\ UNCHANGED rung
Decline == decision = "pending" /\ decision' = "declined" /\ UNCHANGED <<rung, exp, reverts>>
TrialPasses == exp = "running" /\ rung = 5 /\ reverts = "low"
               /\ exp' = "passed" /\ rung' = 6 /\ UNCHANGED <<decision, reverts>>
ReclimbMerge == rung = 5 /\ exp = "passed" /\ rung' = 6 /\ UNCHANGED <<decision, exp, reverts>>
GoUnattended == rung = 6 /\ rung' = 7 /\ UNCHANGED <<decision, exp, reverts>>
\* Fixed: the stop rule holds at any time auto-merge is on.
RevertsRise == AutoMerge /\ reverts = "low"
               /\ exp' = "stopped" /\ decision' = "none" /\ rung' = (IF rung > 5 THEN 5 ELSE rung)
               /\ UNCHANGED reverts
\* Evidence for a lower rung breaks (a check removed, verification broken).
Regress == rung > 0 /\ \E k \in 0..(rung - 1):
             /\ rung' = k
             /\ IF k < 5 /\ AutoMerge THEN exp' = "stopped" /\ decision' = "none" ELSE UNCHANGED <<decision, exp>>
             /\ UNCHANGED reverts
Done == (rung = 7 \/ decision = "declined") /\ UNCHANGED vars

Next == Climb \/ Propose \/ Approve \/ Decline \/ TrialPasses \/ ReclimbMerge
        \/ GoUnattended \/ RevertsRise \/ Regress \/ Done

ConstraintNeedsUser == rung >= 6 => decision = "approved"
AutoMergeNeedsGate == AutoMerge => rung >= 5
HighRevertsStopAutoMerge == reverts = "high" => ~AutoMerge
====
