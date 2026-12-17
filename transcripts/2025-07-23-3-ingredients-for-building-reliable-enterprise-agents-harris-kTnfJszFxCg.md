---
title: "3 ingredients for building reliable enterprise agents - Harrison Chase, LangChain/LangGraph"
video_id: "kTnfJszFxCg"
url: "https://www.youtube.com/watch?v=kTnfJszFxCg"
upload_date: "2025-07-23"
date_precision: "exact"
duration: "20:55"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4484
---

# 3 ingredients for building reliable enterprise agents - Harrison Chase, LangChain/LangGraph

[Watch on YouTube](https://www.youtube.com/watch?v=kTnfJszFxCg) · uploaded 2025-07-23 · 20:55 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/kTnfJszFxCg-3-ingredients-building-reliable-enterprise-agents))

## Transcript

**[00:00](https://www.youtube.com/watch?v=kTnfJszFxCg&t=0s)** [upbeat music] I wanna talk today a little bit about trying to build reliable agents in the enterprise.

**[00:19](https://www.youtube.com/watch?v=kTnfJszFxCg&t=19s)** This is something we work with a bunch of people for, both people building as developers inside of an enterprise looking to build agents for, for their company, but also people who are looking to build solutions and, and, and bring them and sell them into enterprises.

**[00:34](https://www.youtube.com/watch?v=kTnfJszFxCg&t=34s)** Um, it, it-- and so I wanted to talk a little bit about some of what we see kind of being the, the success tips and tricks for making this happen.

**[00:42](https://www.youtube.com/watch?v=kTnfJszFxCg&t=42s)** So, uh, the, the vision of the future that, that I and other people I think have a, have a similar view of for agents is that there'll be a lot of them.

**[00:50](https://www.youtube.com/watch?v=kTnfJszFxCg&t=50s)** They'll be running around the enterprise doing different things. They'll, they'll be, you know, an agent for every different task. We'll be coordinating with them. We'll be kind of like a manager, a supervisor.

**[00:58](https://www.youtube.com/watch?v=kTnfJszFxCg&t=58s)** And, and so, and so how do we get to that vision, and what, uh, what, what parts of this will kind of like arrive before, before the others?

**[01:10](https://www.youtube.com/watch?v=kTnfJszFxCg&t=70s)** Um, it-- and, and so I was thinking about this question, what makes some agents kind of like succeed in the enterprise and, and, and some fail? And I was chatting, uh, with, with my friend Assaf.

**[01:19](https://www.youtube.com/watch?v=kTnfJszFxCg&t=79s)** He's the head of AI at Monday. He also wrote GPT-Researcher. It's a great open source package. Uh, I was chatting with him a few weeks ago, um, and, uh, a lot of the ideas here are borrowed from that conversation.

**[01:30](https://www.youtube.com/watch?v=kTnfJszFxCg&t=90s)** He'll probably write a, a blog post about this, uh, with a slightly different framing, which I would encourage everyone to, to check out. So I just wanna give him a massive shout-out, and if you have the opportunity to, to chat with him, you should definitely take that opportunity.

**[01:43](https://www.youtube.com/watch?v=kTnfJszFxCg&t=103s)** Um, thinking about it from like first principles, like what makes agents successful in the enterprise? Uh, it'll make it successful, it will make it more likely to be adopted the greater the value of the agent if it's right.

**[01:57](https://www.youtube.com/watch?v=kTnfJszFxCg&t=117s)** These, these probably aren't gonna sound kind of like earth-shattering, but hopefully we'll get to some interesting points. If-- the, the more value it provides when it's right, the more likely it will be to be adopted.

**[02:06](https://www.youtube.com/watch?v=kTnfJszFxCg&t=126s)** The more likely it is to have success, the more likely it will be to be adopted. And then the cost if it's wrong. If it-- if there's big costs when it's wrong, then it will be less likely to be adopted.

**[02:17](https://www.youtube.com/watch?v=kTnfJszFxCg&t=137s)** So I think these are three kind of like ingredients which are pretty simple and pretty basic, but I think provide an interesting kind of like first principles approach for how to think about building agents and what types of agents kind of like find success.

**[02:29](https://www.youtube.com/watch?v=kTnfJszFxCg&t=149s)** And, and you know, I say in the enterprise here, but I also think this applies just generally within, within, uh, kind of like society. Um, if, if we wanna try to put this into a fun little equation, you know, we can multiply the, the probability that something succeeds times the value that you get when it succeeds, and

**[02:44](https://www.youtube.com/watch?v=kTnfJszFxCg&t=164s)** then, and then do the opposite for the cost when it's wrong. And of course, like this needs to be greater than, than the cost of running the agent for you to wanna put it into production.

**[02:52](https://www.youtube.com/watch?v=kTnfJszFxCg&t=172s)** And so, uh, yeah, fun, fun little kind of like stats/math formula. So how can we build agents that score higher on this? 'Cause this is-- this hasn't been anything kind of like earth-shattering so far.

**[03:04](https://www.youtube.com/watch?v=kTnfJszFxCg&t=184s)** Hopefully, we'll get to some fun insights when we talk about how to make that, make that equation kind of like go up.

**[03:11](https://www.youtube.com/watch?v=kTnfJszFxCg&t=191s)** So how can we increase the, the, the value of, or uh, of, of things, um, when they go right, and, and what types of agents have higher value? So pa- so part of this is, uh, choosing kind of like problems where there is, there is really high kind of like value.

**[03:27](https://www.youtube.com/watch?v=kTnfJszFxCg&t=207s)** So a lot of the agents that have been successful so far, Harvey in the legal space is one of them. Um, in the finance space, we see stuff around research and summarization.

**[03:37](https://www.youtube.com/watch?v=kTnfJszFxCg&t=217s)** These are high value work tasks. People pay a lot of money for, for lawyers, uh, and, and, and for, and for research and investment research. And so these are examples of what I would say kind of like high value tasks are.

**[03:51](https://www.youtube.com/watch?v=kTnfJszFxCg&t=231s)** There's other ways to kind of like improve the value of what you're working on besides just switching kind of like the vertical completely, and I think we're starting to see some of this, especially more recently.

**[04:00](https://www.youtube.com/watch?v=kTnfJszFxCg&t=240s)** So if we think about RAG or if we think about kind of like existing question or old, older school question answering solutions, they would often respond kind of like quickly, ideally within five seconds, and give you a quick answer.

**[04:11](https://www.youtube.com/watch?v=kTnfJszFxCg&t=251s)** And we're starting to see a trend towards things like deep research, which go and run for an extended period of time. We're seeing the same with code. We start with Cursor.

**[04:19](https://www.youtube.com/watch?v=kTnfJszFxCg&t=259s)** It has kind of like inline auto-complete, maybe some chat question and answering there. In the past like three weeks, there's been, what? Seven different examples of these ambient agents that run in the background for like hours at a time.

**[04:31](https://www.youtube.com/watch?v=kTnfJszFxCg&t=271s)** And I think this speaks to ways that people are trying to get their agents to provide more value. They're getting them to do more work. Um, pr- pretty, pretty basic, but I do think that like as we have-- if you think about this future of agents working and what that means, that doesn't mean a co-pilot.

**[04:46](https://www.youtube.com/watch?v=kTnfJszFxCg&t=286s)** That means something working more autonomously in the background, doing more amounts of work. So besides kind of like focusing on areas or verticals that provide value, I think you can also absolutely reshift the, the UI, UX, the interaction pattern of what you're building to be kind of like more long-term and do more kind of like substantial patterns

**[05:08](https://www.youtube.com/watch?v=kTnfJszFxCg&t=308s)** of work. Let's talk about now the probability of success. How do we make this go up? So the, the, the, the-- there's a few-- there's two different aspects I wanna talk about here.

**[05:20](https://www.youtube.com/watch?v=kTnfJszFxCg&t=320s)** One, I think is about the reliability of agents. If you've built, uh, agents before, it's easy to get something that works in a prototype. It runs once, great. You can make a video, put it on Twitter, but it's hard to make it work reliably, put it in, in, in production.

**[05:34](https://www.youtube.com/watch?v=kTnfJszFxCg&t=334s)** And I think the, the core thing that we've seen... And, and, and by the way, for some parts of, of, of-- so for some types of agents, that's totally fine.

**[05:43](https://www.youtube.com/watch?v=kTnfJszFxCg&t=343s)** Um, you can have agents that, that run for a while and, and kind of like you don't know what they do and it-- and that, and that's totally fine.

**[05:51](https://www.youtube.com/watch?v=kTnfJszFxCg&t=351s)** Especially in the enterprise, we see oftentimes that people want more predictability, more control over what steps actually happen inside the agents. Maybe they always wanna do step A after step B.

**[06:02](https://www.youtube.com/watch?v=kTnfJszFxCg&t=362s)** And so if you prompt an agent to do that- Great. It might do that like 90% of the time. You don't know what the LLM will do. If you put that in a deterministic kind of like workflow or code, then it will always do that.

**[06:13](https://www.youtube.com/watch?v=kTnfJszFxCg&t=373s)** And so especially in the enterprise, we see that there are workflow-like things where you need more controllability, more predictability than you get by just prompting. And so what we've seen is more-- the, the solution for this is basically make more and more of your agent deterministic.

**[06:30](https://www.youtube.com/watch?v=kTnfJszFxCg&t=390s)** There's this concept of kind of like workflows versus agents. Anthropic wrote a great blog post on this that I'd encourage you to check out. Um, I, I would argue that instead of workflows versus agents, it's, it's oftentimes workflows and agents.

**[06:42](https://www.youtube.com/watch?v=kTnfJszFxCg&t=402s)** Uh, we see that parts of an agentic system are sometimes looping, calling a tool, and sometimes they're just doing A after B after C. An example of this is when you think about multi-agent architectures.

**[06:53](https://www.youtube.com/watch?v=kTnfJszFxCg&t=413s)** If you think about an architecture that has agent A, and then after agent A finishes, you always call agent B. Is, is that a workflow? Is that an agent?

**[07:01](https://www.youtube.com/watch?v=kTnfJszFxCg&t=421s)** It's, it's this middle ground. And so as we think about building tools for this, this, this future, uh, one of the, one of the things that we've released is LangGraph.

**[07:10](https://www.youtube.com/watch?v=kTnfJszFxCg&t=430s)** LangGraph is an agent framework. It's very different from other agent frameworks where it really leans into this spectrum of workflows and agents and allows you to be wherever, wherever is best for your application on that, on that kind of like curve.

**[07:24](https://www.youtube.com/watch?v=kTnfJszFxCg&t=444s)** And where, where on that curve is best totally depends on kind of like the application that you're building.

**[07:30](https://www.youtube.com/watch?v=kTnfJszFxCg&t=450s)** There, there, there's another thing, um, that, that is different from just building and changing the agent, and I think there's, uh, there's oftentimes really high error bars that people have when they think about how likely an agent is to work.

**[07:43](https://www.youtube.com/watch?v=kTnfJszFxCg&t=463s)** I think this technology's new. Um, when, when, uh, trying to get something built or approved or put into production inside an enterprise, I think there's a lot of, um, uncertainty and, and, and, and fear around this.

**[07:56](https://www.youtube.com/watch?v=kTnfJszFxCg&t=476s)** Um, and, and, and I think that relates to this fundamental kind of like

**[08:01](https://www.youtube.com/watch?v=kTnfJszFxCg&t=481s)** uncertainty around how this agent is kind of like performing. And so besides just like making it better, a really important thing that we see to do inside the enterprise, whether you're, you're, you're bringing a third-party agent and selling it as a service, or whether you're building inside, uh, uh, the enterprise yourself, is to work to kind of

**[08:20](https://www.youtube.com/watch?v=kTnfJszFxCg&t=500s)** like reduce the, the, the way that people see the error bars of how this agent performs. Um, so what I mean by that specifically is that this is where observability and evals actually plays a slightly different role than, than we would maybe think or we would maybe intend.

**[08:35](https://www.youtube.com/watch?v=kTnfJszFxCg&t=515s)** So w- we, we have a, we have an observability and eval solution called LangSmith. We built it for developers so that they could see what's going on inside their agent.

**[08:43](https://www.youtube.com/watch?v=kTnfJszFxCg&t=523s)** It's also proved really, really valuable for communicating to ex-external stakeholders what's going on inside the agent and, and how the agent performs and where it messes up and where it doesn't mess up and, and basically communicate these kind of like patterns.

**[08:58](https://www.youtube.com/watch?v=kTnfJszFxCg&t=538s)** Um, and so, and so again, like the observability part, you can just see every step that's happening inside the agent. This reduces the kind of like uncertainty that people have around what the agent and what it's actually doing.

**[09:07](https://www.youtube.com/watch?v=kTnfJszFxCg&t=547s)** They can see that it's making three, five LLM calls. It's not just one. They're actually being really thoughtful about the steps that are happening. And then you can benchmark it against different things.

**[09:16](https://www.youtube.com/watch?v=kTnfJszFxCg&t=556s)** Um, and so there, there's a, a, a great story of a user of ours who used LangSmith initially to build the agent, but then, but then brought it and showed it to the review panel as they were trying to get their agent approved to go into production.

**[09:29](https://www.youtube.com/watch?v=kTnfJszFxCg&t=569s)** And they, uh, they ended the meeting under time, which almost never happens, uh, if, if you've been to these review panels. A- and, and they showed them basically everythide-- everything inside LangSmith, and it helped reduce kind of like the, the perception or the risk that people had, um, of, of, of these agents.

**[09:48](https://www.youtube.com/watch?v=kTnfJszFxCg&t=588s)** And then, uh, the, the, the last thing I wanna about-- talk about is, is kind of like the cost of something if it's wrong. Um, there's similar to kind of like the probability of things being right, this, this plays an outsized kind of like role in-- especially in larger enterprises among review boards and, and, and managers, people's

**[10:07](https://www.youtube.com/watch?v=kTnfJszFxCg&t=607s)** like perceptions of these agents. People hear stories of agents going wild and causing kind of like brain, uh, brand damage or, or, you know, giving away things for free.

**[10:15](https://www.youtube.com/watch?v=kTnfJszFxCg&t=615s)** There's this-- I think there's an outsized perception of, of, of kind of like what could be-- what could happen if things go bad. And, and so I think there's a few kind of like UI/UX tricks that people are doing and that successful agents have to kind of like just make this an, a, a non-issue.

**[10:36](https://www.youtube.com/watch?v=kTnfJszFxCg&t=636s)** So, so one is just make it easy to reverse the changes that the agent makes. So if you think about code, and this is a screenshot of, of, of Replit Agent, it's, it's a, it's a, it's a diff that it generates a PR.

**[10:47](https://www.youtube.com/watch?v=kTnfJszFxCg&t=647s)** Code's really easy to revert. You, you go back to the previous commit. And so I think, I think that's part of the reason why we see code being one of the first, uh, kind of like real places that you can apply agents, besides the fact that the models are trained on it.

**[11:00](https://www.youtube.com/watch?v=kTnfJszFxCg&t=660s)** It's also that when you, when you use these agents, you create all these commits and, and, and, and re-- well, it depends how you do it. Replit does it in a very clever way, where every time they change a file, they save it as a new commit.

**[11:10](https://www.youtube.com/watch?v=kTnfJszFxCg&t=670s)** So you can always go back, you can always revert kind of like what the agent does. Um, and then, and then the second com-- part is, is having a human in the loop.

**[11:18](https://www.youtube.com/watch?v=kTnfJszFxCg&t=678s)** So rather than, uh, you know, merging, uh, code changes into, into main directly, open a PR. That's putting the human in the loop. And so then the, the, the effect of the agent is, it's not kind of like making changes.

**[11:30](https://www.youtube.com/watch?v=kTnfJszFxCg&t=690s)** There's the human who's kind of like approving what the agent does. And this seems, uh, uh, uh, maybe a little subtle, but I think it completely changes the cost calculations in people's minds about what the cost of the agent doing something bad is, 'cause now it's reversible, and you have a human who's gonna prevent it from even

**[11:47](https://www.youtube.com/watch?v=kTnfJszFxCg&t=707s)** going in in the first place if it's bad. Um, and, and, and so human in the loop is one of the big things that we see, uh, people selling these to enterprises and building inside enterprises really leaning into

**[11:59](https://www.youtube.com/watch?v=kTnfJszFxCg&t=719s)** So to make this a little bit more concrete, what are some examples of this? I think deep research is a pretty good example of this. If we think about this, there is a period of time up front when you're messaging with deep research that you go back and forth, it asks you follow-up questions, and you kind of

**[12:14](https://www.youtube.com/watch?v=kTnfJszFxCg&t=734s)** like calibrate on what you want to research. That puts kind of like the human in the loop. It also-- it makes sure that it gets a better result. So it increases kind of like the value that you're gonna get from the report because it's more aligned with what you actually want.

**[12:26](https://www.youtube.com/watch?v=kTnfJszFxCg&t=746s)** And then dur-- deep research, it doesn't, you know, take this and publish it as a blog out in the internet, or it doesn't take it and email it to your clients.

**[12:33](https://www.youtube.com/watch?v=kTnfJszFxCg&t=753s)** It produces just a, a, you know, a report that you can read and decide what to do with. So it's not actually doing anything. It's up to you to take that and, and, and do things.

**[12:41](https://www.youtube.com/watch?v=kTnfJszFxCg&t=761s)** I think similarly, when you think about, uh, code, it's a-- it's, it's another great example of, uh... So Claude Code also has, uh, this ability where it asks questions, it clarifies things.

**[12:52](https://www.youtube.com/watch?v=kTnfJszFxCg&t=772s)** Um, this is to kind of like, uh, both keep the human in the loop, but also make sure that it yields better results. And then again, with code, maybe you're not making a commit every time you change things, but it's, it's on a separate branch.

**[13:02](https://www.youtube.com/watch?v=kTnfJszFxCg&t=782s)** You open a PR, you're not pushing kind of like directly to master. And so I think these are, these are examples of things in the general industry that kind of like follow some of, of, of these patterns.

**[13:14](https://www.youtube.com/watch?v=kTnfJszFxCg&t=794s)** So okay, so we've figured out a few levers that we can kind of like pull to, to kind of like try to make our agents more interesting to, to be deployed in, in the enterprise.

**[13:23](https://www.youtube.com/watch?v=kTnfJszFxCg&t=803s)** What next? What next is kind of like, how, how do we scale that? So if, if this kind of like has, has kind of like positive value, then what we really wanna do is just multiply this a bunch and scale it up a bunch.

**[13:34](https://www.youtube.com/watch?v=kTnfJszFxCg&t=814s)** And I think this speaks to the, the concept of kind of like ambient agents, um, which is, uh, when we think about agents working in, uh, you know, in this futuristic view, agents working in an enterprise doing things in the background.

**[13:48](https://www.youtube.com/watch?v=kTnfJszFxCg&t=828s)** They're doing things in the background. They're not being kicked off by humans, kind of like still in the loop. They're being triggered by, by, by, by different events. Um, and, and I think the reason that this is so powerful is that it scales up this positive expected value thing even more, um, than, than we can.

**[14:04](https://www.youtube.com/watch?v=kTnfJszFxCg&t=844s)** Like, I can only really have one-- maybe I can have two chat boxes open at the same time, but now there can be, there can be, you know, hundreds of these running in the background.

**[14:12](https://www.youtube.com/watch?v=kTnfJszFxCg&t=852s)** And so when we think about the difference between chat agents, which I would argue we've, we've mostly seen, and ambient agents, one, one big difference is ambient agents are triggered by events.

**[14:21](https://www.youtube.com/watch?v=kTnfJszFxCg&t=861s)** That lets us scale ourselves. Instead of a one-to-one, it's now a one-to-many conversation that we can be happening. Um, and, and, and so the concurrencies of these agents that can be running goes from one to, to unlimited.

**[14:32](https://www.youtube.com/watch?v=kTnfJszFxCg&t=872s)** Um, the latency requirements also change. So when chat, you have this kind of like UX expectation that it responds really, really quickly. And that's not the case with, with ambient agents 'cause they're triggered without you even knowing.

**[14:44](https://www.youtube.com/watch?v=kTnfJszFxCg&t=884s)** So like how, uh, how do you, how do you know? How do you even care how long it's running? And so you can-- Th- what does this let you do?

**[14:49](https://www.youtube.com/watch?v=kTnfJszFxCg&t=889s)** Why does this matter? This lets you do more complex operations. So you can do more things. So you can start to bui- build up kind of like a bigger body of work.

**[14:57](https://www.youtube.com/watch?v=kTnfJszFxCg&t=897s)** You can go from kind of like changing one line of code to changing a whole file or making a new kind of like repo or, or any of that.

**[15:02](https://www.youtube.com/watch?v=kTnfJszFxCg&t=902s)** And so instead of this agent just responding directly or calling like a single tool call, which usually happens in these chat applications because of the latency requirements, it can now do these more complex things, and so the value can start kind of like increasing in terms of what you're doing.

**[15:16](https://www.youtube.com/watch?v=kTnfJszFxCg&t=916s)** And then the, the, the other thing that I wanna emphasize is that there, there's still kind of like a UX for interacting with these agents. Um, so ambient does not mean fully autonomous, and this is really, really important because autonomous-- when people hear autonomous, they think the, the cost of this thing doing something bad is, is, is,

**[15:33](https://www.youtube.com/watch?v=kTnfJszFxCg&t=933s)** is really high because I'm not gonna be able to, to oversee it. I don't know what's going on. How do I-- It could go out there and like run wild.

**[15:40](https://www.youtube.com/watch?v=kTnfJszFxCg&t=940s)** And so ambient does not mean fully autonomous. And so there are a lot of different kind of like human in the loop interaction patterns that you can bring into these kind of like background, these ambient agents.

**[15:50](https://www.youtube.com/watch?v=kTnfJszFxCg&t=950s)** Um, there can be like an approve, reject pattern where for certain tools you wanna explicitly say, "Yes, it's okay to call this tool." You might wanna edit the tool that it's calling.

**[15:59](https://www.youtube.com/watch?v=kTnfJszFxCg&t=959s)** So if it messes up a tool call, you can actually just correct it in the UI. You might wanna give it the ability to kind of like ask questions so that you can answer them.

**[16:06](https://www.youtube.com/watch?v=kTnfJszFxCg&t=966s)** You can provide more info if it gets stuck kind of like halfway through. And then time travel is something that we call, uh, human on the loop as well.

**[16:13](https://www.youtube.com/watch?v=kTnfJszFxCg&t=973s)** So this is after the agent's run. If it messed up on step like ten out of a hundred, you can reverse back to step ten and say, "Hey, no, like resume from here, but do this other thing like slightly differently."

**[16:24](https://www.youtube.com/watch?v=kTnfJszFxCg&t=984s)** And so it's-- so human in the loop we think is, is super, super important. The, the other thing that I wanna call out just briefly is I, I think there's this, there's this, uh, intermediary state where, where we're starting to be right now.

**[16:35](https://www.youtube.com/watch?v=kTnfJszFxCg&t=995s)** I-- like I wouldn't call deep research or, uh, or Claude Code or any of these coding agents ambient agents because they're still triggered by a human. And-- but I think these are good examples of kind of like sync to async agents.

**[16:47](https://www.youtube.com/watch?v=kTnfJszFxCg&t=1007s)** Um, and so, so Factory, uh, is a coding agent. They, they use the term kind of like async coding agents, and I, I really like that. Um, but, but I think this, this kind of like sync to async agents is a natural progression if you think about it.

**[16:59](https://www.youtube.com/watch?v=kTnfJszFxCg&t=1019s)** Like right now to start, or you know, a, a year ago, everything was a sync agent. We were chatting with it. It was very much in the moment. The future is probably these autonomous agents working in the background and still pinging us when they need help.

**[17:09](https://www.youtube.com/watch?v=kTnfJszFxCg&t=1029s)** But there's this intermediate state where, where the human kicks it off, uses that kind of like human in the loop at the start to calibrate on what you want it to do.

**[17:16](https://www.youtube.com/watch?v=kTnfJszFxCg&t=1036s)** And so I, I think that, that ch- table I showed of like chat and, and ambient is actually probably missing a column in the middle that's like these sync to async agents.

**[17:25](https://www.youtube.com/watch?v=kTnfJszFxCg&t=1045s)** Um, anyways, an, uh, an example of some of the UXs that we think can be interesting for these ambient agents are, are basically what we call Agent Inbox, which is where you surface all the actions that the agent wants to take that need your approval, and then you can go in and, and approve, reject, leave feedback, things

**[17:38](https://www.youtube.com/watch?v=kTnfJszFxCg&t=1058s)** like that. Just kind of tie this together and make, uh, it, it really concrete what I mean by ambient agents. Uh, email I think is a really natural place for ambient agents.

**[17:47](https://www.youtube.com/watch?v=kTnfJszFxCg&t=1067s)** These, these agents can listen to incoming emails. Those are events. They can run on however a- many emails come in, so that's, you know, uh, in theory, unlimited. Um- But you still probably want an, an agent, uh, or you still probably want the human, the user to approve any emails that go out or any calendar events that

**[18:03](https://www.youtube.com/watch?v=kTnfJszFxCg&t=1083s)** get sent, um, depending on your level of comfort. And so, uh, this is a concrete thing. Um, uh, I actually built one, uh, that I have myself. Uh, we've used it to kind of like test out a lot of these things.

**[18:14](https://www.youtube.com/watch?v=kTnfJszFxCg&t=1094s)** Um, if people wanna try it out, the, there is a QR code that you can scan and get the GitHub repo. It's all open source. Um, and, and I think this is, uh, uh, it's not the only example of ambient agents, um, but it's one that w- that I've built myself and so we, we talk about, a

**[18:27](https://www.youtube.com/watch?v=kTnfJszFxCg&t=1107s)** lot about internally. Um, that's all I have. Uh, I'm not sure if there's time for questions or not. One or two questions if, if people have them. Um, yeah.

**[18:46](https://www.youtube.com/watch?v=kTnfJszFxCg&t=1126s)** So my question is, uh, although everybody's talking about agents, uh, but only code generating agents are the one who are getting funding. Is it because, uh, you can measure what you have done and you can reverse what you have done, but for all other agents you can do lot of stuff, but you cannot measure what you have

**[19:03](https://www.youtube.com/watch?v=kTnfJszFxCg&t=1143s)** done, you cannot reverse what you have done?

**[19:06](https://www.youtube.com/watch?v=kTnfJszFxCg&t=1146s)** Yeah. I, I, I think those are ... Yeah, I think there's a variety of reasons. I think those two measure and, and ... Well, okay, so the measure thing I think probably more so.

**[19:15](https://www.youtube.com/watch?v=kTnfJszFxCg&t=1155s)** Like, you can ... Uh, a lot of the large model labs train on a lot of coding data because you can test whether it's correct or not. You can run it, see if it compiles.

**[19:22](https://www.youtube.com/watch?v=kTnfJszFxCg&t=1162s)** Same with math data. Math is ve- it's verifiable, right? So math and code are two examples of verifiable domains. Essay writing's less verifiable. What does it mean for an essay to be correct?

**[19:31](https://www.youtube.com/watch?v=kTnfJszFxCg&t=1171s)** That's far more ambiguous. And so because of these verifiable things, uh, you're able to bootstrap a lot of training data, and so there's a lot of training data in the models already about code, and so the models are better at that.

**[19:41](https://www.youtube.com/watch?v=kTnfJszFxCg&t=1181s)** That makes the agents that use those models better at that. Then the second part, uh, I, I do think code lends itself naturally to kind of like this commit and this draft and this preview thing.

**[19:51](https://www.youtube.com/watch?v=kTnfJszFxCg&t=1191s)** I think that's more generalizable. So like legal is a great example. Legal you can, you can have first drafts of things. That's very common. Same with essay writing. I think the concept of like a first draft is actually a really good UX to aim for.

**[20:03](https://www.youtube.com/watch?v=kTnfJszFxCg&t=1203s)** It lets you do far more. It also puts the human in the loop, and so you kind of get, it, you get this dual kind of like ... Like, if you put the human in the loop at every step, like that doesn't provide any value.

**[20:12](https://www.youtube.com/watch?v=kTnfJszFxCg&t=1212s)** Like, each step is so small. So the key is like h- finding these UX patterns where the agent does a ton of work, but the human's still in the loop at key points.

**[20:20](https://www.youtube.com/watch?v=kTnfJszFxCg&t=1220s)** It's first drafts I think are a great kind of like mental model for that. And so anything where there's like first drafts, legal, writing, code, I think, I think that's a little bit more generalizable.

**[20:31](https://www.youtube.com/watch?v=kTnfJszFxCg&t=1231s)** The i- i- the verifiable stuff, that's a little bit tougher. Um, uh, but yeah.

**[20:39](https://www.youtube.com/watch?v=kTnfJszFxCg&t=1239s)** Um, yeah. Oh, no, we're good? I'll talk to you afterwards. Cool. [laughs] Yeah, more than happy to chat after. Thank you all. [clapping] [outro music]
