---
title: "The Voice-First AI Overlay: Designing Conversational Co-Pilots - Gregory Bruss"
video_id: "y9YQc9a3gNw"
url: "https://www.youtube.com/watch?v=y9YQc9a3gNw"
upload_date: "2025-06-03"
date_precision: "exact"
duration: "16:44"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2137
---

# The Voice-First AI Overlay: Designing Conversational Co-Pilots - Gregory Bruss

[Watch on YouTube](https://www.youtube.com/watch?v=y9YQc9a3gNw) · uploaded 2025-06-03 · 16:44 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/y9YQc9a3gNw-voice-first-ai-overlay-designing-conversational-co))

## Transcript

**[00:01](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=1s)** Hi, my name is Gregory, and today I'm gonna be talking about the Voice-First AI Overlay, designing conversational co-pilots.

**[00:12](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=12s)** So conversation is the oldest interface. You can think of voice as our original API.

**[00:22](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=22s)** It's the modality that we mastered even before fire.

**[00:27](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=27s)** But when you're actually talking to someone in live interaction, AI can't really help. It's essentially locked out of the conversation.

**[00:39](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=39s)** So this talk really was just a way to explore this question, which is, as AI systems grow more powerful,

**[00:48](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=48s)** can we find ways of keeping humans in the loop with that progress and on track with that progress through what is our most natural interface, the interface of voice?

**[01:03](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=63s)** There's a few reasons that this seems like it's on the horizon. The first is that we are developing highly specialized agents that can perform these incredible tasks over longer and longer time horizons.

**[01:19](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=79s)** And we also have the entire voice AI wave, where we have conversational agents that make AI very accessible. You can have a call with a conversational voice AI. It has access to tools.

**[01:33](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=93s)** It can search for something. It can come back to you with that information.

**[01:37](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=97s)** So we have those two explosions ongoing, but it seems like the user experience for ambient agents that respond not to a text chat or to a message, but rather to an event, uh, is still being defined.

**[01:54](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=114s)** So there was a great talk on this by, uh, Harrison Chase, uh, last month called Ambient Agents and the New Agent Interface. And this talk is just a way of exploring, uh, what might be some future options there.

**[02:10](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=130s)** So there are currently these two waves ongoing. The first is the agent capability wave. Uh, agents are getting more powerful over time. We have better ways of designing RAG systems, multi-step tool calling, uh, acting over longer and longer time horizons.

**[02:25](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=145s)** There's also this entire agent orchestration, uh, piece to it as well. And then there's the voice technology wave. So time to first token is reducing, uh, latency has improved a lot, and it also looks like full duplex speech-to-speech models are on the horizon.

**[02:45](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=165s)** So if we try and combine these two, is there a way of offering real-time assistance via agents but in an ambient setting, conversational setting?

**[02:59](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=179s)** So there's a demo which is real-time conversational assistance in the context of a live foreign language call, in the case where you do not necessarily speak the language fluently.

**[03:12](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=192s)** And what you'll see in the demo is caption scraping, smart debouncing, managing the context so that the suggestions, foreign language suggestions that the LLM is giving are, uh, in line with what's happening in the, in the call.

**[03:27](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=207s)** Uh, there's an entire LLM pipeline around that, around suggestion endpoint, translation endpoint, and all of this comes together within this voice-first AI overlay, which is then rendered. [French and German spoken]

**[05:11](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=311s)** So I'll just define the overlay paradigm.

**[05:33](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=333s)** A voice-first AI overlay sits alongside human-to-human calls and adds real-time assistance into that call, but without becoming a third speaker. So it is native to voice in that these two speakers are, of course, speaking with each other, but it does not try to actually participate in the call itself by having a sort of group setting.

**[05:58](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=358s)** So the typical voice AI interaction is you have a human speaking with an AI. That AI can then have access to tools. It can look up some information, get back to you.

**[06:07](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=367s)** But the overlay paradigm is different You have a human and a human speaking with each other and an AI operating in between to enhance and augment the dialogue. So in the case of the demo, the overlay is listening passively to the natural dialogue and then is surfacing relevant help under a specific context, uh, in that call.

**[06:28](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=388s)** So language suggestions, phrase suggestions, definitions, things like that. And otherwise, it stays out of the way until it is needed. So you can think of it like overlay enables an ambient agent, but that is conversationally aware because it exists only within that conversational moment.

**[06:51](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=411s)** Where would overlays fit in? So there are many layers, uh, of the stack and, and in the landscape currently. We have core speech models, [lips smack]

**[07:01](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=421s)** uh, to go from, you know, speech recognition, text-to-speech. We have, uh, intent and agent frameworks, so agent orchestration, for example. The overlay wouldn't necessarily, uh, be the agent itself, but it can decide when and where an agent surfaces or whether help from an agent surfaces.

**[07:21](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=441s)** It doesn't necessarily need to be concerned with the internals of that agent. There are also meeting bots or note-takers. These happen after the fact. They don't really happen in flow during a live interaction.

**[07:35](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=455s)** There are voice avatars and full AI callers, which is, uh, a v- a very interesting field right now. [lips smack] Um, but with overlays, it's not that they participate in the dialogue directly.

**[07:46](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=466s)** They simply try to give a way of amplifying the humans that are in the room. And part of that is in order to do that, there needs to be UX research on cognitive load, overlay design, timing, and this whole intersection of human-computer interaction plus AI UX research.

**[08:10](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=490s)** Besides the design challenges, there are also engineering challenges to be aware of. So with normal voice AI systems, uh, latency is the most important thing. But with overlays, it's a little bit different because you're not constrained necessarily by, uh, you know, a voice agent getting back to you within a 200 to 400-millisecond window where it will feel

**[08:35](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=515s)** off if it's 400 milliseconds too late. The thing is, though, if an overlay is assisting a live conversation and that help comes early, it's an interruption. It'll interrupt the conversation.

**[08:47](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=527s)** If it comes late, then you've missed the opportunity for the help to be of highest value, so it's useless.

**[08:55](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=535s)** If the help arrives, but it's loaded with the wrong context, then it's kind of spam. And even if all of that goes correctly, uh, if that help arrives but derails the ongoing conversation, then it's not usable because it hasn't really respected the conversational flow, the conversational rhythm of the two people who are speaking with each other.

**[09:20](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=560s)** And through all of that, the latency still has to be well managed throughout.

**[09:27](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=567s)** So if I could summarize it, it's timing, relevance, attention, and latency.

**[09:37](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=577s)** Now, for this design landscape, there's some principles that we can think about. Say the first is that for any overlay, we need to provide transparency and control, so you should be able to decide how much the overlay is actually, uh, getting involved in the conversation.

**[09:57](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=597s)** It should enforce minimum cognitive load. So it could be the most intelligent, uh, system in the world, but if it's

**[10:06](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=606s)** entering the conversation in such a way that it overloads the speakers and derails their, their conversation, then I think, um, that's, that's difficult. I don't think it would be very usable in this case.

**[10:17](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=617s)** And the third is an interesting one, which is allowing progressive autonomy. So in some cases, you know, if you're new to a field or something, you need a lot of help at the beginning.

**[10:30](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=630s)** But over time, you also want to moderate how much help you're getting so that you can also make sure that you are, uh, learning in the right way. So finding ways to allow progressive autonomy, I think, is a key design principle.

**[10:46](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=646s)** If you try to build one of these systems, uh, you will almost certainly encounter these four challenges. So I've listed them here as the four horsemen of overlay engineering.

**[10:59](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=659s)** The first is jitterbug input. So when someone is speaking, they might pause to take a breath, uh, and there'll be a, a moment where the speech-to-text is no longer running.

**[11:11](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=671s)** So yeah, debouncing is quite important there. Context repair is also very important. If you aim to give live assistance, then you're probably working with a sub-second speed limit, so the entire pipeline has to be optimized.

**[11:26](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=686s)** The third is when help arrives, it could come too early, so premature interrupt, or it could come, uh, way too late or not at all, so no-show. And the way to try and think about that is if you have very good conversational awareness, you know at what point, uh, it is the right time to step in and,

**[11:48](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=708s)** and help. The fourth is glanceable ghost. So you can think of it like attention is a kind of currency, and every time, uh, a hint arrives, it taxes the attention of the person that's seeing it.

**[12:03](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=723s)** So it shouldn't be, for example, if it's an overlay in a video call, like, you know, completely obstructing the field of view. Needs to be flexible, needs to be dismissible.

**[12:13](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=733s)** There's a lot of stuff around, uh, user, user interfaces that, uh, can be helpful here.

**[12:21](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=741s)** What excites me about this space? So I would say that I find it really exciting that latency is now within striking distance. We can thread round-trip calls to a fast provisioned LLM provider, um, in, yeah, 500, 700 milliseconds.

**[12:39](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=759s)** Time to first token is very low in some cases. I've seen people get, uh, yeah, very, very quick, uh, responses back.

**[12:47](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=767s)** Another angle is how to make the entire thing private by design. So we're seeing models become increasingly capable, even though they're smaller. Uh, if you do run this entirely on-device, how would that work?

**[13:00](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=780s)** You know, how can we make sure that we can get the same level of intelligence but keep it private by default on-device inference? I think that's an interesting angle.

**[13:09](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=789s)** The third is how to inject a strong user experience ethos into the entire concept. So a UX stance that values

**[13:21](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=801s)** human conversation, uh, and, and re-really respects it. Like it's something that is very native to human beings, and yeah, in many ways, kind of something that should be protected.

**[13:35](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=815s)** And I think the fourth angle is, um, more speculative, but voice as a linkable surface. So if you have, uh, ambient agents in the context of calls or, or, or, uh, live, live human conversations, can they be linked in some way?

**[13:54](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=834s)** How would you orchestrate that? I think that's an interesting, uh, piece.

**[14:00](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=840s)** Where I'm curious. So one thing that I'm curious about is that ASR errors can cascade.

**[14:08](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=848s)** So, uh, if you have a word error rate of 5% and in some of those cases you transcribe don't to do, for example, so I do want this versus I don't want this, uh, the overlay might give the wrong advice.

**[14:23](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=863s)** So how to, how to deal with that, um, pairing it with the amount of conversational context that you have would be one way. But yeah, this is something that I'm quite curious about how to, how to think about.

**[14:35](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=875s)** Another thing is prosody and timing complexity. So

**[14:40](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=880s)** because we've had voice for so long, and we've really evolved with, with voice, uh, we are hardwired to detect even micro intonation signals, and those are all lost when we just convert straight from speech to text.

**[14:56](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=896s)** So I think that's also something that I'm wondering about. H-how much-- W-what is the quantity of that information loss? And can you still get relevant assistance even if everything is flattened from speech to, to text?

**[15:10](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=910s)** And then, of course, the security surface. So if you have agents actually interacting in live conversations, um, what security risks does that pose? It, it, it feels like a completely new security surface to think about.

**[15:25](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=925s)** And, uh, yeah, it would be interesting to look into that further as well.

**[15:31](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=931s)** Extensions and future directions for voice-first overlays. So one is, um, it does look like full duplex speech models are on the horizon, where you do not convert from speech to text in order to do anything.

**[15:45](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=945s)** You take just the raw audio through a speech model. It does not get converted into text. You have audio features. Can you provide contextual suggestions in an overlay paradigm just with that?

**[15:57](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=957s)** I think that's interesting. Another thing is multimodal understanding. So being able to see the live call or the live video, uh, might give information that makes the AI interaction more helpful.

**[16:12](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=972s)** And then speculative execution and, and caching. That's also quite interesting.

**[16:17](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=977s)** So yeah, I think overall, uh, it's a very interesting space to be in, and I think in many ways, just with how voice AI has exploded, it does seem like the future is conversational.

**[16:31](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=991s)** Seems like the technology is ready, but the interfaces are not.

**[16:37](https://www.youtube.com/watch?v=y9YQc9a3gNw&t=997s)** And, uh, yeah, thanks for listening. I've dropped my email there. Thanks.
