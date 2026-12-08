# ban most code comments, /no-comments (prompt)

- author: @poteto
- date: 2026-10-13
- url: https://x.com/poteto/status/2110149626133438732
- likes: 5097, replies: 309

## Post

ban and delete most if not all code comments!

agents love copying what already exists. a seemingly harmless comment explaining some temporary workaround is one of the worst viruses you can have in your codebase. like a weed it'll spread quickly as a tool for agents to quickly get their job done. before you know it, your codebase is overrun with hacks and stale comments. just one more workaround bro 

you can use pstack's /no-comments skill as a weedkiller. it'll seek out useless comments while keeping the ones that actually should exist (like explaining a browser quirk), and figure out how to solve them on a first principles basis

here's a prompt you can try asking @bot:

create a project agent that uses /poteto-mode to spawn a /swarm to use /no-comments and identify useless code comments we can prune in my repo. come back with a high level plan of which of these workarounds would be best solved by refactoring and which we can straight up delete

https://x.ai/bot/plugin/9717366

## Q&A by @poteto

- Q: I think there's a nugget of truth here.  I don't think no-comments is the way to go.  The bad cases we're all trying to avoid are some alteration is made, and the bot does a 
// never blorgle the flimflam!
And that becomes ETERNAL LAW.
or
// this sometimes leaks a flubble
turns into "Always assume flubbles can leak, and no other bugs are real!"

Good comments:
-architectural rules.  the 'why' something exists.
-api/endpoints/public interfaces.  so they don't drift.

Bad comments:
-bug avoided/documented
-an indicator of "how we got here"
-any comment that is just englishified code.  We can all read code.  We dont need to read it twice.
  A (90 likes): I would turn architectural rules into deterministic lint rules or construct the types so there’s only one way to do something. Far more effective and token efficient than just prose, which can and will be ignored and go stale

API drift can be solved by codegen or things like tRPC/gRPC. 

Why waste your tokens?

- Q: this is super useful, thanks for sharing. tech debt is always one of the biggest drains in software eng. i swear ive seen ⁠’FIXME⁠’ comments lingering in codebases for years without a single soul touching them. calling them a virus is spot on, and with coding agents multiplying whatever is already there, it gets out of hand fast

one thing i am curious about though. sometimes properly fixing a workaround can creep into a mini product revamp or feature change that PMs would usually need to sign off on. how do you guard against agents getting too autonomous and making product-level decisions when refactoring? do you set strict boundaries on the scope or pass those back for human signoff?
  A (7 likes): yeah you’d want to have a discussion before hand if it’s user facing. but I think a large amount of them can be removed

- Q: I'd push back on banning comments entirely.

The problem isn't comments. It's agents treating existing code as unquestionable truth.

A stale workaround should trigger investigation, not imitation. But deleting the explanation without fixing the underlying problem just makes the next failure harder to debug.
  A (15 likes): Please read the entire post

- Q: I mean, YOU named it no-comment. 🤷‍♂️
  A (4 likes): Lol yeah but in the post I literally say “it'll seek out useless comments while keeping the ones that actually should exist (like explaining a browser quirk), and figure out how to solve them on a first principles basis”

- Q: I mean, YOU named it no-comment. 🤷‍♂️
  A (5 likes): 

- Q: What about good comments explaining well thought out logical structure
  A (5 likes): If it’s well thought out why do you need to explain it in comments?

- Q: I agree stale workaround comments are a trap, especially when agents start treating them as instructions.

But wouldn't deleting the comment without fixing the workaround just leave us with the same hack, minus the explanation? 😅
  A (12 likes): That’s what my skills do! They fix the root problem

- Q: is it necessary to use a skill to control comments? would it be sufficient to just specify in rules or agents.md that we should write fewer comments, or only write the necessary ones?
  A (4 likes): Sure, this skill just helps you remove them through refactoring and solving root causes

- Q: Do you keep any comments at all, such as a link to the issue behind a workaround?
  A (6 likes): Yes, comments that explain stuff outside your control are kept

- Q: OMG it worked
  A (2 likes): it’s an investment, it should make your agents a little more effective and token efficient going forward!
