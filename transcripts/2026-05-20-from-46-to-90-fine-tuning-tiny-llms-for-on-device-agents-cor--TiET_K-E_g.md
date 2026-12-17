---
title: "From 46% to 90%: Fine-Tuning Tiny LLMs for On-Device Agents — Cormac Brick, Google"
video_id: "-TiET_K-E_g"
url: "https://www.youtube.com/watch?v=-TiET_K-E_g"
upload_date: "2026-05-20"
date_precision: "exact"
duration: "21:01"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4037
---

# From 46% to 90%: Fine-Tuning Tiny LLMs for On-Device Agents — Cormac Brick, Google

[Watch on YouTube](https://www.youtube.com/watch?v=-TiET_K-E_g) · uploaded 2026-05-20 · 21:01 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/-TiET_K-E_g-from-46-90-fine-tuning-tiny-llms))

## Transcript

**[00:00](https://www.youtube.com/watch?v=-TiET_K-E_g&t=0s)** [upbeat music] Yeah.

**[00:15](https://www.youtube.com/watch?v=-TiET_K-E_g&t=15s)** So while we wait for it to come up, because I know we're short of time, uh, I'm gonna talk about, um, uh, agents on device. So I know whoever asked the question about skills and AI Core, we have an answer to that.

**[00:27](https://www.youtube.com/watch?v=-TiET_K-E_g&t=27s)** Uh, we've built a simple skill harness on top of AI Core that you can build skills on. Be able to show that. Also gonna talk about tiny LLMs, uh, which are...

**[00:36](https://www.youtube.com/watch?v=-TiET_K-E_g&t=36s)** We would call LLMs that are, like, smaller than a billion parameters, that are small enough to build into your app if you want to have more customization or you want to do something that isn't already available for you in AI Core.

**[00:46](https://www.youtube.com/watch?v=-TiET_K-E_g&t=46s)** So that's the gist. So, uh, quick overview of AI Edge. Well, how we think about, like, small language models, uh, tiny LLMs, and system gen AI. Then we're gonna take a quick look at agent skills, which is something we can build on top of, of kind of system gen AI or the new models that are coming down the

**[01:03](https://www.youtube.com/watch?v=-TiET_K-E_g&t=63s)** pipe. Um, and then we're gonna take a quick look at tiny models.

**[01:10](https://www.youtube.com/watch?v=-TiET_K-E_g&t=70s)** So that's that. Okay. So I'll... Yeah. Cool. Yep. I'll... Okay. Yeah. Feel free. [chuckles]

**[01:21](https://www.youtube.com/watch?v=-TiET_K-E_g&t=81s)** Um, okay. So AI Edge, uh, SLMs and TLMs. Um, okay. So I think, uh, Ollie already covered this. We know it's great to do things on device. Latency, privacy, offline use, reliability, or savings, depending on thing.

**[01:34](https://www.youtube.com/watch?v=-TiET_K-E_g&t=94s)** These are all motivations to do things locally.

**[01:37](https://www.youtube.com/watch?v=-TiET_K-E_g&t=97s)** Um, me, by way of intro, didn't really do this. Um, I kind of... I'm a software engineer and kind of tech lead working on the Google AI Edge stack.

**[01:46](https://www.youtube.com/watch?v=-TiET_K-E_g&t=106s)** So that's, um... We have MediaPipe, which is an asset some people may be familiar with. We have LiteRT-LM, which is a LLM harness that you can integrate with your app, um, where you download the model and ship the model with your app.

**[01:59](https://www.youtube.com/watch?v=-TiET_K-E_g&t=119s)** And then we also have kind of LiteRT as a runtime that supports both LiteRT-LM and MediaPipe. Uh, it's kind of formerly known as TensorFlow Lite, which is a kind of cross-framework runtime for running, um, models.

**[02:10](https://www.youtube.com/watch?v=-TiET_K-E_g&t=130s)** And all of that can run on CPU, GPU, or NPU, uh, depending on the platform and depending what's best. And you as a developer get to choose. Uh, yeah.

**[02:19](https://www.youtube.com/watch?v=-TiET_K-E_g&t=139s)** It's already trusted at scale. Um, like the LiteRT runtime, there's a version of that built into Android OS. Uh, lots of Android apps already use it. So, so it does, uh, supports over two point seven billion devices.

**[02:31](https://www.youtube.com/watch?v=-TiET_K-E_g&t=151s)** Like, lots and lots of daily invocations and lots and lots of Android apps, uh, leverage this.

**[02:37](https://www.youtube.com/watch?v=-TiET_K-E_g&t=157s)** Uh, but also works far beyond Android as well. So we support all of these platforms. Um, and, uh, for example, Gemma is available on many of these platforms. Our team, like, uh, is giving another talk tomorrow, so you can hear more about Gemma performance on all of these types of platforms and how we're able to do, uh,

**[02:54](https://www.youtube.com/watch?v=-TiET_K-E_g&t=174s)** really useful things with the latest Gemma 4 models.

**[02:58](https://www.youtube.com/watch?v=-TiET_K-E_g&t=178s)** Um, but then building on Ollie's and Florina's talk, this is kind of key idea, is, uh, we have, um, system-level gen AI, which is something that will be pre-installed into the system.

**[03:09](https://www.youtube.com/watch?v=-TiET_K-E_g&t=189s)** So there's Gemini Nano via AI Core. This is an example of the summarization API. Um, Apple also has something going on with their intelligence on iOS that I probably know a lot less about.

**[03:19](https://www.youtube.com/watch?v=-TiET_K-E_g&t=199s)** Um, but as a concept, right, um, as an app developer, when you go to build a mobile app, this is kind of one choice, is there will often be an el- uh, some form of intelligence built into the system that you can leverage, um, which is, uh, you know, highly optimized, as kind of Ollie and Florina covered,

**[03:36](https://www.youtube.com/watch?v=-TiET_K-E_g&t=216s)** um, that's available for use with your app. Um, then, so this is kind of typically like small language models. Like, for, for Nano, it is the Gemma 4 E2B and E4B are the base models for, for what we ship there.

**[03:52](https://www.youtube.com/watch?v=-TiET_K-E_g&t=232s)** Um, that's really capable, highly optimized, preloaded with device. If you can use it, it's great. Your app doesn't get any bigger. Um, and if it meets your use case needs, it's a great place to start.

**[04:01](https://www.youtube.com/watch?v=-TiET_K-E_g&t=241s)** If you want, like, more, uh, if you have a more specific task, um, that you want to do that's kind of highly customized or something really boutique, um, you can use in-app gen AP-- gen AI.

**[04:12](https://www.youtube.com/watch?v=-TiET_K-E_g&t=252s)** Uh, so that's with the LiteRT-LM runtime. Uh, that can be loaded with your app or even your webpage, right? Um, and this offers kind of a higher degree of customization and reach.

**[04:22](https://www.youtube.com/watch?v=-TiET_K-E_g&t=262s)** Like, it's definitely more work, um, but, uh, yeah, you've kind of access to, uh, smaller models that can run on lots of devices, um, and full customization. So it's clearly, uh, a lot more work, but it's the other option that's available.

**[04:36](https://www.youtube.com/watch?v=-TiET_K-E_g&t=276s)** Okay. So, uh, rest of the talk, uh, 15 minutes, gonna cover two key ideas. One is, um, hey, how do you do skills on device? 'Cause this is something new that we can do with Gemma 4.

**[04:48](https://www.youtube.com/watch?v=-TiET_K-E_g&t=288s)** It came out last week. We have a few examples of that. This is one key idea. The other idea I wanna cover is, hey, for tiny models, what can you actually do with those types of models today?

**[04:56](https://www.youtube.com/watch?v=-TiET_K-E_g&t=296s)** Because we've actually made a lot of progress in this in the last six to 12 months. So I kind of just wanna share what's the state-of-the-art with tiny LLMs, and if you want to use one in your app, how do you go about that?

**[05:06](https://www.youtube.com/watch?v=-TiET_K-E_g&t=306s)** Okay. So this is... Wow, there's a lot on this screen. This is, um, uh, an app that our team have developed that works on both iOS and Android for running LLMs locally.

**[05:19](https://www.youtube.com/watch?v=-TiET_K-E_g&t=319s)** Um, and here we show both really tiny LLMs, so you can see what they can do. But also, 'cause Gemma 4 just came out, we're also using this to showcase what, uh, how Gemma 4 can work, um, on Android and iOS as well.

**[05:33](https://www.youtube.com/watch?v=-TiET_K-E_g&t=333s)** And this actually builds on AI Core. When AI Core is available on the device, it will use AI Core to kind of, uh, provide the Gemma model for the app.

**[05:41](https://www.youtube.com/watch?v=-TiET_K-E_g&t=341s)** So skills is the thing I want to kind of go into deeply today. But there's a bunch of other things in the app, like you can do AI chat, you can ask image, you can do audio scribe, and there's lots of example models, and the app also supports 3P models, like kind of, uh, Qwen or Phi or

**[05:57](https://www.youtube.com/watch?v=-TiET_K-E_g&t=357s)** these types of models. If you just wanna load a model, get a feel for how it performs on device. Um, and this app is also open source in Android, and it's built using LiteRT-LM.

**[06:07](https://www.youtube.com/watch?v=-TiET_K-E_g&t=367s)** So it's both a neat way for you to try things out, but also if you're keen, you can kind of dive into the code and see, hey, how does it all kind of hang together, um, as an example for LiteRT-LM Okay.

**[06:18](https://www.youtube.com/watch?v=-TiET_K-E_g&t=378s)** But, uh, we're gonna dive into skills 'cause this is kind of a topic du jour. Um, okay, I'm not gonna play this video 'cause I don't have enough time.

**[06:27](https://www.youtube.com/watch?v=-TiET_K-E_g&t=387s)** But yeah, this, uh, app is available Android, iOS, uh, code available on GitHub as well.

**[06:34](https://www.youtube.com/watch?v=-TiET_K-E_g&t=394s)** Um, there we go. Let's take a picture.

**[06:38](https://www.youtube.com/watch?v=-TiET_K-E_g&t=398s)** Okay. Um, okay. And the app is called, uh, Google AI Edge Gallery.

**[06:44](https://www.youtube.com/watch?v=-TiET_K-E_g&t=404s)** So this is the video we will watch 'cause it's shorter and meets my time budget, and we don't... Could we get sound? Or an agentic task. Sorry. I'll go- Hey, Gemma.

**[06:55](https://www.youtube.com/watch?v=-TiET_K-E_g&t=415s)** So this uses a restaurant roulette skill, and we'll see how that's built in a moment. It loads the restaurants, selects one. Winner, right? So that's an example of something neat that you can build like, um, with a simple agent harness on top of Gemma 4 that's like, um, really just a few line...

**[07:18](https://www.youtube.com/watch?v=-TiET_K-E_g&t=438s)** Like, pretty easy to do with a few lines of code or a few lines of the right, uh, vibe coding prompt, as we'll see in a minute.

**[07:25](https://www.youtube.com/watch?v=-TiET_K-E_g&t=445s)** Okay. Ugh, okay. Here. I don't know how that... Ah, yeah. Okay.

**[07:33](https://www.youtube.com/watch?v=-TiET_K-E_g&t=453s)** Uh, dun, dun, dun. Okay, I kinda got lost a little there. Okay. All right. Sorry. Back, back, back to where we were supposed to be. So what's actually happening under the hood?

**[07:43](https://www.youtube.com/watch?v=-TiET_K-E_g&t=463s)** So like I was saying, this is built on like, um... This is built just using a prompt, right? And here you can provide... We have our own system prompt in our app.

**[07:53](https://www.youtube.com/watch?v=-TiET_K-E_g&t=473s)** Uh, then we also put the skill descriptions into the prompt, so the, um, so the model is aware of the types of skills it can use, but it doesn't have to see all of the functions and details of the skill.

**[08:04](https://www.youtube.com/watch?v=-TiET_K-E_g&t=484s)** That's only kind of loaded on demand. Um, so we actually have a, a loads, uh, a load skill tool call built into the model that then, like selectively... So if you say, "Hey, can you show or select the location of the Google office?"

**[08:17](https://www.youtube.com/watch?v=-TiET_K-E_g&t=497s)** It'll then know, "Wow, I should use the map skill." It then loads the skill for map navigation. Um, the tool responds, and then it uses the show JS tool, um, to show you the location, um, in the app as well.

**[08:32](https://www.youtube.com/watch?v=-TiET_K-E_g&t=512s)** So one of the things that's neat about being in an app is you can put simple JavaScript into the skill that we then call as part of the skill.

**[08:40](https://www.youtube.com/watch?v=-TiET_K-E_g&t=520s)** Uh, so this is how... Like, I don't have the corresponding demo for this, but this would kind of pop up a nice, um, uh, kinda like JavaScript UI of kinda Google Maps to kinda just show you, uh, in the app right there.

**[08:51](https://www.youtube.com/watch?v=-TiET_K-E_g&t=531s)** Uh, similar to the restaurant roulette, that was a custom JavaScript, uh, to do the rendering, to do the, uh, roulette wheel piece.

**[08:59](https://www.youtube.com/watch?v=-TiET_K-E_g&t=539s)** Okay. So you can create your own skill as well. Um, the app supports this. Uh, sorry. I'll... Yeah. Instructions on GitHub. I don't know if I can pass this page too fast.

**[09:09](https://www.youtube.com/watch?v=-TiET_K-E_g&t=549s)** Uh, but also, um, and to create your own skill, there's full instructions there if you wanna kind of handwrite it out. Uh, this works really well though. Uh, so we can use skills to write skills.

**[09:18](https://www.youtube.com/watch?v=-TiET_K-E_g&t=558s)** So we have, um, Gemini CLI or Claude Code, like our team have done like about 80 skills. They've had a lot of fun with it. Um, so this is an example of a prompt which works really reliably.

**[09:30](https://www.youtube.com/watch?v=-TiET_K-E_g&t=570s)** Um, in Gemini CLI, we actually have an ADB skill as well, um, that, that we, our team uses a lot. So you can even debug and test by saying, "Hey, you have access to a device, um, via ADB," and you can, um, also ask to test, uh, that.

**[09:45](https://www.youtube.com/watch?v=-TiET_K-E_g&t=585s)** So this type of thing actually works really, really well, and it's fun, and you can then create a skill. And then in the app, there's a dot dot dot button, and you can go to load your own skill from a URL if you kind of publish it to your custom...

**[09:56](https://www.youtube.com/watch?v=-TiET_K-E_g&t=596s)** to your own GitHub. Uh, it's kind of really easy to do from within the app. Uh, you can then also, uh, let us know in our discussion on GitHub, um, that you've created a skill, and then other people can check out your skill and kinda use that as well.

**[10:09](https://www.youtube.com/watch?v=-TiET_K-E_g&t=609s)** So these are some things. This has only been out, like, since last Thursday, but these are some example skills that the community have built. So feel free to do it and tag it up here.

**[10:18](https://www.youtube.com/watch?v=-TiET_K-E_g&t=618s)** Okay. So that's skills. So 10... the last 10 minutes, we are gonna spend on TLMs. Um, or probably more ideally maybe five or six of the minutes so there's time for questions.

**[10:28](https://www.youtube.com/watch?v=-TiET_K-E_g&t=628s)** Okay. So LiteRT-LM, this is the runtime that we have that, um, we use for running models. It runs models in LiteRT-LM format, which is a single file that packages everything we need to know about the model in order to be able to run it.

**[10:43](https://www.youtube.com/watch?v=-TiET_K-E_g&t=643s)** Uh, it's open source, it's fast, and it works on multiple platforms. Uh, and there is a Swift API and a JavaScript API coming soon. At the moment, if you go to the GitHub, you can see the C++ and Java version.

**[10:56](https://www.youtube.com/watch?v=-TiET_K-E_g&t=656s)** And when we publish the Swift version, we will also publish, um, we'll also open source the iOS app at that point in time. So if you go to gallery for...

**[11:04](https://www.youtube.com/watch?v=-TiET_K-E_g&t=664s)** At the moment, you can only see the code for Android, but, um, hopefully in the next few weeks, um, we're, uh, we can get the Swift work finished, have a really good API, and then we'll be able to, um, open source that as well.

**[11:18](https://www.youtube.com/watch?v=-TiET_K-E_g&t=678s)** So yeah. And it supports Gemma 4 as well on all of these devices. Uh, also supports loads of other models, but understandably Gemma 4 is our favorite.

**[11:28](https://www.youtube.com/watch?v=-TiET_K-E_g&t=688s)** Um, so then to deploy a tiny model, what do you do? So typically starting Transformers, we then have a package called LiteRT-Torch that, um, can help you export the model and then LiteRT-LM.

**[11:39](https://www.youtube.com/watch?v=-TiET_K-E_g&t=699s)** There's actually a reference version of that that you can use on your desktop as well if you wanna try out a model. Um, you can either try it out for desktop, or you can load it into the gallery and see it perform there.

**[11:49](https://www.youtube.com/watch?v=-TiET_K-E_g&t=709s)** And then you can, uh, deploy with LiteRT-LM. It's worth noting for smaller models, you would either pick a fixed function model like a visual language model or a transcription model or something like this.

**[12:01](https://www.youtube.com/watch?v=-TiET_K-E_g&t=721s)** So there are some pre-built models available on our, on our, um, on our, uh, Transformers page that you can use. But, uh, something we also see that's really common is people fine-tuning models, um, because certainly once you get down to like 200 or 100 million parameters- For that model to work, it needs to have a very narrow

**[12:19](https://www.youtube.com/watch?v=-TiET_K-E_g&t=739s)** and focused task, and, um, we've had a lot of success deploying those models internally and in an app, a different app that you're gonna see in a minute, um, by doing kind of fine-tuning using synthetic data.

**[12:32](https://www.youtube.com/watch?v=-TiET_K-E_g&t=752s)** So this is what the export and in-inference flow looks like. So this is, um, this is showing... Okay, on the left-hand side, it's showing us exporting a Qwen 6 model and then running that, um, on desktop with LiteRT-LM run, so you can just see how that behaves using a GPU, for example.

**[12:48](https://www.youtube.com/watch?v=-TiET_K-E_g&t=768s)** Uh, the right-hand side is showing a different example, which is Apple's FastVLM. Um, this is a visual language model that's only 500 million parameters, and this is optimized and running on, like, a, um...

**[13:02](https://www.youtube.com/watch?v=-TiET_K-E_g&t=782s)** This is running on the Qualcomm NPU, um, that's also available through our stack, uh, NPU optimization. So this is an example of that happening end-to-end. And this is running really quick 'cause it's using hardware acceleration, and this is...

**[13:13](https://www.youtube.com/watch?v=-TiET_K-E_g&t=793s)** model is just, uh, that particular model is 500 million parameters, by way of example. Another example that we've spent a bunch of time with, uh, the DeepMind team on was publishing FunctionGemma, something we published last, uh, December.

**[13:28](https://www.youtube.com/watch?v=-TiET_K-E_g&t=808s)** This was, uh, based on Gemma 3 technology. Uh, this is only 270 million parameters, um, but it's robust function calling when fine-tuned. Typo there. Um, and this is then...

**[13:40](https://www.youtube.com/watch?v=-TiET_K-E_g&t=820s)** It's small, and it's really fast, even on legacy devices. So if you go all the ways back to a Pixel 7, this still, uh, can process almost 2,000 tokens per second prefill and 140 decode.

**[13:49](https://www.youtube.com/watch?v=-TiET_K-E_g&t=829s)** So it's really useful for lots of, um, uh... It's really useful for lots of simple use cases, like you can do text-to-function calling or voice-to-function calling using this size model.

**[14:00](https://www.youtube.com/watch?v=-TiET_K-E_g&t=840s)** And there is a whole YouTube video on this called FunctionGemma, uh, if you want to find out lots more details about how to do it. We also, uh, from, um, uh, have a FunctionGemma fine-tuning lab.

**[14:14](https://www.youtube.com/watch?v=-TiET_K-E_g&t=854s)** So if you search FunctionGemma fine-tuning lab, I don't have, uh, here. Um, this is available as a Hugging Face Space, so you can kind of import. You can define functions, upload your own data, and, um, see how to kind of fine-tune FunctionGemma.

**[14:29](https://www.youtube.com/watch?v=-TiET_K-E_g&t=869s)** And this is kind of recommended for really high, um, for really robust function calling. So we have an example in the app called, um, like, app intents, where it'll do, like, this, the thing you saw previously of, like, add calendar or add email.

**[14:44](https://www.youtube.com/watch?v=-TiET_K-E_g&t=884s)** So when we took FunctionGemma out of the box, our success rate in that was, I think, 46% or something like that. Then we put it through this fine-tuning flow, where we were like, "Hey, we have these seven functions."

**[14:56](https://www.youtube.com/watch?v=-TiET_K-E_g&t=896s)** Um, and instead of providing that via a system prompt, which is what you would do if you were using a larger model or if you're on a device with AI Core, for example.

**[15:04](https://www.youtube.com/watch?v=-TiET_K-E_g&t=904s)** Um, but, um, you instead need to kind of synthetically create a dataset, right? Is, is typically the workflow. We use Flash to synthetically create a dataset, um, upload it to this type of tool, or we obviously have our own internal tools.

**[15:18](https://www.youtube.com/watch?v=-TiET_K-E_g&t=918s)** But that then got that 46%, um, to over... Like, it was over 90% for eight of the 10 functions we were trying, and two of the functions were a bit lower in the kind of 80s.

**[15:28](https://www.youtube.com/watch?v=-TiET_K-E_g&t=928s)** Um, so you can get really robust and reliable function calling using this fine-tuning workflow. Yes, it's, it's a bit more work than just prompting a larger model, um, but it does allow you to kind of ship something robust in your app at scale.

**[15:43](https://www.youtube.com/watch?v=-TiET_K-E_g&t=943s)** Oh, sorry. Going the wrong direction. Oh, yeah. So then prebuilt, uh, tiny models are here. Um,

**[15:52](https://www.youtube.com/watch?v=-TiET_K-E_g&t=952s)** yeah. Okay. I'm going to pull... Stop for questions. Okay. So we have... And I, I don't wanna go into this in too much detail. We've another app. Uh, I'll just speed run this for one minute.

**[16:01](https://www.youtube.com/watch?v=-TiET_K-E_g&t=961s)** We also have another app called Eloquent, which is a transcription service. Um, but what's more interesting than the app was just an example of, like, how we built that.

**[16:11](https://www.youtube.com/watch?v=-TiET_K-E_g&t=971s)** So it also supports things like personalization. So it does transcription with, with your own favorite keywords. So if you use a lot of, like, tech jargon or a lot of people's names, transcription service d-don't always get that correct.

**[16:22](https://www.youtube.com/watch?v=-TiET_K-E_g&t=982s)** Um, sadly, this is only available on iOS and not available in Europe yet, right? So this will be increasingly available, uh, soon. But the more interesting thing for the purpose of this conversation is under the hood, this is something we've built using tiny LLMs ourselves.

**[16:36](https://www.youtube.com/watch?v=-TiET_K-E_g&t=996s)** So this uses a ASR engine that we have built based on Gemma 3 technology, and then it also has, like, something we call, like, a text polishing engine that we've also built, uh, with Gemma 3 technology.

**[16:47](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1007s)** And both-- Each of these models are only a few hundred million parameters, uh, but chained together they can create a really compelling offline, like, offline transcription service that is able to leverage your personal dictionary, right?

**[17:00](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1020s)** And also, like, the polishing also removes ums and ahs and that sort of stuff, right? Which is also a common gripe with kind of, um, kind of offline transcription apps.

**[17:09](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1029s)** But yeah. So not really available widely yet. It'll be available incre- But for the purpose of this conversation, it's more just sort of like a proof of life example.

**[17:18](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1038s)** So, like, this does work in production, uh, once you put in the effort to kind of fine-tune a model, and you can create pretty compelling things.

**[17:26](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1046s)** Okay. So then it's not available on iOS in Europe, so that's not true. So yeah. Takeaway is system gen AI, app gen AI. That's the kind of the, uh, overall, um, yeah, overall kind of message and wrap-up.

**[17:36](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1056s)** Happy to take questions. I have three whole minutes. Uh, I think person there was first.

**[17:41](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1061s)** Yeah, yeah. So, uh, talking about skills. So, uh, do you personally, maybe your team, how many skills can you start with these tiny models before performance starts to deteriorate?

**[17:52](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1072s)** Um, yeah. We are still putting models on the clock there. [chuckles] Uh, so we've literally been playing with the model for about two to three weeks now. It's been in public for about one week.

**[18:02](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1082s)** We, we see, like, within a single conver- So we can provide, like, certainly for the four billion parameter model, like, if you d- By default, we enable about eight skills, and it's able to choose between the eight skills reasonably well, right?

**[18:15](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1095s)** Um, within a conversation- You're able to say, "Hey," like, you know, like, um, like, "Find me out a fact on using a Wikipedia skill." Then, "Oh, wow. Show me where that is on Google Maps."

**[18:27](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1107s)** So if you have a conversation that uses skill, skill, skill, that works really robustly. The thing we're still working on that's harder is through a single, like, um, interaction with the app for the app to know to call multiple skills as part of a single answer.

**[18:40](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1120s)** Ooh. That's, um... That works sometimes, right? And we're still-- Like, that's something we're still figuring out how to make that more robust, right? Um, but yeah. Like, it's all in a...

**[18:49](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1129s)** Just our, like, our agent harness thing is really simple, so I'm sure we'll figure that out. But we're still kind of discovering the limits of how far we can push the model.

**[18:58](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1138s)** Uh, yeah.

**[18:59](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1139s)** Uh, is there a particular migration format of documentation available when moving from MediaPipe, uh, inference API to, uh, LiteRT-LM? The reason I'm asking is currently the process which I used to follow-

**[19:10](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1150s)** Yeah

**[19:10](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1150s)** ... is if I have a model that's in Python and I convert it to TFLite-

**[19:14](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1154s)** Yeah.

**[19:14](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1154s)** ... quantize it, bundle it. But the bundling happens in MediaPipe, MediaPipe .task file format, I think, or .task files.

**[19:20](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1160s)** Yeah.

**[19:20](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1160s)** And that can be imported to the AI Core ML app. So LiteRT-LM, where does it fit in the stack? Uh, is it-

**[19:26](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1166s)** Yeah. LiteRT-LM file format for, just for stock, um, uh, LLMs is effectively a replacement for .task file. That's a transition we made last year. .task files are still useful for things like, um, the c- like, a .task file creates more things than just an LLM model, right?

**[19:44](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1184s)** So there is like a face mesh task, and obviously that has a lot of other code as well. But for LLMs, we want something dedicated, simpler, that people can use with open developer tooling.

**[19:53](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1193s)** So it, it does bundle the, uh, tokenizer as well?

**[19:56](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1196s)** Yeah. So yeah. So it bundles things like the tokenizer, but it's just the LLM model. Okay. Uh, yeah.

**[20:01](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1201s)** What about CPU? How is the performance on TPU or...

**[20:04](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1204s)** On TPU?

**[20:06](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1206s)** CPU.

**[20:07](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1207s)** CPU. Um-

**[20:07](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1207s)** 'Cause I saw, I saw it, it, it also-

**[20:09](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1209s)** Yeah. So there is another talk tomorrow, uh, from some of my colleagues, uh, including Wei, who's here in the second row. Um, and that has lots of performance data, uh, on Gemma and various models on, um...

**[20:22](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1222s)** Yeah. You can also check out our model card in the meantime if you search Gemma LiteRT-LM model card. We, um, we keep a kind of running... Like, we update that whenever we have new performance numbers on new platforms, so there's a lot of comprehensive data there as well.

**[20:36](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1236s)** Awesome.

**[20:36](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1236s)** Cool. All right. I'm at zero seconds and it's flashing at me.

**[20:40](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1240s)** Yeah. At two thirty tomorrow.

**[20:42](https://www.youtube.com/watch?v=-TiET_K-E_g&t=1242s)** Yeah. Yeah. Oh yeah, two thirty. Sorry. Chin Chin's here. Sorry, Chin Chin. Didn't see you there. [audience applauding] All right. Thanks, all. [upbeat music]
