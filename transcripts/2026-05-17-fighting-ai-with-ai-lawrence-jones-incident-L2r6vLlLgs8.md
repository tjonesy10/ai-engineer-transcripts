---
title: "Fighting AI with AI — Lawrence Jones, Incident"
video_id: "L2r6vLlLgs8"
url: "https://www.youtube.com/watch?v=L2r6vLlLgs8"
upload_date: "2026-05-17"
date_precision: "exact"
duration: "17:29"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4019
---

# Fighting AI with AI — Lawrence Jones, Incident

[Watch on YouTube](https://www.youtube.com/watch?v=L2r6vLlLgs8) · uploaded 2026-05-17 · 17:29 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/L2r6vLlLgs8-lawrence-jones-fighting-ai-ai))

## Transcript

**[00:00](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=0s)** [upbeat music] Um, hi everyone.

**[00:17](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=17s)** Uh, so I'm here to talk today about how we use AI to manage the complexity of the AI products that we build, um, at Incident.io. Uh, and to share with you some of kind of the tips and tricks and the internal tools that we use when we're building, um, our AI SRE product.

**[00:32](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=32s)** Uh, but first, I guess, like, who am I? Um, so I'm Lawrence. Uh, I'm a founding engineer at a company called Incident.io. Uh, so we build, if you haven't heard of us, uh, we build an incident response management platform.

**[00:44](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=44s)** So we're used by companies like Netflix, Etsy, Skyscanner, and actually probably a few of you in the room. Um, we page you when things go wrong, and we help you run your incident.

**[00:53](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=53s)** And as you're running your incident, we help you communicate with your customers. Um, but, like, you might be thinking, like, where does AI actually come into this? Um, and actually, the, like, we don't just want to help people respond to these incidents.

**[01:06](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=66s)** Um, our goal is actually to fully automate kind of production investigations. So whether or not it's a big incident or if you just have some ticket and you wanted to look into production, uh, we want to be the place that you turn to ask us questions about actually what's, what's going on.

**[01:20](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=80s)** Um, now it turns out we've been building this for about a year and a half, two years now. Um, and that's actually, like, a really big ask. And the systems that we've had to build to try and support this have been really quite complicated, um, and have been kind of on the edge of what you can do,

**[01:32](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=92s)** uh, with all of the AI technology that's out there. Um, and they often pose a challenge for humans to debug them. Uh, they are now complicated enough that you can't, as a human, really tractably dig into how these things are performing.

**[01:43](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=103s)** Uh, you need assistance to help you. Um, so for example, this is, uh, kind of, uh, one of the investigations that we would actually produce for you, uh, when you have an incident.

**[01:52](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=112s)** Uh, we will end up running, uh, right at the start of the incident, this investigation, which will go through hundreds of telemetry queries. It's gonna look at your logs, your metrics, your traces, any historical incident data that we have.

**[02:03](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=123s)** Um, and it's gonna try and cross-reference this with your code base and go, "Hey, like, I'm pretty sure that the problem is this, and you should probably do this to fix it."

**[02:10](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=130s)** But I wanna pause here and go, like, how would you... if you were building this system, how would you actually figure out how to tell me if this was a good or a bad report?

**[02:17](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=137s)** How do you know if it's right? How do you know if it's wrong? Um, and there's a load of things that you might do. Uh, you might jump into the incident, and you look at everything that happened.

**[02:24](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=144s)** You might look at a postmortem if there was one that was written. Um, but all of this might actually take you a really long time to do. In fact, it normally takes you, like, an hour or so to get a real full understanding of this incident.

**[02:36](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=156s)** Uh, and it's only at that point that you could then look at this investigation and go, "I think it's right," or, "It gave me the information that was really, really useful."

**[02:42](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=162s)** Um, and as I said, behind this investigation is, like, hundreds if not thousands of prompts. So how on earth do we scalably understand how this system is performing, especially across all of our customer accounts when they all have very different things going on?

**[02:55](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=175s)** Um, you end up with a lot of stuff and a lot of AI, and you've got to use AI to try and actually tractably get a handle on this.

**[03:01](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=181s)** Um, so I actually did a talk, uh, a year ago, um, at LDX about becoming AI engineers, uh, where I went through some of the core constructs that hopefully, like a lot of you in the room, given that we're an AI engineering cons-- uh, conference, are familiar with.

**[03:15](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=195s)** So things like prompts, evals, scorecards, traces, datasets, backtests. Um, this talk is going to be about if you assume that you have these constructs put together and you're building these complicated AI systems, um, how can you use AI with the internal tools that you use to understand them to get a better handle of how your system is

**[03:32](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=212s)** performing? So yeah, um, in this talk, I'm going to talk about how you can use AI to help you manage and curate your eval datasets and making it easier for you to work with them, uh, making it easier for coding agents to actually work with your eval tool.

**[03:45](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=225s)** Um, I'm gonna talk about, like, probably what was the biggest unlock for us when we were building these systems, which was starting to translate the UIs that we built to try and debug them, um, into downloadable file systems, which has actually helped us massively using tools like Claude Code and Codex, uh, to dig into how the system

**[04:01](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=241s)** is performing. Um, and then I'm gonna talk about how you can build kind of repeatable analysis pipelines using, uh, AI agents to run through them. Um, but first, evals.

**[04:11](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=251s)** So evals for me are AI unit tests. Uh, so each eval takes a prompt, and it goes, "Here is some input data." Uh, it runs the prompt, it gets the output, and then it has some grading criteria that says, "Does this eval pass?

**[04:23](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=263s)** Does it fail?" Um, and for us, evals live in YAML files right next door to, like, our Go, uh, prompts. Uh, so we do everything in Go at Incident.io, um, including all of the AI work that we do.

**[04:34](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=274s)** Um, and this is how we prove when we make a change to a prompt before we ever go and merge it, that the prompt is actually going to do the thing that we want it to do.

**[04:42](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=282s)** Um, so for us, this is what a prompt looks like. Um, this is kind of a contrived prompt. I would hope no one actually has this in production anywhere.

**[04:50](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=290s)** Um, it takes a message, and it tries translating it into pirate speak. So really simple, bit silly. Um, but what we do for evals is if this is the prompt, uh, we would then define on the left some grading criteria for this prompt where we'll go, there are two things that we care about.

**[05:06](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=306s)** We care that the result actually looks like pirate speak, and we are going to care that the meaning is preserved between the input and what we actually produce as an output.

**[05:15](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=315s)** Um, so this is actually what we're going to use to tell us if the eval passed or failed. Um, and then we have the evals up on the top right, which is just in a YAML file, where we go, here are three different test cases, and we'll run through them, and you can see the results of us

**[05:26](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=326s)** actually running this, uh, on the bottom right. So this works, and it works really quite well, but it does have some problems, and I'm assuming that several people in the room have kind of come across these themselves.

**[05:37](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=337s)** So first, um, like, evals are really, really fiddly. Setting up realistic test data for your evals if you want to actually understand how this stuff is running, um, is quite difficult to do.

**[05:46](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=346s)** Uh, and especially in our environment, our production evals are including almost an entire incident. So you can imagine a full incident report, and that's the only thing that can trigger the bad behavior.

**[05:55](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=355s)** This is kinda hard for you to end up pulling them down and putting them in your eval test suite. Um, they just become extremely unmaintainable very quickly. Uh, now quite early on, we created, like, this little button that we have that allows you to, like, steal an eval from production.

**[06:08](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=368s)** So if anything was going wrong inside of our, like, AI interactions, you could go in and you could just pull that down, put it in the code base, and you could run the eval against it.

**[06:16](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=376s)** Um, but the thing with this is, like, production evals aren't, like, great.

**[06:21](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=381s)** If you think about evals as kind of like a unit test, uh, for your prompts, you want a unit test suite to be reasonably understandable. Like an ideal unit test is very focused and just says, "I expect it to do this thing."

**[06:32](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=392s)** You don't wanna have like two megabytes of all the YAML associated with it. It's just really, really hard to work with. Um, and what we found was, as these YAML files for the evals were growing really, really large, uh, our coding agents weren't able to work with them.

**[06:45](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=405s)** So if you wanna do a quick like read and like modify the eval suite, you'd be putting that into the context, and you quickly hit your context limit. Uh, which is obviously a problem 'cause then you can't work with it effectively.

**[06:56](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=416s)** Um, so what we ended up doing was we ended up creating a small CLI tool that we call Eval Tool, um, that was designed to allow agents to leverage our eval suite files.

**[07:07](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=427s)** Um, so it's just a small CLI that can go, "What test cases do you have in here? I want to edit one, I want to replace one, I want to add one."

**[07:13](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=433s)** Um, and it was by doing this that we allowed agents to work effectively with our eval tooling, and that's why we were able to create this runbook to the right, which is actually a runbook that's designed for, um, a coding agent to use.

**[07:24](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=444s)** So either a runbook or a skill, it depends on how you want to package it. Um, but the cool thing about this is that now that agents can work with the evals, you can end up in a situation where you just ask your coding agent to go, "Hey, I've got a problem here.

**[07:36](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=456s)** Can you look at this prompt? I want it to do these things." And the coding agent's going to turn up, and it will create an eval case where it proves that the thing has failed, and then it will go modify the prompt so that the eval now passes.

**[07:47](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=467s)** Um, and then it will go through this runbook, and one of the most important stages for us is checking at the end that the change that you've made to the prompt hasn't ended up breaking any of the other evals that you had in your test suite.

**[07:57](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=477s)** Um, and we also have like a final pass that tries consolidating the prompt as well. 'Cause if you end up doing this repeatedly, you end up with a prompt that is massive and really, really difficult to maintain.

**[08:07](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=487s)** Uh, so you kinda want every time you make an adjustment to try and simplify as well. Um, so this has actually worked like really well for us. Um, and you can see here, uh, this is like me using it in Claude Code, where you can just point it at the eval and say, "Hey, have a look at

**[08:22](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=502s)** the prompt." This is a real prompt for us, which turns human queries into log queries for a Loki system. Um, and it ends up racing through and goes and adds a new eval.

**[08:30](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=510s)** It checks that it passes with a certain number of repeats. Um, and then it gets to the end, and it's like, "Yep, I think I've added it. Kind of the pass rate is acceptable.

**[08:38](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=518s)** You can go ahead and get going." Um, but the problem with this is, like this solves one problem. Um, and the problem that it solves is that if you know what the prompt is that you want to change, you can now change it fairly reliably, and that's very useful if you're working on these tools.

**[08:51](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=531s)** Um, but one of the biggest problems that you have [chuckles] now is that if you're building these systems, you'll know that they're not just one prompt anymore. Um, in fact, most of the production AI systems you will use on a daily basis are many, many, many prompts.

**[09:04](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=544s)** Um, and to illustrate this problem, I've taken our chatbot. So this is a chatbot that you interact with, um, inside of an incident. And what I've done is I've created a graph of all of the different prompts, tools, agents, and everything in the hierarchy, uh, that powers an interaction with our system.

**[09:20](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=560s)** Um, so you can actually see there's like 10 different agents there. There's 50... I, I don't even know. There's... It, it's actually bigger than this. I couldn't fit it on the screen.

**[09:27](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=567s)** Um, [laughs] it's, it's a lot of stuff. So even if you think that you know-- even if you've got a bad interaction that came in from a customer, um, you don't necessarily know which part of your system is actually the problem and which part to go change.

**[09:39](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=579s)** Um, so even if you have this eval red-green cycle, you're gonna struggle to know where to go to fix it. Um, and this gets even worse for a system like our investigations.

**[09:49](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=589s)** So if you think about trying to run through this process to debug what's going on in an incident, we have a ton of stuff that goes on, uh, inside that system, and you can see all the steps on the left.

**[09:58](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=598s)** Um, and each one of those steps unpacks into the trace that you have on the right. And like really, it's not about the details here. Um, it's more about each one of these green blocks actually expands into possibly hundreds of different prompts and hundreds of different tool calls.

**[10:11](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=611s)** And at any point, if you make a slight subtle error, you can't then easily trace through the system where the error originated, even if it ends up resulting in you having totally the wrong picture on what you think that the incident was and your RCA is totally wrong.

**[10:25](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=625s)** Um, so like we built these UIs so that we could help humans look at them, and they've been really good for humans to look at them. But I guess going back to what I was saying before, um, we just feasibly don't have enough time to do-- go through this stuff. [laughs]

**[10:38](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=638s)** So the problems that we had was we have all these UI tools, but agents can't properly use them. So how do we get to a place where like the agents can use the tools properly?

**[10:47](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=647s)** Um, and I think Anthropic stumbled on this with Claude Code, where, um, they found kind of when they released Claude Code that these agents are fantastic at using file systems and just going through this data using standard tools.

**[10:58](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=658s)** Um, so we kinda thought like, "Can we just download all of the UI that we have as a file system?" Um, and that's kinda what we've done. So now for each of our different AI systems, you're able to download all of the content as a file system, and we drop that into a sandbox Claude Code, uh, at

**[11:13](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=673s)** which point you can just point Claude Code at it and go, "Hey, I've got a problem here. It's behaved in the wrong way." It can see everything that went into all the prompts.

**[11:20](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=680s)** It understands the structure 'cause it's self-documenting. Um, and then it can tell you, because you have access to the code base as well, uh, exactly where you should actually be making the modification to try and change it.

**[11:30](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=690s)** And then you can lean on that red-green cycle from before to try and modify a prompt if you need to. Also, there's more stuff that you can put in this than you might think. [laughs]

**[11:39](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=699s)** There is really not much of a limit as to what you can put into ASCII. Um, so like traces like this can get translated exactly from how you would present them in the UI to a text file, which then the LLM can consume in a really nice way.

**[11:53](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=713s)** So yeah, uh, this is something that has turned the way that we debug our application into we hear that there's a bad experience. We end up downloading that interaction into a sandbox Claude Code.

**[12:02](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=722s)** Um, you sit there in the session, and you go, "Hey, like have a look at this. Tell me what you think has gone wrong. Like, like what is your interpretation of the problem?"

**[12:09](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=729s)** Um, and then you go, "I really want it to do this instead. Like, what part of the system would you change?" And then it will work its way through the hierarchy of all those tools and prompts that you just saw, and it will be able to tell you where you should be making the modification.

**[12:20](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=740s)** And then all from that session, because you have access to the code base, you can just go, "Hey, can I make that change?" And then you can prove it using the Eval runbook that I mentioned before.

**[12:29](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=749s)** So yeah, like we've implemented these file system packages for a load of different AI interactions for us now. Um, so it's really easy for us to just drop this in Claude Code and just get going.

**[12:37](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=757s)** Uh, but we now have another problem, right? 'Cause whilst you can do this on an individual basis, uh, we are running thousands of, of investigations across hundreds of our customer accounts.

**[12:47](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=767s)** Um, and we're doing that daily 'cause we need to know if this system is getting better or worse. So, um, what you can see here is, uh, we have what we call a backtest, which is essentially a batch of investigations that we run on a daily basis against our account and against a load of our customer accounts

**[13:02](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=782s)** as well. Um, and eventually you just get this rolled up number, which is like, oh, cool, eighty six percent accurate RCA on our account, which is, which is great, but like, this doesn't really tell you why the number went up, and it doesn't tell you why it went down.

**[13:14](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=794s)** And if you want to improve the system for someone, you're gonna struggle. Um, so what we've actually done is we've allowed ourselves to download, uh, kind of all of these investigations into a file system that we can then provide into an analysis pipeline that again, is lever- or is run using Claude Code, uh, that can end up

**[13:32](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=812s)** running a structured analysis, like with markdown playbooks that help you run it repeatedly and reliably each time. Um, so what that actually looks like is we created this runbook-- this repo called Scrapbook.

**[13:44](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=824s)** Um, and inside of Scrapbook, we have this like very structured flow that explains exactly how a coding agent should go through all of the information that we've gone and downloaded, how it should understand these investigations, and the process that it should go through to actually run them.

**[13:57](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=837s)** Um, now the key things that, like, I think are very important to these flows are you start and you actually parallelize out all of your agents. So you start maybe twenty five agents in parallel, and they can all individually build their analysis of an investigation.

**[14:11](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=851s)** Um, and then you go into the next stage of the pipeline where you do some cohort clustering, and you look at like meta points around, like, what are the same types of failure or how do we go wrong in different ways.

**[14:20](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=860s)** Um, and by clustering it together, you end up with actually like a really, really useful report that doesn't just tell you how this has gone wrong, but it tells you why is your AI system performing well or badly on this customer account, and actually like what should you do to try and fix it or improve the system.

**[14:34](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=874s)** Um, and like this is, this is like something that we've done several times over for several of our systems now, and I think it generalizes really well for anyone who's building this type of thing.

**[14:43](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=883s)** Um, so the points that make like a really good pipeline for this, um, you should leverage subagents to do that parallel per entity analysis. Um, you should store all of your analysis in files inside these downloads so that you have like incremental analysis built as you run through it, so that you can start and resume the analysis

**[14:59](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=899s)** if you ever need to. Um, and then you want to combine this analysis with the code base that is actually powering the system, so that if it finds a problem, it can look in the code base and go, "Hey, I think that this is the problem and this is the place."

**[15:12](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=912s)** And it can actually do some analysis to go, "I think that you should change it like this." Um, and then at the end, because you have this all loaded in your code session, you can just go fix it and ask the coding agent, Claude Code, Codex, whatever you use, to actually go make the change, and then you

**[15:25](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=925s)** can use that eval red-green process to actually confirm it works. Um, and then like, yeah, this is a PR that is created after you do something like that where because the backtest showed a couple of investigations that were going wrong and I knew exactly what w- the problem was, um, I could have a chat to it about

**[15:41](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=941s)** a feature that we might change in the system. Um, and then we can deploy that, and we can test it out in production and see how the thing goes.

**[15:48](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=948s)** Um, so yeah, that's it. Uh, so, um, the key thing from me is like these patterns do generalize. So for any of you in the room who are building kind of complicated AI systems, um, and you're finding it really hard to understand them or debug them or evolve them, um, you, you really need to be using AI

**[16:03](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=963s)** just as effectively in your internal tools to try and understand these systems and grow them, um, just as you are in the products that you're building yourself. Um, so yeah, make sure that you prioritize any of the debugging tools that you have so that they work really, really well with the coding agents that you're leveraging on a

**[16:18](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=978s)** day-to-day basis. Um, file systems are exceptionally good agent context. Like, we could have put an MCP on top of this or used like computer-use, uh, agents. Uh, it wouldn't have been half as effective as this ability to just download in bulk all of the information that you need so that the coding agent can grep through it

**[16:34](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=994s)** and find the details. Um, and then, yeah, anytime you are performing complex analysis, look at creating an AI runbook for it instead. Um, [laughs] it will save you literally days or maybe weeks of your life.

**[16:46](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=1006s)** Um, and then one final point from me, um, like we are hiring. Uh, [laughs] we're, we're in London. Um, we have just done a fairly big raise last year, and we're looking to expand the team so that we can build some of these systems.

**[16:58](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=1018s)** Um, so if any of this work looks interesting to you and you're interested in being on like the edge of building some of this AI, like AI SRE product, uh, then just get in contact and let me know.

**[17:08](https://www.youtube.com/watch?v=L2r6vLlLgs8&t=1028s)** I'd love to chat. All right. Thank you. [audience applauding] [upbeat music]
