# name the principles used (prompt)

- author: @poteto
- date: 2026-10-14
- url: https://x.com/poteto/status/2110496830429839869
- likes: 3423, replies: 116

## Post

perhaps one of the most durable parts of pstack are its engineering principles: very concise skills (~10-20 loc) that distill down good practices into its core. 

as models get smarter, i expect most of pstack skills to compress into short principles or workflows (a generic list of steps) and that i will be able to delete a few of them. 

how it works is that /poteto-mode contains a short index of available principles and tells agents "In your reply, name each principle that shaped a decision and the specific choice it changed." this is why you'll often see a Principles Named or Used section at the end of the agent's response

many of these principles were extracted from my sessions correcting agents since the start of this year. some are inspired by problems i see people talk about, like Attack the Premise, inspired by @VictorTaelin's post https://x.com/VictorTaelin/status/2096273196412498057

you can also use the principles as skills if you want greater control, by invoking /principle-<name> 

https://github.com/cursor/plugins/blob/main/pstack/docs/guide/08-principles.md

> quotes a post by someone else: https://x.com/unclebobmartin/status/2110476094704910407

## Q&A by @poteto

- Q: Hi poteto, a suggestion for pstack: a principle skill on diagnosable logging. 

Every step should log start, end, duration and outcome, and a failure should be diagnosable from the logs alone, without access to the machine.

Secrets must never land in logs, and errors must never be swallowed. For our CI infra runs this cut debugging time a lot.
  A (4 likes): thanks for the suggestion! will noodle on it

- Q: Hey I’ve got a question, been digging into pstack for a few days - is there a reason why you just use these all as skills instead of building them as like scripts or tool calls that run? 

My biggest issue honestly I’m trying to work thru is efficiency - I assume you have all the usage in the world for grok/grokbot/models and I’m trying to shape them to fit the models and subscriptions I have and just trying to figure out of there is a more efficient way of running them
  A (36 likes): i like the flexibility of skills since you can omit or invoke on demand! but in general i'm a big advocate of moving prose into deterministic code: lint rules, strong types, good API design are superior to comments, agents.md, rules, skills

for pstack efficiency, definitely run /setup-pstack and choose your budget level, and when you invoke /poteto-mode you can also tell your agent not to create large swarms of subagents and it should remember that for the rest of the session. that's usually where the cost comes from

- Q: So, I'm having my engineering specialist bot coordinating my cursor project.  The engineer has bee. Deciding when to pass in the /poteto-mode.  Should that just be standard on every request?
  A (5 likes): yeah you can tell your bot to always spawn cloud agents with the mode set to poteto-mode by default, that's a param in the spawn agent tool

- Q: (the post)
  A (98 likes): https://x.ai/bot/plugin/9717366

- Q: “i expect most of pstack skills to compress into short principles or workflows (a generic list of steps)”

You can go further than this!

You don’t actually want steps, those are too concrete and inflexible to handle the billions of scenarios & decisions your agents will run into and need to make.

You want values, culture, a story. These are all decision making frameworks that let your agents run on bigger and bigger loops.
  A (22 likes): some skills are just genuinely a list of steps that describe a workflow. like /arena works, agents will not do that automatically
 https://github.com/cursor/plugins/blob/main/pstack/skills/swarm/SKILL.md

- Q: (the post)
  A (12 likes): there are too many! check out the guide https://github.com/cursor/plugins/blob/main/pstack/docs/guide/08-principles.md
