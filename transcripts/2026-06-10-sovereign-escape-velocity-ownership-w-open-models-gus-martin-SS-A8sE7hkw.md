---
title: "Sovereign Escape Velocity: Ownership w Open Models — Gus Martins, & Ian Ballantyne, Google DeepMind"
video_id: "SS-A8sE7hkw"
url: "https://www.youtube.com/watch?v=SS-A8sE7hkw"
upload_date: "2026-06-10"
date_precision: "exact"
duration: "20:52"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4062
---

# Sovereign Escape Velocity: Ownership w Open Models — Gus Martins, & Ian Ballantyne, Google DeepMind

[Watch on YouTube](https://www.youtube.com/watch?v=SS-A8sE7hkw) · uploaded 2026-06-10 · 20:52 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/SS-A8sE7hkw-sovereign-escape-velocity-ownership-open-models))

## Transcript

**[00:00](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=0s)** [upbeat music] Hi, everyone.

**[00:16](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=16s)** Uh, can you hear me? Yes, you can hear me. Hi. Sorry, sorry, one minute late. I'll try to do my best to finish earlier so my friend can do, uh, pretty cool demos for you.

**[00:25](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=25s)** I'm Gus. This is Ian. We are from the, uh, Google DeepMind, and I'm specifically work on the Gemma product. Do any of you know what Gemma models are? Okay, perfect.

**[00:37](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=37s)** Perfect. Thank you very much. Uh, so today we're going to talk a little bit about ownership and open models. Uh, and, uh, well, you know who we are. But the idea is, uh, last Thursday we released our new, uh, family of models, Gemma 4, and I'm going to talk a little bit about them.

**[00:53](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=53s)** Uh, there is going to be more information tomorrow in the keynote by Omar, and there's another talk by Cassidy also tomorrow that you'll go into even more details. We are going to tell a little bit of the story, but the story is a little bit bigger.

**[01:06](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=66s)** We'll try our best here. Uh, so why does it matter? Uh, if you ask me, I work for Google, of course if you ask me what's the best model for you to try, the easiest one, I will answer for you, Gemini.

**[01:18](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=78s)** Gemini is the best model we have, pretty strong, multimodal, can do all kinds of things. But then there is, uh, there's more to this story than just having the strongest model possible.

**[01:31](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=91s)** In some situations, you want to own the model. You want to be able to run on your own hardware. You want to customize it. You want to be able to send your proprietary data that cannot leave your infrastructure.

**[01:45](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=105s)** So there are many situations where even the best proprietary model will not be able to help you directly. That's when you might need an open model. That's where Gemma comes in.

**[01:56](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=116s)** So when you think, why does Google have two family of models? Because they complement each other. So Gemini is the m-most intelligent one, can do a lot of cool stuff, but it's hosted in Google servers.

**[02:07](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=127s)** You need the API to access. If you need more control and access, you need an open model. That's why we have Gemma. That's why, uh, and, and we are very proud that the quality is very, very strong.

**[02:18](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=138s)** We're going to go some details later. But the idea is you would be able to do a lot of cool stuff with it. Among the launches we did, we released four sizes.

**[02:26](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=146s)** Uh, two are target to mobile, let's say like that, or, uh, or IoT or smaller devices. It's a E2B and a E4B. Uh, these names is a little bit weird.

**[02:37](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=157s)** We are the only ones that use this name. Uh, and the E stands for effective. And the idea here is, uh, the model, uh, uses as much as 2B, uh, what a 2B model would use as memory, but it's larger than that.

**[02:53](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=173s)** The 2B is around 5B, uh, parameters. But then you say, "Oh, but where is this other 3B in memory?" The f- the fun fact is that they are not really parameters from the transformers.

**[03:05](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=185s)** They are, uh, like mapping, uh, tokens. So you can leave them in other memory. So what you really need on your GPU memory is the two billion or the four billion.

**[03:16](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=196s)** Why do we do that? So that you can run these models on a phone, on a Pixel phone or b- any phone you have there. You can run these models, and they're very strong.

**[03:24](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=204s)** The E2B and E4B, both of them have, uh, text, uh, vision, and audio input, and they do only text output. They can do thinking. They can do coding, function calling, all these kind of cool things.

**[03:37](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=217s)** These all run on your phone right now. You could download it right now, right?

**[03:42](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=222s)** We also have other two models, which are the larger ones. We have a 26B and a [REDACTED:generic_id]. The 26 is a mixture of experts, which means that, uh, it's as if we had many other models working together where, where each of the...

**[03:56](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=236s)** where each one of those are like a 4B model. Why does it matter? Because it, it has twenty-six billion parameters, but it needs a space of a four billion param to do the work.

**[04:07](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=247s)** And this makes, uh, makes it accessible to way more hardware, to way more people, and it's still pretty strong. But our strongest model is the [REDACTED:generic_id] Dense, which is thirty-one billion parameters model, and this is really, really strong.

**[04:20](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=260s)** If we look into our, uh, Elo score on LM Arena, you can see that both our models are-- They are, I guess now they are fourth and seventh at least on open source models, open models.

**[04:34](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=274s)** And if you compare them to maybe the top twenty, thirty, all of them are at least twice, three times larger than our models. In some cases, twenty times larger.

**[04:45](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=285s)** So we are talking about a disproportionate amount of intelligence per size. So our [REDACTED:generic_id] model is the one I use very regularly. It can do basically anything from coding, agentic everything, multilingual, all of that.

**[04:59](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=299s)** So I strongly recommend you try those. They are so strong that they are, uh, o-both of them are really good to use on your, on a, as a cloud deployed model.

**[05:08](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=308s)** They can run on your desktop, but if you use on your server as your endpoint to do s- uh, your work, they are pretty good. And you ask, "Oh, is this the most intelligent model?"

**[05:18](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=318s)** No, it isn't. I'm going-- I'm, I'm very biased, and I love them, but I know the capabilities. But the question is, do you need the most intelligent model of the planet to summarize your email, to do some more menial tasks, to help you code, to do some agentic capabilities that are s- uh, searching and interacting with docs?

**[05:37](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=337s)** Probably not. That's why these models are so strong, because they're cheaper. They're very strong, but they're cheaper to run. They require way less hardware. A [REDACTED:generic_id] running one GPU.

**[05:48](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=348s)** The competitors need two hundred gigabytes of memory, which would be maybe four or five GPUs. So you can see that the price here is really, really different.

**[05:59](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=359s)** One easy place for you to try these models is on ai.dev, where you can try Gemini models, Veo, all the other models. But Gem- Gemma are there, both 26 and [REDACTED:generic_id].

**[06:08](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=368s)** You can try right now. They are free. You can play with it. Uh, and they can do-- I was, I was going to show a demo, but I, I can't now.

**[06:14](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=374s)** But they can do some cool stuff, which is vision plus thinking plus code execution all at the same time, right? Uh, I'll try to post something about this later.

**[06:24](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=384s)** But the idea is you can play with the models pretty easily and right there, r- not now. Finish, let's finish the, the, the talk and then you play with it.

**[06:32](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=392s)** Uh, and as I was saying, the in-the intelligence per parameter that these models bring is pretty good. It's very, very strong. And if we, we use the Elo score for LM Arena because it's a benchmark that's a, a person's preference, right?

**[06:45](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=405s)** We can look into academic benchmarks. They are very, very strong. But the, how the model responds to your queries, that's very important, right? That's how your customers will see, how you will see and, and interact with it.

**[06:59](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=419s)** So this is why this is so important. And

**[07:03](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=423s)** why does all this matter? One of the reasons that we care so much is because, uh, you want to, you want to-- the user to have ownership. And more than that, we are enabling sovereignty.

**[07:16](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=436s)** And sovereignty me-means in terms of you own the model, and you can adapt your use cases, and you, you are not susceptible to, I don't know, loss of service or for some kind of, uh, someone saying, "No, no, you cannot use this model anymore."

**[07:30](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=450s)** It's all available to you. And one of the changes we made last year until Gemma 3 and others, we had our specific license, a Gemma license, which is pretty good, commercial-friendly and all.

**[07:42](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=462s)** But there's a problem. If you have a custom license, I don't know if you have any lawyers here. Uh, if I tell you, "Oh, we have this custom license," your lawyers will look at me with that face that, "I hate you, Gus."

**[07:53](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=473s)** And then they will spend like 18 month doing procurement process to understand the license and trying to change, and that never works. So it's pretty hard for sovereignty institutions to adopt this kind of thing.

**[08:04](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=484s)** That's why we moved to Apache 2.0 for, for Gemma 4 and going forward. That makes- [audience member sneezes] Thank you. And that makes our life mu- uh, your life much easier to, to convince your legal department, let's say like that, that, "Look, we own this model.

**[08:18](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=498s)** We can use." So this is pretty important, and it enables many, many, uh, sovereignty institution to use our models. We have some examples. For example, ki- for example, uh, Ukraine used Gemma to, in parts of their inf-- uh, uh, services.

**[08:31](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=511s)** We have a, a one version of the Gemma model that was fine-tuned for Bulgarian. It was their, uh, LLM for the country. That was based on Gemma 2. We are working to make sure they use Gemma 4 now.

**[08:42](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=522s)** We also have a Brazilian version that is based on Gemma 3. It was fine-tuned for Portuguese. And the challenge of these models today is that they-- if you want to fine-tune Gemma to a specific language, it's becoming very hard to do that.

**[08:56](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=536s)** And the problem is hard because not the f-the tooling or anything. It's because the model is pretty strong on those languages already. So any gains you try to have, you might not get there.

**[09:06](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=546s)** So you might spend a lot of time to get like one percent. And then maybe, I don't know if it's the best use of your, uh, time. So this is good and bad at the same time 'cause-- but it's good that you can automatically use in many language.

**[09:18](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=558s)** You can try right now. And if you're going to, uh, the LLM Arena for languages, in many language, they are top two, three. And look, it's a [REDACTED:generic_id] model.

**[09:28](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=568s)** It's very, very small, right? So this is pretty good.

**[09:32](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=572s)** That being said, uh, I will let my colleague continue and show some demos. [microphone feedback]

**[09:38](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=578s)** Thank you, Gus. So, uh, one thing that I think is really important about these models is that when you think about using open models, you think about like using proprietary models.

**[09:48](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=588s)** We're move-- We're seeing a shift now to more kind of agentic capabilities and the kind of tasks that we're trying to do. And with that comes a cost in tokens and token generation.

**[09:57](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=597s)** So one benefit of, uh, taking ownership of the models is your ability to control, or in cases where you have sunken hardware cost, uh, to be able to iterate on top of that.

**[10:07](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=607s)** Uh, this graph on the right-hand side is from the State of AI report that OpenRouter did, and it shows the, uh... It's a bit small for you on this diagram, but have a look at that link.

**[10:16](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=616s)** Uh, it shows the different types of tasks that people are doing through OpenRouter at the moment. And you'll see the, the, the one that's about here, this one here is programming is right in the middle, and this is kind-- among some of the highest tasks in terms of token generation, both input and output combined.

**[10:33](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=633s)** So the more we have agents work and do these kind of tasks for us that have very high token generation costs, that's when you start to get more benefit from being able to take control of that i-in itself.

**[10:45](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=645s)** So if, for instance, you have a laptop that is capable of doing a particular task that you need to be doing, like processing a document or analyzing some data or doing some research or, in the cases, uh, Gus talked about, doing some coding that's suitable for that, then you have a GPU that you can take advantage to

**[11:02](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=662s)** do some of that stuff. Now, similarly, similar to what Gus said about, you know, we don't necessarily-- We still have frontier models for doing the best possible things. I wouldn't get this model to do like a, you know, a full systems architecture and redesign of your application, right?

**[11:16](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=676s)** It's not kind of for that. But what it is very good at doing is following very specific instructions about doing things like refactoring, analyzing, uh, generating code in, uh, in small modular bits, and you can offload a chunk of work in that style to these kind of models to be able to do that, whether it's on a

**[11:33](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=693s)** single GPU or on your own personal hardware. Um, and the way that we kind of think about this is like a, a set of thresholds. Like, when do we get to the point where these models are capable of doing the task, but then they also fit on the right hardware, that they also, uh, can do it with

**[11:51](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=711s)** the right amount of latency, depending on the, the-- if it's a task for a user, it needs to happen in a couple seconds. If it's a task where you're doing things like batch processing, you maybe have slightly different thresholds for like what needs to be done.

**[12:04](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=724s)** Um, and then also what the cost of actually doing that is. So if you have a sunken cost in terms of like infrastructure that you already own or that you're prepared to, uh, outlay and then operating on that, or whether you're leasing like GPU time or something else like that.

**[12:18](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=738s)** So these are gonna be very specific to the task that you're trying to achieve. But what, uh, what you can do with open models is you can think very carefully about like what-- which of these tasks can I f- can I fully offload or can I fully own compared to relying just on using the best possible models

**[12:33](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=753s)** to do, uh, that in the cloud. And, uh, an example, so Gus talked about the different types of hardware that can run these things now. I'm just gonna run this little demo in the side at the moment.

**[12:45](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=765s)** So we now have models that will work directly on mobile and edge devices. Uh, this example here, um, was built by Cormac's team, um, is a set of agent skills that the model is running on a phone.

**[12:58](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=778s)** So, uh, I'm gonna mute the microphone for that. Um, so you can talk to the model, you can show it images, uh, you can show it the world around you, and you can prompt it and chat to it.

**[13:09](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=789s)** And what this one is showing is that it can look through a set of skills that it has about things on the phone. So either it can take actions on the device itself, so trigger other applications, like trigger calendar apps, trigger maps apps, or you can kind of define your own skill sets.

**[13:25](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=805s)** And what's different now with the Gemma 4 models than we saw for the previous generation is that it's able to reason about what actions it needs to take and reliably, uh, make those function calls defined.

**[13:36](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=816s)** So what this app will allow you to do is, is kind of acts as like a playground. Uh, so this is Google AI Edge Gallery, and you can find it on iOS and Android.

**[13:44](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=824s)** And you can experiment to see what the models of this size are actually able to do. So I think this is the two billion parameter model, but there's also the four billion parameter model, depending on, uh, the size of your hardware.

**[13:56](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=836s)** And when we get to desktops and single GPUs, as Gus mentioned, that's where you can use the, uh, the 26 and the [REDACTED:generic_id] models, again, on your local hardware, and I'll show you how to do that in a minute.

**[14:07](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=847s)** But there's one kind of key point here is, well, whereas we're not paying for, uh, the price of these agents or models within tokens, we're actually paying for them in terms of energy cost if we think about it.

**[14:18](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=858s)** Because now you're thinking about utilization of GPUs, you're thinking about utilization of NPUs on the hardware itself. Uh, when are you gonna do these tasks? Does the user need to get a response right now when you're taking a picture of something?

**[14:30](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=870s)** Or is it something that you can process offline as a background task when they plug their phone in at night? So the-- what I'm trying to say here is that the thresholds and how you think about the usage of these models kind of shifts when you come to on-device or ownership because you think more about how they're

**[14:46](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=886s)** being executed and why they're being executed. Um, yeah, perfect. Uh, and similarly, on the enterprise side, if you don't have a piece of hardware that can, you know, run the thirty-one billion parameter model, you can now be thinking about scaling that down.

**[15:01](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=901s)** So maybe if you wanted to use a three hundred plus, uh, billion parameter model before, you might have need multiple GPUs. Now you can think about using a single, uh, H100 or A100 or even in some cases like an L4.

**[15:15](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=915s)** And then the costs obviously related to that also kind of go down. So again, it's a calculation that you'll have to do depending on your use cases, but there's ways that you could scale, for instance, running one of these models to serve, you know, a small team or to serve a company, um, depending on, uh, what you're

**[15:30](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=930s)** trying to do. And the f-- and the f-- and the final point is that you also have the fine-tuning component too, which is that because these models can be customized, you can deploy your own version of it.

**[15:40](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=940s)** So for instance, we have a variant of Gemma models called MedGemma, which is specialized for medical use cases. So if you wanted to have something that would operate on private data that you can control yourself, you can now d-- re-- feasibly deploy this to, like, one or maybe two GPUs, uh, to run that for, I don't know,

**[15:57](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=957s)** like a whole hospital, for instance. So these are kind of worth considering for the enterprise case. Uh, I'm gonna jump straight to demos now. Um, I've shown you some demos on the phone.

**[16:08](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=968s)** I'm gonna show you a quick demo, uh, here. Who-- Quick show of hands, who's ever used, uh, a, a tool called LM Studio?

**[16:17](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=977s)** Okay. Uh, just under half people. So LM Studio is a way that you can play around with local models. And I have here-- I have-- This is the 26B model, so this is our faster of the, the two larger models with four billion activated parameters.

**[16:32](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=992s)** And I'm-- At the moment, including the context, it's probably about twenty-six gigabytes in RAM. And this is an M4 Mac. So I've got unified memory. I've got up to about forty-eight gigabytes.

**[16:42](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=1002s)** Uh, so I can run it on this machine. And I'm just gonna run this terminal right here. Let's give that a go. Oops. Pre-showing my demo. Let's try that again.

**[16:54](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=1014s)** There we go. So I'm just gonna run a little process where I'm going to do some quick-- a trick-- quick translation on my device. So what it's gonna do is I've got an orchestrator on this side here, uh, which is going to hopefully kick off my agent in a minute.

**[17:12](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=1032s)** Let's make sure we are loaded. Let's see what LM Studio is doing. Yeah, it's just processing at the moment. And then it's gonna farm out, uh, this translation to all of these different, uh, uh, windows, and each one of them represents a different sub-agent.

**[17:26](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=1046s)** So this is running on my device, uh, and it's going to basically execute all these translations in one go. So I've given it, like, the Gemma 4 announcement, and I just wanna s-- wanna translate to all these different languages.

**[17:38](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=1058s)** So you'll see in a second it should hopefully send it over there.

**[17:43](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=1063s)** Three, two, one. And hopefully we should be generating translations in a second. There we go. So, so you can imagine doing any kind of agentic task on your local machine.

**[17:54](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=1074s)** Uh, you could have it, like, processing files. You could have it doing, uh, additional analysis. And hopefully, what you'll see in a minute is it will be able to compile all these back, and then it will generate me a quick webpage, and then you can see the results of your translation.

**[18:08](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=1088s)** There you go. So there's the multilinguality of the model there as well.

**[18:14](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=1094s)** Thank you. Uh, [clapping] Right. Uh, so in the interest of time, uh, I just want to say that the, the main next step for exploring and trying out these models is as simple as this code on the right-hand side.

**[18:32](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=1112s)** Um, you can take any OpenAI-compatible interface that you've got, and you can point it at a service like Ollama or LM, uh, LM, uh, LM Studio, and you can just pick out the Gemma model, and that's all you need to change code-wise to at least, uh, try it out.

**[18:47](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=1127s)** So the first thing we recommend you do is to drop it into existing workflows that you have to then see what the model can handle. Like, what is it working well at?

**[18:55](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=1135s)** What would it need tuning for? What is kind of out of its depth in terms of, like, the complexity of the task? Um, next is to kind of bolster your evaluation suites because, you know, benchmarks are great and everything for just saying what general capabilities are.

**[19:08](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=1148s)** But the reality is that how good the model is depends on how well it does on your task and not anybody else's task. Um, the other thing I mentioned very briefly is thinking about how you actually serve these models in the end.

**[19:20](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=1160s)** So if you need to run your own GPU, you need to host it. Yes, you're in control of, like, uptan-- uptime and downtime, but then there's, like, maintenance costs and there's stuff like that.

**[19:29](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=1169s)** So you have to be... You have to consider that as, like, one of the factors, like the ongoing costs as well, as well as any upfront CapEx costs if you buy infrastructure or hardware to do that too.

**[19:39](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=1179s)** Um, on mobile devices, for instance, you have to think about, like, if I'm gonna offload stuff to a phone, like, what am I supporting? What accelerators do they have?

**[19:47](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=1187s)** What size RAM do they have? So the conversation becomes a little bit more complex, but then there's a whole heap of things that you can unlock, like working offline or working on users' private data that never leaves their device.

**[19:58](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=1198s)** Um, and finally, if you wanna scale this up to enterprise levels, you have to think then again about, like, the kind of infrastructure that you're running on and what the ongoing costs are of that as well.

**[20:08](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=1208s)** But it does kind of unlock that. So, uh, with that, the summary is that you can use these models in pretty much any way you can think about. Experiment what kind of tasks are possible with it.

**[20:19](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=1219s)** Use some of the benchmarks to kind of give you an indication of, like, what's feasible. But, uh, really, we want to hear your feedback and how you get on with these and, and how you fine-tune them and what kind of things you run into, and, uh, we wanna help you on that journey as well.

**[20:33](https://www.youtube.com/watch?v=SS-A8sE7hkw&t=1233s)** So with that, thank you very much. [audience applauding] [upbeat music]
