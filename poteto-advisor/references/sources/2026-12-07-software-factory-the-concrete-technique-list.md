# software factory: the concrete technique list

- author: @poteto
- date: 2026-12-07
- url: https://x.com/poteto/status/2130046873268334977
- likes: 7439, replies: 266

## Post

here's the last thing i'll say about "software factory" - a term that has been so semantically diffused to become a meaningless weasel word. i really hope that this term dies off soon. it was perhaps useful a couple of months ago, but these days i think it's worth being more concrete and to talk about concrete techniques you can use to actually improve outcomes with agents. 

here's a big (not exhaustive) list of things i extracted from my AIE talk you can ask your agents to research for you and explain. the best part is that you as a software engineer can upgrade your craft and learn about these things and implement it yourself in your codebase. 

most of these techniques push agent judgment into determinism, leading to more predictable results, and much more token efficiency as your codebase governs itself. and it doesn't lock you into any vendor's proprietary products, since it's code you own yourself. 

there is a tiny sliver of things that require agent judgment in the form of rules or skills. these need to be eval-ed so you can rigorously confirm if they actually improve outcomes or not. but you can build an eval suite for this yourself easily with any harness, just ask your agent

the best "factories" are the ones you build and design yourself with your own code! 

---

1. Codebase shape (the right thing is the easy thing)

• Type systems, making illegal states unrepresentable, refinement types
• Refactoring, deep modules, clear module boundaries
• Codemods for repo-wide changes, done with tools that edit the syntax tree instead of find-and-replace
• Deleting dead code and legacy APIs so agents can't copy the wrong pattern

2. Static analysis (catches problems before anything runs)

• Type checking, custom lint rules, formatters
• Architecture and import-boundary checks, dependency rules
• Dead code and unused-export detection

3. Testing (checks behavior on examples)

• Integration, and end-to-end tests (less unit tests)
• Snapshot/expect and golden tests
• Property-based testing, fuzzing
• Model-based testing, differential testing (comparing two implementations), contract tests
• Mutation testing, which checks whether your tests would actually catch a bug

4. Formal methods (proves behavior on all inputs)

• Model checking with TLA+
• Proof assistants like Lean or Coq
• SMT solvers like Z3, design by contract

5. Runtime (checks what actually happens in production)

• Runtime verification, assertions, invariants
• Deterministic simulation testing (FoundationDB and Antithesis do this), record and replay
• Observability and tracing, feature flags, canary releases

6. The feedback loop (what makes all of the above usable by agents)

• CI gates, hermetic and reproducible builds, sandboxed environments
• Fast test loops, evals

7. Agent judgment

• Rules, skills, prompts, and code review, only for things no tool above can decide

https://www.youtube.com/watch?v=O_zcc6Xl12g

## Q&A by @poteto

- Q: (the post)
  A (399 likes): 

- Q: turns out the secret to a good "software factory" is just actually doing software engineering😂
  A (38 likes): yep

- Q: I'm glad I can favorite this post anonymously on X
  A (62 likes): ah forgot to add statecharts and state machines to my list 🤦‍♀️

- Q: curious to know if folks at @someone have been using formal methods you mentioned as part of your daily work now for verifications, migrations etc?
  A (33 likes): yeah, we have been starting to write more TLA+ and Lean specs for some parts of our code. it's still difficult to keep them in sync with the actual code, but it has helped find and fix distributed system bugs like with user notifications in grok bot

- Q: What is it with SF people just not capitalising the start of sentences? Is it to prove you haven’t used AI to write the post? I really don’t get it. Weird visual tick.
  A (31 likes): i practice capital preservation, i only use capital letters for Serious Posts

- Q: Big fan of the formal verification workflow, though I am still concerned about having to maintain (reliably and with high confidence) the TLA proofs VS one’s (or one’s agent’s) code implementation.

I think there is room for formal proofs generated from the code itself instead. To that extent Kani has been kinda interesting, but I am not seeing a lot of people that got this done right yet.

Yeah you could have an agent maintain the tla proof, but there are little guarantees that <what the proof is checking> = <what your code is doing> here
  A (13 likes): yep, i'm making a new programming language to fix this

- Q: how do you tackle the fact that engineers in a team have different preferences on how agents should do the job ? think response style when interacting, review strategy and task breakdown. 

especially with cloud agents some want to commit all of their preferences in AGENTS.md or skills
  A (22 likes): your codebase is the shared memory for your team, you can prompt your agent in anyway you like and use whatever workflows or skills you want but having deterministic checks ensures a standard quality across every builder - even designers and PMs contributing code
