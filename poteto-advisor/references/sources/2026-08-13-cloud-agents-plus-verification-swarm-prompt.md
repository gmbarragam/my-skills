# cloud agents plus verification swarm (prompt)

- author: @poteto
- date: 2026-08-13
- url: https://x.com/poteto/status/2087977008253071816
- likes: 1482, replies: 97

## Post

worktrees are dead. cloud agents are the future.

they've allowed me to massively orchestrate swarms of agents, all with their own computer. it's how i've been able to trust that my agents are actually doing what i want them to, because they can run their code, take videos and screenshots, and interact with UIs the same way users do.

cloud agents + pstack is the reason why i'm able to ship thousands of PRs a month with high confidence. spawn a verification /swarm of Grok 4.6 agents to "fuzz" every stack of PRs and you'll be able to let your agents merge their own work while you sleep!

although i miss writing the code myself, the combination of using @bot, @cursor_ai, and the speed, intelligence, and efficiency of Grok 4.6 makes building so much fun. the future of coding is really starting to look more like playing starcraft!

> quotes a post by someone else: https://x.com/build/status/2087941307624980753

## Q&A by @poteto

- Q: (the post)
  A (50 likes): one more thing: you can tell @bot to create and orchestrate cloud agents!

- Q: I think you should also mention how much would that cost 
You can launch thousands of cloud agents because you work there and don’t pay for them lol
  A (9 likes): Grok 4.6 (non fast) is really affordable!

- Q: the part where I’m very hesitant on cloud agents is getting my applications to run on cloud agents

Have an app that consists of 40 cf workers, tried setting up cloud agents to run apps and browser but always had somth that blocked me from actually using cloud agents other than code changes without verification
  A (3 likes): will ping you on slack!

- Q: worktrees are how I run multiple features in parallel. can cloud agents do that natively, each feature on its own branch?
  A (6 likes): yep

- Q: When you do this, are the bugs that are being reported from the sub agents getting split into separate issues that get automatically taken by other agents or is this all happening in one master agent conversation?
  A (3 likes): yeah i mainly use /in-cloud which spawns cloud subagents - they still have their own computer, but it allows you to have one coordinator that manages them for you. and @bot can also spawn cloud agents!

- Q: When you do this, are the bugs that are being reported from the sub agents getting split into separate issues that get automatically taken by other agents or is this all happening in one master agent conversation?
  A (1 likes): i like to have one conversation per "project" and i just keep going on that project with new tasks until i feel done with it. our summarization is really good/fast and we support infinitely long conversations too

- Q: This is great but we need a solution for mobile that works just as great as web. Cloud needs simulators 🥲
  A (5 likes): set this up for us, you can actually get some Mac Minis and set them up as private workers: https://cursor.com/docs/cloud-agent/self-hosted

- Q: it could be cool if true, but I’m a bit skeptical. i would rather the future be more decentralized.
  A (6 likes): you can run cloud agents on your own machines!

https://cursor.com/docs/cloud-agent/self-hosted

- Q: what are some ways to personalize the cloud agents so the cloud ones are as customized and in sync with the local cursor env? are rules the main mechanism?
  A (2 likes): it's already synced with your repo - rules/skills etc should all just work

- Q: Isn’t this dependant on the work you do though? For example I wouldn’t be able to do iOS work on a cursor cloud agent would I?
  A (0 likes): https://x.com/poteto/status/2088007295368393005?s=20

- Q: how do you avoid the slow feedback loop with cloud agents?

Waiting 2–3 mins for a Vercel deploy every time I want to test a change is usually enough friction that I end up using local agents instead.

would love ur advice
  A (2 likes): we just made cloud agent startup 3x faster! could you share more specifics about what in the feedback loop you feel is slow

- Q: Do you need to do this per cloud agent or can you set these once and spin up infinite cloud agents?
  A (1 likes): you can install the plugin into your repo, and then it'll be accessible to all your cloud agents

- Q: How do you manage to implement everything while balancing cost, quality, and speed? I was trying to follow a similar flow, but I kept failing a lot on quality and cost and even more on speed 😭
  A (12 likes): https://github.com/cursor/plugins/tree/main/pstack

run /setup-pstack and choose which models you prefer!
