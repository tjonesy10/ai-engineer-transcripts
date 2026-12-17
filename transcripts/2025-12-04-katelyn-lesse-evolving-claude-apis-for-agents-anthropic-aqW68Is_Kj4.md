---
title: "Katelyn Lesse – Evolving Claude APIs for Agents, Anthropic"
video_id: "aqW68Is_Kj4"
url: "https://www.youtube.com/watch?v=aqW68Is_Kj4"
upload_date: "2025-12-04"
date_precision: "exact"
duration: "13:25"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2469
---

# Katelyn Lesse – Evolving Claude APIs for Agents, Anthropic

[Watch on YouTube](https://www.youtube.com/watch?v=aqW68Is_Kj4) · uploaded 2025-12-04 · 13:25 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/aqW68Is_Kj4-evolving-claude-apis-agents))

## Transcript

**[00:00](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=0s)** [on hold music] Good morning.

**[00:22](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=22s)** Um, so first, let's give a huge thank you to swyx and the whole AI engineer organizing team for bringing us together. [audience clapping]

**[00:32](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=32s)** I'm Katelyn, and I lead the Claude Developer Platform team at Anthropic. Um, so let's start with a show of hands. Who here is integrated against an LLM API to build agents?

**[00:43](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=43s)** Okay, I'm talking to the right people. Love it. Um, so today I want to share how we're evolving our platform to help you build really powerful agentic systems using Claude.

**[00:54](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=54s)** So we love working with developers who do what we call raising the ceiling of intelligence. They're always trying to be on the frontier, they're always trying to get the best out of our models and build the most high-performing systems.

**[01:06](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=66s)** Um, and so I want to walk you through how we're building a platform that helps you get the best out of Claude, um, and I'm going to do that using a product that you hopefully have all heard of before.

**[01:15](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=75s)** Um, it's an agentic coding product, we love it a lot, and it's called Claude Code.

**[01:22](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=82s)** So when we think about maximizing performance, um, from our models, we think about building a platform that helps you do three things. Um, so first, the platform helps you harness Claude's capabilities.

**[01:33](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=93s)** We're training Claude to get good at a lot of stuff, and we need to give you the tools in our API to use the things that Claude is actually getting good at.

**[01:42](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=102s)** Next, we help you manage Claude's context window. Keeping the right context in the window at any given time is really, really critical to getting the best outcomes from Claude.

**[01:52](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=112s)** And third, we're really excited about this lately, we think you should just give Claude a computer and let it do its thing. So we'll talk about how we're, we're evolving the platform to give you the infrastructure and otherwise that you need to actually let Claude do that.

**[02:08](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=128s)** So starting with harnessing Claude's capabilities. Um, so we're getting Claude really good at a bunch of stuff, and here are the ways that we expose that to you, um, in our API as ideally customizable features.

**[02:20](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=140s)** So here's a first example, um, relatively basic, Claude got good at thinking. Um, and Claude's performance on various tasks, um, scales with the amount of time you give it to reason through those problems.

**[02:31](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=151s)** Um, and so, uh, we expose this to you as an API feature that you can decide, do you want Claude to think longer for something more complex, or do you want Claude to just give you a quick answer?

**[02:42](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=162s)** Um, we also expose this with a budget, um, so you can tell Claude how many tokens to essentially spend on thinking. Um, and so for Claude Code, um, pretty good example, obviously, you're often debugging pretty complex systems with Claude Code or sometimes you just want a quick, um, answer to the thing you're trying to do.

**[03:00](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=180s)** And so, um, Claude Code takes advantage of this feature in our API to decide whether or not to have Claude think longer.

**[03:10](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=190s)** Another basic example is tool use. Claude has gotten really good at reliably calling tools. Um, so we expose this in our API with both our own built-in tools, like our web search tool, um, as well as the ability to create your own custom tools.

**[03:24](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=204s)** You just define a name, a description, and an input schema, um, and Claude is pretty good at reliably knowing when to actually go, um, and call those tools and pass the right arguments.

**[03:35](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=215s)** So this is relevant for Claude Code. Claude Code has many, many, many tools, and it's calling them all the time to do things like read files, search for files, write to files, um, and do stuff like rerun tests and otherwise.

**[03:50](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=230s)** So the next way we're evolving the platform to help you ma-maximize intelligence from Claude, um, is helping you manage Claude's context window. Getting the right context at the right time in the window is one of the most important things that you can do to maximize performance.

**[04:05](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=245s)** But context management is really complex to get right, um, especially for a coding agent like Claude Code. You've got your technical designs, you've got your entire code base, um, you've got instructions, you've got tool calls.

**[04:17](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=257s)** All these things might be in the window at any given time, and so how do you make sure the right set of those things are in the window? Um, so getting that context right and keeping it optimized over time is something that we've thought a lot about.

**[04:32](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=272s)** So let's start with MCP, Model Context Protocol. We introduced this a year ago, and it's been really cool to see the community swarm around adopting, um, MCP as a standardized way for agents to interact with external systems.

**[04:45](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=285s)** Um, and so for Claude Code, you might imagine GitHub or Sentry. There are plenty of places kind of outside of the agent's context where there might be additional information or tools or otherwise that you want your agent to be able to interact with or the Claude Code agent to be able to interact with.

**[05:02](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=302s)** Um, and so this will obviously get you much better performance than an agent that only sees the things that are in its window as a result of your prompting.

**[05:12](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=312s)** Uh, so the next thing is memory. So if you can use tools like MCP to get context into your window, we introduced a memory tool to help you actually keep context outside of the window that Claude knows how to pull back into the window only when it actually needs it.

**[05:27](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=327s)** Um, and so we introduced the first iteration of our memory tool as essentially a client-side file system. So you control your data, but Claude is good at knowing, "Oh, this is like a good thing that I should store away for later," and then s- uh, it knows when to pull that context back in.

**[05:43](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=343s)** So for Claude Code, you could imagine, um, your patterns for your code base or maybe your preferences for your Git workflows. These are all things that Claude can store away in memory and pull back in only when they're actually relevant.

**[05:58](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=358s)** And so the third thing is context editing. If memory helps you keep stuff outside the window and pull it back in when it makes sense, context editing helps you clear stuff out that's not relevant right now and shouldn't be in the window.

**[06:10](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=370s)** Um, so our first iteration of our context editing is just clearing out old tool results. Um, and we did this because tool results can actually just be really large and take up a lot of space in the window, and we found that tool results from past calls are not necessarily super relevant to help Claude get good responses

**[06:27](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=387s)** later on in a session. And so you can think about for Claude Code, Claude Code is calling hundreds of tools. Um, those files that it read otherwise, all these things are taking up space within the window.

**[06:38](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=398s)** Um, so they take advantage of, um, context management to clear those things out of the window.

**[06:46](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=406s)** And so, um, we found that if we combined our memory tool with context editing, we saw a thirty-nine percent bump in performance over, o- over the benchmark on our own internal evals, um, which was really, really huge, and so it just kind of shows you the importance of keeping things in the window that are only relevant at

**[07:05](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=425s)** any given time. And we're expanding on this by giving you larger context windows, so for some of our models, you can have a million-token context window. Combining that larger window with the tools to actually edit what's in your window maximizes your performance.

**[07:19](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=439s)** Um, and over time, we're teaching Claude to get better and better at actually understanding what's in its context window. So maybe it has a lot of room to run, maybe it's almost out of space, um, and Claude will respond accordingly depending on how much time, uh, or how much room it has left in the window.

**[07:37](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=457s)** So here's the third thing. Um, we think you should give Claude a computer and just let it do its thing. We're really excited about this one, [chuckles] um, because there's a lot of discourse right now around agent harnesses.

**[07:48](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=468s)** Um, you know, how much scaffolding should you have? How opinionated should it be? Should it be heavy? Should it be light? Um, and I think at the end of the day, Claude has access to writing code, and if Claude has access to running that same code, it can accomplish anything.

**[08:03](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=483s)** You can get really great professional outputs for the things that you're doing just by giving Claude runway to go and do that. But the challenge for letting you do that is actually the infrastructure, as well as stuff like expertise.

**[08:14](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=494s)** Like, how do you give Claude access to things that, um, when it's using a computer, it will get you better results?

**[08:21](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=501s)** So a fun story is we recently launched Claude Code on web and mobile. Um, and this was a fun project for our team because we had a lot of problems to solve.

**[08:30](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=510s)** When you're running Claude Code locally, Claude Code is essentially using your machine as its computer. But if you're starting a session on the web or on mobile, and then you're walking away, what's happening?

**[08:41](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=521s)** Like, where is that... Where is, um, Claude Code running? Where is it doing its work? Um, and so we had some hard problems to solve. We needed a secure environment for Claude to be able to write and run code that's not necessarily, like, approved code by you.

**[08:54](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=534s)** Um, we needed to solve orc- container orchestration at scale, um, and we needed session persistence, um, because, uh, we launched this, and many of you were excited about it and started many, many sessions and walked away, and we had to make sure that, um, all of these things were ready to go when you came back and, um,

**[09:10](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=550s)** wanted to see the results of what Claude did.

**[09:15](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=555s)** So one key primitive in this is our code execution tool. Um, so we released our code execution tool in the API, um, which allows Claude to run, write code and run that code in a secure sandbox environment.

**[09:27](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=567s)** Um, so our platform handles containers, it handles security, and you don't have to think about these things because they're running on our servers. Um, so you can imagine deciding that, um, you're, you want Claude to write some code, and you want Claude to go and be able to run that code.

**[09:42](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=582s)** And for Claude Code, there's plenty of examples here, um, like make an animation more sparkly, [chuckles] that, uh, you want Claude to actually be able to run that code. Um, so we really think the future of agents is letting the model work pretty autonomously within a sandbox environment, and we're giving you the infrastructure to be able to do

**[09:58](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=598s)** that. And this gets really powerful once you think about giving the model actual domain expertise in the things that you're trying to do. So we recently released agent skills, which you can use in combination with our code execution tool.

**[10:14](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=614s)** Skills are basically just folders of scripts, instructions, and resources that Claude has access to and can decide to run within its sandbox environment. Um, it decides to do that based on the request that you gave it as well as the description of a skill, um, and Claude is really good at knowing, like, this is the right time

**[10:32](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=632s)** to pull this skill into context and go ahead and use it. And you can combine skills with tools like MCP. So MCP gives you access to tools and access to context, um, and then skills give you the expertise to actually make use of those tools and make use of that context.

**[10:47](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=647s)** Um, and so for Claude Code, a good example is web design. Maybe whenever you launch a new product or a new feature, um, you build landing pages, and when you build those landing pages, you want them to follow your design system, and you want them to follow the patterns that you've set out.

**[11:02](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=662s)** Um, and so Claude will know, "Okay, I'm being told to build a landing page. This is a good time to pull in the web design skill, um, and use the right patterns and, and design system for that landing page."

**[11:13](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=673s)** Uh, tomorrow, Barry and Mahesh from our team are giving a talk on skills. They'll go much deeper, and I definitely recommend checking that out.

**[11:23](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=683s)** So these are the ways that we're evolving our platform, um, to help you take advantage of everything that Claude can do to get the absolute best performance for the things that you're building.

**[11:32](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=692s)** First, harnessing Claude's capabilities. So as our research team trains Claude, we give you the API features to take advantage of those things. Next, managing Claude's context. It's really, really important to keep your context window clean with the right context at the right time.

**[11:48](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=708s)** And third, giving Claude a computer and just letting it do its thing.

**[11:54](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=714s)** So we're gonna keep evolving our platform, um, as Claude gets better and has more capabilities and gets better at the capabilities it already has. We'll continue to evolve the API around that so that you can stay on the frontier and take advantage of the best that Claude h- has to offer.

**[12:10](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=730s)** Um, second, as, uh, memory and context evolve, we're gonna up the ante on the tools that we give you in order to let Claude decide what to pull in, what to store away for later, and what to clean out of the context window.

**[12:23](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=743s)** And third, we're really gonna keep leaning into agent infrastructure. Some of the biggest problems with the idea of just let Claude have a computer and do its thing are those problems that I talked about around orchestration, secure environments, and sandboxing.

**[12:37](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=757s)** And so we're gonna keep working, um, to make sure that those are, um, ready for you to take advantage of.

**[12:44](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=764s)** Um, and I'm hiring. [chuckles] We're hiring at Anthropic. We're really growing our team. Um, and so if you're someone who loves, um, building delightful developer products, um, and if you're excited about what we're doing with Claude, we would love to work with you across eng, product, design, um, DevRel, lots of functions, so please reach out to us.

**[13:05](https://www.youtube.com/watch?v=aqW68Is_Kj4&t=785s)** And thank you. [audience applauding] [upbeat music]
