---
title: "Your agent is blindfolded — Johan Lajili, Poolside AI"
video_id: "iRcX54EO5g8"
url: "https://www.youtube.com/watch?v=iRcX54EO5g8"
upload_date: "2026-07-08"
date_precision: "exact"
duration: "9:58"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1739
---

# Your agent is blindfolded — Johan Lajili, Poolside AI

[Watch on YouTube](https://www.youtube.com/watch?v=iRcX54EO5g8) · uploaded 2026-07-08 · 9:58 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/iRcX54EO5g8-your-agent-is-blindfolded))

## Transcript

**[00:00](https://www.youtube.com/watch?v=iRcX54EO5g8&t=0s)** [upbeat music] Um, hi everyone.

**[00:16](https://www.youtube.com/watch?v=iRcX54EO5g8&t=16s)** So I'm Johan, uh, from Poolside. Uh, if you haven't heard of us, so we are one of the handful of companies, uh, that are making their own, uh, foundational model from scratch, uh, their own, uh, LLM, uh, and coding agents.

**[00:31](https://www.youtube.com/watch?v=iRcX54EO5g8&t=31s)** Uh, check us out if you're, if you're not aware of some cool stuff and, and you should hear more soon. Um, but what I want to talk to about today, uh, is this: you have people seeing AI and using AI and getting vastly different experiences.

**[00:48](https://www.youtube.com/watch?v=iRcX54EO5g8&t=48s)** If you're on Reddit, if you're on Twitter, you're going to see people that say, "Oh, yeah, I'm, I'm never, like, touching code anymore. The AI is the, is doing everything for me.

**[00:56](https://www.youtube.com/watch?v=iRcX54EO5g8&t=56s)** It's fantastic." Uh, and others that say, "What are you talking about? I'm trying it in my production app. Uh, it produces absolute garbage. Uh, what are you guys working on to-do apps?

**[01:07](https://www.youtube.com/watch?v=iRcX54EO5g8&t=67s)** Uh, what are you doing?" And there is multiple ways to try to, to understand what's going on there. One way is to say, "Oh, this guy is a shill from OpenAI trying to sell you AI," uh, or, "This one is an empty that doesn't care about anything, and he's just, like, lying.

**[01:23](https://www.youtube.com/watch?v=iRcX54EO5g8&t=83s)** He, he didn't even try it." Another, um, is to say, well, maybe someone is working on a greenfield app, and that's nice and easy. Uh, whereas someone else is working on brownfield, on a legacy application.

**[01:36](https://www.youtube.com/watch?v=iRcX54EO5g8&t=96s)** That's complicated and agents are not there yet. But personally, I think that doesn't quite hold up. Um, we've seen people using AI in legacy applications with good success. I have myself, so at least on my own experience, I know, uh, that can work.

**[01:54](https://www.youtube.com/watch?v=iRcX54EO5g8&t=114s)** So what's the difference? What's, uh, the difference really between, um, brownfield and greenfield? The difference is that with greenfield, the agent's intuition is correct. The agent's writing the code and expect, you know, if I write the components here, if I write the service, it's gonna work.

**[02:12](https://www.youtube.com/watch?v=iRcX54EO5g8&t=132s)** I, I, I think that's gonna be fine. Uh, and he's right 'cause it has very good intuition. Uh, on brownfield, however, uh, there be dragons. Uh, you're gonna have things that the agent is not expecting.

**[02:24](https://www.youtube.com/watch?v=iRcX54EO5g8&t=144s)** Um, maybe, you know, like dead-ends code that's not used anymore. Uh, thing that it's not aware of in, in different part of the code that it hasn't even looked at.

**[02:33](https://www.youtube.com/watch?v=iRcX54EO5g8&t=153s)** And that's where the big difference between those two is the feedback loop. And everybody has sort of like somewhat talked about it in, in, in the background of the talks we've seen over the past three days, um, but I think that's the difference with getting this result.

**[02:48](https://www.youtube.com/watch?v=iRcX54EO5g8&t=168s)** So you've, you've got your agent that says, "Yeah, I've implemented the new workflow, and it's all working perfectly." What the agent means really is, well, to the best of the capa- of my capabilities, to the best of what you have given me, that sounds like it should work.

**[03:05](https://www.youtube.com/watch?v=iRcX54EO5g8&t=185s)** Maybe the agent was able to verify its work, maybe it wasn't. But as far as it knows, it's working. If you're a skeptic of AI, you're gonna see that first quote, see that it's indeed not working and just says, you know, "I'm a liar, I'm incompetent," or like, "You cannot trust the AI."

**[03:25](https://www.youtube.com/watch?v=iRcX54EO5g8&t=205s)** Uh, and that's, I think, where this cleavage in between those two type of users. Like, the first category is going to see some things. "Oh, yeah, actually, you know what?

**[03:34](https://www.youtube.com/watch?v=iRcX54EO5g8&t=214s)** It's not working, agent. Uh, can you try again? Check those logs or whatever." Uh, whereas those ones are just going to give up. But I think we can make this still better.

**[03:44](https://www.youtube.com/watch?v=iRcX54EO5g8&t=224s)** Um, at Poolside, uh, I've created a little CLI tool called Spoolside. Yeah. Um, might be good at programming and not good at naming things. Um, that basically allows it, uh, to test our applications effectively.

**[03:59](https://www.youtube.com/watch?v=iRcX54EO5g8&t=239s)** Some of the stuff you've already seen, uh, in things like gstack, for instance, being able to take screenshots of the applications, uh, being able to take a snapshot, uh, that is to say like a very token-compressed, uh, version of, of what's going on, on a webpage and use it.

**[04:14](https://www.youtube.com/watch?v=iRcX54EO5g8&t=254s)** But our application is not a webpage. It's an extension within VS Code. So already, like, it takes an extra step to get there. Um, but with that, our AI can interface with it just like it would with a normal webpage.

**[04:29](https://www.youtube.com/watch?v=iRcX54EO5g8&t=269s)** But we take it further. Uh, we have thing to extract logs from different services, from the backend, from the frontend, ways to restart different services. Uh, high-level commands. Can you access a specific menu?

**[04:42](https://www.youtube.com/watch?v=iRcX54EO5g8&t=282s)** Can you go to this page? Can you send a message to the agent, wait for it to reply, send another message, upload an image and do that, and it can stack things, uh, like somewhat efficiently, um, a bit like we've talked with, uh, coding tools, uh, this morning.

**[04:57](https://www.youtube.com/watch?v=iRcX54EO5g8&t=297s)** Um, and that's pretty useful 'cause then the agent is able to test what it's doing. If it's working on a bug, it can actually reproduce the bug before it starts working on that, on that.

**[05:10](https://www.youtube.com/watch?v=iRcX54EO5g8&t=310s)** The agents are very eager, "Yeah, I, I know what's going on. You just need a margin there. You just need to go and add this code." But until it reproduces the bug, uh, uh, I don't trust you.

**[05:21](https://www.youtube.com/watch?v=iRcX54EO5g8&t=321s)** And that's the big thing. It's maybe without that, the agent is able to still have good intuition and fix the issues, but I don't trust it, and then I'm gonna have to go and verify it myself, and I'm wasting time, and I cannot then take that agent and start running it overnight, for instance.

**[05:37](https://www.youtube.com/watch?v=iRcX54EO5g8&t=337s)** Uh, this is a first step to trust. And the point of this is not, um, Spoolside. It's not something you're gonna find on GitHub to use for yourself. It's to build your own.

**[05:48](https://www.youtube.com/watch?v=iRcX54EO5g8&t=348s)** I think as engineers- Um, that's our new role. Uh, we are going to have to focus less on the product and more on trying to make the AI work on the product.

**[06:02](https://www.youtube.com/watch?v=iRcX54EO5g8&t=362s)** How can we make it easy for it? Uh, that can be those tools, that can be improving the code base so that it's easier to work on, that can be improving knowledge bases.

**[06:12](https://www.youtube.com/watch?v=iRcX54EO5g8&t=372s)** Uh, you can implement this as a CLI, as a skill, as an MCP. In, in my case, it's a CLI 'cause I like things simple. But, like, there are many different variations of it, and I think it's going to be different from people to people and problem to problem.

**[06:24](https://www.youtube.com/watch?v=iRcX54EO5g8&t=384s)** But yeah, I think in, uh, 2025, we had product engineers, uh, that were, you know, like, very focused on doing everything with the product. But now that AI is getting quite good, you want to focus more on making sure that that velocity is not a trap, that you're not going to multiply errors, uh, or compound errors, that

**[06:48](https://www.youtube.com/watch?v=iRcX54EO5g8&t=408s)** you're going to actually verify what you're doing, making it easy for you to, to verify as well with, like, presenting the work that the AI done and everything around that.

**[06:58](https://www.youtube.com/watch?v=iRcX54EO5g8&t=418s)** And so I think we're all going to become AIX engineers, uh, essentially. And yeah, it's a bit like when you're in an airline, uh, and they say, "Oh, you put your mask on yourself before you feed...

**[07:12](https://www.youtube.com/watch?v=iRcX54EO5g8&t=432s)** You, you put your, your mask on, on your children." It's the same with AI. You need to put the mask on the AI. You need to make sure that it's self-served before you try to work on features.

**[07:20](https://www.youtube.com/watch?v=iRcX54EO5g8&t=440s)** Even if it slows you down right now, it's an investment, uh, that pays off as soon as you start multiplying agents, uh, and running things over time. And that's me done with two minutes to spare.

**[07:33](https://www.youtube.com/watch?v=iRcX54EO5g8&t=453s)** So thank you very much. Uh, any question from anybody?

**[07:38](https://www.youtube.com/watch?v=iRcX54EO5g8&t=458s)** Yes.

**[07:39](https://www.youtube.com/watch?v=iRcX54EO5g8&t=459s)** Thanks for the talk. Um, when you're thinking about what to put in the CLI, it sounds like you have a bunch of base primitives. For example, screenshots, logs, et cetera.

**[07:48](https://www.youtube.com/watch?v=iRcX54EO5g8&t=468s)** Um, where do you draw the line? Or what's your mental model for building those mechanical primitives versus putting together, like, checking in, for example, unit tests or integration tests?

**[08:00](https://www.youtube.com/watch?v=iRcX54EO5g8&t=480s)** Like, how ephemeral are these things relative to actually, at limit, like, checking them in and always running them?

**[08:07](https://www.youtube.com/watch?v=iRcX54EO5g8&t=487s)** I, I, I think they're quite ephemeral in the sense... A- and that, I guess, is a personal preference, but I do feel like automated test can be sometimes a bit too rigid and hard to predict and hard to, like, work over time.

**[08:21](https://www.youtube.com/watch?v=iRcX54EO5g8&t=501s)** So I like something that mimics the way I would test it, like a human would go and test the application. The way, uh, I find those is, um, in the first stage where I work with the AI, um, I don't.

**[08:34](https://www.youtube.com/watch?v=iRcX54EO5g8&t=514s)** Even though, you know, like, I can see that the button is a bit m- to the left, and I want to tell the AI that, what I want is the AI to realize that by itself.

**[08:43](https://www.youtube.com/watch?v=iRcX54EO5g8&t=523s)** So whenever I encounter that sort of problem, I take a step back and try to think on how to make the AI realize the problem by itself. Uh, another thing is retroactive loop.

**[08:53](https://www.youtube.com/watch?v=iRcX54EO5g8&t=533s)** Uh, after you've done that many times, look past over your logs, ask an AI, "Oh, did you notice any issues? Any, like, um, um, anything where you're doing sleep, for instance."

**[09:03](https://www.youtube.com/watch?v=iRcX54EO5g8&t=543s)** Calling sleep (50) everywhere is a thing that, like, there is something that should be wait for whatever, like a command that could be there. Uh, is there anything that you keep doing over and over, like running Storybook?

**[09:16](https://www.youtube.com/watch?v=iRcX54EO5g8&t=556s)** Um, and another thing is really think about, like, your own product. If you're making, say, a, a game in Unity, like, uh, do you want an ASCII representation of y- of your 3D world in, uh, for, for your AI?

**[09:30](https://www.youtube.com/watch?v=iRcX54EO5g8&t=570s)** If you're making something with lots of permissions, uh, different logins that your AI can take very easily. It's, it's really on your role to think about all that. That's what I think anyway.

**[09:39](https://www.youtube.com/watch?v=iRcX54EO5g8&t=579s)** And I think we're out of time. Thank you very much. [outro music]
