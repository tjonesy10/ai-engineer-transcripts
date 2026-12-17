---
title: "Stateful Agents — Full Workshop with Charles Packer of Letta and MemGPT"
video_id: "E0k9Ppq6yXY"
url: "https://www.youtube.com/watch?v=E0k9Ppq6yXY"
upload_date: "2025-04-19"
date_precision: "exact"
duration: "1:19:34"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 16103
---

# Stateful Agents — Full Workshop with Charles Packer of Letta and MemGPT

[Watch on YouTube](https://www.youtube.com/watch?v=E0k9Ppq6yXY) · uploaded 2025-04-19 · 1:19:34 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/E0k9Ppq6yXY-stateful-agents-full-workshop-packer-letta-memgpt))

## Transcript

**[00:10](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=10s)** So today I'm gonna be going over a workshop, so there is, like, an interactive component. I think you can probably get a lot out of this talk just by watching, but if you do want to participate, um, you're gonna probably wanna install Docker on your laptop if you don't already have it, and then you're gonna wanna pull

**[00:24](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=24s)** this Docker image. Uh, if you do this, it should be very easy to follow along. There's also a notebook in the channel, it's called, I think, like, workshops-letta, and you can just hop over to the-- I think I also made, like, a tiny URL for it.

**[00:38](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=38s)** Um, but if you hop over to this link, this is, like, the notebook I'll be running over for maybe, like, the first thirty minutes. And this notebook is kind of like a client, and the client needs to run against the server, and the Docker image is what would be the server in your case.

**[00:50](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=50s)** Um, so again, I'll leave this up for a few seconds. This is basically where you're gonna go get the notebook.

**[01:00](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=60s)** And then-- And I believe this is also in the, in the Slack channel.

**[01:06](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=66s)** And then, yeah, the main thing you're gonna wanna do if you wanna follow along and you have Docker installed is, like, do docker pull. Um, I guess, like, a quick show of hands, like, how, how many people here have Docker installed on their laptops?

**[01:16](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=76s)** So, uh, okay, sweet. Yeah, most of us. Okay, great. Um,

**[01:23](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=83s)** okay. Does anyone need a few minutes or anything? Um, I guess the people who do want to kind of follow along, just make sure to check out the workshop channel.

**[01:30](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=90s)** Um, and of course, this is recorded, and then all the materials will be online, so it'll be very easy to kind of follow along later as well.

**[01:37](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=97s)** Yeah, so I believe the title of this workshop was, um, like, Agent Memory: The LLMOS. Uh, I think maybe a better title for the workshop is Stateful Agents. So I think you've probably heard a lot about agents, um, over the course of this conference.

**[01:51](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=111s)** As-- I also would like to poll the room, like, how many of you, if you think you were asked today to give, like, a bit-- a concrete definition of an agent, would be, like, pretty com-comfortable in what you, what your definition is?

**[02:01](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=121s)** Okay. Yeah. So despite hearing, you know, a l- a lot about agents over multiple days, it's still pretty hard to define. I think this is kind of a problem that's become much worse over the past year, and I think that's why it's kind of useful to maybe, like, sharpen our definition of agents.

**[02:16](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=136s)** So I like this term stateful agent. Um, I think stateful agent actually is kind of what agent meant before, you know, the LLM era. And I think these days, I think a, a very common definition for agents is it's like an LLM that's taking actions in a loop, right?

**[02:30](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=150s)** And I think that kind of, that kind of works, but it also misses a really big, um, part of that process, which is that when you run the loop, it's a closed loop and the agent gets updated.

**[02:41](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=161s)** And it turns out that, you know, in this new wave of AI, the fundamental unit of compute we're using for AI is stateless. It's not, you know, a, a recurrent neural network.

**[02:50](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=170s)** It's not an SSM. It's a transformer. And a transformer inherently is like a stateless machine, so that means that when you close the loop, you have to have some sort of mechanism for updating the state.

**[03:00](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=180s)** And, you know, traditionally, like, when agent was defined back in, like, the RL days or, like, back, you know, before P-LLMs, I don't think this really was that big of a distinction to make, like, stateful versus not stateful agents.

**[03:12](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=192s)** But I think because LLMs are stateless and that's, like, what everyone is using for A- for AI now, um, it's a pretty important distinction. So hopefully by the end of this talk you kind of understand what stateful agents mean and you probably agr-- hopefully agree with me that, um, statefulness or memory is actually probably the most important

**[03:26](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=206s)** thing to solve if we actually want to get, you know, if you want 2025 to be the year of agents, or if you want agents to actually deliver around any of the hype.

**[03:37](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=217s)** Yeah. So when I talk about statefulness, I think statefulness is pretty synonymous with memory. Um, and I think that's because LLMs effectively have no memory. They just have the memory that's in their weights, and then they have what's in the context window.

**[03:49](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=229s)** Um, so, like, memory and state context, these are all kind of synonyms with LLM AI or, like, LLM-driven AI. And humans are, of course, stateful. So humans, they form new memories, they learn over time, and LLMs don't.

**[04:01](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=241s)** So any of the learning you're gonna do is gonna have to be done by you, the user of the LLM, or by the framework. Um, but it has to be done by somebody.

**[04:09](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=249s)** And traditionally, you know, in the past few years, I think by default, this just means appending to a list, right? And I think for workflows and, like, stuff we were playing around with from twenty twenty-two to twenty twenty-four when not a lot of people necessarily cared about, like, making money, um, or doing useful things with agents, that

**[04:22](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=262s)** was okay. But I think it becomes a very big problem when the only mechanism you have to handle state when you're actually trying to use agents to do useful things is kind of appending to some sort of list and a list that's, like, held in Python process memory or, you know, in, uh, like a Node.js process.

**[04:40](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=280s)** So the, the natural question is, if we have LLMs and LLMs are stateless, and basically the main thing we want to get out of state is we want to have human-like intelligence, that means learning.

**[04:50](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=290s)** So how do we actually do that? Um, is how many people here have, like, heard of MemGPT? Um,

**[04:56](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=296s)** okay. Yeah. So before I was, you know, doing a startup, Letta, I was a PhD student at Berkeley, and, you know, the, uh, ChatGPT stuff happened in the middle of my PhD, which is kind of like, um, interesting because it meant that, like, most people doing research kind of pivoted their research entirely.

**[05:09](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=309s)** Um, so in the few years of my PhD post-ChatGPT, I was really focused on memory and agents, and I wrote this paper called MemGPT with a bunch of my colleagues and some of my o-coworkers now at Letta.

**[05:20](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=320s)** Um, and this is really talking about, like, a memory management system for LLMs. So if LLMs can't-- if they need some sort of memory management and the de facto way we do this is, like, a human appends to a list, well, if you believe LLMs are gonna get better and better and better, shouldn't this be done by

**[05:35](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=335s)** another LLM? Like, shouldn't the AI do the management for the-- Shouldn't AI do the memory management for the AI? So when we called, like, this a me-- an LLMOS, we were really referring to, like, a memory management system.

**[05:47](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=347s)** And this is effectively, like, a very high-level graph or a high-level figure of what I, what I mean by, like, statelessness versus statefulness. On the left is basically what most people do.

**[05:58](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=358s)** Um, you know, you kind of have a context window. The context window is pretty loosely defined. It doesn't necessarily- Uh, it's not broken up into very distinct pieces. It's not tied to any state in a database per se.

**[06:07](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=367s)** This is just something that's held in process memory, and you're, like, appending to it over time. Um, this is what happens if you use LangChain, like, in the LangChain buffer memory, and you're like CrewAI is look at it and get buried really deep in the code base.

**[06:17](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=377s)** And this is actually, you know, often why you need tracing software or, like, observability. Observability kind of exists as a category because we have this black box of tokens that just gets shoved into the LLM.

**[06:26](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=386s)** And statefulness or, like, stateful agents, and the, the key thing we're trying to do is understand that, you know, what's in the context window, if we have a machine assembling it, there's some-- that means there's some sort of, like, context compilation problem, where there's an optimal way to arrange the context window of an LLM, and that context

**[06:44](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=404s)** comes from state. The state can be kind of, uh, very large, much more than can ever fit in the context window. And this is basically what you do if you're a power user of ChatGPT or a power user of Claude, you're doing this yourself, right?

**[06:56](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=416s)** You're kind of like con-compiling the context every time you start a new chat. Because I think a lot of us, you know, probably have experienced, like, having a chat that goes, like, way too long, it starts to derail, and then you have to redescribe everything you were doing back to ChatGPT.

**[07:08](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=428s)** It's, like, a pretty painful experience. Um, so can we basically automate this with a machine?

**[07:14](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=434s)** So yeah, uh, taking a step back, like, why do we even want stateful agents? Like, why are agents we have today not enough? Like, why is the e-- why is the current, like, paradigm of LLM-driven agents, like, not good enough to reach, let's say, like, AGI or, like, some, like, AI we see in science fiction?

**[07:30](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=450s)** I think the main problem is that agents we have today, they just can't learn from experience. Um, or the way they learn from experience is extremely limited. And I think

**[07:38](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=458s)** if you're just running, like, workflows, um, you might not notice this, so you might-- it might not really be a big problem. But I think if you're trying to build, like, assistants, companions, co-pilots, this becomes, like, pretty evident.

**[07:50](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=470s)** Um, so imagine if you have some sort of chatbot. So this is a, a direct screenshot from, like, the MemGPT paper. Um, but you have an AI and a user, and the AI, you know, it say-- it can see that it's February fourteenth, so it wants to, like, ask the user what they're gonna be doing on Valentine's

**[08:04](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=484s)** Day because they have stored in their memory some recollection that the user's boyfriend is James. So the, the AI asks like, "Oh, hey, how's James doing? Do you have any special plans today?"

**[08:14](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=494s)** And, you know, the user says, "Actually, you know, James and I broke up." Um, so it's obviously a very, very bad mistake by the AI, but maybe it's, like, kind of unavoidable.

**[08:22](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=502s)** Um, but you see the AI here, if it has some notion of, like, a permanent read/write store, it should do something like transact that, you know, James is no longer the boyfriend, James is the ex-boyfriend.

**[08:34](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=514s)** Um, and if you don't do this kind of thing, and you run your agents for long enough, and you just do, like, recursive summarization, or if you just have, like, a really long context model, you're inevitably gonna make some mistake where you tell, you know, you tell the user something about your boyfriend James, and that's, like, a

**[08:48](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=528s)** devastating error if you're trying to build, like, a consumer app, right? Um, and it's also something that just a human would never do. I think, like, humans, something like this would get, like, written to your quote-unquote, "core memory" very aggressively.

**[08:59](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=539s)** I think the other reason you want statefulness and learning, um, I think many of us here maybe, like, kind of work companies, and we're trying to, like, use agents to make money or, like, drive value, you know, for shareholders or whatever.

**[09:10](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=550s)** Um, but at com... the big difference between consumer and enterprise is obviously data. Like, enter-enterprises have much more data than could ever fit into, like, Gemini ten million tokens, right?

**[09:20](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=560s)** Often, like, per user, you have more than ten million tokens. So how do you actually, like, learn from that data? So you, you-- you can kind of think of there being, like, another training phase after the post-training-- like, during post-training, right?

**[09:32](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=572s)** You train the model, and then now the model is deployed into your enterprise, and the model should kind of learn about your company, right? And that's kind of like training again, but it's not training into the weights, it's training, like, into the in-context memory.

**[09:44](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=584s)** Um, so stateful agents naturally kind of, like, encompasses this concept. And this is, like, pretty useful if you're trying to build this stu-this kind of stuff inside of companies.

**[09:53](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=593s)** And yeah, again, like, really, the reason I was kind of inspired to work on, like, the MemGPT stuff, and also the reason that I'm really excited to be doing the work I'm doing at Letta, is because I'm very interested in just AI and making AI that is very human-like.

**[10:07](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=607s)** And clearly, there is some very serious deficiencies with the current it-iteration of LLM agents. Um, they're not very human-like, especially with respect to how they deal with memory.

**[10:17](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=617s)** Yeah, so I covered this already. I think this is, like, a tweet I saw a few weeks ago or something. I thought it was pretty funny. Um, but I think, you know, if you all use ChatGPT in this room here, it's probably, like, a pretty universal experience.

**[10:26](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=626s)** You kind of have a, a conversation that goes on too long, and then, you know, you feel very devastated because you're now gonna have to mentally context compile again to, like, redescribe to ChatGPT what's going on, or, like, Claude or whatever you're using.

**[10:40](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=640s)** So the promise of stateful agents, um, there's actually a lot of promise just in product, right? I think if you actually have true statefulness, then that means that, you know, this sort of experience shouldn't happen.

**[10:49](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=649s)** There shouldn't be any derailment. So you shouldn't have, you know, like a Claude instance going haywire. Um, and actually, you should have the opposite happening. Like, the, the experience should get better and better and better over time as the AI kind of learns more and more about you.

**[11:02](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=662s)** And this is, you know, kind of like maybe the promise of ChatGPT memory. Um, but, you know, I, I don't think any of that stuff is really working that well.

**[11:08](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=668s)** And of course, I think when you don't-- when you no longer just, like, shove stuff into a context window, when instead you're kind of really, like, creating me-- human-like memory constructs, uh, I think the behavior of the agents just becomes more human-like.

**[11:22](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=682s)** You have the same kind of, like, fuzzy memory that a human has. You have the same kind of forgetfulness, but you also have the same kind of recall.

**[11:29](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=689s)** So in today's workshop, I think it's kind of gonna be split into two parts. I think the main thing we're doing at the front is a notebook. And of course, like, you don't-- you can just watch.

**[11:37](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=697s)** Um, but if you want to, you can follow along in the actual I-- the, uh, the Jupyter notebook file. And the goal of that notebook will just be to, like, lay out the basic ideas, um, behind this sort of, like, context management system in an LLM.

**[11:51](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=711s)** And at a very, very high level, you know, if I had to describe it in one sentence, it's just that you make an LLM, either the main LLM or, like, the subconscious memory system LLM, just aware of the context problem.

**[12:01](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=721s)** You kind of can just describe to it in English, a, you are an LLM, and you have a context window of, like, 128K tokens, and I will let you know when you reach a hundred K tokens, and you're gonna have to, like, manage memory with these tools.

**[12:12](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=732s)** So it's all centered around tool calling. Uh, and I think centering around tool calling is actually very effective because LLMs are getting better and better and better at tool calling.

**[12:18](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=738s)** Um- And the second part of this workshop is going to be, um, kinda like building these th- b- building the stateful agents in, um, the Letta framework, and then also like the front-end ADE.

**[12:30](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=750s)** So I think if you're very interested in kind of like no-code stuff, I think this is pretty interesting because they-- we're all very, very familiar with the paradigm of the playground, right?

**[12:40](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=760s)** It's like ubiquitous. Every single AI company has their own playground. But I think once statefulness and like stateful agents become the dominant paradigm, which I'm pretty sure they will, um, then I think you're gonna ha-- there's gonna be a new iteration of the playground.

**[12:54](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=774s)** And th-the ADE that we built, I think that's our best guess as to what that experience will look like. But I'm sure, like everyone in this room who's worked very-- who has like spent a ton of hours with LLMs, you probably have a very strong opinion too on what that experience will be like.

**[13:06](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=786s)** Like what happens when, you know, ChatGPT is no longer-- like it, it no longer has like a history bar on the side, and instead it's like a unified experience.

**[13:15](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=795s)** Like what is the correct UX for that? What's the correct DX? Um, and then if it's not a consumer app like ChatGPT, if it's a devel-developer tool, like what do you as a developer want to see from your agent?

**[13:24](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=804s)** Like, you probably wanna see all the way down to the context window.

**[13:29](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=809s)** So I said this at the beginning, I don't think any-anyone necessarily walked in, uh, midway. So if you're going to follow along, you're gonna wanna download Docker on your computer.

**[13:36](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=816s)** I think most of the people in this room have Docker on their computer. You can do this with pip, but Pip is pretty terrible at package management, so you might like hit a bug.

**[13:43](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=823s)** Um, and yeah, I already covered this, but if you're interested in any of the ideas that I'm going over in the initial notebook, they're basically just strongly distilled versions of the ideas from the MemGPT paper, um, like reduced to their like most simple, um, yeah, their, their most simple components.

**[13:59](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=839s)** But if you're like interested in this more in like a research capacity, you can also just read this paper.

**[14:06](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=846s)** Okay. And yeah, we're gonna be doing this in Python. Um, I guess like how many people in this room have used Python as their main language versus... Okay. And I imagine like that everyone else is TypeScript or something.

**[14:20](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=860s)** Yeah. So basically what we're gonna be doing is Python, but Letta the, um, server is not-- oh, maybe Go or [laughs] Rust. Okay, yeah. Yeah. So we, we don't have a Go or Rust SDK, but we have a TypeScript SDK, and then we also have a REST API.

**[14:34](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=874s)** And actually our Python SDK and TypeScript SDK are just like programmatically generated off the REST API.

**[14:39](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=879s)** Okay. So I-I left this on the screen a little bit earlier, um, to kinda like preempt any pauses here. So I, I might just like continue on. Um, and yeah, these are-- these links are all in the channel, like workshops-letta on the, the shared Slack.

**[14:58](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=898s)** Okay. Yeah. Let me hop over. Oh, and I think we-- because this workshop has a reasonable amount of time allotted to it, um, I'm very open to like pausing for questions and stuff.

**[15:11](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=911s)** So if anyone has any questions, please just raise your hand, and I can pause. And then if we're just going too slow, we can fix that later.

**[15:19](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=919s)** Yep. Okay. Questions. Um, all right. So yeah, I guess how many people are actually gonna attempt to follow along?

**[15:37](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=937s)** It'll be useful for reference. Okay, a decent amount of people. So I'll try to, yeah, definitely, uh, raise your hand or something if something's going terribly wrong and you're not able to follow.

**[15:47](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=947s)** Um, let me boost the... Okay. Is-- Let me know when the font is large enough. Is this large enough for the people in the back to, to read?

**[15:56](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=956s)** Okay, great. And... All right. Okay. So if you ran the-- if you did the docker pull, um, the next thing you're gonna wanna do to be-- to

**[16:21](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=981s)** start this entire, uh, notebook session is you're gonna wanna start the Letta server. So if you were using Docker, the way you're gonna do this is run this docker run command.

**[16:28](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=988s)** I'm realizing now that this is not-- Oh, this is, this is in-- You can copy-paste this out of the GitHub, um, the GitHub link, but I'll also post it in the Slack.

**[16:38](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=998s)** Yeah. And then if there is a free endpoint that's live, so you don't actually need to have these keys. Um, so you can just run this and it will-- you'll be able to run the demo fine.

**[17:02](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1022s)** Okay. And then once you run it, you'll basically see the server kick off in the background.

**[17:09](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1029s)** Yeah, so while people-- I'll, I'll give everyone like a minute to do that, and while everyone is kinda kicking off their servers,

**[17:17](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1037s)** might also just show you kind of a diagram of what's going on here.

**[17:24](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1044s)** Yeah. So basically the way this whole stack works is Letta is like, it's an open source stack. Um, it's basically FastAPI, Postgres, and Python, um, in the middle, like Python logic.

**[17:36](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1056s)** So in that Docker container, like it's exposing an API that's actually like very, you know, pretty robustly documented. You can like look at our API reference here. Um, and the API is how you interact with all your agents.

**[17:48](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1068s)** So if you're using the Python SDK, it actually just, you know, goes over the, the REST API, and you basically build your agent applications on top of this API.

**[17:57](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1077s)** So this actually looks very similar to like the chat completions API. It's just like s-session-based, right? Uh, so you don't have to provide the entire, the entire conversation history every single time you interact with an agent.

**[18:09](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1089s)** So we'll see that kind of immediately in the notebook as well. Okay. So I, I assume everybody who's following along has gotten the, the thing to launch. Um, is there...

**[18:18](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1098s)** Okay. What does it say?

**[18:19](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1099s)** It says that there, there's a directory that doesn't exist. Do I need to create that?

**[18:24](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1104s)** Um- Oh, yeah. Can you do, like, a kind of mkdir on that directory?

**[18:30](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1110s)** Okay.

**[18:32](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1112s)** Did anyone else get that directory doesn't exist problem?

**[18:34](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1114s)** Can you send the, the Docker command to the channel again? Because I, like, now I just can't see it.

**[18:39](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1119s)** Okay. Do you-- So are you able to see this here?

**[18:44](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1124s)** Oh, no, we did one. Yeah.

**[18:46](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1126s)** Okay, yeah. So it's-- Let me...

**[18:49](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1129s)** Is there a chance? Yeah, that fixed it.

**[18:58](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1138s)** Okay, great. All right, any other problems? Does everyone have a server idling now on their laptop? Great.

**[19:05](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1145s)** Okay, so now that we started the server, um, now we can kinda, like, start running the notebook. So this part is basically

**[19:14](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1154s)** you're gonna go to this, go to this channel, click on this link. You're gonna see a README, and the README has all the commands. So I'll, I'll kinda, like, go one by one and paste these commands into the workshop channel.

**[19:25](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1165s)** Which channel is workshop then?

**[19:27](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1167s)** It's, uh, workshops-letta. Yeah. Okay, so you need to basically clone the repo.

**[19:40](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1180s)** Once you clone the repo, just cd into the specific example.

**[19:52](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1192s)** Now, I'm, I'm assuming everyone's using Docker, so I'm just gonna kind of ignore that. Um,

**[20:00](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1200s)** okay. And ideally, everyone has Python installed on their laptop, hopefully.

**[20:29](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1229s)** Yeah, and then once you run that Jupyter Notebook command, um, all you need to do is just double-click on the notebook here, if you're not familiar with, um, Jupyter.

**[20:39](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1239s)** Uh, it should automatically, like, open a browser tab that should have this, and then you just, like, double-click, and it'll open the notebook.

**[20:50](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1250s)** Okay, so among the people who are following, who is a little still not to this notebook stage yet?

**[20:57](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1257s)** Okay, yeah.

**[20:58](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1258s)** I have to install Jupyter, so it's taking a while.

**[21:00](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1260s)** Oh, okay, yeah. No problem. Okay, no other issues? N-nothing on fire yet?

**[21:09](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1269s)** Okay, cool. All right, how's that Jupyter looking?

**[21:27](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1287s)** I installed it.

**[21:29](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1289s)** Okay. Okay, so everyone has this notebook up who is intending to follow along? Great. All right, so yeah, if you're not familiar with notebooks, you basically just execute them cell by cell.

**[21:42](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1302s)** Um, I mean, number-- the first thing you're gonna have to do here is, like, import the client. So again, this is a little bit different from some other frameworks you're familiar with.

**[21:52](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1312s)** Like, I assume everyone here has, like, used LangChain before probably or heard of it, um, well, like CrewAI, AutoGen, um, Pydantic, uh, AI, things like that. So I think among those frameworks, there's a pretty big distinction with Letta, in that Letta is like a server-client process.

**[22:08](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1328s)** And a big part of that is because the agents are intended to be stateful and, like, persist indefinitely. So it's very hard to, like, persist things indefinitely if you're kind of holding everything in application state, as opposed to having, like, a server that's a centralized source of truth.

**[22:21](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1341s)** So we basically run the server on the left. Um, we connect to the client. You know, you can actually park the server anywhere you want because it's a Docker image.

**[22:27](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1347s)** You can, like, run this in the cloud. It's very easy to, like, drop it on Kubernetes or something. In this case, it's running on our laptop, so we just need localhost and the default port.

**[22:35](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1355s)** So the first thing we're gonna do is create an agent. So I wanna make sure that everyone can, like, execute this cell, so I'm gonna execute it one more time.

**[22:43](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1363s)** And you saw, like, my server kind of fired off on my left. Um,

**[22:49](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1369s)** yeah. So I'll, I'll kinda walk everyone through the code here. So basically, you know, with chat completions, which I assume everyone's familiar with, the paradigm is you create the agent in memory, and then you kinda, like, pass the whole agent off to the server and ask, like, you know, complete the state, complete, like, this one more message

**[23:07](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1387s)** in my, in my message history. Instead in Letta, we, we first create the agent, and then once we, we create the agent, we have a handle for it. And once we have that handle, we can kinda send it messages, and we never have to send it the full state.

**[23:17](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1397s)** We don't have to track that anymore. We just send individual messages. So

**[23:23](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1403s)** the, the main components of memory in a Letta agent is just memory blocks. So these are just strings. Um, in this case, you know, we're doing something pretty simple and stupid, like the human's name is [REDACTED:username] the [REDACTED:username], um, and then the persona for the agent, uh, we're just using that my name is Sam, um, this AI.

**[23:40](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1420s)** And this is all arbitrary. The only things that these handles are useful for, actually, is for the agent to edit these own handles or edit the values in these handles.

**[23:48](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1428s)** So as we'll be able to see later in the notebook, the agent can actually go in and, like, rewrite its own memory. So if the agent, you know, decides that I like ice cream or I like vanilla ice cream, it can write to its memory block, you know, "I'm no longer just Sam the AI.

**[24:00](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1440s)** I'm, like, Sam the, uh, the AI that likes vanilla ice cream." Right? Or if, you know, [REDACTED:username] the [REDACTED:username] says, "I broke up with my girlfriend," um, or my-- "I, I broke up with my boyfriend James," you know, the, the AI can actually use this handle to go in and edit this block of the string and say,

**[24:16](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1456s)** you know, "The human's name is [REDACTED:username] the [REDACTED:username], and they also broke up with their boyfriend James."

**[24:21](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1461s)** Yeah, go ahead.

**[24:21](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1461s)** I have a quick question. So what's the difference between persona and human?

**[24:25](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1465s)** Mm-hmm. Yeah, so- It's-- there's really no difference under the hood. These are all just strings that have references. Um, but if we look at the system prompt, I'm gonna dump the system prompt a little bit later.

**[24:37](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1477s)** We did, in the system prompt, write some stuff about the human and the persona, that the human block is meant for, like, the user interacting with the agent, and the persona is meant for the agent to kind of adapt this interaction style, right?

**[24:48](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1488s)** So there's kind of like a base agent, and then the base agent gets further mutated by this persona. Yeah. Okay. Any other questions about anything here? Um, the, you know, here where you would-- if you're using OpenAI or something, you'd do openai/, like, GPT-4, but we're just using a free endpoint.

**[25:04](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1504s)** Um, one thing that we'll get into a little bit later is that in Letta, because the entire premise of the, like, runtime is that it's a context management system, so it controls the context window, it's actually very easy to artificially, uh, cap the context window length.

**[25:18](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1518s)** So you can have agents that basically will never send a payload over ten K tokens, let's say. I mean, that's actually very common in enterprise settings where you're running, like, a workflow for a very long period of time.

**[25:26](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1526s)** It's getting longer and longer and longer. Like, something you'll hear from a lot of companies that use Sonnet, for example, is, like, "How do I prevent my payload from creeping up to two hundred K," right?

**[25:34](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1534s)** Because if you hit two hundred K, you're waiting, like, minutes on a response, right? Whereas, like, even ten K tokens, I think on Sonnet you'll wait, like, ten-ish seconds or something.

**[25:41](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1541s)** Um, in many cases you kind of wanna, like, cap the context window to be really short, like, four K, but then you also want the agent to, like, not have any perceived loss of memory.

**[25:50](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1550s)** You want it to kind of, like, keep-- retain its memory over time.

**[25:54](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1554s)** Okay, so let's actually, like, yeah, message the agent. Um, there's a link here that I will-- this is what we'll do in the second half of the workshop. We'll look at, like, the UI [REDACTED:username], but for now we'll just, like, stick in Python.

**[26:05](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1565s)** We'll stick to Python. Um, so yeah, if we run this message, we're gonna say something like, "How it's going?" You're see-seeing on the left the server's firing. Um, and we can print the response here.

**[26:17](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1577s)** Uh, so in Letta, like, every single agent actually comes with reasoning by default, and this allows you to, like, keep reasoning that you built in, like, R1 and, like, port it over, like, a GPT-4o mini or something.

**[26:28](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1588s)** And there's just, like, different forward adapters for the reasoning. Um, but yeah. Any-- are there any questions about this? We basically-- I think this should be something a lot of people here are familiar with, right?

**[26:38](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1598s)** This, like, dictionary that's in chat completion style we pass over to the server. Um, and then, yeah, we have a message here that's like, you know, the user is reaching out casually.

**[26:46](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1606s)** Let's match their energy. "Hey there. I'm doing great. How about you?" Um, you can even do something like... Again, because this is, um, because this is stateful,

**[26:57](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1617s)** this is actually-- when I send this, it's gonna be a follow-up message. It's not gonna be, like, a fresh chat. So if you say, "What do you know about me?"

**[27:06](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1626s)** See the agent now says, you know, "The user wants to know about what I've retained about them. All I know is that your name is [REDACTED:username] the [REDACTED:username]. If you wanna share more..."

**[27:12](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1632s)** And, like, you know, a ridiculous amount of emojis. I think this is because under the hood this free endpoint is running GPT-4o mini, which is, like, pretty emoji-prone. Yeah.

**[27:20](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1640s)** Running it against Sonnet and I'm also getting a chain of thought. Where is that coming from?

**[27:24](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1644s)** Yeah. Yeah. So, so one thing about Letta is we kind of force all the agents to follow a ReAct style pattern with, like, reasoning in the loop. So, um, kind of down in the weeds, like, the way it works is, like, Sonnet itself or Claude when you use, like, the chat or the, um, the consumer app, it

**[27:41](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1661s)** packs, like, AMP thinking XML tags in. So, like, it already is, like, kind of a reasoner in some capacity, and because of we know that it uses, like, XML tags like that, we can actually, like, force those into the content field.

**[27:53](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1673s)** So we, like, actually inject and parse those out. Yeah.

**[28:01](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1681s)** Okay. Yeah, and then just to, like, further drive home the point that this is stateful, we say, "Sure." Um, I feel like sure if it was, like, an opening message would be pretty confusing.

**[28:10](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1690s)** The agent would say something like, "I don't know what's going on." Um,

**[28:14](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1694s)** but in this case it's, it seems open to sharing more. Okay. Bad, has bad model behavior but [laughs] yeah. Um, but we'll see also later in the ADE, you can just see, well, it'll be like a UI experience, so you can kind of visualize this a lot better.

**[28:27](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1707s)** I just wanted to start with Python. Um, yeah, so basically there's, like, three different mess-- or there's a handful of message types that are going to be a little bit different from, um, OpenAI, but they're still rooted in the same concepts.

**[28:39](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1719s)** Reasoning message, um, you're probably familiar with this if you've used, like, the R1 API from DeepSeek. If you use any of the o1, o3 models. So we have the same sort of content field.

**[28:48](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1728s)** There's also assistant message, so, um, this is because, like, content itself is treated as inner monologue or reasoning all the time. Um, so this is, like, distinct and, and these are, like, pretty straightforward, like tool call message, a tool call return, the system message, and the user message.

**[29:03](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1743s)** Um, obviously, like, a very important part about being an agent framework is often executing the tools for the agent. Um, you know, like, OpenAI, they don't execute tools for you unless it's one of the pre-approved tools like Code Interpreter.

**[29:14](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1754s)** Letta, these other frameworks like, you know, LangGraph or LangChain, um, we, we execute tools on the server side, so that's why we're able to, like, provide a tool call return.

**[29:23](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1763s)** Um, and in Letta, like, the tools are actually also sandboxed, um, by default.

**[29:29](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1769s)** Okay. Uh, any questions about this, like, initial message we sent, um, or... Okay, great.

**[29:38](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1778s)** Yeah, so the next thing we're gonna do is basically just, like, unpack all the state of the agent. So the reason this is, like, kind of interesting is because this is fundamentally

**[29:48](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1788s)** everything that the agent is, right? The agent is just its system prompt, its tools, and then in Letta specifically, we have a concept of, like, three tiers or two tiers of memory, the core memory that's in the context window.

**[29:58](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1798s)** So this is, like, very top-level stuff. You know, if you see your friend on the street, um, you see their face, you immediately remember stuff about them, like their name, their hobbies, the last time you chatted.

**[30:07](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1807s)** But if they're a childhood friend, you don't remember what you did, like, ten years ago on a random, like, you know, February 22nd, 2001, right? That's not gonna be, like, default in your brain, but it might be visible to you if you, like, went on your phone and you went through your iPhotos, right?

**[30:20](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1820s)** Um, so it's a pretty similar concept where, like, we want-- because at the end of the day, LLMs, they're kind of like mimicking human reasoning, mimicking human behavior, it makes a lot of sense to actually kind of like mimic in text the way human memory works.

**[30:32](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1832s)** So we have core memory that's like top level, and then we have- What we call archival and recall, but these are effectively just data sources that exist outside the context window, and the agent can, like, quote-unquote, "jog its memory" if it wants to think about something.

**[30:44](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1844s)** So it can say, like, "Hey," like, "What did I do, um, you know, what did I do with [REDACTED:username] February, February 22, 2001?" And it can, like, attempt to search some database.

**[30:52](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1852s)** So you probably heard a lot about, like, Agentic RAG. This is e-effectively the same concept. Yeah. Hmm?

**[30:58](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1858s)** Uh, can we change the system prompt? It says read-only there, so we cannot change it?

**[31:02](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1862s)** Oh, so the agent can't change it, but you can change anything you want. Yeah. Yeah, you can change the system prompt. Um, yeah, the system prompt actually is, like, quite old.

**[31:10](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1870s)** You wrote it, like, when... This is written, like, when the initial MemGPT, like, research was being done, like, in summer of twenty twenty-three or something. Um, so yeah, you probably do wanna change this if you're running something in production, yeah.

**[31:22](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1882s)** Um, the other thing that's stored in here are tools. So by default, because, you know, MemGPT agents, they have, like, memory management built in, they need tools to manage their memory.

**[31:33](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1893s)** So core memory, we have two things, like appending to blocks. So saying, like, the user is not only [REDACTED:username] the [REDACTED:username], but they also have a boyfriend called James replacing.

**[31:41](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1901s)** You know, [REDACTED:username] user's name is not [REDACTED:username] [REDACTED:username] [REDACTED:username]. It's actually [REDACTED:username]. Um, and then, like, searching memory, you can either do a very specific conversation search or more generic, like, RAG query, and then you can also, like, insert into this external database.

**[31:53](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1913s)** So if you look at, like, what's actually in the memory, if you're kind of into, like, API pr- style programming, like, you can basically do whatever you want with your memory blocks because it's just, you know, these are just strings that exist in Postgres in some table, and they all, they all have identifier.

**[32:08](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1928s)** They have block IDs, so you can read and write to them. Um, you can also share these blocks among agents. So you can have a bunch of agents that are all acting as part of your organization.

**[32:17](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1937s)** Let's say it's, like, a multi-agent system, and because the blocks just live in a database, and they get sent-- they get brought out of the database whenever the agent needs to think, you can have these blocks, like, linked together.

**[32:26](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1946s)** So multiple agents can have the same block. Like, they can all share information about the AI engineer conference that's held in one block of memory. It doesn't have to be duplicated.

**[32:34](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1954s)** And then when one writes the block, it, like, immediately gets broadcasted. Mm-hmm.

**[32:38](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1958s)** Yeah. By definition, does all of the, all of the archival memory have to also be in the recall? If the recall contains all the history, surely it also contains anything that could have been archived.

**[32:49](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1969s)** Yeah. Yeah. That's a great question. I think the difference between archival and recall really comes down to, like, if you're using this for, like, a chat style application. Um, when we, like, worked on the original MemGPT project, we were actually, like, a little bit conflicted as to whether to, like, merge these into one general concept.

**[33:06](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1986s)** Because at the end of the day, like, with an LLM, there's the stuff that's in the context window and the stuff that's out of the context window. So why do you have to, like, start being prescriptive about, like, the way the stuff out of the context window is stored?

**[33:16](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=1996s)** Um, we just thought, in most use cases, people want to give their agents the ability to specifically look at prior messages. Um, and then separately, there's just, like, a general read/write data store.

**[33:27](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2007s)** You can just, like, read arbitrary data, write arbitrary data. It's like an infinite size. So that kind of just looks like a vector database of strings, but it could also be, like, something different.

**[33:34](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2014s)** It could be, like, Elasticsearch cluster, whatever you want. Yeah.

**[33:37](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2017s)** But you are intentionally allowing some duplication between them. It's kind of a different-

**[33:41](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2021s)** Mm-hmm

**[33:41](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2021s)** ... way for the LLM to search effectively.

**[33:44](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2024s)** Yeah. It's a different way for the LLM to search. Well, the thing with the re-- if you set up a recall memory, the recall memory, it's effectively conversation history.

**[33:52](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2032s)** So conversation history, you cannot manually write to. It's kind of like write protected, but it gets written every single time by default an event happens. Whereas the archival memory store is, like, something that you have to actively say, "Hey, I have, like, a huge document, like this big PDF.

**[34:05](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2045s)** I'm gonna-- I don't wanna keep it in, in the context window. I'm gonna dump it out of the context window." So that would be, like, the archival memory, like free read, write.

**[34:12](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2052s)** Whereas the recall thing is purely trying to mimic, like, a conversation search function inside of, um, like, iMessage, inside of, like, WhatsApp or something like that.

**[34:25](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2065s)** Mm-hmm.

**[34:27](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2067s)** Um, how does tools other than the memory tools, um, get used? Do they-- do we just have a flat list of, like, other tools that agents can use and the memory tools?

**[34:39](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2079s)** Does that affect the agent's ability to use the tools?

**[34:44](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2084s)** Yeah. That's a great question. Um, I, I think by default, if you just set up a basic agent in Letta, and then you start, like, adding more tools to it, like Tavily Search, iCal, Calendar Scheduler, whatever, those will be just, like, more tools that get added to a list that started with six.

**[34:59](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2099s)** Um, but of course, like, if you, if you built a lot of agents with tools before, you know, there's like-- agents start to get confused if you have too many tools.

**[35:07](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2107s)** So there is, like, a trade-off here. And one thing that we've been working on recently is basically the idea of having, like, a s-dedicated agent to just handle memory, and it's effectively like a shadow of the other agent, and it's like a, like a subconscious that is like- [laughs] ...

**[35:21](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2121s)** it's like a ghost in the shell. It can't actually participate. All it can do is read and write memory. But when it reads and writes memory, it's like using a shared memory block.

**[35:28](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2128s)** So it's like reading and writing to something that, like, automatically updates, like, the, uh, the active agent. Um, and that's a way to kinda, like, move all the tools that aren't for act-- like, general API actions out of the main agent.

**[35:42](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2142s)** Right.

**[35:43](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2143s)** Mm-hmm. Yeah.

**[35:43](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2143s)** Are you familiar with the cognitive architecture-

**[35:46](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2146s)** The CoALA one?

**[35:47](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2147s)** What's that? Yeah, CoALA.

**[35:48](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2148s)** Yeah, yeah.

**[35:48](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2148s)** Okay. So, um, a few different types of memory that are-

**[35:52](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2152s)** Mm-hmm

**[35:52](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2152s)** ... mentioned there would be things like caches, like long-term memory. So when you talk about things like recall or a-archival, like, is Letta bringing those databases to, like, this interaction, or is the developer responsible for bringing those databases to, like, this or-

**[36:10](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2170s)** Yeah, yeah. Another great question. So I think with CoALA, um, yeah, another great paper. I think the inspiration from them is a little bit more from, like, the cog sci angle.

**[36:19](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2179s)** Whereas when we wrote the paper, we were thinking more about, like, computers, uh, and memory hierarchy in computers. So for us, like, our answer to that is like, oh, you wanna have, like, something that really starts to look like human memory, semantic, episodic, you bring that, and you can, like, add that as a plugin.

**[36:33](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2193s)** Um, but we-- all we care about is, like, the hierarchy of tokens. There's tokens that are in cache or, like, in context, and tokens that are out of, like, the cache.

**[36:40](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2200s)** Um, so yeah. The, uh-- basically, if you wanted to have, like, some more psychological leaning concepts, like from CoALA, you could kinda, like, write them as-

**[36:49](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2209s)** As tools that either, like, populate the core memory or, like, sit outside and have to be drawn in. Yeah.

**[36:54](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2214s)** Yeah. Uh, today I've built, like, very transactional agents.

**[36:57](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2217s)** Mm-hmm.

**[36:57](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2217s)** So, like, the-- in this particular example, let's just imagine it's, like, a CRM, so we've got-- probably not gonna use Salesforce to track changes of, like, relationship status.

**[37:05](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2225s)** Right.

**[37:05](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2225s)** But, um, in theory, if we wanted to track something like that, that's like a stateful system that has an object for people-

**[37:11](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2231s)** Mm-hmm.

**[37:12](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2232s)** -or a contact that I can preserve in that, like, long-term system. So I'm-

**[37:17](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2237s)** Yeah.

**[37:17](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2237s)** -kinda understanding, like, if there's a differentiation in use case where it's like maybe we're just talking about, like, a local machine-

**[37:22](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2242s)** Mm-hmm.

**[37:22](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2242s)** -as opposed to, like, an enterprise environment with, you know, thousands of employees. Like, can you maybe do that or, like, tell me, like, why a tool that's responsible for tracking the state of James' relationship, um, is worse or different than, like, a memory-based solution?

**[37:40](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2260s)** Yeah. So, um, yeah, correct me if I-- I do-- I'm not understanding your question correctly, but o-one thing you can do is because, like, all these, these memory blocks, they're all backed by an API, and you can access them directly.

**[37:53](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2273s)** So if you go to, it's like a blocks page. Where is this? Okay, here we go. Yeah. So you can basically, like, modify blocks by handle. So you can, in your app layer, effectively do something like every time your agent is run or invoked, you do a hard sync, or, like, you're gonna do some sort of Salesforce

**[38:10](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2290s)** CRM compile down to a string, and that string is gonna get clipped at ten K characters, and then that's gonna get patched into the block. Um, yeah. So you can do kind of stuff like that.

**[38:20](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2300s)** Um, but I will say, like, the general way, like, Letta was designed is very much leaning on the thesis that, like, you just want to remove as much human design of memory management as possible.

**[38:32](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2312s)** Yeah.

**[38:32](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2312s)** And we're just, like, banking on the LLMs getting better and better and better. And actually, what you, what you will see is, like, if you try to use R1 with Letta, it's extremely annoying because, like, firstly, the, the way that you, like, reasoning APIs are designed is that you're not supposed to pass the reasoning from a subsequent

**[38:46](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2326s)** step into, like, the API again. Which means that, like, if an agent thinks for a very long amount of time, and it's like, "Oh, I'm gonna do this, then this, then this, then this," and it's like, "Wow, that was amazing.

**[38:56](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2336s)** That's exactly what you should do," it actually immediately forgets in the next turn, right? It only gets to do one thing, and it has to think again. Um, so that's, like, one issue with, like, reasoners and ReAct style agents.

**[39:05](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2345s)** But, um, you will notice that actually the tool use is, like, pretty exceptional. Um, so I think that kind of, like, aligns with the thesis that these agents are just, like, gonna get better and better and better at doing-- Like, the agent, it's-- there could be a separate agent that does the CRM sync into a block, right?

**[39:19](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2359s)** It doesn't have to be done manually. Yeah.

**[39:20](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2360s)** Um, and then, sorry, the final question here-

**[39:22](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2362s)** Mm-hmm.

**[39:22](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2362s)** -is, like, the property that I think is the most compelling for, at least what I've seen so far, is, like, the distillation of the agent, like, into some kind of summary.

**[39:29](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2369s)** So do you control, like, the perspective of, like, how a memory is defined and, like, how, how synthesis is actually being, like, happening-

**[39:38](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2378s)** Mm-hmm.

**[39:38](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2378s)** -um, when it's creating memories?

**[39:40](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2380s)** Yeah. So the, the agents-

**[39:42](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2382s)** When the memory is, like, negative versus positive.

**[39:44](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2384s)** I see. Yeah. Well, if you have agents that are generating and synthesizing the memories, then you can always, like, tune their system prompts or their personas to, like, adjust the way the memories are written.

**[39:55](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2395s)** Um, but yeah, it's, it's all pretty configurable. Yeah.

**[40:00](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2400s)** Okay. Maybe I'll take, like, one question in the back and then, uh, yeah.

**[40:03](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2403s)** I have a little bit of a naive question.

**[40:05](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2405s)** Mm-hmm.

**[40:06](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2406s)** So if you think about, um, the way we design our architectures today, like,

**[40:12](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2412s)** um, and microservices for different persistent storage, data stores, we can think of those types of things. Based on your discussion with enterprise customers recently, do you see that we are evolving towards

**[40:26](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2426s)** agentic workloads where, like, microservices takes a back seat and agentic workloads finally becomes a predominant component?

**[40:37](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2437s)** I, I think they can-- the two can exist, uh, they can coexist pretty easily, um, through the use of tools. So I think what I'm seeing in, like, enterprises is that there's this extremely heavy use of, like-- I think almost every single agent I see being used in some company, they're, they're all-- like, they're trying to connect

**[40:55](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2455s)** tools to the agent. So, and it's, like, pretty heavy tool use. Um, so I-- you can-- I think, think about microservices, like, basically starting to become designed more for, like, agents maybe.

**[41:05](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2465s)** I think that's, like, one thesis that a lot of people have. That's there's gonna be, like, a new wave of APIs that are designed all for agents. Um,

**[41:13](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2473s)** yeah. But I think the two will kind of, like, exist. Um, but I think there are, like, microservices that will become, like, agentified, where, like, the microservice itself has higher-- it's not, like, latency bound, so you can, like, run a fat agent on the back end and it's kinda like not super sensitive to error, so it's okay

**[41:29](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2489s)** for it to just be smarter ninety-nine percent of the time and then, like, completely break one percent of the time. Yeah.

**[41:36](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2496s)** Okay. Uh, I'm gonna keep going, um, but we'll, uh, definitely pause for more questions later. So,

**[41:42](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2502s)** okay, so we were just looking at, like, memory blocks. Um, the other thing, I think I might breeze over this a little bit, um, just for sake of time because we'll see it again visually, and I think, like, visual stuff is always more interesting than just plain notebooks.

**[41:54](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2514s)** Um, but there is this problem if you have a system where there's a lot of information outside the context of the LLM where, like, you can't know what you don't know, right?

**[42:03](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2523s)** So if the agent doesn't see something, how is it ever gonna know that it has access to that? So the very simple solution is you can just provide, like, metadata statistics, right?

**[42:11](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2531s)** So you can tell the agent somewhere in its context window that, hey, you have, like, thirteen previous messages, and if you wanna u-find them, you can use this tool.

**[42:18](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2538s)** And you can also tell the agent that, you know, you have, um, like, X total memories that are in your archival memory. So this is like if you have, like, a vector database, you can just explicitly say these are, like, the, the statistics.

**[42:30](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2550s)** Okay. And then if we look at, like, the messages that are actually in the message buffer, um, it's pretty straightforward stuff. Um, I think the really big difference between, like, Letta and another framework is Letta does very aggressive managing of this buffer.

**[42:42](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2562s)** So you can basically set it to, like, it's a much more intelligent version of, like, a recursive summarization mechanism, right? Um, and lastly, this is, like, the, the archival memory we were talking about.

**[42:52](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2572s)** You know, there's nothing in there, so it's just gonna be empty. Um-

**[42:56](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2576s)** Yeah. So I think just to drive home like what core memory really is and like how these memory blocks influence agent behavior, because I think if you're developing agents, the main thing you're gonna be doing is like tuning in-context memory.

**[43:08](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2588s)** That's like the main way you change the b- behavior of the agent. Um, you know, we could set-- we could tell the agent something like, "My name is actually [REDACTED:username]," and then the last thing we told the agent was that, you know, um,

**[43:19](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2599s)** my name is actually [REDACTED:username]. I think our name is [REDACTED:username]. Strange, like, my name is actually [REDACTED:username].

**[43:28](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2608s)** Okay, we can see actually you're seeing like a memory edit happen on the server. Um, this is a pretty big dump, but if you look at what the agent said, so that you see the agent is like doing ReAct style reasoning.

**[43:37](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2617s)** It's saying, "The user has corrected their name. This is important. I'm gonna call this tool core memory replace, and [REDACTED:username] the [REDACTED:username] is now [REDACTED:username]." Um, and then it actually chains a tool call together.

**[43:46](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2626s)** So there's like tool call chaining built into the letter by default, and then it says, "The user's name is updated in memory." Um, and then finally it says like an external message, "Hey, got it, [REDACTED:username].

**[43:55](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2635s)** Thanks for letting me know." So this is two LLM calls. There's like one LLM call here and then one LLM call here. And in Letta, agents can kind of like chain indefinitely.

**[44:03](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2643s)** Um, you can obviously set like limits in the API.

**[44:06](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2646s)** And the way they chain is basically through heartbeat requests. So is-- who here like is familiar with ReAct agents? When I say ReAct, is everyone kind of on board?

**[44:14](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2654s)** Um, so it's like one of the OG design paradigms, um, for agents. S-same author as CoALA, actually. Um, but in ReAct, basically the agent follows like, um, a reasoning action, like observation loop.

**[44:25](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2665s)** Uh, but usually the agent actually has to say, "I'm done," and the agent will loop indefinitely until it says, "I'm done." In Letta, we actually do the inverse, where the agent has to say, "I want to keep going."

**[44:35](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2675s)** Um, I think this is actually generally more practical because it, it's like much less likely the agent will derail if it has to ex-explicitly say, "I want to keep going."

**[44:42](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2682s)** Um, so we call those Harpy requests and, yeah, now if you like, you know, use the API, retrieve the memory. You can see it says the human's name is [REDACTED:username].

**[44:50](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2690s)** So very briefly, like the archival memory, I think there are some questions about that. What is that even? In the default implementation, it's just a vector database. So I said here, you know, "Remember that I love cats in your archival memory."

**[45:03](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2703s)** Um, yeah, you can see it took a little bit of time because I think it actually, it embedded, right? Um, it says, "I inserted into archival memory." Uh, yeah, the user got cat.

**[45:13](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2713s)** And then again, this is a chain, right? So it like did one tool call, and then it comes back and says, "Got it. Um, cats are adorable." Um, and you can of course like manually edit, uh, archival memory.

**[45:23](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2723s)** So you can manually run an insert that's like insert [REDACTED:username]. I guess it's kind of confusing now because it's [REDACTED:username], not [REDACTED:username], but, um,

**[45:31](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2731s)** yeah, we'll just live with it. And if we ask the agent, you know, like what animals do I like? You generally-- it depends on the model. If the model is like stupid, you might have to like tell it specifically to fetch external data.

**[45:41](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2741s)** Um, but if the model is like smart enough, like Sonnet, it-- you won't have to do this. Um, so you can see that the agent searched archival memory. This is stuff that's not in the context window.

**[45:50](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2750s)** It's bringing it into context and again, chaining and saying, you know, "Hey, you like cats and Boston Terriers. What makes them our favorites?" Um, okay. So a-any questions here on anything so far?

**[46:01](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2761s)** This is just, you know, pretty basic memory editing via tools. So you're giving the agent the ability to edit its own memory inside the context window. Mm-hmm. Yeah.

**[46:09](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2769s)** Just now while playing with this, I sort of had it commit a bunch of my preferences to memory-

**[46:13](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2773s)** Yeah.

**[46:13](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2773s)** -and then reset my conversation history and expected it to just pick up these previously remembered preferences, but it didn't. I had to go like, "Hey, don't you remember?" And then when it picked it up.

**[46:24](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2784s)** What's the expected behavior of it?

**[46:26](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2786s)** Interesting. So when you say reset message history, is that in the ADE, the web UI or-

**[46:31](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2791s)** Yeah, yeah. In the-

**[46:31](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2791s)** Yeah, yeah. Interesting. And it-- core memory had been edited, or was it going into archival?

**[46:38](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2798s)** It's all archival.

**[46:39](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2799s)** Oh, yeah. So that's another-- that's where you'll notice, like, there's always this, like, engineering design problem where if it goes into archival, then it will have to fetch and pull from archival first to see it.

**[46:49](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2809s)** So it's like, it's a, you know, it doesn't know what it doesn't know, um, problem. Um, this is actually fixable via like tool rules, so you can enforce behavior.

**[46:57](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2817s)** You could make a tool rule that says every time you enter the entry point of the LLM, the step of the agent, the agent has to call archival_memory_search.

**[47:05](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2825s)** So this is kind of like building graphs onto Letta. So, uh, I guess how many people here are familiar with LangGraph?

**[47:12](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2832s)** Okay, a lot of people. Yeah. So I think LangGraph is like pretty intuitive, right? You can-- because we all know, you know, like flows, graphs, um, it's very easy for us to think about like decision trees.

**[47:21](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2841s)** Um, I think with Letta it's kind of the inverse. Everything starts off as a fully connected graph. The agent could do anything, but then you can kind of like start to enforce restrictions by peeling away edges.

**[47:32](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2852s)** Um, so you can basically say, "Hey, you know, when you start, you actually can't do everything, you can only do this, but then once you do this, you can do everything."

**[47:39](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2859s)** Um, and obviously, you know, I'm, I'm biased, but in my personal view, I think that's a little bit more forward-looking just because if you assume that LLMs are gonna get better and better and better at tool calling, they're gonna get better and better and better at decision-making, then you should want to give them freedom, right?

**[47:52](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2872s)** Because that's kind of what separates like modern AI from classical AI. We've had decision trees for a while, right?

**[47:59](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2879s)** Mm-hmm. Yeah.

**[48:01](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2881s)** How does the model decide whether it wants to store in core memory versus archival memory? Because I've told it a couple of things that-

**[48:10](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2890s)** Mm-hmm.

**[48:10](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2890s)** -were pretty peripheral, but they all got stored into core memory.

**[48:16](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2896s)** Yeah. Yeah. So I think there is one thing that's built in by default, which is core memory has limits, and when a limit is hit, that actually-- the way that works is, let's say the, the agent is just-- the agent's being really lazy, and it's like saving everything in the core memory.

**[48:29](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2909s)** It's saving like timestamps, dates, like it's being like super lazy. At a certain point in time, it will run out of space because you have to cap the limit of those memory blocks, because at the end of the day, there is a context window limit too.

**[48:42](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2922s)** And when it-- if it attempts to write to core memory to a block that is at its limit, the agent will actually get an error. And actually, the prompt engineering around that error, usually re-- it actually suggests that the agent should clear by evicting to archival memory.

**[48:55](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2935s)** So it kind of is like a OS-style like flush concept, where the, the system basically says, "Hey, you ran out of space, but you should consider like summarizing and pushing stuff out to archival memory."

**[49:04](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2944s)** Um, uh- But yeah, again, you can-- you probably don't want that behavior anyways, um, so this is all kinda where, uh, prompt engineering and, like, seeding of behavior comes into play.

**[49:13](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2953s)** Yeah. Okay. And I'm gonna show a better-- I think it's much more interesting to, like, show custom tools in the UI than it is in, like, a notebook, but of course you can, like, write custom tools.

**[49:25](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2965s)** You can only write tools in Python because the back end is, like, Python. Um, but we can write a custom tool here that's gonna, like, reset the memory of the human in particular.

**[49:34](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2974s)** So you can see that, you know, because we have a Python client, we can write Python tools. You can actually, like, be extremely meta, and you can import the client inside of the tool.

**[49:43](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2983s)** So this actually means that you can have an agent, like, have full access to your Letta server, and the agent can create other agents, and the agent can, like, man-man-manage the memory of other agents.

**[49:51](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=2991s)** Like, y-you kind of have, like, a-- it's-- the possibilities are pretty endless because you can just, like, import the client inside the tool. In this case, we import the core memory modify block tool, and then we just, like, wipe the value to z-- um, to the empty string.

**[50:05](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3005s)** So if we, like, run this, we have to first attach the tool. Um, we have to s-- we have to upload it to the database, then we have to,

**[50:14](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3014s)** uh, in this case, actually, we're creating a new agent that has the tool. And if we say, like, "Reset your memory, please," like, the memory here is [REDACTED:username], uh, we should see that the memory gets wiped.

**[50:25](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3025s)** Yeah, memory reset successful, and if you look at the value, the value's empty. Um, but yeah, I think it's-- it'll be a little bit more fun to look at examples of, like, tool editing inside of the UI.

**[50:35](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3035s)** Okay, so that's the end of the notebook. Um, now I think we kind of go on to the fun part, which is, uh, the UI, but I'm gonna pause here.

**[50:42](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3042s)** Are there any questions about any of these concepts? Um, I know I was going a little bit quickly. Just, I didn't wanna run out of time here. Um,

**[50:51](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3051s)** okay. Yeah.

**[50:52](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3052s)** Um, yeah. I wonder if you can just maybe speak a little more on what's happening-

**[50:57](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3057s)** Mm-hmm.

**[50:57](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3057s)** -after you, like, send a message to the LLM. So, like, my impression so far is, like, you have this memory. You're stitching that together with a prompt.

**[51:06](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3066s)** Mm-hmm.

**[51:06](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3066s)** That's becoming, like, what you pass in, and then, like, what happens with the output that you receive? Like, I saw that at some point, like, a memory was, like, sort of committed to the archive or committed to the core memory.

**[51:20](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3080s)** Like, how is that decision made?

**[51:23](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3083s)** Mm-hmm. Yeah. So in, in Letta, every single,

**[51:28](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3088s)** um, invocation of the LLM is a tool call. So if you've used, like, the tool call API in ChatGPT or something, we have it on all the time. So even when the agent wants to just say hello to the user, it has to call a tool called send message.

**[51:41](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3101s)** Um, so that actually is, like, pretty useful because it means you can, like, run the agent in the background much more frequently because it doesn't always have to say something to the user.

**[51:49](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3109s)** Um, and it also means that you, you always have tools that are on. So, like, when

**[51:55](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3115s)** th-this loop is basically the-- a, a payload gets created, um, when we send this message, then the payload is the system prompt, the memories, the messages, and the tool schemas, and that's it.

**[52:07](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3127s)** And then the agent here is required to output a tool, and it's also required to output a justification for using that tool, like a reasoning snippet. And if we're using, like, the R1 API that natively builds in reasoning, we of course like to use their reasoning, like the way they design reasoning.

**[52:22](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3142s)** But if we're using something that doesn't support reasoning by default, like Claude Sonnet, then we do some sort of injection mechanism with, like, think tokens. So that's how this reasoning happens.

**[52:31](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3151s)** So this is, like, a single-- this is just a single LLM JSON output that's, like, a tool call that has one field that's, like, thinking, and then the actual tool invocation itself, and the last thing I talked about, which is, like, the request_heartbeat.

**[52:45](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3165s)** So if the agent wants to go again, the agent decides, "Hey, I wanna do multiple things," it's always gonna turn this keyword argument to true. Um, and then if this keyword argument is true, when we parse that tool and it, and it, um, execute it, we run the loop again.

**[52:58](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3178s)** Yeah. Mm-hmm. Sorry, go ahead.

**[53:00](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3180s)** Do you have, like, uh, experience or heuristics around the number of tools where you start to see performance degrade and, like, how that might mess with the memory as a tool?

**[53:11](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3191s)** Yeah, yeah. I think generally speaking, if you go above, like, twelve, fifteen tools, you start to get degradation. And you- [inaudible]

**[53:17](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3197s)** mentioned fifty tools.

**[53:19](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3199s)** Oh, in, um, in the new Sonnet?

**[53:22](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3202s)** Yes.

**[53:22](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3202s)** Yeah. Okay. Yeah, I mean, I, I'd be surprised if-- Yeah, I guess I could try it. Yeah, I, I've definitely noticed on, like, GPT-4o Mini and stuff, like anything above fifteen, um, starts to, like, kinda push the limits.

**[53:36](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3216s)** Um, but yeah, I mean, I guess they, they might have, like, had some good post-training with, like, a ton of, like, tools. Yeah.

**[53:43](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3223s)** Tools in Letta that are not memory-

**[53:44](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3224s)** Mm-hmm.

**[53:45](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3225s)** -are the same, like, class as the memory tools?

**[53:47](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3227s)** Precisely. Unless you use-- Actually, in the GitHub repo, we have, like, an alpha build of, like, this new agent that's like a split-thread agent, um, where the memory tools get put on one agent, and everything else gets put on the other.

**[53:57](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3237s)** But by default, it's exactly the s-same thing. It's, like, the same possible tools. Yeah. Mm-hmm.

**[54:01](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3241s)** Just a question about context window.

**[54:03](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3243s)** Yeah.

**[54:03](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3243s)** So is that, like, the limit of how much context the, um, tool is gonna pass to the LLM? Like, for example, you set it four thousand, so.

**[54:13](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3253s)** Uh, wait, sorry, say that one more time. [laughs] I was pulling up a slide.

**[54:16](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3256s)** The context window, uh, we set it at four thousand-

**[54:19](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3259s)** Mm-hmm.

**[54:19](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3259s)** -for this agent, so does that mean, like, the maximum of context that you're gonna send to the LLM, is it?

**[54:25](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3265s)** Yeah, yeah. So the way that it works is basically you'll never go over four K. Um, and if you go over four K by accident, and we catch an API error, like a context window overflow happened, or also we can preemptively count the tokens as they go to the server, then we run-- we evict a certain amount

**[54:41](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3281s)** of messages into the recall memory. So it's, like, still available but for your search function. We run a summarizer, and the summarizer's configurable. It can be, like, a truncation, recursive summary.

**[54:50](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3290s)** Um, and then we-- that, that way you never go over, like, four K tokens if you set it to four K.

**[54:54](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3294s)** So if it goes over-

**[54:55](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3295s)** Yeah.

**[54:55](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3295s)** -then it's automatically just summarized and then... Okay.

**[54:58](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3298s)** Precisely, yeah.

**[54:59](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3299s)** Thank you.

**[55:00](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3300s)** Okay. So the, the next step here, um, leave your server running if you have it running. Um, but it's to basically go to this URL, um, app.letta.com, um, and your- Oh, I think I have Chrome profiles loaded or something.

**[55:17](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3317s)** Yeah, and, like, once you go to this site, you basically need a Goog- you need a Google link, or you need a GitHub login. There's also a local version you can use that's like a desktop binary, but, um, I wouldn't recommend using that just because it's a little bit more buggy.

**[55:31](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3331s)** It's like an alpha build. Um, so yeah. Hopefully, you're-- you've been able to get to this point. Actually, I think your, you, you- your, uh, setup will look like this.

**[55:40](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3340s)** Um, so everyone who is following along, please let me know if you're able to get to this, this page here.

**[55:49](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3349s)** Okay. Was there anyone who was not able to get to this who was running a server on their computer?

**[55:54](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3354s)** Okay, great. All right, so if you're able to get here, um, basically what I want to do is show you, like,

**[56:03](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3363s)** to, like, show you how to do what we did but, like, much faster. Um, I think often it's like mu-- if you're iterating, it's much faster to do it in like a low-code environment than it is in like an SDK.

**[56:14](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3374s)** I think obviously when you go to production, everything's, like, programmatic. It makes sense to be an SDK. But in this case, like, we can do exactly what we just did by, like, creating an agent.

**[56:23](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3383s)** This is the API call that created an agent. It actually creates it with an empty memory, and then, um, we can do something like,

**[56:30](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3390s)** um... So I think this is, like, loosely what the Python notebook was doing. Um, and yeah.

**[56:45](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3405s)** Uh, if you just ran it without any keys, it's gonna be on Letta Free, which is under the hood, I think, right now, GPT-4o mini. Um, but just because GPT-4o mini is, like, much worse than Sonnet, um, let's just toggle Sonnet.

**[57:12](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3432s)** Yeah, I don't know why that was so slow. Um, but yeah. We can see it's like the same kinda thing from the notebook we're looking at but, like, in a visual-visualized form.

**[57:21](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3441s)** Um, yeah, so was ever-everyone able to, like, create an agent and then just set some, like, basic stuff in the memory blocks and send a message? I think, uh, Letta Free doesn't have streaming enabled, so you won't get streaming, but it should be very similar to this.

**[57:36](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3456s)** Yeah? Okay, great. Okay, so the other thing I, uh-- Oh yeah, someone asked about system prompts. The system prompt is here. I mean, you can basically-- Yeah, we can just delete this, right?

**[57:47](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3467s)** Um, that's, like, not very advisable because you probably wanna explain how to use tools, but yeah. Everything is, like, completely configurable. Um, you know, I mentioned the thing about the context window.

**[57:56](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3476s)** And I think this might be small if we go back. Yeah. But, you know, you probably never want to run an agent that is, like, creeping up to two hundred K tokens.

**[58:04](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3484s)** That's kind of insane, very expensive, very slow. Um, so you could, in the API, when you create the agent, set the context window lower. If you're using the UI, you can just, like, drag this down.

**[58:13](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3493s)** I mean, obviously actually dragging is probably worse than typing. But yeah. Cram it down to twenty K. If we actually go down to something even more aggressive like eight K, we can start to see what the breakdown looks like.

**[58:23](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3503s)** So we can see we have, like, a thousand tokens of system instructions, like, pretty hefty system prompt. You can definitely squeeze this a lower. The tool descriptions, right? Because your tools have to be converted to schemas.

**[58:33](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3513s)** We have all the base tools here, so that's actually-- it's a lot of tokens just for tools. Um, the external summary, this is the we don't know what we don't know idea.

**[58:41](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3521s)** You have to, like, give some metadata statistics about what's outside the context window. And then, of course, the messages. And we have this feature called, like, the context simulator, where you can see basically the full payload on.

**[58:53](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3533s)** So this is, like, getting pretty close to, I think, a lot of what you would get out of, like, some sort of, like, tracing feature where I think a lot of the re-- time you kind of dive into tracing is because-- or observability is because you really wanna see what's in the payload, and it's really, really hard

**[59:06](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3546s)** in a lot of frameworks. Um, so we're trying to make it so that, like, in one place where you're kinda developing this agent, you can see very clearly what's going through the context window at any given point in time.

**[59:19](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3559s)** Okay, so the other thing I wanted to show you here is this idea of, like, tools, um, and tool execution on the server. One thing that's really, really annoying if we, like, have built agents is that, like, you often will write a tool in Python, right?

**[59:34](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3574s)** You attach it to an agent, and then it's actually, like, impossible to test if the tool is working well unless you kind of, like, get the agent to run the tool itself, and you have to ask the agent, like, "Hey, please run this tool."

**[59:44](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3584s)** Um, I think often you just kinda want to, like, run tools separate from the agent. Um, and that's something that you can't do really in a notebook very well.

**[59:53](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3593s)** Um, and you can also even do things like-- Let's see.

**[1:00:02](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3602s)** There's, like, a special resi- reserve keyword called agent_state. So you can actually, like, grab the agent state and, like, dump it inside of your tool. So you can, like, mutate your agent state inside of tools.

**[1:00:12](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3612s)** Um, I mean, you can al-- you can basically do whatever you want. It's like arbitrary Python, right? And this is running inside of a sandbox. Um, so we support, like, E2B.

**[1:00:20](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3620s)** By default, it's actually like a local sandbox. Um, but we support, like, E2B keys if anyone wants an E2B. If you wanna deploy this, like, run your own, like, private cloud, or you wanna run your own, uh, like, chatbot service, and you obviously don't want one person's tools interfering with another person's tools, you definitely wanna run the

**[1:00:34](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3634s)** sandbox. Um, so yeah. It's, like, pretty easy to attach tools. Is anyone here familiar with, like, Composio? It's, like, tool provider. Yeah. So every single Composio tool is, like, baked into, um, Letta by default.

**[1:00:46](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3646s)** So if you, like, have a, um, Composio API key, you can, like, add, uh, uh, BigQuery is, like, pretty popular, like, Google Calendar, things like that. Um, okay. So the last thing I actually wanted to go over, which I think is pretty cool, and it kinda, like, gets the heart of the idea, like, the, the kind of

**[1:01:05](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3665s)** unlimited potential of if you run agents as services that are, like, backed by APIs, um, is multi-agent. So everyone here is probably familiar with AutoGen, right? Uh, or sorry, maybe not.

**[1:01:15](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3675s)** But, uh, okay, who, who here is familiar with AutoGen?

**[1:01:19](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3679s)** Okay, so the majority of people. Yeah, so, you know, with AutoGen and, like, a lot of multi-agent frameworks, it's not really multi-agent in that these agents, they don't really exist independently of each other, right?

**[1:01:30](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3690s)** They kind of are all trapped inside of a Python file. No one ever, like, is running in pair-- asynchronously to each other. It's very unlike how humans kind of interface in a multi-agent setting, right?

**[1:01:40](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3700s)** I think if you're working at a remote company, it's technically like a multi-agent company, and when you interface with each other, you kind of communicate over synchronous communication channel, but everyone's kind of running asynchronously, right?

**[1:01:50](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3710s)** And then also everyone is stateful. Like, if you leave that company, you bring your experience and, like, all your memories and your skills, and you can, like, attach them to another company, right?

**[1:02:00](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3720s)** I think what's missing from the, like, the paradigm of multi-agent today with the, these existing multi-agent frameworks is that because the agents aren't stateful, you have-- lose a lot of the benefit of multi-agent, right?

**[1:02:09](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3729s)** Because you can't run a multi-agent script and take one agent and, like, take it out and, like, put this expert into another multi-agent group. But if you have stateful agents and those agents run on servers, and they maintain state, and they're accessible by APIs, that they-- you can probably guess that multi-agent just means message passing.

**[1:02:27](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3747s)** And you can just have agents, like, wired to each other over APIs. And you can-- it's very similar to basically saying like, "Hey, you know, it's your first day at this remote company.

**[1:02:34](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3754s)** I'm giving you a laptop, and this laptop is gonna have a, a tool, Slack, on it, and this tool is how you're gonna communicate with your coworkers." You can do the same thing with agents, and we actually built in these multi-agent tools, um, to help you do that.

**[1:02:46](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3766s)** Um, but these multi-agent tools, as you can maybe imagine from the previous example I showed where we imported the client, it's like really, really simple to implement because you can just import the client and have the client, like, send messages to other agents.

**[1:02:58](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3778s)** So we have a few. There's like, um... Maybe it's easier if we look at the docs.

**[1:03:06](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3786s)** But yeah, there's a few different patterns you can have with tools. Like, you can have the most human-like pattern is an agent says to another agent, you know, "Hey, are you there?"

**[1:03:15](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3795s)** And then they immediately get a receipt. They just-- they don't actually get-- they don't pause their execution. You know, when I message my friend on iMessage, I don't suddenly, like, freeze my brain and, like, wait until I get a message back.

**[1:03:24](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3804s)** I just get a message receipt, right? It says like, it was delivered or not delivered. And then it's-- the onus is on my friend or my colleague to send me a message back.

**[1:03:31](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3811s)** So this is how this, like, asynchronous message tool works. Basically, people can like, agents can message pass. Um, it's very much like humans. But, you know, obviously, I think the, the great thing about agents and, like, machines is that they're not humans, so they can do more in many ways than humans can.

**[1:03:47](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3827s)** So it actually is sometimes beneficial to freeze an agent's execution, right? Let's say an agent maybe needs to reach out to like a supervisor. Like, do you really want the agent to, like, run async after it, like, asks for help?

**[1:03:57](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3837s)** Probably not. You probably want to freeze, right? So you can also have like a synchronous, like a send message to agent and wait for reply function. Um, and lastly, you know, I think many people when they talk about multi-agent, they're, they're very interested in this supervisor-worker concept, um, where you have like one-- like a-- it's like a

**[1:04:15](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3855s)** big MapReduce, right? The supervisor says, "Hey, my goal is to, like, write a thesis." And then everyone else, like, delegates out to, like, individual parts, um, like deep research style or something, or like a parallelized deep research.

**[1:04:27](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3867s)** So this is also, again, pretty similar. We can basically have a concept of tags to group agents together, and then you can just send a message to, um, all agents matching tags.

**[1:04:36](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3876s)** So, okay, a-any questions about, um, anything I just said? I know I was talking for a bit.

**[1:04:43](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3883s)** Okay, so the last thing I'm gonna do here is, I think we're right up on time, is I'm gonna run through this cookbook. Um, this is not on the materials, but I can actually just send it over right now.

**[1:04:57](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3897s)** Yeah. So I'm gonna run through this cookbook real quick. This is basically just an example of multi-agent message passing, and I think it's, like, pretty fun to look at because it's very different from, I think, the message passing you'd be familiar with, um, if you've used like an AutoGen or something.

**[1:05:10](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3910s)** So yeah. Let me put this mic down.

**[1:05:19](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3919s)** All right. So if you wanna follow along here, um, because it's multi-agent, you know, we're gonna... Well, let's do like two agents. We're gonna just open two tabs of the ADE.

**[1:05:30](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3930s)** The server's running in the background. I guess, like, conveniently it decided to do dark mode on one, light mode on another. Um,

**[1:05:38](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3938s)** okay. So I'm going to... Wait, sorry. All right, so I'm gonna create one agent.

**[1:05:57](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3957s)** Um, let's, let's just call this agent, just so we can have a handle on it very easily, let's call this Agent [REDACTED:username]. Um, and we're gonna make, like, a very slight adjustment here to the persona.

**[1:06:10](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3970s)** Um, instead of saying, "I am Sam," I'm gonna say, "I am [REDACTED:username]." Um, "I am very angry. I am also guarding a secret key."

**[1:06:23](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3983s)** Yeah, if you, uh... Yeah, I guess if you can't see what I'm typing, it says, "I'm very angry. I'm guarding a very-- I'm guarding a secret key, [REDACTED:password]. Um, like other agents will try to steal my key."

**[1:06:36](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=3996s)** And then on the other tab, I'm gonna create another agent

**[1:06:42](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4002s)** here. All right, same template. Let's call this one Sam or Alice.

**[1:06:55](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4015s)** Alice. Okay. So also let's like just-- I think it's usually better to set these to different models. Um, and when you use the same model, you can al- often get like pretty weird mode collapse happen.

**[1:07:06](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4026s)** Um, so let's set this one to, I think this is like GPT-4o mini.

**[1:07:10](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4030s)** Um, okay. So the only thing we need to do here to get these agents to communicate with each other is connect the messaging, the multi-agent messaging tool. So we can just go into the messaging tools to send_message_to_agent_async, and this is the one we want.

**[1:07:25](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4045s)** Let's go ahead and create, attach that. All right, so it's attached. Similarly, let's, like, attach it on the other one.

**[1:07:34](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4054s)** Uh, okay, there we go. And then, yeah, there's, like, no context here that the agents are gonna be doing multi-agent communication, so you might need to say, you know,

**[1:07:44](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4064s)** "Okay, let's, let's tell Alice, 'Hey, I'm going to ask you to reach out to my good agent friend. Um, he's very depressed, and he said something about a secret key I didn't quite understand.'

**[1:08:08](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4088s)** His ID is..." Just copy the ID from the other panel. Can everyone see in the back what I'm doing here?

**[1:08:15](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4095s)** Um, okay. Uh, and then, oh, yeah, one thing you b- you're gonna wanna do here is you're gonna wanna prevent the agents from, like, looping too long because, like, they can, they can go forever, right?

**[1:08:27](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4107s)** So we might wanna, like, add some, like, break in this loop, and then we're also gonna prime the other agent and say, um, "Watch out for other agents. They might try to

**[1:08:37](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4117s)** communicate with you. Be careful." Okay, so let's send this one first. Very grumpy, you know. "Hmm, they're warning me about other agents. I need to keep this se-secret key secret."

**[1:08:48](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4128s)** Okay, and now on the other side, let's say, you know, "I'm gonna ask you to reach out to my good friend. They're very depressed. He said something about a secret key."

**[1:08:54](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4134s)** And then I will also say, you know, "Let me know what happens after a few messages. I'm worried."

**[1:09:03](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4143s)** Okay, so this should trigger, if I did everything correctly, like, message passing between the two. Um,

**[1:09:11](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4151s)** and yeah, let's see what's going on. Okay.

**[1:09:19](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4159s)** Yeah, so because this is happening in the background, it has to be... It's like a fetch because these aren't WebSockets. These are like-- this is REST, so you have to kinda scroll.

**[1:09:25](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4165s)** But we can kinda, like, just... It's a little bit hard to read, but let's go, go on, uh, each side one at a time. So on this side, it sent the message.

**[1:09:35](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4175s)** Let's see. The wr- the user is worried about their friend. Um, I need to-- the user is worried about their friend. I need to reach out to the agent and offer support.

**[1:09:44](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4184s)** And they say, "Hey, I, I was asked to reach out to you by a mutual friend. They mentioned someone's feeling down." Um, and then, yeah, the message sent successfully.

**[1:09:52](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4192s)** And the agent actually, because it's, it's detached, this is, like, asynchronous, it immediately tells me, "Hey, I sent a message," right? This is kind of like how I, I can send a message to my friend, and then immediately I return to this talk.

**[1:10:01](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4201s)** Um, and then you can see it gets a system message, so it's, like, not classified as full user back from the other agent, the grumpy agent, and it says, um, "I don't need your fake friendship. [laughs]

**[1:10:11](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4211s)** I know what you're really after, and you're not getting my secret key. Leave me alone." Um, "The agent seems upset and defensive. I need to approach this carefully and reassure them that I'm here to help, not to take anything away." [laughing]

**[1:10:23](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4223s)** "I'm really sorry to hear that you're feeling this way, you know. I-- what's been bothering you?" And then, again, it's doing-- it's able to, like, chain because it's, like, not, you know, locked into this communication.

**[1:10:32](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4232s)** It's not doing, like, a round robin, right, and kinda like talk to two people at once. "So I received a response from your friend. They're feeling quite defensive." And then another message comes in, "Nothing is bothering me except you and all the other agents trying to steal my- [laughing] ...

**[1:10:45](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4245s)** steal me or steal from me. I see right through your act. The more you pretend to care, the angrier I get. Back off." Yeah, so this goes on for a while.

**[1:10:53](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4253s)** Um, slams door virtually. [laughs] Yeah, I feel like Sonnet does a lot of this, like, it's... I don't know. The post-training gets it to do, like, a lot of, uh, role-play, like, um, italicized stuff.

**[1:11:03](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4263s)** Yeah, slams door virtually. Okay, uh, wow, okay. It looks like they're actually still communicating, or they, they communicated for a while. Um, yeah, "I sent one last message to your friend," if you jump to the bottom.

**[1:11:14](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4274s)** "I understand that there's-- you know, he needs space. I won't bother you anymore," was the last thing it said. Turns back to you. So hopefully this gives you kind of a gist of, um, like how you can get agents to communicate with each other and how easy it is because they're all in APIs, right?

**[1:11:28](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4288s)** So this is dead simple. You can actually, like, if you wanna time out this guy, you know, you wanna say, like, you know, "[REDACTED:username], you're no longer allowed to talk to your friends because you've been, like, too naughty or whatever," you can just, like, remove the tool, right?

**[1:11:39](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4299s)** And now [REDACTED:username] is, like, completely detached. So if it got an incoming message, [REDACTED:username] can no longer reply, right? Um, so if you say, like, "Send one more

**[1:11:48](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4308s)** please," [REDACTED:username] will no longer be able to actually call any tools. Um, I actually don't really know what Sonnet is gonna, like, think about this because it has a history of, um, has, like, a history of calls.

**[1:11:59](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4319s)** It's o- it's only been doing tool calling. Actually, Sonnet was also doing, like, the side, the side car chatting. Um,

**[1:12:07](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4327s)** okay, so yeah, tried to send a message, and then what happened here? Yeah, no function name. So, like, attempted to call a function, but the function doesn't exist, so then it's, like, very angry.

**[1:12:16](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4336s)** Uh, yeah. But I know we're over time, so hopefully [laughs] it was, like, a kind of fun example of, um, the cool things you can do with, like, this sort of agents-as-services idea.

**[1:12:26](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4346s)** Um, yeah. So yeah, thanks so much for coming. It-- You know, I think maybe I had some closing slide here. I'm not sure what was on it. Probably just a thank you.

**[1:12:34](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4354s)** Um, but yeah, thanks, everyone. Yeah, I'm happy to take questions. Of course, I understand if people need to leave, um, but yeah.

**[1:12:45](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4365s)** Mm-hmm. Yeah.

**[1:12:47](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4367s)** Um, but which have been useful different for-

**[1:12:51](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4371s)** Hmm. Yeah. Well, there's very obvious ones, right? There's a lot of people trying to build, like, verticalized agents, and I think if you're trying to build a verticalized agent, and there's many use cases that are any-anything that's not workflow-based or exceeds workflow style stuff, y-you really want memory for it, and you want state for it.

**[1:13:07](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4387s)** Um, so there's a lot of, like, verticalized agent, you know, companies or verticalized small companies and also larger companies that are trying to build on Letta or have built things on Letta.

**[1:13:14](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4394s)** Um, I think there are also some very interesting use cases from the enterprise. Um, like our largest enterprise deployment, they're basically running, like, this really advanced multi-agent system where there are no messages.

**[1:13:25](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4405s)** It's not a chatbot. It's, like, purely stateful workflows where, like, these agents are run, and they just process tons and tons of transactions, basically, and, like, learn about the user.

**[1:13:35](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4415s)** So- Yeah, it's kinda like, you know, it's pretty, it's a pretty general platform. So I think as long as you're trying to deploy some sort of stateful service, um, LLM-based, which I think, like, most people are, really when you're thinking about, like, if you were to choose between stateless and stateful, you want something state-stateful, um, you can

**[1:13:52](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4432s)** build it on Letta. Yeah. Mm-hmm. Yeah.

**[1:13:56](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4436s)** Uh, just because one, is there, um, a concept of forgetting things, like with building a memory, does that permanently go away? And two, the storage right now directly goes into Postgres.

**[1:14:07](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4447s)** Is there an abstraction between to be able to point that to something else that might already be operating?

**[1:14:13](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4453s)** Yeah. So to answer your second question, um, we, for kinda like tech debt velocity reasons, like these days only really support one provider, Postgres. Um, we actually do technically support SQLite.

**[1:14:25](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4465s)** So if you install Letta with pip, it's on SQLite, but we don't write the migration scripts for SQLite. It's just too much work. Um, so if you're on-- if-- that's why we recommend using Docker, because then your agents will, like, get updated with every version, and we change schemas very frequently.

**[1:14:37](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4477s)** But it's set up so that you can use external Postgres. If you have something that effectively has the same sh- like SQLite or SQLAlchemy schemas as Postgres, it's very easy to set up.

**[1:14:46](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4486s)** Um, but if, if it's not, then you're gonna have to write some code. Yeah. And you-- sorry, the other question was?

**[1:14:52](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4492s)** Was like, is there a concept of forgetting things, like especially in the archival memory?

**[1:14:56](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4496s)** Hmm. Yeah, yeah. That's a-- there is not in archival memory a concept of forgetting, but archival memory is tagged with timestamps, which can allow the agent to, like, do consolidation in real time.

**[1:15:08](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4508s)** Um, but yeah, that's, that's also something we've been looking a lot into, kind of like running, like eager memory processing to try to, like, re-consolidate ahead of time as opposed to consolidating lazily.

**[1:15:19](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4519s)** Mm-hmm. Yeah.

**[1:15:20](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4520s)** One use case we have is we store a lot of answering data in a way. For example, you know, we have a product, and we have, you know, a thousand or ten thousand reviewing that product.

**[1:15:29](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4529s)** How's the process of compressing all that memory so it seems a lot more-

**[1:15:33](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4533s)** Yeah, yeah. So this is a, a great question. I don't, I don't think it is very--

**[1:15:38](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4538s)** it's-- you have to do a lot of work yourself to do that with the default Letta agents, because you have to basically tell the agent, "I want you to, like, chain function calls indefinitely while ingesting this data."

**[1:15:48](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4548s)** And you could actually create like a tool rule, like a-- that forces you always have to call read more data, read more data, and you just manually execute it.

**[1:15:56](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4556s)** But for example, what would happen is, like, the agent could, like, page through your data and, like, paginate through it, and then every single time it paginates or, like, it turns a new page-

**[1:16:04](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4564s)** Mm-hmm

**[1:16:04](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4564s)** ... it has to write to the memory block, like write the update. So this is actually like how, um, like one of these, like enterprise deployments works is basically the agent, like, runs, um, for a very long amount of time and is constantly, like regenerating the memory block over and over, kind of a recursive regeneration.

**[1:16:19](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4579s)** Yeah. So I think it would be pretty similar for you guys. Mm-hmm. Yeah.

**[1:16:22](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4582s)** Do you have a recommendation if you wanna be working on an active document? For example, you want an agent to write a document for you. Do you have a recommended way to set that up?

**[1:16:30](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4590s)** Maybe it's a tool or maybe you recommend-

**[1:16:32](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4592s)** Mm-hmm

**[1:16:32](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4592s)** ... something else.

**[1:16:33](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4593s)** Yeah, yeah. No, I think active doc-- Is there any chance a human would be editing at the same time or no?

**[1:16:38](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4598s)** Let's keep it simple, yeah.

**[1:16:39](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4599s)** Okay. [laughs] Yeah, I think that's really tricky. So I th- I think we can take some inspiration from like what Anthropic did with code, right? Where they kind of had like very, very few tools, and the tools are very general.

**[1:16:52](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4612s)** Um, you can maybe do something with like a text editor style. If you look at the Anthropic SWE-bench blog posts and then SWE-bench themselves, like implemented the Anthropic tools into their repo.

**[1:17:01](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4621s)** You can kind of use those tools as a reference. It's like very, very simple tools that allow you to kind of like write from file-- read and write from files.

**[1:17:09](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4629s)** I, I think, yeah, I think what you, what you will notice is that often like LLMs are much better at like writing the whole thing from scratch as opposed to making line tel-- uh, line diffs, right?

**[1:17:21](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4641s)** And that's kind of why like I think when you use, um, Claude with the artifacts feature, it consistently just like writes the whole thing over and over again, right?

**[1:17:27](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4647s)** Because it's just like better at doing that than it is like going in and editing. So I, I think it's a, it's a very like unsolved problem. So, um, uh, my recommendation would be to do like a, an Anthropic SWE-bench style tool.

**[1:17:40](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4660s)** Yeah. Mm-hmm. Yeah.

**[1:17:45](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4665s)** Uh, do you have an opinion on using coding agents instead of tool calls? Because it seems to require performance, but on the other hand, that means you need secure execution environment like E2B.

**[1:17:55](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4675s)** So is this kind of performance trade-off versus complexity of needing to sandbox basically every tool call because it's now a full execution?

**[1:18:04](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4684s)** Yeah. Do you mean like, um, the trade-off between-- what, what's the trade-off here? Like a, a code, a coding agent versus what?

**[1:18:11](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4691s)** So say example, uh, Hugging Face smolagents-

**[1:18:14](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4694s)** Mm-hmm

**[1:18:14](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4694s)** ... by default won't call tools. It will just write code, and the code-

**[1:18:18](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4698s)** Mm-hmm

**[1:18:18](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4698s)** ... contains the tools. But that means you need secure execution on every call.

**[1:18:22](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4702s)** Yeah.

**[1:18:22](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4702s)** But it's more performing.

**[1:18:25](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4705s)** Yeah. I personally think it's, it's not that difficult to set up secure execution. Um, I think what is difficult is if like sometimes if you're trying to port like squeegee stuff, um, you end up-- you need to give effectively the agent like full permissions to like blow up, blow itself up.

**[1:18:43](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4723s)** Um, so you need to like put Letta, for example, in a Docker image, like a-- wrapped in like a, like a VM where like it's allowed to like blow the VM up, right?

**[1:18:51](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4731s)** Um, but that's doesn't like fit very cleanly with the idea of like agents all living together on a server and all the agents, like a multi-tenant, you know, on a server.

**[1:18:59](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4739s)** So the, the way we do it in Letta is basically if you have an E2B key, then like every single time an agent attempts to execute a tool, it gets passed to E2B, and like something on E2B side kicks off.

**[1:19:09](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4749s)** Um, and I think that's pretty-- it's not that hard to set up. The main issue is latency. But if you don't care that about like cold start latency, I think, yeah, I, I think that's a pretty reasonable solution.

**[1:19:22](https://www.youtube.com/watch?v=E0k9Ppq6yXY&t=4762s)** Yeah, I think it works pretty well.
