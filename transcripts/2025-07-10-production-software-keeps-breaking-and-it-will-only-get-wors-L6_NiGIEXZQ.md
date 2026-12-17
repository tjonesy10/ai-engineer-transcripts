---
title: "Production software keeps breaking and it will only get worse — Anish Agarwal, Traversal.ai"
video_id: "L6_NiGIEXZQ"
url: "https://www.youtube.com/watch?v=L6_NiGIEXZQ"
upload_date: "2025-07-10"
date_precision: "exact"
duration: "18:13"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3946
---

# Production software keeps breaking and it will only get worse — Anish Agarwal, Traversal.ai

[Watch on YouTube](https://www.youtube.com/watch?v=L6_NiGIEXZQ) · uploaded 2025-07-10 · 18:13 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/L6_NiGIEXZQ-production-software-keeps-breaking-it-will-only))

## Transcript

**[00:00](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=0s)** [upbeat music]

**[00:15](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=15s)** Um, hi everyone. Thank you for, uh, coming to our talk. Uh, so he was kind enough to already introduce us. Um, so I'm the CEO. Matthew was the first person who joined us.

**[00:24](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=24s)** Uh, if you have any difficult questions, please direct it towards Matt. [laughing]

**[00:28](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=28s)** Um, if I think about the three major categories of, of software engineering, at least as we see it, there's three things that show up to me. There's system design, where you think about, you know, how do you actually architect a system.

**[00:38](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=38s)** A lot of the, the talks we saw in this, uh, track have been about that in some sense, at a high level. Second is actually developing software, right? Putting in the business logic of your particular company and, and all of the DevOps that comes with it.

**[00:50](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=50s)** And then when you, when your software actually hits production, invariably it's gonna break, and then troubleshooting of these production incidents, right? At the heart of it, those are the three things interspersed with each other as you think about developing production-grade software.

**[01:03](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=63s)** Now, what, what's been happening with the magic of, um, AI software engineering tools like Cursor or Windsurf or GitHub Copilot, and there's many more others, the, the part around development is getting narrowed, right?

**[01:13](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=73s)** That's the part we're relying on all these dis- different systems to do it for us, and increasingly so, right? So over the next year, I'd say more and more of what we see, uh, is gonna make the development part of it really seamless.

**[01:23](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=83s)** Right? The question is, what happens to the other two parts of this entire s- software engineering workflow? The first one being system design, and the other one being troubleshooting.

**[01:32](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=92s)** Right. Now, what is the promise that is, um, as we think about what software engineering could look like, is that we'll get to focus on just the most high impact and creative work that happens in engineering, which is system design, right?

**[01:43](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=103s)** So we are hoping that AI will write our code for us and also troubleshoot all the production incidents, so we just get to focus on the fun stuff, which is the creative work of how do we put all these different pieces together.

**[01:52](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=112s)** That's the hope. Um, I actually think that to make that happen, there's something missing, right? Which is our-- the, the problem of troubleshooting. How do you automate that part of it?

**[02:01](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=121s)** And I think if we just continue in the way we're going, it's actually gonna look the opposite. Is that most of our time, I think, is gonna be spent doing on-call for the maj- vast majority of us.

**[02:09](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=129s)** And why is that? I think troubleshooting is gonna get more and more complex as we go along. Uh, first is that as we write-- as these software engineering, AI software engineering systems write more and more of our code, humans are gonna have less context about what happened.

**[02:22](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=142s)** They don't understand the inner workings of, of the code. They don't have all the context in their minds, right? Second, we're gonna push these systems to the limit, so we're gonna write more and more complex systems, just like the things we saw in the previous talks, right?

**[02:32](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=152s)** So the system's gonna get more complex, and we're gonna have less understanding of it. And as a result, troubleshooting is gonna get really, really painful and complex. And I think that's where we're gonna spend most of our time in this world, which is just QA and on-call, right?

**[02:43](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=163s)** And that'll be kind of a sad existence for ourselves if that's what happens. Right? So this, I think, is the grim reality if we don't do something about it.

**[02:51](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=171s)** So now, if you think about the workflow of troubleshooting, what does it look like? In my head, you'll have all of these different wonderful companies like Grafana, Datadog, Splunk, Elastic, uh, Sentry, whatever it might be.

**[03:05](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=185s)** And what they do essentially is they help process data and help you visualize it, right? And so if anyone who's been on a Datadog dashboard or whatever it might be, you have these beautiful dashboards, thousands of them, to give you some cut as to what is the health of your system.

**[03:18](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=198s)** Now, something will break invariably in production. Then what happens next? The next step, as I see it, is what I call dashboard dumpster diving, right? You'll go through all these different thousands of dashboards to try to find the one that explains what happened, and you'll try to have many different people doing it in parallel.

**[03:31](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=211s)** At some point, you might come up with some sort of promising lead, being like, "Okay, maybe that was it. That's the dashboard that kinda explains what happened," or, "That's the log that kinda explains what happened."

**[03:39](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=219s)** Then you wanna connect it to some sort of change you made in your system, right? As we think about root cause analysis, it's typically you're trying to connect it to some particular change in the system, whether it's a pull request or a change of your configuration files, whatever it might be, right?

**[03:51](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=231s)** And that's where you start, say, that's the second stage of your troubleshooting, which you stare aggressively at your code base till something, you know, some sort of, uh, inspiration hits you.

**[04:00](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=240s)** And then most of the time it doesn't hit you, and then you kind of bring more teams into the mix because you know it's maybe not your issue, and suddenly you have thirty, forty, fifty, a hundred people in a Slack incident channel trying to figure out what happened.

**[04:12](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=252s)** And this loop keeps going on and on and on. Right? So the status quo of what incident, production incident debugging looks like clearly is, is not optimal, and I think it's only gonna get worse based for all the reasons I talked about earlier.

**[04:23](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=263s)** Okay. And obviously this problem has been around since software has been written, and it's not like we're the first people to think about thinking of this issue, right? The problem is that the existing approaches we've taken to troubleshooting or using machine learning and AI towards it have not worked, and I don't believe will work for really fundamental

**[04:39](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=279s)** reasons. Right? So the first one is what we call AIOps, broadly speaking, which is we're using traditional machine learning and statistical anomaly detection type techniques to help figure out what happened, right?

**[04:50](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=290s)** The problem is, if any of you have actually tried these techniques in production systems, it leads to too many false positives. Your system is too complex, it's too dynamic.

**[04:57](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=297s)** And if you just try to come up with some sort of numerical representation of your data, it's gonna be not representative enough. And what you'll see is that you'll have thousands of alerts happening.

**[05:06](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=306s)** Maybe one of them is useful, but you just don't know which one. Right? So typically it leads to more signal... Sorry, more noise than signal, is what AIOps has led to, sadly.

**[05:13](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=313s)** Okay, now we have this new world of LLMs. Okay, so one option is, okay, let me... I'm sure many people here have taken a log and put it in ChatGPT and said, "Explain to me what happened.

**[05:22](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=322s)** What, what's going on in this log?" Right? That's something I think all of us have done. Now, that's okay if you know which log you wanna look at. But if I'm actually dealing with production-grade systems, you're gonna have petabytes of data.

**[05:32](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=332s)** You might have a trillion logs. Which one do I look at? You can't take all of these different logs, the trillion logs, and put it into context. Right? Even if you have infinite context, it doesn't matter.

**[05:42](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=342s)** The size of these systems are so large that forget about context window, it doesn't even fit into memory. It doesn't even fit into a cluster. That's why you have such difficult retention policies for data, right?

**[05:50](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=350s)** For logs and metrics. And second, the problem with these LLMs are, is that they don't have a very good understanding of the numerical representation of the data. So they have a good semantic understanding, they don't have a good numerical re- representation, and also the context isn't big enough.

**[06:02](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=362s)** Okay, now the third thing we might think about is let's build an agent, right? Like, let's build a ReAct-style agent. The problem with that is that if you think about these ReAct-style agents, what they're gonna do is they're gonna assume you have some access to some sort of runbook, some sort of meta workflow that it can rely

**[06:17](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=377s)** on to help you make the decision of what next tool to call. The problem is any runbook you actually put into place is deprecated the second you create it.

**[06:24](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=384s)** I don't know how many of you have used runbooks, but typically what we've found in my experience and the team's experience is that they're typically deprecated by the time they're built, right?

**[06:32](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=392s)** And so that workflow that the agent is gonna go through is not gonna be, um, is, is, is just not gonna be optimal. And also, if you try to make it do a much more broad search of your system, if you give it these simple tools, it's gonna be take too long, right?

**[06:46](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=406s)** If you just put it in a, into like a loop, tool, tool calling loop, it might take days to run if, if it doesn't time out, right? And typically, if you're trying to solve an incident, you need to solve it in two to five minutes for it to be really useful, right?

**[06:57](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=417s)** So every minute counts when things are down. So as a result, none of these three things, if you do them just by themselves, is enough to really dou- troubleshoot.

**[07:04](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=424s)** There's fundamental issues in all of them that I think need to be solved by thinking about them in a more collective way. And that's really what we're trying to do at Traver- Traversal, right?

**[07:12](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=432s)** Well, what you need to do with Traversal is, what we're trying to do with Traversal is really good out-of-sample autonomous troubleshooting, which is that if you have a new incident, we've never seen it before, can you troubleshoot it from first principles debugging?

**[07:23](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=443s)** And to do so, I think we need to combine a few different ideas, the first one being statistical, s- the second one being semantics, and then the third one being a novel agentic control flow.

**[07:33](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=453s)** And with statistics, what I mean is, is causal machine learning, so that's where a lot of our research came. So the idea of causal machine learning is this idea of being correlation isn't causation.

**[07:41](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=461s)** So how do you get these AI systems to pick up cause and effect relationships from data programmatically? That's what we spend a lot of time thinking about. And obviously, that problem shows up a lot in production incidents because typically, when something breaks, a lot of things break around them, right?

**[07:52](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=472s)** So there's a lot of correlated failures which are not the root cause. And so thinking about it programmatically is what the study of causal machine learning is. The second being semantics, right, which is actually trying to push the limits of what these reasoning models can give you, uh, to help you understand the semantic, rich semantic context that

**[08:06](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=486s)** exists in, in log fields, in the metadata source of the metric, and so on and so forth, right? Or in code itself, right? And so by combining causal machine learning, which is the best of what statistics gives you, and reasoning models, which is the best of what semantics gives you, you now have at least the tools, the

**[08:21](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=501s)** basic tools to put into place so that you can actually deal with this issue. Now we have to figure out how do you actually make this work in an agentic system?

**[08:28](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=508s)** And what we found is this idea of swarms of agent, where you have these thousands of parallel agentic tool calls happening, giving you this kind of exhaustive search through all of your telemetry in some sort of efficient way.

**[08:37](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=517s)** That's what brings it together and helps you actually deal with this issue, right? So just to repeat, it's statistics, which is causal machine learning, semantics, which is these reasoning models, and this novel agentic control flow, which we call the swarms of agent.

**[08:50](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=530s)** All of this put together in the right elegant way is what actually helps you autonomously troubleshoot, right? A lot of the work we, we rely on is based on our years of researche- years of experience as researchers.

**[09:00](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=540s)** We've written a number of papers on these various different fields, and also relying on a lot of the research that has happened, uh, in general in the field over the last couple of years that we're relying on to actually make this into a reality.

**[09:12](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=552s)** Um, and so if you think about the, the troubleshooting workflow we talked about earlier and all the pains of it, each of the different things can help remove or alleviate some of those pains.

**[09:20](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=560s)** So the idea of finding the promising lead from your sea of information, that's where this agent swarm and causal machine learning put together really help. And then from the promising lead, connecting it to a specific change in your system, whether it's a pull request or change log, that's where a lot of the work that's happening in code

**[09:34](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=574s)** agents and also vector search, we're relying on it. Uh, as this get better, we get better, right? And as a result, because you're building this context in real time and agents are doing it, they're pulling the right team at the, with the right context at the right time.

**[09:45](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=585s)** And so don't-- people don't get pulled into an incident and being like, "I don't really know why I'm being pulled in here," which I'm sure many of you have been experienced in your time as engineers.

**[09:53](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=593s)** Um, and so now I'm gonna hand it over to Matt to actually talk through a real-life, uh, case study, uh, that we have done with one of our customers.

**[10:02](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=602s)** Hi, everybody. Uh, I'm Matt, as Anish said. Thank you. Uh, no, I, I don't own any of their outfits. Um,

**[10:09](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=609s)** so I'm gonna tell you a little bit about how I got involved with Traversal, and I'm gonna show you how we are helping out some of our customers. So, uh, in my career, I spent most of my time in high-frequency trading.

**[10:20](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=620s)** Uh, what I wanted to spend my time doing there was, uh, you know, focusing and writing beautiful code. What I ended up doing much more often than not was debugging production incidents.

**[10:30](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=630s)** So I got sick of this, as you might understand, and, uh, very happily quit. Sometime later, I, I found myself in a class on causal AI. Uh, the guy teaching the class seemed pretty smart.

**[10:44](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=644s)** It, uh... Looking back then, it may have just been the fact that he was much better dressed than your average computer science professor, and he had a, you know, a fancy accent.

**[10:50](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=650s)** Um, but he, he mentioned in class one day, sort of an offhand comment it seemed, that, "Oh, you might be able to use causal AI to automate incident remediation workflows."

**[11:02](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=662s)** And I'm sitting in the back, back of the class, and my head explodes, like this sounds like an amazing idea. And so I casually come up to him at the end of class and say, "You know, maybe we might wanna do a research project on this."

**[11:12](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=672s)** And, uh, little did I know that at the time he had actually started a company to solve this problem. So he in- invited me to join him on that journey, and, uh, very grateful for that.

**[11:21](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=681s)** And so fast-forward a year though, and we have, uh, we built something that we're quite proud of, and I'll, I'll show you how it works.

**[11:30](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=690s)** Uh, but to begin, uh, I'm gonna be talking about a client of ours, DigitalOcean. DigitalOcean is a cloud provider. They serve hundreds of thousands of customers every day. And I'm gonna tell you about what, uh, the life of an on-call engineer was like prior to Traversal.

**[11:47](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=707s)** So imagine you're in the middle of a productive workday. You're focused in, you're writing code, um, and then you get hit with a message, uh, describing something that's broken horribly.

**[11:58](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=718s)** It's, it's causing issues for customers. It might say something like, "Powered. Uh, some potential compromise of some host assigned to, you know, a bad application." And my apologies in advance here, this is not a demo per se.

**[12:10](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=730s)** This is us telling you in the real world how, uh, we are, we are solving issues for our customers, so apologies for the redactions that you're seeing here.

**[12:20](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=740s)** So you get this context, and then you get thrown into an incident Slack channel. And in this Slack channel, you and 40, 50, 60 other engineers begin frantically searching to find what's the cause of the customer issue, right?

**[12:32](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=752s)** But you're not looking through some documents. You're not looking through a database table. You're looking through hundreds of millions of metrics, which are viewable on thousands of dashboards. And beyond this, you also have tens of billions of logs that you might wanna find, and these are coming from thousands of services.

**[12:52](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=772s)** And what's the thing you're looking for here? You're looking for a, something that's comparatively microscopic. So this might be a single log that describes the thing that went wrong, the root cause of the incident.

**[13:03](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=783s)** And you know, if you're lucky, after a few hours of everybody frantically searching, the incident gets resolved and, you know, everybody can go back to work. That is, until the next production incident comes and the cycle repeats itself.

**[13:16](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=796s)** So this is a very familiar situation to me. Uh, unfortunately, it may be a very similar situation to all of you. Uh, but things have changed for DigitalOcean. So

**[13:30](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=810s)** what Traversal's been able to do for DigitalOcean is make their mission-critical infrastructure far more resilient. So you'll see here that, uh, mean time to resolution, uh, MTTR, has reduced pretty dramatically for DigitalOcean.

**[13:42](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=822s)** We've measured that's about 40% reduction in the amount of time that it takes to find and resolve production incidents. And all of these minutes mean a lot of pain for a engineer that's, that's now been removed, and also thousands of dollars for each minute.

**[13:57](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=837s)** So now I'll be able to show you how this works.

**[14:02](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=842s)** So in the world post-Traversal, rather than this frantic search going on all the time, when an incident kicks off, the Traversal AI, the ambient Traversal AI, begins its investigation.

**[14:14](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=854s)** And the thing that it begins its investigation with is the same little bit of context that engineers get when the incident starts. And given this small amount of context, Traversal AI orchestrates a swarm of expert AI SREs to sift through petabytes of observability data all in parallel.

**[14:34](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=874s)** And so what was done previously manually is done exhaustively and automatically.

**[14:40](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=880s)** And then after about five minutes, Traversal comes back to the users right where they are in the incident Slack channel and tells them what happened. So here you can see that, uh, Traversal identified an issue.

**[14:51](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=891s)** There was a deployment that introduced changes, a cascade of issues throughout the entire system. And when engineers see this, they can roll it back, they can move on and, and get back to their good work.

**[15:02](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=902s)** And you'll note here that, uh, Traversal, the engineers at DigitalOcean noted that this was, this was the thing that solved the issue. This was the correct finding. And this is happening all the time.

**[15:11](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=911s)** Engineers that want to dive in further can look in the Traversal UI where you have a wealth of information that Traversal unearths, uh, describing what happened with the incident.

**[15:19](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=919s)** It cites relevant observability data just like any good engineer would. It gives you confidence levels for the potential root cause candidates. It explains its reasoning. And if you wanna dive in even further, Traversal allows you to interact with an, uh, AI-generated impact map, and you can even ask follow-up questions to Traversal to describe, to ask questions like,

**[15:39](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=939s)** "How does this incident impact the part of the stack that I care the most about?" And this entire experience is exactly the kind of thing that I was dying for in my previous roles, and I'm so excited to share that it's now a reality.

**[15:52](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=952s)** So thank you. Uh, so but this is not just happening for DigitalOcean. We're working across a very hetergen- heterogeneous group of, uh, enterprise environments. Uh, so you'll see here, the thing that I want you to focus on here is that we're talking to basically every observ- observ- observability tool out there, and we're talking to them on a

**[16:11](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=971s)** massive scale. We're talking trillions of logs. So yes, it's an AI agents problem, and I, I like thinking about the AI agents problem, but in reality, this is just as much an AI infrastructure problem.

**[16:24](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=984s)** Furthermore, the pr- pr- problem that we're solving here is one where we have a massive set of data and we're looking for this small piece of information that's telling you everything that you need to know.

**[16:34](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=994s)** This is sort of a needle in the haystack problem. And we're focused right now on observability, but there are plenty of other domains where there are simpo- similar principles that can be applied.

**[16:43](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=1003s)** In my experience that when you're doing network observability, you're working on cybersecurity, you find similar patterns here that I hope that you all in your r- respective domains can take from this that these strategies of exhaustive search and swarms of agents can be applied in this, in, in these domains as well.

**[17:03](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=1023s)** Uh, not only is this an amazing problem to work on, frankly, we've assembled an amazing group of people to do it. Uh, we've got AI researchers from the top AI labs in the world that, that are pushing the limits of what AI, what AI can do.

**[17:13](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=1033s)** We have people from top dev tools companies who know what it takes to build a tool that developers love to use. We have fantastic AI product engineers who know, who know how to make delightful AI products.

**[17:24](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=1044s)** And of course, we've got high-frequency quant finance traders who can deal with pain and know what the pain of production downtime actually means.

**[17:32](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=1052s)** But I think what's, uh, most special about the Traversal team is not necessarily the skills that the, that we bring to the table, but, you know, it's, it's really unusual, it's really rare to be able to find a group of people that aren't really all out there for themselves, that everybody's working for the betterment of each other.

**[17:46](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=1066s)** And we have a lot of fun coming into work, and everybody loves showing up to the office, and this is what makes Traversal, in my opinion, an amazing place to work.

**[17:54](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=1074s)** And so if the team or the problem sounds interesting to you, please, uh, scan the QR code, look at one of these websites, and, uh, help us try to create this picture of me that we have right here for all, all the engineers in the world.

**[18:05](https://www.youtube.com/watch?v=L6_NiGIEXZQ&t=1085s)** Thank you very much. [upbeat music]
