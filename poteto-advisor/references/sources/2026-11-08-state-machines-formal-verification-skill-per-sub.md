# state machines, formal verification skill per subsystem (prompt)

- author: @poteto
- date: 2026-11-08
- url: https://x.com/poteto/status/2119521036660314339
- likes: 4973, replies: 171

## Post

try this next “use /create-formal-verification-skill to model these state machines, one skill per subsystem. and use /statechart to visualize my most important user flows”

both skills are in pstack

https://github.com/cursor/plugins/tree/main/pstack

> quotes a post by someone else: https://x.com/steveruizok/status/2116552016218710389

## Q&A by @poteto

- Q: I’ve used this on almost all my projects. It’s awesome for finding bugs 🐛 you didn’t even know existed
  A (16 likes): nice!

- Q: dumb qns but what happens after calling /create-formal-verification-skill? Like "fix all bugs in the state chart" or sth?
  A (19 likes): that will create a new skill for you, eg /verify-notifications. that skill will contain a formal spec of your notifications system, stating what properties must hold true, then it will do model checking against various possible states to confirm that it's always true

/statechart helps you visualize this state machine from your user's pov, so you can confirm that it's actually the right flow

- Q: dumb qns but what happens after calling /create-formal-verification-skill? Like "fix all bugs in the state chart" or sth?
  A (3 likes): yep! you can also try /poteto-help and ask questions about what skills might be helpful

- Q: How often do you find that state machines in apps are complex enough to warrant this? Most of the time, an app has many state machines… but each one is kind of small. And this starts to feel a bit like overkill
  A (13 likes): i use this for end to end flows that i want to verify work correctly. for example in grok bot, i used this pattern to fix bugs with our notifications system as it was spamming people on their phones even though they were on the desktop client. i find this especially helpful when the state machine spans the network or ipc/rpc layers (hence "implicit")

- Q: Do you ever foresee these types of skills / verification steps part of the actual model or harness itself?

Like suppose we could find all of the best skills for every domain and include automatically in the model, everyone would automatically get the top tier results
  A (5 likes): i think it will be interesting to see how the programming language & runtime community evolves over the next few years. i expect that we will see a renaissance in PL research and practitioners and perhaps someone will invent a language that would offer much more guarantees

in that world i don't think you need a fat harness. if we had this sufficiently smart lang, you would probably be able to write and hillclimb on "bug free"* apps assuming the specification matches your intent, even with the current state of models today

* something can still go wrong somewhere in the stack even if the application code is flawless

- Q: You always give out really great tips. I think the biggest problem is if we could get a filter for usage requirements that would be better. So many of these things are phenomenal but they come with the assumption of a certain limit of usage that 99% of us don't have. So they work great for you and I'm sure they would work great for everyone but who's going to spend all their usage on one single one of these tools when we all have workflows that were kind of depending on?
  A (5 likes): we are working on the usage issue! i think these deterministic checks actually help you save on tokens in the long run, as the checks are done through code rather than through the agent. it's a one time token cost to create the skill

- Q: How do you validate that the generated TLA+ model actually matches the implementation, rather than proving properties of an incorrect abstraction?
  A (6 likes): that's what /statechart is for, it lets you visually verify that it's correct since only you know what your product is supposed to do

- Q: Thanks for sharing, really was a good read on making the tibo-game. However, the formal verification is not needed everywhere
  A (2 likes): yea it's just another tool to add to the toolbox

- Q: Just curious: do people really need that many skills?

I have like 5 that I semi regularily use... 😅
  A (5 likes): they're all helpful in various situations! all of these have disable-model-invocation: true in the frontmatter too so they're not loaded by default. you can pick and choose when to use them, /poteto-help has more info

- Q: I'm planning to do a refactoring on some server-side areas, managing agent connections and stuff. 
Thought about building a statchart and doing formal verification on it continuously as the new seam shapes. Then pass the model to /to-spec 
Do you think it's also good for working on emergent areas like this, upfront?
  A (5 likes): where i've found this the most useful is when i'm trying to validate some end to end part of my app. for example, user notifications across multiple clients like desktop, iOS, android and making sure you don't duplicate notifications and mark them as read correctly

you can certainly do this upfront or also after the fact

- Q: Can you do something about the usage limits....they have made it too difficult to do anything with grok bot
  A (52 likes): yup it’s being worked on! 

https://x.com/mattyp/status/2119474599708827957?a=MEsfUNdnXdlerbKcKQ8&s=46

- Q: Nah not with grok bot like this
  A (23 likes): we are working on it 

https://x.com/mattyp/status/2119474599708827957?a=ZcSL9ZjqG38anfdBTQg&s=46

- Q: 这个 formal-verification 和普通 statechart 技能的区别在哪，能说下吗
  A (4 likes): https://x.com/poteto/status/2119523322757325117?a=QXQTBFDfxk7JAz_Imjs&s=46

- Q: (the post)
  A (0 likes): i did add it to /setup-pstack but you can also run it independently

- Q: What’s the difference between between the formal one and the regular one.
  A (38 likes): the formal one uses formal verification languages to model your systems and check it. the regular one teaches your agent how to run and debug your app. 

both work great together!
