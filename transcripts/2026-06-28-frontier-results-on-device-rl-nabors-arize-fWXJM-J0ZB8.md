---
title: "Frontier results, on device - RL Nabors, Arize"
video_id: "fWXJM-J0ZB8"
url: "https://www.youtube.com/watch?v=fWXJM-J0ZB8"
upload_date: "2026-06-28"
date_precision: "exact"
duration: "30:52"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4979
---

# Frontier results, on device - RL Nabors, Arize

[Watch on YouTube](https://www.youtube.com/watch?v=fWXJM-J0ZB8) · uploaded 2026-06-28 · 30:52 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/fWXJM-J0ZB8-frontier-results-on-device-rl-nabors-arize))

## Transcript

**[00:01](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1s)** Hi there. I'm Rachel-Lee Nabors, and today I'm here to talk with you about how to use local models to stop paying for frontier models. Let's dig into it. So I've worked on standards that power today's web with Mozilla on Firefox DevTools and the W3C on web standards, and of course, on Microsoft's Edge browser.

**[00:21](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=21s)** I've even been on the React team. Now, I've spent the past three years consulting with AI startups and some of our favorite LLM and browser companies on all things web, AI, and UI.

**[00:33](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=33s)** And recently, I've joined Arize. Have you ever had your CTO ruin your agentic workflow with a slight change of prompt or an LLM migration? Have you ever been that CTO?

**[00:44](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=44s)** Well, you probably need Arize's observability platform for models and the agents who love them. Anyway, I'll be actually using one of Arize's open source projects today, Phoenix. We'll talk more about that later.

**[00:57](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=57s)** But today, specifically, I'm here to talk with you about how AI is costing you. Every time you reach for foundation models like GPT-5 or Claude, it's costing you, your users, and the environment.

**[01:10](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=70s)** Let's have a look at the costs of one-size-fits-all inference.

**[01:17](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=77s)** So first, there's security. Security costs trust. When you use a large LLM that's in the cloud, you're sending data to remote servers, and it always carries the risk of exposure, interception, and retention by third parties.

**[01:30](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=90s)** We have cases where the use of remote AI chatbots has led to sensitive business data being stored, breached, or leaked to the public.

**[01:38](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=98s)** Latency costs the user experience. Now, there's been research on mitigating response delays in LLM chats in VR and found that four seconds is the limit of believability for users, and many calls that you will make to large m- models are gonna take longer than four seconds, as we will see when we check Phoenix.

**[01:57](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=117s)** And it costs your business. Third-party inference costs are uncontrollable compared to API, uh, API costs. Agents see compounding levels of inference, uh, and this means even if the tokens are cheaper, you may be using more of them, or if you're using fewer of them, they may be more expensive.

**[02:14](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=134s)** And of course, if you aren't connected, remote models simply aren't going to work, which means that unless your software is connected to the web, nobody can use it. Big inference going offline costs productivity if there's an outage, if you're in a place where you cannot reach Wi-Fi, or you're in a very secure environment.

**[02:35](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=155s)** Now, token costs have been falling as of late, but total inference spend has been rising because agentic and reasoning workloads consume tokens way faster than prices are dropping.

**[02:48](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=168s)** But we can completely eliminate most of these costs, and it starts by asking ourselves exactly how much is this costing? Do we really need an LLM to do this job?

**[03:03](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=183s)** All right. You can use task-specific models, which are small in size and power consumption compared to an AI foundation. Uh, this is my little cheat sheet if you're looking for an expert model.

**[03:14](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=194s)** Is a camera pointing at something? Do vision, uh, you know, is, is there a, a vision component? You can use a model like MobileNet, YOLO, MediaPipe. Is it a microphone recording something?

**[03:25](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=205s)** There are audio models like Whisper and wav2vec2.

**[03:29](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=209s)** Chat translation or analysis, this is where you might use something like a small language model like Gemma or Qwen.

**[03:36](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=216s)** These, uh, small models are called SLMs, uh, [laughs] or smaller language models. The, the definition of small is up to debate here. Uh, these are great for times when we do need the language power of a generative pre-trained trans-transformer, a GPT, but we probably don't need the sum total of human knowledge in a black box at our disposal,

**[03:59](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=239s)** or we don't need multimodal capabilities. We're not gonna be analyzing images and audio at the same time. Now, SLMs, smaller language models, contain millions to billions of parameters. An LLM contains billions to, well, trillions.

**[04:16](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=256s)** So you see the big dot there? That's one of the smaller LLMs that's out there. But the little dot actually represents one of the larger SLMs. So you can see that there is a huge difference in parameter size, and this means that there is a vast difference in the size of machine you're gonna need to run one

**[04:32](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=272s)** of these models. The good news is you don't need most of what's in the, the big green dot there. You don't need history. You don't need philosophy. You don't need all those Reddit chats.

**[04:43](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=283s)** You don't need a lot of what the models have learned and been trained on. Most of us are using our models for things like summarizing a chat thread or detecting if this person's being a jerk right now, and it takes a surprisingly smaller amount of parameters to determine those things. [laughs]

**[05:01](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=301s)** Now, the nice thing about smaller language models is that they consume the same or less energy as large language models to produce correct, uh, answers. We have, uh, uh, correct responses.

**[05:11](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=311s)** We have, uh, good, good research that shows this. Small language models, um, they come in all sizes and shapes. Most small language models, uh, for mobile and web are deployed with quantization.

**[05:25](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=325s)** That is to say eight bit, four bit, and that can halve or quarter disk and memory requirements. One billion parameters fits on about two gigabytes in FP16. Uh, this, this grid, by the way, gives upper bound estimates, so these are just to give you an idea of what will and will not fit on different devices.

**[05:45](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=345s)** These are so lightweight that they can be put on devices. Um, speaking of, my Pixel Pro ships with one, and I, I, of course, bought the, the Pixel 10 Pro as soon as I could because I wanted to know what it would be like to work with an on-device model, uh, an SLM of my very own.

**[06:02](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=362s)** The good news is that small language models are production-ready. NVIDIA called SLMs the future of agentic AI. Uh, once again, great research paper from 2025 that found that SLMs are sufficiently powerful for running agentic task loads, and they consume less energy than language models.

**[06:22](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=382s)** Let me, let me give you, um, a bar chart here to take a peek. So let's say this is the total amount of, you know, energy consumed to perform a task that an LLM would take.

**[06:34](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=394s)** An SLM takes about 25% of that, and a task-specific model takes about half of that over. So as you can see, it's from an energy perspective, much cheaper to run the smaller language models and task-specific models.

**[06:50](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=410s)** Um, so what are the benefits? Once more, more secure, works offline, no fees, more efficient, and lower latency because it's on device, no round trips.

**[07:03](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=423s)** Now, I've been using, uh, local AI for some time. Uh, I, for instance, first started using local models. You see on the left you've got Claude, but on the right you have Goose, which is, uh, an open a- an open agent harness that has a, a really nice interface for chatting with models.

**[07:21](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=441s)** And this one here, it's running Gemma, and it's able to answer. It takes a little longer. Smaller models can be a little longer depending on what device you're running and how big the model is.

**[07:34](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=454s)** But one of my favorite questions to ask a model is, how likely is it that ichthyosaurs, marine reptiles from the dinosaur era, had echolocation? 'Cause if you look at their skeletons, they look a lot like dolphins, and it takes, uh, reasoning about biology to be able to determine whether or not that's possible.

**[07:54](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=474s)** And it's hilarious to me that even, I think this was Gemma 3, was able to come up with a good, a good response, um, that there is no evidence in the fossil record of their having developed a melon or, uh, the specialized bones required for conduction that dolphins have.

**[08:14](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=494s)** Of course, Claude hazarded it by saying, "Well, we just can't know," uh, about one out of every three times, which was interesting. Claude has always been, uh, a little nervous about, about coming forth with an opinion.

**[08:29](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=509s)** So how do you pick the best model for the job? This is the hard part. Uh, I recent... [laughs]

**[08:35](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=515s)** I... So how do you pick the best model for the job? I built a framework with Google that I use on my own projects.

**[08:48](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=528s)** You can find more about it at web.dev, but I'll run through it here. Now, first off, I like to think of this as prototype big, deploy small. Just repeat this to yourself.

**[08:57](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=537s)** Prototype big. Think big. Go big. Deploy small. Um, you wanna convert the parts of your system over to SLMs, uh, and specialized models for production. But you can prototype on a foundation model, no problem.

**[09:12](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=552s)** Uh, the first step in this process is to determine whether or not what you're trying to do is even possible at all. Uh, you use the largest, most capable model, and you, you just see if you can get it to do the thing.

**[09:25](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=565s)** See if you can get the model to recognize people, uh, by their handwriting or the way they, they write. If that is possible, then you know that another model can probably handle it too.

**[09:37](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=577s)** So you could use like a foundation model like Gemini, or you could use a really, really tough, uh, task-specific model for like handwriting recognition, for instance. Now, this is a feature of the product that I like to build on the side.

**[09:51](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=591s)** It's Mima. It is a, a client for all your social networks, and I built a feature for it that summarizes long conversation threads. Because I don't know about you, but sometimes I go to bed, and I wake up, and there's 50 comments on something I posted, and I just wanna know, are people angry at me?

**[10:09](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=609s)** And this is what, uh, uh, this is a feature that saves me, saves me a lot of heart attacks in the morning. So I first prototyped it out with Claude to prove that it's good enough.

**[10:20](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=620s)** So y- you could see the little, [sighs] you could see the little summaries there, and this does a pretty good job of, of saying who's talking about what. So first step for this was to collect a set of inputs and outputs.

**[10:34](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=634s)** That is to say, in, in my case, I wanted to collect a set of threads and then how I would summarize them, or in this case, how Claude summarized them seemed adequate to me.

**[10:46](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=646s)** So I, I exported a golden data set. Now, a golden data set is a curated high-quality collection of preferably human-labeled input-output pairs that you're gonna use as the ground truth to evaluate, validate, and benchmark your model.

**[11:02](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=662s)** This is what the, the data looked like. Um, this is all public knowledge, but, you know, you can see it's got the author handle, the content, created at, whether or not it came from me.

**[11:14](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=674s)** And I created a big JSONL of all of these. So there were 14 threads, and I evaluated each one for summaries and annotations because some of the summaries actually link deeper to ex-, uh, link deeper into the conversation.

**[11:31](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=691s)** So it was the same threads, but had two different outcomes for them. One was a short summary, and one was a summary with references. All right. So that means 28 examples all together.

**[11:43](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=703s)** Um, yeah. So these are the things that I was gonna be measuring. Um, you need to... Before you start doing anything, you need to know what it is that you're measuring.

**[11:56](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=716s)** What is success? In this case, was the JSON being output by the summarization process correct? Um, an easy way to test is to try JSON.parse, and if it works- Yay.

**[12:11](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=731s)** If it doesn't, boo. Um, the reference structural validity, you know. If it's pointing to different parts of the conversation inside the summary, do those parts actually exist?

**[12:23](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=743s)** Factual consistency, that is to say that it's actually able to summarize the content of the threads within reasonableness. So if we're talking about cats, it doesn't give a summary saying we're talking about puppies.

**[12:37](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=757s)** Uh, this is, this is something that we need an LLM to judge, or humans, but the LLMs will be cheaper, I assure you. Um, length compliance, making sure it stays within a certain word count, and of course, checking the latency.

**[12:50](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=770s)** P50, this is, you know, the median across the eval set, and the P95 is the worst case scenario. All right.

**[13:01](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=781s)** So you collect these, uh, and now you're gonna test and do different models and compare how those models rank against the big models. You test from small to large.

**[13:15](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=795s)** I had to choose a selection of models, but first I needed to find a framework, a tool to do the measuring, and I chose Phoenix, which happens to be created by Arize.

**[13:25](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=805s)** It is open source, it's free, and, uh, the engineers who work on it are pretty darn awesome if I do say so myself. We're gonna perform first of all a...

**[13:37](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=817s)** what is known as a capability eval. A capability eval asks, you know, what can this agent do well?

**[13:44](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=824s)** Where we compare the, the com- performance of the large model against, uh, the performance of a selection of smaller models. We say, "This is what Claude Opus produced, and this is what Gemma 4 produced.

**[13:56](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=836s)** How do these two stack up against each other?"

**[13:59](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=839s)** Now, I used Claude, uh, Sonnet for the baseline, and you can see actually there in the bottom, number one, you can see the, the baseline. It's looking pretty good.

**[14:10](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=850s)** It's got an average latency of 2.9 seconds. It costs about 0.22, uh, 22 cents to run this, uh, to run 14 of these tasks. So I actually did some math, and it turns out I'm using about a dollar worth of inference every day using Mima.

**[14:29](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=869s)** I don't have the money to pay for that many teenage [REDACTED:gender], uh, using Mima every day. So we're gonna have to run this on-device. Good news is the total cost column for all these small local models is absolutely zilch, because that inference has been pushed to the consumer.

**[14:46](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=886s)** It runs on their device. They're the one who has to charge the phone so that it can draw energy from the battery to run the model. Of course, you want it to not suck, [chuckles] suck the battery dry, but that is another conversation for something that we could be testing and evaluating in the future.

**[15:02](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=902s)** Now, I chose... Let's look at our, let's look at our contestants here. We've got, uh, Qwen 2.5 Instruct weighing in at 1.5 billion parameters, only a handy one gigabyte on disk.

**[15:17](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=917s)** And its sister, Qwen 3, uh, 1.7 billion, uh, just a little bit bigger. Llama 3.2 weighing in at 3 billion parameters and a tidy two gigabytes on disk. And then there was Gemma 4 E2B, which is 5 billion parameters, a hefty 3.1 gigabytes, but this was the one that so many engineers I spoke with when I was

**[15:39](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=939s)** picking a model were like, "Oh, Gemma 4 is the best. You gotta use Gemma 4." And I think that's important here, because if I had just gone with what my buddies told me, I may have given the user...

**[15:50](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=950s)** Well, pardon, not may have, I would have given the user an extremely different experience, not a good experience.

**[16:00](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=960s)** You're gonna wanna select the smallest model that gives acceptable responses for your use case. Or as I like to call it, the SAGE model, the small and good enough model.

**[16:10](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=970s)** I'm trying to make this a thing. Bear with me. I hope we can make SAGE happen. Now, at first, I thought I wanted the, the, the Qwen 2.5 model because it was the fastest.

**[16:22](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=982s)** You can see that Qwen is all the way here. Let's see. Where'd it go? Yeah. 2.5 is the gray circle in the lower left-hand corner. It came in around one second total in latency, uh, on the P- P- P50.

**[16:35](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=995s)** That- that's amazing. Like, that's really fast, uh, for, for an AI summary. The problem was that its accuracy was pretty, pretty low compared to everybody else. The orange square is Gemma 4 E2B and the blue diamond is Claude Sonnet, which is our ceiling.

**[16:53](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1013s)** It's the most accurate, but it's also a little pudgy, a little slow. It's, uh, weighing in around three seconds in latency. So when we take accuracy into account, the winner was actually Llama 3.2, which is the big green circle that's weighing in right here around, uh, the 90% for accuracy.

**[17:15](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1035s)** And you can see that both, uh, both Claude and, uh, a- and Llama 3.2 are much faster than Gemma 4. Gemma 4 was coming in around eight seconds.

**[17:31](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1051s)** Now, maybe that was because Gemma 4 needed a different kind of prompt, but this was pretty consistent. I was testing each one of these three times and then averaging the results.

**[17:43](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1063s)** This is what the results look like. I recommend when you're running evals with something like, like, like Phoenix, you open up the experiment and you actually take a look.

**[17:52](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1072s)** You can see what the raw responses were, uh, what the expected responses were. You can actually compare them against each other. Um, I found that in many cases, Llama's response was so close to Claude's response as to be pretty much indistinguishable from one another.

**[18:11](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1091s)** So yeah, uh, Llama 3.2 was the ultimate winner, and I decided to move forward with them. And this makes sense because Llama 3.2 is created by Meta, and Meta has a strong interest in creating models that do a good job with human inputs and summarizing human things on a social network.

**[18:28](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1108s)** Makes sense, right? Mima is a social thing, benefits from a, a social model. So recap. Here's how you right-size your model in four steps. Number one, you prove it's possible.

**[18:41](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1121s)** You test whether what you're trying to accomplish is possible at all by using the largest possible model. This could be a foundation model like Gemini or a task-specific model.

**[18:50](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1130s)** And you set success criteria. You collect a set of inputs and outputs, um, that, that you wanna see coincide with one another. This will be the bar. And then you test from small to large.

**[19:03](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1143s)** You compare the outputs of small models against your test criteria, and you work your way up from the smallest model until you get within an acceptable range of that small and good enough model, that SAGE model.

**[19:15](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1155s)** That's when you select your SAGE model, the smallest model that gives acceptable responses for your inputs.

**[19:24](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1164s)** But you're probably wondering, what are we gonna do about that gap? I mean, 90% accuracy, that sounds like it could be a... You know, that could be a deal breaker.

**[19:33](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1173s)** Well, we can squeeze better performance out of smaller models with prompt engineering. This is important in cases where you can't control which model you're using. Some people might, for instance, create a distilled model that's been trained to do this one task really well.

**[19:48](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1188s)** But if you're working, for instance, with a mobile app, you might not wanna be using a distilled model because every time you add capabilities, you'll probably have to train the model slightly, and then you'll be shipping a new one or two gigabyte model every time to your user.

**[20:03](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1203s)** So this is a great example of like, "Ooh, I don't think I'll be able to control that model. Once it's on the user's device, I'm not gonna ask them to download new ones.

**[20:12](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1212s)** That would eat up their data plan." Um, you might join a team, and they're already committed to Gemma 3, and they're just not gonna be implementing Gemma 4 until they've rolled out an, an, an update that, uh, you know, addresses all of the evals.

**[20:28](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1228s)** So let's take a look at closing the gap between Sonnet and Llama, now the, the green and blue dots in that upper left-hand quadrant.

**[20:38](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1238s)** So the measures I, I honed in on, the ones that they really seemed to have different results with, were JSON referenced... Uh, JSON and referenced structural val- validity, factual consistency, um, P50 latency, and P95 latency.

**[20:53](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1253s)** And I decided that the P50 latency, the cutoff is, you know, one, one and a half seconds. For P95, it would be three and a half because remember, four seconds is that worst case scenario for people feeling disconnected from an AI, an AI-powered experience, as per the research. [lip smack]

**[21:13](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1273s)** So where do we start? Um, I recommend that you optimize one step at a time. You wanna isolate one variable per prompt variant to test whether what you're trying to accomplish is, uh, moving the needle when you're using the different prompts. [sighs]

**[21:34](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1294s)** So I created five prompts. Well, I created four prompts, and I had the original prompt as the baseline. The original prompt was pretty good. V2 used numbered input. Uh, the same prompt reformatted the thre- uh, the thread as numbered messages instead of using JSON, the hypothesis being that smaller models could track natural language indexing better than, uh,

**[21:54](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1314s)** array offsets in a heap of JSON. Uh, the s- the second one was a few shot. It added a couple of examples and outcomes to the prompt, the hypothesis here being that small models learn format from examples faster than from rules.

**[22:11](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1331s)** Then there was the strict rules version. This one was a house of no prompt. It had explicit negative constraints. No preamble. Don't count words before responding. I mean, do count words before responding.

**[22:23](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1343s)** And the hypothesis was that small models respond to literal commands and that they like to be bossed around a bit. And then lastly, there was chain of thought, which forced the model to identify key moments before writing, the hypothesis being that thinking out loud would improve grounding.

**[22:39](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1359s)** So ran the tests again with these new prompts and just, uh, just, just the Llama 3.2, and we discovered a couple of things. We, I mean myself. Uh, we just ran this locally on my machine and was able to compare the results.

**[22:56](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1376s)** You can even put the results into something like Claude and have a conversation about the trades if you like. So...

**[23:07](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1387s)** Stop that. All right, we're back. So in this case, uh, the baseline wasn't really good at, at the, the determining how short it should be, so it would fit within, um, a certain section of content.

**[23:23](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1403s)** The ref accuracy was 91.2%. It was factually correct 87.1% of the time, and the latency was one second. Reformatted input didn't really make a difference. Um, explicit rules actually didn't...

**[23:40](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1420s)** made things worse. Um, the model responded very negatively to being told what it couldn't do. Could and couldn't do. It, um, it was a, a naughty child, didn't like to take instructions.

**[23:51](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1431s)** Chain of thought, uh, didn't have that big... Uh, it, it did a little bit better on the length, m- and unfortunately, that came at increasing the latency by, uh, 600 milliseconds.

**[24:05](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1445s)** The best performing one was the few shot one that provided a couple of threads and a couple of examples. It was much better at, uh, getting the length right.

**[24:14](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1454s)** It was more accurate, um, and, uh, in its references, it agreed with the Claude model a little bit more about what was said, and it only increased the accur...

**[24:25](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1465s)** uh, the latency by 200 milliseconds. So that sounds like a pretty good deal, right?

**[24:31](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1471s)** So it was the few-shot trump, uh, prompt that won. It made the biggest improvement. Let's have a look at how it stacks up to the original. Bump, bump, bum.

**[24:43](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1483s)** So you can see the bar here, Claude Sonnet versus Llama 3.2 3B. Um, I actually did a couple of, of things at this point because I wanted to close that gap completely.

**[24:57](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1497s)** So Llama 3.2 3B with a few-shot prompt was actually able to get within a reasonable era, area of, um, [lips smack] a reasonable er- margin of error.

**[25:13](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1513s)** The P50 latency went to less than one and a half seconds, so it was totally green. Uh, the structural v- validity, 91.7%. Factual consistency was also at 92.9%. Uh, the P95 latency was well under 750 milliseconds, uh, less than Claude.

**[25:36](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1536s)** In general, its latency was really good. But let's see about those, uh, those couple of, those 10 percents here between structural validity and factual consistency. This is why it's important to actually open up your evals and take a look at what's inside.

**[25:54](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1554s)** Uh, when it came to factual consistency, it turned out that Claude was just being a very strict judge. I was using Claude to judge the responses and comparing... You know, Claude Opus was comparing Claude Sonnet's response to, uh, Llama 3.2's response.

**[26:08](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1568s)** And of course, Claude was favoring its little sister and being like, "Yeah, um, I think, I think that, uh, you know, I don't think your interpretation of what Jenna said is accurate because you said she was being angsty, and, uh, she was actually being cross."

**[26:27](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1587s)** It was that sort of thing, and this is why it's important to crack them open.

**[26:32](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1592s)** Now, as for ref consistency and length, those actually could be handled inside the harness in post-processing. So making sure that it's, you know, got the right number of references in the thread, that's something very simple to look at.

**[26:45](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1605s)** You can just see how long the thread is, and if there are more refs than there are members of the thread, that's incorrect. Uh, when it comes to, you know, how long the actual, uh, summary is, if it's too long, you can just truncate it.

**[27:01](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1621s)** And so when we added the post-processing, we're actually able to close that gap pretty solidly. Now we've got, uh, 100% JSON validity. Structural validity was 100%. Factual consistency, there's only a little bit of a disagreement there, and it turns out that it was the judge being too darn strict. [sighs]

**[27:21](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1641s)** We got the P5, uh, P50 latency down to around a s- uh, one second, and P95, well, it was under three hundred and f- uh, three, three,

**[27:33](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1653s)** three and a half seconds. So that's pretty good. It actually ended up meeting and beating Claude Sonnet after doing this little bit of extra effort, and I'm saving about a dollar a day in inference costs.

**[27:47](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1667s)** So the important thing is, after you've done something like this, you don't wanna lose won ground. You'll want to make sure that, uh,

**[27:56](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1676s)** you can update the prompt in the future or upgrade the model.

**[28:02](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1682s)** You don't wanna lose won ground. You wanna ensure that you can upgrade the pr- the model or change the prompt in the future, and it won't cause summaries to expand to be a paragraph long or v- to start hallucinating things that are untrue.

**[28:18](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1698s)** You'll wanna keep your evals running for that, and that would be a regression eval. And you run these sort of like you run, um, CI/CD tests. You know, uh, it's how you keep your CTO from blowing away your agentic experience by accident one morning.

**[28:34](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1714s)** True story. Happened to a founder friend of mine.

**[28:38](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1718s)** So where do you get started? Uh, how many Claude calls could be Llama calls? I, I challenge you to go home today and take a look at what you're sending to LLMs and ask yourself, "Is this something that a smaller model could handle, and how much money would I save if I did that?"

**[28:55](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1735s)** When working on AI projects, keep an eye out for SLMs and specialized models that might be on-device already. For instance, Chrome and the Prompt API, they access Gemini Nano, which ships with Chrome, um, natively, and that can be really useful 'cause that means you don't need to be shipping a model to anyone using the browser.

**[29:16](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1756s)** You can take advantage of what's right there.

**[29:20](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1760s)** Keep in mind that these models are more efficient, and they meet your users where they are. Their information stays on device. You don't have to worry about PII, and, you know, the energy consumption is, well, a, a blessing for the environment, so to speak.

**[29:38](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1778s)** Remember to prototype big and deploy small. You may want to prototype your system with a foundation model and then convert it, parts of it to small language models and specialized models for production.

**[29:50](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1790s)** Keep in mind, you wanna prove it, define it, test it, and then select your SAGE model that passes the tests.

**[29:59](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1799s)** You can use prompt engineering to help get better results from SLMs and close that gap with remote models.

**[30:08](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1808s)** So I challenge you to consider your current implementation a prototype and convert one feature to use a smaller local model. Go home, try it out for yourself, and you might be surprised.

**[30:22](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1822s)** Anyway, I look forward to seeing you out there on the web. If you enjoyed talking about small local models or the agentic web, you can follow me. I'm at nearestneighbors.com.

**[30:30](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1830s)** If you wanna try running some evals with your current setup, you can start testing with Phoenix at phoenix.arize.com. And lastly, you can sign up for, uh, the beta for Mima, uh, at mima.social.

**[30:43](https://www.youtube.com/watch?v=fWXJM-J0ZB8&t=1843s)** I've been Rachel Nabors, and it's been awesome chatting with you today. Go forth and build your own inference stack.
