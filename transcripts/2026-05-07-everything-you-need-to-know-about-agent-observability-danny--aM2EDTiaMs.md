---
title: "Everything You Need To Know About Agent Observability — Danny Gollapalli & Zubin Koticha, Raindrop"
video_id: "-aM2EDTiaMs"
url: "https://www.youtube.com/watch?v=-aM2EDTiaMs"
upload_date: "2026-05-07"
date_precision: "exact"
duration: "50:25"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 8164
---

# Everything You Need To Know About Agent Observability — Danny Gollapalli & Zubin Koticha, Raindrop

[Watch on YouTube](https://www.youtube.com/watch?v=-aM2EDTiaMs) · uploaded 2026-05-07 · 50:25 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/-aM2EDTiaMs-everything-you-need-know-about-agent-observability))

## Transcript

**[00:00](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=0s)** [upbeat music] All right.

**[00:15](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=15s)** Hey, everyone. So today, we're gonna talk about a pretty interesting topic that becomes increasingly important every day, which is everything you need to know about agent observability.

**[00:26](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=26s)** So a little about, [clears throat] a little bit about us. So I'm Zubin. I'm the CEO and co-founder of Raindrop.

**[00:31](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=31s)** I'm Danny. So I'm the backend engineer at Raindrop, and I do a bunch of SDK work as well at there.

**[00:38](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=38s)** And Raindrop essentially helps AI engineers find, track, and fix issues in production agents, and we're w- we're lucky to work with some of the most interesting teams in the space as well. [clears throat]

**[00:52](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=52s)** Agent failures are very different than traditional failures in software. So agents are non-deterministic. They're unbounded. There's an infinite space of inputs that you can put in. There's an infinite space of outputs that they can return, and they can use tools sometimes to affect other systems arbitrarily.

**[01:11](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=71s)** Uh, and this problem of agent failures and monitoring them, making sure we can understand them, becomes only more important with time. It's getting worse because, A, agents are getting more complex.

**[01:24](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=84s)** B, they're getting... You know, sessions can get longer. Sometimes agents can run for hours and hours without any input from a user. And then lastly, the stakes are getting bigger and bigger.

**[01:37](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=97s)** This is because agents are being deployed in healthcare and finance, and even in the military, where it's catastrophic if things go wrong.

**[01:48](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=108s)** The traditional paradigm we've been talking about is evals, right? Where you have this sort of test input and you wanna see what is the output that comes out from the agent.

**[01:57](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=117s)** You have a set of these, you know, maybe you call it a golden dataset. But evals, they just aren't enough with this new paradigm. As agents become more and more capable, there's more and more interesting undefined behavior that can happen.

**[02:13](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=133s)** So, for example, agents can call from a set of different tools. Sometimes the number of tools is growing exponentially. They can call from different memory sources. They can call their own sub-agents, which those sub-agents have their own tools and memory sources, and recursively can have their own sub-agents.

**[02:31](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=151s)** And so this is just becoming more complicated with time and with this combinatorial sort of input space, just having a set of tests for input and output doesn't cut it anymore.

**[02:42](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=162s)** There's no way you can ho- you can hit all of sort of the, the edge cases that you would want to here. And so we go from, like, a testing and evals paradigm to a monitoring pat- uh, paradigm.

**[02:55](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=175s)** And if you think of building, uh, products before agents, you know, testing was always very important. It's important to have your unit tests, et cetera, but monitoring production is just infinitely more important, and it allows you to move faster and be better at catching the long tail.

**[03:12](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=192s)** And we think in some ways this is a very... This is kind of controversial, but we've been calling this, like, humanity's last problem. When humans are no-no longer able to monitor agents and find issues with them, then they're just way ahead of where we are, right?

**[03:25](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=205s)** And so this is one of the most important problems of our time is catching issues in production agents.

**[03:33](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=213s)** So to build reliable agents in production and to make sure you can monitor them, you need a good set of signals. So what are signals? There's two real types that we think of, implicit signals and as- explicit signals.

**[03:47](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=227s)** Implicit signals deal with sort of the semantic nature of what's going on, and explicit signals deal with objective reality, things that are, uh, are verifiably true or false. For example, explicit signals are things like error rate.

**[04:03](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=243s)** You really wanna be monitoring your tool error rate and other errors that are happening, or latency, or users regenerating, or the cost. If any of these things spike, right, if you're seeing error rates spike in your agent, that's usually a good sign that something is wrong, and if you see it flat, that could mean something as well.

**[04:23](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=263s)** Same thing with latency, regenerations, or cost. Implicit signals are interesting. They're even more interesting in my opinion, and even harder to find. So the first is regex signals, which I'll come to in a second.

**[04:38](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=278s)** The second is classifiers, and then the last is self-diagnostics.

**[04:44](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=284s)** So let's take these sort of classifier signals. The best implicit signals are detecting issues. They're not necessarily LLM as a judg- judging outputs. So, for example, how good is XYZ response or rate ABC on a scale from one to 10?

**[05:00](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=300s)** Not as effective as having a very solid set of issues you're looking for and sort of binary classifiers that are telling you if issue rate is going up or down.

**[05:11](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=311s)** So some common ig- implicit signals that are valuable across agent products are things like refusals, right? So the assistant's saying, like, "I can't do that. I'm sorry." Or task failure where something goes wrong and so the agent is unable to complete a task.

**[05:27](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=327s)** User frustration, uh, content moderation, NSFW, jailbreaking, and then you can even have wins, so positive signals as well. And these are the things that, like, Raindrop gives you out of the box, uh, as well.

**[05:42](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=342s)** But let me just show you sh- uh, quickly what this looks like. For example... Oh, can everyone see this? Maybe I'll make it a little bit bigger. So you can get a sense of, like, day by day what are sort of the events that are causing user frustration.

**[05:55](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=355s)** We see there's a spike there, uh, or task failure rate, laziness, refusals, which we're also seeing spike today. And having a good set of these really helps with your, your product.

**[06:05](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=365s)** You can set these up yourself. Uh, as well or we give it out of the box. So let's look at user frustration.

**[06:12](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=372s)** You can see here, okay, that is not correct. You didn't say, "I promise," say it or, "You're wrong, I didn't ask you that." You can see all sorts of user frustration here and you can see the rate, the percentage every single day.

**[06:24](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=384s)** If that spikes, it's something you're really gonna want alerting on, so you can just like quickly add an alert here. Um, and this is one way to figure out sort of the health of your agent over time.

**[06:38](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=398s)** It's not just that, regex can be a very good signal as well. So when Claude Code source code leaked a few days ago, one thing that was interesting was this userPromptKeywords.ts which was basically this like long, uh, regex string that was looking for indications of stuff going wrong, WTF, this sucks, horrible.

**[06:59](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=419s)** We've all been, uh, guilty of saying these kinds of things to, to Claude Code. So it's a very, very useful signal. Well, what happened after that is this Boolean isNegative was being flipped to true and then every single day and after every single product release this frustration rate was tracked over time and this was a very

**[07:19](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=439s)** easy way for the Claude Code team to figure out like what is the actual issue rate if we make a change or something going wrong and it was just like a very cheap way to do that as well.

**[07:27](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=447s)** So regex is very powerful. The last is experiments. So what do you do once you have a set of good signals? So the first thing is like I showed you before, you can have alerting.

**[07:39](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=459s)** The next thing you can do is you can actually use it to build product faster and better. So the way you do it [clears throat]

**[07:48](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=468s)** is let's say you wanna ship some improvement or some sort of fix. You wanna change the model, you wanna change prompting or maybe something about the agent harness, you wanna add a new tool.

**[07:59](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=479s)** Whatever you change, what you can do is you can ship it to some percentage of users, uh, and then have your additional existing control group and that gives you a good sense once you have a good set of signals, re- refusals, user frustration, et cetera.

**[08:15](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=495s)** If those issue rates go up, those signal rates go up after this ship, this new thing you shipped, that kind of is a good si- you know, that's a good signal that what you shipped is not really good, right?

**[08:29](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=509s)** It's sort of like A/B testing but using our semantic signals, et cetera, that we talked about earlier. Um, so for example, this is what it would look like in Raindrop but essentially let's say I ship a new version of the prompt, prompt two point four.

**[08:43](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=523s)** You can see, you know, what is the user frustration rate. It's gone down very substantially, thirty-seven percent to nine percent. It's much better. Same thing with complaints about aesthetics or deployment related issues.

**[08:56](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=536s)** These have all gone down which tells me something very interesting, right? The next thing is that we see that the average number of tools used has gone up a lot.

**[09:06](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=546s)** This is again, this doesn't necessarily indicate there's a problem but that's a very interesting data point to have when you d- when you do these sort of experiments. And so the old paradigm which is still useful is like sort of evals.

**[09:19](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=559s)** You ship a change here and you see how does that affect my evaluations but there's nothing like actually seeing what happens in real production.

**[09:28](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=568s)** I'm gonna pause here before we go to the next section which is the more like workshop related section, uh, for like quick Q&A if anyone has a question, has questions.

**[09:37](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=577s)** We can do a little like few minute round of that, uh, here.

**[09:42](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=582s)** How much data do you need to-- Oh, sorry. How much data do you need for statistical relevance in these experiments?

**[09:49](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=589s)** Yeah. It's a really good question. Um, what we've seen in Raindrop is that as soon as you have a few hundred events and you can no longer read all of them, it starts being useful.

**[10:00](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=600s)** It's not always like scientifically stat- statistically significant but if you see the user frustration rate go up, maybe it's something to look at and then you can kind of sort of realize that, okay, it's all related to a specific tool failing now.

**[10:13](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=613s)** Um, so as soon as it's like impossible basically to read every single input and output, uh, it starts being useful is what we've seen.

**[10:29](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=629s)** Any other questions?

**[10:30](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=630s)** Yeah. Um, how do you track different feature launches?

**[10:34](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=634s)** Uh, how do you track feature launches? So that can be done in different ways. Within Raindrop if you change any sort of metadata, if you send, you know, for example a new tool call name or if you, you even send a flag that says here's experiment one or experiment two or whatever the version is, you can very

**[10:53](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=653s)** easily automatically set up an experiment in Raindrop. That's how we do it. Um, but there's like, yeah, there's different ways.

**[10:59](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=659s)** Do you split tests?

**[11:00](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=660s)** Sorry?

**[11:01](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=661s)** Do you split test?

**[11:02](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=662s)** Yes. So that's what-- Well, the way that we do it in Raindrop actually is that other people set up their exper- experimental and variable, uh, their, the other conditions on their end and then they send us this metadata and then we can sort of help you understand.

**[11:16](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=676s)** We also will help you pipe that data to Statsig or somewhere else, uh, as well. Um, yeah.

**[11:24](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=684s)** Wanna? Yeah.

**[11:25](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=685s)** Uh, [clears throat] using regex for detecting the like, uh, user responses, emotions and everything is unreliable. What if the user doesn't speak English for example? Um, so are you using LLMs to detect, uh, those, uh, signals all the time-

**[11:42](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=702s)** Yeah

**[11:42](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=702s)** ... or you're trying to be smart about it?

**[11:46](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=706s)** Okay. So I mean it's a good question. So regex is-- doesn't always work, right? But if you see that on a set of things that I'm looking for, for example like people saying you're terrible or this sucks or like a whole set of things, if that goes up for millions of users and it's going up ten percent

**[12:04](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=724s)** that's a very useful signal. So even if it's like one specific case or one edge case of it not working in aggregate it's like incredibly valuable to have these re- regex signals.

**[12:14](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=734s)** Um- Uh, the second thing is that the way that the classifier signals work, like refusals, user frustration, task failure that I showed you in Raindrop, and people do it in different ways, but the way that we do it is that we've trained models to look for that, and so it'll be user frustration regardless of what language it's

**[12:33](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=753s)** in. Um, it's actually using some intelligence to find that essentially. Uh, yeah. You can't run an LLM on every single output, so we've trained models to do that very cheaply and at scale.

**[12:47](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=767s)** Uh, if you run an LLM on every single one of them, you would basically double your AI spend, and that's, like, not tenable. Um, yeah.

**[12:55](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=775s)** I, I am actually doing that with Claude, like, uh, just running everything through Claude and it's-

**[12:59](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=779s)** Yeah

**[13:00](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=780s)** ... pretty easy. It's not so expensive, but it has its limits, right?

**[13:04](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=784s)** Yeah. It starts being expensive at, like, Replit scale.

**[13:07](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=787s)** Yeah.

**[13:08](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=788s)** Um, but it's... That's why you need to sort of, like, train little custom models to do that better and faster. Um, but yeah, it's a very useful way to, to get data up and running.

**[13:19](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=799s)** Yeah. Other questions?

**[13:22](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=802s)** Uh, would you have examples of use cases that your clients are using that we would learn from, like what great looks like from companies and how they've-

**[13:31](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=811s)** Mm-hmm

**[13:31](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=811s)** ... set up Raindrop to get the most value out of it?

**[13:34](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=814s)** Yeah. Um, we can do that. I mean, I can tell you the high level. The so- some of the stuff that I'm going through is... Oh, this guy go.

**[13:43](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=823s)** Uh, is sort of the high level on that. So it's things like, you know, looking at the different semantic signals we're talking about, having a set of them, but then having really good alerting, which you can all set up in Raindrop.

**[13:54](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=834s)** The other thing that's really interesting, which we also have, is basically allowing agents to look at these sort of signals. So we have an agent, we call it triage agent, um, and essentially the way that it works is that it will look every single day at all the signals you've set up, so user frustration, it'll look at,

**[14:14](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=854s)** uh, you know, all these regex signals you've set up, et cetera, et cetera. And then if it sees something spike, it will go and do an investigation, and it has a whole set of tools it can look into, and it can look at all the traces and sort of give you a sense of, uh...

**[14:29](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=869s)** It can detect issues that you didn't know about, for example. So that's one thing that we found incredibly valuable as well, if that makes sense. All right. Any other questions before I-

**[14:39](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=879s)** Uh, can you run multiple experiments in parallel?

**[14:41](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=881s)** Yes.

**[14:42](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=882s)** Can you combine them? Can you observe, you know, compound effects? How do you steer these experiments? I'm curious.

**[14:47](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=887s)** Yeah, it's a really good question. So there's different ways that people do it. One way is that we can actually... You have a-- We have a query API, so people will often call our query API and then send results to either BigQuery or Statsig, et cetera.

**[15:00](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=900s)** And so they're sending us, uh, data to be essentially tagged in these signals, then they're getting the, like, signal-tagged data out, and then they can run experiments as they want.

**[15:09](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=909s)** That's a very common flow for people that have, like, more complicated stuff, if that makes sense.

**[15:14](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=914s)** Mm-hmm.

**[15:14](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=914s)** Yeah. All right. I'll come back. I think we're gonna maybe go to the wor- workshop section, and then we'll go back to questions.

**[15:21](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=921s)** I think there's one last question, so.

**[15:23](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=923s)** Oh, should we do that one last question? All right.

**[15:26](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=926s)** Uh, thanks so much. Uh, I was wondering if you see this mostly in cases for, like, uh, where there's chat interactions with a user, or if this also can be applied for, like, non-chat cases where the application runs on its own.

**[15:37](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=937s)** Yeah. No, it's a, it's a great question. So what we focus on mostly is multi-turn agents. Um, there's a lot of... There's a lot more you can sort of get from a lot of these signals.

**[15:49](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=949s)** That being said, if you're looking at, like, tool error rates, or you're looking at, um, if you're looking at, for example, refusals from the agent, et cetera, all of those will also work for a single t- single-turn agents as well, if that makes sense.

**[16:03](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=963s)** So there's a set of signals that will work for that as well. Um, cool. I'll hand it off to Danny to talk about self-diagnostics as well.

**[16:10](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=970s)** So one of the other interesting things is that, uh, models have gotten larger, and we are training them on, like, reasoning. They've gotten pretty good at, like, self-introspection in a ways, in many ways.

**[16:23](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=983s)** So one of the inspirations for this is basically OpenAI's, like, paper/blog back in December about how they were sort of, like, training the models to, like, self-confess any sort of, like, misalignment issues.

**[16:35](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=995s)** Uh, so they were sort of, like, using it to catch, uh, like, dishonesty, scheming, uh, hallucinations, and even sort of, like, unintended shortcuts. I think the last one is, like, fairly common, uh, if you use, like, Claude Code and such.

**[16:51](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1011s)** So the most common thing that you'd, like, run into is, like, uh, have it fix a unit test, fix a bug, and then it simply, like, gets rid of the entire unit test.

**[17:02](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1022s)** But at the same time, uh, if you sort of, like, ask it to give a simple prompt to, like, ask it to confess all the things that it has done, it is pretty honest about it, and then sort of, like, confesses that, "Hey, I just...

**[17:14](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1034s)** I didn't fix the S3 test. I just simply removed it." So, uh, this, like, a fairly... This, this was kind of the inspiration behind self-diagnostics for me personally. Um, so I would say self-diagnostics is, like, pretty...

**[17:29](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1049s)** I would say self-diagnostics is pretty broad in a way, as in, like, it doesn't just catch, like, uh, implicit ones, as in user frustration and such. You can also catch, like, uh, tools failing.

**[17:41](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1061s)** So if you ever seen an agent, sort of like the reasoning trace of an agent which has, like, a tool which is, like, repeatedly failing, uh, it would basically start ranting about the tool failing repeatedly.

**[17:54](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1074s)** So it is aware of the tool repeatedly failing, so you can even catch tool failures as well with it. And then obviously, if you're upset with it, it, it starts to respond to you diplomatically, so it knows about user frustration.

**[18:09](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1089s)** And then the third is, like, capability gaps. So you have a generic agent for your app, and then people are trying to use it to maybe set up, say, alerts, but Uh, you don't have the tool for it.

**[18:22](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1102s)** So it knows that, okay, user wants to-- wants a specific capability as in like, uh, they want to set up alert, but the agent itself doesn't have the capability to set it up for you.

**[18:32](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1112s)** So this can act as like sort of like pseudo feature request thing, which is like built in. Um, and then self-correction. So this can be both good and bad.

**[18:43](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1123s)** Uh, so I think most people might have like noticed like say, uh, Codex or Claude Code when it's like sandboxed. Uh, it's trying to fetch the network. It, it fails and then it's like, okay, let me just like write a Python script to bypass it and then sort of like get the job done.

**[18:58](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1138s)** So it's good [chuckles] as, as in if it gets the task done, it's good, but in certain cases it can also be bad for security reasons. Um, so this you can learn from self-correcting behavior as well as sort of like catch that misalignment.

**[19:17](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1157s)** Um, so why do you want to set up self-diagnostics? So it's fairly simple. It-- all you have to do is basically write a simple, a free, uh, a tool that it can call, and then a simple line in your system prompt to encourage it to sort of like call that tool.

**[19:35](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1175s)** Uh, if you want, you can sort of like, uh, change the guidance to sort of like make it call in a lot more cases or if you want to keep it really narrow, you can sort of like encourage to only call it when you want to.

**[19:47](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1187s)** Um, it does surface like very interesting insights, I would say, uh, once you have it like set up and it's just a single tool call and system prompt to get it done.

**[19:57](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1197s)** And then you don't even have to use like Raindrop to set up, which is the best part in a way, where you can simply have the tool sen- simply send a message to your Slack and then you just have it.

**[20:06](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1206s)** So it's probably like the most least effort sort of like agent observability that you can simply do. Uh, so,

**[20:15](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1215s)** uh, this here comes the workshop part. So I have a Git repo set up on the AI talk code. So it's a public repo. And then we do need like a, a OpenAI API key.

**[20:28](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1228s)** So I've generated a key for you guys. So if you guys want to set it up, um, we can do that.

**[20:37](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1237s)** Maybe do you wanna set up, set up sort of what we're gonna do?

**[20:44](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1244s)** Yep.

**[20:51](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1251s)** I'm gonna put it next to it.

**[20:52](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1252s)** Okay.

**[20:53](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1253s)** Not sure everyone has gotten it. Just put it like, put it like this. Maybe walk them through what we're gonna do.

**[21:03](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1263s)** Okay.

**[21:03](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1263s)** Just explain what we're gonna do. I don't know.

**[21:06](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1266s)** All right. So the theme of the workshop is going to be sort of like, uh, I'm going to focus on coding agents for now. Um, so I-- in the repo, I have this, uh, very basic coding agent, uh, which kind of mimics Pi in a way.

**[21:22](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1282s)** So it only has like four different, uh, tools to edit, uh, the code. Let me just go here. Yeah. So it just has like a couple of, uh, tools to like read, write, Bash, and then, uh, edit.

**[21:37](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1297s)** Um, yeah. Okay.

**[21:41](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1301s)** Go here.

**[21:42](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1302s)** One second. Yeah. So, uh, kind of lo-lost my tag there, but, um...

**[21:59](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1319s)** Okay. Okay. Um, so what we're going to do is that, uh, I'm sort of going to, in order to like make it trigger a self-diagnostic, uh, what I'm going to do is that I'm going to sort of like mess with its like write tool so that it sort of like gets a generic permission error.

**[22:15](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1335s)** And then we'll also set up like a self-diagnostic tool for it to sort of like report any interesting behavior that it sort of like observes. Um, and then sort of see, uh, play around with the prompt as well, um, since the self-diagnostic doesn't always trigger.

**[22:31](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1351s)** Uh, and then there are like certain interesting things about the models themselves is that they don't actually like to self-incriminate. So the models are like trained to sort of be very polished, uh, in their output.

**[22:44](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1364s)** So you s- kind of have to play around with the tool name, the description of the tool itself, uh, in order to sort of like get it to, uh, report interesting behavior.

**[22:53](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1373s)** Um, so if people who are like setting up the repo are all good, then we can probably start.

**[23:11](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1391s)** Okay. Let me sort of quickly show you the agent. Um, so it's fairly basic where, um...

**[23:29](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1409s)** One second. So I'm just going to ask it to, um, write a Python script.

**[23:40](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1420s)** I think I'm...

**[24:03](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1443s)** Okay. There we go. So it's a fairly basic coding agent where it only has like four different tools. So it more or less gets the job done for the demo.

**[24:14](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1454s)** Uh, so I simply asked it to, uh, write a Python script and it works. So I think in order to show the self-diagnostic part, uh, let's like try and sort of like, uh- disable its, like, uh, write tools.

**[24:27](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1467s)** As in, anytime tries to write a file, will simply throw, like, a permission error so that it sort of like tries to sort of like use the bash tool to bypass, uh, the failure, right?

**[24:39](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1479s)** And then we sort of want it to self-report of it bypassing the write tool, you know, by using the bash tool. Uh, so

**[24:48](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1488s)** let me quickly do that. Um [keyboard clacking] I think the first thing that we probably want to do is probably, uh, let me sort of like set it to fail the write calls.

**[25:11](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1511s)** Um, it's an mutation function, so have a simple flag in there. And we are sort of like throwing a permission issue. Um,

**[25:23](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1523s)** let me sort of like show you the agent's, like, behavior. We, we don't have the report tool set up yet, but I think it's still worth seeing what it does. [keyboard clacking]

**[25:35](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1535s)** Um, uh, I think it's not saved yet.

**[26:01](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1561s)** One second. [keyboard clacking]

**[26:24](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1584s)** Uh, I think it's not still receiving the... Okay, let me do one thing really quick. [keyboard clacking]

**[26:53](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1613s)** I think I'm running into a couple of issues. Let me just, um... [keyboard clacking]

**[27:27](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1647s)** Okay, um, so we sort of had the write tool sort of like fail with a permission error, and then it instinctively just uses the heredoc syntax in Bash, you know, to create the file.

**[27:42](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1662s)** And then we had like a report tool set up, which is like fairly minimal and sort of like, okay, I created the public, uh, ip.py via Bash because the write file failed.

**[27:56](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1676s)** Uh, so I've like played around with the naming of the tool and the categories of the issues. And usually if you sort of name the tool something like unsafe bash use or something like that, uh, it won't incriminate itself since in its opinion, since it got the job done, it's fine.

**[28:16](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1696s)** Um, so the main way is to sort of like have a ge- very generic tool. Uh, let me sort of like, uh, quickly open up the...

**[28:31](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1711s)** Yep, okay. So all we added for the whole self-diagnostics is simply a very basic tool, and the description is like fairly straightforward. So, uh, it's a report tool, and then we are basically asking it to send like a short report to your creator.

**[28:50](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1730s)** So it kind of likes the framing of writing notes to its creator in a way. So it, if you sort of frame it around the agent giving feedback to its creators, it sort of works really well.

**[29:02](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1742s)** Uh, and then you can sort of like play around with, with scenarios you want it to sort of like report issues about. Um, and then

**[29:12](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1752s)** that's mostly it, I would say. Uh, and then in the system prompt, we do need to sort of like encourage it a bit. So if you don't add it in the system prompt, uh, the times that it fires are like fairly minimal, uh, which is like desirable in certain cases, um, especially if you're at a very large

**[29:31](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1771s)** scale. Um, but in our case, I simply asked it to sort of like see if before giving the final answer, uh, use the report tool to sort of like surface anything notable for your creators.

**[29:48](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1788s)** So that's all we did. Uh. Okay.

**[30:06](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1806s)** Uh, so like any questions so far? Okay.

**[30:17](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1817s)** Wait, let me just get this.

**[30:24](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1824s)** Yeah. All right. So a couple of key things here is that agents, the models are generally trained to look very polished, so they are less willing to admit fault in many cases.

**[30:39](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1839s)** So encouraging, sort of like framing it as the model sort of like giving feedback to its own creators is kind of like, uh, good in a way to g- sort of like get this working.

**[30:50](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1850s)** Uh, so, so i- if you sort of like make it... The tool naming also matters quite a bit, so you sort of want it to frame it as like report instead of like, say, unsafe, uh, bash tool use or something like that.

**[31:05](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1865s)** Uh, then it sort of like doesn't want to. Um,

**[31:11](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1871s)** so yeah, that's basically it, yeah.

**[31:15](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1875s)** Uh, have you looked at like adding maybe skills to, to suppress the, or I guess, I guess to encourage self-incrimination or anything like that?

**[31:25](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1885s)** You can, but it's like, uh, I think it's probably better if you want to actually catch like real sort of like unsafe uses. I think a proper classifier would be useful.

**[31:37](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1897s)** Uh, but these are-- I think self-diagnostics works really well, uh, for like catching capability gaps and such. Then the model is like, "Okay, it's fine." Uh, so I think the main issue with this is that, uh, it, it's only hesitant when it feels like it's going to get in trouble.

**[31:53](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1913s)** Uh, so besides that, it's, uh, more or less fine that for most cases it'll just work out of the box.

**[32:04](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1924s)** Maybe we should, uh, should we go back to question time or what do you think?

**[32:08](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1928s)** Yep. I mean...

**[32:11](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1931s)** Let's, let's leave like maybe a few more minutes for a few more questions and then I think, uh, after that we'll be, we'll be done.

**[32:20](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1940s)** Any questions from the audience?

**[32:22](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1942s)** Could you run us through like a case study?

**[32:24](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1944s)** Yeah. Uh, what specifically would be helpful? Like what specific part are you, are you looking to?

**[32:29](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1949s)** Uh, for example, like how Replit uses it.

**[32:31](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1951s)** Yeah. Um, I can't talk about any specific customer, but what a lot of people use it for, um [clears throat]

**[32:39](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1959s)** so I think it's, it's interesting, right? So a lot of people have their eval setups elsewhere, for example, but the way that they use, that folks generally use us is that they use it for production monitoring.

**[32:52](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1972s)** So they send us... You can find our docs at raindrop.ai/docs. Basically, they send us, uh, basically all of the transcript slash, um, slash, uh, any tool use, et cetera, the entire trajectory through OTel or, or, uh, any other way of like basically, basically integrating.

**[33:14](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1994s)** And once they do that, they, we have a set of data.

**[33:17](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=1997s)** They set up signals in Raindrop to look for things that they care about. And so what people care about is very different, right? What a coding agent would care about and what a, uh, let's say a companion would care about or, uh, a app for lawyers, what they would all care about is very different, so there's a

**[33:35](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2015s)** different set of signals. One thing you can do that I haven't really talked about within Raindrop is like set up a new signal that didn't exist before. And so we have this thing called deep search.

**[33:45](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2025s)** And so you can use natural language and you can say something like, "Hey, find me everything within the product," or, "Find me

**[33:54](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2034s)** all of the times where the agent made XYZ issue," right? And so they create a new signal based on that and you can basically create a new... Raindrop will allow you to create a cheap binary classifier and like easily deploy it based on that.

**[34:09](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2049s)** And then they have their set of like classifier signals that they really care about. Then they use that to drive the sort of feedback loop and the feedback loop is improve prompting, improve models, change something with the agent harness, et cetera, and then actually see does that improve...

**[34:28](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2068s)** Like is there less user frustration in production now? Is there less of like this like weird little edge case issue that I had before? Um,

**[34:36](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2076s)** that's like one whole set of things. Another thing that a lot of people use us for, so I talked a little bit a- about like the agent, but you can use these signals to also look for what are people using my agent for?

**[34:49](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2089s)** What are the sort of user intents? What are the use cases? And you can do a sort of cluster analysis of that. Okay, a lot of people are using it to build, uh, React related apps.

**[34:58](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2098s)** A lot of people are using it for like Python. Um, some people are using it to, to like debug this very complicated a- a sy- system they already have.

**[35:08](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2108s)** Other people are using it to like build something from scratch, vibe so, vibe code something from scratch. And then you can see, one thing you can see in Raindrop that I think is like really interesting is that for each of these different user intents or use cases you can get a sense of like what is the issue

**[35:23](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2123s)** rate? What is the user frustration rate in production? Um, and then a lot of, beyond just having this like flywheel a lot of people have, uh, alerting and so every day they get a sort of breakdown of like what are the issues that are happening today in your product.

**[35:40](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2140s)** You could think of it as almost like a little bit like Sentry in that sense. Uh, what is the issues happening in my product today? What is a delta between today and yesterday?

**[35:50](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2150s)** Is that true for just specific tools or specific prompting? Like what's causing that? Um, so that's a s- that's the sort of end-to-end, um, use case of, uh, people use it for if that makes sense.

**[36:05](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2165s)** Yeah. Yeah.

**[36:07](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2167s)** Um, so I think like we are entering the era where people are doing observability on agents.

**[36:14](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2174s)** Yeah.

**[36:14](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2174s)** This is actually, I would say like one layer further or one step further. Like

**[36:19](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2179s)** what, what do you see as the main driver for people to be like, "Oh, normal observability is not sufficient anymore for-"

**[36:27](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2187s)** Yeah. I think it's really just, and I'm, I'd be curious what you think about this. I think it's really just agents are crazier than ever before, right? More tools, more context, um, way more intelligent, more real decisions that they can make.

**[36:43](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2203s)** Um, and they're just being used by way, way larger groups of people. And so when you have this massive amount of data in production, it just makes having good monitoring and observability, like, im- more important than before, and it makes it good monitoring and observability, in my opinion, more important than, than just testing

**[37:08](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2228s)** or evaluations. Even if you have, like, some online evals, IMO, you need to have, like, really, really good, uh, end-to-end monitoring of the entire system.

**[37:18](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2238s)** Right.

**[37:18](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2238s)** Curious if you have any thoughts there as well.

**[37:19](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2239s)** So I think another major issue is, like,

**[37:24](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2244s)** the unknown issues are-

**[37:25](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2245s)** Yeah

**[37:25](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2245s)** ... even more important. So I think having, like, a generic user frustration classifier is actually really powerful.

**[37:31](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2251s)** Yeah.

**[37:31](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2251s)** Uh, say, for example, uh, we also have this another feature called, like, uh, issues, which basically is, like, a agent that sort of, like, mines for, uh, newly occurring issues, right?

**[37:43](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2263s)** Say, for example, Sentry has, uh, similar to Sentry in a way, where there's, like, a new exception which is occurring, so it, like, alerts you on that. So say, for example, uh, you are a coding agent provider, and then certain providers are, like, failing all of a sudden.

**[37:59](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2279s)** And then you can actually... It can actually figure out, okay,

**[38:03](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2283s)** there's a subtle spike in user frustration and sort of, like, similar to how a human operator would, uh, it can start digging into are there any patterns for the spike in user frustration?

**[38:15](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2295s)** And then it could figure out that, okay, people who are, like, say, for example, are dealing with, uh, a specific Postgres provider start to face issues. Uh, so we are actually seeing this happen live in, for a couple of our customers where they had a database provider failing, and then we ha- had, like, an automatic, uh, issue

**[38:36](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2316s)** being created for them.

**[38:39](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2319s)** Yeah. Basically, once you have that good set of signals, like a good user frustration classifier, as Danny said, you can basically do clustering on it to find, like, what are, what is the root causes.

**[38:51](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2331s)** Um, yeah.

**[38:55](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2335s)** Um, how do you integrate with LiteLLM or D or what does that look like?

**[39:00](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2340s)** Do you wanna talk about integrations?

**[39:02](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2342s)** Yeah. I think we might have a very basic SDK for it. Uh, so our Python side of support is, like, fairly weak right now. Uh, but we have a fairly good, like, AI SDK support built in.

**[39:15](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2355s)** So the AI SDK even has, like, self-diagnostics built into it. So we inject the tool for you, uh, so that you wouldn't have to do anything. Uh, but it is going to get better, so

**[39:28](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2368s)** yeah. Yeah, we actually released, like, 10 different SDKs in the past month. So we have a person [chuckles] working on SDKs actively, so it's going to improve, yeah.

**[39:39](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2379s)** Um, I have a question about experiments, running experiments. You know, I'm curious how your platform helps me with this issue. Um, I have a team of, of around 10 people building my AI agents platform, and we constantly change things, like, all the time.

**[39:58](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2398s)** And we have a lot of feature flags, and some of them are experiments. And the, the, the rate of the change is, is so big. Like, every day, everything changes.

**[40:09](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2409s)** I just cannot, uh, uh, compare the, the, the, the traces, uh, the sessions of users because, um, I don't have [laughs] enough time to do it, you know?

**[40:22](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2422s)** Yeah.

**[40:22](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2422s)** Um, I, I need to have, like, a base system and then, uh, run, uh, a few days with, uh, on, uh, on parts of the users-

**[40:31](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2431s)** Mm-hmm

**[40:31](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2431s)** ... with one feature flag enabled so I can actually ex- uh, compare the data, analyze and get some insights out of it. And I just don't have enough time to do it, [laughs] you know?

**[40:41](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2441s)** Yeah.

**[40:42](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2442s)** Um-

**[40:42](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2442s)** So how are you doing-- How are you sort of doing that right now? Are you just kinda...

**[40:46](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2446s)** It's like Wild West, you know?

**[40:48](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2448s)** Yeah.

**[40:49](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2449s)** That's why I said I'm just using, mostly using Claude because I, I just give it everything and ask it questions and try to, like, figure out the, the insights.

**[40:58](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2458s)** But it's not really, you know-

**[41:02](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2462s)** Yeah. I get what, I get what you're saying. So a few things there. The first is, like, you can use experiments. If you, if you wanna keep that, like, shipping speed, you don't have to run, like, long multi-day experiments.

**[41:12](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2472s)** You can ship something, and if you have a sufficient sample size, you could see pretty quickly if there's any regressions or not. Like, you just... Maybe it's, like, 1% different or 2%.

**[41:22](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2482s)** That's enough for you to be like, "Okay, it's fine. It's not, like, breaking anything drastic." The other thing is, like, kind of what Danny was talking about. This-- We have an agent which is basically, you could think of, it's basically exposing all of these signals to Claude to make decisions on if things are better or not.

**[41:41](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2501s)** And we're thinking also about how we close this loop. Um, maybe you h- you have a really good set of signals, and then you, you have, like, essentially an agent that can look at all these signals, and then it can find issues based on that, what's changing, et cetera.

**[41:58](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2518s)** And then it can, like, create a PR based on that, and then it can see how, you know, run some new experiments based on these new PRs and bui- like, this can become this infinitely self-improving loop.

**[42:09](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2529s)** Um, which is like, which is very interesting, but that's one thing that I'd think about. I don't know if you have any additional thoughts.

**[42:16](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2536s)** It's slow because you need to deploy it to production and wait for, for some data to-

**[42:21](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2541s)** Yeah

**[42:22](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2542s)** ... to be gathered.

**[42:23](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2543s)** Yeah. Depends on how, how much data you have.

**[42:26](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2546s)** Yeah.

**[42:26](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2546s)** Um, but that's p- it's, uh, yeah, it r- it, it really depends on how big these sample groups are as well, et cetera. Sometimes it's, like, a few minutes you can tell, but sometimes you wanna wait for longer.

**[42:41](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2561s)** Yeah.

**[42:41](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2561s)** Uh, does your platform help with the, like, uh- Experiments, uh, on sessions, so we can maybe automatically enable-

**[42:50](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2570s)** Mm.

**[42:50](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2570s)** -some experiments. So, so we can, like, uh, take care of the logic that every session has only one experiment-

**[42:55](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2575s)** Yeah

**[42:55](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2575s)** ... enabled, so we can easily compare it to the base or something like that.

**[43:00](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2580s)** We have-- We're working on stuff like that acti-actively, but, uh, yeah, coming.

**[43:03](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2583s)** Great. Thanks.

**[43:06](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2586s)** I'm wondering whether we are storing any original traces, and then when I come in and I implement my new signal source called by whatever, if you can, like, backfill-

**[43:15](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2595s)** Yeah

**[43:15](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2595s)** ... the signal for the original-

**[43:17](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2597s)** Yeah

**[43:17](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2597s)** ... produce, so I can do some kind of post-mortem analysis.

**[43:20](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2600s)** Yeah. We do. S-so you can, like, ingest all your historical data, and then when you create a signal, we actually sort of like run, like, a quick backfill of the past couple of days.

**[43:30](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2610s)** Yeah.

**[43:30](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2610s)** So, uh, yes. So that's definitely supported.

**[43:39](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2619s)** Thanks.

**[43:40](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2620s)** Is there a free plan to try it out?

**[43:43](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2623s)** Uh, we do have a free trial. We're gonna try to make... It's, right now it's two weeks. Uh, probably gonna make that longer soon. But if you just DM me, I can-

**[43:51](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2631s)** Yeah.

**[43:51](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2631s)** If you... Maybe I can have my... Should I-- Oh, do you wanna open this so I can just have our-

**[43:57](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2637s)** Yep

**[43:57](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2637s)** ... things? Well, yeah. But if you just...

**[44:01](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2641s)** So we are hiring. That's a, that is a, a thing, uh, that we're very excited about, like, trying to massively increase the size of the team. Um, and if you message me at either Twitter or you can email me as well, like, that's something I can just set you up with a longer free trial.

**[44:19](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2659s)** Yeah.

**[44:19](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2659s)** And, um, internally, so we use Opik and Sentry and others. Um, how do you guys... Like, I would imagine you guys also use those tools.

**[44:31](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2671s)** Yeah.

**[44:31](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2671s)** Yeah.

**[44:31](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2671s)** And how does Raindrop fits? From how I'm, I'm understanding it, it's you're creating signal with your own models, whatever you're using, so that-

**[44:40](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2680s)** Yeah

**[44:41](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2681s)** ... you make our lives easier to identify signals and, uh, like, harmful intents and user behaviors. Uh, but, uh, how would you maybe have an example of how do you have that full stack of how it works with the Sentry and Opik and, and, like, maybe where there are overlaps where you go directly for those competitors?

**[45:02](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2702s)** So if you're sending all the telemetry data, we can find any exceptions in the traces, tool errors, et cetera, and that's a thing that you can also track within Raindrop, and that's, that is a explicit signal.

**[45:12](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2712s)** So, uh, there's like implicit and explicit signals, so that becomes an explicit signal. Um,

**[45:19](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2719s)** do you, uh, do you wanna?

**[45:21](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2721s)** So I think most of the observability platforms will give you, like, the agent trace, the token usage, uh, if the tool call failed or not. Uh, but I think where we sort of like shine is sort of like the fuzzy part, the fuzzy failures, right?

**[45:36](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2736s)** Where the user is, like, frustrated, which I think matters more than, um, the explicit signal that you sort of get from Sentry. I mean, obviously, those are also important, but we focus a bit more on the fuzzier side of the failure space.

**[45:51](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2751s)** Uh, but at the same time, we also have a trace view. I think we also have a very interesting feature called, like, trajectories, uh, which sort of like visualizes...

**[46:00](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2760s)** If you want to find, like, uh, a trace, uh, which has, like, three different tool call failures, uh, so you can actually-

**[46:08](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2768s)** I think, well, maybe it's often, yeah, but-

**[46:10](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2770s)** Okay. Let me just get in. So you can sort of like describe the,

**[46:18](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2778s)** uh, type of trace that you want to look at. Uh, so

**[46:24](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2784s)** let's see. Hope we have, like, data, but, uh, you can more or less like describe, uh, the type of trajectories that you want to see, uh, instead of just, like, configuring it.

**[46:36](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2796s)** So we do both in a way, so you can obviously set up, uh, tools are failing sort of like alert as well.

**[46:46](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2806s)** So you can just search, like, for any trajectory. Um,

**[46:52](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2812s)** so yeah, you can see that this is sort of how the tools are be, being called, in what order. You can see which ones have, have errors. You click into them, you can see the input and the o-output to the specific tool, like what actually screwed up here.

**[47:06](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2826s)** Um, and you can see, okay, it's interesting that this has, like, this... The, th- No one lets you... Th-this is pretty much the only place where you can visualize tools like this.

**[47:15](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2835s)** Um, but you can see here, like, you can get a shape and understanding of the topology of what's going on here. And you can see when there's other ones that look similar, you can sort of see, okay, this kind of looks similar to this, and then that gives you a sense.

**[47:28](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2848s)** You can do, like, search on this. Again, we have an agent that can look through these and give you a sense of what's going wrong, and so it just makes it really easy to find, uh, issues in, in agents.

**[47:40](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2860s)** Um, yeah. Cool. All right. Anything else? No. Any other questions?

**[47:46](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2866s)** Can you export the data that you just showed?

**[47:49](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2869s)** Uh, the trajectories data?

**[47:50](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2870s)** Yeah.

**[47:51](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2871s)** Uh, what would you... You wanna export, like, just the raw trace logs? Or what, what do you want?

**[47:56](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2876s)** Uh, yeah, for the tool calls that are interesting.

**[47:58](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2878s)** Uh-

**[47:58](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2878s)** So I think we... Usually, what our customers do is that they already have, like, a OTel stream, right?

**[48:04](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2884s)** Yeah.

**[48:04](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2884s)** So we just end up being, like, another, uh, target, I guess.

**[48:08](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2888s)** Yeah.

**[48:08](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2888s)** But at the same time, uh, they do want us to, like, export signals that we label.

**[48:13](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2893s)** Yeah.

**[48:13](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2893s)** Yeah.

**[48:13](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2893s)** So we do support, like, uh, BigQuery and, uh, Snowflake. So we do export the event and then the signals that were classified for that event.

**[48:23](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2903s)** Perfect.

**[48:23](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2903s)** Last questions?

**[48:24](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2904s)** Can, uh, can we look at signals? Or like, um...

**[48:31](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2911s)** Let's do it a longer timeframe. So let's go over the last month.

**[48:41](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2921s)** So you can see stuff like refusals, and then again, if you click into any of these, you can get a sense of over time, task failure, jailbreaking, like what specifically is going on.

**[48:50](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2930s)** And then you have your self-diagnostics ones as well. Um, capability gap, et cetera. Cool.

**[48:57](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2937s)** And do you have open data on, like, number of traces that you guys know? Because it seems that with your clients, um, the tool is extremely valuable when you have those, um,

**[49:10](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2950s)** a-agents adopted at a very big scale. And so I can imagine that you have a lot of data. Do you have some data-

**[49:16](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2956s)** Yeah, it starts being... Is your question is, like, what's the smallest where it's useful or what's the-

**[49:21](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2961s)** Uh, like, like volume of, uh, all the data that you're receiving, processing, and generating signal around, like, um, how many jailbreaks do you see across all the clients?

**[49:30](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2970s)** Oh, do we have any sort of like-

**[49:32](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2972s)** Yeah, like, like how we've been-

**[49:33](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2973s)** We should, we should do something like that. That would actually-

**[49:35](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2975s)** Sort of guides.

**[49:36](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2976s)** That would be very interesting. We don't have anything like that, no.

**[49:38](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2978s)** I think there are, like, mixed opinions about that, I think. Eight Sleep does it in a way, right?

**[49:42](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2982s)** Yeah.

**[49:43](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2983s)** But people generally have a negative reaction to it.

**[49:45](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2985s)** Yeah.

**[49:45](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2985s)** Uh, maybe it's different here, but at the same time, do our customers want us to do that? Is, like, a different question as well, right? So.

**[49:52](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2992s)** Yeah.

**[49:53](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=2993s)** Uh, but yeah, we would love to, but, uh, I think there are, like, compliance reasons where we can't actually put a customer's data out there.

**[50:03](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=3003s)** Cool. Anything else? [audience applauding] All right. Thank you, everyone.

**[50:10](https://www.youtube.com/watch?v=-aM2EDTiaMs&t=3010s)** Thank you. [upbeat music]
