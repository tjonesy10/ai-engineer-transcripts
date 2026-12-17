---
title: "Engineering voice agents: Latency, quality, and scale — Rishabh Bhargava, Together AI"
video_id: "N7b1PJc7SFc"
url: "https://www.youtube.com/watch?v=N7b1PJc7SFc"
upload_date: "2026-05-31"
date_precision: "exact"
duration: "24:35"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4706
---

# Engineering voice agents: Latency, quality, and scale — Rishabh Bhargava, Together AI

[Watch on YouTube](https://www.youtube.com/watch?v=N7b1PJc7SFc) · uploaded 2026-05-31 · 24:35 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/N7b1PJc7SFc-engineering-voice-agents-latency-quality-scale))

## Transcript

**[00:00](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=0s)** [on hold music] All right. Well, folks, thanks for being here.

**[00:16](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=16s)** Excited to chat more about how to engineer voice agents, you know, high quality, low latency at scale. First, maybe a little bit about me. My name is Rishabh. Uh, I work at a company called Together AI.

**[00:26](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=26s)** I lead the voice AI team there. Uh, prior to Together, I was the co-founder, CEO of a company called Refuel that was acquired by Together last year. But generally, been building AI and machine learning infrastructure for about a decade.

**[00:38](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=38s)** Um, for folks who maybe don't know about Together, Together is building the AI native cloud. What that really means is for companies that are looking to train models and need access to reliable compute, or you want to do inference at scale, uh, we're probably a very good fit for you.

**[00:52](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=52s)** Uh, we work with... You know, there's a million-plus developers. We closely work with hundreds of companies and, you know, very proud to be working with companies like Cursor and Decagon.

**[01:01](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=61s)** Okay, here is the agenda for today. So we're gonna first talk about, you know, why are we talking about voice, although the previous speaker alluded to a lot of interesting things that he's doing with voice.

**[01:11](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=71s)** But why does voice really matter? What does it actually take to build voice agents at scale? What are the challenges? We'll talk about this pipeline architecture, which is becoming the dominant way to build agents in production today.

**[01:22](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=82s)** Um, we'll go a little-- we'll deep dive a little bit. We'll look at all the components. We'll look at the system and trade-offs. And then finally, we'll chat about maybe what might be the next generation of building voice agents in the coming months and years.

**[01:34](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=94s)** Okay, so starting with why voice matters. Well,

**[01:38](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=98s)** there's billions of phone calls a year that are still handled by humans. I am pretty sure all of us have the experience of calling customer support, asking about the status of our order, looking to change the reservation.

**[01:50](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=110s)** We've also probably had the experience of calling a doctor's office because we've got to g- book an appointment for ourself or a loved one, and pretty much everybody here probably has had the experience of being on hold.

**[02:00](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=120s)** Now, it would be amazing for AI agents to be able to handle some of these calls for us. But really, one of the more exciting directions is, frankly, voice is just this brand-new interface to interact with systems and computers.

**[02:13](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=133s)** Look, humans, we learn how to talk before we learn how to read, right? So this comes very naturally to us. And obviously, we're seeing this with ChatGPT's advanced voice mode, and we're seeing this with folks who are starting to directly talk to Cursor, talk to Claude Code in order to get their work done.

**[02:30](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=150s)** And this is, frankly, just the beginning. And one of the exciting pieces of 2026 is, you know, building these rich, high-quality conversations. This is not the domain of science fiction or research anymore.

**[02:42](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=162s)** This is primarily an engineering problem today. Now, why is it hard? Well, there's a few things that you've got to solve first. First, building voice AI and building voice agents, this has to be real-time.

**[02:55](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=175s)** You know, when humans are having a conversation, we respond to each other's cues in something like three hundred milliseconds. And so if you're talking to an AI and it's taking more than five hundred milliseconds to respond, you'll start to notice.

**[03:08](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=188s)** If it takes a second, if it takes two seconds, people will just hang up. So you've got to get latency down. The next thing that matters is you want it to be a reasonably smart call.

**[03:19](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=199s)** You want to get the work, the job done. And so for real-world complex workflows, you know, the instructions are complicated. Uh, there's a lot of ambiguity. Uh, you have to be good at tool calling because that's the way you give agents access to the real world.

**[03:34](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=214s)** So you have a baseline level of intelligence that you've got to meet. The third piece that you've got to solve for is the voice has to be natural enough.

**[03:41](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=221s)** It has to sound pleasant enough. Um, and this means a lot of different things. It means, you know, can it talk to you in your own language with the right accent, potentially?

**[03:49](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=229s)** Uh, can it pronounce your name? Can it deliver the right emotion that is needed for a particular situation? A lot of the things fall into that bucket. And finally, you know, you could stitch together like a nice demo with one person calling, but what happens when you're doing a hundred calls, a thousand calls, ten thousand calls concurrently?

**[04:08](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=248s)** Reliability really starts to matter. And this is an and problem. You have to solve every single one of them at the same time, or you're gonna be in a little bit of a trouble.

**[04:20](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=260s)** So at least today, the dominant way of building these voice agents is this pipeline architecture or this cascading architecture, which attempts to solve all of the problems that I outlined earlier.

**[04:32](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=272s)** Now, there's a few boxes that are going on, but you know, conceptually, it's relatively simple to understand, which is audio chunks from an end user that are being streamed in, potentially to an agent orchestrator, something like a Pipecat or LiveKit or something that is homegrown.

**[04:46](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=286s)** And then essentially, this audio is being fed into a speech-to-text system that converts it into text. That's being fed into an LLM that then decides, do I do a tool call?

**[04:55](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=295s)** What is the output? Produces text that is then fed into a text-to-speech model, which starts to produce audio chunks that are then streamed back to the end user. So that's a rough architecture.

**[05:06](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=306s)** Uh, let's maybe look at like each of the components, uh, one by one, the components that matter here. The first is speech-to-text, you know, very much like the ears of your agent here.

**[05:17](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=317s)** Um, the, the performance metrics that matter here, the first is quality, word error rate. Now, you know, depending on use case, the numbers might look different, but state-of-the-art models are typically in the six percent word error rate on open benchmarks.

**[05:30](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=330s)** What that really means is the transcript that is produced by your model, comparing it with a reference transcript, that six percent of words have an error in them. Now, you can imagine why this might matter, right?

**[05:41](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=341s)** Because if you don't get the transcript right, you don't get somebody's name right, you don't get the name of, let's say, a drug right, essentially, there's no way to fix this.

**[05:50](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=350s)** Your LLM will make the-- will carry forward the mistake. The TTS model will carry forward the mistake. So you have to get it right for the important keywords. And then the second metric that matters often, which is latency-driven, is time to complete a transcript.

**[06:03](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=363s)** The way to understand this is when somebody completes an utterance, they stop speaking, how many milliseconds does it take for you to complete the transcript and have that be ready for the LLM?

**[06:13](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=373s)** And so as an example, for some of the models that we run on Together, where we get sort of consistently P90 of like a hundred milliseconds, which is pretty fast.

**[06:22](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=382s)** Aside from just raw performance, there's a few other capabilities that matter. Turn detection, very important, still somewhat unsolved problem. Frankly, that could be a twenty-minute talk in itself. But really the best way to understand this is you've got people who are, you know, they're talking, maybe they pause for a second.

**[06:38](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=398s)** But do you actually know, does that pause mean their turn has ended? Are they gonna continue talking? Because really the last thing that you want here is for you to-- for the agent to start, you know, sending audio back and talking at this person even though their turn hasn't ended.

**[06:53](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=413s)** We don't enjoy this in human conversations, and we will certainly not enjoy this in AI conversations.

**[06:59](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=419s)** Depending on who your customers are, language matters, and so being able to do this for a wide variety of language and getting it right there, it's important. And the final piece that I'll mention, this is somewhat new, is, um, we're sort-- also starting to see architectures, model architectures that are streaming native.

**[07:16](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=436s)** Um, a little sidebar, we won't spend too much time on this, but there's an architectural evolution for speech-to-text models that is in progress, which is going from batch models to stream models.

**[07:26](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=446s)** Whisper is the sort of canonical model, came out a few years ago. Um, it was trained on thirty-second audio clips. Uh, thirty seconds is way too much. You can't wait thirty seconds to start to do transcription.

**[07:37](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=457s)** So people have had to build all sorts of complicated logic around models like Whisper to do chunking and to pad it with silences, and then they make multiple calls, stitch that together to produce the final transcript in st- in streaming mode.

**[07:50](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=470s)** But recently, and this is a fairly new model from the NVIDIA team, instead you have the encoder, uh, of the model have two interesting characteristics. The first is it's trained with different amounts of look-ahead time, so it only looks at perhaps eighty millisecond or maybe up to a second of audio instead of thirty seconds.

**[08:08](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=488s)** Um, and it's also able to cache these activations so that as you kind of make small steps, uh, in audio frames, you're actually only doing the heavy computation once.

**[08:17](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=497s)** So again, uh, just kinda stepping out, but, you know, it's an interesting direction that we're seeing to be able to handle streaming conversations for these voice agent use cases.

**[08:27](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=507s)** Okay, so that's speech-to-text. Uh, jumping into the next part of the pipeline, which is LLMs, you know, very much the brains of, of your agent. Um, the performance metric that matters here first and foremost is streaming latency.

**[08:40](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=520s)** And so, you know, TTFT is the metric here. And a rough kind of, uh, you know, metric is like it would-- it's usually pretty good if you can get to three hundred milliseconds of TTFT, um, because, you know, you want to start producing tokens, start feeding that into the TTS model as fast as possible.

**[08:57](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=537s)** That number, two hundred to three hundred millisecond, has implications for what models you can use. And so a good size model typically ends up being in this eight to thirty billion range.

**[09:06](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=546s)** Uh, if you go any bigger, uh, you'll burn through your latency budgets. If you go too small, that has implications for the intelligence of the model and frankly, the tool calling that is needed, which are both pretty critical if you want to build a voice agent that does meaningful stuff in the world.

**[09:24](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=564s)** Okay, text-to-speech. This is very much, you know, the voice of your agent. There's a few interesting things on, uh, um, on sort of performance and capabilities. Performance, again, you know, the trend continues.

**[09:34](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=574s)** What is the time to first audio, right? As you get a transcript, how long does it take to produce the first audio chunk that can start be, start to be streamed back?

**[09:43](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=583s)** And aside from TTFA, um, what does the real-time factor look like? Real-time factor is, and this is generally the case for most TTS models, but what it means is how much, um, how much audio can you produce in certain number of seconds of processing time.

**[09:58](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=598s)** So if you can produce ten seconds of audio in five seconds, your, your RTF is point five. And so you typically want that to be less than one so that you're not buffering.

**[10:07](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=607s)** Um, quality is one of the hard ones with TTS because, you know, there are some objective measures, but frankly, nothing quite beats listening to audio samples for the models, for the voices that you care about, and getting a feel for is this the right, uh, experience that you want your end customers to have.

**[10:26](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=626s)** Some of the other capabilities, you know, it's, you know, naturalness across a different, a number of different voices, being able to pronounce things exactly right, whether it's, you know, customer names, whether it's product names, um, being able to have some amount of control over emotions.

**[10:42](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=642s)** And so you might see TTS models that allow you to add these different little tags which says, you know, this is happy or angry or sad, and it's the start, but these models are getting pretty good, uh, at emotional control.

**[10:53](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=653s)** And of course, coverage over language continues to matter.

**[10:57](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=657s)** Okay, so those are the main components. But just to kind of zoom out a little bit, you know, this is still-- all of these components are part of this larger architecture, which is multiple models, uh, being, being orchestrated.

**[11:10](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=670s)** And so the-- there's a few things that we should always kind of keep in mind, which is first, you know, there's a latency and cost budget across these models that we're thinking about.

**[11:19](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=679s)** A rough rubric is the LLM is going to take up a majority of it, followed by TTS, followed by speech-to-text, both from a latency and a cost perspective. Um, and so again, just kind of rough, uh, rules to kind of think about.

**[11:32](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=692s)** And one piece that we didn't mention, and we'll come back to this in a second, is so far a lot of the, the numbers that we're looking at is just engine latency.

**[11:40](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=700s)** How much time does it take the model to produce an output? But actually, when you're calling models that might be sitting in different data centers, there's network latency as well, and that starts to have an impact.

**[11:50](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=710s)** But again, we'll come to that in, um, in one more slide.

**[11:55](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=715s)** Autoscaling is also, you know, somewhat interesting and tricky to get right for, for agent systems. Of course, you wanna be doing autoscaling to scale up as demand goes up, scale down.

**[12:05](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=725s)** Potentially, you know, night times or weekends, you want to scale down seamlessly. Um- Scaling up, you know, uh, what we've typically seen is people are much more aggressive about scaling up because the last thing you want is, you know, requests to be slowed down or backed up.

**[12:18](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=738s)** So you typically might autoscale earlier than you might do with somewhat more asynchronous systems. And scaling down is also tricky because you might actually have these stateful long-lived connections to your models, and so you can't just arbitrarily kill a pod.

**[12:33](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=753s)** You might want to wait for conversations to kind of fully finish. So some interesting nuances with autoscaling.

**[12:39](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=759s)** And finally, you know, it's like, you know, global deployments are important because you want your models, uh, you want your system to be as close to your end users to shave off latency as much as possible.

**[12:49](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=769s)** And of course, you know, if you're building sort of models in Europe or in places where residency matters, you want to be making sure that you have the ability to deploy wherever you, uh, we absolutely need.

**[13:01](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=781s)** I know I referenced colocation, um, but here's one way to kind of understand this problem. So the chart on the left-hand side, this is very much, you know, a very optimized, uh, sort of system where you're doing a pretty good job with your speech-to-text and text-to-speech and LLM models, where the engine latency is in exactly the right

**[13:21](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=801s)** ballpark. You're doing a hundred to two hundred milliseconds of time to first token or audio. But you might actually end up having your models being sufficiently far away from your agent orchestrator that it's taking seventy-five milliseconds of network latency.

**[13:36](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=816s)** Seventy-five milliseconds is really not that much. Like, you know, even in, I think like, you know, U.S. West to Europe would certainly be seventy-five milliseconds, but, you know, depending on networking, it can be much higher as well.

**[13:48](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=828s)** And so an interesting kind of direction that we're seeing folks go is, how can you colocate all your models and potentially your agent orchestrator to either be in the same data center or be very, very close to each other?

**[14:01](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=841s)** How can you get them literally in the same building? Because that drop from seventy-five milliseconds to five basically gets you a thirty percent reduction in already a fairly optimized voice agent setup, right?

**[14:13](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=853s)** So some of these things, um, especially again, with real-time systems, uh, is just pretty important to have like fairly deep observability and, you know, every ten milliseconds matters.

**[14:24](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=864s)** Okay. So hopefully that's an interesting picture on sort of this pipeline architecture. Um, but that's not the only way people do it. One of the other kind of directions that is becoming interesting is a pure speech-to-speech model.

**[14:38](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=878s)** And so instead of having speech-to-text followed by LLM, followed by text-to-speech, where you're sort of coordinating and orchestrating across a number of different models, um, it's just way simpler if you could have a pure speech-to-speech model that still is responsible for function calling, um, still handles all the complicated instructions, uh, but just a single model doing it.

**[14:59](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=899s)** And of course, you know, for folks who've played around with OpenAI's Realtime API, they have a single model behind the scenes. Uh, NVIDIA recently launched a model called VoiceChat, again, very similar ideas.

**[15:10](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=910s)** The reason why most of these models are not used in production too much is because they h- they still have trouble with instruction following and tool calling. So, you know, the real-world experience often looks like you'll try them, um, and then you'll spend a lot of time just prompt engineering and hoping to kind of fix issues and,

**[15:27](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=927s)** you know, eventually move to a pipeline architecture. But as these models get better, which I'm confident they will, um, it has some pretty incredible benefits because suddenly you don't lose anything about the nuances of speech when that speech is getting converted into text.

**[15:44](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=944s)** So the model will natively understand what was the tone, what was the emotion, uh, was the user hesitant. That, that stuff will still remain with the model to make the next kind of decision.

**[15:55](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=955s)** And this type of model also allows for, um, sort of more full duplex comm-- like communication, which basically means that the model can start producing audio while it's still receiving audio.

**[16:06](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=966s)** And this means that, you know, as you're-- as a customer is talking to this model, you can backchannel. You can say, you know, "I see," or "Uh-huh," like similar to what a human conversation would look like.

**[16:15](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=975s)** And these models become much better at handling interruptions and barge-ins, which again, with the pipeline architecture, you have to do a lot more complicated engineering workaround. So, um,

**[16:27](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=987s)** hopefully this kind of points in the direction of like, you know, what might be coming in the future. But frankly, we have a lot of engineering work ahead for all of these kind of voice interfaces that still have to be built.

**[16:37](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=997s)** Um, if you want to learn more about what Together does, you know, uh, here are a couple of links. We're hiring. We also have a booth G1 downstairs. Um, happy to chat more and happy to answer questions. [applause]

**[16:56](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1016s)** Um, for voice-to-function calling use cases, what sort of, um, evals do you use? And then what score do you need to get on those evals in order to have something that's good enough for production?

**[17:08](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1028s)** Um, that's-- Like the classic answer is like, it depends, y- you know. But, um, I think in terms of evals, like, you know, there's of, of course, like component-by-component evals.

**[17:18](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1038s)** So if we're talking about sort of like the pipeline architecture, um, and assuming that speech-to-text is good, text-to-speech is good, and the only thing that we're caring about is sort of function calling or tool calling evals on the LLM, then it's very similar to how one might do evals for tool calling for LLMs broadly.

**[17:34](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1054s)** Which is, you know, was the, um, uh, was the tool call correct? Was the output actually parsable? There's a bunch of those. One would imagine that, you know, you'd want the, uh, the tool call structure to at least be very close to a hundred percent.

**[17:47](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1067s)** Uh, um, and then the correctness, again, it depends a little bit on what does the use case kind of eventually demand. One of the other things that we are seeing is especially to get around-- to make models better at tool calling, and because we have to stay within that LLM budget of like, you know, the models have

**[18:04](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1084s)** to be relatively small, we do see customers fine-tune smaller LLMs with their kind of use case specific data so that they can get tool calling quality to go up while remaining a model that is relatively small

**[18:21](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1101s)** Um, sorry.

**[18:22](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1102s)** Yeah.

**[18:23](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1103s)** When you mentioned about colocation, so in that, what I understand from that is you're using-- you're decreasing the latency, network latency.

**[18:31](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1111s)** Yeah. Um, it's literally because the, the machines are closer to each other. So in a-

**[18:36](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1116s)** What does that mean in like, uh, if I'm using cloud providers or...

**[18:39](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1119s)** Uh, good question. So for example, um, uh, you know, let's say you're using-- let's say you're building a voice agent here in London, right? You have servers here, but you're using perhaps OpenAI's models for the LLM.

**[18:52](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1132s)** And now odds are that OpenAI servers might be somewhere in the US. So literally, the data has the-- the network hop has to be from your server here all the way there and back.

**[19:02](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1142s)** Uh, instead, if you had-- if you were able to run, let's say, an open source model in the data center that you're running, uh, your voice agent, now it's basically gonna be intra, uh, sort of, uh, d-- like, uh, the data center rather than going, um, let's say, over the Atlantic.

**[19:17](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1157s)** That's one way to kind of think about like... And just distance literally kind of like has that big of an impact, aside from other kind of networking related concerns.

**[19:25](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1165s)** Cool. Thank you.

**[19:27](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1167s)** Yes.

**[19:28](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1168s)** Uh, one more question. Um, so we've had, uh, uh, when trying these voice pipelines issue that we had to introduce some guardrailing. So like let's say we have classifier model in between, uh, which just checks that the model is not offering eight percent discount, which is not, uh, which is not, uh, authorized to do.

**[19:46](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1186s)** Um, how does it fit into the pipeline-

**[19:49](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1189s)** Yeah

**[19:50](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1190s)** ... and how you do that without compromising the latency and the, the experience?

**[19:55](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1195s)** Yeah, it's a great question. So, uh, you know, the question is like, what if we have other models like guardrail models or other classifiers in the mix? How does this fit into this architecture?

**[20:04](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1204s)** Uh, you're absolutely right. Like this is the most kind of basic reference architecture that one might have. But in many production settings, there's actually multiple models that might be in the mix.

**[20:14](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1214s)** The guardrail or the classifier, we definitely see people kind of like start to introduce that right before the main LLM as well, because maybe you want to check, is this something that, um, something that goes to an LLM that handles refunds versus something that handles order tracking, perhaps.

**[20:28](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1228s)** And so you might have a classifier there. Guardrails at the end of the LLM generation before you produce a response, that also makes sense. And so often this ends up growing as the, um, as the sort of like scope of what you're hoping to achieve grows.

**[20:42](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1242s)** Um, and it puts real pressure on sort of like latency concerns and so forth. So, you know, no easy answers except that it becomes, you know, one more or two more components to think about, have very clear sort of guidelines and SLAs on, you know, how much budget can you really kind of associate with them, and then

**[20:58](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1258s)** sort of independently scaling them as needed. But unfortunately, no, no easy answers.

**[21:04](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1264s)** Yeah. Especially because when you have things like, uh, like the a- the agent already-

**[21:09](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1269s)** Yeah

**[21:09](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1269s)** ... answered with an answer which was already not what something it should be, but the classifier, the guardrails for example-

**[21:15](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1275s)** Yeah

**[21:15](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1275s)** ... catches later, you can't take back things that are spoken. You might have to do something, "Hey, sorry, I shouldn't have said that. Uh, I need to revoke that," or something.

**[21:23](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1283s)** So this is really a problem I see there.

**[21:25](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1285s)** Yeah. I, I think that's spot on. Like catching all of those before the TTS model gets invoked is, is certainly important. Uh, one of the other things, patterns that at least like we've seen is sort of this thinker talker pattern, where you might have a small LLM that is handling, um, all of the conversation.

**[21:42](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1302s)** And so as it gets sort of, uh, text from speech-to-text, it produces a response, and the response might look like, "Let me think about it," or, "Let me get back to you."

**[21:50](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1310s)** And then it basically issues one big tool-- one tool call to a much bigger model that then has, you know, much, you know, has better instructions, has all the tools associated, maybe more guardrails.

**[22:01](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1321s)** And then it produces a much cleaner response that, y- you know, the, the model is much more-- the, the architecture is like, you know, you're much more comfortable with.

**[22:08](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1328s)** And so that gets fed into the TTS model, uh, to produce a response. But, you know, in some ways, this is kind of the-- this is the kind of beauty of like all of these architectures is, you know, the components are, you know, you can-- you'll only add components, and so it kind of, you know, pushes more

**[22:23](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1343s)** on, um, sort of reliability, having like, you know, sort of detailed kind of observability on every single component.

**[22:32](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1352s)** Yes.

**[22:34](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1354s)** Hi. Um, I think I, I was just, um, curious about the, the upcoming voice-to-voice, uh, conversations coming out. And I know that this is upcoming, but, um, at the end of the day, all the surrounding infrastructure that we have in the, you know, through Trump, while we have the conversational systems now and now, I guess, with the,

**[22:53](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1373s)** um, pipeline approach, uh, how do we-- like how do you do evals in that model and observability? Like we still need to transcribe everything.

**[23:02](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1382s)** Yeah. Uh, very good question. So how does sort of observability, logging, evals change? Um, so i- in some ways-- so some parts of it can still remain the same.

**[23:13](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1393s)** So sometimes what you might have is, aside from pure speech-to-speech, you might actually have a, a, a transcription model that is running so that you can at least seeing the transcription, uh, at the same time as the audio is being generated.

**[23:24](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1404s)** So that gives you some amount of auditability in terms of what audio is coming in and what audio is being produced. But yes, you know, some evals are going to change.

**[23:33](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1413s)** There is no, um, there's no sort of real concept of sort of text-to-speech anymore. There's no concept of pure kind of text-to-text here anymore. And so the evals become much more full duplex kind of conversation evals, which is like a much longer conversation and then, you know, evals and metrics, uh, that are sort of focused on that

**[23:51](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1431s)** entire conversation.

**[23:53](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1433s)** Right. But what I mean is like, is the nature of those models like able to, uh, output the correct respects of the, the conversation in a way that you can evaluate?

**[24:02](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1442s)** Is it that native to API or is that something that you do on top?

**[24:06](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1446s)** Typically, a lot of the eval stuff would happen on top, on top of the base kind of inference API.

**[24:12](https://www.youtube.com/watch?v=N7b1PJc7SFc&t=1452s)** I think, I think we're running out of time, but... Okay. Um, well, thank you everybody for the-- for, for being here. [clapping] [upbeat music]
