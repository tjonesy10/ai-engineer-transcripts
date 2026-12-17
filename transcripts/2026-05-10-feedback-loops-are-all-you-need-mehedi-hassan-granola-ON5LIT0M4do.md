---
title: "Feedback Loops are All You Need — Mehedi Hassan, Granola"
video_id: "ON5LIT0M4do"
url: "https://www.youtube.com/watch?v=ON5LIT0M4do"
upload_date: "2026-05-10"
date_precision: "exact"
duration: "10:11"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2007
---

# Feedback Loops are All You Need — Mehedi Hassan, Granola

[Watch on YouTube](https://www.youtube.com/watch?v=ON5LIT0M4do) · uploaded 2026-05-10 · 10:11 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/ON5LIT0M4do-feedback-loops-are-all-you-need))

## Transcript

**[00:00](https://www.youtube.com/watch?v=ON5LIT0M4do&t=0s)** [upbeat music] Cool.

**[00:15](https://www.youtube.com/watch?v=ON5LIT0M4do&t=15s)** How's it going, guys? Uh, I'm Mehedi. Uh, we're gonna talk about some product engineering stuff that we've been doing at Granola. Uh, this is not gonna go deep into AI engineering stuff, so if you're here for me to, like, go into LLMs and stuff, it's not gonna happen.

**[00:28](https://www.youtube.com/watch?v=ON5LIT0M4do&t=28s)** I'm warning you right now, uh, so you know what's coming. Cool. So I'm a product engineer at Granola. I've been, you know, coding since jQuery was cool. I've seen React kind of change front-end engineering, and obviously now experiencing LLMs change, um, engineering and everything else, uh, just like many of you.

**[00:45](https://www.youtube.com/watch?v=ON5LIT0M4do&t=45s)** For those of you who don't know, Granola is an app for getting your work done. Essentially, we're a meeting notes app where we s- uh, s-sit on your dock, uh, like it is doing right now.

**[00:56](https://www.youtube.com/watch?v=ON5LIT0M4do&t=56s)** Um, and it has access to your system audio, as well as your microphone audio, which means we have real-time transcription, and then at the end of your meeting, we can give you really awesome notes.

**[01:07](https://www.youtube.com/watch?v=ON5LIT0M4do&t=67s)** So I'm just gonna give you a quick demo. So I was, uh, recording the previous, um, talk right here, and you can see it picked up literally everything the presenter said.

**[01:16](https://www.youtube.com/watch?v=ON5LIT0M4do&t=76s)** Uh, and the cool thing about Granola is that you can also write your own notes on top of what the transcription is saying. So the final result is more aligned to, like, what you'd normally actually write on a notepad.

**[01:27](https://www.youtube.com/watch?v=ON5LIT0M4do&t=87s)** So I'll go ahead and generate the, uh, notes here, and you'll see that this will go ahead and write a really good summary. Um, and as you can see, like, I wrote down this twenty percent overlap thing, and it focused more on the output, right?

**[01:40](https://www.youtube.com/watch?v=ON5LIT0M4do&t=100s)** So this is, uh, Granola. We have the best-in-class meeting notes, no matter what role you're in, and it doesn't get in your way, and that's been, like, our product philos-philosophy since day one.

**[01:52](https://www.youtube.com/watch?v=ON5LIT0M4do&t=112s)** So we ship a lot of, uh, AI features, uh, in Granola, and our product is known to be, again, not to get in your way. So let's see what happens when you put a simple AI feature into prod.

**[02:03](https://www.youtube.com/watch?v=ON5LIT0M4do&t=123s)** Uh, I'm gonna kind of give you an example with this chat feature that we have. This is a feature that already exists, uh, in Granola. You can ask questions about a meeting that you just had and across a bunch of different meetings, uh, or, like, shared context, uh, as well, and Granola will try to answer it to

**[02:17](https://www.youtube.com/watch?v=ON5LIT0M4do&t=137s)** the best of your, uh, its ability. So let's say I built, you know, like I one-shot this, uh, chat system. It's very easy to do. Uh, and I put it into production in my fake, uh, Granola app.

**[02:28](https://www.youtube.com/watch?v=ON5LIT0M4do&t=148s)** And then as soon as users hit it, you know, it's like it can't give me a list of to-dos. Uh, web search is too slow. Uh, it's not writing follow-up emails how I normally write my emails.

**[02:36](https://www.youtube.com/watch?v=ON5LIT0M4do&t=156s)** I ask it to coach me about my meetings, and it's telling me things about my football coach. Obviously, these are very, uh, pro-- very common problems that you're gonna run into when you make a generate, uh, chatbot.

**[02:47](https://www.youtube.com/watch?v=ON5LIT0M4do&t=167s)** So how do we get around this, right? So m-- what we've seen is, like, molding, uh, the LLM to work to a specific use case can be super hard.

**[02:56](https://www.youtube.com/watch?v=ON5LIT0M4do&t=176s)** Um, and one of the examples is, is web search. So web search for most, uh, LLM providers looks like a line of code. You simply add the web search tool, and you expect it to just work.

**[03:06](https://www.youtube.com/watch?v=ON5LIT0M4do&t=186s)** That's what the labs want you to be-believe, but once you get into it, there's lots of other complications. So for example, the token usage and token costs can bubble up quite a lot, especially for complex queries.

**[03:16](https://www.youtube.com/watch?v=ON5LIT0M4do&t=196s)** It's gonna blow up your context, uh, and each chat could be costing you, like, ten pence. Obviously, at scale, when you have millions of users, this is not really feasible.

**[03:24](https://www.youtube.com/watch?v=ON5LIT0M4do&t=204s)** Um, and then, you know, like, the web search providers are also, like, completely up to the labs as well. So for example, in, uh, in our, uh, development, what we see was, like, was we were using a model for a good amount of time, and then overnight they shipped an update, and for some reason web search degraded,

**[03:40](https://www.youtube.com/watch?v=ON5LIT0M4do&t=220s)** uh, and it was completely out of our control. And we generally had no idea, like, what was going on apart from just, like, switching, uh, providers. But we wanna have more control over that because it affects our user, user experience.

**[03:51](https://www.youtube.com/watch?v=ON5LIT0M4do&t=231s)** Um, and you know, like, there's literally billion-dollar companies who do web search. So that kind of tells you that it's what's much more than just adding a web search tool to your LLM pipeline.

**[04:01](https://www.youtube.com/watch?v=ON5LIT0M4do&t=241s)** The other thing that's super important for apps like Granola is the output. So the summary that you saw was pretty good for what I would expect. But someone in sales might expect more of a deal focus.

**[04:12](https://www.youtube.com/watch?v=ON5LIT0M4do&t=252s)** Someone in engineering might expect, like, action items, blockers, like Linear tickets. HR might want something completely different. And the thing is that one prompt can't generally serve everyone. And, you know, LLMs are stubborn, and we need to figure out how to get inside them and make them work how we want it to work. [clears throat]

**[04:30](https://www.youtube.com/watch?v=ON5LIT0M4do&t=270s)** And yeah, as you, as you know, like, LLM behavior is largely seen as like a black box, but we wanna kind of go very deep into the details and figure out exactly what's going on.

**[04:39](https://www.youtube.com/watch?v=ON5LIT0M4do&t=279s)** So what we did recently at Granola is we started building our own tracing tools, and obviously, thanks to LLMs, you can actually one-shot these things. And this is where one-shotting is kind of nice.

**[04:49](https://www.youtube.com/watch?v=ON5LIT0M4do&t=289s)** Um, and so we built our tooling, uh, tracing tools here, where we basically have complete visibility on the tool calls straight from the beginning to the end. So we have full visibility over the individual tool calls, why it's making those tool calls, the search trails, the reasoning trails, the cost.

**[05:04](https://www.youtube.com/watch?v=ON5LIT0M4do&t=304s)** It, it's structured exactly how we want it. And the most useful part of this is that we structured the data exactly how we want it, and the UI is built to, like, serve our, uh, our employees internally, not just, like, engineers, but also product, um, data, and, like, CX and everyone.

**[05:20](https://www.youtube.com/watch?v=ON5LIT0M4do&t=320s)** So you don't have to, like, you know, go into CloudWatch and do, like, very complex queries to figure out why something failed. And that's been, like, the key, uh, for us to, like, figuring out this black box.

**[05:29](https://www.youtube.com/watch?v=ON5LIT0M4do&t=329s)** Um, and previously, obviously, building this kind of tools would be, like, up to using a SaaS provider. Um, and it simply wouldn't-- You simply wouldn't have the time. But now you actually can spend time building this tracing tool that actually serves what you need.

**[05:43](https://www.youtube.com/watch?v=ON5LIT0M4do&t=343s)** And this is obviously a very, um, basic example, but obviously you can use OpenTelemetry or, like, other providers. But we essentially just, like, save things, uh, to a DB, wrap around, like, AI SDK, uh, and then the front-end is, like, kind of the most important part 'cause that's what people are gonna use to figure out what, um,

**[06:00](https://www.youtube.com/watch?v=ON5LIT0M4do&t=360s)** breaks and what doesn't. And we literally have, like, our founder literally goes into, like, the details, like following the agent, um, loop completely front to back to figure out exactly what went wrong.

**[06:11](https://www.youtube.com/watch?v=ON5LIT0M4do&t=371s)** So then at the end of this, you can actually figure out, like, you know, this output feels off to, like, exactly what failed. And then when you iterate, you can improve on those things.

**[06:19](https://www.youtube.com/watch?v=ON5LIT0M4do&t=379s)** But as I said earlier, this is gonna be more, more than just like basic LLM stuff. Um, and LLM behavior is obviously part of the picture. The how users interact and experience is, your product is also very important.

**[06:33](https://www.youtube.com/watch?v=ON5LIT0M4do&t=393s)** So with LLMs, you can one-shot more things, and you can have more variants, which we like, 'cause we can experiment with different features. We can experiment with, like, one feature looking very, uh, different and for different users.

**[06:44](https://www.youtube.com/watch?v=ON5LIT0M4do&t=404s)** But the problem for us specifically at Granola was that we are a desktop app, which means you can only run one instance of the app at a time. And there was a lot of friction when it came to, like, testing new features, different variants, uh, and actually testing those in parallel. [clears throat]

**[06:59](https://www.youtube.com/watch?v=ON5LIT0M4do&t=419s)** So before, you know, um, before you'd have to like run the Electron app locally, install the dependencies, uh, and test things. If you wanted a coworker te- to test those changes, you'd have to get them to do those things as well.

**[07:11](https://www.youtube.com/watch?v=ON5LIT0M4do&t=431s)** We have- we didn't have the same luxuries as like web apps do. So essentially what we did is we took our Electron app, and we turned the front end of the Electron app into a web shell, and this was deployed online.

**[07:22](https://www.youtube.com/watch?v=ON5LIT0M4do&t=442s)** So now our CI, whenever we open a PR, we get a preview link, and we can go and test those things. And this generally sp- sped up our development time so much more.

**[07:31](https://www.youtube.com/watch?v=ON5LIT0M4do&t=451s)** Uh, and like the cooler part of this is that because LLMs can now self-verify their work, these guys are now, like, once we open a PR, Cursor goes and tests it, uploads a screenshot into our PRs, which, uh, speeds up the testing so much more.

**[07:44](https://www.youtube.com/watch?v=ON5LIT0M4do&t=464s)** And again, this is like, you might think that this is a lot of work, but it's actually quite simple. So what we did is, um, for those of you who are not familiar with Electron, there's obviously a main process, um, and a renderer process.

**[07:56](https://www.youtube.com/watch?v=ON5LIT0M4do&t=476s)** The main process works with the system APIs, and the renderer process is basically your front end. Uh, and essentially, we abstracted our IPC APIs, which is the system APIs, uh, to fall back to web standards when we're in the web environment.

**[08:08](https://www.youtube.com/watch?v=ON5LIT0M4do&t=488s)** And similarly with React APIs as well, like routers, sessions, and query layer, we moved those to the, um, uh, web standards. Um, and essentially, this just made the renderer agnostic of re- of Electron, and we could just simply run it as a web, web app.

**[08:22](https://www.youtube.com/watch?v=ON5LIT0M4do&t=502s)** So essen- this has helped us, on top of the LLM improvements, uh, was like we were able to just like change, uh, like test like one feature in like multiple different variants.

**[08:31](https://www.youtube.com/watch?v=ON5LIT0M4do&t=511s)** So like whatever the end product is actually feels super good 'cause we know that we've tried so many different variants, um, and we actually felt those, um, products in, in like in practice rather than just like seeing it in Figma.

**[08:45](https://www.youtube.com/watch?v=ON5LIT0M4do&t=525s)** So essentially this, this is basically a long talk to tell you that the answer isn't to one-shot better. It's about figuring out how you can make that feedback loop where it kind of feels like playing a tennis game with LLM so the end product feels more like magic rather than just like a black box, and hoping that

**[09:00](https://www.youtube.com/watch?v=ON5LIT0M4do&t=540s)** the feature that you're gonna release works well with customers, and having that conviction that what you are shipping is actually gonna connect to the users. Yeah.

**[09:09](https://www.youtube.com/watch?v=ON5LIT0M4do&t=549s)** Thank you. Any questions? [clapping] Are you thinking about replatforming from Electron to Tauri? Um, we, we've thought about moving to Tauri, uh, a couple times.

**[09:26](https://www.youtube.com/watch?v=ON5LIT0M4do&t=566s)** Um, I think the way Electron serves us right now has been super nice. Uh, like the API is changing quite, quite a lot. We've tried Tauri before as well, and we didn't really see, uh, massive performance gains, uh, which we, which is what we care about the most.

**[09:39](https://www.youtube.com/watch?v=ON5LIT0M4do&t=579s)** Um, so yeah, it's been discussed before. We've played around with it but haven't shipped it.

**[09:48](https://www.youtube.com/watch?v=ON5LIT0M4do&t=588s)** Cool. Thank you, guys. [clapping] [outro music]
