---
title: "TLMs: Tiny LLMs and Agents on Edge Devices with LiteRT-LM — Cormac Brick, Google"
video_id: "BKWpYIWvAo4"
url: "https://www.youtube.com/watch?v=BKWpYIWvAo4"
upload_date: "2026-05-03"
date_precision: "exact"
duration: "1:20:58"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 14596
---

# TLMs: Tiny LLMs and Agents on Edge Devices with LiteRT-LM — Cormac Brick, Google

[Watch on YouTube](https://www.youtube.com/watch?v=BKWpYIWvAo4) · uploaded 2026-05-03 · 1:20:58 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/BKWpYIWvAo4-tlms-tiny-llms-agents-on-edge-devices))

## Transcript

**[00:00](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=0s)** [upbeat music] Hey, my name is, uh, Cormac Brick.

**[00:16](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=16s)** I work, um, on Google AI Edge, which is a way of kind of bringing models to the edge. This is something we use internally for our own products. It's also something we make available as open source products.

**[00:28](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=28s)** As part of this, we also work really, really close with the Gemma team because they publish a lot of models that are targeted to edge devices as well. Um, yeah, quick bit of background on me.

**[00:38](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=38s)** Um, yeah, I've been focusing on edge AI for the last, like, wow, like, maybe 10 years at, at this point. Um, so started off in 2016 with, like, running a, uh, GoogLeNet on a USB key hardware accelerator plugged into a Raspberry Pi at, like, NeurIPS 2016.

**[00:56](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=56s)** So yeah, it's been a lot of fun over the years. Uh, then joined Intel, w- worked on... Led the architecture for the NPU that goes into all of their laptops these days.

**[01:04](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=64s)** Three years ago, I moved to Google to work as tech lead on edge AI here. Uh, yeah, and it's been great fun. Like, been a crazy few years, as you can imagine.

**[01:13](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=73s)** Um, but yeah, happy to share, like, both where we're up to and also give a kind of overview of, like, as part of that, we can also k- kind of cover the story of, like, where is, um, where is mobile, mobile AI up to today, right?

**[01:26](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=86s)** Like, what's the state of the art? What are the different patterns we see for model deployment? So the two things that I want to focus on in this talk are, uh, tiny LLMs and agent skills.

**[01:37](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=97s)** Um, so tiny LLMs are very, very small models. Um, agent skills are now possible on device with larger models, uh, are needed to make those kind of work fluently on device.

**[01:47](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=107s)** But both are kind of exciting new directions, um, that have only recently been made possible. So as recently as last week when we launched, um, uh, Gemma 4, um, with...

**[01:58](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=118s)** Uh, the DeepMind team launched that. We supported them with a kind of Android and iOS app. That's kind of opened, uh, new possibilities for things we can do on mobile.

**[02:06](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=126s)** So we'll also kind of deep dive into that, um, as well as then looking at what are the types of things we can do with tiny models. So kind of two halves of the presentation.

**[02:14](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=134s)** Okay, so that's the intro. So yeah, this is kind of what I was saying. [laughs] Uh, so first give an overview of, like, hey, what's, like, AI on the edge, like, looking at what we look at as small language models and tiny language models.

**[02:29](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=149s)** Uh, then taking a look at Gemma models, just because that's, um, uh, pretty topical, uh, and the types of performance we see for Gemma models on various types of edge devices, because that's kind of what our team does.

**[02:41](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=161s)** Um, then looking at agent skills, which we built on top of the latest generation of, uh, Gemma models, um, uh, that can run on both Android and iOS, as well as many other platforms.

**[02:52](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=172s)** And then, um, second half, we're going to look at tiny models and how, um, like, how you can fine-tune and deploy a tiny model to edge devices. Um, and then finally, I've an example of an app that our team built, um, that...

**[03:09](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=189s)** Like, a real app, [laughs] uh, using... Not just an example app, using, uh... That's built using tiny LLMs based on Gemma technology as well.

**[03:18](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=198s)** Okay. Okay, so firstly, yeah, I guess folks who are... You guys are already in this room, so you're probably interested in edge AI. This probably goes without saying, but, um, yeah, like, there's a lot of benefits to running on the edge.

**[03:31](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=211s)** There's, um, like, latency or UX improvements for some really sensitive in the loop, um, things like live voice translation, for example. Uh, that's something our team shipped on Pixel last year, where you can do a live voice translation.

**[03:46](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=226s)** Very challenging to do that with the required latency using a cloud service. So being able to do that offline and on the edge is key to be able to meet latency or user experience requirements.

**[03:55](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=235s)** Um, privacy, that's, um, uh, that's definitely a thing as well. Like, we, um, do some, uh... Yeah, uh, there's, uh... People use AI within, like, messaging apps, for example, and people like their messages just to stay on their phone encrypted, fully private.

**[04:12](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=252s)** So that's a good kind of example of where we're seeing LLMs getting deployed, is assisting in some of those types of use cases. Ooh. Okay. Where privacy is, uh, really important.

**[04:23](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=263s)** Um, offline use. Yeah, that's kind of obvious. And then savings. Um, yeah, like we see this being increasingly relevant for laptop users, where you see a trend towards folks at, at least experimenting with, um, uh, experimenting with, um, small language models to do some types of tasks they may do with a desktop agentic workflow they have going

**[04:44](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=284s)** on. Uh, so some folks are interested in exploring savings as well. Uh, yeah.

**[04:51](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=291s)** Okay, so this is, like, what we do as, like, our team. We do enable people to build apps. Uh, we do, uh, MediaPipe, uh, LiteRT-LM, which is a LLM runtime that works on mobile and edge, and then LiteRT, which is just a standard inference framework.

**[05:07](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=307s)** This was a long time ago known as TensorFlow Lite.

**[05:11](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=311s)** That is the types of things we've used that over the years in, is, like, it ships in photos in... Unblur uses MediaPipe in photos. YouTube Shorts, uh, if you've used any of the funny effects in YouTube Shorts, they're also things that our team have built, uh, for these, uh, along with these, with the YouTube team,

**[05:29](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=329s)** um, using MediaPipe and various deep learning tracking models under the hood. Um, and that's also built on the same, uh, MediaPipe and LiteRT technology. And then, yeah, we run this on, like, all Android phones today will use this as part of system services, um, or, you know, third-party apps building on a version of the stack that ships

**[05:50](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=350s)** with Android. Um, but our stack also, like, runs far beyond Android. Um, so we also run... Even it being available, um, as a system service in Android, it's also you can take the same TF Lite file and ship that to iOS, macOS, Linux, Windows, web, or IoT devices just from that same file.

**[06:13](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=373s)** Um, so yeah, that's kind of why deployment is helpful. Uh, one caveat there. That same file deploys on CPU and GPU. For NPU, we need to do some special compilation, and you end up with a special NPU file.

**[06:25](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=385s)** Um, but certainly for, even for, like, the Gemma models we published last week, this is, uh, true that one file can work in CPU and GPU across a wide set of devices.

**[06:37](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=397s)** So then, yeah, some, some of the things we're seeing for LLMs on device is kind of privacy centric stuff, uh, voice agents and local agents, uh, with tool calling is a very popular workflow.

**[06:50](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=410s)** And then, yeah, within our stack we... LiteRT-LM is the, uh, thing that we'll look at a bit later that helps us run, um, tiny LLMs on device cross-platform, and it's fast because we support all of the different hardware accelerators.

**[07:05](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=425s)** Oh, yeah, so this is kind of important, uh, concept is we see two trends happening today. Uh, one is we see kind of system level gen AI. So for very, very large models, the way these tend to turn up on mobile phones isn't that, you know, when you launch a single app, it will download a 4 billion

**[07:26](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=446s)** parameter model, uh, just to, uh, you know, just to help you find a good restaurant in, you know, uh, in whatever app you're looking up, looking in, right? Uh, instead, the trend is to build larger models into the OS.

**[07:40](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=460s)** So we call this, like, system level gen AI. These models tend to be

**[07:45](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=465s)** in the kind of 2 to 5 billion parameter range, right? Like, it depends on the OS and, um, whatever. But, like, this is one choice that we see both the Android team, who we work closely with, and the, um, Apple Intelligence team.

**[07:58](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=478s)** We see kind of similar choices being made by both mobile OS vendors where there's a central model built in, and that is, um, like on Android that's called AICore, and there's things like summarization APIs and, uh, an increasing set of APIs available for developers, including a prompt API where you can use that API.

**[08:16](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=496s)** Um, and that's available on kind of premium Android devices and, uh, premium Apple devices as well. Or, or the... Like, obviously Apple has their own Apple Intelligence thing. But as a trend, this is kind of worth, um, uh...

**[08:29](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=509s)** This is really relevant, right? So if you want a, um, if you want to leverage a, a built-in model, this is a great way to go. Um,

**[08:39](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=519s)** so then the other trend we see is, like, in-app gen AI, which is where the kind of tiny LLMs or, um, TLMs as we're calling them in this presentation are more, uh, are more relevant, right?

**[08:51](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=531s)** Uh, so system gen AI, generally you customize that via prompting, um, or via skills as we're going to see later. Um, um, and it's a foundation model preloaded on device.

**[09:03](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=543s)** In-app gen AI, generally these are custom to tasks. They're loaded with the app or with the webpage. We also deploy some of these, uh, on the web. And generally they're targeted at kind of like wider reach.

**[09:13](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=553s)** So this may work not just on premium devices but all devices because apps, uh, reach is really important for a lot of the app, application developer teams that we work with.

**[09:23](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=563s)** Um, and these, um, yeah, surprisingly you can get LLMs to, uh, if you fine tune for a single task, we've seen really, really strong performance on, you know, simple tasks like, you know, summarization, transcription, or kind of voice to action type things.

**[09:39](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=579s)** We can get really reliable performance from models in the, um, uh, really reliable performance for models in the, like, 100 to 500 million parameter range depending on the complexity of the task, right?

**[09:53](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=593s)** Um, so a good example here is we launched FunctionGemma, um, in December, and that's a, was a 270 million parameter model that was dedicated for function calling. And we're able to show that, uh, doing, uh, like 10 dif- doing voice to function calling for 10 different, uh, functions that were relevant to kind of Android developers.

**[10:17](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=617s)** And our internal evals, we did an internal eval set that kind of reached over, um, it's like 85 to 90%, uh, kind of reliability just using that very small model which was widely deployable to iOS and Android devices.

**[10:32](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=632s)** And that's actually something you can play with in a, a sample app that, that we have that we'll look more at a bit later. So that's an example of, like, a tiny, um, of one use of a kind of a tiny LLM model.

**[10:44](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=644s)** Um, but we're seeing more, um, interest from application developer teams now into kind of fine-tuning models to deploy as in-app gen AI. So the difference here is on the left, yeah, you kind of, um...

**[10:55](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=655s)** The customization on the left is via prompting or skills. Customization on the right.

**[11:01](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=661s)** Like, we would encourage people to do some degree of kind of fine-tuning to make a tiny LLM work. Like, in practice, like, um, yeah, certainly below 500 million parameters that's true.

**[11:12](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=672s)** Maybe for 500 million parameters and above, um, we can do more general purpose tasks with, with a model. But for the really, really tiny models at certainly less than 500, in our experience you need to fine tune to get kind of production level reliability.

**[11:29](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=689s)** Um, okay. So now I'm going to talk about Gemma 4. Um, uh, and Gemma 4, the, the models that were launched last week kind of fall into that, um, kind of system gen AI kind of category, right?

**[11:43](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=703s)** So we can do lots of powerful things with Gemma 4, um, as you'll see. Uh, okay, first we're going to talk about sizes. [laughs] So there's two small sizes which are the first two, uh, which are E2B and E4B.

**[11:58](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=718s)** Um, so these have... Uh, E2B is called that because it has It, um, only needs about 2 billion parameters to be present in RAM to l- to run the model 'cause one of the limiting factors we see with these models is how much RAM you need to have in a device in order to run it reliably.

**[12:16](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=736s)** Uh, E4B has been optimized to run it with 4 billion parameters on device. Um, there are more parameters used by the model, but the other parameters that the model uses are, um, you could...

**[12:27](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=747s)** Like, DeepMind have talks on this later in the week, so you can go there for more detail. But the, the TLDR is the other parameters in the model are used, uh, for kind of per-layer embeddings.

**[12:37](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=757s)** So in our runtime, we don't actually need to load all of those parameters. So we need to maintain them, like the, the 2B and 4B, they need to stay resident in RAM.

**[12:46](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=766s)** The other ones we typically, like, m- memory map them, and we only need to load, like, one line of the embedding table, of the per-layer embedding table and the embedding table, uh, once in the autoregressive loop.

**[12:57](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=777s)** And we actually only need to load a few,

**[13:02](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=782s)** uh, a few hundred bytes or thousands of bytes of that, uh, in order to do the next token inference. So as you go through inference, you don't ever end up requiring to load the whole, uh, PLE table into memory.

**[13:14](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=794s)** And then, you know, depending on the, uh, OS, it'll do a reasonably good job of kind of, um, uh, you know, evicting memory used by kind of older PLE tokens.

**[13:25](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=805s)** Um, so that's why we have this idea of effective. Uh, so the, the smaller models run on... Yeah, you can see on the right, it runs on a variety of platforms.

**[13:33](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=813s)** Um, the E2B and E4B models, these models are on the AICore roadmap, so these models that are available now for experimentation. Um, uh, at the appropriate point in time in the future, the Android team will integrate this into AICore, and they'll be available, uh, more broadly on a wider set of devices.

**[13:51](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=831s)** And there's another, uh, talk next week, or there's a talk here this week or, um, from, uh, Ollie from the AICore team, who'll probably share more details about exactly what that roadmap looks like.

**[14:02](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=842s)** And also there's, uh... Yeah, Omar is gonna do it from the GDM team, is gonna do a deeper dive on, on all of the, the Gemma world. The, the bottom two models, just for reference, these are also relevant for the edge.

**[14:14](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=854s)** They're not really the focus of my talk today, uh, 'cause these are relevant for folks to run on laptops. Uh, the sizes have been optimized to run really well on consumer-grade laptops.

**[14:24](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=864s)** Um, um, albeit ones that have maybe, you know, 32 gigs of RAM. But, um, yeah, that's what these do. So I'm gonna focus less on these, uh, other two models, even though they're very powerful and useful.

**[14:39](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=879s)** Um, yeah. So we can see, like, certainly the E4B model, uh, like both the E2B and the E4B model have excellent, uh, performance on a wide range of things.

**[14:49](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=889s)** Um, um, pr- yeah, on knowledge and reasoning. Um, but one of the big step-ups relative to the... from my perspective as a, like, user of the models relative to the last generation is, uh, they've kind of built-in function calling, which is excellent, and they also have built-in thinking.

**[15:06](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=906s)** So that combination of kind of thinking plus function calling is what unlocks our ability to now do skills on device. Um, as to... So you can just... A- as you'll see in a second, we can, uh, describe a skill, give it to the model, and the model can just pick it up and, and use it.

**[15:21](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=921s)** So that allows us to use that kind of pattern that's proven very popular in the last few months to bring that pattern to mobile, which allows for new types of kind of mobile experiences.

**[15:34](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=934s)** Uh, also for the E2B and E4B, these are multimodal, so they support audio, um, image, and, uh, text. Um, the larger models support just image and text.

**[15:50](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=950s)** Oh, uh, also the other change from a deployment point of view is this is the first time the Gemma models are released as in just a stock standard Apache 2.0 license, which means they're more usable by more people.

**[16:03](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=963s)** Um, again, you'll hear more about this in Omar's talk. Just thought I'd mention it here. Okay. So th- that's Gemma in general. Now just to deep dive Gemma on our runtime and our platform.

**[16:14](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=974s)** Um, so yeah, that same kind of picture earlier, [laughs] right? We have a single LiteRT-LM file, which is a LiteRT file with the things like the tokenizer and the other things we need in one package to run a model.

**[16:27](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=987s)** Uh, that single model runs, um, uh, across, uh, all of these classes of devices, um, uh, across mobile, desktop, and embedded. And we're, yeah, we're pretty excited to, to do more in the embedded space.

**[16:42](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1002s)** There's a lot, particularly with image input, there's a lot of, um, scope for new, um, uh, for, for new, um, IoT use cases. Okay. Bit of an eye chart now, but just [laughs] dig into performance.

**[16:55](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1015s)** So, um, I would say this is a snapshot as of today. Uh, this is something we are continuing to work on, uh, both in cells-- both ourselves and our team, and also with various partners that we have, right, across, like, Intel, um, uh, with the Raspberry Pi team and the Qualcomm team.

**[17:12](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1032s)** We're continuing to optimize, uh, all of these numbers. But we can see we can do, um,

**[17:19](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1039s)** certainly on, you know, for the 2 billion parameter model, we can get really compelling performance on a, like a high-end Android phone can do thousands of tokens per second on a GPU.

**[17:30](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1050s)** Um, also thousands of tokens per second on MacBook or, um... But the, the bottom two rows then are, like, on a Raspberry Pi, we can get, um, about 133 tokens per second, which is sufficient to do, um, kind of simple image analysis use cases with reasonable latency.

**[17:48](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1068s)** Um, and also the bottom one is us running on a hardware accelerator. This is a Qualcomm kind of IoT/robotics development, uh, like development platform, uh, that they have available.

**[18:01](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1081s)** And there we can see pretty compelling performance as well because we've gone and used the, uh, NPU, which, uh, which gives, uh, a lot better performance. And then, yeah, you can imagine, uh, then we have corresponding performance on the E4B model, um, which works, uh, on, yeah, a wide set of devices as well with, um,

**[18:21](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1101s)** yeah, kind of proportionally less prefill and decode performance, right? Given the size and the numbers of parameters we need to fetch. But yeah, broadly they're available on lots of platforms.

**[18:32](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1112s)** Okay. So now what can we do with those models? Uh, lots of things, right? Um, so one of the things I wanted to talk more about because it's like net new rather than just kind of show you like our image analysis or audio transcription or audio translation, right?

**[18:46](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1126s)** There's a lot of things we've been able to do with models from my perspective for a while that these... that, uh, the Gemma 4 models are, you know, much better than their predecessors at.

**[18:56](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1136s)** Uh, but we, um... The thing we're-- The thing that's newest, uh, from my perspective is kind of agent skills on device. So this is, uh... So we have an, an app.

**[19:07](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1147s)** Um, I don't know if you guys have seen it. It's available on both iOS and Android, uh, called Google AI Edge Gallery. And, um, this allows you to do lots of different things, like to just do basic AI chat stuff or ask questions of an image or, um, uh, do kind of transcription or translation use cases starting

**[19:26](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1166s)** from audio or like audio to function calling type use cases. But the one in, um... Yeah, the second from the left is agent skills that I'm going to do a deeper dive on today.

**[19:40](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1180s)** Okay, hopefully this will play. Ugh. Okay. That is very annoying. Sorry. I, I will fix this before we post slides. Um, oh wait. Let me see if this will...

**[19:59](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1199s)** Ah, okay. And is the sound going to work?

**[20:05](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1205s)** Morning Gemma. Let's log a new mood journal entry with school night plans with-

**[20:08](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1208s)** Hmm. Okay. So this is playing but sound is not working

**[20:11](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1211s)** I got eight hours of sleep-

**[20:12](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1212s)** Oh.

**[20:13](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1213s)** And I'm looking forward to hanging out with Amy today.

**[20:17](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1217s)** So this is a journal skill app we're looking at here

**[20:20](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1220s)** or a mood tracker where you... where it logs mood and sleep and then-

**[20:27](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1227s)** Perfect. Analyze the trend in my mood over the last seven days.

**[20:41](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1241s)** Okay. So what's happening here is, um, with the mood tracker app, it kind of logs, uh, it logs your moods or observations to a diary-

**[20:51](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1251s)** Awesome.

**[20:51](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1251s)** And then the LLM is able to go back in and summarize the content of that diary.

**[20:53](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1253s)** I'm busy making breakfast. Can you check my calendar for the day and show me in bullet list?

**[20:55](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1255s)** What's interesting here is this is just... Okay. This is just... I, I won't kind of repeat this more. Okay. So what's interesting here though is the way this is done, which we're going to look in more detail.

**[21:05](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1265s)** This is, isn't a kind of custom fine-tune. It is just us giving a particular skill-

**[21:12](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1272s)** Amy wants to meet and must be available

**[21:12](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1272s)** ... with a little bit of JavaScript that the, uh, that the model can call, um, to the model. And then through just a free text interface, you're able to...

**[21:21](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1281s)** like the model is able to use and pick up that skill. So it's also able to call a... There's two skills act- actually happening here.

**[21:27](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1287s)** I believe Amy will pick up her Oscars this Oscar.

**[21:27](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1287s)** One is the mood tracker skill, and the other one is the, um-

**[21:30](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1290s)** Can you check Wikipedia for the latest information?

**[21:33](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1293s)** The other one is the, uh, was the, uh, map skill, and now it's using a query Wikipedia skill here to look for latest information from the Oscars. So versus having a model that's just like pinned in time, it now becomes really easy-

**[21:46](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1306s)** Which film won best picture?

**[21:46](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1306s)** ... to extend the model with like, uh, with skills such as kind of map lookup, something like, uh, interactive journal-

**[21:53](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1313s)** Which film won the most nominations?

**[21:53](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1313s)** ... that you can both add, subtract entries to from voice as well as query. Um, uh, and also kind of adding more modern knowledge or relevant knowledge.

**[22:03](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1323s)** For breakfast, I'm feeling a little...

**[22:03](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1323s)** So we're showing, um-

**[22:04](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1324s)** Can you pair this vibe with something?

**[22:06](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1326s)** We're showing Wikipedia in this case. Um, oh, this is another fun, uh, skill that somebody in the team also developed, was the mood music skill, which calls a web service to compose music based on a single image and plays it.

**[22:20](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1340s)** Um, so yeah, it's able to kind of, [piano music] uh, compose some lo-fi music to go with the person's breakfast sort of use case. But it's a new, um, like, I guess, kind of paradigm in how we're able to like really, really, really easily extend the models.

**[22:34](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1354s)** And to do that in a pretty kind of low-code way, as you'll, you'll also see in a bit when we see, uh, when we dig into how this, uh, works under the hood.

**[22:44](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1364s)** Okay. So yeah. So examples here, and I'm not going to play all of these videos, uh, maybe to save time because I think you've seen many of them. So one is we can augment the knowledge base.

**[22:54](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1374s)** There's one pattern that we find interesting. We can produce kind of rich interactive content like flashcards for visualizations and I... Yeah. Um, uh, where we can... instead of like if you ask to summarize something in three bullet points, you can have like a JavaScript skill to kind of show those bullet points as a card instead.

**[23:15](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1395s)** Um, so you can just say like, "Summarize and show a card." Like, uh, "Summarize this," and if it thinks the, the card display will be more helpful for the user, that will get used.

**[23:26](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1406s)** Um, our music synthesis. Okay. So I'm going to skip forward a little bit from the demos to

**[23:38](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1418s)** how we build them. Okay. So what's actually happening

**[23:42](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1422s)** is, um, the way we've built the skills is they're efficient. Uh, so the instructions can be kind of loaded on demand. So this kind of uses a principle that you may have seen, um, uh, that you may have seen elsewhere of, um- Kind of, uh, well, um, like kind of progressive disclosure of conditional or conditional depth.

**[24:06](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1446s)** So instead of like in an MCP workflow where you need to describe everything about all of the functions, uh, that you need, the way we've structured the skills is there's a kind of one-line description.

**[24:15](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1455s)** The one-line descriptions of the skills is what the agent sees, and then if it thinks that sounds interesting, then it asks for more. It asks to load the skill.

**[24:23](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1463s)** It is a... Like, we teach it a skill to load a skill. Uh, and then it goes in and loads the skill, and it finds out all of the, the details about how to use it, what function calls it can use to, to do that skill.

**[24:35](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1475s)** So this is... Like, that pattern is particularly important for kind of token efficiency and frankly, like reliability on edge models. 'Cause if we had to load all of the details for all of the skills into the edge model, that would be a lot of context for the model to reason over.

**[24:50](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1490s)** And in a lighter weight model like that will, you know, that will hurt kind of performance ultimately, right? Because the lighter weight models are, you know, um, you know, they're really great to be able to run on device.

**[25:03](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1503s)** But in terms of reasoning ability over very, very long context windows, if you can, if you can, uh, have a more condensed context window, that will kind of, uh, up your batting average in terms of kind of quality metrics you're looking at to kind of ship a particular app.

**[25:17](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1517s)** Um, the second part is tool access. It helps us, um, uh, integrate new tools dynamically. So things like there's a ca- Like, we think of them in terms of there's a set of like input tools, like how do you get more information, which could be like Wikipedia or looking up a weather service or something like this.

**[25:35](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1535s)** There's a set of, um, uh... Then there's a set of, uh, things, uh, that are helpful to kind of present new outputs to the user, like kind of showing something on maps or showing something via cards.

**[25:48](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1548s)** So you can have skills both to extend the input and extend the output, you know, the output patterns that a model can do. Um, and it also kind of helps us to bring in domain-specific knowledge bases.

**[25:59](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1559s)** So that skill that's kind of calling Wikipedia, you could easily imagine that calling some, you know, customer CRM internally or some, um, asking data from a local RAG system as well.

**[26:12](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1572s)** Okay. So our... Yeah, so our... Like, within our structure of skills, we have SKILL.md, and then there's optionally kind of scripts or assets where, um, the SKILL.md is the metadata that we always, uh, process.

**[26:28](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1588s)** Um, so, um, like, yeah, the example here is showing extracting text and tables for PDF, and we trigger on PDF for extraction. And then the instructions are only loaded when the model thinks that it requires that skill.

**[26:41](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1601s)** And yeah, this pattern is particularly important. Um, then in, um, within scripts, we do also support, um, uh, people kind of writing custom JavaScripts that can then be rendered within the app, because that's a really, uh, easy way to extend within, um, within both kind of iOS and Android systems.

**[27:03](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1623s)** Okay. So dig a bit deeper then [laughs] is we have within our system prompt, we have our own system prompt that we ship with the app. Then there's a set of skill descriptions which get added to the system prompt.

**[27:15](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1635s)** Uh, and then when the user asks for something, the model decides to trigger the skill by reading its metadata. Um, it then calls the load skill tool that we have under the hood.

**[27:25](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1645s)** Um, it-- the tool response from that function call is then the contents of the SKILL.md file, uh, which is then in the context window. So it now knows about these functions.

**[27:35](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1655s)** Um, and then it calls the run... Oh yeah, so then that's, that also contains some JavaScript, and then we call the run JavaScript, um, uh, tool, which runs the JavaScript that we picked up from the, uh, from the skill file.

**[27:52](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1672s)** And then we call a response on that as well. Um, one other thing to kind of mention as part of this workflow is the... One of the things we did when we were porting FunctionGemma for reliability is within the runtime, we have constrained decoding that applies, but it's kind of choose to only apply to the output

**[28:12](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1692s)** when we're generating a... when we're calling a tool. Um, and we can also... The constrained decoding can constrain it just to the particular tool that the, um, uh, that you're supposed to be calling.

**[28:27](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1707s)** So like in this system, instead of just kind of having generic JSON constraints, we know that there's a finite set of tools that the model is supposed to be able to use, so we can therefore have stronger constrained decoding.

**[28:37](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1717s)** This also kind of helps us have a more reliable system overall by using stronger constrained decoding. Um, we find that's less, yeah, for... We find this helps a lot for like the two billion parameter model.

**[28:48](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1728s)** As, as models get more capable, we find the, like the margin you get from this sort of strict constrained decoding, as we call it, is, um, it's less essential when you're running a very large model.

**[28:59](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1739s)** Like, if you were running a ten billion or a, a very large model. But for really small models on device, this is a very helpful tool that helps us, um, have stronger guardrails for the model, uh, so that we can up the quality so we have something that is, um, useful in production.

**[29:18](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1758s)** So then we support... I wonder. Wait. We'll see if this will play for us. We then support, um, within the app, we support, uh, you can toggle the skills you want to use.

**[29:31](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1771s)** Um, so even the skill descriptions, you can decide how many skill descriptions you want to have live at any given point in time. Um, so this is loading a piano playing skill, virtual piano, which, uh, will do its things.

**[29:44](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1784s)** You can actually tap the keys and play sounds if we can. [piano playing] Yeah. This is just more JavaScript stuff. But then, um, we can also... you can also load custom skills.

**[29:56](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1796s)** So you can write a skill yourself and load it from a URL, which is kind of fun if you want to experiment with kind of prototyping a skill with Gemma for an app idea you have.

**[30:05](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1805s)** This is something that you do. Oh, back there also, the skills can have like an API key as well. So like a secret key. So if you need to use a web service, that's something that the...

**[30:14](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1814s)** you can prompt the user to put in. This is showing then the mood music example again. But, um, we...

**[30:22](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1822s)** And we have a, on our GitHub page, we have a GitHub discussion where users are posting skills that they have written themselves. Um, and the skills in the community that we like, we are then able to kind of pull up and have as, like, featured skills in the app.

**[30:37](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1837s)** So if something developed so that, uh, ones that people develop, we can have a way of kind of showcasing useful community skills to the wider community as well. So this is add third party skill.

**[30:50](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1850s)** I think this is gonna show us. Okay. This is adding an animal intro skill. This is, like, a kids thing.

**[30:59](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1859s)** Uh, it's a lot. It's a lot. So, um, to the app.

**[31:07](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1867s)** Awesome. Yeah. Um, but yeah, the key point here is there's a really, really low barrier to extend the model, right? Um, and to extend the model in a way that is, you know, kind of relevant to downstream app users.

**[31:21](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1881s)** Um, so this is very, very easy. And we're gonna go a little deeper now into see just how easy that is.

**[31:30](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1890s)** If the clicker is... It's, uh, it's a good thing.

**[31:39](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1899s)** Okay. So yeah. So skill... Yeah. So skill architecture, when we go one step deeper, um, this is kind of relevant. So we have our own kind of orchestrator. We- it has a skill registry, and we call the load skill skill in order to load the skills.

**[31:55](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1915s)** And within skills then there's like a JavaScript skill. There's native intents. So at least within, um... For the Android system, we're able to call, like, kind of Android system intents or native intents, and you can c- you can just call those in your skill.

**[32:10](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1930s)** So things like if you wanted to turn off... on and off the Wi-Fi or something like this. So intents that are exposed to all Android that are available in JavaScript, you can certainly use.

**[32:20](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1940s)** Um, uh, then there's, like, kind of the role play, the SKILL.md, which is the persona and scenario data. And then there's the ex- specific skill and resources. And like I was saying before, this can include, um, this can just be JavaScript that runs entirely locally, which is a fully offline experience.

**[32:38](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1958s)** Or like in the music composer one, we actually kind of called a web API, and that needed an API key that then the user was prompted, and that also works within, uh, Gallery.

**[32:49](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1969s)** So, so then, yeah. Then the predefined tools we have under the hood, just to give a mental model of how it works, is we've got a load skill, which helps us load skills, run JavaScript, or run intent.

**[32:59](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1979s)** Um, and just the orchestrator just using these three skills is able to make the overall system work.

**[33:08](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1988s)** So this is another vi- video.

**[33:10](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1990s)** Now, let's test our effective 2B and multilingual-

**[33:13](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1993s)** This is from our Gemini product manager showing, uh, Olivier.

**[33:17](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=1997s)** Hey, Olivier. « Est-ce que tu peux trouver un restaurant français à San Francisco? » Please reply to me in English.

**[33:25](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2005s)** This is a restaurant roulette skill. This... Yeah. We actually have about, like... It was so easy to develop skills using, um, um, using both, um, like, Antigravity, right, or Gemini CLI.

**[33:42](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2022s)** We actually had the team do, like, 80 of these skills. So we had, like, lots and lots of things to, to do, uh, with lots of options in terms of kind of what to, what to show.

**[33:50](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2030s)** Or it was a lot of fun for folks to develop these. So here we can go in and just look at the, the structure itself, uh, of restaurant roulette.

**[34:02](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2042s)** Um, um, yeah. This is the under the hood part. So this required, uh, requireSecret true. Okay. We wanted to get an API key, and it co- searches for 10 restaurants, um, and then returns in...

**[34:18](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2058s)** Yeah. Okay. Returns the location and its cuisine.

**[34:22](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2062s)** Ah, and this is the index.j- dot JS file then, which is, um, where we can have a, um, yeah, simple kind of web view then kind of rendered to have the kind of roulette wheel.

**[34:37](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2077s)** And you can, like, obviously go and code all of this yourself, right? And there's full source code here for the examples. Claude Code, we... Yeah, never got that actually published.

**[34:48](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2088s)** Um, the... But it works really well in Claude Code as well. And we have both a source code for the example and a skill spec for getting started. But what,

**[34:57](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2097s)** uh... And there's full instructions on GitHub if you wanna try writing your own skill.

**[35:03](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2103s)** Uh, but this was, this was the pattern we actually used most. It was using, like, skills to write skills. So using something like, uh, Gemini CLI or Claude Code or Antigravity.

**[35:15](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2115s)** Uh, this was our kind of favorite pattern, where we just say, "Hey, I want to write a skill for AI Edge Gallery." Um, this, this, this example works in Gemini CLI, um, where we just say, "Hey, this is the documentation.

**[35:26](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2126s)** Here are some examples of some skills that you can go and read." Then this is the skill I want to build, which was a offline arc- archiver. Um, oh yeah, the idea is when you...

**[35:37](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2137s)** Yeah, you can, uh, well, just based on things, pictures you took around London, for example, it would then be able to give you, like, there's that cool Churchill statue I kind of walked past.

**[35:48](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2148s)** It could kind of then... It would kind of go and research a bit about Churchill for you. And then on your flight back, you could go back into this skill, and it would have a bunch of information about the stuff that you saw that you could kind of read, uh, on the flight home, for example.

**[36:01](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2161s)** I think that was the inspiration for this one. Um,

**[36:05](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2165s)** uh, yeah. So it kind of... It fetches Wikipedia content and then stores it locally and then has a index. Um, also here with CLI, we can also even ask the, um- Uh, because, uh, we have an ADB skill in Gemini CLI, you can also ask it to test the skill itself by saying, "Hey, you have access to

**[36:26](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2186s)** a phone connected via ADB." And then Gemini CLI uses its Android ADB skill to go in and test that the app actually kind of works and, and that the skill is doing what it says in the app.

**[36:36](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2196s)** And, and we can just add it, ask it then. You can put this in a prompt and ask it to iterate and, um, it'll do some basic validation itself and return it.

**[36:47](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2207s)** Uh, yeah, so this, I think is going to be... If this plays, this will be an example of doing that. I could also have done this.

**[36:56](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2216s)** Um, yeah. So this is, um, this is us using Gemini CLI just to do that. And this works really robustly. I think of the maybe 80 skills our team did internally, maybe m- more than half were, were kind of vibe coded skills, at least initially.

**[37:13](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2233s)** Uh, which then really, really reduces the barrier for folks to kind of extend an LLM to do kind of new things in a way that's kind of useful, uh, for, for their audience.

**[37:26](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2246s)** Um. Take over the screen. Yeah. Yeah, go for it.

**[37:36](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2256s)** Uh, all examples here are running on the smallest model in the in-app, or is it in on device?

**[37:42](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2262s)** The-- We-- All of the examples here are defaulting to the, to the... Good question. Uh, so the question for the rec- recording is, uh, are all of the examples running on the smallest model?

**[37:52](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2272s)** In this case, the examples are running on the 4B model, right? Uh, the 2B model, the skills will work with the 2B model as well, and you can try that, but it's, um, yeah, your, your kind of mileage may, may vary, like simpler skills, fewer skills, that sort of thing, right?

**[38:06](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2286s)** But all of the examples you've seen are running on the 4B model.

**[38:11](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2291s)** Have you tried it with the Chrome CPP?

**[38:15](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2295s)** Uh, trying doing a version of skills in Chrome?

**[38:18](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2298s)** Yeah, so like using the Chrome CPP to, with the skill to actually use a local model to work in your browser.

**[38:26](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2306s)** Uh, we haven't, no. Yeah. It's a interesting thing to try.

**[38:34](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2314s)** Okay. Oh, yeah, and this then is quick shout out to this link. Uh, so a few things about Gallery that I should also mention are... Just quick check on the time.

**[38:44](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2324s)** A few things about Gallery that I should also mention are, one is Gallery is an open source project, and the open source project itself builds on top of kind of the LiteRT-LM kind of tooling that you saw kind of earlier as part of the intro.

**[38:59](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2339s)** So the app itself, you know, as well as being something that's kind of fun to use, so you can like, I, I guess kind of prototype kind of app ideas or to see, wow, is this possible in the model on a phone, or how fast would this be if I ran it on a phone?

**[39:13](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2353s)** Or is this sort of skill actually viable to do? As well as being able to kind of do kind of model prototyping, you also have kind of full access to the source code here and the, um,

**[39:25](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2365s)** and the models... The model also enables... Or sorry. And it also builds on top of the s- the same infrastructure like the open source LiteRT and LiteRT-LM, uh, acceleration infrastructure under the hood.

**[39:37](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2377s)** So if you see something you like in Gallery, you know, yes, you can deploy the Gemma model some other way as well. But if you want to get the same experience or the same speed, you can then just take, um, the underlying kind of open source APIs and, uh, pull a model from our Hugging Face page that

**[39:54](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2394s)** we'll look at more in a little bit and, uh, just run that directly as well. Um, so then as, as part of that, we also have a set of discussions on the Gallery, um, on Gallery that shows the, um, some of the community, uh, skills that have been uploaded from things from like, uh, cat entertainment to, uh,

**[40:18](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2418s)** um, blackjack, right? [laughs] I guess. Um, so these skills you could also, um, you can... People have posted these skills. So if, if you develop a skill, feel free to post it here and, uh, it'll make it more discoverable by other people in the community.

**[40:32](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2432s)** And then the ones here that seem compelling or maybe useful to a lot of people, we can add to our kind of third party preferred skills list in the app so that then it'll make it easier for folks to discover.

**[40:43](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2443s)** Um, yeah. So this is... Yeah, this is something we saw a reasonable amount of action over the weekend on, and it's been something that has only been up since last, last Thursday.

**[40:56](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2456s)** Okay, um, quick time check. Okay. So next up, I wanted to switch gears. So everything we saw with skills kind of really applies to, to, like from your question, applies to the 2B and 4B model, which mostly on mobile phones will be destined for like, um, uh, like system gen AIs where that'll really turn up in production.

**[41:19](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2479s)** Certainly for IoT or for desktop or, um, you know, um, for edge applications, you could just load that model yourself and run these sort of skill use cases in production on like that kind of Qualcomm IoT platform we saw earlier, for example.

**[41:34](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2494s)** Um, but to deploy, to deploy models in-app today and kind of ship them in production apps, like we're seeing more people are using smaller models to do that. Um, uh, so that we would call tiny models, which are less than one billion parameter models.

**[41:49](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2509s)** In our, in our view, these are the sort of things that we work with teams to deploy LLMs within their app, and these are the types of things we're seeing.

**[41:57](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2517s)** So I wanna just kind of briefly take a look at what that workflow looks like. Um, so LiteRT-LM, this is the engine that kind of, that powers, um, Gallery, right?

**[42:09](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2529s)** Um, and itself is a open source project that has, um, C++ and Java APIs. There's Swift APIs coming soon. It also has a Python API as of last week, which is kind of relevant for, um- Relevant for IoT developers who kind of like to work in Python.

**[42:26](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2546s)** Um, um, and that takes a li- an LLM file and has the required components to kind of fully run, uh, an autoregressive loop and expose that via easy-to-use APIs.

**[42:41](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2561s)** Yeah, so it's cross-platform, uh, C++ APIs, and where relevant, the same API can, uh, be used with hardware acceleration, like the Qualcomm example. Um, um, we also, for other smaller models in the past, we've published, um...

**[42:59](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2579s)** We don't have this yet published for Gemma 4, but in the past, we've also published models that work on, uh, MediaTek silicon as well and Intel silicon as well.

**[43:08](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2588s)** Um, so yeah, so over the course of the year, um, and as there are more and more smaller models available, we'll see broader, uh, NPU support.

**[43:18](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2598s)** So then the workflow is, you know, um, you start from Transformers. We use a package called LiteRT Torch that can, um, do, uh... That has some generative optimizations that will optimize for LiteRT and also has quantization built into the workflow.

**[43:34](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2614s)** Then that gives you, uh, a LiteRT-LM file, um, and you can then deploy that. Um, you can either prototype it with the Gallery app or just deploy it directly, um, to your kind of production candidate use case using LiteRT-LM in whichever platform, uh, you wanna work with.

**[43:52](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2632s)** Um, yeah, this is another view of that flow. I guess, yeah, for really advanced use cases, we have LiteRT Torch generative API, so if you actually want to write your own...

**[44:03](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2643s)** If you want to write your own Tiny model from scratch and train it from scratch, we support that workflow as well as just kind of fine-tuning stock standard workflows, and there's an API called the Torch Generative API that allows you to, um...

**[44:17](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2657s)** Basically, it's got kind of building blocks, uh, for LLMs, um, that supports many common LLMs that are, um, in native PyTorch that are in a way that give really, really good performance when you run them on-device.

**[44:29](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2669s)** Um, and are... Yeah, so that's the flow. Wow, this is, this is really in the weeds now. So we, [laughs] um, this is our stack to kind of deploy on NPUs.

**[44:40](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2680s)** Um, the... Wow. Takeaways from this slide are maybe two things. One is under the hood, we actually invest an awful lot of work in, um, optimization libraries. So we've XNNPACK, which is a CPU optimization library, and ML Drift, which is an optimization, optimization libraries for GPUs.

**[44:58](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2698s)** So we s- we have teams who work in these to ensure that both of these have excellent performance. Lots of Google's 1P apps rely on both of these libraries.

**[45:06](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2706s)** Um, so we're very motivated to ensure their, um, they have really great performance and work in the widest possible set of devices. And these are used what we call, like, the JIT workflow, like a...

**[45:17](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2717s)** where we produce a single artifact called a LiteRT-LM file or a LiteRT file that can work across CPU and GPU and get deployed to lots of types of devices.

**[45:27](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2727s)** For NPU, we need something a little more specialized. For NPU, we need to call a vendor compiler plugin upfront, and that uses an ahead of time compiler workflow. So you need to produce an artifact that's particular to a particular NPU.

**[45:39](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2739s)** Um, and then within our runtime, we, um, we call a dispatch to a particular, um, API that's allowed to dispatch work to the device driver of the NPU. Uh, but, like, both of these are available through a consistent API.

**[45:56](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2756s)** So even though the, the path, the JIT versus AOT affects the kind of the build workflow, the actual, the app development workflow is very similar, um, across, uh, NPU or CPU or GPU.

**[46:09](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2769s)** Export and inference is ac- really simple. Uh, we've LiteRT Torch to just export. Um, I know I've talked a lot about, uh, Gemma models because it's kind of like the Gemma week for us.

**[46:21](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2781s)** Uh, so we're very excited about Gemma at the moment. It's worth kind of calling out, we do support third-party models as well. So there's a Qwen 6B parameter model is what's there.

**[46:30](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2790s)** And those Qwen models also work in the app, right? Which is what you're gonna see on the right-hand side. And the app also supports just loading any LiteRT-LM file and kind of running it and getting benchmark stats, which we'll hopefully see in the video in a second.

**[46:44](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2804s)** Um, so you can run it like, say, on GPU, and then... Dun, dun, dun. Dun, dun, dun.

**[46:50](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2810s)** The latest Pixel that you're simulating here?

**[46:55](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2815s)** Wow. Actually, that's a great question. I... To be honest, I don't know. This... We do a lot of testing on Pixel and a lot of testing on, on S25 as well, right?

**[47:09](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2829s)** Um, so it... I, I assume it's one of those two devices, [laughs] right? Uh, but I, I don't know definitively. Um, and we... Actually, we didn't show it there because we...

**[47:19](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2839s)** Like, recently, like in the last release, we've added a, an optional icon underneath each chat, and if you click on it, it shows you the kind of prefill decodes, um, stats for the model.

**[47:29](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2849s)** So you can just... If you want, like, so you can, you can find any model we have on Hugging Face and, uh, load that in the app and then run to see the benchmark stats for this model on a particular phone if you want to.

**[47:42](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2862s)** Um, so yeah. So you can, um... And also in the command line, like if you run... If you're running on desktop, you can also, um, just use kind of LiteRT-LM run if you want to kind of do some desktop prototyping to kind of understand how models work in desktop.

**[47:58](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2878s)** You can also do that. And then, yeah. So I guess this is another... Yeah, this is another third-party model. This is FastVLM. This is a model from, um, yeah This is a model from Apple.

**[48:11](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2891s)** It's actually really, uh... It's a really nice, uh, VLM model that's only 500 million parameters. Um, and literally this is running with hardware acceleration on Qualcomm, uh, which is why it's running so fast.

**[48:24](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2904s)** Um, and this is running... Yeah, this is running on an S25, I think, um, 'cause it's Q- it's Qualcomm silicon. And this is literally we just have it running in a loop saying, "Describe the scene.

**[48:35](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2915s)** Describe the scene," uh, with video input. And it runs... Yeah, it runs really, really fast. Um, so this is a good example of what's possible with a model that's feasible to deploy on device.

**[48:47](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2927s)** Like, we haven't, we haven't, in this case, done 4-bit quantization, but I assume had we been motivated enough, we could have done that. And [laughs] we would then have, like, something that has, like, just...

**[48:58](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2938s)** That only requires an extra maybe 250 or 260 megabytes in your app to give this type of experience. So yeah, they're certainly feasible. And this is earlier when I was saying about models.

**[49:09](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2949s)** Like, this is an example of s- of a general purpose 500 million parameter model. Like, it's been trained on a fairly narrow set of things, which are, like, kind of scene descriptions or just, like, image to description.

**[49:21](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2961s)** So it's... Like, it's a narrow-ish use case, but still general purpose also, right? So this, this is a good example of the, the larger tiny models. [laughs] Uh, the smaller ones, like, that we have with, like, Gemma 3 270M, for example, uh, those models typically require fine-tuning to do a particular task.

**[49:41](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2981s)** Uh, but, um, yeah. But this is a good ex- This is why I included it. This is a good example of a general purpose, um, uh, tiny model that is, is very useful.

**[49:51](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=2991s)** Uh, there's also... Like, it's worth noting, like, I, I don't think I've included in the talk, other examples of general purpose tiny models include there's a lot of s- very small transcription models, uh, or some narrow pairwise translation models out there at the moment as well, many of which we support, many of which are on our Hugging

**[50:09](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3009s)** Face page as well if you wanna kinda check them out. There's a, um, yeah. There's a bunch of, uh, things available on Hugging.

**[50:17](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3017s)** Oh, yeah. So that's... Yeah. Next slide is... This is just showing a handful of models that I, um, wanted to talk about. So FunctionGemma is one that we published with, um, a partnership with GDM last year.

**[50:31](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3031s)** This is FunctionGemma that was a general purpose model that you can further fine-tune for function calling, and there is Colab notebooks out there if you wanna look it up in terms of how to format data sets and how to, how to fine-tune f- how to fine-tune FunctionGemma for function calling.

**[50:46](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3046s)** The next two ones above that are Mobile Actions and Tiny Garden. Mobile Actions is a... This is the example I mentioned earlier that has the 10 different mobile actions that are...

**[50:55](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3055s)** we fine-tuned ourselves, where we achieved, I, I think it was, like, 86 or 70% reliability on those. Uh, Tiny Garden is another. Like, this is a game, uh, that is...

**[51:07](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3067s)** we built inside in the Gallery app that you can play with as well. It's just another example of a voice-to-function calling fo- fine-tune model, uh, that you can, can use.

**[51:17](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3077s)** Um-

**[51:17](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3077s)** What is the IT, uh, suffix indicate?

**[51:21](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3081s)** Um, IT is instruction fine-tune. So we, in models, uh, when GDM publish models, they sometimes have PT suffixes and sometimes have IT suffixes. Um, PT is when, um, PT is when we publish a model just after pre-training before fine-tuning.

**[51:40](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3100s)** That's kind of helpful for kind of expert users because you can do all of your own instruction fine-tuning, so you can fully control the model's personality, and you're not trying to, like, unlearn some fine-tuning we did.

**[51:53](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3113s)** In this case, the way we teach the model how to do function calling is actually via instruction fine-tuning itself. So when we publish a model for further fine-tuning for function calling, it already has a, like, function calling personality, and that's actually what we wanted to publish.

**[52:09](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3129s)** Um, so in this case, this model is for further fine-tuning, but it's an IT model. More typically, if you see for larger models, um, you... Like, certainly for the Gemma 3 family, we had both IT and PT checkpoints.

**[52:24](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3144s)** Uh, yeah. We had both IT and PT checkpoints for those depending on if you had a large volume of data and you want to do full fine-tuning yourself. Like, I think there's, there's a separate conversation on, like, sovereign AI use cases that, uh, s- some of the DeepMind people are gonna do later in the week.

**[52:39](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3159s)** And I, I imagine that will be a, "Hey, start with our pre-trained checkpoint, and now add a huge corpus of data, of sovereign data or enterprise data, and you can fully fine-tune a 27 billion parameter model to do, um, stuff."

**[52:52](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3172s)** Um, yeah. Oh, another example here is EmbeddingGemma. Um, I know that's not a... Technically it's not an LLM, but EmbeddingGemma does, um... That's a text embedding model that, um, that, uh, we published with the Gemma team last September, and, uh, that does text embeddings for RAG-type use cases.

**[53:14](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3194s)** But that's also, like, a very, very strong embedding model that only takes 300 million parameters. It's another example of a kind of high utility, um, uh... Yeah, I, I guess it's not technically an LLM even if it is a transformer inside.

**[53:27](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3207s)** But, uh, it's another example of a tiny model that's, uh, very useful for on-device use cases.

**[53:34](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3214s)** Okay. Yeah. Uh, I've kind of already covered this, I think, 'cause we have, um, yeah, both AOT is... AOT compilation is our workflow for hardware acceleration. On device is best for distributing small models to lots of platforms.

**[53:50](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3230s)** Um, okay. Yeah. And then I kind of covered this as well. So LiteRT-LM itself is built on LiteRT, and it supports, like, all of these types of models, and you can find, like, non-LLM models also on Hugging Face.

**[54:05](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3245s)** This is kind of relevant because you typically, when you're building a more complex app, you need some things around an LLM, like a voice activity detection model or a denoising model.

**[54:16](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3256s)** Um, so many... These models are also available using just the LiteRT runtime. Like, LiteRT-LM is the runtime that has the full auto regressive loop it builds in LiteRT. And there's a set of LLM models that are available to use with LiteRT-LM, but there's lots of supporting, um, uh, just kind of, um- Uh, how do you say?

**[54:36](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3276s)** Um, non-autoregressive models that are available to use with the LiteRT API that are kind of relevant to deploy, uh, they're typically used to deploy a full app.

**[54:47](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3287s)** Okay. And this was the earlier thing I was saying about, um, for advanced usage, you can fully customize models. So if you wanted to write your own, uh, Llama or Moonshine or Phi or Qwen variant, uh, you can using the code in this directory.

**[55:06](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3306s)** Okay. I'm gonna have probably on track to finish a little early, I would say. Okay. Um, so that's it in terms of the tiny models, examples, and workflows. Um, so there's a lot and there will be...

**[55:22](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3322s)** Yeah. So there's, uh, a lot we can do now with very tiny models. Um, 500M class are available for some standard features, uh, for smaller LLMs. We've had a lot of success fine-tuning them, uh, for apps.

**[55:36](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3336s)** And what I'm going to show next is an example of a app that we've built using, uh, tiny LLMs. Uh, so this is an app that's available on iOS, uh, only for some reason, um, uh, called AI Edge Eloquent.

**[55:52](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3352s)** Um, what this is, is a kind of transcription, um, model. But instead you may have noticed that as a speaker, I say lots of ums and um, right? If you got the transcript of this presentation, it was, uh, it wouldn't be a great transcript.

**[56:06](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3366s)** There would be lots of, uh, lots of, uh, interjections. This, uh, Eloquent was built for that type of transcription user story where you, um, where it does dictation, but then as a separate, um, kind of, uh, automatic kind of polish, uh, step where it can kind of remove all of the kind of interjection and, and words.

**[56:29](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3389s)** So if you wanna dictate a message for use later, um, it's able to, you know, clean up idioms of speech. One of the other things it has as well is a, uh, a biasing, uh, list.

**[56:43](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3403s)** So one of the things we found ourselves is like if we're talking about LLMs, you would say, "Oh, have you trained a LoRA for this or got it?" And any standard, um, any standard transcription service would when you say LoRA, it would translate that to the name L-A-U-R-A is typically what happens.

**[57:00](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3420s)** Whereas you can give it a list of kind of keywords or technical terms as well, and then the model will kind of, um, uh, bias to those words, right?

**[57:08](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3428s)** Um, because that's how real people spell. So you can-- So the, the kinda key features here is, A, it runs entirely offline, B, it's got its own kind of biasing dictionary, uh, if you wanna call it that, and then, C, it kind of cleans up the text if you see, uh, uh, in the middle, it has this

**[57:24](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3444s)** kind of polish step, right? Um, and overall, yeah, this is the kind of gives a pretty, uh, neat offline, um, uh, yeah, a kind of no, no cost, right?

**[57:36](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3456s)** Like, it goes, goes back to that kind of cost motivation at the start as well, 'cause there are some paid services that do this. Um, but it can give you really clean, uh, cleaned up text.

**[57:44](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3464s)** Is, is that last step done by changing, like, se-setting special tokens in the LLM? Or like, is it done last, like, by overlaying a map or something?

**[57:53](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3473s)** Which is this? The-

**[57:54](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3474s)** The, the last step where, like, the LoRA example.

**[57:57](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3477s)** Is it done-

**[57:58](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3478s)** We-

**[57:59](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3479s)** ... by the second model, or is that done in the model?

**[58:01](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3481s)** Ish is... We're gonna... Give me, give me two slides. I'll answer your question, but yeah, good question, right? The question for the roo- for the recording was, is the, is the polishing done inside in the main model or outside, and how is biasing applied?

**[58:16](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3496s)** And we're gonna answer it in two slides, hopefully.

**[58:19](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3499s)** Yeah, personalization. Yeah, this is the, uh, personalization. So you can add, um, you can add things like LoRA, [laughs] the example we always use 'cause it's kind of, uh, near and dear to our hearts.

**[58:33](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3513s)** So it allows you to... If you want to connect it to your Google account, it can import stuff from Gmail or something, um, and look for unusual words, and then add them to their biasing list, or you can add them in yourself.

**[58:44](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3524s)** The sort of things people usually put in here are names because, like, um, models will get uncommon names wrong frequently, right? Um, as well as technical terms, right? So like Jianing is and Cyril, these are two of the people on the team who developed the app.

**[59:00](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3540s)** Uh, yeah, so no surprise, uh, that's the example we have.

**[59:07](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3547s)** Okay. So this is where we... Yeah. So the text polishing engine is what we're calling it in this stage. [laughs] Uh, so we have two steps here. Uh, important to note that both of these, um...

**[59:23](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3563s)** Yeah. First-firstly, I'll describe, then I'll talk about models. So microphone input goes into a speech recognition engine that delivers a unfiltered transcription. Then in the bottom half, we have the kind of personalization flow where you get a set of kind of uncommon or unique words that then goes into relevant terms.

**[59:39](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3579s)** Both of these go into a text polishing engine, which is then a, um, dedicated L- mini LLM just for text polishing, right? We could probably have built like one LLM to do all of this, right?

**[59:51](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3591s)** But it's actually... Like, sometimes, like one of the other realities of mobile development is sometimes it's, like with tiny models as well, there's this kind of like modularity story.

**[1:00:01](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3601s)** So that same transcription engine in your app, you may have some other use case for that, and you may not want to pay, um, you know, you can recoup the cost of those weights by using them in multiple places, right?

**[1:00:12](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3612s)** So this, this is a pattern we see emerging as we build more of these types of apps is that kind of modularity playbook. So yeah, in theory, those two models could be stitched together.

**[1:00:21](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3621s)** In practice, it's kind of a more pragmatic choice to have separate models.

**[1:00:25](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3625s)** Again, this is more adept as well.

**[1:00:27](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3627s)** Yeah.

**[1:00:27](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3627s)** Now you can-

**[1:00:28](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3628s)** And you can also inspect what's happening in the middle. It's easier to debug, right? Um, we see the same a little bit with voice-to-function calling, like should, you know, uh, as well, but that's another story for another day is, um...

**[1:00:38](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3638s)** But it's, uh, yeah. So- Okay. Then the other thing to point out, the ASR engine and text generation, these have little... I don't know if you recognize the Gemma logo in the corner.

**[1:00:51](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3651s)** These aren't, like, officially published Gemma models, but these are-- We've basically done the same workflow that we're advising to other people to do, to do. We have taken the Gemma models, the smaller Gemma model, right?

**[1:01:03](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3663s)** This would be a derivative of like... This would be something from the Gemma 3 270M lineage, is the best way I would describe it, right? And we've basically taken that model and done a fine-tuning just to have, um, uh, just to have a transcription engine and then just to have a text polishing engine.

**[1:01:23](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3683s)** Uh, we've fine-tuned them. Generally, what that workflow looks like, to give you a bit more insight, is we'll use a workflow of using a much stronger LLM in the cloud to generate lots and lots of synthetic data that corresponds to the type of thing we want.

**[1:01:36](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3696s)** And then once you have a few, you know, low digit millions or tens of millions, depending on how ambitious you want to be of synthetic data, you kind of put that into a fine-tuning workflow, and you fine-tune the base tiny model you're working with to get a derived model.

**[1:01:51](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3711s)** And, you know, that same workflow we're showing here, um, you know, uh, you can then use to... Like, we've used that internally to kind of ship a stronger, um, to ship a stronger, uh, note-taking app, right?

**[1:02:05](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3725s)** But that same workflow is, uh, the reason I'm showing it here is, like, a real life example that like, um, of how we're using Gemma-derived tiny models in order to be able to, like, build new production apps.

**[1:02:15](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3735s)** And we're using this flow in, yeah, in-- for, for lots of other use cases internally as well, supporting Google 1P products in lots of other ways that, um, those products will probably talk about themselves in time, right?

**[1:02:29](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3749s)** Um, but yeah, like, like, smaller Gemma models are really, really powerful for this type of use case. Um, and we're seeing good mileage coming from this. Yep.

**[1:02:38](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3758s)** Are you gonna, like-

**[1:02:39](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3759s)** Yep

**[1:02:39](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3759s)** ... combine it with, like, keyboard? Because this is a very useful thing.

**[1:02:42](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3762s)** Yeah.

**[1:02:43](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3763s)** Yeah.

**[1:02:44](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3764s)** Yeah. So this is-- that's what the text polishing engine does. Like, as part of that we, um... Wow. Like, the text polishing engine was able-- was trained, was instruction fine-tuned, I guess, to kind of have a system prompt of like, "Hey, these are your special words.

**[1:03:01](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3781s)** Uh, please, uh, please correct, uh, anything that sounds like these words to these words, and then also remove, um, interjections or lack of clarity, or even things like, 'I forgot to say this,' or, 'Scratch that.'" Like things like this.

**[1:03:17](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3797s)** Probably a skill, huh?

**[1:03:18](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3798s)** Yeah. No, this-- in this case, it's not a skill because this is a tiny model. We've actually just trained the behavior into the model. It's true with a, with a four billion parameter model.

**[1:03:25](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3805s)** Maybe there's a version of this you could do as a skill, which would actually be an interesting side project. Uh, yeah. Maybe there is a version of this you could use as a skill.

**[1:03:32](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3812s)** But for the tiny models, the playbook we're generally seeing is really useful is synthetic data, data generation with a larger model, and then pick an off-the-shelf like Gemma 3 270M, right?

**[1:03:45](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3825s)** Or similar, and run with that with fine-tuning. And then you can, um,

**[1:03:52](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3832s)** combined with quantization, you can then ship a pretty compelling narrow feature to a very wide set of users, uh, powered by an LLM that works on lots of devices.

**[1:04:01](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3841s)** Yeah.

**[1:04:01](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3841s)** Do you have, um, like in GitHub repo or like somewhere workflow how to fine-tune it? Because you don't just fine-tune it, right? You had like warm up the training and then start.

**[1:04:12](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3852s)** Yeah. We do. With the Gemma 3 270M publication, we do have a Colab notebook. And with Gemma 3 270M and FunctionGemma, both of these, when we ship those models, have Colab notebooks that show how to do kind of fully fine-tune, um, models.

**[1:04:27](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3867s)** Uh, how to, how to do full fine-tuning. Yeah.

**[1:04:30](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3870s)** Uh, okay. So regarding the fine-tuning.

**[1:04:33](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3873s)** Yeah.

**[1:04:33](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3873s)** What's your experience? Uh, let's take the, the function calling example.

**[1:04:38](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3878s)** Yeah.

**[1:04:39](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3879s)** Uh, and you said you had, uh, eighty percent chance of hitting the ten, ten functions. And-

**[1:04:45](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3885s)** So it was eight... Uh, we finished that-

**[1:04:47](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3887s)** That, that is probably after fine-tuning.

**[1:04:49](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3889s)** Yeah.

**[1:04:50](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3890s)** And could you say some numbers before? What, what's about-

**[1:04:53](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3893s)** Oh, wow

**[1:04:53](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3893s)** ... are we talking?

**[1:04:54](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3894s)** Oh, wow. You're-

**[1:04:55](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3895s)** Are we... Is it ten percent? Is it fifteen?

**[1:04:57](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3897s)** Like forty something percent. Forty something percent to eighty-six percent, right? Within that eighty-six percent as well, right? 'Cause I don't wanna, um, there was one... Oh, wow. We had, we had ten functions, and maybe two of those functions dragged our average down a lot.

**[1:05:12](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3912s)** It was like eight simple functions that were over ninety, like ninety-three percent type thing. So we, on very simple functions, we had like really, really high reliability. And then the, yeah, I, I just forget the actual details, but there was like two that kind of brought the average down to more like kinda eighty-six percent, which was where

**[1:05:28](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3928s)** we finished. Um, there's also a blog post you can read about that for more detail. Yeah. Um, but we'll see this in... Yeah. We, we see this with smaller models all the time.

**[1:05:39](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3939s)** It's like a, like our experience is on a given eval, um, like fine-tuning is between twenty and forty points on the eval. So it's like it's a really, really significant win for tiny models, right?

**[1:05:52](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3952s)** Like when we're talking two hundred million parameters, right? Um, or two seventy, right? Like we published with 3M. Yeah. Um, their fine-tuning is, is essential for most things, right?

**[1:06:05](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3965s)** Unless you have a, unless you have a model that is already published, you know, to do a narrow task, right? Like you'll find a transcription, you'll find transcription models out there that are in that size that work really well at one task and don't require further fine-tuning.

**[1:06:20](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3980s)** But that's because they've been scoped to the narrow task from the outset, right? But if you want to do your own narrow task, yeah, right? And ship something to lots and lots of devices, then yeah, fine-tuning is, um, at least for now, it's, it's the workflow of choice.

**[1:06:34](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3994s)** Yeah. It may change.

**[1:06:36](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=3996s)** Do we get a Colab that can use the web view?

**[1:06:40](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4000s)** Because now with these models it's possible.

**[1:06:43](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4003s)** Um, that's a good question. So we have a Colab to get as far as the LiteRT file, right? Um, our support for LiteRT-LM on web is work in progress, right?

**[1:06:59](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4019s)** Like we, um, yeah. Yeah, is-- I'll just say that. Like please look at our GitHub. Please look there for latest status, right? You, you'll see it.

**[1:07:08](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4028s)** One more thing.

**[1:07:08](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4028s)** Um, yeah.

**[1:07:08](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4028s)** So like will we get a fine-tuning manual for Gemma 4 by any chance?

**[1:07:13](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4033s)** Um, there are... So Gemma 4, what was announced last week was small models and medium-sized models, right? In the past for Gemma 3, we also published tiny models, right?

**[1:07:26](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4046s)** So, um, uh, but this is like they were the first models we shipped for Gemma 4 were last week, right? So there will be more Gemma models in future, I imagine, right?

**[1:07:37](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4057s)** Um, there are some fine-tuning already available for the larger models, right? But for the tiny models we've published at this point in time, right, and if anybody's reading or listening to this talk in a few months' time, please search the web for the latest information.

**[1:07:51](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4071s)** But as of right now, the tiny models we have published are Gemma 3 tiny models. Um, and they do have for FunctionGemma and for Gemma 3 270M, there are fine-tuning workflows, uh, available, right?

**[1:08:02](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4082s)** For Gemma 4, as available last week, there are some workflows, um, there are fine-tuning recipes in, uh, Vertex and elsewhere, I believe for those. And but, um, check out the other Gemma talks, uh, later in the week and you'll, you'll see and hear more.

**[1:08:20](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4100s)** Uh, oh yeah. So the Eloquent thing is actually available on iOS if anybody wants to give that a go. And that-

**[1:08:25](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4105s)** Yeah. Not in Europe, though.

**[1:08:27](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4107s)** Not in Europe?

**[1:08:27](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4107s)** Yeah, I could not download it.

**[1:08:28](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4108s)** Oh, okay.

**[1:08:30](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4110s)** Yeah. You can find it on web browser, but not on the-

**[1:08:33](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4113s)** Oh

**[1:08:34](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4114s)** ... App Store.

**[1:08:35](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4115s)** Wow.

**[1:08:35](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4115s)** So that needs to be enabled, I guess.

**[1:08:37](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4117s)** That's really helpful feedback.

**[1:08:39](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4119s)** Yeah.

**[1:08:39](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4119s)** I'll pass that along. Okay. Uh, yeah. And then wrap up. Yeah. The kind of key takeaways. System GenAI, medium-sized models in, in our, uh, or small models in our parlance, right?

**[1:08:51](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4131s)** Um, will be kind of turning up in a, a mobile device near you. Those same models are excellent for use in embedded systems, embedded platforms. Um, uh, at least for now, given the memory we have in mobile phones, which doesn't look to be getting larger anytime soon given the cost, um, tiny models are kind of where it's

**[1:09:10](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4150s)** at, um, for deploying things widely, right? We hope to make those easier and easier. Like we hope to have stronger and stronger models available, uh, through the partnership with GDM, and we want to also make the, the fine-tuning workflows as easy as we can, right?

**[1:09:24](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4164s)** To enable, to make this kind of more accessible. Um, but yeah, happy just to kind of share what we've been doing in both of these fronts. So I think we've nine minutes if anybody else wants to ask any questions.

**[1:09:36](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4176s)** Happy to... Yeah.

**[1:09:38](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4178s)** Is it challenging to handle sort of safety on the edge models? 'Cause you don't have the ability-- you don't have like a hosted server where you can do all of this checking.

**[1:09:46](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4186s)** You just have to shovel all of this into training.

**[1:09:48](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4188s)** Yeah.

**[1:09:49](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4189s)** You've got to restrict things to a-

**[1:09:50](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4190s)** Okay

**[1:09:50](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4190s)** ... certain device.

**[1:09:51](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4191s)** Yeah. Like great question. So question was about safety on edge models. So firstly, the Gemma team spend an awful lot of time on this, and I would defer you to them for all the questions on safety for the models that were published last week.

**[1:10:04](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4204s)** But, um, they do... Like it's really top of mind. Like I, I... Like they spend an awful lot of time on safety for those models. Um, additionally, for like for system GenAI within AICore, for example, right?

**[1:10:18](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4218s)** What actually ships there, and you'll probably hear more of this from other people, is within system GenAI, when that actually ships as part of the OS, not as a raw model that we published last week.

**[1:10:27](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4227s)** The system vendor will typically have some sort of input and output safety checker on the model, right? Uh, as a kind of aftermarket addition because th- there's particular things for their product they, they want and they don't want, right?

**[1:10:39](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4239s)** Um, so that's another layer. For smaller models then, for like really tiny models, the... Like safety there is really important, but generally the way, like at least for us, the way we've deployed tiny models is to within a very narrow kind of API or task.

**[1:10:56](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4256s)** Like you can imagine with Eloquent, like the app you saw, that kind of the risk profile there, like technically that's more like of a regenerative app than a generative app, if you know what I mean.

**[1:11:06](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4266s)** It's not going to fully make things up on the fly. So, uh, we tr- Like, yeah. So there's a, um, you know, you can kind of look at the scope of what the model is trying to do and the API surface and the functional surface.

**[1:11:18](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4278s)** And typically tiny models have, to make a tiny model work, it generally has narrower functional scope, which allows for a more kind of like... You still need to do safety, but it's a narrower problem you need to solve when you're kind of looking at it, right?

**[1:11:31](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4291s)** Uh, is what I would say. Yeah.

**[1:11:34](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4294s)** Um, is there a way, like, um, place where I can look for how to deploy small, like little bit bigger Gemma models on like 5090? Because I have a 5090.

**[1:11:44](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4304s)** Want to deploy it on that and then try it out. Is there where I can look it up?

**[1:11:49](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4309s)** Ooh. So the... Okay. The... Hmm. So on 5090. [laughs] So I believe, I'm not sure if we've... Like I... So I know we don't have specific documentation for that, but our tool flow does support, uh, NVIDIA GPUs.

**[1:12:08](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4328s)** Mm-hmm.

**[1:12:08](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4328s)** NVIDIA is also, uh, like a Gemma partner, right? They, um, they have supported some of the Gemma launches in the past. So it may be, it may be if you look on NVIDIA's own webpage, you may see some of that through their TensorRT-LLM.

**[1:12:21](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4341s)** Um, I know they've supported some of the Gemma launches in the past. But we don't... Like I can't point you to specific documentation as a fast answer. But they're the two places I would check.

**[1:12:31](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4351s)** Okay.

**[1:12:32](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4352s)** Yeah. Okay. Yeah.

**[1:12:32](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4352s)** Yeah. Sorry.

**[1:12:32](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4352s)** Yeah, that's all right.

**[1:12:33](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4353s)** So the examples that you showed for like the agent skills there, obviously like, uh, one skill execution, like based on the intent. You run the, you run the skill that's appropriate-

**[1:12:42](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4362s)** Yeah

**[1:12:42](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4362s)** ... where that's a single skill, the-

**[1:12:44](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4364s)** Yeah

**[1:12:45](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4365s)** Sort of like change the architecture for like multi-skill execution. Or is that difficult with smaller models?

**[1:12:52](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4372s)** It's a question of ... So we do actually support multi-skill execution, right? Um, it's something ... So within the app, if you download the app, you can actually define, um, you can define, um, the skills you want loaded, right?

**[1:13:08](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4388s)** And you can just toggle them on or, on or off, right? Um, and then you can easily say, like if you're very, very specific in your prompt, which is like, wow, um, like, uh, if you're very specific in your prompt, which is like, you know, look up this topic in Wikipedia, summarize the three bullets, and then the

**[1:13:26](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4406s)** play as- display as flashcards. If you're really, really specific, that's going to work, right? Um,

**[1:13:32](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4412s)** frankly, like we've only had this model a couple of weeks. So we're still putting miles on the clock, uh, and seeing what are the boundaries of how, like, how much can we do skill stacking and skill chaining, right?

**[1:13:44](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4424s)** Uh, so we're ... Yeah, we're literally still in the mode of putting miles on the clock there. So most of the examples we were publishing were single skill. But even in the, even in the diarization app, right?

**[1:13:54](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4434s)** If you recall there, um, like Alice, the person doing that, she asked for, um, she asked to, oh, summarize my mood or what time am I meeting up with Amy?

**[1:14:05](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4445s)** And then, oh, Wikipedia is going to come up. Ask for blah, blah, blah. So like within ... In that example, she was able to kind of show within a single conversation individual turns using individual skills.

**[1:14:17](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4457s)** Um, uh, yeah. But s- like skill stacking within an individual prompt, I believe we've seen that work where you're pretty explicit, but also we're still ... Like frankly, we're still learning, right?

**[1:14:27](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4467s)** The boundaries of, you know, like this, uh ... Yeah, we're still learning the boundaries of what's possible with these classes of models.

**[1:14:34](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4474s)** Sorry, a follow-on question.

**[1:14:36](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4476s)** Yeah.

**[1:14:36](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4476s)** So, um, so it's like the decision to identify which skills are important for the prompt. And given that it's a small model, do you pro- do you like do instruction tuning from a larger model to build that intention?

**[1:14:47](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4487s)** Nope.

**[1:14:48](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4488s)** Or is it-

**[1:14:48](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4488s)** Nope

**[1:14:48](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4488s)** ... really good at-

**[1:14:49](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4489s)** This is, um ... Like the model was ... Wow. The model was trained to be really good at agentic workflows and really good at function calling, right? It wasn't trained ...

**[1:14:59](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4499s)** Like, nothing in the Gemma model was trained specifically for our skill pattern, right? Uh, that just kind of came afterwards. Like, when we got the model and we started playing with it, it was like, "Wow, this works."

**[1:15:08](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4508s)** And then, "Oh, can we do this," right? So it was more that kind of workflow. Uh, so there's no specific training for our skill structure, right? But they ...

**[1:15:17](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4517s)** You know, the team spent lots of time doing general purpose thinking and function calling, right? Um, like the GDM team did lots of great work there to give us some ...

**[1:15:26](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4526s)** A general purpose model is really strong. But there's nothing special for our app.

**[1:15:30](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4530s)** Okay.

**[1:15:30](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4530s)** Right? So if you had a, if you had a slightly different take on skills, and maybe there's a better skill architecture than the one we've shown you today, right?

**[1:15:37](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4537s)** It's entirely possible. Um, yeah, you, you could expect to be pretty successful, right? There's no, there's no like hidden secret sauce in what we've shown.

**[1:15:46](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4546s)** Thank you.

**[1:15:46](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4546s)** Yeah. Uh, I'll take class ... Um, sorry. I think you're maybe next.

**[1:15:51](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4551s)** Yeah, so-

**[1:15:51](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4551s)** Yeah.

**[1:15:51](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4551s)** I'm building like an agentic app.

**[1:15:53](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4553s)** Yeah.

**[1:15:53](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4553s)** I've been using all the kind of model providers, and I tried to switch to the Gemma models.

**[1:15:58](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4558s)** Mm-hmm.

**[1:15:58](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4558s)** I've got a few challenges. The first big challenge is context window. How ... You know, particularly once you start doing the agentic loop-

**[1:16:05](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4565s)** Mm-hmm

**[1:16:05](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4565s)** ... the, you know, the context-

**[1:16:06](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4566s)** Yeah

**[1:16:07](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4567s)** ... um, go up to like 100K quite easily.

**[1:16:09](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4569s)** Yeah.

**[1:16:09](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4569s)** Can you talk a little about context window on, on the, on, on the-

**[1:16:12](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4572s)** Yeah

**[1:16:12](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4572s)** ... E2B particularly, before-

**[1:16:13](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4573s)** Ooh, E2B.

**[1:16:15](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4575s)** Yeah.

**[1:16:15](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4575s)** Okay. Um, yeah. I would, I would defer you to the Gemma team for official guidance. Like the, the medium-sized models have a context window of 128K. And the smaller models I would actually need to double-check, right?

**[1:16:30](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4590s)** I think you said 32K.

**[1:16:31](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4591s)** 32K. Yeah. That's why I was wondering if it was 32K. So like our implementation, like in Gallery, we default to like 8K or 12K or something just for performance reasons, right?

**[1:16:41](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4601s)** But the models do support up to ... Like E2B and 4B support up to then 32K, and the other models support up to 128K.

**[1:16:48](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4608s)** With 32K, you use a lot of memory, right? Is that right?

**[1:16:54](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4614s)** Um, wow, I wonder if we have stats for that in the model card. It's ... For the E2B and the E4B model, the, the memory footprint for a larger context is, um ...

**[1:17:05](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4625s)** It's, it's not as bad as you think, right? [laughs] Uh, there's actually ... Put a lot of optimize it. Like the team optimized that metric for those models because it was targeted for edge use cases.

**[1:17:16](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4636s)** So the amount of kind of KV cache that's required for each input token, that was something that was optimized. So the models behave pretty well on that front. I don't have, I don't have a number off the top of my head of like bytes per input token, um, uh, to give you, but it's, it's, it's, uh, it's

**[1:17:32](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4652s)** good for its model class is what I would say. Yeah.

**[1:17:34](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4654s)** Okay. And now the second question. Do you have the iOS version of the, um, Edge, uh-

**[1:17:40](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4660s)** Yeah. The, uh, AI Edge Gallery works on both iOS and Android.

**[1:17:43](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4663s)** But in terms of being open source. Because I think the Edge, Edge version for-

**[1:17:47](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4667s)** Ooh. On, on macOS. Uh, that's a good point. I will put that, uh, in the coming soon bucket, right? Uh, it's certainly one of the items on our to-do list.

**[1:17:58](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4678s)** Because we published ... Yeah, the iOS app we only published for the first time in January. Um, whereas the Android app has been available since last summer, right? Uh, but we do ...

**[1:18:09](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4689s)** Like our intention is to have, um, a what you see is what you get, uh, experience for developers, right? So you can use the app, have fun, experiment with the models, and then also get the source code and see how it's built, et cetera, right?

**[1:18:23](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4703s)** Um, so yeah, that's cer- certainly our intention.

**[1:18:28](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4708s)** Yeah.

**[1:18:28](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4708s)** But is there a trade-

**[1:18:29](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4709s)** Probably last question because we're at-

**[1:18:30](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4710s)** Is, is there a trade-off-

**[1:18:31](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4711s)** Yeah

**[1:18:31](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4711s)** ... between, uh, like fine-tuning individual models for a specific task and then like actual amount of memory on device they consume? So it's like, you know, you've got your quantized model will be like 3.6 gigabytes or something.

**[1:18:44](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4724s)** Yeah.

**[1:18:44](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4724s)** Does that not like add up over time when you're like chaining the models?

**[1:18:49](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4729s)** Ooh. So to clarif- so for which, for which model is your question? The- I've just downloaded whatever the E2B- The E2B model. Yeah ... so if you've got multiple models fine-tuned- Ah, okay ...

**[1:19:03](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4743s)** presumably So f- yeah. So for, for E2B, we would kind of recommend customization via skills or via prompting, not via fine-tuning, right? Um, for the smaller ... So for the small models that are published, we recommend customization through skills and prompting, right?

**[1:19:19](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4759s)** Um, for tiny models, um, we would recommend, uh, we would recommend customization through fine-tuning. If you were deploying a smaller model, right, I don't ... Like, on, on ...

**[1:19:32](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4772s)** The other path that is available to you for the medium, for the small models is LoRA fine-tuning, right? So I know Apple supports that in their foundation model framework.

**[1:19:40](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4780s)** Uh, you can check with the AICore speaker if that's on their roadmap, right? There's an AICore speaker who has an AMA, uh, coming up. You can check with him about their roadmap for this.

**[1:19:50](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4790s)** But certainly if you were deploying that on an embedded system, right, like, uh, if somebody asked me about deploying the 2B on an, uh, on a robotics platform, I would be like, "Absolutely, you should fine-tune LoRAs for each of your things, uh, for each of your tasks."

**[1:20:03](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4803s)** And then, like, our runtime supports loading the model and, like, hot swapping LoRAs, so you don't even need to kind of load and unload the model to load and unload, uh, LoRA adapters, uh, that is built for that particular use case for, like, robotics or IoT platforms.

**[1:20:17](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4817s)** Um, and that's ... And those LoRAs then are, like, maybe

**[1:20:22](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4822s)** ... Yeah, it depends on the rank you choose, but they're much smaller. It's like,

**[1:20:27](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4827s)** you know, maybe 16 to 100 megabytes depend- or actually even smaller, like eight to 100 megabytes, in that kind of range depending on the, the rank you use. Yeah.

**[1:20:36](https://www.youtube.com/watch?v=BKWpYIWvAo4&t=4836s)** Thanks so much. Yeah. Cool. All right. That's a wrap. I'm gonna let everybody get lunch. Yeah. Thank you. [clapping] [outro music]
