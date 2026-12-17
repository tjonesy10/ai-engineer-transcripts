---
title: "The Devops Engineer Who Never Sleeps — Diamond Bishop, Datadog"
video_id: "VZzUhELgYk4"
url: "https://www.youtube.com/watch?v=VZzUhELgYk4"
upload_date: "2025-04-22"
date_precision: "exact"
duration: "16:18"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3198
---

# The Devops Engineer Who Never Sleeps — Diamond Bishop, Datadog

[Watch on YouTube](https://www.youtube.com/watch?v=VZzUhELgYk4) · uploaded 2025-04-22 · 16:18 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/VZzUhELgYk4-devops-engineer-who-never-sleeps))

## Transcript

**[00:00](https://www.youtube.com/watch?v=VZzUhELgYk4&t=0s)** [on-hold music] Hey, I'm Diamond.

**[00:18](https://www.youtube.com/watch?v=VZzUhELgYk4&t=18s)** I hope everyone's, you know, feeling the AGI today. Um, I'll be sharing our AI agents at Datadog and what we've learned building the DevOps engineer who never sleeps. I came all the way from the New York Times building, uh, right across here, uh, to see all of you, so I hope it's worth it.

**[00:34](https://www.youtube.com/watch?v=VZzUhELgYk4&t=34s)** I've been working for my entire career, about fifteen years or so, in AI, trying to build more AI friends than coworkers. Um, I wouldn't read too much into that.

**[00:43](https://www.youtube.com/watch?v=VZzUhELgYk4&t=43s)** I have human ones too, um, I promise. Um, throughout the kinda AI winters and lulls of the last fifteen years or so, I've managed to keep doing just that at Microsoft Cortana, um, building out Alexa at Amazon, working on PyTorch at Meta, and building my own AI startup that was working on a DevOps assistant.

**[01:03](https://www.youtube.com/watch?v=VZzUhELgYk4&t=63s)** Now, at Datadog, we're building out Bits AI, which is the AI assistant who's there to help all of you with your DevOps problems.

**[01:11](https://www.youtube.com/watch?v=VZzUhELgYk4&t=71s)** So today I'll, I'll talk a little about that, talk a little about the history of AI at Datadog, a little bit about how we think about AI agents today and where we think things are going for the future.

**[01:23](https://www.youtube.com/watch?v=VZzUhELgYk4&t=83s)** Datadog is the observability and security platform for cloud applications. There's a lot that we do, um, but it kind of all boils down to being able to observe what's happening in your system and take action on that, make it easier to understand, make it easier for us to, uh, simply understand and build out things to have a

**[01:43](https://www.youtube.com/watch?v=VZzUhELgYk4&t=103s)** safer and more DevOps-friendly system. We've been shipping AI for quite a while, actually. Um, it's not always in your face. It's not always out there saying, "Here's a big AI product," but things like proactive alerting, really understanding things like root cause analysis, impact analysis, and change tracking, and much more has been happening since twenty fifteen or so.

**[02:07](https://www.youtube.com/watch?v=VZzUhELgYk4&t=127s)** But things are changing. This is a clear era shift. I think of this kind of similar terms to the microprocessor or the shift to SaaS. Um, bigger, smarter models, reasoning and multimodal coming, uh, foundation model wars happening.

**[02:22](https://www.youtube.com/watch?v=VZzUhELgYk4&t=142s)** This general shift where intelligence becomes too shift-- too cheap to meter.

**[02:27](https://www.youtube.com/watch?v=VZzUhELgYk4&t=147s)** And what this means is products like Cursor are growing, you know, terribly fast, um, and really people are expecting more and more from AI every day. Um, with these advancements at Datadog, we're really trying to rise to meet this shift as well.

**[02:42](https://www.youtube.com/watch?v=VZzUhELgYk4&t=162s)** The future's uncertain. This kind of ambiguity creates opportunity, but there's a lot of potential.

**[02:49](https://www.youtube.com/watch?v=VZzUhELgYk4&t=169s)** For us, that's kind of the dawning of this intelligence age. We're working to move up the stack to leverage these advancements and give even more to our customers by making it so that you don't use Datadog as just the DevOps platform, but also as AI agents that use that platform for you.

**[03:06](https://www.youtube.com/watch?v=VZzUhELgYk4&t=186s)** This requires work in a few key areas that I'll talk about. Developing the actual agents, doing eval, you just heard a lot about eval, we think about that every day, for better or worse, um, and building out new types of observability.

**[03:21](https://www.youtube.com/watch?v=VZzUhELgYk4&t=201s)** There's a few agents that we're working on right now in private beta. The first is the AI Software Engineer. This kinda looks at problems for you, looks at errors, tries to recommend code, uh, that we can generate to help you improve your system.

**[03:33](https://www.youtube.com/watch?v=VZzUhELgYk4&t=213s)** The second is the AI On-Call Engineer. This wakes up for you in the middle of the night, does your work, hopefully makes it so you have to get paged less frequently.

**[03:41](https://www.youtube.com/watch?v=VZzUhELgYk4&t=221s)** And then we have a lot more on the way.

**[03:45](https://www.youtube.com/watch?v=VZzUhELgYk4&t=225s)** So I'm gonna talk a little bit about the AI On-Call Engineer first. This is the one that, you know, everyone wants to save them from that two AM alert.

**[03:53](https://www.youtube.com/watch?v=VZzUhELgYk4&t=233s)** You don't wanna have to wake up in the middle of the night, go and look through your runbook, go and figure out what's going on if you can help it.

**[03:59](https://www.youtube.com/watch?v=VZzUhELgYk4&t=239s)** Our On-Call Engineer is there to really make it so you can keep sleeping. This agent proactively kicks off when an alert occurs and works to first situationally orient, read things like your runbooks, grab context of the alert, and then goes and, you know, figures out the kinda common stuff that each of you would do on Datadog already.

**[04:17](https://www.youtube.com/watch?v=VZzUhELgYk4&t=257s)** Look through logs, look through metrics, look through traces, and kinda act in this loop to figure out what's going on.

**[04:25](https://www.youtube.com/watch?v=VZzUhELgYk4&t=265s)** The On-Call Agent's great for both automatically running investigations for me, but also, you know, being able to look through and find summaries and find information for me before I even get to my computer.

**[04:35](https://www.youtube.com/watch?v=VZzUhELgYk4&t=275s)** So if I want to get insights into why an alert just occurred or figure out why a trace might, uh, be showing an error, this agent can jump ahead, pull information for me, and show it to me.

**[04:46](https://www.youtube.com/watch?v=VZzUhELgYk4&t=286s)** We also have added a new page that makes it easy so that you can have human/AI collaboration. This is still something I'm thinking about a lot, is like what, what kind of collaboration do we expect?

**[04:55](https://www.youtube.com/watch?v=VZzUhELgYk4&t=295s)** We want our agents to act as humans, but we also need to be able to verify what they did and be able to kind of look over what they're doing and really learn from it.

**[05:04](https://www.youtube.com/watch?v=VZzUhELgYk4&t=304s)** It also helps you to kind of earn trust along the way. I can see the reason why, uh, this hypothesis, for example, was generated, I can see what the agent found, and I can make decisions about whether or not I agree along the way.

**[05:19](https://www.youtube.com/watch?v=VZzUhELgYk4&t=319s)** It also tells you things like what steps did it actually take out of your runbook? And kinda like a junior engineer who does this work, I can go ask follow-up questions, find out why it did a certain thing.

**[05:30](https://www.youtube.com/watch?v=VZzUhELgYk4&t=330s)** A little more insight into how we're making this happen. Much like a human SRE or DevOps engineer, our agent works to put together hypotheses on what might be happening and reason over them, coming up with ways to test them, use tools in the Toolformer sense to try out ideas, run queries against logs, metrics, et cetera, and work

**[05:48](https://www.youtube.com/watch?v=VZzUhELgYk4&t=348s)** to validate or invalidate each hypothesis. In the case that it does find a solid root cause, our agent cau-- uh, can suggest remediations along the way. Again, just like a human might.

**[05:59](https://www.youtube.com/watch?v=VZzUhELgYk4&t=359s)** Might say, "Hey, we should page in that other team that's involved here."

**[06:02](https://www.youtube.com/watch?v=VZzUhELgYk4&t=362s)** Or it might offer to scale up or down your infrastructure. Over time, we plan to add more built-in actions and eventually discover new types of workflows based on what your team has done.

**[06:12](https://www.youtube.com/watch?v=VZzUhELgYk4&t=372s)** But if you already have certain workflows that you've set up in Datadog, um, we can tie directly into them and make it so that our agent can understand those workflows and how they might map to helping you remediate a problem.

**[06:26](https://www.youtube.com/watch?v=VZzUhELgYk4&t=386s)** And if it's a real incident, the on-call engineer is not usually done once an issue is remediated. You usually go and write a postmortem, you go try to learn from it, you share it with your team.

**[06:35](https://www.youtube.com/watch?v=VZzUhELgYk4&t=395s)** Our agent can do the same, write out your postmortem for you, look at what occurred at-- during the entire time, what it did, what humans did, and put that together so that you have something ready in the morning.

**[06:46](https://www.youtube.com/watch?v=VZzUhELgYk4&t=406s)** So that was the on-call engineer. Um, that's the one that is, you know, trying to help you in the middle of the night, trying to help you every time alerts come on.

**[06:54](https://www.youtube.com/watch?v=VZzUhELgYk4&t=414s)** Um, we also have this AI Software Engineer. I think of this as the proactive developer, the DevOps or software engineering agent who observes and acts on things like errors coming through.

**[07:04](https://www.youtube.com/watch?v=VZzUhELgYk4&t=424s)** This is kind of the error tracking assistant. It automatically analyzes these errors, identifies causes, and proposes solutions. Those solutions can include generating a code fix and working to reduce the number of on-call incidents you have in the first place, so they can work in concert to make a better system over time.

**[07:21](https://www.youtube.com/watch?v=VZzUhELgYk4&t=441s)** In this case, the assistant has caught a recursion issue, proposes a fix,

**[07:27](https://www.youtube.com/watch?v=VZzUhELgYk4&t=447s)** and even creates a regression test so that we can catch it if it happens again in the future. We have the option to create a PR in GitHub or open the diff in VS Code for editing.

**[07:37](https://www.youtube.com/watch?v=VZzUhELgYk4&t=457s)** This workflow significantly reduces the time spent by an engineer manually writing and testing code and greatly reduces human time spent overall.

**[07:46](https://www.youtube.com/watch?v=VZzUhELgYk4&t=466s)** So what have we learned building out these agents and some of the new ones that we're working on today? Well, we've learned quite a lot. Um, there's a lot of things that we started with that we kinda went back and, and redid.

**[07:56](https://www.youtube.com/watch?v=VZzUhELgYk4&t=476s)** Um, but a few areas I'll touch on that I hope help you as you develop your own. First is scoping tasks for evaluation. It's very easy, you know, to build out demos quickly, much harder sometimes to scope and eval what's occurring.

**[08:09](https://www.youtube.com/watch?v=VZzUhELgYk4&t=489s)** Second is building the right team who's ready to move fast and deal with the ambiguity that comes with these kinda problems. Third is that, you know, the UX of old is changing.

**[08:18](https://www.youtube.com/watch?v=VZzUhELgYk4&t=498s)** Um, that's something that everyone needs to be comfortable with. And fourth is observability matters. You know, uh, um, surprising for Datadog to say that, I'm sure, but observability is terribly important even in this new era.

**[08:31](https://www.youtube.com/watch?v=VZzUhELgYk4&t=511s)** So scoping the problems, scoping the work to be done. I like to think about this as defining jobs to be done and really kinda trying to clearly understand step by step what you'd like to do.

**[08:42](https://www.youtube.com/watch?v=VZzUhELgYk4&t=522s)** Think about it from the human angle first, and think about how another human might go and evaluate it. Um, this is why we build out vertical task-specific agents rather than building out generalized agents.

**[08:52](https://www.youtube.com/watch?v=VZzUhELgYk4&t=532s)** We also want, where possible, this to be measurable and verifiable, and at each step. This has honestly been one of the biggest pain points for us, and I think this is true for many people working in agents, where you can quickly build out a demo, you can quickly build something that looks like it works, but then it's

**[09:06](https://www.youtube.com/watch?v=VZzUhELgYk4&t=546s)** very hard to actually verify that over time and improve it. Um, use your domain experts, but use them more like design partners or task verifiers. Don't use them as the people who will go and kinda write the code or rules for it, because there is a big difference in how these kinda stochastic models work versus how experts

**[09:23](https://www.youtube.com/watch?v=VZzUhELgYk4&t=563s)** work. You know, everyone kinda knows Noam and his, uh, anti-NLP, um, rants, but that kind of stuff happens pretty frequently to domain experts.

**[09:33](https://www.youtube.com/watch?v=VZzUhELgYk4&t=573s)** Eval, eval, eval. I can't stress this enough. Um, start by thinking deeply about your eval. The number of mistakes we made by not thinking about eval first is, uh, frustrating and something that I think everyone should think about.

**[09:45](https://www.youtube.com/watch?v=VZzUhELgYk4&t=585s)** It's very easy to build these demos, as I said, um, but everything in this fuzzy stochastic world requires good eval, even something small to start. This means offline, online, and kinda living eval.

**[09:57](https://www.youtube.com/watch?v=VZzUhELgYk4&t=597s)** Have end-to-end, uh, uh, uh, tasks, have end-to-end measurements. Um, make it so you also instrument appropriately the way to know if humans are using your product right and giving you feedback, and then make this a living, breathing test set.

**[10:12](https://www.youtube.com/watch?v=VZzUhELgYk4&t=612s)** Building the team. Um, you don't have to have a bunch of ML experts. There aren't that many to go around right now. Um, what you really need is you wanna seed it with one or two and then have a bunch of optimistic generalists who are very good at writing code and very willing to try things out fast.

**[10:27](https://www.youtube.com/watch?v=VZzUhELgYk4&t=627s)** Um, I'll also note that UX and front-end matters more than I'd like as a back-end engineer myself, um, but it's terribly important as you collaborate with these thing-- uh, with these agents and assistants.

**[10:37](https://www.youtube.com/watch?v=VZzUhELgYk4&t=637s)** Um, and then you want teammates and people who are excited to be AI augmented themselves. This is day-to-day U-- AI use. This is explorer types who wanna learn. This is a field that's changing fast.

**[10:49](https://www.youtube.com/watch?v=VZzUhELgYk4&t=649s)** Um, and if you don't have people like that, you're gonna kinda get stuck.

**[10:53](https://www.youtube.com/watch?v=VZzUhELgYk4&t=653s)** You want folks who kinda, you know, yeah, yearn for the vast and endless AI capabilities, right? Um, it's a big world out there and there's a lot going on.

**[11:01](https://www.youtube.com/watch?v=VZzUhELgYk4&t=661s)** Ye olde UX. Um, this is one of those things that I still, you know, we think about, we go back and forth every day. Um, it's an area that I didn't realize was quite so important initially when I started working in this field.

**[11:13](https://www.youtube.com/watch?v=VZzUhELgYk4&t=673s)** Um, despite my engineering sensibilities and lack of UX, it's terribly important. Um, this is such an early space of work. This is kind of one of the more important things here as you collaborate and work together.

**[11:24](https://www.youtube.com/watch?v=VZzUhELgYk4&t=684s)** But the old UX patterns are changing. Be comfortable with that. Um, and so far, I'm partial to agents that work more and more like human teammates instead of building out a bunch of new pages or buttons.

**[11:35](https://www.youtube.com/watch?v=VZzUhELgYk4&t=695s)** So who watches the watchmen, right? Um, you have these agents running around. Um, observability is actually really important, and don't make it an afterthought. Um, these are complex workflows.

**[11:45](https://www.youtube.com/watch?v=VZzUhELgYk4&t=705s)** You really need situational awareness to debug problems, and this has saved us time a lot as we start to work with, um, a new view that we're calling LLM Observability in the Datadog product.

**[11:55](https://www.youtube.com/watch?v=VZzUhELgYk4&t=715s)** Um, Datadog in general has a full observability stack. As mo-- many of you know, we can look at GPUs, um, we can look at LLM monitoring, we can look at really your system end to end.

**[12:05](https://www.youtube.com/watch?v=VZzUhELgYk4&t=725s)** But tying in the LLM observability has been very helpful because you have a wide variety of interactions and calls out to models you're hosting, models you're running, maybe models you're using through an API, and we can make 'em all, uh, kind of grouped together in the same pane of glass, so you can look at them and debug

**[12:20](https://www.youtube.com/watch?v=VZzUhELgYk4&t=740s)** what's occurring. I will note though, that this can get messy fast with agents. Our agent, for example, has very complex multi-step calls. You're not gonna look at this and figure out what's going on right away.

**[12:34](https://www.youtube.com/watch?v=VZzUhELgYk4&t=754s)** Um, this can be hundreds of calls. This can be, uh, you know, uh, tons of different places where it's making decisions about tools, looping time and time again, and if you just look through a full list of these things, you'll never really figure out what's going on.

**[12:46](https://www.youtube.com/watch?v=VZzUhELgYk4&t=766s)** So here's a quick, you know, sneak peek into a more agent view of what's occurring inside of our observability tools. This is our agent graph. Um, really what this means is that I can kinda look at it just like our agent did and looking at workflows that are occurring.

**[12:59](https://www.youtube.com/watch?v=VZzUhELgYk4&t=779s)** You can see in this, even though it's a big graph, uh, there's a little bright red node here. If we zoom into that, we can actually see where errors were occurring.

**[13:06](https://www.youtube.com/watch?v=VZzUhELgYk4&t=786s)** This is very human-readable, something that makes it super easy to figure out what's going on when your complex workflow is running.

**[13:15](https://www.youtube.com/watch?v=VZzUhELgYk4&t=795s)** As an aside though, I do also want to note what I think of as kind of like the agent or application layer bitter lesson. Uh, general methods that can leverage new off-the-shelf models are ultimately the most effective, um, by a large margin.

**[13:28](https://www.youtube.com/watch?v=VZzUhELgYk4&t=808s)** Um, I hate to say it, but, like, you sit there, you fine-tune, you do all this work on, like, the specific w- uh, you know, project, the specific task, and then all of a sudden, you know, OpenAI or someone comes out with a new model, and it handles all this, you know, kinda quickly.

**[13:40](https://www.youtube.com/watch?v=VZzUhELgYk4&t=820s)** A lot of the reasoning is solved for you. Um, we're not quite there where it handles all of it very quickly, but you should be at a point where you can easily try out any of these models, um, and don't feel stuck to a particular model that you're, you've been working on for a while.

**[13:53](https://www.youtube.com/watch?v=VZzUhELgYk4&t=833s)** You know, a rising tide lifts all boats here.

**[13:59](https://www.youtube.com/watch?v=VZzUhELgYk4&t=839s)** Um, I also think a lot about not just building agents, but what it might mean for other agents to be users of Datadog and other SaaS products. Um, there's a good chance that agents surpass humans as users in the next five years.

**[14:11](https://www.youtube.com/watch?v=VZzUhELgYk4&t=851s)** Um, I'm probably somewhere in the middle on my estimate there. You know, there are people who will tell you that'll happen in the next year. There are people who will tell you, you know, it'll happen in ten years.

**[14:18](https://www.youtube.com/watch?v=VZzUhELgYk4&t=858s)** I, I think we're somewhere around the five-year mark. Um, but th- this means that you shouldn't just be building for humans or building your own agents. You should really think about agents that might use your product as well.

**[14:28](https://www.youtube.com/watch?v=VZzUhELgYk4&t=868s)** An example of this is, like, third-party agents like Claude might use, you know, Datadog directly. I set this up with MCP relatively quickly. Um, but any type of agent that might be coming in and using your platform, you should think of the context you wanna provide them, the information you wanna provide about your APIs that agents would

**[14:44](https://www.youtube.com/watch?v=VZzUhELgYk4&t=884s)** use more than humans. So looking ahead, um, the future's gonna be weird, it'll be fun, uh, and AI accelerate-- is accelerating each and every day. I strongly believe that we'll be he-- able to offer a team of DevSecOps agents for hire to each of you soon.

**[15:01](https://www.youtube.com/watch?v=VZzUhELgYk4&t=901s)** You don't have to go and use our platform directly and integrate directly. Ideally, our agents will do that for you, and our agents will handle your on-call and everything like that for you.

**[15:09](https://www.youtube.com/watch?v=VZzUhELgYk4&t=909s)** Um, I also do think that AI agents will be customers. Many of you building out SRE agents and other types of agents, coding agents, should use our platform, should use our tools, um, just like a human would, and, uh, we can't wait to see that.

**[15:23](https://www.youtube.com/watch?v=VZzUhELgYk4&t=923s)** And generally, I think that small companies out there are gonna be building, built by someone who can use automated developers like Cursor or Devin to get their ideas out into the real world, and then agents like ours to handle operations and security in a way that lets, you know, an order of magnitude more ideas make it out

**[15:39](https://www.youtube.com/watch?v=VZzUhELgYk4&t=939s)** into the real world. Thank you so much. Um, please reach out if you're building any agents that wanna use us, um, or if you'd like to check out our agents as well.

**[15:48](https://www.youtube.com/watch?v=VZzUhELgYk4&t=948s)** Um, there's a lot to build here. And if you wanna work in this space, we are hiring more AI engineers and people who are just excited about it. But thank you very much. [upbeat music]
