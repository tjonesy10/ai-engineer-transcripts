---
title: "Teaching Coding Agents to do Spreadsheets - Nuno Campos, Witan Labs"
video_id: "HEFSExa0xl0"
url: "https://www.youtube.com/watch?v=HEFSExa0xl0"
upload_date: "2026-07-08"
date_precision: "exact"
duration: "19:09"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3199
---

# Teaching Coding Agents to do Spreadsheets - Nuno Campos, Witan Labs

[Watch on YouTube](https://www.youtube.com/watch?v=HEFSExa0xl0) · uploaded 2026-07-08 · 19:09 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/HEFSExa0xl0-teaching-coding-agents-do-spreadsheets))

## Transcript

**[00:00](https://www.youtube.com/watch?v=HEFSExa0xl0&t=0s)** [upbeat music] Cool.

**[00:16](https://www.youtube.com/watch?v=HEFSExa0xl0&t=16s)** Uh, hi, everyone. My name is Nuno, and I wanna talk to you about how, how we spent the last four months teaching coding agents to master spreadsheets.

**[00:27](https://www.youtube.com/watch?v=HEFSExa0xl0&t=27s)** Um, so, uh, essentially, our goal was to get coding agents to be as good at spreadsheets as they are at, you know, Python, JavaScript or whatever your favorite language is.

**[00:38](https://www.youtube.com/watch?v=HEFSExa0xl0&t=38s)** Uh, we started at, uh, around fifty percent accuracy on a financial analysis benchmark and got to ninety-two percent. So I'll chat about what actually moved the needle and what didn't and the dead ends and, um, yeah, let's see.

**[00:57](https://www.youtube.com/watch?v=HEFSExa0xl0&t=57s)** Uh, so spreadsheets are a little bit harder for AI than you might think at first. Um, if you, uh-- if you think about how you would... You know, if you open Excel, uh, how you'd find your way in an Excel file that you don't know, it's actually a very visual thing and you, you know, you just instantly

**[01:15](https://www.youtube.com/watch?v=HEFSExa0xl0&t=75s)** see the structure. There's a revenue table here, assumptions in there, a chart in there, uh, and it just, you know, feels intuitive, and you don't even think about it.

**[01:23](https://www.youtube.com/watch?v=HEFSExa0xl0&t=83s)** Uh, and, um, an LLM doesn't really see any of this. It, you know, if you ask it, "What's the revenue?" Then it has to figure out which revenue do you mean.

**[01:34](https://www.youtube.com/watch?v=HEFSExa0xl0&t=94s)** You know, the net revenue, gross revenue, revenue for this, revenue for that. Uh, which, which, uh, quarter, which year, uh, and then, uh, is the number it found like an actual input?

**[01:46](https://www.youtube.com/watch?v=HEFSExa0xl0&t=106s)** Is it a formula? Uh, it's-- So it's actually a deceptively hard task.

**[01:53](https://www.youtube.com/watch?v=HEFSExa0xl0&t=113s)** One, uh, thing we tried close to the beginning was to split the work into three agents. Um, so the, kind of the central one was the edit agent that had, like, a five-step process, um,

**[02:06](https://www.youtube.com/watch?v=HEFSExa0xl0&t=126s)** uh, that, you know, you'd define the, the end state, you'd do a plan, you'd execute, you'd verify, all, all the things you're supposed to do. And this, uh, kind of changed the kind of errors we got.

**[02:18](https://www.youtube.com/watch?v=HEFSExa0xl0&t=138s)** Uh, without it, the, the agent would just make mistakes while ac-actually building a, a financial model or something. And with this, it would maybe make those mistakes while planning, which was a lot easier to rectify.

**[02:31](https://www.youtube.com/watch?v=HEFSExa0xl0&t=151s)** Um, but this architecture in the end was too rigid because, you know, discovery ran once upfront, uh, and then you couldn't revisit it. And, uh, the context wouldn't flow between the different agents.

**[02:42](https://www.youtube.com/watch?v=HEFSExa0xl0&t=162s)** So it just turned out to be one dead end.

**[02:47](https://www.youtube.com/watch?v=HEFSExa0xl0&t=167s)** Uh, then some more dead ends. Uh, we, I think, ended up probably trying every conceivable way of representing a spreadsheet to an LLM. Uh, none, uh, really worked as a standalone representation, but two, uh, turned out to be useful as, uh, methods inside the, the REPL that we ended up, uh, creating.

**[03:09](https://www.youtube.com/watch?v=HEFSExa0xl0&t=189s)** Uh, but they all had something going for them in theory, and that's why we tried it, right? So SQL has obviously been around for decades, so you know, super popular in, uh, LLM training data.

**[03:18](https://www.youtube.com/watch?v=HEFSExa0xl0&t=198s)** So agents are really good at it. It's supposed to be [chuckles] great way to deal with structured data. Uh, but it turns out that, you know, it doesn't quite work for this.

**[03:28](https://www.youtube.com/watch?v=HEFSExa0xl0&t=208s)** Uh, XML is how Excel files are represented on disk, so, you know, maybe that was a good idea. It, it wasn't. Um, and, uh, you know, many others. In the end, uh, we did get two, uh, useful things out of this.

**[03:42](https://www.youtube.com/watch?v=HEFSExa0xl0&t=222s)** One was the concept of, uh, having these CSV or TSV, uh, views of part of a spreadsheet. Uh, this turned out to not be that great as the only way to interact with a spreadsheet.

**[03:55](https://www.youtube.com/watch?v=HEFSExa0xl0&t=235s)** But as, uh, one piece of, uh, of the larger solution, uh, it turns out to be used very, very often. Uh, and HTML was also a step in the right direction as it, you know, introduced the idea of a layout and formatting and so on.

**[04:09](https://www.youtube.com/watch?v=HEFSExa0xl0&t=249s)** Uh, so that ended up resulting in us building a rendering engine to let, um, uh, the agent see what the rendered spreadsheet looked like as an image.

**[04:21](https://www.youtube.com/watch?v=HEFSExa0xl0&t=261s)** Uh, and then, uh, you know, eventually we, uh, hit on, uh, what's-- was probably ended up being the biggest, uh, breakthrough, which was to replace the, you know, the many tools that we accumulated over time.

**[04:34](https://www.youtube.com/watch?v=HEFSExa0xl0&t=274s)** I think at that time we had around fifteen tools. Uh, with a single, a single tool, which was a, a Node.js REPL. Um, and so, you know, all the, all the fifteen tools that, that we had to start just became different JavaScript functions that, uh, the agent could combine in this one, uh, REPL call.

**[04:54](https://www.youtube.com/watch?v=HEFSExa0xl0&t=294s)** And why, why JavaScript? Uh, we needed a scripting language that's easy for, uh, to sandbox. It's easy-- LLMs are, you know, uh, very, uh, familiar with it. And, uh, Python would probably work equally well.

**[05:09](https://www.youtube.com/watch?v=HEFSExa0xl0&t=309s)** We just went with JavaScript. Uh, but the actual implementation of the code that deals with the spreadsheet is actually in a completely different langua-language, in C#. Um, uh, and that's kind of the advantage of this architecture.

**[05:23](https://www.youtube.com/watch?v=HEFSExa0xl0&t=323s)** You just, you know, use the scripting language for what it's good at, which is letting the agent interact with it, and use the right language to then deal with the actual files.

**[05:34](https://www.youtube.com/watch?v=HEFSExa0xl0&t=334s)** And what it looked like before and after. So before, it would be you'd have, you know, ten or fifteen tool calls usually for an agent to, uh, to explore a spreadsheet and get to an answer.

**[05:46](https://www.youtube.com/watch?v=HEFSExa0xl0&t=346s)** Um, and this would actually very often end up timing out and taking a long time because it was just, you know, doing things sequentially. Even parallel tool calling didn't really help 'cause you couldn't combine the results in any way.

**[05:57](https://www.youtube.com/watch?v=HEFSExa0xl0&t=357s)** And after, you could-- the agent would just combine, you know, the different things it wanted to do in a single tool call and get all the results a-at the same time.

**[06:08](https://www.youtube.com/watch?v=HEFSExa0xl0&t=368s)** Um, so some of you will be familiar with the idea of Code Mode. Uh, I think that's becoming more popular, uh, showed up in the Anthropic API and Cloudflare has talked a, a bunch about it.

**[06:19](https://www.youtube.com/watch?v=HEFSExa0xl0&t=379s)** Uh, a REPL is actually-- and the Code Mode is, you know, already super useful, right? 'Cause it's- that's that basic idea of combining multiple tools into a single, uh, into a single tool call.

**[06:30](https://www.youtube.com/watch?v=HEFSExa0xl0&t=390s)** Uh, but the, a REPL actually goes further, and the difference is it's basically Code Mode with persistent state, so that, uh, you know, the agent calls the REPL tool once, defines a few variables, and then sees the results, spends a few more reasoning tokens, and then the next time it calls the tool those variables all are still

**[06:49](https://www.youtube.com/watch?v=HEFSExa0xl0&t=409s)** there. So that means, uh, it actually can, uh, you know, build on its work. And what we observed with this is that just pure Code Mode without the REPL semantics, uh, agents would very often write quite long scripts, like 50 lines of JavaScript would be pretty common.

**[07:10](https://www.youtube.com/watch?v=HEFSExa0xl0&t=430s)** Um, which, which is great, means they're doing many things at the same time. But with a REPL, they would actually write shorter scripts, um, which meant it could, uh, basically do more interleaving of putting reasoning in between each of the things that the, uh, agent was doing.

**[07:27](https://www.youtube.com/watch?v=HEFSExa0xl0&t=447s)** Uh, which, uh, many times resulted in, uh, the agent getting to a better answer, uh, faster because it was less, uh, static.

**[07:37](https://www.youtube.com/watch?v=HEFSExa0xl0&t=457s)** And the another nice thing about this design is, um,

**[07:42](https://www.youtube.com/watch?v=HEFSExa0xl0&t=462s)** in the previous way where we had separate tools, if we, you know, if we figured out, oh, there's a new, uh, a new method we need to give the agent access to, to, I don't know, explore the dependencies between formulas or something.

**[07:54](https://www.youtube.com/watch?v=HEFSExa0xl0&t=474s)** So that would mean creating several more tools that are gonna go into the tool schema and, uh, we need to see how they play with each other. Uh, whereas with this approach, um, all it means is making a few more methods available in, in the JavaScript REPL and making the agents aware of that is as simple as

**[08:14](https://www.youtube.com/watch?v=HEFSExa0xl0&t=494s)** creating a TypeScript type d- type definitions file and putting it into the prompt, and that works really well.

**[08:21](https://www.youtube.com/watch?v=HEFSExa0xl0&t=501s)** And, uh, so the results, uh, out of all of this was, uh, you know, we went from, as I said, uh, 50% before we had the REPL, then 74, and then, you know, over time we made more changes.

**[08:35](https://www.youtube.com/watch?v=HEFSExa0xl0&t=515s)** None as dramatic as the REPL that eventually got us to 92% on this, uh, internal benchmark we have. And these were changes like giving the agent better fuzzy search or formula tracing, uh, functions for dependencies or improving the system prompt or just fixing bugs.

**[08:53](https://www.youtube.com/watch?v=HEFSExa0xl0&t=533s)** Um, uh, but you know, it all adds up to a nice result. And, uh, another thing I wanna, uh, call out is, is the timeouts. So, uh, this approach ended up really, uh, you know, fixing the tasks that would time out.

**[09:08](https://www.youtube.com/watch?v=HEFSExa0xl0&t=548s)** We usually ran tasks with a five-minute timeout 'cause if it takes longer than five minutes to answer a question about a spreadsheet that's not particularly useful. Um, and this approach essentially resulted in zero timeouts because it just was a lot more efficient for the agent to, to do its thing.

**[09:28](https://www.youtube.com/watch?v=HEFSExa0xl0&t=568s)** Um, there's a lot of parallels between, uh, spreadsheets and, and coding. Um, I'm sure you all use Claude Code or Codex or whatever coding agent, uh, every day and it does a much better job when it can, say, run the compiler for your language or the linter or your tests and then iterate based on those results.

**[09:52](https://www.youtube.com/watch?v=HEFSExa0xl0&t=592s)** And, uh, you know, when we write code manually that's true as well, right? If we're not allowed to compile or lint or test the code then it's not gonna produce a great result.

**[10:02](https://www.youtube.com/watch?v=HEFSExa0xl0&t=602s)** And the same is true of spreadsheets and, but to, to enable that for, uh, for spreadsheet work, uh, we had to build, uh, uh, a couple of, uh, engines that, uh, can close that feedback loop.

**[10:14](https://www.youtube.com/watch?v=HEFSExa0xl0&t=614s)** The two most important ones is one is a formula engine to calculate the, the formulas, and another one is a, a render engine to render the contents of a, of a range into like a, uh, a, uh, an image, uh, with all the formatting and layout and so on.

**[10:31](https://www.youtube.com/watch?v=HEFSExa0xl0&t=631s)** And that's kind of the source of truth. It's the verification loop that, uh, that makes the agent, uh, you know, confirm that it did the right thing and when it didn't do the right thing go and fix the formula or go and fix the formatting, uh, in order to, to make it correct.

**[10:46](https://www.youtube.com/watch?v=HEFSExa0xl0&t=646s)** But it only really works, uh, if the engine is actually high fidelity. Uh, so if you use, um, an incomplete engine that implements, say, 50% of the formulas in Excel, then what you end up with is actually worse results because the en- the agent is gonna write a formula that it thinks would work and in practice would

**[11:07](https://www.youtube.com/watch?v=HEFSExa0xl0&t=667s)** work, and then it's gonna try and compute it and it's gonna get the wrong result or gonna get an error because it's not implemented in the engine. Uh, so the f-- that verification loop is really only as good as the engines that power it.

**[11:21](https://www.youtube.com/watch?v=HEFSExa0xl0&t=681s)** Uh, so this ends up with, you know, two, two different things. One is the REPL and that's an interface. It's how we present, uh, uh, our, uh, our tools to the agent.

**[11:36](https://www.youtube.com/watch?v=HEFSExa0xl0&t=696s)** And, uh, it, you know, a REPL is the best interface that we could c- come up with today because coding is what, uh, the current state-of-the-art models are the best at.

**[11:47](https://www.youtube.com/watch?v=HEFSExa0xl0&t=707s)** But that's not necessarily gonna be true forever, right? Uh, pe-- the, the labs are working on computer use a lot so, you know, eventually maybe the models will be as good as at computer use with a mouse and keyboard as they are at, at coding.

**[12:00](https://www.youtube.com/watch?v=HEFSExa0xl0&t=720s)** And at that point maybe a REPL is not going to be the best interface. Um,

**[12:06](https://www.youtube.com/watch?v=HEFSExa0xl0&t=726s)** but it's the best one today. What won't change is the need for, uh, for, you know- For that verification loop. And, uh, what's behind it is actually, uh, I think the, the more durable part because the more capable the models are, like there, there have been, I don't know, four or five, uh, model releases while we've been

**[12:27](https://www.youtube.com/watch?v=HEFSExa0xl0&t=747s)** doing this work. And every time we've seen the more capable the model is, uh, the more they can get out of that verification loop.

**[12:37](https://www.youtube.com/watch?v=HEFSExa0xl0&t=757s)** And, uh, another thing we ended up doing is, um, uh, adding domain knowledge, uh, to, to the prompts. Um, and, and that actually ended up, you know, surviving, uh, uh, all, all of the different iterations of the tools.

**[12:52](https://www.youtube.com/watch?v=HEFSExa0xl0&t=772s)** And, and it always, you know, produced, um, improved results. Um, and this is not so much because the a- the LLMs out of the box don't know what, I don't know, revenue or ARR means.

**[13:03](https://www.youtube.com/watch?v=HEFSExa0xl0&t=783s)** It's more because they, you know, know many, many things and you kinda need to, uh, pigeonhole them a bit- little bit into what you're, what you want them to focus on, um, for, for the specific task that you have.

**[13:17](https://www.youtube.com/watch?v=HEFSExa0xl0&t=797s)** And, uh, and it's actually super portable, like this-- uh, almost the exact same, uh, prompt would work for the REPL or the individual tools or, uh, or, or any of the other approaches.

**[13:29](https://www.youtube.com/watch?v=HEFSExa0xl0&t=809s)** Uh, I also wanna touch a little bit on evaluation. Uh, it ended up being, uh, a lot of work, uh, to evaluate this stuff, and it was actually, you know, a really important part of what actually enabled us to be sure whether, you know, the CSV or the SQL representation were good is if we can actually evaluate

**[13:50](https://www.youtube.com/watch?v=HEFSExa0xl0&t=830s)** it. And evaluating it, um, uh, correctly, uh, turned out to be a bit of a journey as well. We started with LLM as, LLM as a judge, um, only, and, you know, that works to some extent and sometimes it's the only option you really have.

**[14:08](https://www.youtube.com/watch?v=HEFSExa0xl0&t=848s)** Uh, but, uh, the annoying part is sometimes you can't really tell if when a score changes, is it because the, you know, the agent changed something or the evaluator, uh, changed, uh, what it outputs?

**[14:23](https://www.youtube.com/watch?v=HEFSExa0xl0&t=863s)** Uh, so we ended up doing a bunch of work to replace it with deterministic, uh, comparisons wherever that was possible, which is not always possible. Um, but where we could, uh, for instance, you know, take a golden spreadsheet that had a set of inputs and a set of outputs and then use that as kind of a black,

**[14:43](https://www.youtube.com/watch?v=HEFSExa0xl0&t=883s)** black box to test a spreadsheet that the model produced saying, "Hey, if you put some numbers into these inputs, you get something out of these outputs." And then you put the same numbers into the spreadsheet the model produced, and you see if you get the same, uh, outputs.

**[14:58](https://www.youtube.com/watch?v=HEFSExa0xl0&t=898s)** Uh, and that, uh, ends up being, uh, you know, sometimes more trustworthy than just using an LLM to grade that work.

**[15:08](https://www.youtube.com/watch?v=HEFSExa0xl0&t=908s)** And, uh, as with everything, there's, uh, bugs and infrastructure bugs, uh, when you're building agents, uh, many times end up looking like, uh, you know, reasoning failures and it may seem like, oh, the model is doing something wrong.

**[15:23](https://www.youtube.com/watch?v=HEFSExa0xl0&t=923s)** Um, and, uh, but actually many times it turns out, you know, it's a, it's a bug where, uh, you're, you just have a bug in the code or the, the sc- the skill or the prompt has the wrong example and the model is, uh, following that very faithfully or, uh, uh, there's actually, you know, a bug in

**[15:41](https://www.youtube.com/watch?v=HEFSExa0xl0&t=941s)** the tools and they fail. Um, and then the model keeps retrying and it seems like the model is being dumb but, you know, it's just trying to work around the issue.

**[15:49](https://www.youtube.com/watch?v=HEFSExa0xl0&t=949s)** Uh, so there's, you know, a lot of juice to get out of just really looking at those traces and seeing w- what is going wrong and trying to figure out is this, you know, the model not getting it quite right or is this something we can actually fix?

**[16:07](https://www.youtube.com/watch?v=HEFSExa0xl0&t=967s)** Oh. Sorry. Um, so I wanted to kind of end with, um, uh, a summary of what I think generalizes to other tasks. And, uh, I think the first thing is if your agent is making many sequential tool calls or even parallel tool calls, uh, then you've kind of invented a bad scripting language,

**[16:32](https://www.youtube.com/watch?v=HEFSExa0xl0&t=992s)** so you might as well just give the agent a real one, and that can be Code Mode or REPL or whatever you want. Uh, the second one is I think feedback loops really matter.

**[16:43](https://www.youtube.com/watch?v=HEFSExa0xl0&t=1003s)** And if you happen to be working in a domain where those, uh, where you can build those feedback loops with ex- existing tools, then great. Uh, less work for you. [chuckles]

**[16:53](https://www.youtube.com/watch?v=HEFSExa0xl0&t=1013s)** Uh, but if you, if you're not, i- if you're in a domain where those, uh, feedback loops don't actually exist, uh, I think it's actually really worth spending the time to build that rendering engine or calculation engine or whatever applies to your particular domain.

**[17:08](https://www.youtube.com/watch?v=HEFSExa0xl0&t=1028s)** Uh, the third is, um, I think interfaces are super important and as, you know, as I explained before, the, the REPL really changed the results we got. Um, so you should really spend the time figuring out what the best interface is.

**[17:24](https://www.youtube.com/watch?v=HEFSExa0xl0&t=1044s)** But you should expect to have to revisit that, um, because the, the models, the capability of the models is gonna keep changing and as they get better at other things, you may find that the best interface, uh, is something else and you need to, uh, find what that next one is.

**[17:41](https://www.youtube.com/watch?v=HEFSExa0xl0&t=1061s)** Uh, next I think, you know, we shouldn't really underestimate the power of planning and think before, uh, think before you act. Uh, and yeah, uh, sometimes the simple things really do make a difference, so don't, you know, actually spend the time on those as well.

**[18:01](https://www.youtube.com/watch?v=HEFSExa0xl0&t=1081s)** Uh, domain knowledge I think is, uh, really important and you, you need, really need to spend a, a bunch of time thinking about what's the, what's the things that you need to re- remind the model about.

**[18:12](https://www.youtube.com/watch?v=HEFSExa0xl0&t=1092s)** It's not so much teaching the model, it's more reminding it to pay more attention to that than other things. And, uh, lastly, yeah, evaluation. I think the more you can do deterministic evaluation, the better, which doesn't mean that you should, you know, avoid LLM as a judge, it just means, uh,

**[18:31](https://www.youtube.com/watch?v=HEFSExa0xl0&t=1111s)** if that's the only option you get, then that's exactly what you should do. But if you can, uh, evaluate in some other way, do that.

**[18:38](https://www.youtube.com/watch?v=HEFSExa0xl0&t=1118s)** And, uh, always check your traces and your plumbing because, uh, sometimes agent confusion is just bugs and you should fix that. Thank you. [audience applauding] [upbeat music]
