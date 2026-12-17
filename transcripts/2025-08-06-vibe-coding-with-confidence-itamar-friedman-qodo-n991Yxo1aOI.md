---
title: "Vibe Coding with Confidence — Itamar Friedman, Qodo"
video_id: "n991Yxo1aOI"
url: "https://www.youtube.com/watch?v=n991Yxo1aOI"
upload_date: "2025-08-06"
date_precision: "exact"
duration: "20:55"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4087
---

# Vibe Coding with Confidence — Itamar Friedman, Qodo

[Watch on YouTube](https://www.youtube.com/watch?v=n991Yxo1aOI) · uploaded 2025-08-06 · 20:55 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/n991Yxo1aOI-vibe-coding-confidence))

## Transcript

**[00:00](https://www.youtube.com/watch?v=n991Yxo1aOI&t=0s)** [on-hold music] Okay.

**[00:15](https://www.youtube.com/watch?v=n991Yxo1aOI&t=15s)** So my name is Itamar Friedman, the CEO and co-founder of Qodo, and I'm gonna talk about, yeah, vibe coding, but more on the confidence part and why, this is maybe surprising, why CLI might be the new interface leader for that.

**[00:29](https://www.youtube.com/watch?v=n991Yxo1aOI&t=29s)** Uh, and, uh, we are soft launching a CLI tool, uh, right now, five minutes ago. So you can go, so you can go and install it. Uh, it's soft launch.

**[00:38](https://www.youtube.com/watch?v=n991Yxo1aOI&t=38s)** Uh, play with it, give us feedback. Uh, there is some capacity. And, uh, in order to verify, like who is in the audience, just like if you can tell me if you tried Claude Code or Codex CLI.

**[00:50](https://www.youtube.com/watch?v=n991Yxo1aOI&t=50s)** Okay. And I guess if I ask about AI IDEs, you would also, also do that, right? And the question is why, and I'm gonna talk about it a bit.

**[00:58](https://www.youtube.com/watch?v=n991Yxo1aOI&t=58s)** Okay? Uh, so the agenda is that I'm actually going to do is really zoom out to the Gen 3.0. Uh, what do I mean by that? And from the autocomplete to the multi-agent workflow and workflows, you see it's a theme that re-returning here.

**[01:13](https://www.youtube.com/watch?v=n991Yxo1aOI&t=73s)** CLI is something that can support that. Uh, and how do we believe at Qodo is gonna be the real shift in software development. And, uh, like, why is the CLI is the future in, you know, being able to do vibe coding with confidence.

**[01:28](https://www.youtube.com/watch?v=n991Yxo1aOI&t=88s)** And eventually I'm gonna connect, do zoom out again. I'm gonna zoom in, zoom out, even with a demo, uh, and connect the dots. And I will, uh, say what...

**[01:36](https://www.youtube.com/watch?v=n991Yxo1aOI&t=96s)** uh, explain a bit what is Qodo. I didn't do it right now, and we'll do it a bit, a bit later, but that's something I'm gonna cover shortly. So, uh, AI for developers, and I just think that most of people here are developers according to the amount of, uh, hands that were raised.

**[01:51](https://www.youtube.com/watch?v=n991Yxo1aOI&t=111s)** So I think, like we first got some tools that we liked, AI tools, then we got some tools that we loved, and I'm not that sure that we actually, uh, get tools into our hands that completely, um, be-become a game changer for us.

**[02:06](https://www.youtube.com/watch?v=n991Yxo1aOI&t=126s)** Okay. Uh, my-- it's maybe unpopular opinion. I'm gonna elaborate a bit. So in order to do that, I'm gonna differentiate developers between noobs and enterprise. It's a bit weird.

**[02:16](https://www.youtube.com/watch?v=n991Yxo1aOI&t=136s)** Like, it's not necessarily juniors, like there are juniors in enterprise, right? But still, you know, uh, like let, let's, let's use that for, for a second. Noobs versus enterprise.

**[02:25](https://www.youtube.com/watch?v=n991Yxo1aOI&t=145s)** So I think Gen 1.0, uh, was the autocomplete moment, right? We started, uh, being able to generate, uh, writing our, our, our code and getting a few lines ahead of us.

**[02:36](https://www.youtube.com/watch?v=n991Yxo1aOI&t=156s)** We really liked that. If you weren't a developer, like y-you couldn't really do more, right? So you needed to be a developer already. And then came, uh, the Gen 2.0, the chat, the agentic chat, and I think like we saw even junior developers generating much more lines of code.

**[02:52](https://www.youtube.com/watch?v=n991Yxo1aOI&t=172s)** Uh, maybe the seniors or the enterprise liked it, but also had a lot of problems with it. They need to review much more code, not necessarily high quality code.

**[03:01](https://www.youtube.com/watch?v=n991Yxo1aOI&t=181s)** I hear that a lot, and I'm going to show you like, uh, five hundred tweets, uh, a-about it, not really, but, but from some, uh, opinion leaders. And I think that the game changer, uh, moment is when we will move from chat, agentic chat, to actually being able to, uh, and as a spoiler, command, command-line interface, to

**[03:19](https://www.youtube.com/watch?v=n991Yxo1aOI&t=199s)** give commands to, to our agents as if they're like team members and they do end-to-end flow. What is an end-to-end flow? Is something I'm gonna talk about a bit.

**[03:29](https://www.youtube.com/watch?v=n991Yxo1aOI&t=209s)** Uh, and I think like you will see different players in, in different parts of, of this map. Like, I mean, different tools. Let's, let's think about it again. So I think like in the, in the autocomplete moment, we saw first IDE plugins.

**[03:41](https://www.youtube.com/watch?v=n991Yxo1aOI&t=221s)** Again, it's not a game changer. I'm just like going to complete more lines of code, uh, uh, for you. Uh, we liked it. And then, uh, let's rethink how we do coding inside IDE.

**[03:51](https://www.youtube.com/watch?v=n991Yxo1aOI&t=231s)** So we saw IDE forks. And then what's the third wave? Sometimes I hear, uh, forking people. I didn't say that. What I think it actually we're gonna see is like i-- AI across the SDLC, okay?

**[04:03](https://www.youtube.com/watch?v=n991Yxo1aOI&t=243s)** Like being able to do end-to-end poi-- end-to-end, uh, uh, flows that are specific, c-closing a task that is specific in the SDLC, but more importantly, using AI across the SDLC.

**[04:16](https://www.youtube.com/watch?v=n991Yxo1aOI&t=256s)** Again, not in, not only in the IDE, hence how do we do that? Command line, right? It's one of th-those tools. Um, a lot of spoilers. So I think, uh, when we had the aha moment with the, uh, with the autocomplete, the, the next aha moment was, you know, all the hype around vibe coding, and I'm gonna

**[04:32](https://www.youtube.com/watch?v=n991Yxo1aOI&t=272s)** touch about that. And I think the, the next, like thing that I think we're gonna hear about is like, "Hey, I'm really doing one hundred x," choose, choose a number, "ten x, fifty x, one hundred x development, and I-I'm doing that with confidence, not just like vibing through it."

**[04:48](https://www.youtube.com/watch?v=n991Yxo1aOI&t=288s)** I think that, that will be a game changer, uh, uh, moment, uh, for, for us. It means that we totally broke the way, the way we work. We're gonna get to that.

**[04:56](https://www.youtube.com/watch?v=n991Yxo1aOI&t=296s)** So I think like I, I differentiated between... I separated between noobs and enterprise, for example. I think for noobs it mean end-to-end means, for example, that you prompt and get a software, a fully managed software for you, right?

**[05:08](https://www.youtube.com/watch?v=n991Yxo1aOI&t=308s)** We-- I, I guess we're all playing it with, even if you're a developer, you're doing some POCs or some site or being able to do some simple games. But then in the enterprise setup, in the heavy duty setup, then basically what means for us, like AI across the SDLC is reliable, versatile workflows.

**[05:25](https://www.youtube.com/watch?v=n991Yxo1aOI&t=325s)** And when I say workflows, we had a few sessions, amazing sessions. I'm actually like combining them and which is one of, one of the points that were made there.

**[05:32](https://www.youtube.com/watch?v=n991Yxo1aOI&t=332s)** Like, uh, uh, I, I think, uh, Charles makes, m-made a, made a point where an agent is creating workflows and calling them, and then there was a discussion about like workflows and, you know, uh, using agent, et cetera.

**[05:44](https://www.youtube.com/watch?v=n991Yxo1aOI&t=344s)** So I-- when I say workflows, I already mean agentic workflow. Let's, let's, let's move on, like workflow, agent, who cares? Like, uh, like, uh, so it's, it's gonna be combined.

**[05:52](https://www.youtube.com/watch?v=n991Yxo1aOI&t=352s)** And, and I think like in order to do that with trust, uh, y-you need to be able, more importantly, is to have workflows or agents that are related to trust.

**[06:02](https://www.youtube.com/watch?v=n991Yxo1aOI&t=362s)** For example, having really high quality reviewing capabilities, really high quality testing capabilities, being able to do-

**[06:10](https://www.youtube.com/watch?v=n991Yxo1aOI&t=370s)** A variety of jobs to be done that we do as developers in e-end-to-end-ish and high, and high quality. So that will be a game changer. Let's be b-bit more specific.

**[06:19](https://www.youtube.com/watch?v=n991Yxo1aOI&t=379s)** As, as developers, uh, we do a lot of things, uh, not just write code. I took like four parts, which is like I think less than a half to n- of what we do, and, and I, and I think like basically vibe coding was very focused on let's like do initial planning and, and, and write code fast.

**[06:34](https://www.youtube.com/watch?v=n991Yxo1aOI&t=394s)** Like, and, you know, vibe. W-whatever we get, like that implementation or that, we feel it and, and move on. But actually in heavy duty software, we need to do many other things.

**[06:45](https://www.youtube.com/watch?v=n991Yxo1aOI&t=405s)** We need to do, for example, uh, bug fixing, or we need to do refactoring and changing features, et cetera. We wanna move fast without breaking things. So I think we need to have not the, the testing and the reviewing as a, uh, a hindsight, which you can do, like testing and, and reviewing inside IDE tools that

**[07:03](https://www.youtube.com/watch?v=n991Yxo1aOI&t=423s)** are very mature, but not as a hindsight, but at a... rather like really being the, the red team, right? Thinking as a, as a tech lead, as reviewing code and, and having like fitting technology, uh, uh, for that.

**[07:16](https://www.youtube.com/watch?v=n991Yxo1aOI&t=436s)** So if we are able to, to put like AI in each one of those like parts, maybe then w- it will be a game changer. But I think even then, like we already have tools for, for code review, for testing.

**[07:29](https://www.youtube.com/watch?v=n991Yxo1aOI&t=449s)** Shameless plug, we're gonna talk about later, that's what we do at Qodo. We focus being more on the red team. Even though we have tools for the blue, we are focused more on the red team.

**[07:36](https://www.youtube.com/watch?v=n991Yxo1aOI&t=456s)** Still, I don't think it's a game changer, okay? And I, and I think like a first, uh, like a, a feeling of a game changer as I mentioned, not only putting AI across the SDLC, but having workflows across parts of the SDLC.

**[07:49](https://www.youtube.com/watch?v=n991Yxo1aOI&t=469s)** So one semi game changer could be like if we manage to shift left the review and the testing. As, as you write code, then you also get those suggestion and get high quality code, uh, uh, that is already according to your company best practices, and you don't need to wait for the AI review tool to tell you

**[08:07](https://www.youtube.com/watch?v=n991Yxo1aOI&t=487s)** that only after you pushed it, right? But I think like, uh, I think we, we have even a better way to do that, a bit m- more agentic. So let's an- reanalyze th- these four blocks, these four tasks.

**[08:20](https://www.youtube.com/watch?v=n991Yxo1aOI&t=500s)** So, uh, I... instead of having one, like the x-axis, now there's also y-axis. It's executability. If you know the V shape in Wikipedia or whatever, where we're searching now, ChatGPT V shape software development, y-axis executability, uh, x-axis time.

**[08:35](https://www.youtube.com/watch?v=n991Yxo1aOI&t=515s)** So we start with planning, it's not executable. Then we write code. In most cases you're not doing, admit it, like a TDD, okay? So you write, you write your code, and then you write your test.

**[08:45](https://www.youtube.com/watch?v=n991Yxo1aOI&t=525s)** Uh, and m- most cases, and that's executable, but it's not application code, so it's a bit higher. And then, and then you do the review. A game changer is like when we actually manage to take that V and squeeze it and, and have like different workflows and agents talking to each other.

**[09:01](https://www.youtube.com/watch?v=n991Yxo1aOI&t=541s)** And that's why like I had the word MCP and A2A, and I'm gonna get to that later. I, I, I, I'm g- I guess like if you're in this conference you know what I'm talking about, that where maybe there's different agent that are talking to each other.

**[09:11](https://www.youtube.com/watch?v=n991Yxo1aOI&t=551s)** Maybe it's one agent using tools that are able to connect all of these like all, all at once. That, that will be a game changer. So to... and, and to some extent, what it means is that, that, uh, like the game changer moment is when we're looking all of these steps like rigorously and in one holistic, uh,

**[09:27](https://www.youtube.com/watch?v=n991Yxo1aOI&t=567s)** uh, solution. If you like, uh, cloud is, is mature for 10 years, and then Wiz came and said, "We can't put an a- a security application for each part of the cloud, like, uh, or each, uh, uh, n- necessity of, of security.

**[09:41](https://www.youtube.com/watch?v=n991Yxo1aOI&t=581s)** Let's build one holistic, uh, solution for, for, for cloud security." The same thing will happen to us in the game-changing moment for, for, uh, intelligence software development. Zooming out back again to vibe coding with confidence, uh, it, it didn't happen a long time ago when Karpathy, um, wrote about vibe coding.

**[10:00](https://www.youtube.com/watch?v=n991Yxo1aOI&t=600s)** Uh, like y- really like I thought it's like a decade already in AI, uh, years. Uh, and, and the interesting thing, it didn't take too much time, like a month or two, uh, where, where we started, uh, where, where we started seeing pushbacks, right?

**[10:14](https://www.youtube.com/watch?v=n991Yxo1aOI&t=614s)** This is not me, by the way. Uh, and, and, uh, and, and actually just a few weeks ago, the same Karpathy came back and rethought vibe coding. Notice what he's saying, like, "Code I actually and professionally care about contrast vibe code."

**[10:30](https://www.youtube.com/watch?v=n991Yxo1aOI&t=630s)** The same Karpathy, okay? And it's really interesting I think to analyze what he's saying. The first thing he's saying, "Okay, cod- code that I care about, probably heavy duty software or I ha- like the quality, it's maintainable."

**[10:41](https://www.youtube.com/watch?v=n991Yxo1aOI&t=641s)** But l- we are gonna get to that. And then he's, he tries to offer solution. I, uh, I love him. I, um, I mean, like I never met him but, but, uh, y- we all saw his videos, right?

**[10:49](https://www.youtube.com/watch?v=n991Yxo1aOI&t=649s)** Like 15 years ago, 10 years ago. So, uh, he's giving solution, not only like, uh, like being annoying, like, "Okay, no, I said vibe coding, no vibe coding anymore."

**[10:57](https://www.youtube.com/watch?v=n991Yxo1aOI&t=657s)** So first he's saying... the first number one is, is context. He's saying like, "Bring context." N- here he's saying doing it manual, but that's not game changer if now I need to start bringing manually.

**[11:08](https://www.youtube.com/watch?v=n991Yxo1aOI&t=668s)** And then he's giving also two, three, four, five, six, seven. Like this, this is a workflow. He's actually suggesting a workflow. That's a- one of the topics of the three talks that we had now, okay?

**[11:19](https://www.youtube.com/watch?v=n991Yxo1aOI&t=679s)** So now, uh, like this is really important I think, like how do you vibe code with confidence? You need it... y- like you said, with like just vibe coding, probably you don't care about qual- quality.

**[11:30](https://www.youtube.com/watch?v=n991Yxo1aOI&t=690s)** You do care. You need to bring the right context and have workflows, and these workflows can be connected to agent, could be part of the agent, could be part of your flows, and that's what like in the nine minutes or so some, something I'm gonna talk about.

**[11:42](https://www.youtube.com/watch?v=n991Yxo1aOI&t=702s)** Karpathy and others are not the only one. This is just like from a week ago, uh, if you, you know, this, uh, a very, uh, um, great, great person, great material.

**[11:51](https://www.youtube.com/watch?v=n991Yxo1aOI&t=711s)** He's saying like, "AI coding tools are so much less useful on existing large code bases." Okay? He, he's saying that and, and this is differently than compared green f- greenfield work.

**[12:03](https://www.youtube.com/watch?v=n991Yxo1aOI&t=723s)** And it's not surprising because if you have a greenfield work or it's a simple software, code generation is all you need, okay? Like it's magnificent, the tip of the iceberg.

**[12:14](https://www.youtube.com/watch?v=n991Yxo1aOI&t=734s)** Give a prompt You get your software. But when you're talking about enterprise heavy duty software, then there's much more than that. We all know it, right? There is a maintainability, testing, reviewing, et cetera.

**[12:24](https://www.youtube.com/watch?v=n991Yxo1aOI&t=744s)** And shameless plug, uh, well, I am the CEO of Qodo, I have to say, we are looking at that as a holistic, like how can we really bring a game changer moment as if we look on all of this at a holistic approach.

**[12:35](https://www.youtube.com/watch?v=n991Yxo1aOI&t=755s)** That's why, uh, we have m- a multi-agent, uh, architecture. I am not going to go over it one by one because there's one specific thing that I wanted to show.

**[12:45](https://www.youtube.com/watch?v=n991Yxo1aOI&t=765s)** So we have, uh, a tool... Uh, we have a agent that is focused on, let's call it deep research, deep ask in code. And, and then, uh, we have a tool that is specific, that's our flagship for, for code review called Qodo, Qodo Merge.

**[13:00](https://www.youtube.com/watch?v=n991Yxo1aOI&t=780s)** And then finally, we have, uh, like a, a tool that is inside IDEs that enable to shift left, like bring that context, bring that, uh, bring that c- best, best practices that were collected over time.

**[13:13](https://www.youtube.com/watch?v=n991Yxo1aOI&t=793s)** The Qodo Merge tool, the code review tool collects best practices over time, and this, the context that is coming from the Qodo Aware and the best practice coming for Qodo Merge, helping you write a whatever code generation tool you're using or using directly Qodo tool to make sure that that's in high quality.

**[13:30](https://www.youtube.com/watch?v=n991Yxo1aOI&t=810s)** But recently, like 20 minutes ago, uh, we released also a, a CLI tool, and that is meant to help you with the workflow parts. The workflow is already integrated into our solution, but this like really, uh, a workflow on, on steroids.

**[13:48](https://www.youtube.com/watch?v=n991Yxo1aOI&t=828s)** There's another thing very important that is coming out in two months and stay tuned, follow us, whatever, any platform that, that you want. I kind of like, uh, didn't wanna show it right now.

**[13:57](https://www.youtube.com/watch?v=n991Yxo1aOI&t=837s)** So CLI tool. Why? I hope like I gave enough like hints, um, and, uh, so far, and the main reason is putting AI to work across the SDLC. And I remind you that starting five minutes ago, you can go download it and play with it.

**[14:11](https://www.youtube.com/watch?v=n991Yxo1aOI&t=851s)** It's a soft launch. Uh, we're gonna announce about it more deeply like in, in, in a, in a couple of weeks. So interestingly, who, who saw Simon's like, uh, talk?

**[14:19](https://www.youtube.com/watch?v=n991Yxo1aOI&t=859s)** Like he's magnificent. What? Some people didn't? Okay. So please go. Uh, go out of the room, I mean, and, uh, and then come back after and watch onli- uh, uh, online later.

**[14:30](https://www.youtube.com/watch?v=n991Yxo1aOI&t=870s)** And it's amazing, like when he wanted to demonstrate something, did he open like one of the IDEs? He did not. Like, everything he did was with, with a CLI tool.

**[14:40](https://www.youtube.com/watch?v=n991Yxo1aOI&t=880s)** Like that's... If you are a developer, like that's idea that you can run it in the background, you can run it in different workflows, you can make workflows. That's part of what I'm, what I'm going to show you.

**[14:50](https://www.youtube.com/watch?v=n991Yxo1aOI&t=890s)** And, and basically with, with Qodo, uh, the CLI tool, which is live, uh, live here, uh, then I can, for example, chat with it. And very interestingly, that is ver- quite...

**[15:02](https://www.youtube.com/watch?v=n991Yxo1aOI&t=902s)** Like there are a few tools that we talked about before that you can do that, but interestingly, you can call agents. For example, I can call the, the Explain agent.

**[15:09](https://www.youtube.com/watch?v=n991Yxo1aOI&t=909s)** It's a dedicated agent. Uh, due to lack of time, I'm not gonna show that. I'm gonna show something else. So how does... How did we, uh, made this Explain agent?

**[15:18](https://www.youtube.com/watch?v=n991Yxo1aOI&t=918s)** You can actually, with Qodo the agent, you can make other agents, and soon I'm gonna show you how you also create workflows and things like that. So basically, I can go and ask it if the internet works, uh, well enough.

**[15:31](https://www.youtube.com/watch?v=n991Yxo1aOI&t=931s)** Uh, you can go and ask it, "Please create an agent with this goal." And, and by the way, you can, uh, uh, like give much more information than what I'm doing right now.

**[15:40](https://www.youtube.com/watch?v=n991Yxo1aOI&t=940s)** I'm asking for it to create a review agent. Okay? If the internet works, it's, it's gonna start working. It's initializing. MCP is gonna search what it can do, what it cannot do, and it...

**[15:51](https://www.youtube.com/watch?v=n991Yxo1aOI&t=951s)** now it's, it's going to work for, for a few minutes, okay? Like if I would ask you to do it, you would do it, take it in two hours.

**[15:56](https://www.youtube.com/watch?v=n991Yxo1aOI&t=956s)** So let's give it two minutes. Meanwhile, I'm going to, to progress and, and, uh, and, and tell you that the... I think one of the interesting things, uh, uh, about it, it- it's working.

**[16:06](https://www.youtube.com/watch?v=n991Yxo1aOI&t=966s)** So one, uh, most agents, like I- I can't s- think of n- of n- of one that won't, would have tools. Uh, for example, the Qodo Cover agent. Uh, by the way, we have an open source for Qodo Cover.

**[16:20](https://www.youtube.com/watch?v=n991Yxo1aOI&t=980s)** Uh, it's a tool that automatically, uh, generates coverage, coverage. Uh, it i- increases the coverage, automatically increases coverage, but you don't need anymore to go download this open source, et cetera.

**[16:32](https://www.youtube.com/watch?v=n991Yxo1aOI&t=992s)** You just get it as part of the, uh, uh, was as one of the agent. Okay? So, uh, but if you do wanna play with the open source, et cetera, it's, it's, it's fully open source.

**[16:41](https://www.youtube.com/watch?v=n991Yxo1aOI&t=1001s)** Okay. Back, back to my point. I can go and call Qodo Cover, which uses different tools. For example, it uses tools related to coverage reports. Uh, and, and you...

**[16:49](https://www.youtube.com/watch?v=n991Yxo1aOI&t=1009s)** I can look what I can do in a command line. I can tell it, "Dump all the logs somewhere." Right? How do you do that with an IDE plugin?

**[16:56](https://www.youtube.com/watch?v=n991Yxo1aOI&t=1016s)** You can, but y- you need to hack it. Hack it. But the interesting thing, what can we do with command lines? And many here are, are developers. You can pipe, you can pipe, uh, uh, tools together, agents.

**[17:07](https://www.youtube.com/watch?v=n991Yxo1aOI&t=1027s)** Uh, you can pipe like, uh, uh, uh, workflows, et cetera. So I wanna run Qodo Code, generating code. I then wanna run the cover that like, you know, incr- increase the coverage testing.

**[17:18](https://www.youtube.com/watch?v=n991Yxo1aOI&t=1038s)** Maybe the code will generate a few tests, but I have an agent that is specializing in, in increasing coverage. And then I want the review agent that is now cooking and finished.

**[17:26](https://www.youtube.com/watch?v=n991Yxo1aOI&t=1046s)** Uh, um, and I'll, I'll go back to it in a, in a minute if I have time. Now, this is not no agent to agent communication. I did a pipeline.

**[17:34](https://www.youtube.com/watch?v=n991Yxo1aOI&t=1054s)** I just passed the result. But what if we can... And, and, and before I exemplified with MCP, but what if we can invent a command line for A2A? So those agents are, will run in parallel as you go, and they will have some communication, uh, between them.

**[17:51](https://www.youtube.com/watch?v=n991Yxo1aOI&t=1071s)** So I actually have to say that yesterday we had like a 20, uh, 50, uh, like people like, like those that you had, uh, we... The ta- uh, speakers and I ask who is using A2A.

**[18:02](https://www.youtube.com/watch?v=n991Yxo1aOI&t=1082s)** Uh, no one is using it, so it's still a way to go. But this is an exam- Oh, yes. Uh, come talk to me later so I will know one person.

**[18:09](https://www.youtube.com/watch?v=n991Yxo1aOI&t=1089s)** Great. Thank you. So- Uh, uh, and then I'll edit all the posts. Uh, I know one person and, and, uh, and, and... But, but we're getting there. Okay? This is an example.

**[18:18](https://www.youtube.com/watch?v=n991Yxo1aOI&t=1098s)** You need multiple agents. You need A2A. You, you would want to use it if you want discover- discoverability between agent or handshakes. So this is a good example if you have many agents, and you can run them in the background, et cetera.

**[18:31](https://www.youtube.com/watch?v=n991Yxo1aOI&t=1111s)** So in this case, the agent finished, and I have the definition, uh, I have the definition of the, of the agent, uh, over, over here. Uh, it's called Merge Agent, and you can see like w- w- like all...

**[18:43](https://www.youtube.com/watch?v=n991Yxo1aOI&t=1123s)** Everything, the instruction that was made for it, uh, like what tools it is, it is using. Um, I'm gonna add one that, uh, sometime. I wanna be very clear it's there.

**[18:52](https://www.youtube.com/watch?v=n991Yxo1aOI&t=1132s)** And by the way, it also has like a, a output schema. I'm gonna remove that, move that for a second, okay? And then I can go back, uh, and, and just call it.

**[19:03](https://www.youtube.com/watch?v=n991Yxo1aOI&t=1143s)** It was called Merge Review. Uh, Qodo Merge, uh, Review Agent. It was just generated a minute ago, and it will review. Uh, I didn't give it any... You see that there's a parameter automatically created like, uh, uh, uh, that, that, uh, uh, I can tell it what to review, et cetera.

**[19:21](https://www.youtube.com/watch?v=n991Yxo1aOI&t=1161s)** Give instruction. It's very flexible, but I didn't. Uh, okay. So, uh, I'm almost lack of time, so I won't, uh, show you, but what I, I just will tell you that basically I can tell it to use best practices from the organization, important for vibe coding with confidence, and I can also tell it to have some success

**[19:37](https://www.youtube.com/watch?v=n991Yxo1aOI&t=1177s)** or, or, or failure criteria to know that something happened well or not. For example, if it managed to get some coverage. Okay? That's how you work with, with confidence.

**[19:48](https://www.youtube.com/watch?v=n991Yxo1aOI&t=1188s)** Um, yeah. And you can connect things to pre-commit, post-commit. Again, everything you can do, you can do automatically. Very interestingly, and, and with that I'll almost reach the end.

**[19:59](https://www.youtube.com/watch?v=n991Yxo1aOI&t=1199s)** Very, very interestingly, you can say the CLI tool is very lame.

**[20:05](https://www.youtube.com/watch?v=n991Yxo1aOI&t=1205s)** But notice... Did you notice what, what Simon did? He used the CLI, but eventually checking content he, he used different interfaces. So you can, from the CLI itself, automatically generate interfaces that are fitting for your task, and one of those, for example, is a interface for, for code review.

**[20:25](https://www.youtube.com/watch?v=n991Yxo1aOI&t=1225s)** So who cares anymore about IDEs when you can have flexible IDEs? And with that, I'll finish, and I'll just tell you that I think we're going into a future where we're gonna have swarm of agents, each one specializing and having different credential, different, uh, best, best practices, et cetera.

**[20:41](https://www.youtube.com/watch?v=n991Yxo1aOI&t=1241s)** And, uh, and, and it's coming really fast, 2025, 2026. Thank you. [clapping] [upbeat music]
