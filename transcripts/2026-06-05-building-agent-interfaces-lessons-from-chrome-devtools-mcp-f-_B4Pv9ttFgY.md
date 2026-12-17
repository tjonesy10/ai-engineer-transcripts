---
title: "Building Agent Interfaces: Lessons from Chrome DevTools (MCP) for Agents — Michael Hablich, Google"
video_id: "_B4Pv9ttFgY"
url: "https://www.youtube.com/watch?v=_B4Pv9ttFgY"
upload_date: "2026-06-05"
date_precision: "exact"
duration: "22:38"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3639
---

# Building Agent Interfaces: Lessons from Chrome DevTools (MCP) for Agents — Michael Hablich, Google

[Watch on YouTube](https://www.youtube.com/watch?v=_B4Pv9ttFgY) · uploaded 2026-06-05 · 22:38 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/_B4Pv9ttFgY-building-agent-interfaces-lessons-from-chrome))

## Transcript

**[00:00](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=0s)** [upbeat music] Let's get started in, in, in interest of time, right?

**[00:20](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=20s)** So hi. Welcome. Let's talk about building agent interfaces today. So let me start with a question first. Who in here is already using MCP servers or CLI tools on your,

**[00:32](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=32s)** uh, agent? Okay, everybody. That is unsurprising, to be honest. [laughs]

**[00:37](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=37s)** Um, who in here have already built MCP servers and deployed them for effect? Okay, it's approximately half of the people.

**[00:46](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=46s)** Well, today I'm going to share four engineering lessons from the Chrome, uh, DevTools team on how we build Chrome DevTools for agents and how we deployed it for effect.

**[00:57](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=57s)** Quick context setting. Chrome DevTools for humans is used by millions of web developers on a daily basis to debug web pages. It's directly built into Chrome, and developers use it to debug web pages, find errors, audit it, performance profile it, and so on and so on.

**[01:13](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=73s)** Uh, right. So n-now let's talk a little bit more about Chrome DevTools for agents. So this is a purpose-built Chrome DevTools, but for agents. How surprising. Um, yeah. Let me briefly show you how it works.

**[01:28](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=88s)** So you can see on the left side, Gemini CLI and the prompt is being ent-entered. And now, uh, Gemini CLI has the MCP server being configured, and it opens Chrome on the right side and then does debugging.

**[01:41](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=101s)** Uh, uh, I think, yes, this is about performance tracing, so it does a performance trace, analyzes the trace that comes back or the performance insight, acts on it, and then makes the web page faster, uh, validate that it's actually faster afterwards, and it's done.

**[01:57](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=117s)** You should be done now. It's nearly done. Sorry, it's a video.

**[02:01](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=121s)** Whatever. What I wanted to tell you is like, yeah, this is going to work in any MCP client and, uh, agent harness that is MCP capable. Doesn't really matter.

**[02:09](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=129s)** That was Gemini CLI. Also works in Claude Code, Codex, OpenClaw, doesn't matter.

**[02:17](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=137s)** If you want to have more information, go to this QR code because that QR code is going to, uh, bring you to a web page, and that's going to tell you everything about how you can install it, configure it for your agent harness.

**[02:30](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=150s)** Question again. Who in here has already tried it out?

**[02:35](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=155s)** Okay, so ten percent. Thank you. [laughs] I love you. I al-also love everybody else, but- [laughing] ... I love the others more. So I was rude. I didn't introduce myself. Uh, my name is Michael Hablich.

**[02:48](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=168s)** I am the product manager for Chrome Dev-Developer Tools, uh, at Google. And I'm also a guest lecturer at the university nearby, nearby where I'm living. I have twenty years of experience in tech, developer, tester, QA engineer, project manager, product manager, program manager, and so on.

**[03:08](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=188s)** If you have questions afterwards, please talk with me in the hallway track or, uh, connect with me over LinkedIn. Uh, the QR code will bring you to my LinkedIn page.

**[03:18](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=198s)** Both is fine. Uh, please do that. I would be super interested to talk w-with you about MCP servers, browser automation tools, and stuff like that. Okay, but now enough advertisement.

**[03:29](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=209s)** Let's move on. We ship Chrome DevTools because we saw that coding agents were flying blind. So like one and a half years ago, they were very good with generating code, but they were not able to validate what they actually were doing, right?

**[03:44](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=224s)** And it just sucked. But we assumed they are going to be fine if we throw a lot of data at them because, I mean, they are machines, right? The thing is, we were wrong.

**[03:55](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=235s)** So this is a, uh, this is the head of a trace file. A trace file, it has all the data about the performance profile.

**[04:07](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=247s)** And this is a file, like multiple megabytes of data, and this is like fifty thousand lines of JSON. And we did throw that against common agent harnesses at that point, like one and a half year ago, stuff like that.

**[04:18](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=258s)** And without surprise, this is too much data for an agent, for a model to actually reason about, and it blew through the context window. And if you have seen Matt's talk about the dumb zone,

**[04:30](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=270s)** you're moving the agent into the dumb zone at that point. So we thought, okay, we built it wrong. That's not going to work. We need to do something else.

**[04:36](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=276s)** So in that case, for example, what we did, our performance tracing endpoints, it can also return that for post-processing, uh, with other tools. But what it's really doing is it's returning Markdown now and semantic summaries.

**[04:50](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=290s)** Like this is a example of such a semantic summary, which just gives you information about typical performance metrics like Largest Contentful Paint, INP, and so on and so on.

**[05:00](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=300s)** I'm not going to bore you about all the, uh, performance metrics. And we are going to talk about them anyway because they're a very good example of how this is, uh, working.

**[05:10](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=310s)** Well, essentially, we didn't force the agent to read the entire book, the trace, but instead we just pointed it at the right sentence and this is the semantic summary.

**[05:19](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=319s)** That works quite well. In the end, uh, or in the beginning, agents are a different user class. So that's where when it's kind of like clicked for me like, ah, yeah, they are kind of like a separate user segment.

**[05:33](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=333s)** So how do we reason about that? The thing is, agents and humans, they share the intent, they share the goal, right? In our case, for example, both want to identify errors on a page and want to fix those errors,

**[05:48](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=348s)** but they think differently. They have different cognitive bottlenecks, more or less. For humans, it's a lot about visual complexity. So humans are very, typically very visual, uh, creatures.

**[06:02](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=362s)** And we need layout, we need color in order to find a signal. And this might not be the best example for a appealing UI, but this is just, uh, our console interface where console errors are being, uh, surfaced, and we can also use it as a REPL interface on Chrome DevTools for humans.

**[06:19](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=379s)** But you can u- if you know where to look, you can use it to identify errors on the page very easily. Um, LLMs, on the other hand, they prefer, unsurprisingly, non-visual interfaces, right?

**[06:31](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=391s)** They care about schema clarity, data density. So, uh, on the right side, you see a schema for, I think it's for the performance endpoints that we just discussed earlier.

**[06:40](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=400s)** Um, yeah, and they really like that. It's a textual, non-visual interface, right?

**[06:47](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=407s)** Whatever. This now was my long way of saying, ah, designing for agents actually requiring a few engineering concerns I'm going to talk about today. So there's token burn rate, there's error recovery, there's tool discoverability, and there's also trust boundaries.

**[07:05](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=425s)** And I'm going to cover them today very shallow. Let's talk in a hallway track more.

**[07:11](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=431s)** Let's start with token turn, uh, burn rate. So tokens are kind of like a cognitive load for agents, right? Very similar to humans remembering clicks, the right clicks on a visual interface.

**[07:25](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=445s)** The thing is, most APIs, uh, todays, uh, they're very often

**[07:32](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=452s)** like a fourteen-step checkout flow, as you can see on the left side, for example, for human, or the trace that I showed you before. Kind of like that sucks because every word that is sent back to the model is metered.

**[07:43](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=463s)** It costs money, right? Every word, every output token, uh, input token that it gets costs you money. Uh, every reasoning that's happening costs you money. And that just sucks because that translates to monetary cost.

**[07:55](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=475s)** So how can we reduce that? Well, let me introduce you to a metric. Of course, uh, let's talk about metrics. It is called tokens per successful outcome. What it does, it balances effectiveness and efficiency.

**[08:10](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=490s)** Uh, sounds very hypey, and maybe it is. I don't know. Um, what is it about? So effectiveness is about does the agent complete the entire user journey? Is the functional intent actually fulfilled?

**[08:25](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=505s)** Yes or no. And then there's efficiency, which unsurprisingly is about token cost, tool calls, duration.

**[08:36](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=516s)** In the end, what tokens per successful outcome tell you is the s- the fuel efficiency of your interface, right?

**[08:45](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=525s)** And there's a caveat because there's always a caveat.

**[08:49](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=529s)** Fuel efficiency is relatively worthless if you can't reach your destination. So that's why it's called tokens per successful outcome and not tokens per outcome. So make sure that you actually also measure effectiveness, right?

**[09:05](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=545s)** And there's one more caveat, and this is

**[09:10](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=550s)** you can't measure that globally. I mean, you can do that, but you sh-- maybe you want to do that because it's a nice metric,

**[09:17](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=557s)** but it's going to ch-- uh, be tremendously different between different user journeys and task classes. So don't compare them globally, compare them within your user journey that you're measuring that.

**[09:29](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=569s)** And what I mean with that is like, for example, in Chrome DevTools, we have the user journey of web scraping, right? So an agent going to website and extracting information, that's relatively cheap.

**[09:41](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=581s)** But there's also user journeys that are more intricate, like debugging a website, finding out why the responsive layout is not working. That thing is going to use more tokens, but that is fine because it's a much more, much more intricate, uh, and more interactive session that's happening.

**[10:01](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=601s)** Okay, how does this look like in real life? Uh, this is what it looks like in practice and for a project, an internal project that we are working on.

**[10:08](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=608s)** And you see a lot of neon bars, which is great. I like neon bars. But I am not going to bore about details. The important thing is the neon bars on the left side, the longer the bar, the more effective a tool, right?

**[10:23](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=623s)** The shorter the bar, the less effective a tool for a particular use case. So each of those bars on the left side are about use cases. Uh, which means

**[10:32](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=632s)** the smaller bars are probably the ones that we should be focusing on our work next, how to improve that, how to improve the tokens per successful outcome there.

**[10:42](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=642s)** Yeah, uh, as you might have already guessed, measuring tokens per successful outcome is not straightforward.

**[10:49](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=649s)** The thing is, but even an imperfect measurement is better than simply doing gut-driven, um, decisions. And with that, at least you can do data-informed decisions.

**[11:03](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=663s)** Right. In-- Sorry, uh, I had my audio on.

**[11:11](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=671s)** In DevTools for agents, we're addressing, uh, token burn from three different, three different angles. First, there's tool categorization, so

**[11:20](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=680s)** very straightforward. We hide, hide niche, niche tools, behind command line parameters. Like, for example, uh, we have tools for Chrome extension debugging.

**[11:31](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=691s)** And not everybody is developing Chrome extensions, so why add it to the default context window? There's no point in doing that.

**[11:38](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=698s)** Then there's a slim mode, and this one is fun. So what slim mode is doing is like, uh, pushing tool categorization to its limits. It's only exposing, I think, three different tools.

**[11:50](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=710s)** select_page, navigate_page, and evaluate_script. And this is great for a context window, but there's a trade-off. I'm going to talk about a lot about trade-offs today. Um, there's a trade-off Because the less tools you expose, the less tools you also have, uh, at your disposal for your, for your agent harness, which means your agent might do extra

**[12:11](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=731s)** turns to achieve the same goal. It might not actually have the right tools at the-- at its disposal to actually do something like, for example, getting network requests. You can't do that with a lab-- evaluate_script and stuff like that.

**[12:23](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=743s)** Yeah. And there's also a CLI interface. Uh, sorry, there's a command line interface that we're offering. Uh, you have seen the previous talk maybe about a code mode and all that stuff.

**[12:32](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=752s)** We also support that. So it is a MCP server, yes, but there's also a, a command line interface for the same thing, giving you nearly the same functionality. What it enables you, you can have your agent chain commands together to do post-processing.

**[12:47](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=767s)** Like in this example, I don't think you can see it. Um, the accessibility tree is extract with a, with a grep, uh, command, and then the result, the ID of the control is being piped into a click command.

**[12:59](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=779s)** And that is, of course, sav-saving a lot of tokens doing that because the model doesn't need to process all the tokens. The token, the post-processing is happening on your computer.

**[13:12](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=792s)** Right. Um, efficiency is useless if your agents get stuck. So that brings us to error recovery.

**[13:21](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=801s)** And, yeah, because every time you were to-- your agent encounters an error, it's going to cost you tokens

**[13:30](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=810s)** because it needs to retry, it needs to understand what is happening and stuff like that, and that just sucks.

**[13:38](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=818s)** Yeah. Error recovery is a spectrum. And let's talk a little bit about that, what we are doing here. So first, of course, you should add,

**[13:48](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=828s)** uh, useful error messages. That sounds obvious. Uh, for a lot of tools, it isn't. [chuckles] And it was also not obvious for all the tools that we actually offered. So we also did, uh, a few iterations on them to actually make the er-- make the error messages good.

**[14:01](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=841s)** Like here, for example, uh, an unable to navigate back in a selected page for a particular tool, history entry to navigate, uh, was not found. We actually added the last sentence, and that enabled the agent to self-heal, which is super useful because then the agent doesn't need a human to actually fix the problems, but the agent can

**[14:19](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=859s)** s-self-fix the problems. Then there's proactive detours. So be-beneath each of the agents, there's a model, and the model is being trained on certain data.

**[14:29](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=869s)** And sometimes the-- there are things where you

**[14:35](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=875s)** want to counteract the training data, and that's what you can do with proactive detours. Like in this example, um, we detour the agent for performance profiling to our start performance trace tool and not to the Lighthouse audit.

**[14:50](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=890s)** And there's diagnostic playbooks. Uh, so we also offer, uh, skills, of course, and we have a skill that's called, uh, troubleshooting. And we see a lot of people have problem in setting up the Chrome DevTools, MCP server correctly, and that troubleshooting skill is then going to kick in and help the human and the agent to f-fix the

**[15:10](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=910s)** setup issues. Again, enabling self-healing of the agent.

**[15:16](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=916s)** And all of this increase the resilience of your product, uh, of the agent harness that you're building. And this is nice and helps you withstanding mistakes.

**[15:27](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=927s)** And now let's talk about discoverability, which is about actually preventing them. So our initial design had one monolithic tool called Debug Webpage. So we only had one tool, Debug Webpage.

**[15:39](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=939s)** And you could-- The-- Another agent could send a prompt there and tell it, "Hey, debug this webpage. There is some responsive layout is not working."

**[15:47](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=947s)** And it was neat from engineering per-perspective, but it didn't really work. Uh, so we decomposed it into twenty-five different tools. And we thought problem solved. Of course, it wasn't.

**[15:58](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=958s)** Because we traded that problem off to another, and that was agents now had twenty-five tools at their disposal. How are we going to find out which one to use when?

**[16:09](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=969s)** Well, let's talk about that. According to this paper here, uh, ninety-seven percent of MCP tool descriptions have quality smells.

**[16:19](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=979s)** And this matters because the schema is the UI for an agent. So let's make the UI better.

**[16:27](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=987s)** And fixing this is a trade-off. As I said, [chuckles] it's always a trade-off. Because of course, you can make the descriptions better, and that's going to increase your context window size.

**[16:36](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=996s)** So you probably don't want to have that, or maybe you want. And also smaller models in particular are not that good with more descriptions because they get biased in using tools they shouldn't be using in the first place.

**[16:48](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1008s)** There's a trade-off space. Uh, read the paper. Super interesting. Uh, yeah. But there are a few things you actually should be doing. They are relatively uncontroversial, and that is, um, define purpose.

**[17:04](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1024s)** Clearly explain how-- what the tool core function is. Is this working? Ah, yeah, here it is.

**[17:10](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1030s)** Come on. Yes. Ah, it says, uh, okay. Clearly explain the tool's, uh, core function, and there's usage guidelines like provide clear activation criteria.

**[17:21](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1041s)** And how this looks like in, uh, Chrome DevTools for agents, for example. And, uh,

**[17:28](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1048s)** again, performance.trace tool, what we have in there as a, as a description is used to find performance, uh, front-end performance issues and Core Web Vitals, LCP, INP, CLS. Why is this relevant?

**[17:39](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1059s)** LCP, INP, and CLS are web performance metrics, and an agent is able to make the connection, oh, I'm going to use that tool if I need to, uh, improve a page load, for example.

**[17:50](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1070s)** We're far from finished optimizing that because models and agent harnesses also keep on, uh, changing all the time. So it's kind of like an endless quest for minimum viable description.

**[18:00](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1080s)** Yeah, but it is what it is. You can supercharge all of that with skills. As I said, we also have skills, and that is great, uh, in particular, if you have more intricate workflows.

**[18:10](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1090s)** But again, there's a trade-off They are not free lunch. If you pile in too many skills, uh, you're going to, [laughs] to shift the problem and run into the same problem again.

**[18:22](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1102s)** Uh, agents are going to call your skills even if they shouldn't be calling them. Uh, your context window size is going to increase and all that stuff. The trade-off is shifting, it's not disappearing.

**[18:33](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1113s)** Okay, now we have optimized for cost, recovery, and discovery. Let's now talk a little bit about trust, because we don't want to have a backdoor in the system.

**[18:43](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1123s)** Chrome DevTools for agents has a feature called auto-connect, and it's kind of like it lets you as a human using your coding agent like Claude Code, share the screen with the agent like, "Hey, I'm stuck here.

**[18:55](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1135s)** Uh, please help me debugging the, debug that and fix the problem that I'm seeing here." A-amazing feature. I really like it. Um,

**[19:05](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1145s)** and users of course requested the feature, "Hey, why do I need to click allow all the time? I don't want to do that. Please remember my choice." And in a traditional user experience design, that would've been a clear win, right?

**[19:17](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1157s)** Because it's just friction, friction that you want to remove. In a world where you are delegating away work to agents and automating a-away agents, you need to think about trust boundaries.

**[19:30](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1170s)** And so that's why we actually designed it, uh, with... So that friction is actually by design because we didn't want to have that. And why? Let's talk about that.

**[19:39](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1179s)** There's a blog post from, uh, Simon Willison about the lethal trifecta.

**[19:45](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1185s)** QR code. You should read it. It's great. Uh, I'm not going to talk, uh, more about that.

**[19:52](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1192s)** And utilizing that, there is three, uh, at least three tiers that I'm thinking about in browser, uh, browsing agents more or less. You have tier one, and that is the local development environment.

**[20:03](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1203s)** In a local development environment, you have the human-in-the-loop, and the human wants to grant access to the default Chrome profile, to the data that you already have access to, uh, to the agent in a

**[20:12](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1212s)** time-bound manner. And then you have, uh, tier two, and tier two is, uh, agents running in a continuous integration environment, so it's controlled environments, but they're separated away. At that point, you should be using data separation, things like containers of course, but also other things like separate Chrome profiles and stuff like that.

**[20:31](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1231s)** Um, if you want to connect to them, we also have a mechanism for that, and that is called, uh, remote debugging port. And third, there's agents with full internet access, and that is YOLO mode essentially, because every webpage out there is able to do some prompt injection attacks to your agent.

**[20:49](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1249s)** So make sure that it do the same thing as in tier two, but also in tier three, uh, make sure that they have the domain allow lists and dom- uh, prompt injection mitigations, all that stuff together.

**[21:02](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1262s)** Going back to the lethal trifecta, that's what we mostly reason about, uh, tier one, and that's where all those three things are coming together, so that's why we actually say no, the human actually need to consent every time.

**[21:15](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1275s)** Key point being is a local agent, tier one, and the browsing agent fleet, tier three, re-your research agents maybe, might share a tool like Chrome DevTools for agents, but they shouldn't share nothing el-else about your security model that you're having, right?

**[21:31](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1291s)** Okay. Let's wrap, let me wrap that up. User experience is evolving to incorporate agent experience.

**[21:38](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1298s)** An agent is just another type of user, segment of user, also with non-functional requirements,

**[21:44](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1304s)** efficiency, discoverability, security, stability, and so on and so on and so on.

**[21:50](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1310s)** I shared four takeaways from Chrome DevTools for agents, um, when we are implem-- why we are implementing that. That is measure fuel, fuel efficiency of your interface with tokens per successful outcome, turn errors into recovery playbooks, audit descriptions for intent, and never compromise trust for convenience.

**[22:11](https://www.youtube.com/watch?v=_B4Pv9ttFgY&t=1331s)** Agents are our next users. Let's help them help us. And with that, I wish you a nice remaining conference. [audience applauding] [outro music]
