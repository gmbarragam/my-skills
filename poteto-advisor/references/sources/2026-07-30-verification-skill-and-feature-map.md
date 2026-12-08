# verification skill and feature map

- author: @poteto
- date: 2026-07-30
- url: https://x.com/poteto/status/2082874054483255805
- likes: 1526, replies: 56

## Post

pstack now includes 2 skills i recommend everyone use or copy:

/create-verification-skill
https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md

/maintain-verification-skill
https://github.com/cursor/plugins/blob/main/pstack/skills/maintain-verification-skill/SKILL.md

if you don't already have one, /create-verification-skill creates a skill that teaches your agent how to run, control, and debug your app.

it also creates something i call the feature map: a map of all the features in your app and how to get to it and use it from a user's pov. it allows agents to navigate and use the app just like a real user which greatly increases its ability to verify its own work. but of course, this feature map goes out of date very quickly.

run /maintain-verification-skill as a daily automation with cursor cloud agents. this skill will check your app for changes and keep your feature map up to date.

having a strong verification skill will end up becoming critical infra for your team and become the foundation of boosting everyone's productivity and quality and also enable more interesting automations to be built.

install https://cursor.com/marketplace/cursor/pstack and you'll get auto updates for my skills. enjoy!

## Q&A by @poteto

- Q: thanks lauren! another banger update, just a question does the plugin automatically update?
  A (14 likes): yup!

- Q: thanks lauren! another banger update, just a question does the plugin automatically update?
  A (2 likes): i believe so, but if it doesn’t let me know

- Q: Do you have any sample repo where i can see this in action? Curious about how the feature map gets organized particularly on large applications. 
I’ve been doing something similar with  Karpathy’s wiki knownledge base approach but Cursor wastes too many tokens on it, so I feel skills is the way.
  A (4 likes): yeah we have one each for all our products. it works well even with very large apps, the references are only loaded on demand so you only pay the token cost for the feature the agent greps for

- Q: any thoughts on project wide skills that all team members use vs. each developer maintaining their own set of skills that they feel make them a more productive in the codebase?

feel as if people have too many different workflows custom to them that won't fit at a project level.
  A (6 likes): yeah, you can commit this control skill to your repo! internally pstack is committed to our repo so anyone can use those skills

- Q: Do you have any sample repo where i can see this in action? Curious about how the feature map gets organized particularly on large applications. 
I’ve been doing something similar with  Karpathy’s wiki knownledge base approach but Cursor wastes too many tokens on it, so I feel skills is the way.
  A (34 likes): here's an example https://github.com/poteto/verification-skill-example
