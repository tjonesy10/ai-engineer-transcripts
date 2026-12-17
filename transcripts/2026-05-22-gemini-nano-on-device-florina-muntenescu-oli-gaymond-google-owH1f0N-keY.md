---
title: "Gemini Nano on device — Florina Muntenescu & Oli Gaymond, Google DeepMind"
video_id: "owH1f0N-keY"
url: "https://www.youtube.com/watch?v=owH1f0N-keY"
upload_date: "2026-05-22"
date_precision: "exact"
duration: "19:38"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3910
---

# Gemini Nano on device — Florina Muntenescu & Oli Gaymond, Google DeepMind

[Watch on YouTube](https://www.youtube.com/watch?v=owH1f0N-keY) · uploaded 2026-05-22 · 19:38 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/owH1f0N-keY-gemini-nano-on-device))

## Transcript

**[00:00](https://www.youtube.com/watch?v=owH1f0N-keY&t=0s)** [upbeat music] Cool.

**[00:15](https://www.youtube.com/watch?v=owH1f0N-keY&t=15s)** Awesome.

**[00:16](https://www.youtube.com/watch?v=owH1f0N-keY&t=16s)** Um, hi, everyone. Um, I'm Florina Muntenescu. I'm a developer relations engineer working on lots of things AI, both intelligent experience, is what we're gonna talk about today, and also developer productivity.

**[00:28](https://www.youtube.com/watch?v=owH1f0N-keY&t=28s)** So if you wanna talk about that, find me at the booth later on.

**[00:33](https://www.youtube.com/watch?v=owH1f0N-keY&t=33s)** Uh, I'm Oli, uh, PM for Android AI. Uh, our work spans a bit of everything. I've been working on this since before we called AI and back when we were calling it just ML.

**[00:42](https://www.youtube.com/watch?v=owH1f0N-keY&t=42s)** Um, so we do a bit of everything from helping build features, uh, things that run directly in the OS with applied AI, so things like background tasks that optimize the screen brightness and system memory and everything, through to developer tools and infrastructure to make it easier, people who are building, uh, features on Android, uh, and right down

**[00:59](https://www.youtube.com/watch?v=owH1f0N-keY&t=59s)** to the lowest levels of hardware acceleration and OS optimization with many of our silicon partners. So we do a bit of everything, so happy to talk about any of that as well.

**[01:06](https://www.youtube.com/watch?v=owH1f0N-keY&t=66s)** Uh, we want to make this a conversation where you're asking the questions, and then we're trying to answer as many as possible of them. Um, but I'm not sure, like, how familiar you all are with, like, what's available on, uh, on Android about how to build intelligent experiences.

**[01:25](https://www.youtube.com/watch?v=owH1f0N-keY&t=85s)** How... Would you raise your hand if you already know how to build intelligent experiences on Android with, like, on-device, hybrid, or cloud? Okay. We're gonna do a short, like, TLDR, and then hopefully from there you might also get some ideas of, like, what kind of questions you, you want to ask.

**[01:45](https://www.youtube.com/watch?v=owH1f0N-keY&t=105s)** Uh, okay. So if you wanna build intelligent experiences on Android, you can use, uh, on-device, uh, models. You can use hybrid, so use on-device when on-device is available. But otherwise, do the inference on the cloud or just do cloud inference fully.

**[02:01](https://www.youtube.com/watch?v=owH1f0N-keY&t=121s)** Um, so when it comes to building on-device, um, uh, experiences, it means that the prompts are processed, uh, directly on the device with no data being sent to the server.

**[02:13](https://www.youtube.com/watch?v=owH1f0N-keY&t=133s)** Uh, this is great because of multiple reasons. It means that you're able to, uh, take advantage of local processing, uh, so sensitive data, like, I don't know, banking information doesn't have to leave the device.

**[02:24](https://www.youtube.com/watch?v=owH1f0N-keY&t=144s)** You have the ability to do offline work, and of course it means that there's no additional cost for all of the inference.

**[02:33](https://www.youtube.com/watch?v=owH1f0N-keY&t=153s)** Uh, so use cases like, you know, sensitive data, like, or personalization or anything that requires, like, maybe a shorter context window, like translations and so on, are things that you can do on-device.

**[02:46](https://www.youtube.com/watch?v=owH1f0N-keY&t=166s)** So there are two main ways you can do this in Android. You can use the ML Kit's, uh, GenAI APIs where you get access to Gemini Nano, which is our on-device model.

**[02:57](https://www.youtube.com/watch?v=owH1f0N-keY&t=177s)** Or if you need something that's much more customizable, your own models, your own custom models, then you can use LiteRT LLM. There's another talk after this talking about LiteRT LLM, so we're just gonna talk about the ML Kit's GenAI APIs.

**[03:11](https://www.youtube.com/watch?v=owH1f0N-keY&t=191s)** So we said that these are the ones that give you access to Gemini Nano. So this is our most efficient models, model for on-device tasks, and it's using the same architecture as Gemma 4 that you probably have heard about that was launched, I think, last week.

**[03:26](https://www.youtube.com/watch?v=owH1f0N-keY&t=206s)** But Gemini Nano is optimized for Android devices. So the way, um, uh, Gemini Nano comes on your device is through the AICore system service. So with this it means that you only have one model on the device, and then all of the apps are using that same model through this AICore system.

**[03:45](https://www.youtube.com/watch?v=owH1f0N-keY&t=225s)** Because it's, uh, Gemini, uh, Nano, it means that we're optimizing for, uh, the hardware, so you get like, what is it? Uh, lower latency and, um, uh, faster execution for AI tasks.

**[03:59](https://www.youtube.com/watch?v=owH1f0N-keY&t=239s)** Yeah. So you can think about this as, you know, imagine you're using a cloud service, right? And everything is kind of provided for you. You don't have to worry about setting up the LLMs, running them on devices, getting your TP inference, et cetera.

**[04:11](https://www.youtube.com/watch?v=owH1f0N-keY&t=251s)** Um, you just focus on your feature, your prompt, and then the service provides everything. We're doing the same thing for on-device, right? So we get the models to the device.

**[04:19](https://www.youtube.com/watch?v=owH1f0N-keY&t=259s)** We make sure they're optimized, take advantage of the specific hardware that's available on each device at runtime, um, and sort of basically package that all up for you so you don't have to worry about any of that stuff.

**[04:29](https://www.youtube.com/watch?v=owH1f0N-keY&t=269s)** Um, and it's also, it has privacy and, uh, safety considerations. So this means that, you know, your requests are not gonna be, I don't know, mixed up with all of the other apps' requests.

**[04:39](https://www.youtube.com/watch?v=owH1f0N-keY&t=279s)** They run in isolation, and then the input and the output data is not, uh, stored on device at all, so it's all as private and secure as possible.

**[04:49](https://www.youtube.com/watch?v=owH1f0N-keY&t=289s)** Okay. So how do you access these, uh, the Gemini Nano? So you do this using the ML Kit GenAI APIs. So actually, the, the GenAI ML Kit APIs are part of the bigger ML Kit APIs where you also get access to, uh, APIs and models for, like, vision and natural language.

**[05:07](https://www.youtube.com/watch?v=owH1f0N-keY&t=307s)** Uh, for GenAI specifically, we actually have a bunch of APIs specialized on specific tasks like summarization, proofreading, rewrite, and so on. But the most powerful of them is actually the prompt API.

**[05:22](https://www.youtube.com/watch?v=owH1f0N-keY&t=322s)** Um, this means that you're able to send natural language, uh, request to Gemini Nano. For now, it supports text and image as input and text only as output.

**[05:33](https://www.youtube.com/watch?v=owH1f0N-keY&t=333s)** So with the prompt API, it means that you can easily use it for, like, stuff like image understanding, uh, content assistance, content analysis, entity extraction. So I would pretty much say whatever use case you wanna do, prompt API is gonna be able to help you.

**[05:50](https://www.youtube.com/watch?v=owH1f0N-keY&t=350s)** Okay. What, um, the Gemini Nano models are only available on, like, Pixel 9, Pixel 10, kinda like that generation of devices, not just on Pixel devices, but also on other OEMs.

**[06:02](https://www.youtube.com/watch?v=owH1f0N-keY&t=362s)** So what do you do if you wanna get access or be able to use AI on other devices? Well, you can do this by using, um, cloud when the local model is not available for that device, so that increases the reach of, uh, your feature.

**[06:17](https://www.youtube.com/watch?v=owH1f0N-keY&t=377s)** So to do this, you would use the Firebase AI Logic. Uh, we've launched the hybrid inference a couple of weeks ago. Um, so this means that you're able to decide, like if, uh, we have, uh, Gemini Nano available on device, then you can run that inference on device.

**[06:34](https://www.youtube.com/watch?v=owH1f0N-keY&t=394s)** Otherwise, it can run on the cloud. And especially now, I think, with, uh, um, Gemma 4, when the next generation of Gemini Nano will be available, and I think we can already use it w- using the AICore, uh, preview, uh, it means that you're able to have the-- a similar experience using on device with Gemma-- Gemini

**[06:53](https://www.youtube.com/watch?v=owH1f0N-keY&t=413s)** Nano 4, and then also in the cloud with, like, the Gemini Flash, uh, models. But if you want access to even more powerful models like the, uh, the Pro, Flash, Flash-Lite, and you want to run all of this in the cloud, you can also do this using the Firebase AI Logic.

**[07:12](https://www.youtube.com/watch?v=owH1f0N-keY&t=432s)** So this gives you access to both Gemini API and Vertex AI and Gem- uh, Gemini Developer API, um, as providers.

**[07:19](https://www.youtube.com/watch?v=owH1f0N-keY&t=439s)** Wow.

**[07:20](https://www.youtube.com/watch?v=owH1f0N-keY&t=440s)** Okay.

**[07:20](https://www.youtube.com/watch?v=owH1f0N-keY&t=440s)** That was a whirlwind.

**[07:21](https://www.youtube.com/watch?v=owH1f0N-keY&t=441s)** Yeah, sorry. [laughs]

**[07:23](https://www.youtube.com/watch?v=owH1f0N-keY&t=443s)** Um, I think this is amazing. Um, we just wanted to kinda set the scene because with Android, we're really trying to make sure there is a comprehensive offering, right?

**[07:30](https://www.youtube.com/watch?v=owH1f0N-keY&t=450s)** So everything that you need, whether it's running things locally on device for low latency responses, for private inference, whether it's going to the cloud for our most powerful models, whether it's something in between, we're building out a solution for you that-

**[07:44](https://www.youtube.com/watch?v=owH1f0N-keY&t=464s)** Mm-hmm

**[07:44](https://www.youtube.com/watch?v=owH1f0N-keY&t=464s)** ... covers each of those points, and we're trying to make those APIs as consistent as possible so that it's easy for you to blend what is needed. Um, so we wanted to kinda give you a, a high-level view of everything.

**[07:54](https://www.youtube.com/watch?v=owH1f0N-keY&t=474s)** Um, but we're also happy to go super deep on any of these things. We're happy to talk about use cases. We're happy to talk about what we're seeing in the industry, what we think is interesting, where we're going.

**[08:03](https://www.youtube.com/watch?v=owH1f0N-keY&t=483s)** Um, but we really just wanted to set the scene a little bit-

**[08:05](https://www.youtube.com/watch?v=owH1f0N-keY&t=485s)** Mm-hmm

**[08:05](https://www.youtube.com/watch?v=owH1f0N-keY&t=485s)** ... with some of the different things we've got available today. Florina, anything?

**[08:10](https://www.youtube.com/watch?v=owH1f0N-keY&t=490s)** Yeah.

**[08:10](https://www.youtube.com/watch?v=owH1f0N-keY&t=490s)** Oh, okay.

**[08:11](https://www.youtube.com/watch?v=owH1f0N-keY&t=491s)** That's all I said. So I think actually now we're handing it over to all of you. Okay, go for it.

**[08:16](https://www.youtube.com/watch?v=owH1f0N-keY&t=496s)** Um, my main question is like, have you checked amount of RAM usage or, like, the battery concerns that we might have-

**[08:24](https://www.youtube.com/watch?v=owH1f0N-keY&t=504s)** Mm-hmm

**[08:25](https://www.youtube.com/watch?v=owH1f0N-keY&t=505s)** ... if we start running Gemini Nano models or, uh, LiteRT, uh, models?

**[08:28](https://www.youtube.com/watch?v=owH1f0N-keY&t=508s)** Yeah. A-absolutely. So as Florina mentioned, these models today, we've shrunk them down as much as we could whilst trying to-

**[08:35](https://www.youtube.com/watch?v=owH1f0N-keY&t=515s)** Yeah

**[08:35](https://www.youtube.com/watch?v=owH1f0N-keY&t=515s)** ... maintain all that capability. But that does mean they need flagship capabilities, right, right now. Um, for battery concerns, that's one of the reasons why we've produced AICore, which is to basically optimize everything as much as we can so that you can know that you can rely on that and say, "If it's available, I'm gonna be able

**[08:51](https://www.youtube.com/watch?v=owH1f0N-keY&t=531s)** to use it, and I'm gonna get the best performance out of it." Um, yes, there is battery impact. If you are running this nonstop, you are gonna run down the battery fairly quickly.

**[09:00](https://www.youtube.com/watch?v=owH1f0N-keY&t=540s)** Um, but what we're finding is that the kinds of use cases where people are using it today are things like, um, you know, a user's coming and asking a question, and they're responding or they're manipulating some data, and it's happening at that point in the flow.

**[09:13](https://www.youtube.com/watch?v=owH1f0N-keY&t=553s)** Users maybe use it 10, 20 times a day. That sort of usage is really not, you know, concerning for battery life.

**[09:19](https://www.youtube.com/watch?v=owH1f0N-keY&t=559s)** Mm-hmm.

**[09:19](https://www.youtube.com/watch?v=owH1f0N-keY&t=559s)** Where we're seeing more batch use cases, so I have a bunch of stuff that I want to process, oftentimes that's not necessarily latency sensitive, so people are using that in the background, perhaps when it's running on charge overnight, and they can basically run that continuously until they've completed all their tasks.

**[09:35](https://www.youtube.com/watch?v=owH1f0N-keY&t=575s)** Mm-hmm.

**[09:35](https://www.youtube.com/watch?v=owH1f0N-keY&t=575s)** Um, but this is one of the reasons why we're trying to build into the platform so that we can sort of do all those optimizations for you, so you don't need to worry about it.

**[09:41](https://www.youtube.com/watch?v=owH1f0N-keY&t=581s)** If, however, you have very specific needs and you want to go with custom models, we have a bunch of tools for profiling, for trying to determine what the impact is gonna be for you.

**[09:50](https://www.youtube.com/watch?v=owH1f0N-keY&t=590s)** But of course, it does need you to do some of that work if you're gonna go custom.

**[09:54](https://www.youtube.com/watch?v=owH1f0N-keY&t=594s)** Mm-hmm. Cool.

**[09:55](https://www.youtube.com/watch?v=owH1f0N-keY&t=595s)** Sorry, can I just give you this hand mic? Is there anywhere that-

**[10:01](https://www.youtube.com/watch?v=owH1f0N-keY&t=601s)** Do you want it? Question. And we can just pass that around if you've got a question. Thank you very much.

**[10:05](https://www.youtube.com/watch?v=owH1f0N-keY&t=605s)** Um, yeah, quick question regarding-- and two, actually two questions. First one, quick one. Uh, so in the, in the case of using ML Kit-

**[10:13](https://www.youtube.com/watch?v=owH1f0N-keY&t=613s)** Mm-hmm

**[10:13](https://www.youtube.com/watch?v=owH1f0N-keY&t=613s)** ... which will be, I would say, the most optimized one, uh, offering, uh, it means, uh, does that mean that we are using, um, an, a model that is shared cross apps-

**[10:23](https://www.youtube.com/watch?v=owH1f0N-keY&t=623s)** Mm-hmm

**[10:23](https://www.youtube.com/watch?v=owH1f0N-keY&t=623s)** ... on device?

**[10:24](https://www.youtube.com/watch?v=owH1f0N-keY&t=624s)** Yeah.

**[10:24](https://www.youtube.com/watch?v=owH1f0N-keY&t=624s)** Yeah.

**[10:25](https://www.youtube.com/watch?v=owH1f0N-keY&t=625s)** Okay. If yes, then, um, is, um, how are we sure is it managing the scale? Imagine, like, a user have 100 app that actually all, in two years' time, they will all using that, uh, same model.

**[10:39](https://www.youtube.com/watch?v=owH1f0N-keY&t=639s)** Uh, how are you handling that to get, I would say, uh, latency as good as possible?

**[10:43](https://www.youtube.com/watch?v=owH1f0N-keY&t=643s)** Yeah. So, so that's exactly one of the reasons why we're doing this at a system level, right? If you imagine these models, we're talking about the smallest ones are, like, one gigabyte to be useful.

**[10:53](https://www.youtube.com/watch?v=owH1f0N-keY&t=653s)** The ones we're shipping are actually closer to three, four gigabytes in total. Um, it's not really very easy to ship that as an app developer yourself. It really requires you to have an absolutely killer feature to justify that to an end user.

**[11:06](https://www.youtube.com/watch?v=owH1f0N-keY&t=666s)** Mm-hmm.

**[11:06](https://www.youtube.com/watch?v=owH1f0N-keY&t=666s)** If we put this in the system, we do that once, and everyone can share and benefit from it, well, that shares that cost, right? So that's one of the reasons why we're doing this.

**[11:13](https://www.youtube.com/watch?v=owH1f0N-keY&t=673s)** So we have no concerns about hundreds of apps using this because we've centralized that cost. In terms of lots and lots of apps using this to generate features, what we tend to find is that, yes, it does have a battery impact.

**[11:25](https://www.youtube.com/watch?v=owH1f0N-keY&t=685s)** But by centralizing that, by queuing things, by making sure that there is some overall system management, we can inform the user of like, "By the way, this app is using quite a lot of quota to do this.

**[11:36](https://www.youtube.com/watch?v=owH1f0N-keY&t=696s)** Do you want to do that?" Right? We don't ask that, but as in we're attributing it to the battery impact. And we've seen this time and time again with things like GPS or Wi-Fi.

**[11:44](https://www.youtube.com/watch?v=owH1f0N-keY&t=704s)** Mm-hmm.

**[11:45](https://www.youtube.com/watch?v=owH1f0N-keY&t=705s)** If the user feels they're getting value out of the app, they're very happy to use that. They're happy to spend their battery on the features they love. If, however, the app is doing something that doesn't provide a lot of value to the user, they might not want to use that, right?

**[11:56](https://www.youtube.com/watch?v=owH1f0N-keY&t=716s)** So we think it's really important to just make these capabilities available, make it easy for you to use them sensibly.

**[12:02](https://www.youtube.com/watch?v=owH1f0N-keY&t=722s)** Mm-hmm.

**[12:02](https://www.youtube.com/watch?v=owH1f0N-keY&t=722s)** And then developers will build amazing features, and users will choose what they want to spend their battery on.

**[12:07](https://www.youtube.com/watch?v=owH1f0N-keY&t=727s)** But from a developer perspective, you don't need to worry about that. You just do your inference, and then that's it. And then the AICore does all of the-

**[12:16](https://www.youtube.com/watch?v=owH1f0N-keY&t=736s)** Correct

**[12:16](https://www.youtube.com/watch?v=owH1f0N-keY&t=736s)** ... the handling.

**[12:16](https://www.youtube.com/watch?v=owH1f0N-keY&t=736s)** We handle the scheduling. We handle making sure that-

**[12:18](https://www.youtube.com/watch?v=owH1f0N-keY&t=738s)** Mm-hmm

**[12:18](https://www.youtube.com/watch?v=owH1f0N-keY&t=738s)** ... you know, things are getting queued up appropriately and stuff, so you don't need to worry about that.

**[12:22](https://www.youtube.com/watch?v=owH1f0N-keY&t=742s)** The only the probably thing to think about is if there are other apps using that model, they're probably e-ep-- the our prompt will get in the queue, basically

**[12:30](https://www.youtube.com/watch?v=owH1f0N-keY&t=750s)** So if you're trying to obviously access it from the background, then yes, you'll be queued. If you're in the foreground, of course, you're gonna have top priority. Um, so whichever app is currently being used actively by the user is obviously going to be prioritized by the system.

**[12:41](https://www.youtube.com/watch?v=owH1f0N-keY&t=761s)** Okay. Had a question in the back.

**[12:43](https://www.youtube.com/watch?v=owH1f0N-keY&t=763s)** Yeah, I have... Maybe you can hear from me. I have a couple of questions. I have Android 12 on my phone, which is not a Pixel, right?

**[12:52](https://www.youtube.com/watch?v=owH1f0N-keY&t=772s)** Mm-hmm.

**[12:52](https://www.youtube.com/watch?v=owH1f0N-keY&t=772s)** It's Asus, but doesn't matter. And I have used, um, in this-

**[12:56](https://www.youtube.com/watch?v=owH1f0N-keY&t=776s)** A bit closer

**[12:57](https://www.youtube.com/watch?v=owH1f0N-keY&t=777s)** ... Assistant. Can you hear me better now?

**[12:58](https://www.youtube.com/watch?v=owH1f0N-keY&t=778s)** Yeah. Great.

**[12:59](https://www.youtube.com/watch?v=owH1f0N-keY&t=779s)** So I have a couple of questions. Uh, the first one is, um,

**[13:04](https://www.youtube.com/watch?v=owH1f0N-keY&t=784s)** when I'm asking Google for to do... solve something for me, is it doing locally on my mobile or is it doing remotely?

**[13:11](https://www.youtube.com/watch?v=owH1f0N-keY&t=791s)** When you are-- When you say when I'm asking Google, uh, do you mean like the Gemini app or-

**[13:16](https://www.youtube.com/watch?v=owH1f0N-keY&t=796s)** Yeah. Whatever, whatever I have on my Android by default. I did not install anything. It is there. I just say, "Hey, Google-"

**[13:21](https://www.youtube.com/watch?v=owH1f0N-keY&t=801s)** Mm-hmm.

**[13:21](https://www.youtube.com/watch?v=owH1f0N-keY&t=801s)** "... what's the temperature outside?" And it will give me an answer. Is it running this locally or is it running remotely?

**[13:27](https://www.youtube.com/watch?v=owH1f0N-keY&t=807s)** So that would be the Gemini app or like the search app that has integration with the Gemini APIs. To be honest, I'm not sure. My expectation would be that it's, uh, running this, uh, remote.

**[13:40](https://www.youtube.com/watch?v=owH1f0N-keY&t=820s)** Right. So then my next question makes a lot more sense. How can I then ins-install the things that you have presented here?

**[13:46](https://www.youtube.com/watch?v=owH1f0N-keY&t=826s)** Mm-hmm.

**[13:46](https://www.youtube.com/watch?v=owH1f0N-keY&t=826s)** And, and second part to this, is it possible to write skills to-

**[13:51](https://www.youtube.com/watch?v=owH1f0N-keY&t=831s)** Mm-hmm

**[13:51](https://www.youtube.com/watch?v=owH1f0N-keY&t=831s)** ... for it locally to improve the kind of answers that it gives me if I notice that it is giving me consistently the wrong answers for whatever reason?

**[13:59](https://www.youtube.com/watch?v=owH1f0N-keY&t=839s)** Mm-hmm.

**[13:59](https://www.youtube.com/watch?v=owH1f0N-keY&t=839s)** Possible to do that?

**[14:00](https://www.youtube.com/watch?v=owH1f0N-keY&t=840s)** So what you're talking about is like two different, uh, s- uh, user journeys 'cause if you're building your own app, you wouldn't interact with the Gemini app. That's a completely different app.

**[14:10](https://www.youtube.com/watch?v=owH1f0N-keY&t=850s)** But rather you would interact with the model itself.

**[14:13](https://www.youtube.com/watch?v=owH1f0N-keY&t=853s)** Yes.

**[14:13](https://www.youtube.com/watch?v=owH1f0N-keY&t=853s)** Therefore, if you're using an on-device model, you don't need to care about the, the cloud. All of that inference will be on device.

**[14:20](https://www.youtube.com/watch?v=owH1f0N-keY&t=860s)** Yes. So I'm, I'm asking precisely about that. If I installed what you showed here-

**[14:24](https://www.youtube.com/watch?v=owH1f0N-keY&t=864s)** Yeah

**[14:24](https://www.youtube.com/watch?v=owH1f0N-keY&t=864s)** ... locally, assuming it is possible-

**[14:26](https://www.youtube.com/watch?v=owH1f0N-keY&t=866s)** Yes. Yeah. Yeah

**[14:26](https://www.youtube.com/watch?v=owH1f0N-keY&t=866s)** ... can I then write, uh, write skills to improve the kind of responses it gives me?

**[14:30](https://www.youtube.com/watch?v=owH1f0N-keY&t=870s)** I don't think you would write the skills. Um-

**[14:34](https://www.youtube.com/watch?v=owH1f0N-keY&t=874s)** No. So I mean, it, it depends on the kind of experience you're trying to build, right? But if you think about a skill, it's just something that you're sticking into the prompt-

**[14:41](https://www.youtube.com/watch?v=owH1f0N-keY&t=881s)** Yes

**[14:41](https://www.youtube.com/watch?v=owH1f0N-keY&t=881s)** ... alongside the rest of your query.

**[14:43](https://www.youtube.com/watch?v=owH1f0N-keY&t=883s)** Yes.

**[14:43](https://www.youtube.com/watch?v=owH1f0N-keY&t=883s)** So the tools we're providing here are more sort of low level and designed for you to be able to build back on top of that, right? So if, for example, you went and installed something like Pocket Claw or OpenClaw on the phone itself-

**[14:56](https://www.youtube.com/watch?v=owH1f0N-keY&t=896s)** I see

**[14:56](https://www.youtube.com/watch?v=owH1f0N-keY&t=896s)** ... that would then basically take those skills, compose them into a prompt, which it would run through this API.

**[15:01](https://www.youtube.com/watch?v=owH1f0N-keY&t=901s)** Great.

**[15:01](https://www.youtube.com/watch?v=owH1f0N-keY&t=901s)** Um, so what we're focusing on here is building the lower layers to enable you or others to build those things on top.

**[15:08](https://www.youtube.com/watch?v=owH1f0N-keY&t=908s)** Thank you.

**[15:10](https://www.youtube.com/watch?v=owH1f0N-keY&t=910s)** I guess the battery is dying.

**[15:11](https://www.youtube.com/watch?v=owH1f0N-keY&t=911s)** Time.

**[15:13](https://www.youtube.com/watch?v=owH1f0N-keY&t=913s)** Sorry.

**[15:14](https://www.youtube.com/watch?v=owH1f0N-keY&t=914s)** Five minutes. We started late.

**[15:16](https://www.youtube.com/watch?v=owH1f0N-keY&t=916s)** We start. Okay.

**[15:17](https://www.youtube.com/watch?v=owH1f0N-keY&t=917s)** Uh, there was one question there. Um-

**[15:20](https://www.youtube.com/watch?v=owH1f0N-keY&t=920s)** Um, so, uh, what's the difference between, uh, the model that we have, like the Gemini Nano model versus any model that we have on the, like AI Edge Gallery app?

**[15:29](https://www.youtube.com/watch?v=owH1f0N-keY&t=929s)** Mm-hmm.

**[15:29](https://www.youtube.com/watch?v=owH1f0N-keY&t=929s)** What level of access can we have? Um, because I don't think we have system file level access, uh, using, uh, any of these APIs or do we?

**[15:36](https://www.youtube.com/watch?v=owH1f0N-keY&t=936s)** Okay.

**[15:37](https://www.youtube.com/watch?v=owH1f0N-keY&t=937s)** If we want to implement anything via that, let's say via a picture file-

**[15:40](https://www.youtube.com/watch?v=owH1f0N-keY&t=940s)** Mm-hmm

**[15:40](https://www.youtube.com/watch?v=owH1f0N-keY&t=940s)** ... stored in a system, uh, folder, can we have that using these APIs, or is it isolated in its own memory?

**[15:47](https://www.youtube.com/watch?v=owH1f0N-keY&t=947s)** Yeah. So the Gemini Nano model itself is completely contained by AICore, right? So you don't need to worry about how to set that up and configure it. You use the APIs to access it, and it's all handled by the system.

**[15:58](https://www.youtube.com/watch?v=owH1f0N-keY&t=958s)** In terms of building a RAG-like solution, yes, absolutely, you can do that with the prompt API. Um, we are looking at extending some of the APIs we have, for example, adding an embedding API soon, and that will make it easier for building these kind of RAG-like solutions.

**[16:10](https://www.youtube.com/watch?v=owH1f0N-keY&t=970s)** Um, but yes, it's totally possible to do that. In terms of the relationship between AI Edge Gallery and AICore, AI Edge Gallery is a showcase to show you what's possible, right?

**[16:19](https://www.youtube.com/watch?v=owH1f0N-keY&t=979s)** You can use AICore backing in that, or you can use custom models. We really want you to see the full breadth of things you can do. Um, AI Edge Gallery, I think, is a really good way of showing the frontier of what you can do, right?

**[16:32](https://www.youtube.com/watch?v=owH1f0N-keY&t=992s)** But it requires more uplift. There's more work you have to do to take advantage of those things. AICore is really focused on making it easy for you to just focus on the prompt, focus on the specific feature rather than any of the setup.

**[16:43](https://www.youtube.com/watch?v=owH1f0N-keY&t=1003s)** And build like production level apps.

**[16:45](https://www.youtube.com/watch?v=owH1f0N-keY&t=1005s)** Yeah.

**[16:45](https://www.youtube.com/watch?v=owH1f0N-keY&t=1005s)** Okay.

**[16:46](https://www.youtube.com/watch?v=owH1f0N-keY&t=1006s)** Cool.

**[16:46](https://www.youtube.com/watch?v=owH1f0N-keY&t=1006s)** And system access?

**[16:48](https://www.youtube.com/watch?v=owH1f0N-keY&t=1008s)** And?

**[16:48](https://www.youtube.com/watch?v=owH1f0N-keY&t=1008s)** Do you have system access through the, uh, code?

**[16:51](https://www.youtube.com/watch?v=owH1f0N-keY&t=1011s)** When you say system, do you mean like system prompt or-

**[16:53](https://www.youtube.com/watch?v=owH1f0N-keY&t=1013s)** Files

**[16:54](https://www.youtube.com/watch?v=owH1f0N-keY&t=1014s)** ... files? So-

**[16:55](https://www.youtube.com/watch?v=owH1f0N-keY&t=1015s)** Like if I-- Like I have taken a lot of pictures today.

**[16:56](https://www.youtube.com/watch?v=owH1f0N-keY&t=1016s)** Yeah.

**[16:57](https://www.youtube.com/watch?v=owH1f0N-keY&t=1017s)** Mm-hmm.

**[16:57](https://www.youtube.com/watch?v=owH1f0N-keY&t=1017s)** I want to then, like, summarize everything together-

**[17:00](https://www.youtube.com/watch?v=owH1f0N-keY&t=1020s)** Mm-hmm

**[17:01](https://www.youtube.com/watch?v=owH1f0N-keY&t=1021s)** ... let's say.

**[17:01](https://www.youtube.com/watch?v=owH1f0N-keY&t=1021s)** Yeah.

**[17:01](https://www.youtube.com/watch?v=owH1f0N-keY&t=1021s)** Make that note.

**[17:02](https://www.youtube.com/watch?v=owH1f0N-keY&t=1022s)** Yeah. So the ML Kit, uh, GenAI API, the prompt API allows both text and the image input.

**[17:08](https://www.youtube.com/watch?v=owH1f0N-keY&t=1028s)** Yeah.

**[17:08](https://www.youtube.com/watch?v=owH1f0N-keY&t=1028s)** So you can give it access, yeah.

**[17:10](https://www.youtube.com/watch?v=owH1f0N-keY&t=1030s)** So all the things your app normally has access to in terms of files and so on, you can then obviously pass them through the API, uh, and run them just like, just like you would do on a server-based inference, right?

**[17:18](https://www.youtube.com/watch?v=owH1f0N-keY&t=1038s)** In terms of s- creating the prompt, feeding the information in.

**[17:23](https://www.youtube.com/watch?v=owH1f0N-keY&t=1043s)** Is there any vectorizing em-embedding model also available for this API? Like I want to vectorize some of my text notes so that they're like, you know, I can get similarity between some other notes maybe.

**[17:32](https://www.youtube.com/watch?v=owH1f0N-keY&t=1052s)** Yeah.

**[17:33](https://www.youtube.com/watch?v=owH1f0N-keY&t=1053s)** So does this have that or?

**[17:35](https://www.youtube.com/watch?v=owH1f0N-keY&t=1055s)** So we don't yet have an embedding API.

**[17:37](https://www.youtube.com/watch?v=owH1f0N-keY&t=1057s)** Okay.

**[17:37](https://www.youtube.com/watch?v=owH1f0N-keY&t=1057s)** We will soon.

**[17:38](https://www.youtube.com/watch?v=owH1f0N-keY&t=1058s)** Cool.

**[17:39](https://www.youtube.com/watch?v=owH1f0N-keY&t=1059s)** Mm-hmm.

**[17:39](https://www.youtube.com/watch?v=owH1f0N-keY&t=1059s)** Um, so if you're looking at things like the Gemma embedding model-

**[17:43](https://www.youtube.com/watch?v=owH1f0N-keY&t=1063s)** Mm-hmm

**[17:43](https://www.youtube.com/watch?v=owH1f0N-keY&t=1063s)** ... um, that's what we're going to make available so that you can use that directly from the API.

**[17:48](https://www.youtube.com/watch?v=owH1f0N-keY&t=1068s)** Cool. Oh, you want a last question?

**[17:49](https://www.youtube.com/watch?v=owH1f0N-keY&t=1069s)** Last question.

**[17:50](https://www.youtube.com/watch?v=owH1f0N-keY&t=1070s)** We're, we're being kicked out.

**[17:51](https://www.youtube.com/watch?v=owH1f0N-keY&t=1071s)** Thanks. Um, yeah, there's a diversity of devices, you know. Um, and there's also a diversity of models. You showed the prompt API and, you know, embeddings are coming soon, but how do I think about this sort of that matrix of-

**[18:03](https://www.youtube.com/watch?v=owH1f0N-keY&t=1083s)** Mm-hmm

**[18:04](https://www.youtube.com/watch?v=owH1f0N-keY&t=1084s)** ... you know, device, like what's capable on a given device versus-

**[18:07](https://www.youtube.com/watch?v=owH1f0N-keY&t=1087s)** Mm-hmm

**[18:07](https://www.youtube.com/watch?v=owH1f0N-keY&t=1087s)** ... like what, what models could be used.

**[18:09](https://www.youtube.com/watch?v=owH1f0N-keY&t=1089s)** Mm-hmm.

**[18:09](https://www.youtube.com/watch?v=owH1f0N-keY&t=1089s)** You know, are there more, uh, use cases than just LLM and embedding model, or are there other models that also run on device?

**[18:17](https://www.youtube.com/watch?v=owH1f0N-keY&t=1097s)** Mm-hmm.

**[18:17](https://www.youtube.com/watch?v=owH1f0N-keY&t=1097s)** Um, and then will they be widespread across all devices, or do, do I need the latest flagships to, to use those?

**[18:25](https://www.youtube.com/watch?v=owH1f0N-keY&t=1105s)** So a-as Florina showed, the ML Kit API s- covers a range of things, so text, OCR, vision, all sorts of stuff. Those models, the classical models, are much smaller.

**[18:34](https://www.youtube.com/watch?v=owH1f0N-keY&t=1114s)** They can run on a super large range of device, like billion-plus devices, no problem. Um, the new ones, the GenAI APIs, those ones require currently fairly flagship devices from the last couple of years.

**[18:44](https://www.youtube.com/watch?v=owH1f0N-keY&t=1124s)** What we're doing with AICore is we package that up and say, "Hey, you can call this API, and if it's available, you know it's gonna run well." If, however, that reach is not big enough for you and you want to basically do the work to test on a wider range of devices, LiteRT LLM, which Cormac's gonna talk about

**[18:59](https://www.youtube.com/watch?v=owH1f0N-keY&t=1139s)** in a second, can help you do that, but you will then need to do the work for testing. Cormac hopefully will talk about some of the tools we have available that make it easier to do that testing, but you will need to do that testing yourself.

**[19:09](https://www.youtube.com/watch?v=owH1f0N-keY&t=1149s)** For AICore, we cover that all, so you know that if it's covered by AICore, it's gonna run well.

**[19:14](https://www.youtube.com/watch?v=owH1f0N-keY&t=1154s)** Thanks.

**[19:14](https://www.youtube.com/watch?v=owH1f0N-keY&t=1154s)** We're gonna be around, um, today and tomorrow, so please come and ask us questions.

**[19:19](https://www.youtube.com/watch?v=owH1f0N-keY&t=1159s)** Thanks a lot.

**[19:19](https://www.youtube.com/watch?v=owH1f0N-keY&t=1159s)** Thank you.

**[19:20](https://www.youtube.com/watch?v=owH1f0N-keY&t=1160s)** Thank you very much. [clapping] [outro music]
