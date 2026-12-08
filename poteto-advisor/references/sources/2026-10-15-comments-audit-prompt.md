# comments audit (prompt)

- author: @poteto
- date: 2026-10-15
- url: https://x.com/poteto/status/2110758788525621282
- likes: 95, replies: 5

## Post

comments are unstructured and unenforceable text. agents do read them but they are often ignored, go out of date, and gives your agent an escape hatch to do a bandaid, hack or a workaround instead. 

use this prompt to audit your code comments to find opportunities to improve your code through stronger types, better API design, and create lint rules so the comments aren’t necessary!

https://x.com/poteto/status/2110149626133438732?s=46&t=HFNOJ7P2JmfjDfKskFwLUw

> quoting @poteto: ban and delete most if not all code comments!
> 
> agents love copying what already exists. a seemingly harmless comment explaining some temporary workaround is one of the worst viruses you can have in your codebase. like a weed it'll spread quickly as a tool for agents to quickly get their job done. before you know it, your codebase is overrun with hacks and stale comments. just one more workaround bro 
> 
> you can use pstack's /no-comments skill as a weedkiller. it'll seek out useless comments while keeping the ones that actually should exist (like explaining a browser quirk), and figure out how to solve them on a first principles basis
> 
> here's a prompt you can try asking @bot:
> 
> create a project agent that uses /poteto-mode to spawn a /swarm to use /no-comments and identify useless code comments we can prune in my repo. come back with a high level plan of which of these workarounds would be best solved by refactoring and which we can straight up delete
> 
> https://x.ai/bot/plugin/9717366

## Thread

here are some power pstack prompts you can try to upgrade your code, starting with this one (prompt is at the bottom of the post)

refactoring to make your code friendlier to agents
https://x.com/poteto/status/2106542593656111276?s=46&t=HFNOJ7P2JmfjDfKskFwLUw

## Thread

try pstack! it’s my personal set of skills for rigorous and autonomous engineering with agents. it’s updated frequently as I continue to tune and simplify them

10 second tutorial:
1. run /setup-pstack and choose your budget
2. add /poteto-mode in front of any prompt you want done rigorously 
3. ask /poteto-help whenever you’re unsure what pstack skills to use 
4. that’s it!

Grok Bot: https://x.ai/bot/plugin/9717366
Cursor: https://cursor.com/marketplace/cursor/pstack
Source: https://github.com/cursor/plugins/tree/main/pstack
