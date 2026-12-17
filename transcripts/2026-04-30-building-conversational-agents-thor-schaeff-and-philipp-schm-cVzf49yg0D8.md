---
title: "Building Conversational Agents — Thor Schaeff and Philipp Schmid, Google DeepMind"
video_id: "cVzf49yg0D8"
url: "https://www.youtube.com/watch?v=cVzf49yg0D8"
upload_date: "2026-04-30"
date_precision: "exact"
duration: "1:47:34"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 16891
---

# Building Conversational Agents — Thor Schaeff and Philipp Schmid, Google DeepMind

[Watch on YouTube](https://www.youtube.com/watch?v=cVzf49yg0D8) · uploaded 2026-04-30 · 1:47:34 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/cVzf49yg0D8-building-conversational-agents))

## Transcript

**[00:00](https://www.youtube.com/watch?v=cVzf49yg0D8&t=0s)** [upbeat music] Hello, everyone.

**[00:15](https://www.youtube.com/watch?v=cVzf49yg0D8&t=15s)** Hello.

**[00:17](https://www.youtube.com/watch?v=cVzf49yg0D8&t=17s)** Uh, heute machen wir alles auf Deutsch. Is that-

**[00:20](https://www.youtube.com/watch?v=cVzf49yg0D8&t=20s)** Super. [laughing] [laughing] Perfect.

**[00:25](https://www.youtube.com/watch?v=cVzf49yg0D8&t=25s)** It's just that Philipp and I were both [REDACTED:origin], so we thought it was funny. Maybe we, we can do it in [REDACTED:origin]. Actually, it looks like there's a, there's a [REDACTED:origin] crew there, which is nice.

**[00:34](https://www.youtube.com/watch?v=cVzf49yg0D8&t=34s)** Uh, no, no worries. We'll, we'll, we'll do it in English. We'll do it in a couple different languages maybe. We'll find out. Do we have other languages in the room?

**[00:43](https://www.youtube.com/watch?v=cVzf49yg0D8&t=43s)** Other nationalities? Yeah, what do we have? Sh- shout it out.

**[00:47](https://www.youtube.com/watch?v=cVzf49yg0D8&t=47s)** Serbian. Italian.

**[00:49](https://www.youtube.com/watch?v=cVzf49yg0D8&t=49s)** Serbian. Italian. Spanish.

**[00:51](https://www.youtube.com/watch?v=cVzf49yg0D8&t=51s)** Spanish.

**[00:51](https://www.youtube.com/watch?v=cVzf49yg0D8&t=51s)** Any Icelandic? [laughing] No? Dane- Okay, close. Close.

**[00:58](https://www.youtube.com/watch?v=cVzf49yg0D8&t=58s)** Romanian.

**[00:59](https://www.youtube.com/watch?v=cVzf49yg0D8&t=59s)** Romanian. Nice.

**[01:00](https://www.youtube.com/watch?v=cVzf49yg0D8&t=60s)** Dutch.

**[01:01](https://www.youtube.com/watch?v=cVzf49yg0D8&t=61s)** Dutch.

**[01:01](https://www.youtube.com/watch?v=cVzf49yg0D8&t=61s)** [REDACTED:origin].

**[01:02](https://www.youtube.com/watch?v=cVzf49yg0D8&t=62s)** Okay.

**[01:03](https://www.youtube.com/watch?v=cVzf49yg0D8&t=63s)** [REDACTED:origin].

**[01:04](https://www.youtube.com/watch?v=cVzf49yg0D8&t=64s)** Uh, which?

**[01:05](https://www.youtube.com/watch?v=cVzf49yg0D8&t=65s)** Delhi. [REDACTED:religion].

**[01:06](https://www.youtube.com/watch?v=cVzf49yg0D8&t=66s)** Yeah, but [REDACTED:religion]. Okay. Canada. No?

**[01:10](https://www.youtube.com/watch?v=cVzf49yg0D8&t=70s)** No, no.

**[01:10](https://www.youtube.com/watch?v=cVzf49yg0D8&t=70s)** Okay. Bangalore. No? Uh-

**[01:13](https://www.youtube.com/watch?v=cVzf49yg0D8&t=73s)** Farsi.

**[01:14](https://www.youtube.com/watch?v=cVzf49yg0D8&t=74s)** Farsi. All right, nice.

**[01:16](https://www.youtube.com/watch?v=cVzf49yg0D8&t=76s)** Czech.

**[01:17](https://www.youtube.com/watch?v=cVzf49yg0D8&t=77s)** Czech, yeah. Brilliant. Okay, this is, uh, fantastic. [laughing] Well, thanks everyone for making your way over here with, with all your languages. Really appreciate it. We can, we can really put the model to the test today, which is great.

**[01:30](https://www.youtube.com/watch?v=cVzf49yg0D8&t=90s)** Um, yeah. Hi, I'm Thor, or Torsten for the [REDACTED:origin] speakers amongst you. Um-

**[01:36](https://www.youtube.com/watch?v=cVzf49yg0D8&t=96s)** Hi, I'm Philipp. Um, only Philipp. [laughing] So [laughing] for [REDACTED:origin] and English speakers, so. [laughing]

**[01:43](https://www.youtube.com/watch?v=cVzf49yg0D8&t=103s)** Yeah. It's nice. Uh, we... So we work on the developer experience at Google DeepMind, broadly covering kind of Gemini API, and also, uh, working Google AI Studio as a tool for-

**[01:55](https://www.youtube.com/watch?v=cVzf49yg0D8&t=115s)** Yeah

**[01:55](https://www.youtube.com/watch?v=cVzf49yg0D8&t=115s)** ... you know, developers to try out the models quickly, uh, and then also the, the API, um, interfaces. To use the API, you do need an API key. Uh, actually, who has an API key already?

**[02:08](https://www.youtube.com/watch?v=cVzf49yg0D8&t=128s)** Gemini API. Okay, a couple folks. Uh, who, who has used AI Studio before? Google AI Studio. Okay, a couple folks. Great. Um, maybe we can quickly-

**[02:19](https://www.youtube.com/watch?v=cVzf49yg0D8&t=139s)** Antigravity.

**[02:19](https://www.youtube.com/watch?v=cVzf49yg0D8&t=139s)** Sorry?

**[02:19](https://www.youtube.com/watch?v=cVzf49yg0D8&t=139s)** Antigravity.

**[02:20](https://www.youtube.com/watch?v=cVzf49yg0D8&t=140s)** Yeah, that's good. Uh, you actually don't need an API key for Antigravity. But, um, so if you don't have an API key yet, uh, if you have your machine on you, I hope you do, uh, it's, it's, it's a hands-on workshop.

**[02:36](https://www.youtube.com/watch?v=cVzf49yg0D8&t=156s)** I do apologize, they took away your tables.

**[02:38](https://www.youtube.com/watch?v=cVzf49yg0D8&t=158s)** Yes.

**[02:39](https://www.youtube.com/watch?v=cVzf49yg0D8&t=159s)** Um, so it's a very laptop situation. Uh, like literally, uh, laptop. Um, I hope you didn't bring your Mac Mini or, you know, whatever. [laughing] Uh, but so yes, if you just go to ai.dev.

**[02:55](https://www.youtube.com/watch?v=cVzf49yg0D8&t=175s)** Um, and I mean, there's... You can also go to ai.studio. You can go to aistudio.com, but we paid a lot of money for ai.dev, so please use that. [laughing] Uh, it just, it just redirects to AI Studio.

**[03:08](https://www.youtube.com/watch?v=cVzf49yg0D8&t=188s)** But, um-

**[03:10](https://www.youtube.com/watch?v=cVzf49yg0D8&t=190s)** Yes. Let me-

**[03:10](https://www.youtube.com/watch?v=cVzf49yg0D8&t=190s)** So ai.dev/api-key.

**[03:13](https://www.youtube.com/watch?v=cVzf49yg0D8&t=193s)** Uh, yes. Or on the-

**[03:15](https://www.youtube.com/watch?v=cVzf49yg0D8&t=195s)** Or

**[03:15](https://www.youtube.com/watch?v=cVzf49yg0D8&t=195s)** ... corner left side, there's a Get API key, and then api-keys. It's where you can-

**[03:21](https://www.youtube.com/watch?v=cVzf49yg0D8&t=201s)** Or in [REDACTED:origin], Schlüssel.

**[03:22](https://www.youtube.com/watch?v=cVzf49yg0D8&t=202s)** Uh, yeah. It's, it's my personal account, and we cannot change language, so [laughing] Uh, you need only a Google account, so no credit card, no nothing. All of the things we are going to do is part of the free tier.

**[03:35](https://www.youtube.com/watch?v=cVzf49yg0D8&t=215s)** So if you go to AI Studio or ai.dev, and there's some, like, sign-in form, you can, like, just use your Gmail, no worries. We will not charge you. Uh, and then on api.keys, uh, you find at the top right corner normally something called API key create or Create API key.

**[03:53](https://www.youtube.com/watch?v=cVzf49yg0D8&t=233s)** Uh, and when you do it for the first time, you, uh, might need... So similar for me, uh, I can import my projects or I can create my projects.

**[04:00](https://www.youtube.com/watch?v=cVzf49yg0D8&t=240s)** I can just click Create, give it any name. I mean, we can call it, uh, IEI

**[04:09](https://www.youtube.com/watch?v=cVzf49yg0D8&t=249s)** Workshop, uh, and then Create Project. Maybe I can slide it to English.

**[04:19](https://www.youtube.com/watch?v=cVzf49yg0D8&t=259s)** Okay. Takes a few second, and then you should be able to create key, and this key will be used for the demos or the hands-on things we are going to do use later.

**[04:32](https://www.youtube.com/watch?v=cVzf49yg0D8&t=272s)** Wait, it shows the API key?

**[04:33](https://www.youtube.com/watch?v=cVzf49yg0D8&t=273s)** Yeah, I will delete it, so don't, don't copy it. [laughing] [laughing] But you can like-

**[04:37](https://www.youtube.com/watch?v=cVzf49yg0D8&t=277s)** Copy very fast.

**[04:38](https://www.youtube.com/watch?v=cVzf49yg0D8&t=278s)** Yeah.

**[04:39](https://www.youtube.com/watch?v=cVzf49yg0D8&t=279s)** Take photo.

**[04:39](https://www.youtube.com/watch?v=cVzf49yg0D8&t=279s)** You can use that key. You can, like, uh, put it into your .bashrc or .zshrc file, or later you can, like, directly inline it it, whatever you prefer.

**[04:47](https://www.youtube.com/watch?v=cVzf49yg0D8&t=287s)** If you have one, you, you can use just one. And since we have a few more minutes time, we really want to make sure everyone who wants to follow along, take your time, create your API key.

**[04:58](https://www.youtube.com/watch?v=cVzf49yg0D8&t=298s)** If there's an error appearing or something else is not working, feel free to raise your hand. Thor will come to you, and we'll help you. And-

**[05:07](https://www.youtube.com/watch?v=cVzf49yg0D8&t=307s)** And yeah, just a reminder, it is a secret API key.

**[05:10](https://www.youtube.com/watch?v=cVzf49yg0D8&t=310s)** Don't show it.

**[05:11](https://www.youtube.com/watch?v=cVzf49yg0D8&t=311s)** So don't do what Philipp is doing there. Uh-

**[05:13](https://www.youtube.com/watch?v=cVzf49yg0D8&t=313s)** That's why I delete my key again.

**[05:14](https://www.youtube.com/watch?v=cVzf49yg0D8&t=314s)** Yes. [laughing] So we do get that a lot, that people, um, leak their API keys. Mostly it's Claude Code that is, like, pushing the API keys to- [laughing] ... to, to GitHub.

**[05:25](https://www.youtube.com/watch?v=cVzf49yg0D8&t=325s)** So I recommend you don't do that. No, just, just kidding. Just remember, it is a secret API key. Um, so treat it like a secret. Uh, don't share it with your neighbor.

**[05:36](https://www.youtube.com/watch?v=cVzf49yg0D8&t=336s)** Uh-

**[05:36](https://www.youtube.com/watch?v=cVzf49yg0D8&t=336s)** Yes

**[05:36](https://www.youtube.com/watch?v=cVzf49yg0D8&t=336s)** ... um, but yeah, do create that API key now, and we'll give you a couple minutes to do that. And while you do that, or, you know, once you've finished creating your API key, I'd love for you, you know, to just briefly introduce yourself if you want to, and just sort of, you know, let us know what

**[05:55](https://www.youtube.com/watch?v=cVzf49yg0D8&t=355s)** you would like to get out of the workshop. Maybe there's a specific use case you're working on. Um- Yeah. We'd love to kind of get to know you all a little bit as well.

**[06:04](https://www.youtube.com/watch?v=cVzf49yg0D8&t=364s)** So while you create your API keys, uh, if you want to, feel free to just, you know, shout out, uh, your name or nickname, uh, and sort of what you're working on, what you would like to get out of the workshop.

**[06:17](https://www.youtube.com/watch?v=cVzf49yg0D8&t=377s)** Yeah. Wolfram Rebenwolf from the Thursday AI podcast, working for Corby for Weights & Biases, and a big fan of Gemma, uh, and, you know, Gemma Four and Gemini. I'm one of the few who are using it for coding and stuff as well.

**[06:30](https://www.youtube.com/watch?v=cVzf49yg0D8&t=390s)** Nice.

**[06:30](https://www.youtube.com/watch?v=cVzf49yg0D8&t=390s)** For agent use. And, um, I'm also running it on the glasses, actually.

**[06:34](https://www.youtube.com/watch?v=cVzf49yg0D8&t=394s)** Oh, nice. Mm.

**[06:34](https://www.youtube.com/watch?v=cVzf49yg0D8&t=394s)** Um, and I want to see more of this, you know?

**[06:37](https://www.youtube.com/watch?v=cVzf49yg0D8&t=397s)** Okay.

**[06:37](https://www.youtube.com/watch?v=cVzf49yg0D8&t=397s)** And I want Google Glasses.

**[06:40](https://www.youtube.com/watch?v=cVzf49yg0D8&t=400s)** Okay. Yeah. We'll, we'll see if we can get to the glasses by the end of the workshop.

**[06:45](https://www.youtube.com/watch?v=cVzf49yg0D8&t=405s)** Thank you.

**[06:45](https://www.youtube.com/watch?v=cVzf49yg0D8&t=405s)** Sorry. Yeah.

**[06:46](https://www.youtube.com/watch?v=cVzf49yg0D8&t=406s)** If you have a seat to your right, can you jump in so he can, uh, come up on the side here? Makes it easier to be able, um, to find one.

**[06:54](https://www.youtube.com/watch?v=cVzf49yg0D8&t=414s)** And while we are waiting, uh, we launched something cool on Chrome, which I haven't activated it, but when you go on your tab bar, click right, you can now move tabs to the side, and we have vertical tabs now, so... [clapping] [laughs]

**[07:09](https://www.youtube.com/watch?v=cVzf49yg0D8&t=429s)** Yay. So more screen. That's good.

**[07:14](https://www.youtube.com/watch?v=cVzf49yg0D8&t=434s)** Nice. Okay, cool. So glasses.

**[07:18](https://www.youtube.com/watch?v=cVzf49yg0D8&t=438s)** Gemma.

**[07:18](https://www.youtube.com/watch?v=cVzf49yg0D8&t=438s)** Are you, are you, are you running... What are you running on the glass? Well, technically on the phone, right?

**[07:24](https://www.youtube.com/watch?v=cVzf49yg0D8&t=444s)** VisionClaw is the software where you use Gemini-

**[07:26](https://www.youtube.com/watch?v=cVzf49yg0D8&t=446s)** Yeah

**[07:26](https://www.youtube.com/watch?v=cVzf49yg0D8&t=446s)** ... which calls OpenClaw-

**[07:28](https://www.youtube.com/watch?v=cVzf49yg0D8&t=448s)** Nice

**[07:28](https://www.youtube.com/watch?v=cVzf49yg0D8&t=448s)** ... customization for tool.

**[07:30](https://www.youtube.com/watch?v=cVzf49yg0D8&t=450s)** And then that's just using Gemini Live kind of through the WebSocket on the phone, right? Yeah, nice. Yeah, that's cool. Yeah, VisionClaw, if you haven't heard of that, a pretty, pretty fun open source project.

**[07:40](https://www.youtube.com/watch?v=cVzf49yg0D8&t=460s)** Um, and I think you can run it, yeah, sort of on the... Well, now that, uh, Meta has opened up the SDK for the, the Meta Ray-Ban, uh, you can actually hook in something like Gemini Live API, uh, into the glasses.

**[07:56](https://www.youtube.com/watch?v=cVzf49yg0D8&t=476s)** Well, the glasses connect to your phone, and then the phone actually connects to Gemini Live, which is cool.

**[08:01](https://www.youtube.com/watch?v=cVzf49yg0D8&t=481s)** An experiment, but, uh, it shows what will be possible.

**[08:04](https://www.youtube.com/watch?v=cVzf49yg0D8&t=484s)** Yeah, nice.

**[08:05](https://www.youtube.com/watch?v=cVzf49yg0D8&t=485s)** Any problems creating API keys? Everyone has an API key?

**[08:11](https://www.youtube.com/watch?v=cVzf49yg0D8&t=491s)** Should we check? [laughing] Okay.

**[08:16](https://www.youtube.com/watch?v=cVzf49yg0D8&t=496s)** Anyone else? Anything specific that... Yeah?

**[08:19](https://www.youtube.com/watch?v=cVzf49yg0D8&t=499s)** Uh, Michael. I work for GetYourGuide in Zurich. Um, we're building, like, our first kind of AI customer support agent. So-

**[08:26](https://www.youtube.com/watch?v=cVzf49yg0D8&t=506s)** Cool

**[08:26](https://www.youtube.com/watch?v=cVzf49yg0D8&t=506s)** ... just interested, I think, in the general how you guys are doing it, comparing.

**[08:30](https://www.youtube.com/watch?v=cVzf49yg0D8&t=510s)** Okay, cool. Nice. Last chance. Anyone else? Okay. All right.

**[08:39](https://www.youtube.com/watch?v=cVzf49yg0D8&t=519s)** So we can start. Before we go into the hands-on session, we... I have, like, ten, 15 minutes slides, um, to give a bit of a background what we are going to use to build.

**[08:50](https://www.youtube.com/watch?v=cVzf49yg0D8&t=530s)** The first session, which I'm going to do, is more on, like, the building an agent without any live au-audio input. That's where Thor is going to take over later, and then we are going to building some very nice conversational agents.

**[09:03](https://www.youtube.com/watch?v=cVzf49yg0D8&t=543s)** So, um, who of you has used the Gemini API to make an API call to Gemini before? Good. That's a few. Have any one of you used the Interactions API?

**[09:15](https://www.youtube.com/watch?v=cVzf49yg0D8&t=555s)** One, okay. Two, okay. At least some person. So the Interactions API is a new API we launched in December in beta, which hopefully will succeed generateContent soon. It's a unified API to use with models, uh, with agents, and is much more aligned with, I would say, the industry.

**[09:31](https://www.youtube.com/watch?v=cVzf49yg0D8&t=571s)** So much closer to what you are familiar with from open models, with the Chat Completions API, or from Anthropic, or from OpenAI. Um, and what we are going to do, the slides, then we build a coding agent, like a small little Claude Code with reading, writing, uh, reading files, writing files, running bash commands.

**[09:49](https://www.youtube.com/watch?v=cVzf49yg0D8&t=589s)** And then we have some time at the end if you have questions around it. And then we do a short break, toilet, drinks, and then Thor will continue. We all have an API key.

**[09:57](https://www.youtube.com/watch?v=cVzf49yg0D8&t=597s)** So as I said, we want to build an API which works for both models and agents. And when we launched the Interactions API, we also launched Deep Research. So maybe you have used Deep Research in ChatGPT or in the Gemini app, where you basically start off a query, and then you get back a plan.

**[10:12](https://www.youtube.com/watch?v=cVzf49yg0D8&t=612s)** And then the model goes on and, like, does deep research for ten, 15 minutes, visiting hundreds of sites. And, um, the API, um, supports both models and agents, and it's very simple to switch between those.

**[10:24](https://www.youtube.com/watch?v=cVzf49yg0D8&t=624s)** You basically either define a model, which could be Gemini 3 Flash, or you define your agent, which could be Deep Research. And we are working on it to, for you to bring your own agent or you to define your own agent that you can customize all of these behaviors.

**[10:36](https://www.youtube.com/watch?v=cVzf49yg0D8&t=636s)** And it's the same surface. So we'll see later, but when you send a request to Nano Banana to generate an image, you can, like, basically chain those interactions to a Flash model to do something else, to Lyria to have you, like, generate, uh, audio and, uh, or even to hopefully soon, um, Veo to generate you, uh, video.

**[10:56](https://www.youtube.com/watch?v=cVzf49yg0D8&t=656s)** And the interface is very similar to what you see from OpenAI. So we now have, like, those, uh, content blocks, basically. So every input you provide and output you provide is the same type.

**[11:07](https://www.youtube.com/watch?v=cVzf49yg0D8&t=667s)** It has a type field, which could be a function call, a thought signature, a text, audio, video, image, which hopefully makes it for you easier to build with the Gemini API.

**[11:16](https://www.youtube.com/watch?v=cVzf49yg0D8&t=676s)** And it is less, I would say, Google branded, less proto specific, less gRPC to make it easier for developers to build.

**[11:24](https://www.youtube.com/watch?v=cVzf49yg0D8&t=684s)** Um, the core primitives of the Interactions API, in addition to making it easier, we also introduced state on the server, which will be, which we will use for building our agents, so we don't need to manage our loop and always send back the whole history.

**[11:37](https://www.youtube.com/watch?v=cVzf49yg0D8&t=697s)** Very similar to, uh, Responses API. You now have a previousInteractionId you can provide, which basically attaches to the existing history, so you can, like, just send a new input.

**[11:47](https://www.youtube.com/watch?v=cVzf49yg0D8&t=707s)** Um, as mentioned, we have an agent with Deep Research and background true, so you can start your research, can poll it, or, um, soon use webhooks to get notified when your research is done, so you don't need to keep the connection open.

**[12:00](https://www.youtube.com/watch?v=cVzf49yg0D8&t=720s)** We have the type blocks, and then also we have the same, like, streaming pattern, very typical for web development using SSE, which also makes it hopefully easier for you to build.

**[12:09](https://www.youtube.com/watch?v=cVzf49yg0D8&t=729s)** We all support the built-in tools, but we also now have support for remote MCP. And I think two weeks ago we launched tool combination, so you can now combine Google search with your own custom function, which was one of the big features people were asking for years, I think, and now you can do this.

**[12:24](https://www.youtube.com/watch?v=cVzf49yg0D8&t=744s)** Um, and to summarize again the difference between... So generateContent is what we have today. Interactions API is what we will have tomorrow. We will have, um, server-side state management, but you don't need to use it.

**[12:36](https://www.youtube.com/watch?v=cVzf49yg0D8&t=756s)** So if you say, "Hey, I want to manage my turns, I want to manage my context. I don't trust you," or, "I need to do, like, context engineering. I will need to remove certain parts," you can do this.

**[12:46](https://www.youtube.com/watch?v=cVzf49yg0D8&t=766s)** Um, you send... Can... It's way easier to send new input, basically. We have the built-in agents. We have also background support, so you will get asynchronous execution. We all see with agents when you send the prompt, it might take one, two, three, four minutes to complete, and keeping HTTP requests or connections open for, I would say, more

**[13:06](https://www.youtube.com/watch?v=cVzf49yg0D8&t=786s)** than, like, 10 seconds is not a very good practice. So you want to, like, use asynchronous calls to either get notified or, like, do polling, uh, when it is done.

**[13:15](https://www.youtube.com/watch?v=cVzf49yg0D8&t=795s)** And it is less proto-oriented, which I really prefer. Um, it's much closer to what people know from, like, the, the developer ecosystem. And also a side effect of the state management is that the implicit caching for the API is much better.

**[13:28](https://www.youtube.com/watch?v=cVzf49yg0D8&t=808s)** So for the one of you who don't know what is implicit caching, so when you send a request to the model, the model needs to encode all of your input tokens.

**[13:37](https://www.youtube.com/watch?v=cVzf49yg0D8&t=817s)** And you can cache those encodings for a follow-up request to save cost. And cached requests, I think, are 90% cheaper for the input tokens. And when you have to manage your state or context yourself, you maybe strip out, uh, line breaks, remove, um, certain parts.

**[13:54](https://www.youtube.com/watch?v=cVzf49yg0D8&t=834s)** This breaks the cache. And using the server-side state, the server keeps the context, so the chances for your cache hit rate is much higher. And we see, like, two to three times better cache rates from, like, the, the startups using Interactions API today.

**[14:10](https://www.youtube.com/watch?v=cVzf49yg0D8&t=850s)** Quick code example on what we mean with making it simpler. So on the left side, you have, like, the very proto specific oneof input parts with inline data or text where the, the field basically describes the type.

**[14:21](https://www.youtube.com/watch?v=cVzf49yg0D8&t=861s)** And on the right side, almost looks similar to other APIs, I would say. So should be much easier if you decide after the workshop to give it a try.

**[14:31](https://www.youtube.com/watch?v=cVzf49yg0D8&t=871s)** Um, then I guess all of you know roughly what an agent is. We have a brain or our model which decides what it wants to do, calling a tool, generating text, doing something else.

**[14:42](https://www.youtube.com/watch?v=cVzf49yg0D8&t=882s)** We have tools which basically gives our brain hands and eyes to interact with the environment where it is in. We have the context. It's basically all of the... All the model knows, uh, what it has to do, what it can do, if there are certain preferences, if there are certain constraints.

**[14:57](https://www.youtube.com/watch?v=cVzf49yg0D8&t=897s)** And then we have the loop, which basically combines our model with hands and tools and runs it until the model no longer calls the tools and generates a text.

**[15:06](https://www.youtube.com/watch?v=cVzf49yg0D8&t=906s)** So some quick examples on how to use the API, and then we go into, like, the, the nice hands-on part. So basic chat usage with server-side state becomes very easy because we have our interactions.create call.

**[15:20](https://www.youtube.com/watch?v=cVzf49yg0D8&t=920s)** So we define our model, we define our input, what's the capital of France. We get back the output, and then we can just continue providing the previous ID. And the model behind the scenes or, like, the server behind the scenes basically has our user input, our model output, and then appends the new user input that you don't

**[15:37](https://www.youtube.com/watch?v=cVzf49yg0D8&t=937s)** need to have, like, a client-side history object where you append the user turns, the model turns, and then the user turn again. This becomes very helpful when you build agents where you have the loop and always need to append new user input.

**[15:52](https://www.youtube.com/watch?v=cVzf49yg0D8&t=952s)** And, um, as mentioned before, that also works for agents and models. So we really want to build this unified interface where you can continue your conversations no matter what model you use.

**[16:05](https://www.youtube.com/watch?v=cVzf49yg0D8&t=965s)** And in this example, we basically run a deep research request on research AI agents in 2026, and then we take the research output and just continue with the Nano Banana model to generate a visual for it.

**[16:19](https://www.youtube.com/watch?v=cVzf49yg0D8&t=979s)** And it's, like, four lines of code basically without for you to, what's the context, how do I provide the input, and hopefully makes it a lot easier. But as said, you don't have to do it.

**[16:30](https://www.youtube.com/watch?v=cVzf49yg0D8&t=990s)** So, like, the input field also accepts the same array with role user, role model, and all of the inputs.

**[16:38](https://www.youtube.com/watch?v=cVzf49yg0D8&t=998s)** Um, for tool use, it's also hopefully now much easier. We have a type function, our name for our function which we want to use, description, and then we have the parameters the model needs to generate.

**[16:51](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1011s)** And then here's roughly what we are going to build. So we make our API call with the tools, and then we check what the, the output of the interaction is.

**[17:02](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1022s)** Requires action basically means you as a client, you need to do something. So the output generated some function call or some object which you need to react to. We iterate over our, um, output types, check for the function call, execute the function, append the result, send a new interaction until the model no longer decides it wants to

**[17:23](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1043s)** call a function and generates a text or something else. Okay.

**[17:29](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1049s)** Um, the last time I did a workshop, we were all still coding manually. So that's my first time doing a hands-on workshop where at least I don't code much manually anymore.

**[17:43](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1063s)** I'm not sure how you do it. So what we are going to do today is we don't code manually. We are going to use your preferred IDE agent CLI of choice.

**[17:54](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1074s)** I'm not sure how many of you are following, but, um, to make it easier, we created agent skills for our agents to use. So if you go to the Gemini, you can search for Gemini API docs coding agents.

**[18:11](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1091s)** Can you zoom in it?

**[18:12](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1092s)** Ah, yes. Sorry, of course. Um I can also... Can you see it?

**[18:20](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1100s)** Yeah, I think you can also just Google the- Yeah ... you can also Google, uh- I mean, I can- Gemini coding agent skills. Gemini

**[18:30](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1110s)** agent skills. Okay. Um, yes, this one it should be. The set up your coding agent with Gemini MCP and skills. I think that should bring us here.

**[18:48](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1128s)** And the- Very different results Really? Yeah. [laughs] Yes. Or if not, you can go to the documentation, and then on the left side in the Getting Started section, there's a coding agent setup.

**[19:07](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1147s)** Are you-- Are we successful? Okay. Um.

**[19:13](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1153s)** So one question.

**[19:13](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1153s)** Yeah.

**[19:14](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1154s)** Should we install this skill globally or just for the project?

**[19:16](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1156s)** You can-- You don't need to install it globally.

**[19:19](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1159s)** Okay.

**[19:19](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1159s)** And that's a good question. So how do you install? So we have multiple skills. So we have the Gemini API dev skill. We are going to use this one.

**[19:26](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1166s)** That's for the generateContent API. If you want to use that API or if you are familiar with it, go for it. But we have the, the Gemini Live API, and that's what Thor is going to use later.

**[19:36](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1176s)** So we also don't install this. But then we have the Gemini Interactions API. And here you can either pick the, the first command or the second command, depending on what you want, and then, like, just copy it, uh, open your workspace, um, where you're working in.

**[19:53](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1193s)** And then I already did it, but you can, like, add the command npx install, and then you should get a, a wizard asking you to install it. There are many preselected.

**[20:06](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1206s)** Don't get confused by it. It just means that all of those agents are, are compatible with the .agents folder. So you might have a .agents/skills/gemini-interactions-api, and in there we have our skill.

**[20:23](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1223s)** Yeah. I-- Let me also, uh, wait. So I tested with Cursor and in Antigravity and also Gemini CLI. So if you are using one of those three, you are good.

**[20:33](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1233s)** If you are using Claude Code, I think it should work as well. I'm not sure if they follow .agents best practice. If not, I mean, I'm sure you can- They invent- invented it, right?

**[20:43](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1243s)** Mm-hmm. Like the skills and then the- Yeah, the skills, but I think they only look at .claude. Uh, I think... Yeah, they don't look at agents. They don't look at agents.

**[20:52](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1252s)** But I think it installs into skills, no? I don't... Okay. So [coughs] - It should, it should work. Yeah, if you install npx skills with Claude, it doesn't really- Okay.

**[21:01](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1261s)** Yeah. Question? Uh, you showed two different commands. One said skills.sh and the other one Context7 or- Yeah. They both, both work the same. What-- But what's the-- what is Context7 mean?

**[21:10](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1270s)** Uh, so Context7 is, I think, a product based out of Upstash. So Context7 is-- has an MCP server and a skills CLI, which you can use to get access to, like, skills.

**[21:22](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1282s)** It's like a public repository. So- Okay ... and skills.sh is the same from the Vercel team. Okay. So it's like-- And it, it works-- both works on GitHub. So the google-gemini/gemini-skills is a GitHub repository, and the GitHub repository includes all of the skills we, we documented.

**[21:45](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1305s)** So you can also go there and find it there. There are also the deals and install commands, and it makes it much easier than cloning it and making sure you have it in the right directory.

**[21:56](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1316s)** And then what we can do is, um, to make sure our skill works, we can just, like, ask our agent, uh, "What skills can you

**[22:07](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1327s)** use?" And then it should-- If it-- If you have installed it correctly, you should see, yes, we have our specialized interactions API skill. So Antigravity here picked up our skill in the .agents/skills folder.

**[22:24](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1344s)** Okay. How are we doing? Can you zoom in just a bit? Zoom in more? One more. Yeah. I think just in the back. It's- Okay. Yeah. This, this should be.

**[22:34](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1354s)** Better? Yeah.

**[22:35](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1355s)** Um, I'm-- I was using Telegram with my agent.

**[22:38](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1358s)** Mm-hmm.

**[22:38](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1358s)** Is the result of this being run on the system, or would I have to have it run on-

**[22:43](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1363s)** No, you can-- Like, you should be able to do it on, like, your OpenClaw kind of stuff if you tell it install the interactions API and then-

**[22:49](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1369s)** Just the final product of, of the workshop. Will it run?

**[22:52](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1372s)** Yeah, it should run. It's a Python script we are going to execute later.

**[22:55](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1375s)** So because I'm only running in a sandbox.

**[22:57](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1377s)** Yeah. No, that should work. Okay. Any, any difficulties installing the skill? Any questions what a skill is? Everyone familiar with skills? Okay. What we can do maybe, uh, to give you some, uh, insights on what skill we created or what it contains, right?

**[23:17](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1397s)** The importance when creating skills is it should be either something the model cannot do reliably, or if you have some personal preferences on, like, how to do a certain workflow, or I don't know, you always need to run tests using Bun or something like this.

**[23:32](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1412s)** And what we did with our skill is we made sure that the agent is aware of which Gemini models are available. A common issue we saw before that is, like, Gemini always use Gemini 1.5, which is no longer the latest model.

**[23:45](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1425s)** Um, we also included the agents here. Uh, we have some, like, very high-level information on how it works, but we did not include, like, all of the documentation. What we did instead is you should see, yes, a, a link to our documentation, which is available as Markdown.

**[24:04](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1444s)** So instead of the need to always update our skill with, like, for example, we added a new feature to Interactions API to combine tools, we would have needed to update our skill, and then every one of you also need to update your skill to be able to use it.

**[24:18](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1458s)** And then we are not making a lot of progress in terms of, like, knowledge cutoff. Instead, we provide the, the information as part of the skill. So all of the agents now have, like, web fetch tools, so they can query the information based on the skill.

**[24:31](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1471s)** And then, like, we only need to maintain, like, the documentation, which is mostly up to date. Yeah.

**[24:36](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1476s)** How do you find that works with, like, efficiencies? Sorry. How do you find that works with, like, tool calling efficiency and all that sort of thing? Do you find it, like, it having to go and fetch the page to then I mean, it- Add it ...

**[24:45](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1485s)** it normally you would provide it as a reference on your local file, right? Yeah. So it either needs to do a read file call or a web fetch call, which is the same, I would say, in terms of, like, cost.

**[24:56](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1496s)** And it works very well. Okay. So what we are going to do as a first example, since we are not vibe coding, uh, we want to build something more substantial.

**[25:09](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1509s)** We not just say, "Build an agent." We want to be more specific, so we want to build, um, create

**[25:17](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1517s)** an agent class with a constructor and a run method.

**[25:28](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1528s)** The constructor creates a GenAI client. So the GenAI client is what we are going to use to call our model. We also need, uh, defines our model.

**[25:46](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1546s)** And we also need a global previous interaction

**[25:58](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1558s)** ID. And then add the main method to run an example.

**[26:06](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1566s)** Uh, do all of that in, uh, workshop.py. Okay.

**[26:21](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1581s)** So then as we can see, the model in this case, or the agent as a first step, read our skill,

**[26:28](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1588s)** analyzed our main file. It's implementing the skill. Okay. It checks. It should probably fail. Yes, because I'm using uv, so I stop, and I tell it, "Use uv, uh, from the

**[26:42](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1602s)** workspace env." And then we let it generate uv. Okay. It checks if we have installed the library.

**[26:56](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1616s)** We have. So maybe in your case, the agent still tries to install Google GenAI. If not, you can do it yourself with, like, pip install or uv pip install, um, google-genai.

**[27:09](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1629s)** And then- Just for this ... make sure to... Okay. So

**[27:15](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1635s)** we have our starting agent class. We have our GenAI client. We have our model ID. It defaults to Gemini 3 Flash. It would never have defaulted to Gemini 3 Flash if it would, uh, it had hadn't read the skill, right?

**[27:30](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1650s)** Because then we were stuck with Gemini 1.5. We have our run method, which calls, uh, makes our interactions.create, uh, call. We have the input text. We have our, um, previous interaction ID.

**[27:43](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1663s)** We set our new previous interaction ID, and then we return the text. And then nice as a main example, um, which we will run in a bit. We create our agent.

**[27:53](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1673s)** We have turn one, so my name is Phil. And then the agent, uh, runs it. And then what is my name? To... Now we can check if w- our

**[28:02](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1682s)** Gemini created Gemini agent, uh, works with, uh, multi-turn in our interactions API. You might see a warning similar to the one I got here. Uh, interaction usage is experimental.

**[28:15](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1695s)** That's... As we are still in beta, we really work hard to get the API out of beta to make sure you can use it in production. And our call was successful.

**[28:25](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1705s)** "Hi, Phil. Nice to meet you." Okay, maybe we weren't successful. I don't actually have a name. I s- "What is my name?" Hmm.

**[28:34](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1714s)** Maybe we should check. Did we do it correctly?

**[28:39](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1719s)** I mean, my name is maybe... Ah, okay, that's still the call. Sorry. I asked it what's your name. I mean, it's a language model for trained by Google. It makes sense.

**[28:50](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1730s)** And what is my name? "Your name is Philipp. How can I help you?" So yeah. You are using Gemini 3 Flash as a coding model? Yes. Respect. I mean, it, it, it works really well if you are providing good instructions with good skills and good context, and don't expect it to, I don't know, like, cure cancer.

**[29:10](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1750s)** Like, if you have a very good understanding of what you are trying to build, Gemini 3 Flash is, like, very fast. I mean, it didn't take much long. It didn't consume credits, right?

**[29:19](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1759s)** Every one of us is somewhat token constraints at the moment. And it, it works really well. Okay. Use it for agentic use, yes. But for planning and coding, I'm not- Yeah.

**[29:28](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1768s)** No, it, it works. I mean, we will going to use free w- I mean, like, it also asks, like, if it wants to run. So we are closing the loop.

**[29:34](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1774s)** Even, like, with Gemini 3 Flash, it tries to run our script to make sure it works. And then we will continue in a bit. How are we doing? Anyone making successful calls?

**[29:46](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1786s)** Yes? Yeah. Okay. Perfect. Back around. Okay. Any, any issues, any errors, any questions?

**[29:54](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1794s)** Yeah. I'm using TypeScript. Okay. It, it works? Yeah. Nice. Great. Works for me too. Mm-hmm. Awesome. Even coding on a phone, so... Okay. So normally the next step for our agent, right, we now have our, like, very basic run.

**[30:11](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1811s)** We can chat with the model. Now we need to add tools to it. And we want to build some kind of a coding agent. So, uh, first tools are, we are going to add is a read and write file tool.

**[30:21](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1821s)** And we just continue in our, um, main agent thread as like, okay,

**[30:27](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1827s)** uh, next we need to add a, a read file and a write file tool. Create the,

**[30:39](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1839s)** create a basic Python implementation. And also the

**[30:49](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1849s)** JSON schema definition. So when you use function calling or tool use, right, we need to create a JSON schema which we provide to the model so the model understands what it needs to generate.

**[31:01](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1861s)** Once it generates that schema, we also need to have some kind of a code implementation which we can then run on the client. So we ask it to create a Python implementation and also the JSON schema, uh, and, uh, map to...

**[31:17](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1877s)** for the key and key function comma schema.

**[31:26](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1886s)** Okay. Let's see what it will come up with.

**[31:31](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1891s)** Okay. It's cheating a little bit.

**[31:51](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1911s)** So I have like a, a solution folder, and it looked up the- [laughs] ... implementation, implemented. Yeah. I mean, that's why it's still important to, like, check your way to...

**[32:00](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1920s)** I can like... It, it, it found, like, the solution, and then it was like, "Oh, I got this solid Python example and solution.agent to guide me. The task is implement readFile and writeFile." [laughs]

**[32:14](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1934s)** Smart model for sure.

**[32:15](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1935s)** Yes. Uh, so what we got back is we have two new, like, very basic, very, very basic file implementations. So we have a readFile tool with a file path which uses, um, Python syntax to open it, to read it, and we have a writeFile tool with file path and the content and writes it.

**[32:33](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1953s)** And then we have our readFileSchema, um, reads a file and returns the content. writeFile writes the file and returns the content. And it made some updates to our

**[32:43](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1963s)** agent. So what did it change? Okay, our input is now a text, uh, string and a list. Makes sense since we now need to return a function call. We check.

**[32:55](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1975s)** What do we do? Okay, we create a tool definition for our model, which is the

**[33:01](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1981s)** t schema. So that's our tools map schema.

**[33:07](https://www.youtube.com/watch?v=cVzf49yg0D8&t=1987s)** And then we have our loop, which you might be familiar with from the slide I showed. So after we run our request, we check the interactions.outputs. So the interactions.outputs include all of the events generated by the model.

**[33:23](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2003s)** And since Gemini is a reasoning model, it also includes, for example, the thoughts and the thought signatures, which we don't need to return since we are using the previous interaction ID and the server-side state.

**[33:34](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2014s)** That's done by us, and we only need to check, okay, do we have a function call? We have a nice debug, so we can check it. And for our outputs or our function call, we check our tools.

**[33:45](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2025s)** Do we have our tool or not? I mean, maybe the model wants to edit the file, but we don't have edit a file tool. We would catch it here.

**[33:53](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2033s)** It calls our model, and then it creates the tool results. So for function call, we have a function result. That's also part of the change. We really want to make it easy.

**[34:04](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2044s)** Um, we will see later when we use Google Search, there will be a Google Search call and a Google Search result to have very the, the same schema. And then we use recursion.

**[34:13](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2053s)** So if we have tool results, we basically call ourself the self.run method again. If we don't have tool results, we return the interaction text. And it also updated our example.

**[34:26](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2066s)** Write Hello from the agent to a file named hello.txt and return it back. So we-- I mean, the changes roughly look good to me. We can try and run it.

**[34:38](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2078s)** So you will run Python workshop main. What do we get? We get our tool call with writeFile. We get our tool result. We get a readFile call again, and then the final agent response.

**[34:54](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2094s)** The file hello agent text was successfully created with the content. Okay.

**[35:01](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2101s)** Agents are not only like singleton, right? Maybe we wanted to respond. So next step is basically very ambitious, telling it, "I want to have a

**[35:13](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2113s)** continuous," I don't know, "stdin implementation to test."

**[35:23](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2123s)** Let's see it. Let's see where it will continue.

**[35:32](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2132s)** Um, I hope at least it should update our main function where we have an input, a while loop, basically waiting for the input using our agent. So yep. So we have our user input, uh, and then we have-- we always continue with our agent.run method, which then inside the agent runs it in a loops until there are

**[35:52](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2152s)** no tool calls anymore. And if there's a result, we basically get back our response. Okay. Let's quickly wait. Is it too fast, or are we still on track roughly?

**[36:05](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2165s)** Yeah. It's fast.

**[36:06](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2166s)** I think it's fast.

**[36:06](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2166s)** It's fast?

**[36:06](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2166s)** Yeah.

**[36:06](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2166s)** Okay. I mean, we will share the code later. Um, also very happy to answer questions. Uh, we have many, like, blog posts and examples of that online, so you can...

**[36:16](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2176s)** if you are interested in, like, rebuilding it later with less fast. Um, but I'll-- I try to be a little bit slower, but I also want to give Thor enough time to have you speak.

**[36:26](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2186s)** So what we can do now since we or, like, our agent implemented our, like, while loop to, um,

**[36:34](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2194s)** to, to provide input, we can say something like hello, right? Normally, we should now not do any tool calls because hello is like, yeah, our agent correctly kinda understood, or Gemini in this case understood, "Hey, hello is nothing I need to solve with a read or write file tool," right?

**[36:50](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2210s)** So I can say, "Hello. How can I help you? Can you write- Or maybe, can you create a SVG with a thumbs up?

**[37:07](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2227s)** Might take a while a bit. So it does the thinking, and it does the function call. And whoop.

**[37:15](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2235s)** Okay. Um, certainly, here's a SVG file, blah, blah, blah. Um, okay. Can you write it to disk?

**[37:31](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2251s)** Uh, yes I can if you allow... Wait. Maybe

**[37:36](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2256s)** our model is not having our tools. Let's check.

**[37:40](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2260s)** There's the tools map. It does. Why is it not using our tools? What tools can you use?

**[37:50](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2270s)** Okay, it has a read file. Yes. Maybe we are, we're not explicit enough.

**[38:07](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2287s)** And what we can do to improve this in one second is we can add a system instruction to tell the model, "Hey, you are a coding agent. You can use tools to write and interact with the..."

**[38:20](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2300s)** Okay. There we got our tool call write file with our SVG. Cool. Since we saw a mistake, we can now tell the model, "Hey,

**[38:29](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2309s)** add system instructions for the interactions API call, and add an example

**[38:41](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2321s)** prompt for a coding agent." Okay. And what's really nice now, since we, uh, loaded the interactions API skill in the beginning, the model still has the awareness of, okay, how do I add system instructions to the interactions API?

**[39:03](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2343s)** And what I can guarantee you is that, uh, Gemini 3.0 Flash has never seen any code of the interactions API, because the model was trained be- before we even released the API.

**[39:13](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2353s)** So all of the work we were doing so far is based on, like, the skills and, like, the decoding infrastructure and hasn't been part of the, the training. Okay.

**[39:23](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2363s)** So what did we get? Um, okay. We can provide it on the run command, or we have one when we create it. That's good. And okay. Coding persona. You are an expert software engineer and helpful coding assistant.

**[39:38](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2378s)** You have access to the local file system. Okay. Let's accept it. Let's start our agent again. Let's say hello.

**[40:00](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2400s)** Okay. Hello, how can I help you with your software engineering and coding tasks? I mean, definitely better than what we had so far. And what did we send before?

**[40:08](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2408s)** We said, "Can you create a SVG with a thumbs up?" So can you create an SVG with a thumbs up? And now let's see if it calls. Yes. It...

**[40:21](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2421s)** Now at this time, we got our write file tool call, and then also we got a, hey, I have created a thumbs up SVG file with a simple line art thumbs icon.

**[40:31](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2431s)** So, um, can I...

**[40:37](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2437s)** I think you should.

**[40:38](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2438s)** Yes.

**[40:38](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2438s)** Yeah.

**[40:38](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2438s)** There we go. We have got a thumbs up icon. Cool.

**[40:43](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2443s)** Um, and of course what's missing for a coding agent, right, we need to get some bash tools. That's now not part of the solutions folder. So let's see how we will get our bash tool.

**[40:55](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2455s)** Now add a similar run command tool that allows the model to execute

**[41:07](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2467s)** bash commands. Okay. Creates an implementation plan. [coughs]

**[41:21](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2481s)** It does hallucinate. You're asking to

**[41:25](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2485s)** do something.

**[41:27](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2487s)** Oh, Philipp, I think there's a question. Yep. Can you-

**[41:29](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2489s)** Yeah, I'd say, like I was just testing it, it does hallucinate tools a little bit. Like-

**[41:33](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2493s)** It does

**[41:33](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2493s)** ... if you try to do like with character and then-

**[41:35](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2495s)** Yeah

**[41:35](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2495s)** ... even with the

**[41:36](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2496s)** Okay. So we have our run command, which uses a subprocess, which in this case I guess is okay. We don't care too much about security for this example. And then our output is a stdout.

**[41:51](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2511s)** Um, works. Edit. We have our run command tool. Yeah. [coughs] It even updated our system prompt. And now let's stop that. Let's clear that.

**[42:06](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2526s)** Let's run it again. Um, any suggestion on what we should test?

**[42:15](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2535s)** Use Nano Banana to create an image.

**[42:17](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2537s)** Uh, I'm not sure that will work because we don't have any skills or any information for it.

**[42:22](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2542s)** What's time?

**[42:23](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2543s)** It's time. Time.

**[42:24](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2544s)** Time. Yeah, I guess so.

**[42:25](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2545s)** Oh.

**[42:26](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2546s)** From bash.

**[42:28](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2548s)** Get the time. Tool call, run command, date, Wednesday, April 8.

**[42:36](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2556s)** It looks good.

**[42:38](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2558s)** It works.

**[42:38](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2558s)** Um, yeah. Cool. That's our small little coding agent. Delete all files. No, I mean, let's not do this. [laughs]

**[42:49](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2569s)** Try. Try. Any more questions? Any more ideas? We have, like, roughly five to seven minutes. Yes.

**[42:55](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2575s)** General question. So because the state is kept in the server-

**[42:58](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2578s)** Yeah

**[42:58](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2578s)** ... is, is it possible to, like, fork the history of-

**[43:01](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2581s)** Yes

**[43:01](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2581s)** ... different parts?

**[43:02](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2582s)** Yes. So- Um, what you always can do... So what we are doing here is, right, we always use the previous interaction ID from the previous turn. So we basically, uh, stack it, and you can always go back to any index in the stack and branch from there.

**[43:23](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2603s)** So if you would keep the interaction IDs on your client side, you can always use those to, I don't know, branch out and, like, I don't know, have, like, a, a first, um, prompt on, like, do basic web search and then, like, use this as, like, a base for, like, five parallel requests doing some other work.

**[43:41](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2621s)** And you can always get the context. So we have an interactions.get method

**[43:48](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2628s)** which you can use to retrieve the interaction and then also get the previous interaction ID. So you can basically go back until the beginning and get all of your state if you want to save it for later.

**[44:00](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2640s)** And the default for those interactions being stored on the server for free tier is one day. For paid usage is fifty-five days at the moment.

**[44:09](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2649s)** Thanks.

**[44:09](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2649s)** Yeah, you had a question.

**[44:10](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2650s)** You answered my question. [laughs]

**[44:11](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2651s)** Sorry?

**[44:12](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2652s)** You answered my question. [laughs]

**[44:12](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2652s)** Okay. [laughs] Perfect. More questions. Yeah?

**[44:14](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2654s)** Does it mean then it can have infinitely long context window?

**[44:19](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2659s)** Uh, no. So once... So Gemini models have a million, uh, token context. What would happen now if you reach that, you will get an error. But we are working on context compaction techniques, but it's easier said than done, and, um, still something you currently need to maintain on, on your own client side.

**[44:38](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2678s)** So when you say that it will retain, the server will retain for one day, so that means every day it resets to zero and then the-

**[44:44](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2684s)** No, no. So when you send a request, you get an ID, the interaction ID. Uh, and the interaction ID stores your input and the output of the model. In the free tier, the input and output and the ID is stored for one day.

**[44:58](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2698s)** So meaning if you send a request now and you continue eight hours later from that point, the state or, like, the context is still available. If you would send a request tomorrow, it would basically say cannot find, um, request with the old interaction ID because it basically is pruned after a day.

**[45:15](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2715s)** But if you use a paid API key, it's stored for fifty-five days. And, um, the interactions API is also coming to Vertex, and I think there might be a little bit more flexibility in terms of, um, how long you want to store or customize it.

**[45:30](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2730s)** Yes?

**[45:31](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2731s)** Is there a specific API to rework the context class if you wanna do complex context or cache them on the client side?

**[45:37](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2737s)** We don't have one yet, but hopefully soon. Yes?

**[45:43](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2743s)** Maybe an idea, you could have the API joke being spoken out with the eSpeak tool.

**[45:48](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2748s)** Sorry?

**[45:49](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2749s)** The eSpeak tool. It could use the eSpeak tool to actually speak the joke about APIs mentioned in the chat.

**[45:54](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2754s)** Ah. And we can also use Gemini, which has a TTS model, which can speak to... But speaking and listening, I mean, Thor will show many, many cool things. Any questions regarding the interactions API and the small little agent?

**[46:09](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2769s)** No? Okay. Then you get eight minutes.

**[46:14](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2774s)** And so five minutes.

**[46:15](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2775s)** Okay. Five minutes.

**[46:16](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2776s)** Five minutes bio break, and then we'll be back here-

**[46:20](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2780s)** With-

**[46:20](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2780s)** To make your agent talk.

**[46:22](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2782s)** Yes. Cool.

**[46:24](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2784s)** Cool. Thanks. [clapping]

**[46:32](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2792s)** That worked really well. [laughs]

**[46:33](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2793s)** Nice. Yeah.

**[46:39](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2799s)** I used the old one and super happy that now there's a new-

**[46:42](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2802s)** Mm-hmm

**[46:42](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2802s)** ... one version of it. It was two point five before.

**[46:45](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2805s)** Yes. Yeah. It's, it's been a while.

**[46:47](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2807s)** It's been a long time.

**[46:50](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2810s)** How much better is 3.1?

**[46:51](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2811s)** How much better?

**[46:51](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2811s)** Yeah.

**[46:51](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2811s)** Much better.

**[46:52](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2812s)** Much... [laughs] We didn't even pay him for it.

**[46:55](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2815s)** So-

**[46:55](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2815s)** There you go

**[46:56](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2816s)** ... big upgrade.

**[46:57](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2817s)** Big upgrades, yes. Um, yeah, maybe, uh, I know there's a couple more minutes, but-

**[47:06](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2826s)** Can I, can I ask a question while we wait about caching?

**[47:09](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2829s)** Caching?

**[47:10](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2830s)** Yeah.

**[47:10](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2830s)** Yes.

**[47:11](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2831s)** The input tokens.

**[47:12](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2832s)** Yeah.

**[47:12](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2832s)** How is that, um, are those cached, um, in the, uh, context array element level or the whole context is cached? So like when adding, uh, the elements to the interaction, is each one of those individually cached or-

**[47:26](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2846s)** That's a good question. We probably need to find Philipp to answer that. I actually, I actually don't know. Philipp, caching question. Yep. Uh, the input tokens. Yep. What was it?

**[47:40](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2860s)** Um, is the context, uh, cached at the individual interaction level or is the whole context, uh-

**[47:46](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2866s)** It is not on an interaction level. It's more on an, like, object level. So it's, it's- For example, when you provide an input, like, no interaction ID, first input PDF, four thousand tokens, and the text input with ten tokens, and you do an follow-up interaction call, maybe only the PDF will be cached and not the other, like

**[48:07](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2887s)** the short text. And then if you do another one, maybe the PDF and, like, the follow-up turns will be cached. So it's, like, more on, like, an object level.

**[48:15](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2895s)** But since you... I mean, how was it? It's very easy to make a mistake in caching if you, like, even the slightest change in your prompt, removing white space, line breaks will break it.

**[48:29](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2909s)** So, like, having this rely on the server to keep it, it's more guaranteed that it's secure, and it could be as easy as, hey, my user says there's an empty line break at the end.

**[48:40](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2920s)** Okay, I remove it, and then I use that history again, and then it falls apart.

**[48:44](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2924s)** To do it right, ideally every conversation, the previous part of the conversation is cached.

**[48:49](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2929s)** Yes. Uh, optimally. But I mean, it depends on where your request kind of hits it and, like, how fast you follow up, but the cache rate should be pretty high.

**[49:02](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2942s)** Cool. Maybe, uh, to kick things off, we can sort of look at one of the examples that, that we can build, um- With the, the Live API, the new model.

**[49:14](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2954s)** So this is now, uh, Gemini 3.1 Flash Live, which came out two weeks ago, I think. Um, very exciting. It's been a while. I think the previous 2.5 native audio model was December, so it's been a while.

**[49:31](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2971s)** The reason being, we did kind of major underlying architecture rework to, you know, ideally

**[49:39](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2979s)** lower latency, you know, better scalability in the, in the future as this ramps up. So, uh, that's very exciting. And then, you know, in parallel, we're working on bringing, uh,

**[49:49](https://www.youtube.com/watch?v=cVzf49yg0D8&t=2989s)** the Live API to the Interactions API as well. Um, so that's something that Philipp and I are working on at the moment. Not there yet, so we still have to use the, uh, Live API for now.

**[50:00](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3000s)** But let's do a little demo. And so this demo uses the Live API in combination with Lyria 3. Uh, so on the Gemini API... Have, have people played with Lyria?

**[50:13](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3013s)** So the new Lyria model is actually a music generation model, and so Lyria 3 can now generate songs. Uh, you know, including songs with lyrics. Uh, so this is the clip model, which is kind of a 30-second, uh, clip generation.

**[50:28](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3028s)** Uh, but then also we have a full song model now, where you can generate kind of full, full songs. So the idea is that we have our conversational agent, which is kind of the DJ that you're interacting with, and then that DJ has a tool called To Generate Music, right?

**[50:44](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3044s)** Um, and so you know, I... So I'm originally [REDACTED:origin], but, you know, growing up I learned kinda English through Harry Potter and BB- BBC Radio 1. And if you remember back in the day, you could like phone in and like wish for a song, and so that's sort of the, the, the idea of the experience here.

**[51:04](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3064s)** Right then, you're on Live Jukebox. What absolute banger are we cooking up today? Tell me, what genre are we leaning into, and what sort of vibe are you going for?

**[51:14](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3074s)** Let's make-

**[51:14](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3074s)** Can, can we get some sort of high energy [REDACTED:origin], um, techno schlager- [laughs] ... about the AI scene in the UK?

**[51:26](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3086s)** [REDACTED:origin] techno schlager about UK AI? That's absolutely brilliant, mate. Proper Radio 1 style. Any specific lyrics or themes you want crammed in there? Or sh-

**[51:36](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3096s)** Nah, just surprise me. Let's go.

**[51:41](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3101s)** Right, you beauty. Let's get those speakers rattling. Prepare for a burst of machine mayhem. Here comes [REDACTED:origin] techno schlager about the UK AI scene. Let's go. [techno music]

**[51:53](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3113s)** In London town, the future's bright and keen. The cleverest robots that you've ever seen. The computers wear a proper bowler hat, and the androids all enjoy a lovely chat.

**[52:07](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3127s)** They're drinking builder's tea with digital grace. A happy British smile on every metal face. Oh, wunderbar, the AI is super gorgeous. Ja, super gorgeous. [techno music] [laughs] [claps]

**[52:25](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3145s)** Yeah. Um- [claps] The, the TPUs enjoy when you clap for them. [laughs] So, um, appreciate that. Uh, any- anyone have any idea for another one? We c- we can do one more.

**[52:39](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3159s)** Just shout it out. Any languages? Any genres? Can we have a nursing,

**[52:48](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3168s)** uh, uh, song in Swahili? A nur- nursing song? Song, yeah. In- Swahili ... Swahili? Okay.

**[52:58](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3178s)** Right then, welcome to the Live Jukebox. You're on air with me.

**[53:01](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3181s)** Can we get a nursing song in Swahili, please?

**[53:07](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3187s)** A nursing song in Swahili. Brilliant. That's something we don't hear every day. [laughs] To make it an absolute banger, what sort of vibe are we going for? Upbeat and celebratory or something more relaxing and gentle?

**[53:19](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3199s)** And what specific bits about nursing should we squeeze in? Let me know, and I'll get this track buzzing.

**[53:25](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3205s)** Yeah, tech- techno hardcore- [laughs] ... about... Oh. [laughs]

**[53:35](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3215s)** Techno hardcore in Swahili about nursing. Wicked. Prepare to blast those speakers. I'm dialing that in now. Get ready for a total banger, mate. [techno music] [singing]

**[53:49](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3229s)** Okay. The vibe is wrong. That's true. [singing] I never know.

**[54:11](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3251s)** Well, we, we can feed it into Gemini to, uh, you know, guess the audio out. Yeah. Okay. [laughs]

**[54:19](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3259s)** That is the Live Jukebox DJ, uh, DJ. You, uh, if you want to, it's, it's on... So this was built fully with Google AI Studio. Uh, so it's, it's kind of a little vibe-coded, um, demo.

**[54:31](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3271s)** I've published it in AI Studio as well, so you can try it out. Uh, you will need a paid API key for this one, because the music generation actually requires a billing account.

**[54:41](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3281s)** Um, so if you have, you know, an account with credits, uh, you can use that, uh, for example.

**[54:49](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3289s)** Uh, cool. Yeah, Gemini, uh, 3.1 Flash Live. You know, benchmarks, obviously benchmarks don't really tell you the truth, uh, as much. They are great for benchmarking things. Uh, the real world, especially in kinda live audio, does often look a bit different.

**[55:08](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3308s)** So, um, you know, ideally we'll just try it out ourselves. So Gemini 3.1 Flash Live, it's the model that is now in Gemini Live in your phone. So if you're using Gemini app, uh, on your phone, um, you're talking to that model.

**[55:23](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3323s)** Uh, as well as, I think, Search Live has it now in there as well. So if you're talking to Google Search- Uh, I think that's the same model. And then you can build applications using this model on the Live API.

**[55:38](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3338s)** So the Live API is a stateful kind of WebSocket API. Um, you are able to send real-time text, audio, video feeds, uh, to the model. So audio, you're sending in a kind of, you know, buffer chunks.

**[55:55](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3355s)** So if off the, the real-time audio, you're streaming that in. Uh, video, you can stream in, uh, at a maximum frame rate of one frame per second. So this can be, you know, a camera feed, this can be, uh, a canvas, so, uh, it could be like your, your, your screen share, right?

**[56:13](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3373s)** So you could share the screen with the model. So for example, uh, Shopify is using this for, uh, Shopify Sidekick, um, where it's actually kind of like a tech support walking you through.

**[56:24](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3384s)** You know, if you're like, "Oh, how do I set up a custom domain for like my Shopify store?" It would basically like talk you through how to do that, and it can see kind of where you are on the screen by sort of ingesting, uh, the frames of the screen.

**[56:37](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3397s)** And then in return, uh, the WebSocket gives you kind of real-time events back, and so these are basically streaming back audio buffers. Uh, and then also you can get the audio transcription, so that's kind of the text, um, of it.

**[56:51](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3411s)** And then we have, um, tool calling built-in, so Google Search grounding is built in by default. So if you need kind of real-time weather information, you can access that as well.

**[57:01](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3421s)** Um, yeah. Some key features. So what's really cool about this model, again, it's, it's kind of a native audio model. So what that means is we're not going through text, so it's kind of not a cascading pipeline where, um, you're transcribing the text, running the text through an LLM, and then generating speech.

**[57:19](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3439s)** Uh, but rather the model itself, um, is, you know, going sound token to sound token, and the intelligence is kind of baked into this audio model. Um, so it's based on, you know, Gemini 3.1, so decently intelligent.

**[57:34](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3454s)** Uh, you have different kind of thinking levels that you can enable. Um, and so the great thing with that is kind of the multilingual support. So it's, I think, 97 languages that are kind of supported in preview, uh, at the moment, which, uh...

**[57:48](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3468s)** And the great thing is because it is kind of a, you know, a native audio model, it, it can actually, it has sort of the audio understanding of, of Gemini built into it.

**[57:56](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3476s)** So, um, it can understand a mix of different languages. It can, you know, sort of a Denglish for example, which is like a mix of [REDACTED:origin], Deutsch and, and English, right?

**[58:06](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3486s)** So it, it would be able to sort of n-n-naturally switch be-between kind of different languages as well, which is really great. Um, yeah, barge-in. You know, obviously there's kind of automatic, um, uh, voice activity detection sort of built into the model, so you can interrupt it.

**[58:22](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3502s)** You saw it earlier with DJ, you know, I was kind of trying to have a conversation, but we're trying to get it to, to, you know, uh, use the tool.

**[58:28](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3508s)** Tool use is the other big thing. Um, so major improvements in kind of tool use and instruction following here with that model. Um, and so you can build some, some really cool things with that.

**[58:42](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3522s)** Um, so obviously we currently give, only give you, uh, a WebSocket API. So that is kind of a downside. If you used something like GPT Realtime before, you know, you'd get a direct WebRTC, um, kind of infrastructure which, which can be helpful.

**[58:59](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3539s)** So we have partnered with, you know, a lot of, uh, sort of integration partners like LiveKit, Pipecat. Uh, Software Mansion, uh, in Poland, they, they built a great service called Fishjam.

**[59:10](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3550s)** Uh, Vision Agents, Voximplant. So these partners have integrated kind of the Live API directly, and then give you sort of easy WebRTC integrations if you, if you, um, you know, want that or need that kind of for your system.

**[59:24](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3564s)** Um, yeah. Let's, let's try it out. So you can try it out yourself, uh, and it's gonna be interesting if we all try it out in this room at the same time.

**[59:31](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3571s)** So, uh, we'll see how that works. But, uh, again, ai.studio or ai.dev and then /live. Uh, you can try out the model, and so you can, you know, ingest your webcam in here as well.

**[59:43](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3583s)** Uh, so we g- we can give it our webcam feeds, um, allow this time. Uh, and then, you know, we can send text as well. So we could send like, uh, "How is my outfit?"

**[59:56](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3596s)** Uh, so in this case, you know, I'm not ingesting any-

**[59:59](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3599s)** You're wearing a green jacket over a blue T-shirt paired with a black cap. The combination looks casual and comfortable. Is there a specific occasion you have in mind?

**[1:00:09](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3609s)** Yeah. Okay. So, um, you know, that obviously is a bit further away from our upbeat sort of British, Australish, uh, Australian, uh, uh, live DJ. So what we can do is we can, um, you kind of adjust our, our voice, so through the system instructions.

**[1:00:28](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3628s)** Um, now in terms of the base voices, we don't have that many. There's kind of 30 different base voices.

**[1:00:34](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3634s)** Got a project in mind?

**[1:00:35](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3635s)** And they are, you know, fairly generic sort of... But because, you know, Gemini has very deep audio understanding, what we can do is actually we can modify the voice through prompts, through system instructions.

**[1:00:47](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3647s)** So what we can do is actually we can give it, um, kind of a system instruction here, for example, and we can just say, "Okay, speak in a friendly Irish accent."

**[1:00:56](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3656s)** Right? Um, and so now we have that base voice, Puck, and, uh, speak in a friendly Irish accent. [device beeping]

**[1:01:05](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3665s)** Hey, can you hear me?

**[1:01:08](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3668s)** Well, hello there. Loud and clear, so I can. What can I do for you on this fine day?

**[1:01:13](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3673s)** What do you think of my outfit?

**[1:01:16](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3676s)** Well, now, you're looking very smart, so you are. That green jacket suits you well, I must say. A grand casual look. Were you thinking of heading out somewhere?

**[1:01:28](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3688s)** Uh, no, I'm just here at the AI engineer... Okay, anyway. So I, I realized I didn't put on... So what I wanted to show you as well is, um, this grounding with Google search So what we can do is, um, you know, obviously the, the model itself is trained to a certain knowledge cutoff date.

**[1:01:46](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3706s)** And so, um, you know, if we need kinda real-time information like this gorgeous weather that, you know, no one would actually believe us, the model wouldn't believe us- [laughs] ...

**[1:01:54](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3714s)** you know, if it, if it didn't have, um, Google Search grounding. But now, you know, we can, we can have Google Search grounding. We can have different thinking levels as well.

**[1:02:04](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3724s)** So, um, no thinking is actually very minimal thinking. Um- [coughs] ... but it means, you know, the model will respond faster. It's kinda lower latency because the more thinking we have, uh, obviously the more thinking steps are kind of involved and, um, it'll, you know, increase the latency.

**[1:02:24](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3744s)** So you can see in the benchmarks as well, there's kind of thinking high, uh, thinking low, uh, sort of different thinking levels. Um, but so now if we turn on kind of the, the Google Search here.

**[1:02:37](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3757s)** Oh, hello there. What range of shenanigans can I help you with today? Anything at all, just give a shout.

**[1:02:44](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3764s)** Uh, yeah. What's the weather right now in London, actually?

**[1:02:51](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3771s)** Well, now, it looks like it's about nine degrees and mostly cloudy in London right now. [laughs] Might be a bit chilly, so you'd be wanting a jacket for sure. Anything else you need to know about the goings on over there?

**[1:03:03](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3783s)** What, what are you talking about? Can you check again? What date is today?

**[1:03:08](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3788s)** Ah, apologies there. I seem to have gotten ahead of myself. Today is Wednesday, April 8th, 2026. Is there anything specific you needed to know about today?

**[1:03:18](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3798s)** Yeah. Now look up today's actual weather. [laughs]

**[1:03:23](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3803s)** Right you are. For Wednesday, April 8th, 2026, in London- [laughs] ... you're looking at temperatures between 5 and 13 degrees with a decent chance of rain, so don't forget that umbrella.

**[1:03:34](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3814s)** Anything else on your mind?

**[1:03:37](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3817s)** All right. Uh, here we are. It looks like I didn't pray to the, the demo gods. Okay. [laughs] There seems to be something going on. I wonder if we messed up the UI there.

**[1:03:46](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3826s)** Uh, it should, it should [laughs], it should work a lot better than that. Um- [coughs] ... I think the Google Search grounding for some reason isn't, isn't working. So but what we can do now is we can obviously try it out, uh, ourselves in an application.

**[1:04:00](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3840s)** So the easiest way we could do that is, you know, like the Live Jukebox D- Live Jukebox DJ, um, we could use Google AI Studio to kind of vibe code our integration.

**[1:04:13](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3853s)** Um, so we have this pill here, which is called, uh, add, you know, voice conversation real-time voice with, you know, Gemini Life API. Uh, and then we could say, um, build kind of a multilingual interview assistant that allows me to, you know, train for interviews in different languages, uh, like [REDACTED:origin] and English and Spanish and, you know,

**[1:04:36](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3876s)** what have you. Uh, and so we can now kind of fire this off. So this uses Gemini 3.0 Flash Preview. Um, it is limited to, uh, kind of JavaScript full stack, um, environments at the moment.

**[1:04:54](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3894s)** So I think you can choose between kind of Next.js, Angular. Um, there's like XR building blocks as well, if you're building for, for kind of glasses, um, sort of web VR experiences.

**[1:05:06](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3906s)** Um, so, you know, feel free to kind of fire one of these off, uh, right now, or you can also clone, uh, the Live Jukebox DJ that I shared with you earlier, and you can try that out.

**[1:05:17](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3917s)** Um, it'll, it'll take a little time, uh, and you'll hear like a little chime once it is, uh, ready. So in the meantime, what we can do is, uh...

**[1:05:26](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3926s)** So if you go to the Gemini Live API docs. Gemini Live API. Uh, there we are.

**[1:05:37](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3937s)** So, you know, we've done this. We tried out kind of the Live API in Google AI Studio.

**[1:05:43](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3943s)** Um, we also can use the coding agent skill. So, uh, Phil showed you this earlier. Um, we have dedicated coding agent skills also for the, the Gemini Live API, so you can install that.

**[1:05:56](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3956s)** It'll help, you know, your coding agent, uh, integrate the Live API, um, more easily, more quickly. Uh, but then also, you know, we have good old example apps on, on GitHub, which can be very, very helpful.

**[1:06:10](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3970s)** So what you can do is, um, you can clone these example apps. Uh, so in GitHub, you know, you can, uh, like you do in GitHub, right? [laughs] Uh, you can clone this.

**[1:06:25](https://www.youtube.com/watch?v=cVzf49yg0D8&t=3985s)** So we'll open kind of new terminal, and yes, feel free to follow along. Let me do that a bit bigger. Uh, we'll make a new directory. We'll call it AINGEU.

**[1:06:40](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4000s)** Uh, I like that they call it Europe, right? But it's, uh... I mean, I guess, yeah, the UK is still- [laughs] ... part of Europe, just not the EU. Fair enough. [laughs]

**[1:06:51](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4011s)** Um, and so we'll, we'll go in there, uh, and then we'll just do a Git clone, um, of our app. Uh, and so now we have our app in here.

**[1:07:02](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4022s)** Um, so there's actually a couple different examples that we can use in here. Uh, so if you're using Antigravity, there's a handy agy command to, uh, open your examples in Antigravity.

**[1:07:16](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4036s)** Uh, and so we can, you know, look at our different examples here and how we kinda need to set that up. So we have, you know, two different scenarios.

**[1:07:28](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4048s)** So the Gemini Live GenAI Python example uses the Gemini Live API on the server. So it creates a WebSocket connection from your server to, uh, you know, Gemini Live API, and then- On your front end, you basically set up a proxy, um, to proxy the WebSocket

**[1:07:53](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4073s)** connection to your client side, right? Because your, your browser window is kind of your client, and so that is what is capturing, um, your, your, uh, audio feed, your video feed.

**[1:08:05](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4085s)** And so in this example, we're just using FastAPI, uh, and we're basically, uh, just setting up kind of a WebSocket here, uh, that our client can connect to. Uh, and then we're basically just receiving sort of our, um, you know, audio queues, our video queues from the client side, uh, or, you know, our text input queue as

**[1:08:29](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4109s)** well. Uh, and so we're receiving that. We're then setting up, um, a Live session. So, um, we're using our Gemini client, so we kind of abstracted sort of all the Live API stuff into this Gemini-Live file here.

**[1:08:45](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4125s)** Uh, and you can see, like, starting the session, we're basically setting up kind of our LiveConnectConfig. Maybe I close this for now, uh, so you can see that.

**[1:08:55](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4135s)** Um, we're setting up some system instructions. So that was, you know, earlier, kind of set a helpful assistant. We also said, kind of, "Speak in a friendly Irish accent," for example.

**[1:09:05](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4145s)** Um, you know, this is where we put our, uh, sort of system instructions, our guardrails. We can, you know, make that pretty long in terms of covering sort of what we, what we want.

**[1:09:16](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4156s)** Uh, and then we can define kind of our tools here. Um, and then we're basically setting up our, um, you know, session, and, uh, our session sort of is, you know, the WebSocket session.

**[1:09:29](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4169s)** Uh, and then we're just receiving our audio and video queues from the client side, uh, and proxying that through. So that is kind of one approach. That's sort of the server-to-server approach.

**[1:09:40](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4180s)** Um, and, you know, we're just using kind of uv here. Um, so if we're setting this up for the first time, uh, we can go into... So this is our Gemini-Live, um, GenAI Python, uh, example here.

**[1:09:54](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4194s)** So we can set up, uh, our virtual environment. We can then, um, activate our source here.

**[1:10:03](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4203s)** Uh, we can install our dependencies. Uh, again, I might have... This is a, a fun part of, uh, uh, Google Laptop

**[1:10:19](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4219s)** security. Come on. All right. Just look away. Don't look, don't look at that. [laughs] Um, and then, yeah, install our requirements. And so we'll need, uh, an API key.

**[1:10:36](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4236s)** Uh, so the API key, you can see kind of here, uh, how the conf-fun-configuration is. So we basically just need our Gemini API key, uh, and we need to set up, uh, an environment variable for that.

**[1:10:48](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4248s)** So you can see we have an example file here. Not a lot in there because it's basically just that. So we can copy our .env.example into our .env,

**[1:11:01](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4261s)** uh, file here. And then do you remember how to get your API key? Where do you get your API key?

**[1:11:10](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4270s)** AI.dev. Yes, AI.dev. There we are. Fantastic. Love it. Um, okay. AI.dev. Uh, so that is where you get your API key. Uh, I think I have a couple API keys, so it takes a little while to, um, load them here.

**[1:11:28](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4288s)** Uh, which one is... Maybe we'll, we'll use this one. So once you've created your API key, uh, you can copy the A- API key from here. Well, actually, maybe I should create a new one, because later I'll need to delete it.

**[1:11:42](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4302s)** Uh, so we'll say ai-eng-europe. Uh, we'll, we have a couple projects here. We'll just use...

**[1:11:51](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4311s)** We'll just... Uh, which one? Which one are we using? Too many projects. Okay, we'll just use this one.

**[1:12:00](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4320s)** Uh, and so now... [laughs] I really don't like us actually returning the clear API key here. I think we learned something today. Um, okay, we save that. Uh, and so now we have sort of our API key set up, and now what we can do is, uh, we can run our demo, and that was just the main.py.

**[1:12:22](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4342s)** And so now our demo will be up and running on [REDACTED:url] here.

**[1:12:30](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4350s)** And so we can see, um, it's just kind of a basics of demo. Uh, and when we connect...

**[1:12:37](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4357s)** Top of the morning to you. I'm Gemini Live, a little demo of what this API can do. Why not try out some fun features, like hearing me speak in different accents?

**[1:12:47](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4367s)** Hey, can you see me seeing?

**[1:12:52](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4372s)** Aye, I can see you all right. You're sitting there with your handsome face looking straight at me.

**[1:12:57](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4377s)** Yeah.

**[1:12:57](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4377s)** Is-

**[1:12:57](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4377s)** Can we speak in [REDACTED:origin], please?

**[1:12:58](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4378s)** Of course. I'm happy to speak [REDACTED:origin] with you. How can I help you today?

**[1:13:02](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4382s)** Sorry, I can't speak [REDACTED:origin]. Can you speak Chinese?

**[1:13:05](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4385s)** Of course. No problem. What would you like to chat about?

**[1:13:09](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4389s)** Have you eaten? [laughs]

**[1:13:09](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4389s)** I am an AI, so I don't need to eat. You? Have you eaten? Do you have any good experiences?

**[1:13:09](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4389s)** Ah, that was, that was a tough, uh, tough diss.

**[1:13:30](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4410s)** Uh, I was asking- It understood you, though. Sorry? It understood you. Ah, yeah, yeah, yeah, but it didn't transcribe it. Oh. [laughs]

**[1:13:40](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4420s)** All right. Uh, we're finding out a lot of things here, uh, to improve, which is nice. Um, but yeah. So what we can see is, um... So this is...

**[1:13:50](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4430s)** You could actually notice that the latency ... is a bit worse because we're actually having that jump from our client to our server. Um, I would love to blame the Wi-Fi, but, uh, so with the server-to-server setup, you just have that additional latency of sort of going through, um, your client.

**[1:14:09](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4449s)** So what we can do as well is we can go directly from our client to the server. Uh, and so this is the other example that we have, um, which is this one here using ephemeral tokens.

**[1:14:25](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4465s)** So, uh, for ephemeral tokens, we can just kinda look into, uh, the setup here. Uh, very similar. We'll just go, uh, back. Uh, actually, let me get a new terminal up here.

**[1:14:41](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4481s)** So we'll say, uh, ephemeral tokens. So our ephemeral tokens are basically short-lived tokens, uh, that we generate with our API key on the server side, and then we send that ephemeral token to our client, so, you know, our phone, our browser, uh, to then initiate the WebSocket connection directly from the client to the Live API.

**[1:15:07](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4507s)** Uh, again, similar setup here. We want, uh, a virtual environment. Uh, we then, uh, activate our virtual environment, and we install our dependencies.

**[1:15:23](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4523s)** Uh, we also need our, uh, API key, uh, again. So I think what we can ch- do is just use the same one. So we'll copy... Maybe just copy this one here and then paste, uh, paste that in.

**[1:15:39](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4539s)** Is it big enough? I don't know. Can people see that? Maybe we'll zoom in a little bit more.

**[1:15:46](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4546s)** So now we have our key here, um, as well. Uh, and so

**[1:15:52](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4552s)** now that we have our dependencies installed, uh, we can run our server. Uh, and so our server here,

**[1:16:01](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4561s)** um... We can look at the server real quick.

**[1:16:08](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4568s)** So this server is basically just, uh, a very, you know, slim sort of back end that just has our Gemini API key.

**[1:16:18](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4578s)** Uh, and then it generates an ephemeral token for us. So sort of, um, ephemeral token's currently on the v1alpha API, so you'll need to use actually a different API, uh, at the moment for this.

**[1:16:31](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4591s)** And then you would pass in kind of this expiration time, uh, because ideally, you know, the token should be short-lived. Uh, so should the token ever leak, you know, uh, it shouldn't be too costly because it'll expire, um, pretty soon.

**[1:16:47](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4607s)** So there we are. That's our token, and then we return our token back to our client. So on our front end, we then have our Gemini Live kinda integration here.

**[1:16:58](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4618s)** And so this is an example of just a pure WebSocket integration without sort of any SDK. Um, so, you know, if you... You can use kind of any sort of WebSocket framework, um, here, and you can see sort of, you know, how all the, the different sort of raw WebSocket events, um, are handled.

**[1:17:19](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4639s)** Uh, and so you can see here we have, um, you know, our... This is kinda our WebSocket, uh, API. So here we need to use kind of the v1alpha.

**[1:17:29](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4649s)** Um, and then this is the bi-di, so bidirectional, um, you know, we're streaming in both directions. Uh, and here we, we pass our access token, which is our short-lived token.

**[1:17:42](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4662s)** Uh, great. So what we can do now is now our server's up and running. Uh, so we can see, um, this beautiful interface here, which was, uh, handcrafted. Um, you know, no agent involved in the creation of this one, um, back in the day.

**[1:17:59](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4679s)** And so we can just see kind of all the different, um, knobs here that we have. So we'll try this kinda Google grounding as well, and hopefully it was, uh, just a thing we need to fix in the UI.

**[1:18:11](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4691s)** Um, here's our Flash Live, uh, preview model, so that's 3.1 Flash Live.

**[1:18:17](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4697s)** Uh, and then we can, uh, connect here.

**[1:18:22](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4702s)** And so we see kind of the, the server events. Uh, actually, let me maybe, uh, do that again. So we say enable Google Search grounding, connect. So what we can see is kinda our WebSocket, uh, setup.

**[1:18:38](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4718s)** So if we look into the network, we now see we have kind of this, um, WebSocket connection here. So we see we have our access token. So our token request to the back end...

**[1:18:50](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4730s)** Actually, let me... Let me see that. Uh, okay. So you can see we're just getting our token. So, um, the response was just our auth token and when it expires.

**[1:19:03](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4743s)** Uh, what we sent in terms of the payload. Where's our payload? Mm. Okay, actually, there was no payload. Uh, yeah. We're, we're just getting a token back. So once we have our token, we then set up our, um, WebSocket, and so we can see our messages here.

**[1:19:21](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4761s)** So basically, the first message in our WebSocket, um, we're sending our setup, our configuration. So you see we're, you know, sending our model as, like, Gemini 3.1 Flash preview.

**[1:19:34](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4774s)** We have some real-time, uh, input there. We have the tools. So hopefully now the Google Search, uh, should work. And so now what we can do is we can, um, start our audio.

**[1:19:49](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4789s)** Hey, can you hear me?

**[1:19:51](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4791s)** Yep. I can hear you loud and clear. How can I help you today?

**[1:19:55](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4795s)** Um, I'm in London right now, and I'm wondering, do I need an umbrella? What's the weather today?

**[1:20:04](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4804s)** I'm not getting the current weather for London right now. Sorry about that. Your best bet is probably to quickly check a weather app on your phone or search online.

**[1:20:12](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4812s)** That'll give you the latest on rain.

**[1:20:14](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4814s)** Oh, you're killing me. Just use Google Search.

**[1:20:20](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4820s)** My apologies. I seem to be having some trouble pulling that up right now. I know that's frustrating. You can get the forecast easily by just asking your phone or searching online.

**[1:20:29](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4829s)** I'll try to get this sorted on my end.

**[1:20:32](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4832s)** Gemini, why are you doing this to me? That's just, uh...

**[1:20:37](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4837s)** I understand your frustration. Sometimes technology gives us hiccups, and I'm sorry I couldn't get that weather for you right now. I'm always learning, so hopefully next time will be smoother.

**[1:20:47](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4847s)** Was there anything else I could help you with?

**[1:20:49](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4849s)** All right. That was painful. Uh, I do apologize for that. Okay, so something is definitely going on. That is, um, not good. Not, not nice. Um, let's see if we have more, uh, luck with the custom tools.

**[1:21:07](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4867s)** So we're also passing in... Do we pass in some custom tools, or is there actually some issue with our, uh... Da, da, da, da, da.

**[1:21:24](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4884s)** Hey, can you show me a Hello World alert?

**[1:21:34](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4894s)** There you go. A Hello World alert has been displayed. Anything else I can help you with?

**[1:21:40](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4900s)** Yeah. Can you change the background, uh, of the page to green, please?

**[1:21:49](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4909s)** Ooh. [clapping]

**[1:21:49](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4909s)** You got it. The background color should now be green. Let me know if you need anything else.

**[1:21:54](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4914s)** Yeah. Can you tell me what's the weather right now in London? [laughing]

**[1:21:58](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4918s)** I understand you're asking about the weather in London, but unfortunately-

**[1:22:02](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4922s)** I did not enable the Google grounding, but for some reason it's... Yeah. So with the Google grounding it should work, so I, I wonder if I messed up something.

**[1:22:13](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4933s)** No worries at all. The weather information isn't something I can grab right now, but if you have any other questions or need help with different functions, feel free to ask.

**[1:22:22](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4942s)** Let's try this again. Hey, can you hear me?

**[1:22:32](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4952s)** Ah, yeah, we need some audio. Hey, can you change the, the background back to white, please?

**[1:22:40](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4960s)** I wish I could, but I don't actually have control over your display settings. You might need to look in your device's settings menu to change that. Anything else I can help with instead?

**[1:22:51](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4971s)** Oh, no. Sorry, of the page. The, the background of the page back to white.

**[1:22:57](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4977s)** Oh, I see. Sadly, I still can't change that for you. Those appearance settings are part of the website or app you're using.

**[1:23:06](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4986s)** Oh yeah, you're right. Um, no, but I th... Okay.

**[1:23:12](https://www.youtube.com/watch?v=cVzf49yg0D8&t=4992s)** We'll disable custom tools. That shouldn't be the case anymore. All right. Um, lots of work to do, [laughs]

**[1:23:20](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5000s)** but, uh... So yeah, this is sort of how you can, um, get up and running.

**[1:23:27](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5007s)** Uh, did anyone manage to get it running on their machine?

**[1:23:33](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5013s)** Yep.

**[1:23:33](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5013s)** Yeah? Is, uh... Is Google Search grounding working?

**[1:23:37](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5017s)** No.

**[1:23:38](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5018s)** No?

**[1:23:38](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5018s)** Sadly, no.

**[1:23:40](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5020s)** Okay. That's, uh... That's a shame. All right. Um,

**[1:23:50](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5030s)** what else did we have? So we need to fix, uh... Lots of takeaways from this. Um, yeah, if you didn't get the link, so this is the link to the Live API examples.

**[1:24:02](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5042s)** So, um, they also link from the docs. So if you go to kind of the Gemini Live, uh, API docs, you can find them there.

**[1:24:12](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5052s)** Um, is that the end of my slides? I do think we have... Yeah, the agent skills as well. So I mean, if you just go to the Gemini Live, uh, docs.

**[1:24:30](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5070s)** Uh, Gemini Live API. Uh, and in the... On the main docs, uh, we've actually linked it from, uh, the top there. Uh, try the Live API, Google AI Studio, uh, the GitHub examples, or use the coding skills.

**[1:24:47](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5087s)** Um, so that is... Yeah. That is how you can get started.

**[1:24:54](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5094s)** Cool. That was, uh, not how I was hoping this would go. Um, yeah. We'll, we'll figure out what, what went wrong there. But, um, yeah, appreciate you all joining.

**[1:25:05](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5105s)** And yeah, we'll, we'll take questions.

**[1:25:07](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5107s)** Yeah. So, uh, I was just wondering, uh, how does context look like in this, uh, Gemini?

**[1:25:14](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5114s)** Yeah. So you can look at kind of the session management. So, um, there's actually sort of...

**[1:25:22](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5122s)** So the Live API has kind of this context window compression. Um, so without compression, kind of audio-only sessions are limited to 15 minutes. Um, audio-video sessions are limited to two minutes.

**[1:25:36](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5136s)** Um, so what that means is that sort of

**[1:25:41](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5141s)** you will... The session will kind of terminate. It will give you sort of this go-away ping. Um, and what you can do is sort of enabling context window compression.

**[1:25:53](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5153s)** So context window compression is kind of like a, you know, sliding window where you basically say, you know, like, "I want to keep that much context sort of in my window."

**[1:26:02](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5162s)** And sort of as the conversation progresses, it will then actually, like- Forget kind of the previous context before that window. Um, so yeah. So context window compression is something that you can, uh, enable kind of, you know, to have that sliding window to, uh, make the sessions longer.

**[1:26:22](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5182s)** But then, you know, there's only so much context depending on, um, the frame rate that you're feeding in in terms of images, depending, um... Yeah, mostly, mostly it's images.

**[1:26:33](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5193s)** Audio is sort of, uh, audio-only sessions, there's more kind of context you can keep in the window. But then as you're adding kind of video frames to it, uh, it does,

**[1:26:46](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5206s)** yeah, compress it. Uh, yeah. In the... Oh, yeah, yeah.

**[1:26:57](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5217s)** Um, is there any real-life use cases that this is being used for that's very creative from a, like, a business context?

**[1:27:06](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5226s)** Very-

**[1:27:06](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5226s)** Obviously, what you've done today is a lot of fun, but, like, applying it to, to business. Is there any businesses that are actually doing this really well right now?

**[1:27:14](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5234s)** Yeah. Um, I mean... So Shopify has it in production with Shopify Sidekick.

**[1:27:20](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5240s)** Mm.

**[1:27:20](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5240s)** Um, there is, uh, a bunch of... So, like, uh, actually one that I really enjoy if you Gemini Live API blog.

**[1:27:32](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5252s)** Uh, we had kind of a, a case study, which is, um, this startup. Yeah, so I mean, Stitch is using it as well. You can, like, vibe code w- w- vibe design with your voice in Stitch.

**[1:27:47](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5267s)** But then, you know, Stitch is built by Google, so, um, you know, you probably gotta discount that. Um, Waymo is also integrating it, so, um, you know, we... First we got rid of the drivers in the cars, and then, you know, you do wanna talk to someone in the car, you can then, uh, talk to Gemini, uh,

**[1:28:06](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5286s)** in the future. So they, they are working on that. Um, I like this one. So this is, uh, Hey Ado. Um, it's a, it's a great startup from Argentina.

**[1:28:17](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5297s)** Uh, so they are building these, um, voice, uh, sort of companions for the elderly, uh, in combination with, uh, kind of an app, uh, for sort of the caretakers or, you know, the, the, the, the children of the elderly, where, you know, they can get notifications sh- yeah, should the elderly mumble about something that...

**[1:28:41](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5321s)** No. But so it's, it's a, it's a really nice interaction where, like, the multilinguality, um, really shines, you know. Because, like, in Argentina, uh, you know, a lot of it would be Spanish.

**[1:28:53](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5333s)** Um, but there's a nice example you can kind of look at, um, which is really sweet.

**[1:29:00](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5340s)** I came here... I came to visit my grandma, Maria. I want you to say hi to her but remember she-

**[1:29:03](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5343s)** Yeah. You might... You, you can, you can look at it in your, in your own time. Uh, and then I think there was another one. So, um, yes, it is somewhat

**[1:29:14](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5354s)** more of a future music use case, just kind of looking at, you know, some of the rough edges and limitations. And I think for now, if you're,

**[1:29:24](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5364s)** you know, like in, in a real business use case, you might be, you know, better off with kind of the cascading pipeline because it gives you sort of the observability at each step of the pipeline.

**[1:29:39](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5379s)** Um, which kind of with the, the real-time, you know, native audio, um, you don't really have that fine-grain control and observability in terms of, you know, plugging into, say, like rewriting the response before it's being said.

**[1:29:56](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5396s)** Um, you know, obviously there are certain benefits with that in terms of the natural flow of the conversation, but for certain business use cases it might, might just not be there yet.

**[1:30:06](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5406s)** So it is somewhat, you know, a bet in the future of, like, what, uh, kind of real-time conversational interactions will look like in the future. Um, but yeah, depending on your business use case today, uh, it might not be the best fit just yet.

**[1:30:25](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5425s)** Are the transcripts all stored and available?

**[1:30:29](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5429s)** Uh, no. So you... In the session, you can't, uh, retrieve them, so you would have to store them on your, on your end. Um,

**[1:30:37](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5437s)** a- again, so that is sort of where the, um, integration partners come in. So if, uh... Yeah. So LiveKit, Pipecat, they all have, like, really good offerings to, you know, store the entire audio as well as the entire transcript and sort of give you additional observability tooling on top of that as well.

**[1:31:01](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5461s)** Um, so it's not something that is kind of all available sort of,

**[1:31:06](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5466s)** you know, from just the Google side. Uh, so that's something we're currently, we're relying on kind of the partner integrations to, to sort of give you that additional functionality.

**[1:31:17](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5477s)** Yeah. The issue I always see- Oh, sorry. Uh, behind you. Okay. Yeah.

**[1:31:22](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5482s)** Do you wanna go first?

**[1:31:23](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5483s)** Uh, no. [REDACTED:gender] first.

**[1:31:25](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5485s)** Okay. Um, so you said that this is not, you know, like super business ready for more s- more complex use cases, but what are your thoughts, for example, in, um, replacing interview, interviews for recruitment using this?

**[1:31:40](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5500s)** Yeah. I mean, I'm not sure I would, you know, replace your entire interview pipeline with that, but I think it is a great scenario, you know, for certain steps in the interview process or, you know, being able to screen more candidates, for example.

**[1:31:58](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5518s)** Um, yeah. I do-

**[1:32:01](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5521s)** Do you think it's, is that ready?

**[1:32:04](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5524s)** Do I think that's ready? Um-

**[1:32:07](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5527s)** Because there's a lot of, like- Um, context that you also wanna give it, right? Especially even if it's like a first screen or the quick screens that you're mentioning, you still want to put some criteria that would guide guardrails on how to guide the, the conversation.

**[1:32:22](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5542s)** And then the second part to this is also,

**[1:32:26](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5546s)** can it work, for example, with if my company's in a, a Google environment, Google Meet, right? Right now we have auto transcript, so can you put these tools together?

**[1:32:39](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5559s)** Um, yeah. So it is, uh, a preview, so it is something you can use in production. Um, depending on your use case, I think you need to evaluate, like, you know, do you need like SOC 2 to- z- sort of there's potentially a bunch of things that you need to build around it for it to actually fit

**[1:33:00](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5580s)** your business use case. Um, so yeah, it is ready for experimentation. [laughs]

**[1:33:12](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5592s)** Does that help?

**[1:33:13](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5593s)** I mean, I think that's what we're doing a lot in the company, is experimenting.

**[1:33:18](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5598s)** Yeah. Yeah. Uh, oh, yes.

**[1:33:22](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5602s)** Um, an issue I always have is when I'm demonstrating voice agents, a lot of people are talking, [laughs] and it's pr- uh, it can't differentiate the speakers between each other.

**[1:33:33](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5613s)** So is there a solution for this already?

**[1:33:37](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5617s)** Uh-

**[1:33:37](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5617s)** Like, train it on a voice sample or something

**[1:33:39](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5619s)** ... in terms of like identifying the different speakers?

**[1:33:42](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5622s)** Yeah, and so it only listens to you if it's your agent, for instance.

**[1:33:46](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5626s)** Oh, interesting. Um, it only listens to you, so it needs to-

**[1:33:54](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5634s)** Imagine you have a coding agent and somebody makes a prank and says, "Delete the f- file" or-

**[1:33:59](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5639s)** Yeah

**[1:33:59](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5639s)** ... stuff like that. You don't want that. [laughs]

**[1:34:01](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5641s)** Yeah, no, that's, that's interesting. No, I don't think there's any specific ability to sort of like say, "Just listen to me." Um, so there is sort of,

**[1:34:15](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5655s)** kind of this proactive audio where you can tell it to kinda only respond in certain,

**[1:34:23](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5663s)** you know, to certain contexts, so like ignore things that aren't relevant to the conversation. Um, so to some extent, that works. Um, but I don't think it's super reliable at the moment where you'd say like, "Only listen to me, ignore anyone else."

**[1:34:39](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5679s)** I've done that with Parakeet from NVIDIA, where you can train a little 10 seconds, and it can differentiate the speakers that way.

**[1:34:46](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5686s)** Nice.

**[1:34:46](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5686s)** But it would be nice to have something like you talk to it, and then it recognizes your voice-

**[1:34:50](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5690s)** Yeah

**[1:34:50](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5690s)** ... and ignores the other voices for the rest of the session.

**[1:34:53](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5693s)** Ignores everyone else. Mm, that's cool. That's a great, great idea. Yeah. Thanks.

**[1:34:58](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5698s)** Uh, yeah, I think in, in the... Yeah.

**[1:35:02](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5702s)** What does thinking look like? Uh, is it, does it think in text, or is also thinking in speech?

**[1:35:09](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5709s)** Yeah, so you get the thinking, uh, only in, in text. So there's, uh, text events, uh, on the WebSocket channel that, um... So you can, you can opt into getting the thinking, um, as text.

**[1:35:25](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5725s)** Yeah. It wouldn't speak out the thinking. Yeah.

**[1:35:28](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5728s)** Uh, thanks for the demo and, uh, for being brave to go up against the demo gods. Um, I had a sort of question around the multimodality side of things.

**[1:35:37](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5737s)** Mm-hmm.

**[1:35:37](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5737s)** Uh, one of the areas that I really want, uh, good text to... No, speech-to-text models is having them be grounded in what I'm looking at. Like, when I'm coding, I wanna just, you know, word vomit into Cursor, or sorry, Antigravity, uh, and have it understand the context and, you know, when I say something that is a specific

**[1:35:57](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5757s)** class name, it should just actually use that. Um, how does that work inside of this framework? Like, would, would this be a way to actually do, do that grounding, or would you recommend some other API for that?

**[1:36:09](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5769s)** Um, and this is for... So, so general Gemini models are really good at audio understanding. So, um, if your use case doesn't require like fully real-time transcription, I would actually recommend using like Gemini 3 Flash, um, to basically

**[1:36:33](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5793s)** transcribe but also get, you know, like ingest context and sort of basically get contextually aware transcription. Um-

**[1:36:44](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5804s)** Does that go before the text, uh, before the sample, or... You can do it at the same time. So when you are in your editor, right, you have maybe like two files open with main.py and util.py, and you can provide...

**[1:36:58](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5818s)** So since we are multi-modal, you can provide the file as text input and your audio as audio input in the same request. And then it has like awareness of both, and it can use both.

**[1:37:10](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5830s)** And it can, I don't know, like generate new code or do something else. I think Stitch does this in a way. I'm not sure like if you can show it or not.

**[1:37:17](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5837s)** But in Stitch, you have like, uh, Figma-like mock-ups, and you can speak to it. So you can like... It has the visual awareness plus the audio input on, I don't know, which button you should create.

**[1:37:29](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5849s)** And if you only have one button, it knows which button it has to change.

**[1:37:34](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5854s)** Yeah. There is, uh... So I mean, depending on your use case, if you need it to like be fully real-time conversational, um, then yeah. So you can kind of use text to sort of ingest additional input or, you know, imagery if it makes sense.

**[1:37:51](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5871s)** But then again, that, you know, reduces the context, um, window size. Um, or, you know, if you don't need kind of the fully real time, um, then like using Gemini, you know, just Flash to, you know, transcribe is actually pretty good

**[1:38:18](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5898s)** ... every second I send a new image. But if you need, like, visual awareness and your visual doesn't change, you can send the visual as, like, the first input, then speak for five seconds and not send an additional image, then you are not using so much context.

**[1:38:34](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5914s)** I think, like, one image is around 1,200 fil- uh, 1,200 tokens.

**[1:38:38](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5918s)** Yeah.

**[1:38:39](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5919s)** So not too much. Um, so if you are, like, in your editor, you want real time, you basically can use the API. First input is send real-time image, and then send real-time audio, and then you stop basically, and the model has the image input and the audio input and can respond to it.

**[1:38:54](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5934s)** So you... There's no need to stream the image consistently if you don't, if it doesn't change or if you don't need, like, it to react to it.

**[1:39:03](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5943s)** Yeah. Cool. Yeah. Uh, I think we have a bit more time. Uh, there in the back. Yeah. How do we get you the microphone?

**[1:39:17](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5957s)** Sorry.

**[1:39:17](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5957s)** Or do you just wanna sh- shout it out? Oh, yeah. [laughs] We'll do a...

**[1:39:23](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5963s)** Thank you for your interesting presentation. Uh, I have a question about the, uh, personalization or adaptation. Can it, uh, recognize the speaker's level or the knowledge during the interaction, and then based on the speaker's knowledge, produce the result or not?

**[1:39:40](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5980s)** Sorry, can you repeat? Can it, uh, g-

**[1:39:42](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5982s)** Can it, uh, recognize the speaker's knowledge or the background during the interaction to produce the response based on the speaker's knowledge or something like that to personalize itself to the-

**[1:39:54](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5994s)** So you, you want to ingest kind of initial context? Is that what you're saying?

**[1:39:59](https://www.youtube.com/watch?v=cVzf49yg0D8&t=5999s)** Not context. For example, suppose you are talking to that about the civil engineering, and can it recognize I'm a civil engineer, and based on my knowledge, produce the result, use the advanced keyword in civil engineerings or not?

**[1:40:13](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6013s)** Based on my knowledge. So you would, you would have to, if it's, like, special- specialized knowledge, you would have to give it a way to access that knowledge.

**[1:40:23](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6023s)** Oh, that it doesn't have any memory to recognize the human's background or to find the main context of the information, uh, of, of the interaction, and based on that, produce the next result.

**[1:40:38](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6038s)** So you, you have to somehow feed in that knowledge. So you could either do that sort of before you, you know, like, as you set up the session. You can ingest kind of the, the knowledge as initial context, for example, and then it has that in context to talk about.

**[1:40:55](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6055s)** Or you would give it kinda function calls to access knowledge sort of during the session as you, as you converse.

**[1:41:03](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6063s)** Yeah, I see. Thank you.

**[1:41:04](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6064s)** Does that...

**[1:41:05](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6065s)** Yeah, no. I was to find that, uh, look at the GPT, for example. During the some turns, it can find the speaker's or the user's knowledge or the main concept of the information, and based on that, the GPT can produce some results.

**[1:41:21](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6081s)** That means step by step, gradually it personalize to the main context of the conversation. So my question is, can it, step by step, personalize itself to the main context of the in, uh, of the interaction, and then produce the result to point to the...

**[1:41:39](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6099s)** Yeah.

**[1:41:40](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6100s)** So, like, as long as the, the context stays within the context window during that conversation-

**[1:41:46](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6106s)** Yes

**[1:41:46](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6106s)** ... yeah. It, it would... It can-

**[1:41:48](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6108s)** Okay

**[1:41:48](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6108s)** ... just, like, it can identify different speakers and sort of remember what was said in the conversation. And, like, if they introduce themselves with their name as well, it can remember kind of that person's name.

**[1:42:03](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6123s)** Yeah.

**[1:42:03](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6123s)** And so, like, yeah, that's kind of the, the, the audio understanding sort of within Gemini.

**[1:42:09](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6129s)** Thank you.

**[1:42:09](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6129s)** Okay, cool. Uh, yeah. Do you just wanna pass it forward there?

**[1:42:15](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6135s)** Yeah, forward.

**[1:42:16](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6136s)** Yeah. [laughs] [coughs]

**[1:42:18](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6138s)** Yeah. Uh, thanks, uh, for the nice presentation. Uh, could you share maybe some, um, of your experience on how to evaluate these, um, live, uh, voice apps? Because I can imagine that this becomes a lot more complicated than typical apps.

**[1:42:34](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6154s)** Um, yeah. I've... So i- it definitely depends on your use case in terms of, like,

**[1:42:43](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6163s)** uh, you know, like, what are your requirements in terms of, you know, do you have HIPAA? Do you have SOC 2? Like, what is, uh, the amount of function calls, the amount of guardrails?

**[1:42:56](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6176s)** So there's definitely a lot. You know, these demos are nice and, and fun, but, like, to bring that in a bus- business context, there are definitely a lot more, um, steps involved.

**[1:43:09](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6189s)** Uh, and so that is kinda where the partner integrations come in. So, uh, you know, LiveKit has built kind of their entire business around sort of giving you all the batteries around sort of voice agents.

**[1:43:21](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6201s)** And so I would recommend if, you know, sort of looking at the partner integrations for the sort of real business use cases potentially.

**[1:43:31](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6211s)** Thanks.

**[1:43:35](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6215s)** Cool. Yeah.

**[1:43:41](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6221s)** I hope you don't mind if I just ask a simple question about the Interactions API, going back to a previous talk.

**[1:43:46](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6226s)** Yes, please.

**[1:43:47](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6227s)** When's that gonna be available on Vertex?

**[1:43:49](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6229s)** Um, hopefully soon. I mean, if you speak to some Google Cloud person, some Vertex person, the more you tell them, "I need it on Google Cloud," the, the easier it gets. [laughs] [laughs]

**[1:44:02](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6242s)** Will do.

**[1:44:02](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6242s)** Yeah, it's certainly not in our control. Um-

**[1:44:04](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6244s)** Okay. Yeah, that's fair. That's fair. That's cool. Thank you.

**[1:44:05](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6245s)** But, but, I mean, it, the API will be the same, so you can start today on Gemini API, uh, start testing. If you need higher rate limits, anything else, you can, like, always reach out.

**[1:44:17](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6257s)** If you need Vertex enterprise specific features, then you might need to wait a little bit.

**[1:44:24](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6264s)** Uh, can I ask, like, in terms of, like, PII in any, like, conversation history, do you know how that's, like, stored in terms of, like, like, data sovereignty? Can you specify your own data sources, or is that all handled, like, back-end, um, with- with- like, within the API?

**[1:44:37](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6277s)** So you can always disable storing anything. So we have a store equals false flag, so we would not store anything. But not storing means no server-side state. So if you would like to use this, that's a bit difficult.

**[1:44:49](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6289s)** For other Vertex features in terms of data sovereignty, where you call the model, I would expect them to be, like, similar to generateContent. So if they have it today, they will have it there in the future as well.

**[1:45:00](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6300s)** Okay. Cool. That's great. Thanks. Appreciate it.

**[1:45:07](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6307s)** Cool. Uh, one last one. No? Okay. Ah. [coughs]

**[1:45:13](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6313s)** Sorry.

**[1:45:13](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6313s)** No, please.

**[1:45:16](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6316s)** Thank you. So I have a question about, uh, hallucinations. So we-

**[1:45:21](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6321s)** Sorry, the what?

**[1:45:22](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6322s)** Hallucinations.

**[1:45:23](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6323s)** Yes.

**[1:45:23](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6323s)** So you've have shown some examples, uh, with the weather that, uh, [laughs] didn't work so well. Uh, but, uh, how do your clients actually deal with that stuff on production?

**[1:45:38](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6338s)** Because I can imagine that for, like, some examples that we've seen here, this is fine, but, uh, in real life this is a different story. So can you give some best practices or how to deal with that?

**[1:45:49](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6349s)** Yeah, definitely. Um, so I mean on, uh, for the demos, the, there's definitely a lack of best practices in terms of, like, system instructions and, you know, there's a lot that you can do sort of with- [coughs] ...

**[1:46:04](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6364s)** uh, the, you know, better system instructions to, uh, have the agent actually follow, um, the system instructions and not, you know, go off and, like, hallucinate the weather, for example.

**[1:46:16](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6376s)** Um, so yeah, I think we, we have, like... There's some best practices docs, um, so I'd recommend kinda going through, through those. We have an example as well, sort of, you know, how to sort of structure, um, your, your system prompt and sort of put, you know, your guardrails in there, guidelines and, um, kind of the tool

**[1:46:37](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6397s)** definitions as well. And so once you've built that up, uh, the agent gets a lot better, you know, at following the system instructions and kind of staying within those, those parameters.

**[1:46:53](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6413s)** Cool. Cool. Um, yes, thanks so much everyone. I, I do apologize for the hiccups, but we, we learned something, and we'll, we'll improve upon it. Uh, but yeah, would love for y'all to test it out and, um, you know, let me know over the next couple days, I'll be around, what you find, and let me know your

**[1:47:12](https://www.youtube.com/watch?v=cVzf49yg0D8&t=6432s)** feedback. Thank you. Cheers. [applause] [upbeat electronic music]
