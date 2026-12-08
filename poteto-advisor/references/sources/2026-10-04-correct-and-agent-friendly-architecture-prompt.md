# /correct and agent-friendly architecture (prompt)

- author: @poteto
- date: 2026-10-04
- url: https://x.com/poteto/status/2106542593656111276
- likes: 4438, replies: 189

## Post

it's easy to fall into the trap of micromanaging your agents instead of correcting the environment that shapes its behavior. 

pstack 0.15.9 now ships a new /correct skill: if you keep correcting agents for the same mistakes, it finds the pattern and fixes it with architecture, types, and checks.

i like to imagine that commits rapidly flowing into the codebase are like a bonsai tree rapidly growing in whatever direction it pleases. what you want to do is not to give in to the chaos, but tame it intentionally with the right constraints

0.15.9 also has improvements to:
• /architect: now includes instructions on designing agent friendly architecture
• a new /benchmark-checklist skill based on @brendangregg's benchmarking checklist

here's a prompt you can give to grok bot to start architecting a better codebase with pstack: 

/poteto-mode create a new Project agent to refactor and rearchitect my repo so that our architecture is more agent friendly. it should use both the /correct and /architect skill to look through past commits and find the most common pitfalls that agents fall into, whether its with code quality, performance, or bugs. if relevant you can also use the /recall skill to find past conversations for context. it should make a high level plan for me to review. it should also answer its own open questions by prototyping rather than defer to me. come back to me with a plan backed by real data. once i approve the plan, use either the stack or full autopilot playbook (ask me which i want) to execute

> quoting @poteto: every time you intervene and correct your agent, you should think about how to eliminate it entirely. 
> 
> in order of value:
> 1. categorically eliminate the problem through better architecture or choice of data structures
> 2. turn it into a lint rule or test so CI catches it
> 3. turn it into a skill or rule
> 4. have humans review the code to catch it (ngmi)

## Q&A by @poteto

- Q: Does pstack auto update, or do we need to reinstall?
  A (23 likes): it should auto update

- Q: how do we tell our grok bot to update to latest pstack?
  A (24 likes): it should update automatically!

- Q: Is this in grok bot or cursor? Do you think they should be merged into one at this point?
  A (10 likes): pstack can be used in both

- Q: Is this update live?
  A (8 likes): yup

- Q: What's a point to give poteto-mode to grok bot if it just acts as chat surface with Cursor project?
  A (5 likes): the project will use it

- Q: (the post)
  A (108 likes): https://x.ai/bot/plugin/9717366

- Q: (the post)
  A (82 likes): also, dr eggbot can also help you make a high quality engineering bot that uses pstack for all its work! https://x.ai/bot/93gOz3op1UQdBdbekQFLK

- Q: Does this help if the agent is just generally incompetent, to put it nicely
  A (15 likes): ask dr eggbot to fix the bot
https://x.ai/bot/93gOz3op1UQdBdbekQFLK
