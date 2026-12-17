---
title: "Give Your Chat Agent a Voice — Luke Harries, Head of Growth, ElevenLabs"
video_id: "DCZZ3AJKzuc"
url: "https://www.youtube.com/watch?v=DCZZ3AJKzuc"
upload_date: "2026-05-09"
date_precision: "exact"
duration: "8:12"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1365
---

# Give Your Chat Agent a Voice — Luke Harries, Head of Growth, ElevenLabs

[Watch on YouTube](https://www.youtube.com/watch?v=DCZZ3AJKzuc) · uploaded 2026-05-09 · 8:12 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/DCZZ3AJKzuc-give-your-chat-agent-voice))

## Transcript

**[00:00](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=0s)** [upbeat music] And so really excited to talk to you about giving your chat agent a voice.

**[00:20](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=20s)** Um, and twenty twenty-five was the year of the chat agents. And I think you either, like, died a SaaS or you became AI first by adding a chat agent to your app.

**[00:31](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=31s)** And so lots of you probably saw this tweet which went viral where it was, uh, Linear, PostHog, Attio, where they all went and added their home screen is now the chat interface.

**[00:42](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=42s)** And I actually really agree with this. It's like that's the default way that you want to now be interacting with AI. You can use the tool calling. You can use the RAG.

**[00:50](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=50s)** It's just very declarative. It's a great quick start. You even have the government doing the same. This is the GOV.UK, um, approach into chat agents. Chat's cool, but it doesn't feel like you're building the future though.

**[01:03](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=63s)** And I really think voice is this natural medium. It's way quicker. It's way more interactive. It's also much more accessible, so lots of people who struggle with keyboards or dyslexia, voice is a much more natural medium, and it's also omni-channel.

**[01:17](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=77s)** As soon as you add voice, you unlock all these different type of interaction paradigms. So let's say you were PostHog, well, now your agent can actually join a Zoom call and start, like, correcting you if you're saying wrong stats.

**[01:30](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=90s)** Or, uh, if you're customer support, you can now add a phone line. And so what we really need to do is upgrade all these chat agents into voice agents.

**[01:40](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=100s)** And... Oh, there's a-- there's some transitions. Um, and what we found when we're building with companies is we first started ElevenLabs, we were like, "Okay, let's just build the best text-to-speech models in the world."

**[01:55](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=115s)** And then we kind of got pulled into this big solution of how do you now build these agents, and we're working powering customers like Revolut customer support. And all of them kind of end up looking like this, where you have this voice engine where you do the text-to-speech, the turn-taking, the speech-to-text.

**[02:11](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=131s)** You then have this agent orchestration, where you combine your LLMs, your RAG, your different tool calling, your-- all your integrations. Probably a bunch of us in this room have either built the same system or pitched the same slide.

**[02:24](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=144s)** But what we found is when we were starting working with these customers, loads of them went, "Yes, we're starting from scratch. That's great. Let's use this out of the box one."

**[02:33](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=153s)** Um, but for lots of them, they'd actually already built this, and they were like, "Well, hold on. I've already got my agent. I spent loads of time doing the evals, the transcriptions.

**[02:42](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=162s)** Why would I need to completely replace and rebuild with what I have?" And so that's why we're-- I'm giving you an early preview of a new product which will be coming out in a couple of weeks, where we've basically taken this Voice Engine bit and wrapped it up into its own first-class primitive, which makes it really easy

**[03:00](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=180s)** for you to add and wrap any existing agent. And so this is Voice Engine. We combine the best, uh, models, so speech-to-text with Scribe, which is the most accurate model, as well as the text-to-speech models like V3.

**[03:15](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=195s)** It's got this really advanced turn-taking, which is emotion context aware. It can tell when you're pausing. It does the semantic VAD as well, um, as well as all the different thousands of different voices and languages.

**[03:28](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=208s)** And really importantly for the folks in this room, we've really cared about what does the developer experience of this look like. And what's really cool about this is you've spent a ton of time building these complex chat agents, um, but to actually add voice to that is then remarkably simple.

**[03:46](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=226s)** And so this is what the server SDK looks like. We basically have this, uh-- You create your client. You then create your voice engine, and then you add this little wrapper to your existing chat agent where you basically attach it.

**[04:00](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=240s)** And then each time there's a new session started, it will kick off this loop and just kind of proxy all the stuff to your, to your existing chat agent.

**[04:10](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=250s)** Additionally, with the server SDK, we also then have the client SDK. And so this is like super simple. It's basically three lines you can then add, and you have a widget in your site.

**[04:21](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=261s)** Uh, one of the cool things you actually get for free as well is once you've started adding these client SDKs, you can then also add like telephony and CCaaS, and all of this is like pretty much out the box once you've wrapped it.

**[04:35](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=275s)** Um, and finally, we have a bunch of really beautiful, uh, well-thought-out UI components all based on the shadcn/ui and Vercel style. So you can actually just point your coding agent and give it a go.

**[04:47](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=287s)** Uh, what's cool is you can literally in about one prompt actually convert an existing chat agent to a voice agent. So I'll give you a quick demo now. Um, so this is like your generic chat support agent where we can go, "Hello, how are you?"

**[05:07](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=307s)** Perfect. It replies. Uh, so that works pretty well. And this is the code all running locally. Um, and we're-- When we release this, it will come with a skill which basically has all the best-in-class stuff.

**[05:20](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=320s)** And then it's literally one prompt which will then go analyze your code base, work out your chat agent, how to actually deploy it, work out how to wrap it.

**[05:28](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=328s)** Um, so it should be really cool and quick to do. I'll just show you some of the code that it ends up writing. So you can see here we've got the voice engine.

**[05:39](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=339s)** You attach it with each new, new session. It then starts proxying it. So it should be really simple and easy to add to your existing agents.

**[05:50](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=350s)** Where, uh, we can let it work in the background. Um,

**[05:55](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=355s)** cool

**[05:57](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=357s)** So that's a, that's an early glimpse of Voice Engine. I also think this is just, like, a really useful paradigm which more of the community should do, where we start kind of moving to this higher abstraction bundles instead of just the pure text-to-speech, speech-to-text.

**[06:10](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=370s)** So to summarize the two different things we now have for developers building these different voice engines, um, or voice agents. You've either got Voice Engine, which is fantastic. You spend all your time building these excellent chat agents.

**[06:24](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=384s)** You can just do this little wrapper with a nice SDK. Or if you want to use a full agents platform for conversational, we've got that out of the box.

**[06:32](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=392s)** It's very easy, very quick to prompt. Uh, end with a, um,

**[06:39](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=399s)** a, a prediction. I think these chat agents will either die chat agents or start adding voice. Um, I'm excited to work with lots of people in the room. We're also looking for some design partners, so if you want to be some of the first people to do this, we'd love to chat.

**[06:53](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=413s)** But thanks so much. [audience applauding] Cool. Yeah.

**[07:01](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=421s)** Um, how do you handle tool calling?

**[07:04](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=424s)** Yeah. The cool thing about this is, um, your chat agent actually normally does the majority of tool calling. So it's actually already built out on the back end here.

**[07:15](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=435s)** And so you can have this wrapper without needing to deal with any of the issues of tool calling.

**[07:22](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=442s)** We also, um, at ElevenLabs have the concept of either client side s- uh, tools and server side tools. So you can do some pretty cool stuff where you then, like, expose the tools on the very front end to, like, manipulate the DOM, and we're gonna add in a way where you can proxy some of these tool calls

**[07:38](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=458s)** to the wrapped agent. But most folks will already have all the tool calling already handled with the chat agents. But...

**[07:46](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=466s)** Thank you.

**[07:48](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=468s)** Cool. Nice. Thank you so much.

**[07:52](https://www.youtube.com/watch?v=DCZZ3AJKzuc&t=472s)** Thank you. [audience applauding] [upbeat music]
