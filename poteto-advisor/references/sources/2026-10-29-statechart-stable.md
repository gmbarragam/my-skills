# /statechart stable

- author: @poteto
- date: 2026-10-29
- url: https://x.com/poteto/status/2115880102601101414
- likes: 7211, replies: 362

## Post

the /statechart skill in pstack v0.15.36 is now stable and ready for use! it's best combined with /create-formal-verification-skill to abstractly model state machines and distributed systems to find bugs.

the skill contains a mini tlc compiler that parses, lowers to a small IR, and has a backend that outputs mmd syntax. if you want you can also ask your agent to create charts in whatever style you like, the skills tells it to use https://pele.run/ which is very themeable so you can make blueprints, hand drawn encyclopedia illustrations or whatever you like

here's a chart of the /statechart skill and 2 real bugs i just found. try it out and let me know what you think!

## Q&A by @poteto

- Q: very cool! i will be using this. i saw you use a tla-parser, was wondering if tla-ts would help?
  A (49 likes): will take a look at supporting tla-ts!

- Q: Does this work on windows? I’m getting posix issues
  A (9 likes): hmm can you ask your agent to debug and share any details with me?

- Q: just realized there's some incompat. i can open a PR once i get it fixed for you to look at!
  A (22 likes): that'd be sick! source is here

https://github.com/cursor/plugins/tree/main/pstack/skills/statechart/scripts

- Q: Very nice!
Annoying that the grid is not “real” though (things are not grid-aligned)
  A (8 likes): 🤍 and yeah this is just my poor prompting for the example chart
