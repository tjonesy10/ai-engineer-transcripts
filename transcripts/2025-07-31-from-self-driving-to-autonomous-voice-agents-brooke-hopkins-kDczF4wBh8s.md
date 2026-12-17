---
title: "From Self-driving to Autonomous Voice Agents — Brooke Hopkins, Coval"
video_id: "kDczF4wBh8s"
url: "https://www.youtube.com/watch?v=kDczF4wBh8s"
upload_date: "2025-07-31"
date_precision: "exact"
duration: "19:32"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3617
---

# From Self-driving to Autonomous Voice Agents — Brooke Hopkins, Coval

[Watch on YouTube](https://www.youtube.com/watch?v=kDczF4wBh8s) · uploaded 2025-07-31 · 19:32 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/kDczF4wBh8s-from-self-driving-autonomous-voice-agents))

## Transcript

**[00:00](https://www.youtube.com/watch?v=kDczF4wBh8s&t=0s)** [on-hold music] Hey everyone.

**[00:16](https://www.youtube.com/watch?v=kDczF4wBh8s&t=16s)** I'm Brooke. I'm the founder of Coval, and we are building evals for voice agents. So today, I'm gonna be talking a little bit about what can we learn from self-driving in building evals for voice agents.

**[00:27](https://www.youtube.com/watch?v=kDczF4wBh8s&t=27s)** My background is from Waymo, so I led our Eval Job Infrastructure team at Waymo that was responsible for our developer tools for launching and running simulations. And now we're taking a lot of the learnings from self-driving and robotics and applying them to voice agents.

**[00:41](https://www.youtube.com/watch?v=kDczF4wBh8s&t=41s)** Um, but first, why are voice agents not everywhere? They have this massive promise of being able to automate all of these really critical hard workflows autonomously. And I think probably a lot of you are building in voice agents and know how amazing voice agents can be.

**[00:56](https://www.youtube.com/watch?v=kDczF4wBh8s&t=56s)** Um, I think the biggest problem to v- launching voice agents is trust. So we simultaneously are paradox-paradoxically overestimating voice agents and trying to say, "I'm going to automate all of my call volume or all of my workflows with voice all at once."

**[01:13](https://www.youtube.com/watch?v=kDczF4wBh8s&t=73s)** And we're underestimating them. I think what they're capable of today and really scoping a smaller problem versus what they could possibly do in the next six months. I think there's just so much more that you could have for a magical voice experience.

**[01:28](https://www.youtube.com/watch?v=kDczF4wBh8s&t=88s)** Um, so conversational agents are so capable, but you also know that scaling to production is really hard. So it's easy to nail it for 10 conversations, but to do it for 10,000 or 100,000 becomes really difficult.

**[01:41](https://www.youtube.com/watch?v=kDczF4wBh8s&t=101s)** So a lot of times voice agents get stuck in POC hell, where enterprises are scared to actually deploy them to customer-facing issues or non-internal workflows.

**[01:52](https://www.youtube.com/watch?v=kDczF4wBh8s&t=112s)** So I think there's two approaches to deal with that today. There's conservative but deterministic, so you force the agent down a specific path and try and get it to do something exactly as you want it to do.

**[02:03](https://www.youtube.com/watch?v=kDczF4wBh8s&t=123s)** This is basically an expensive IVR tree. Um, you're using LLMs, but you're essentially forcing it into certain pathways. Or you can make them much more autonomous and flexible to new scenarios that they've never seen before, but this makes it really hard to scale it to production because they're so unpredictable, and so taking actions on behalf or interfacing

**[02:23](https://www.youtube.com/watch?v=kDczF4wBh8s&t=143s)** with users can be really, um, unpredictable. I think this is a false choice. I think you can have reliability and autonomy. So how many of you have taken a Waymo?

**[02:35](https://www.youtube.com/watch?v=kDczF4wBh8s&t=155s)** Yeah. If you haven't and you're from out of town, you sh- definitely should. It is so magical. So how did it become so magical? It's so reliable and y- also so smooth, but it's able to navigate all of these inter, um, interactions that it's never seen before, go down streets it's never seen before, and Waymo is launching

**[02:54](https://www.youtube.com/watch?v=kDczF4wBh8s&t=174s)** to all of these new cities, um, very quickly.

**[02:59](https://www.youtube.com/watch?v=kDczF4wBh8s&t=179s)** So I'm biased, but I think large scale simulation has been the huge unlock for self-driving and robotics because without it, you-- So we started in more manual evals. So, um, starting with like running the car throughout all the streets, noting where it doesn't go well, and then bringing that back to the engineers.

**[03:17](https://www.youtube.com/watch?v=kDczF4wBh8s&t=197s)** This obviously is very hard to scale, so then we created these specific tests where we're saying, "For this specific scenario, we expect these things to happen." Um, but this is very brittle.

**[03:27](https://www.youtube.com/watch?v=kDczF4wBh8s&t=207s)** Your scenarios tend to no longer be useful after a very short period of time, and they're very expensive to maintain because you have to build up these very complicated scenarios and then say exactly what should happen in those.

**[03:38](https://www.youtube.com/watch?v=kDczF4wBh8s&t=218s)** So then they move to-- The vi-- the industry as a whole has moved to large scale evaluation. So how often is a certain type of event happening across many, many simulations?

**[03:50](https://www.youtube.com/watch?v=kDczF4wBh8s&t=230s)** And so instead of trying to say, "For this specific instance, I want this to happen," you run large scale simulation to really reliably show how the agent is performing.

**[04:00](https://www.youtube.com/watch?v=kDczF4wBh8s&t=240s)** So I'm gonna talk through like some of the things that I've learned from self-driving and how they apply to voice. Um, and hopefully that will-- that's useful because it's definitely been useful for us as we interact with hundreds of voice, uh, systems.

**[04:12](https://www.youtube.com/watch?v=kDczF4wBh8s&t=252s)** So what is the similarity between the two? Self-driving and conversational evals are very similar because both of them are systems where you're interacting with the real world, and for each step that you take, you have to respond to the environment and go back and forth.

**[04:28](https://www.youtube.com/watch?v=kDczF4wBh8s&t=268s)** And so simulations are really important for this because for every step that I take in a Waymo or a self-driving car or a smaller robotics vehic-- um, device, or in a conversation, when I say, "H-hello, what's your name?"

**[04:43](https://www.youtube.com/watch?v=kDczF4wBh8s&t=283s)** You'll respond differently than when I say, "Hello, what's your email?" So being able to simulate all of these possible scenarios is really important because otherwise you have to create these static tests or do it manually, and both of which are either expensive or brittle.

**[04:57](https://www.youtube.com/watch?v=kDczF4wBh8s&t=297s)** Um, you also-- And so this makes for a very dur-- that doesn't make for very durable tests. If you have to specifically outline every single step along the way, those break immediately and are very expensive to maintain.

**[05:09](https://www.youtube.com/watch?v=kDczF4wBh8s&t=309s)** And then lastly, coverage. You really wanna simulate all of the possible scenarios across a very large area. And so the non-determinism of LLMs is actually really useful for this because you can show what are all the possible things that someone might respond back to this, and then we simulate that over and over and look for what the

**[05:27](https://www.youtube.com/watch?v=kDczF4wBh8s&t=327s)** probability of my agent succeeding is. Another thing that I touched on a bit is input-output evals versus probabilistic evals. So with LLMs to date, we have seen you run a set of inputs for your prompt. [clears throat]

**[05:45](https://www.youtube.com/watch?v=kDczF4wBh8s&t=345s)** Excuse me. You run a set of inputs for your prompt, and then you look at all the outputs and evaluate whether or not the output for that input was correct based on some criteria.

**[05:54](https://www.youtube.com/watch?v=kDczF4wBh8s&t=354s)** So you might have a golden data set that you're iterating against. With conversational evals, it becomes even more important to have reference-free evaluation, where you don't necessarily need to say, "These are all of the expected things I s- want, am expecting for this exact input."

**[06:10](https://www.youtube.com/watch?v=kDczF4wBh8s&t=370s)** But rather you're defining as a whole, how often is my agent resolving the user inquiry? How often is my agent repeating itself over and over? How often is my agent saying things it shouldn't?

**[06:21](https://www.youtube.com/watch?v=kDczF4wBh8s&t=381s)** Um, rather than saying for this specific scenario, these six things should happen. Um, and so this is what's going to really allow you to scale your evals, and also what we did at Waymo.

**[06:31](https://www.youtube.com/watch?v=kDczF4wBh8s&t=391s)** So coming up with metrics that are, uh, apply to lots of scenarios. Another thing is that constant eval loops are what made autonomous vehicles scalable, and that's what's going to make, um, voice agents scalable.

**[06:44](https://www.youtube.com/watch?v=kDczF4wBh8s&t=404s)** I think we're seeing today that voice agents are so expensive to maintain in production. Once you deploy to an enterprise, it becomes often a professional service if you don't set up your processes right.

**[06:55](https://www.youtube.com/watch?v=kDczF4wBh8s&t=415s)** And so you're constantly making all of these tweaks for specific enterprises, which can take up eighty percent of your time even after you've set up the initial agent. So something that the autonomous vehicle industry has been doing is, how do you run-- Like, let's say you find a bug, and as an engineer, I might iterate on that,

**[07:13](https://www.youtube.com/watch?v=kDczF4wBh8s&t=433s)** and I run a couple of evals to reproduce that, and then I fix the issue, and then I run more. So it wasn't stopping at a stop sign. I iterate on that, and now it is stopping at a stop sign.

**[07:23](https://www.youtube.com/watch?v=kDczF4wBh8s&t=443s)** But then I li- run a larger regression set because maybe I just made the car stop every ten seconds, and so I broke everything. Um, so then you run a larger regression set and make sure you didn't break everything.

**[07:34](https://www.youtube.com/watch?v=kDczF4wBh8s&t=454s)** And then we have a set of, um, pre-submit and post-submit CI/CD workflows so that before you ship code and then after you, um, you push the code to production, we make sure everything is continuously working.

**[07:45](https://www.youtube.com/watch?v=kDczF4wBh8s&t=465s)** And then there's large-scale release evals, so making sure that everything is up to par before we launch a new release. And this might be both manual evals and automated evals and some combination thereof.

**[07:57](https://www.youtube.com/watch?v=kDczF4wBh8s&t=477s)** And then live monitoring and detection, um, which then you can, uh, feed back into this whole system.

**[08:05](https://www.youtube.com/watch?v=kDczF4wBh8s&t=485s)** So we're emulating a lot of this with voice. I think we think that's the right, uh, approach as well. But you're-- Notably that there's still manual evals involved. The goal is not to automate all evals, but rather to leverage auto evals for speed and scale, and then use the manual time that you have to really focus on

**[08:26](https://www.youtube.com/watch?v=kDczF4wBh8s&t=506s)** how, um, those like very h- you know, human touch judgment calls. Um, so the process that we've seen is you might start with simulated conversations, and you run some happy paths of like, "I know I should be able to book an appointment."

**[08:39](https://www.youtube.com/watch?v=kDczF4wBh8s&t=519s)** Um, so book an appointment for tomorrow. I run a bunch of simulations of that. I run evals. I come up with metrics of-- I look through all those conversations.

**[08:47](https://www.youtube.com/watch?v=kDczF4wBh8s&t=527s)** Looking at your data is super important. Um, I look at all those conversations and I say, "These are the ways they're failing." So I set up some automated metrics and iterate through this loop several times.

**[08:57](https://www.youtube.com/watch?v=kDczF4wBh8s&t=537s)** Now I think it's ready for production, so I ship it to production and then run those evals again. And so this cycle, this virtuous cycle of iterating on through simulation and then detecting or like flagging things for human review and then feeding all of that back into your simulations is super important for scalable voice agents.

**[09:18](https://www.youtube.com/watch?v=kDczF4wBh8s&t=558s)** Um, so what level of realism is actually needed?

**[09:23](https://www.youtube.com/watch?v=kDczF4wBh8s&t=563s)** Uh, something-- A question we get a lot is, "How are your voi- are your voice agents exactly how my customers sound?" And that's a good question because the level of realism is dependent on what you're trying to test.

**[09:35](https://www.youtube.com/watch?v=kDczF4wBh8s&t=575s)** So like any scientific method, right? You're trying to control variables and then test for the things that you care about. So there's-- Something we saw in self-driving is that there's kind of this hierarchy of like you might not need to simulate everything in order to get a representative feedback on how your system is doing.

**[09:53](https://www.youtube.com/watch?v=kDczF4wBh8s&t=593s)** Um, so the way we think-- So for example, all the time there are all these, you know, super hyper-realistic simulations coming out that look like a r- you know, that look like a real video.

**[10:04](https://www.youtube.com/watch?v=kDczF4wBh8s&t=604s)** And people would say, "That simulation system is amazing." And really, that's not necessarily true because what you want from a simulation system is how much can you control what parts of the system you're simulating, and then how-- like what inputs are needed.

**[10:18](https://www.youtube.com/watch?v=kDczF4wBh8s&t=618s)** So you might just need to know this is a dog and I-- this is a cat and this is a person walking across the street. Um, and then what should I do next as a result of those inputs?

**[10:28](https://www.youtube.com/watch?v=kDczF4wBh8s&t=628s)** And so this is the same for voice. We think about it as, uh, for example, workflows, tool calls, instruction following. You actually don't need to even simulate that with vo-voice often.

**[10:37](https://www.youtube.com/watch?v=kDczF4wBh8s&t=637s)** You might wanna do end-to-end tests with voice, but when you're iterating, doing that all with text is probably the fastest and cheapest way to do that. Um, then for interruptions or latency or instructed pauses, um, simple voices that are just the bas-basic voices are sufficient because you're doing that voice-to-voice testing.

**[10:57](https://www.youtube.com/watch?v=kDczF4wBh8s&t=657s)** But, you know, accents or background noises might not im-impact that as much. And then where you need hyper-realistic voices of different accents, different background noises, different audio quality, et cetera, is when you're testing those things in production and trying to recreate those issues.

**[11:13](https://www.youtube.com/watch?v=kDczF4wBh8s&t=673s)** And so thinking about what c- what are the base level of components that you really need to, to develop this is super important for, um, for building a good eval strategy.

**[11:26](https://www.youtube.com/watch?v=kDczF4wBh8s&t=686s)** Uh, and then an awesome tactic that we've learned is denoising. So, um, you run a bunch of evals, and then you might find one that failed. And something that's really important about agents is that it doesn't-- it's not the end of the world maybe if it fails one time.

**[11:41](https://www.youtube.com/watch?v=kDczF4wBh8s&t=701s)** You really wanna know what is the probability of this failing overall. So then you can find that scenario and then resimulate that, and maybe you resimulate that 100 times.

**[11:51](https://www.youtube.com/watch?v=kDczF4wBh8s&t=711s)** So is this scenario failing 50 out of 100 times? Is it a coin flip? Is it failing 99 out of 100 p- times, which it means it's definitely always failing?

**[12:00](https://www.youtube.com/watch?v=kDczF4wBh8s&t=720s)** Um, or does it fail once out of 100 times? And that might be totally okay for your application. Um, and so having a sense in the same way of cloud infrastructure, where are you shooting for six nines of reliability?

**[12:11](https://www.youtube.com/watch?v=kDczF4wBh8s&t=731s)** For voice AI, that's really important as well as like what reliability are you looking for for different parts of your product?

**[12:18](https://www.youtube.com/watch?v=kDczF4wBh8s&t=738s)** So now I wanna talk a bit about how to build an eval strategy, because we believe that evals are as an important part of your process. Uh, it's the key part of your product development, and it's not just an engineering best practice.

**[12:30](https://www.youtube.com/watch?v=kDczF4wBh8s&t=750s)** This is actually like a core part of thinking through what does your product do.

**[12:35](https://www.youtube.com/watch?v=kDczF4wBh8s&t=755s)** So voice AI-- Like thinking through what metrics you should use is thinking through what does your product do and what do you wanna be good at. You can build a general voice model that's kind of good at everything, and that already exists, right?

**[12:47](https://www.youtube.com/watch?v=kDczF4wBh8s&t=767s)** Like, you can use the OpenAI APIs. You can use, like, all of these different end-to-end, um, voice systems that already exist that-- and are generally useful. But really, you're probably building a vertical agent that you're trying to make useful at something in particular.

**[13:02](https://www.youtube.com/watch?v=kDczF4wBh8s&t=782s)** And so thinking about what you want it to do well and what you don't care if it does is a really important part of the process. Um, and it's not just about latency.

**[13:09](https://www.youtube.com/watch?v=kDczF4wBh8s&t=789s)** It's about interruptions. Like, your voice application actually might not be so latency sensitive because someone really wants a refund. But if you're doing outbound sales, latency is super important because that person's about to hang up the phone.

**[13:22](https://www.youtube.com/watch?v=kDczF4wBh8s&t=802s)** Um, interruptions, uh, workflows. Workflows, like how much you adhere to instruction following for some applications is really important. Like, if you're booking an appointment and don't get all the details, it's useless.

**[13:34](https://www.youtube.com/watch?v=kDczF4wBh8s&t=814s)** But if you're, you know, an interviewer or a therapist, you might be more tuned for conversational evals-- uh, conversational workflows.

**[13:44](https://www.youtube.com/watch?v=kDczF4wBh8s&t=824s)** And then, um, so really thinking through like what you're trying to measure. These are the five things w- that we see the most, but, um, LLM-as-a-judge is a really powerful way of being really flexible, and you can build out evals that are very specific for different customers.

**[13:59](https://www.youtube.com/watch?v=kDczF4wBh8s&t=839s)** But something we get a lot is how you trust LLM as a judge. It's this magical thing that can be so flexible to so many cases, and also it is very, um, you know, can be very noisy.

**[14:10](https://www.youtube.com/watch?v=kDczF4wBh8s&t=850s)** But I think the common patterns that we see with LLM as a judge is that you say, "Was this conversation successful?" That's a pretty-- That's going to be a really noisy metric.

**[14:19](https://www.youtube.com/watch?v=kDczF4wBh8s&t=859s)** Um, you might run that 10 times for the same conversation and it'll come back, um, with lots of different responses. So in Coval, we have this Metric Studio that we think is really, like, um, pretty different from anything out there because it allows you to iterate on this human-- incorporate human feedback into really correlate-- calibrating your metrics

**[14:39](https://www.youtube.com/watch?v=kDczF4wBh8s&t=879s)** with human feedback. So you can iterate over and over until your automated metrics are aligning with human feedback, and now you have the confidence to go deploy those in production and run them over ten thousand conversations instead of the hundred that you labeled or the ten that you labeled, um, to, to get that confidence.

**[14:57](https://www.youtube.com/watch?v=kDczF4wBh8s&t=897s)** So really, I think set-- putting in the time to saying, "This is the level of reliability that we're looking for," and being thoughtful of that, maybe just labeling ten conversations is important to you.

**[15:08](https://www.youtube.com/watch?v=kDczF4wBh8s&t=908s)** Wha-- Um, or maybe you really wanna dial this in. Um, but using this workflow can be really powerful.

**[15:16](https://www.youtube.com/watch?v=kDczF4wBh8s&t=916s)** Uh, our other advice of how to approach evals for voice AI is starting with this system of reviewing public benchmarks, which can be a rough dial of this is how, um, this is roughly the direction I wanna go in.

**[15:29](https://www.youtube.com/watch?v=kDczF4wBh8s&t=929s)** Then benchmarking with your own specific data. So using-- If you're like a medical company, using medical terms that you're going to be using in production to test out different transcription methods, um, et cetera.

**[15:41](https://www.youtube.com/watch?v=kDczF4wBh8s&t=941s)** Then running task-based evals, which are maybe text or very specific, um, smaller modules of your system. Again, what I talked about in self-driving is you don't necessarily need to enable every module on the car in order to test the one thing that you're trying to test.

**[15:54](https://www.youtube.com/watch?v=kDczF4wBh8s&t=954s)** And then end-to-end evals, where you're running everything at scale and pr-- um, and how it would run in production.

**[16:01](https://www.youtube.com/watch?v=kDczF4wBh8s&t=961s)** So we've done a lot of benchmarking. You should check out our benchmarking, um, on our t-t-- uh, on our website. But we try to do continuous benchmarking of what are the latest models out there.

**[16:12](https://www.youtube.com/watch?v=kDczF4wBh8s&t=972s)** But doing your own custom benchmarking is also really important. So through Coval, you can actually-- And you can also do this yourself. I just happen to have a tool that does this.

**[16:21](https://www.youtube.com/watch?v=kDczF4wBh8s&t=981s)** Um, but you can like run on your specific data because you might prefer different voices for the types of conversations that you're having, or you might h- prefer different LLMs based on your specific tasks.

**[16:33](https://www.youtube.com/watch?v=kDczF4wBh8s&t=993s)** Um, and so benchmarking each part of your voice stack is really helpful for choosing out those models, especially because voice has so many models. And then, um, building out your task evals, so starting to get a sense of baseline performance.

**[16:47](https://www.youtube.com/watch?v=kDczF4wBh8s&t=1007s)** Where are the problem areas in your voice AI application? Where are things working? Where could they be better?

**[16:53](https://www.youtube.com/watch?v=kDczF4wBh8s&t=1013s)** Um, and then creating an eval process. So this means like what kinds of continuous monitoring are we doing? What do we do when we find a bug in production from a customer?

**[17:02](https://www.youtube.com/watch?v=kDczF4wBh8s&t=1022s)** Who takes it and where do-- what test sets does it go into, so we can make sure that it doesn't happen again? How do we set up our hierarchy of test sets?

**[17:09](https://www.youtube.com/watch?v=kDczF4wBh8s&t=1029s)** Do we have test sets for specific customers that we care a lot about? Do we have types of customers that we have? Um, do we have specific workflows or features of our voice agent?

**[17:18](https://www.youtube.com/watch?v=kDczF4wBh8s&t=1038s)** Um, and then creating dashboards and processes so that you can check in on those things continuously. I think this is an underestimated piece of the process is like what is our continuous eval process versus just saying, "Does the voice agent work when I deploy it to this production-- this, uh, uh, customer on their-- during their pilot period?"

**[17:38](https://www.youtube.com/watch?v=kDczF4wBh8s&t=1058s)** Um, so yeah, always happy to talk more about tips on like what we've seen across all of the many voice systems that we've seen. But one of the reasons why we're so excited about the future of voice, and I think Quinn, um, uh, stole a little bit of this.

**[17:54](https://www.youtube.com/watch?v=kDczF4wBh8s&t=1074s)** But [laughs] Quinn, I really think that voice is the next platform. Um, so we had web, we had mobile, and I think both of these were huge platform shifts in what types of things do you expect that companies will allow you to do on those platforms?

**[18:08](https://www.youtube.com/watch?v=kDczF4wBh8s&t=1088s)** What types of work-- Where in the workflow, where in your daily live-life are you meeting the user? And I think voice is unlocking all of these new, really natural voice experiences.

**[18:18](https://www.youtube.com/watch?v=kDczF4wBh8s&t=1098s)** It doesn't mean everything you should be doing via voice, but there is really exciting potential there.

**[18:25](https://www.youtube.com/watch?v=kDczF4wBh8s&t=1105s)** And in the next three years, we think every enterprise is going to launch a voice experience. It's going to be like a mobile app where if the airline does not have a good voice experience, it's going to be like not having a good mobile app, and it will just be a, a baseline expectation.

**[18:40](https://www.youtube.com/watch?v=kDczF4wBh8s&t=1120s)** And I think users' expectations of what really amazing, magical voice AI experiences will be is just going to increase over, um, over the next few years.

**[18:51](https://www.youtube.com/watch?v=kDczF4wBh8s&t=1131s)** So we really wanna enable this future, and so we think the next gen of scalable voice AI will be built with integrated evals using Coval.

**[19:01](https://www.youtube.com/watch?v=kDczF4wBh8s&t=1141s)** And we're hiring, so we're always looking for people to join us. I think this is like s- really one of the most technically interesting fields that I have ever worked in because you get to work with every model across the stack, and there are so many different types of models, different types of problems, scalability, new frontiers of

**[19:19](https://www.youtube.com/watch?v=kDczF4wBh8s&t=1159s)** building infrastructure, and no one knows any of the answers. So it's a really exciting space. Thanks so much, everyone. [upbeat music]
