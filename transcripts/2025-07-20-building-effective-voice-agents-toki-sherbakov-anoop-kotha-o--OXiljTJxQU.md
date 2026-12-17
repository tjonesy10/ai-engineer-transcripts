---
title: "Building Effective Voice Agents — Toki Sherbakov + Anoop Kotha, OpenAI"
video_id: "-OXiljTJxQU"
url: "https://www.youtube.com/watch?v=-OXiljTJxQU"
upload_date: "2025-07-20"
date_precision: "exact"
duration: "17:17"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3553
---

# Building Effective Voice Agents — Toki Sherbakov + Anoop Kotha, OpenAI

[Watch on YouTube](https://www.youtube.com/watch?v=-OXiljTJxQU) · uploaded 2025-07-20 · 17:17 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/-OXiljTJxQU-building-effective-voice-agents))

## Transcript

**[00:00](https://www.youtube.com/watch?v=-OXiljTJxQU&t=0s)** [on-hold music] Hello, everyone.

**[00:15](https://www.youtube.com/watch?v=-OXiljTJxQU&t=15s)** Thanks for coming to, to our talk here. Um, just to briefly introduce myself, I'm Toki. I lead the solution architecture team, uh, in the US for OpenAI, and I have Anoop here as well on the solution architecture team.

**[00:26](https://www.youtube.com/watch?v=-OXiljTJxQU&t=26s)** Uh, and we'll talk about building practical audio agents. Um, before I jump in, maybe a quick raise of hands. Who has either, like, built an audio agent or voice agent of some kind, or thinking about building an audio agent?

**[00:39](https://www.youtube.com/watch?v=-OXiljTJxQU&t=39s)** Okay, so like half-ish of the room. Okay, good to know. It's always good to know what, what people's interests are. So yeah, we'll talk a bit about, like, um, some of the things we, we've learned, where audio models are today, and then some of the kind of patterns and best practices.

**[00:50](https://www.youtube.com/watch?v=-OXiljTJxQU&t=50s)** So just to take a quick step back, um, gen AI applications broadly to date, as many of you all know, have been very text-based, right? This is, uh, models that really deeply understand, uh, and generate text with very much human-like fluency, and there's a lot of production applications out there built on text, and that's continues to scale.

**[01:07](https://www.youtube.com/watch?v=-OXiljTJxQU&t=67s)** I think we've really started to enter a bit more of this multimodal era where we now have models that can understand images extremely well. There's now models that can generate images really well.

**[01:17](https://www.youtube.com/watch?v=-OXiljTJxQU&t=77s)** If you were part of the ImageGen Studio Ghibli craze, uh, or Sora generates videos, for example. Um, and then now also audio. These are models-- We've had models like transcription models or text-to-speech models for some time, but now this kind of emerging speech-to-speech capability is getting a lot better.

**[01:33](https://www.youtube.com/watch?v=-OXiljTJxQU&t=93s)** And I would say now we, we will see, I think, a much more of an explosion of use cases around these modalities of images and video. And today we're really gonna focus on the audio modality, uh, across this.

**[01:42](https://www.youtube.com/watch?v=-OXiljTJxQU&t=102s)** So I, I would say, like, one important thing we're starting to see is that audio is really getting to that point where it's becoming much more usable at scale.

**[01:51](https://www.youtube.com/watch?v=-OXiljTJxQU&t=111s)** And again, we've had the transcription and the TTS side, but especially that speech-to-speech low latency experience. The models are getting, I would say, good enough and are kind of at this tipping point where you can start to m- really meaningfully build high-quality production applications at scale.

**[02:04](https://www.youtube.com/watch?v=-OXiljTJxQU&t=124s)** So I'd say before, the models were a lot slower, robotic, and brittle, and, and now they're a lot faster, expressive, and accurate. I'll show an example. The first one will show what the models were like not even six months ago.

**[02:15](https://www.youtube.com/watch?v=-OXiljTJxQU&t=135s)** It's a very painful example, so I hope you feel a bit of the pain, uh, in this.

**[02:20](https://www.youtube.com/watch?v=-OXiljTJxQU&t=140s)** Hello.

**[02:23](https://www.youtube.com/watch?v=-OXiljTJxQU&t=143s)** Hello. Please give me a topic for your haiku.

**[02:25](https://www.youtube.com/watch?v=-OXiljTJxQU&t=145s)** Uh-

**[02:28](https://www.youtube.com/watch?v=-OXiljTJxQU&t=148s)** Hmm. Well, you can see the, the initial delay. Um, that's actually honestly what the model-

**[02:33](https://www.youtube.com/watch?v=-OXiljTJxQU&t=153s)** Could you write me a haiku about whispers?

**[02:40](https://www.youtube.com/watch?v=-OXiljTJxQU&t=160s)** Silent air, faint words.

**[02:42](https://www.youtube.com/watch?v=-OXiljTJxQU&t=162s)** Actually, could you write me a haiku about stars?

**[02:43](https://www.youtube.com/watch?v=-OXiljTJxQU&t=163s)** Whispers drift through darkened rooms. Secrets linger near.

**[02:52](https://www.youtube.com/watch?v=-OXiljTJxQU&t=172s)** Dust slides through my hands. Sifted grains forget the weight. What is left behind?

**[02:58](https://www.youtube.com/watch?v=-OXiljTJxQU&t=178s)** So I hope you felt the pain a little bit, right? So these models are, uh... This is actually not just-- not even six months ago, right? The models are incredibly slow.

**[03:06](https://www.youtube.com/watch?v=-OXiljTJxQU&t=186s)** Um, they're very robotic in how they sound, uh, and they're quite brittle. So in that example, we actually tried to interrupt the model and tell it, "No, don't write a, don't write a poem about, uh, whispers.

**[03:16](https://www.youtube.com/watch?v=-OXiljTJxQU&t=196s)** Write one about stars." It wrote one about sand. I'm not sure where it got that from. So just showing you that's actually where it was. And then now if you, like, fast-forward to today, these are the models that, uh, for a very similar use case, kind of how they-- how they'll behave today.

**[03:28](https://www.youtube.com/watch?v=-OXiljTJxQU&t=208s)** Hello.

**[03:30](https://www.youtube.com/watch?v=-OXiljTJxQU&t=210s)** Greetings. Share with me a topic, and I shall weave a haiku for you, rich with emotion and imagery. What shall it be?

**[03:42](https://www.youtube.com/watch?v=-OXiljTJxQU&t=222s)** Can you make a haiku about whispers?

**[03:45](https://www.youtube.com/watch?v=-OXiljTJxQU&t=225s)** Whispers-

**[03:46](https://www.youtube.com/watch?v=-OXiljTJxQU&t=226s)** Actually, could you make a haiku about stars?

**[03:49](https://www.youtube.com/watch?v=-OXiljTJxQU&t=229s)** Stars, whispers of light, adorning the velvet night, eternal secrets.

**[03:58](https://www.youtube.com/watch?v=-OXiljTJxQU&t=238s)** So you can see it's much faster. It's incredibly expressive, emotional. You can steer it. You can get it excited. You can slow it down, and it's accurate. We interrupted it, and we had it change course and do something else, and it responded well.

**[04:08](https://www.youtube.com/watch?v=-OXiljTJxQU&t=248s)** Um, so the models are really, we do believe, at that good enough tipping point where you can start to build much more reliable experiences around it. Um, in terms of actually building on top of the, uh, audio models, there's really two emerging architectures that we see.

**[04:22](https://www.youtube.com/watch?v=-OXiljTJxQU&t=262s)** One is kinda the one that's been around for a bit, and then I'd say a little bit of the newer one, which I'll talk about. The existing one has been what we call kinda the chained approach.

**[04:29](https://www.youtube.com/watch?v=-OXiljTJxQU&t=269s)** This is s-stitching together these three approaches. You have audio come in, you transcribe it. You have some sort of intelligence layer with an LLM that does some sort of intelligence, and then finally, text-to-speech on the output.

**[04:40](https://www.youtube.com/watch?v=-OXiljTJxQU&t=280s)** Um, but again, this is stitching together three models. There's a lot of problems with this. It's slow across ti-- Again, it takes longer time to actually generate your output audio.

**[04:48](https://www.youtube.com/watch?v=-OXiljTJxQU&t=288s)** Um, it also has some lossiness across this, right? You kind of lose a little bit of the semantic understanding of the conversation. So really, this emerging pattern is more the speech-to-speech architecture, where it really, it takes these three models into a, um, single model, which for us it's the Realtime API.

**[05:03](https://www.youtube.com/watch?v=-OXiljTJxQU&t=303s)** Uh, and it does all these layers. It does the transcription, it does that intelligence layer, and then finally does the speech as the output. So this simplifies the architecture quite dramatically, really reduces the time it takes to output.

**[05:14](https://www.youtube.com/watch?v=-OXiljTJxQU&t=314s)** This is really good for low latency experiences. Um, and it doesn't have that lossiness problem. You actually are able to maintain semantic understanding across a conversation. So this is really kind of the emerging pattern we see.

**[05:25](https://www.youtube.com/watch?v=-OXiljTJxQU&t=325s)** And when building, there's some kind of key trade-offs and considerations to take into account, um, when building on top of these architectures, and we think it's kind of across these five main areas.

**[05:35](https://www.youtube.com/watch?v=-OXiljTJxQU&t=335s)** You have latency, you have cost, you have accuracy and intelligence, user experience, and integrations and tooling. And depending what you're building, your trade-offs will be different, right? So if, for example, you're talking about a consumer-facing application, um, the trade-offs are, are quite different.

**[05:49](https://www.youtube.com/watch?v=-OXiljTJxQU&t=349s)** Here... You care a lot about user experience. Um, these are usually a low latency experience that, um, a lot of end users are, are interacting with the model, so user experience matters a lot.

**[05:59](https://www.youtube.com/watch?v=-OXiljTJxQU&t=359s)** Latency matters a lot. It can't be slow. It needs to be really fast and interactive. But things like cost probably doesn't matter as much. It doesn't need to be accurate, not really, right?

**[06:06](https://www.youtube.com/watch?v=-OXiljTJxQU&t=366s)** It's more about expressiveness and quick answers. Um, and integrations and tooling, like you don't really need to integrate with, uh, SIP or like Twilio for, for a broader experience.

**[06:15](https://www.youtube.com/watch?v=-OXiljTJxQU&t=375s)** It's a pretty simple, um, uh, interaction. So things like this would really-- the Realtime API works really well for a consumer-facing application depending on these trade-offs. Now, if you go to customer service as another example, the trade-offs are different, right?

**[06:27](https://www.youtube.com/watch?v=-OXiljTJxQU&t=387s)** So here, accuracy and intelligence actually probably matters the most. You can't get an order number wrong. If it, uh, goes to delete an order instead of updating an order, that's a big deal.

**[06:36](https://www.youtube.com/watch?v=-OXiljTJxQU&t=396s)** So accuracy and intelligence matters probably the most. Integrations and tooling start to matter a lot more too, because now you have to integrate your, with your various internal systems.

**[06:43](https://www.youtube.com/watch?v=-OXiljTJxQU&t=403s)** You have to integrate with, yeah, SIP and phone providers if needed. Um, so those are probably the most important things. But user experience still matters, but you'll probably take a hit on that a little bit to make sure it's more accurate.

**[06:53](https://www.youtube.com/watch?v=-OXiljTJxQU&t=413s)** Again, latency still matters, but not as much because accuracy and intelligence matters more. And cost, um, you're saving a, a large cost for this anyway. So I think these are just the other considerations to, um, to take into account for customer service.

**[07:04](https://www.youtube.com/watch?v=-OXiljTJxQU&t=424s)** So for this, Realtime API might make sense for, uh, a situation where latency might matter the most. But if you care about determinism and accuracy and intelligence, then actually the chained architecture would make a lot of sense here too.

**[07:16](https://www.youtube.com/watch?v=-OXiljTJxQU&t=436s)** Um, but it's just important to consider what your trade-offs are depending on what you're trying to build. So hopefully that gives you-- paints you a picture a bit of like what to consider.

**[07:23](https://www.youtube.com/watch?v=-OXiljTJxQU&t=443s)** I'll hand it off to Anoop to talk about very specific patterns we've seen when working with customers building on this.

**[07:27](https://www.youtube.com/watch?v=-OXiljTJxQU&t=447s)** Cool. Awesome, Toki. Um, so maybe just like taking a step back, I think we've probably defined agent a bunch of times, but here's just like a cano- a canonical definition to hopefully keep everyone grounded for this session.

**[07:38](https://www.youtube.com/watch?v=-OXiljTJxQU&t=458s)** Um, think of an agent as some model, some set of instructions, so your prompts, the tools you give your model, and then the runtime, so like the guardrails, like how you do your execution environment.

**[07:47](https://www.youtube.com/watch?v=-OXiljTJxQU&t=467s)** Um, and generally, like when you're building voice agents, that's all the same things you should be worrying about, but there's also a few other things that are maybe a bit different that we're gonna focus on today.

**[07:57](https://www.youtube.com/watch?v=-OXiljTJxQU&t=477s)** Uh, so the main stuff is like your system design is probably a bit different than a traditional LLM agent. Um, it's probably a bit different on the prompting side and customization of the voice.

**[08:06](https://www.youtube.com/watch?v=-OXiljTJxQU&t=486s)** Um, the tools you're using, probably a bit different. Um, and then also evals and guardrails you might have to think about, um, as well. So these are the things we'll, we'll probably focus on that are like distinct when you're building specifically voice agents compared to like traditional agents.

**[08:21](https://www.youtube.com/watch?v=-OXiljTJxQU&t=501s)** Cool. So if you've all built, uh, maybe like a text-based agent, let's use like customer service as a canonical example. Um, you have like some user question. You have some sort of triage agent that's like a small model that it goes to other models here that will do like the harder tasks.

**[08:36](https://www.youtube.com/watch?v=-OXiljTJxQU&t=516s)** So you'll have like an o3 to do like the refund or maybe like an o4-mini to do some of the cancellation. Um, and typically that's like how you build a, a normal agent today.

**[08:45](https://www.youtube.com/watch?v=-OXiljTJxQU&t=525s)** Uh, for voice, one pattern that we're starting to see more and more of is some sort of like delegation through tools. So you would have like the Realtime API be your like frontline agent, so it does a lot of the normal interaction patterns that you're used to.

**[08:57](https://www.youtube.com/watch?v=-OXiljTJxQU&t=537s)** So it can respond to like the easy questions that you sort of want your model to answer and you know you're confident in your model answering. Um, but then there's also other questions that might be a bit harder, um, and then you want your model to like do a tool call to these other agents that are run

**[09:10](https://www.youtube.com/watch?v=-OXiljTJxQU&t=550s)** by smarter models behind the hood. Um, so that's a, a pattern that we'll show a quick video of, of like how this would work.

**[09:21](https://www.youtube.com/watch?v=-OXiljTJxQU&t=561s)** I've authenticated you now. What item would you like to return?

**[09:25](https://www.youtube.com/watch?v=-OXiljTJxQU&t=565s)** Yeah. I wanna return the snowboard I bought.

**[09:29](https://www.youtube.com/watch?v=-OXiljTJxQU&t=569s)** Got it. I'm reviewing the policy and will get back to you with next steps shortly.

**[09:34](https://www.youtube.com/watch?v=-OXiljTJxQU&t=574s)** So here's a scenario where we're actually using like a much smarter model, o4-mini, uh, and delegating to that because we don't want, uh, a smaller model like the Realtime API to handle that.

**[09:41](https://www.youtube.com/watch?v=-OXiljTJxQU&t=581s)** It looks like the return you are making is within the thirty-day return policy. We will process the return and send you a confirmation email with next steps shortly.

**[09:53](https://www.youtube.com/watch?v=-OXiljTJxQU&t=593s)** So that's like one pattern, uh, we've seen on the architecture side. Another point I touched on is like the, the way you basically customize your brand and what you're sort of building.

**[10:02](https://www.youtube.com/watch?v=-OXiljTJxQU&t=602s)** Uh, so the prompts you're using is a huge part of that. And the way to think about this is when you're prompting models today, uh, in the text-based world, you only can control like the instructions you're giving it and sort of what you want the model to do.

**[10:14](https://www.youtube.com/watch?v=-OXiljTJxQU&t=614s)** But in voice-based applications, you can also control the expressiveness of the voice and how you want the model to speak or sound. Uh, so this is like an example prompt here of, hey, you can control like the demeanor, the tone, the level of enthusiasm, all of those things that don't really get captured in a, in a text

**[10:30](https://www.youtube.com/watch?v=-OXiljTJxQU&t=630s)** agent that you do have much more control over in a voice-based agent.

**[10:36](https://www.youtube.com/watch?v=-OXiljTJxQU&t=636s)** Um, here's just a, a fun website you can use to play around with this, openai.fm, um, where you can play around with different voices and also click through just sample prompts that we've created.

**[10:45](https://www.youtube.com/watch?v=-OXiljTJxQU&t=645s)** Uh, this is just a great place to get started on like actually playing around with the expressiveness of voices and seeing that there is a ceiling and like a lot of fluctuation you can get in performance just by the prompts that you do use.

**[10:58](https://www.youtube.com/watch?v=-OXiljTJxQU&t=658s)** Uh, another side of this is when you're, when you're prompting models in the, the text-based approach, you probably have like a lot of few-shot examples of like, "Hey, I want you to do these few steps, uh, and then do these next few steps," um, and go through like, uh, a typical, uh, conversation flow.

**[11:15](https://www.youtube.com/watch?v=-OXiljTJxQU&t=675s)** Uh, the same thing you can sort of mimic in voice. So if you see in, in this picture, uh, there's like some idea of, "Hey, I want you to do some greeting," the description of it, and then the instructions for the users.

**[11:26](https://www.youtube.com/watch?v=-OXiljTJxQU&t=686s)** Um, and you can just go through that. So this is like a sample way of you to think through how you should be prompting models, especially for more complex tasks that you want the Realtime API to handle.

**[11:37](https://www.youtube.com/watch?v=-OXiljTJxQU&t=697s)** Uh, the next big bucket of things that are sort of important or maybe like a bit different for the voice agents you're building is tools. Tool use in general is like very- Uh, important because you want your model to connect to oth-other things that are sort of important for you.

**[11:52](https://www.youtube.com/watch?v=-OXiljTJxQU&t=712s)** Um, and the first step is honestly just start simple. You don't need to connect 10 tools or, like, 20 tools to a given model. Uh, keep the number of tool calls pretty limited for a given agent.

**[12:02](https://www.youtube.com/watch?v=-OXiljTJxQU&t=722s)** Uh, and that maybe goes back to the first diagram we, we showed of you wanna delegate to different models or agents to do different tasks. So here, a given agent, don't give it a ton of tools to start with, and then slowly add on more tools as needed.

**[12:15](https://www.youtube.com/watch?v=-OXiljTJxQU&t=735s)** Um, handoffs, so if you ever u- uh, use the Agents SDK, this is a concept of [chimes] if we have a given model, um, you wanna pass it to another.

**[12:23](https://www.youtube.com/watch?v=-OXiljTJxQU&t=743s)** Um, and here you can manage context between handoffs as well. So the thing to re-remember here is you might have a given agent, and you're going to another one, but you wanna keep the context the same between them.

**[12:36](https://www.youtube.com/watch?v=-OXiljTJxQU&t=756s)** Um, so a good pattern to do is actually summarizing the conversation state and then passing it to the other agent so you don't lose any of the, the context, and it's not lossy.

**[12:44](https://www.youtube.com/watch?v=-OXiljTJxQU&t=764s)** Uh, the final one is delegation, so the concept we showed a bit earlier of, like, using o3-mini or o4-mini to do the tool call. That's, like, natively built into the Agents SDK if you'd like to try it out.

**[12:56](https://www.youtube.com/watch?v=-OXiljTJxQU&t=776s)** Um, evals. So I think this is a pretty big part of the, like, voice experience, and maybe, like, breaking it down into, like, four key buckets. I think the first and most obvious thing is always start with observability.

**[13:12](https://www.youtube.com/watch?v=-OXiljTJxQU&t=792s)** Um, you're not gonna get very far if you don't know how your data looks. Um, so just make sure you have traces of what's going on with your agents, uh, the audio and everything, so you can actually look at it and take actions.

**[13:25](https://www.youtube.com/watch?v=-OXiljTJxQU&t=805s)** Um, and the next thing is when you're actually starting to do evals, like, the most important thing is actually have SMEs to label these data, um, and actually go and iterate on prompts from there.

**[13:35](https://www.youtube.com/watch?v=-OXiljTJxQU&t=815s)** It sounds maybe a bit too easy or it's, like, not the most appropriate or, uh, maybe the best approach, but it is the most effective that we've seen when working with customers.

**[13:46](https://www.youtube.com/watch?v=-OXiljTJxQU&t=826s)** Um, it lets you go a lot faster. Uh, and then from there, the next step is transcription-based evals. So this is where you would have your traditional, LLM-as-a-judge evals or, like, testing your function calling performance on certain business criteria or having a rubric in place.

**[14:00](https://www.youtube.com/watch?v=-OXiljTJxQU&t=840s)** Um, and then there's this next bucket, uh, where a lot of people ask us: How do we actually test the audio that's generated? Um, and for the most part, it's-- There's not a lot of things that audio, uh, evals get you that maybe text evals don't.

**[14:17](https://www.youtube.com/watch?v=-OXiljTJxQU&t=857s)** But the things that maybe it does get you is, like, understanding the tone, understanding the pacing or other things that are maybe a bit harder to capture just through text.

**[14:25](https://www.youtube.com/watch?v=-OXiljTJxQU&t=865s)** And this is where you can use, like, a completions model or some other audio model, uh, so for example, GPT 4 Audio, to, like, understand the tone, the pacing and what other intonations that you care about for your business.

**[14:36](https://www.youtube.com/watch?v=-OXiljTJxQU&t=876s)** Um, and then the final one that we've started to see a bit more is actually synthetic conversations. So for example, maybe you have two realtime clients going back and forth across to each other.

**[14:46](https://www.youtube.com/watch?v=-OXiljTJxQU&t=886s)** So maybe one is your Realtime API agent or whatever, and then the other is a set of customer personas that you have. And you can s-simulate, like, many, many of those conversations and then extract those evals across maybe, like, transcriptions or audio and then have a much better way to understand what you've sort of built.

**[15:06](https://www.youtube.com/watch?v=-OXiljTJxQU&t=906s)** Cool. Uh, and then the final thing here is guardrails. Um, because especially for the Realtime API, it's pretty fast. Uh, you want to have guardrails that make sure that you have the safety that's needed f- uh, to actually have confidence in, in the solution you're, you're rolling out to users.

**[15:23](https://www.youtube.com/watch?v=-OXiljTJxQU&t=923s)** Um, so the main things we have here is, like, run them async, uh, generally because the generated text from the Realtime API is much faster than the spoken audio that you get back from the model.

**[15:34](https://www.youtube.com/watch?v=-OXiljTJxQU&t=934s)** So you have room to play with the latency here. Uh, the next thing also is you have control to set, like, whatever debounce period you have here. So in the code snippet, uh, to the right-hand side of the screen, you'll see that, like, right now it runs every 100 characters to run the guardrails, but you can control

**[15:49](https://www.youtube.com/watch?v=-OXiljTJxQU&t=949s)** that if you want to. Awesome. And then maybe just some learnings that we've seen from other folks in the field. Um, Lemonade, so, uh, AI, like, insurance company, they're, like, building e...

**[16:02](https://www.youtube.com/watch?v=-OXiljTJxQU&t=962s)** One of the things we, like, noticed from them that made them successful is they, like, focused really early on evals, guardrails and, like, feedback mechanisms for their team. And even if it wasn't scalable, they realized that, and it actually made them move a lot faster in the end.

**[16:14](https://www.youtube.com/watch?v=-OXiljTJxQU&t=974s)** Um, and then finally for Tinder, um, they realized that customization and brand realism was pretty important for them when they were launching their Rizz Chat experience. Um, so that's what they focused on, and it created a much better experience for their users.

**[16:28](https://www.youtube.com/watch?v=-OXiljTJxQU&t=988s)** And now I'll hand it off to Toki to close us out. Cool. Yeah, just to wrap this all up. So I kind of-- What I said in the beginning is we're really entering this multimodal era, so away from or in addition to text-based models we have now obviously, um, video and image models but now audio, so very

**[16:42](https://www.youtube.com/watch?v=-OXiljTJxQU&t=1002s)** much in the multimodal era. And this realtime speech-to-speech technology is emerging, and I think we had a kind of low-key update yesterday, our Realtime API. We had a new snapshot that we, that we released that's actually a lot better.

**[16:53](https://www.youtube.com/watch?v=-OXiljTJxQU&t=1013s)** So I really feel like now is the time to, to build. So you kind of have this first mover's advantage to, to build now. I think the technology is getting to that point where it is good enough to build scalable production applications.

**[17:04](https://www.youtube.com/watch?v=-OXiljTJxQU&t=1024s)** Um, so really excited to see what you all build. Please test it out. Um, we'll be around after the talk if you guys have any questions, but thanks for the time. [outro music]
