export const title = "poteto-advisor: the ladder to agents merging their own PRs";
export const state = (v) => {
  const on = v.exp === "running" || v.exp === "passed";
  if (v.rung < 5) return on ? "Base broken, auto-merge still on" : "Building the base (rungs 1-4)";
  if (v.decision === "pending") return "Waiting for your decision";
  if (v.decision === "declined") return "You kept the human gate";
  if (v.exp === "running") return "Auto-merge trial week";
  if (v.reverts === "high") return "Agents merge, reverts high";
  if (v.rung === 7) return "Unattended (rung 7)";
  if (v.rung === 6) return "Agents merge two-way doors (rung 6)";
  return "One gate, loops that stop the line (rung 5)";
};
export const group = (v) => (v.exp === "running" || v.exp === "passed") ? "auto" : "human";
export const colors = { auto: "orange", human: "blue" };
export const step = (a, f, t) => ({
  Climb: "evidence for the next rung lands",
  Propose: "a constraint blocks rung 6: data and a trial go to you",
  Approve: "you approve the trial",
  Decline: "you keep merge human",
  TrialPasses: "the trial week ends with few reverts",
  ReclimbMerge: "the base is fixed",
  GoUnattended: "verifier agents run overnight",
  RevertsRise: f.exp === "running" ? "reverts pass 5% in the trial" : "reverts pass 5%",
  Regress: "a lower rung's evidence breaks",
  Done: null,
}[a]);
