# adversarial reviews mostly waste tokens

- author: @poteto
- date: 2026-11-03
- url: https://x.com/poteto/status/2117437607940681849
- likes: 11210, replies: 792

## Post

maybe a hot take but i now consider adversarial reviews mostly a waste of tokens. far better to use those tokens on empirical combined with formal verification. i have updated pstack to use the interrogate skill less, and eventually i think i may remove it altogether

i have found very little value with code review in the abstract, agents tend to just get lost in the nitpicks and yagnis

## Q&A by @poteto

- Q: I will say, I am finding TLA+ very interesting, I’ve always thought about engineering challenges in terms of state machines and to be able to turn verification into mathematical proofs is legit. 

Just wish it was a little easier to read myself. Also not a big fan of the Java dependency. But small potatoes in the whole scheme of things.
  A (103 likes): yeah, although the issue is the drift between the specs and the code. agents mostly do a good job keeping them in sync but it's not enforced

- Q: Does this apply for cross model review or are u talking about for single model setups?
  A (113 likes): both, to clarify i mean just having agents review code without running it empirically or using a deterministic checker like with formal verification

- Q: Good insight and thanks for the grounded information, your experience definitely is a huge data point. Did you find that it might get "stuck" it to many back and forths?
  A (300 likes): i think you can get into overfitting or "overcooking" a PR by going through multiple rounds of abstract code review from agents. the reviewers likely have 0 context around your goals and intent, and they tend to pick up things that don't matter or steer the authoring agent in the wrong direction. and the author agent is usually too sycophantic and will accept and all feedback without really thinking about whether it makes sense
