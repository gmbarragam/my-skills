# guide to high quality bots and a bot team

- author: @poteto
- date: 2026-10-31
- url: https://x.com/poteto/status/2116576229319233596
- likes: 10836, replies: 2596

## Post

here’s a short grok bot guide on how i create high quality bots and manage my team. ask @bot to read this post and help you improve your team!

• add dr eggbot to your team! he’s my bot designer that i use to create bots
• you don’t need a lot of bots. a few good bots can be more useful and easier to manage than a large team
• tell your bots to create skills for itself as you give it instructions on how to do tasks. this lets them do them more consistently even over long conversations. you can even ask it to create a private github repo for you to store all your skills if you want them preserved independently
• add connectors, use the vault, and give access to all the tools you use to do your work. you can also ask your bot to setup its own email and it can sign up for its own accounts for better separation 
• thinking about all the work you do by hand, or steps in your workflows where you have to copy and paste information back to your bot. ask your bot how it can do that for you instead!
• imagine you hired an intern, how would you onboard them and help them do the work correctly and efficiently? introduce yourself to your bot and describe the work you do, then ask it how it can help you automate it

and my favorite tip: use voice mode or the transcription option! it’s a good way to just brain dump a lot of information. then, at the end, tell your bot to “restate this in your own words” so you can confirm it understood you

https://x.ai/bot/_jOdbfkB16zxu7MRcmReE

## Q&A by @poteto

- Q: (the post)
  A (642 likes): more tips:

• routines help your bot be more proactive. you can setup a scheduled one, like “check our issue tracker every morning for new bugs”, or a subscription routine that responds to something happening, like “whenever i get an email from client X, automatically summarize and add their feedback and suggestions to my notion doc”
• routines can be expensive if they fire too often. hourly is the most frequent interval i would recommend for scheduled ones, and for a subscription you should filter the events first
• ask your bot to write code for you to automate tasks! code is much more efficient as it doesn’t require as many tokens as the bot doing the task itself. just ask your bot which parts of your workflows could be turned into scripts and skills instead. and tell it to store the scripts in a private github repo
• if you work on a team plan, share your bot in slack! it’s a great way to share workflows with your colleagues, and to reuse high quality bots your team already maintains
• think like a manager: how do you get bots to do your tasks with the same or even better quality than you can? if you can setup your bots this way, this frees you up to do much more ambitious things

- Q: I feel like there are some meta level concepts that should be baked into grok bot. For example, instead of you (the human) observing and asking your bot to do something, grok bot should just proactively ask or configure what is needed to get that info in the future.

Or grok bot sees this person is asking about a certain topic, grok bot could proactively do some additional research that this user (or an expert on that topic) might expect / find useful. Basically a SOUL.md
  A (86 likes): yeah we’re constantly improving this! @parkersmith has already done a lot of great work with proactivity

- Q: The intern analogy is spot on. 😂

One thing I'd add: don't give every bot access to everything just because you can.

Give each one a clear job, limited permissions, and a way to prove it actually completed the task.

I've learned from building multi-agent workflows that more bots often means more coordination problems, not more productivity.

Skills help with consistency. Verification helps with trust.

The goal isn't the biggest bot team.

It's the smallest team that can reliably get shit done. 🤝
  A (15 likes): good tips!

- Q: i tried voice but bot struggles when i switch speaking between hindi and english or hinglish (a mix of both)........
  A (9 likes): cc @parker__conrad
