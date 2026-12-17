---
title: "Serving Voice AI at $1/hr: Open-source, LoRAs, Latency, Load Balancing - Neil Dwyer, Gabber"
video_id: "rD23-VZZHOo"
url: "https://www.youtube.com/watch?v=rD23-VZZHOo"
upload_date: "2025-07-31"
date_precision: "exact"
duration: "16:09"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3134
---

# Serving Voice AI at $1/hr: Open-source, LoRAs, Latency, Load Balancing - Neil Dwyer, Gabber

[Watch on YouTube](https://www.youtube.com/watch?v=rD23-VZZHOo) · uploaded 2025-07-31 · 16:09 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/rD23-VZZHOo-serving-voice-ai-at-1-hr-open))

## Transcript

**[00:00](https://www.youtube.com/watch?v=rD23-VZZHOo&t=0s)** [upbeat music] I'm Neil. [laughing]

**[00:15](https://www.youtube.com/watch?v=rD23-VZZHOo&t=15s)** That's, that's Jack in the, in the front there, but it's, it's just me. Um, so yeah, we're really just gonna talk about our experience, um, ho-hosting Orpheus, uh, inference, um, for our real, real-time stack.

**[00:29](https://www.youtube.com/watch?v=rD23-VZZHOo&t=29s)** So I'm Neil. Um, the CTO at a company called Gabber, a small startup. Uh, but I spent a lot of my career doing real-time media stuff, so sending audio and video around the internet.

**[00:39](https://www.youtube.com/watch?v=rD23-VZZHOo&t=39s)** Um, started at a company called Bebo, um, was ultimately acquired by Amazon, but, uh, there I was doing a lot of-- We did, like, a game streaming app, kind of like OBS.

**[00:48](https://www.youtube.com/watch?v=rD23-VZZHOo&t=48s)** Um, built, uh, a lot of the streaming infrastructure there. Built a, a ML pipeline to watch people play video games. Um, so they would watch people play "Fortnite" and put some cool effects on the screen when, when they got a kill or a victory or something.

**[01:01](https://www.youtube.com/watch?v=rD23-VZZHOo&t=61s)** Um, so spent a lot of time in, like, the GStreamer trenches and with WebRTC and RTMP and all that stuff. Um, took a detour, worked at Uber for a couple years, uh, then left that.

**[01:12](https://www.youtube.com/watch?v=rD23-VZZHOo&t=72s)** Um, did a, a multiplayer gaming, uh, startup with my brother Jack here. Um, so doing-- basically trying to bring, like, triple A style multiplayer to, to web games. So a lot of real...

**[01:22](https://www.youtube.com/watch?v=rD23-VZZHOo&t=82s)** And with voice and stuff too. So it, it's a lot of real-time media slash real-time, um, you know, simulation kind of stuff there. Um, and then, yeah, we, uh, didn't do s-super good job there and, uh, shut, shut that company down and, um, we were using LiveKit.

**[01:36](https://www.youtube.com/watch?v=rD23-VZZHOo&t=96s)** I made a LiveKit, uh, SDK, and that, uh, segued to me working at LiveKit. I think a lot of people have probably heard of LiveKit in this room. Um, and yeah, the second half of my time at LiveKit w-- I, uh, was spent doing the LiveKit Agents platform.

**[01:50](https://www.youtube.com/watch?v=rD23-VZZHOo&t=110s)** So that's like the platform that was kind of born out of, um, LiveKit's involvement with GPT Voice. Um, so yeah, wrote the first line of code on that and wor-worked on that.

**[01:58](https://www.youtube.com/watch?v=rD23-VZZHOo&t=118s)** Um, and then yeah, left LiveKit and did another startup with my brother, um, Gabber. Um, so that's what we're doing now. So Gabber is real-time f-- uh, in-infra for real-time, basically AI personas.

**[02:10](https://www.youtube.com/watch?v=rD23-VZZHOo&t=130s)** Um, so, you know, we have some core building blocks like voice, memory, um, video inputs coming soon, tool calling. Kind of like the usual suspects, I guess. But our focus is really on the consumer apps.

**[02:20](https://www.youtube.com/watch?v=rD23-VZZHOo&t=140s)** Um, you know, we, we see the enter-- like, the replacing human use cases pretty often. Um, like the call center use cases, customer support, AI SDR, that, that kind of stuff.

**[02:31](https://www.youtube.com/watch?v=rD23-VZZHOo&t=151s)** Um, but our interest is really in the, the consumer space. We think, um, these kind of like real-time synchronous AI experiences are gonna be as ubiquitous as, as websites and apps in the next kind of like two to five years.

**[02:43](https://www.youtube.com/watch?v=rD23-VZZHOo&t=163s)** So that's our focus and we-- that's how we try and differentiate in terms of opinion into our product and our SDKs and APIs and stuff. Um,

**[02:52](https://www.youtube.com/watch?v=rD23-VZZHOo&t=172s)** uh, here are some of the use cases we're seeing. Um, these are also kind of like the usual suspects. AI girlfriends was the first one. Um, that is like, uh...

**[03:00](https://www.youtube.com/watch?v=rD23-VZZHOo&t=180s)** I'll, I'll get to why that's the first one, I guess. But, um, other ones are like AI NPCs, uh, AI therapists, AI personal trainers, AI toys for kids. I think that you saw that in a couple, a couple sessions ago.

**[03:11](https://www.youtube.com/watch?v=rD23-VZZHOo&t=191s)** These use cases, like we're seeing a lot of different use cases, and I saw it at LiveKit too, and it got me really, really excited about, about this stuff.

**[03:17](https://www.youtube.com/watch?v=rD23-VZZHOo&t=197s)** But, um, AI girlfriends was, was the first one, mainly because, um, everything's so expensive. Um, uh, some, some of these voice platforms, it's, you know, end-to-end upwards of $5 an hour.

**[03:29](https://www.youtube.com/watch?v=rD23-VZZHOo&t=209s)** Uh, and that doesn't really work for like 90% of the consumer, consumer apps. Um, but AI girlfriends it works 'cause like the users are paying like, um... It's like usually like a credit system.

**[03:39](https://www.youtube.com/watch?v=rD23-VZZHOo&t=219s)** Like you buy credits, and you use the app, and it uses credit. So i- they're more comfortable with that, with that kind of spend. But most consumer use cases, they need something pretty close to free.

**[03:47](https://www.youtube.com/watch?v=rD23-VZZHOo&t=227s)** Um, so we knew that, uh-- And at the time, we were not hosting any, any voice models. We, we-- But we knew we had to. Uh, we knew that the only way to really get this to, to execute on our vision of putting these experiences everywhere, um, we had to start bringing more things in-house and running on

**[04:02](https://www.youtube.com/watch?v=rD23-VZZHOo&t=242s)** our own GPUs. Um, so at the time, open source, there weren't a lot of good open source voice models. Um, uh, there were a lot of good ones for asynchronous, uh, use cases, so generating voice slower than real-time.

**[04:15](https://www.youtube.com/watch?v=rD23-VZZHOo&t=255s)** Um, but there weren't any really good, like, real-time streaming ones until, uh, uh, Orpheus. Uh, Orpheus was the first really good one, um, that, uh, w-was kind of like ready to go.

**[04:24](https://www.youtube.com/watch?v=rD23-VZZHOo&t=264s)** So, um, Orpheus came out, and we're like, "Okay, this is our time to shine." Uh, we immediately like put it on an H100, um, hosted it, um, went viral with Jack's tweet, and, uh, got a ton of top of, top of funnel.

**[04:36](https://www.youtube.com/watch?v=rD23-VZZHOo&t=276s)** Um, and yeah, that was kind of like the starting point. It's like our, our company. There's like before Orpheus and after Orpheus, our company kind of changed.

**[04:44](https://www.youtube.com/watch?v=rD23-VZZHOo&t=284s)** Um, so a little background on what Orpheus is. Uh, it's a voice model, but it, it started as a Llama 3 billion. Um, it was trained on, uh, pre-trained on like 100,000 hours of, uh, voice, uh, data and text data as well to make sure it kept its understanding of kind of like language.

**[05:02](https://www.youtube.com/watch?v=rD23-VZZHOo&t=302s)** Uh, and, and it was trained to output audio tokens. They're called SNAC tokens, so that's another open source project, SNAC, which is a, a audio codec. Um, and so it's trained to output the 24 kHz version of, of SNAC tokens.

**[05:16](https://www.youtube.com/watch?v=rD23-VZZHOo&t=316s)** Um, those SNAC tokens are then decoded, and then you get audio. You get 24 kHz audio. Um, important thing to note here is it's about 85 SNAC tokens for one second of audio.

**[05:25](https://www.youtube.com/watch?v=rD23-VZZHOo&t=325s)** So, um, Orpheus, w-wherever you're hosting it, it has to, it has to be, uh, a, a throughput of about 85. I mean, you want like 90 to 100 tokens per second to keep up with real-time.

**[05:37](https://www.youtube.com/watch?v=rD23-VZZHOo&t=337s)** Otherwise, you get ga-gaps, obviously, in the audio, and it sounds bad. Um, other things that were important to us because we're going after the consumer use cases, um, was cloning.

**[05:47](https://www.youtube.com/watch?v=rD23-VZZHOo&t=347s)** Um, so our clones need to be emotive and, and high fidelity. Um, and one-shot cloning doesn't work that well. Um, that's more true for Orpheus 'cause it, it only had 100,000 hours of pre-trained data.

**[05:59](https://www.youtube.com/watch?v=rD23-VZZHOo&t=359s)** Um, whereas I think some of the zero-shot Emergent behavior comes out at, like, a million plus hours. So, and w-we're scrappy. I think you can tell by, like, our design here, um- [laughing] ...

**[06:09](https://www.youtube.com/watch?v=rD23-VZZHOo&t=369s)** that we're, like, pretty scrappy, right? We weren't gonna fill that gap. So,

**[06:14](https://www.youtube.com/watch?v=rD23-VZZHOo&t=374s)** um, so we went with low-rank fine-tunes for our clones. Um, so here's, uh, an example. So this is, um, a low-rank fine-tune. We have some better ones. This isn't, like, the best example, but they're customers, so I didn't wanna put it in the thing here.

**[06:25](https://www.youtube.com/watch?v=rD23-VZZHOo&t=385s)** So we just cloned Jack's voice, um, like yesterday and used 16 rank Alpha 32, basically all the projections. Um, here's the source audio. Let's see if it'll let me restart it.

**[06:34](https://www.youtube.com/watch?v=rD23-VZZHOo&t=394s)** "You forgot to pick up our child from school. Ugh! Ugh! The school called me in the middle of a meeting."

**[06:43](https://www.youtube.com/watch?v=rD23-VZZHOo&t=403s)** You-- Oops. Um, so that's the source. Uh, and then here's the result of a, of a fine-tune. So, um, let me manage expectations here. Um- [laughing] ... this wa- this was, like,

**[06:55](https://www.youtube.com/watch?v=rD23-VZZHOo&t=415s)** pretty bad data, like, 10, 10 minutes of data. You really want, like, 30 minutes. It w-- So I had to overfit, so I trained on, like, like, five epochs.

**[07:03](https://www.youtube.com/watch?v=rD23-VZZHOo&t=423s)** Um, it's pretty overfit, but y-you'll see it, like, still sounds okay.

**[07:08](https://www.youtube.com/watch?v=rD23-VZZHOo&t=428s)** "Hey, ha, how are you? I'm kind of sick." This is a longer generation. Let's see if it sounds okay.

**[07:18](https://www.youtube.com/watch?v=rD23-VZZHOo&t=438s)** Yeah. So it's not bad. Um, but, you know, I sp- my whole life, or most of my... I'm the older brother, so most of my life, so I know his voice very well.

**[07:25](https://www.youtube.com/watch?v=rD23-VZZHOo&t=445s)** Um, so- [laughing] ... so it's jar- it's jarring to me, but, um, cool, cool thing is, like, yeah, it's trained to do these tokens, which is important for consumer. Um, uh, so, and it's pretty emotive.

**[07:35](https://www.youtube.com/watch?v=rD23-VZZHOo&t=455s)** Like, when it said, "I'm kinda sick," it sounded pretty sad, so it picks up on the language cues as well.

**[07:41](https://www.youtube.com/watch?v=rD23-VZZHOo&t=461s)** Um, other thing that's really important, obviously, for all voice use cases, not just, um, not just consumer, is latency. Um, so there, there's four things that really affect latency.

**[07:52](https://www.youtube.com/watch?v=rD23-VZZHOo&t=472s)** Uh, time to first token is, is one of them. Um, tokens per second is one of them. Um,

**[07:58](https://www.youtube.com/watch?v=rD23-VZZHOo&t=478s)** I'll get into why that is later. Um, but what we found and network latency is another one. But we found the, the most, uh, biggest cause of latency was what we're calling head-of-line silence.

**[08:09](https://www.youtube.com/watch?v=rD23-VZZHOo&t=489s)** Um, this is somewhat specific to the Orpheus model. This isn't gonna be true for all models. Um,

**[08:15](https://www.youtube.com/watch?v=rD23-VZZHOo&t=495s)** but head-of-line silence is basically that, uh, some-somewhere in the fine-tune of Orpheus, um, the data had a lot of silence at the beginning, um, because it was voice actors that they hired, and they train, they, and they, like, took those scripts and train, fine-tune a model from it.

**[08:30](https://www.youtube.com/watch?v=rD23-VZZHOo&t=510s)** Um, so this is, like, the default Orpheus voice, uh, or one of the ones that came with it called Tara, and it has 600 milliseconds of latency at the beginning.

**[08:38](https://www.youtube.com/watch?v=rD23-VZZHOo&t=518s)** And they, they probably had other good reasons for, like, adding silence at the beginning, um, uh, but this is a lot, right? So six-600 milliseconds of silence. Um, we actually found that...

**[08:49](https://www.youtube.com/watch?v=rD23-VZZHOo&t=529s)** Oh, so 600 milliseconds of silence, we're running on L40S machines, uh, as of now. Um, they can do about 100 tokens a second. So 600 milliseconds is, uh, almost half a second of, of silence.

**[09:02](https://www.youtube.com/watch?v=rD23-VZZHOo&t=542s)** So even-- We're, we are filtering out the silence. Like, we're not just playing that audio back to the user. But because it takes a while to generate those tokens, we're adding, like, basically half a second of, of latency just on the, on wasted compute pretty much.

**[09:15](https://www.youtube.com/watch?v=rD23-VZZHOo&t=555s)** Um, so yeah, even filtering out the silence, you're only, like, saving 10% there 'cause you're just barely faster than real-time. Um, we're scrappy again, so we're running on L40S.

**[09:24](https://www.youtube.com/watch?v=rD23-VZZHOo&t=564s)** Um, but what we found was interesting is that we could actually just fine-tune the silence away. So, um, this is an example of a clone that we did, a LoRA fine-tune of a customer's clone, and the latency is, is basically, like, 100 milliseconds, like P50.

**[09:38](https://www.youtube.com/watch?v=rD23-VZZHOo&t=578s)** Um, so much better, like half a second basically for free.

**[09:43](https://www.youtube.com/watch?v=rD23-VZZHOo&t=583s)** Uh, and that matters, uh, because these real-time... You, you kinda have a latency budget on the, on the real-time application. So the way these work is y-you know, the human talks, and then at some point you decide, um, is the human done talking?

**[09:55](https://www.youtube.com/watch?v=rD23-VZZHOo&t=595s)** Those models are not perfect, so you typically add, like, a snooze period at the end of that. But during that snooze period, you can still do work. Um, so what we do is we kick off the LLM.

**[10:05](https://www.youtube.com/watch?v=rD23-VZZHOo&t=605s)** Um, the way we have our Orpheus stack set up is we start generating audio after two sentences, um, or if it's done, but two sentences typically, uh, which gives it enough context to, like, capture the emotions.

**[10:17](https://www.youtube.com/watch?v=rD23-VZZHOo&t=617s)** Um, so all that to say is if we generate the first audio packet within that snooze period, then we're kind of, like, in the money on, on latency, in our latency budget.

**[10:25](https://www.youtube.com/watch?v=rD23-VZZHOo&t=625s)** Um, now these end-pointing models are gonna get better, so you know, that snooze period's gonna go down to, like, half a second to a second is probably, like, the sweet spot.

**[10:32](https://www.youtube.com/watch?v=rD23-VZZHOo&t=632s)** But one and a half seconds is, um, kind of the threshold, I think, for... A-anything above that sounds pretty bad. Um, and anything kind of equal to or below that is, like, acceptable.

**[10:42](https://www.youtube.com/watch?v=rD23-VZZHOo&t=642s)** Um, so yeah, that half a second mattered a lot 'cause it gives our LLM more time to, um, create tokens, and because we're letting customers bring their own LLMs, um, we're, it's somewhat out of our control.

**[10:55](https://www.youtube.com/watch?v=rD23-VZZHOo&t=655s)** Um, so the next big category here is infrastructure. Um, again, we're, we're scrappy, so we really needed, uh, s-something that, um, was robust and, uh, not too complicated. Um, and we needed batch inference.

**[11:08](https://www.youtube.com/watch?v=rD23-VZZHOo&t=668s)** So we needed batch inf-inference obviously to save money, so we need to run, um, multiple, uh, generations on the, in the same batch or in the, on the same GPU concurrently.

**[11:18](https://www.youtube.com/watch?v=rD23-VZZHOo&t=678s)** And we also needed multiple LoRAs, uh, to be running in the same batch on the same GPU. Um, and we wanted one load balancer in front of everything. We're spinning up multiple different models for different languages.

**[11:28](https://www.youtube.com/watch?v=rD23-VZZHOo&t=688s)** So we all, all wanted this to sort of be like a black box that just sort of worked. Um,

**[11:33](https://www.youtube.com/watch?v=rD23-VZZHOo&t=693s)** uh, so vLLM to the rescue. It supports all those things. Um, so vLLM, um, can do batch inference with LoRAs, which is really, really awesome. Um, this is-- Unfortunately, the FP16 model was slower than real-time on an L40S.

**[11:49](https://www.youtube.com/watch?v=rD23-VZZHOo&t=709s)** It worked on an H100, but it was slower than real-time. But again, vLLM to the rescue. Um, they support FP8 dynamic quantization, which requires basically zero work. Um, it just works automatically.

**[12:01](https://www.youtube.com/watch?v=rD23-VZZHOo&t=721s)** It does all the, um, scaling and everything automatically, so you don't have to, like, train the calibration data into, uh, uh, your own quant. It just works, um, and it's amazing.

**[12:12](https://www.youtube.com/watch?v=rD23-VZZHOo&t=732s)** So that brought us up to 105 tokens a second on the non-fine-tune, uh, voices and 95 tokens a second on the LoRA.

**[12:21](https://www.youtube.com/watch?v=rD23-VZZHOo&t=741s)** Uh, voices with a batch of 10, um, which it, we're, yeah, well, well in the money, uh, in terms of margins and things like that. So that's nice. Um, part of the infrastructure is, is of course load balancing.

**[12:32](https://www.youtube.com/watch?v=rD23-VZZHOo&t=752s)** Um, so, you know, LoRAs are, depending on what your hyperparameters are, uh, they're between 100 and 200 megabytes. Um, so you wanna make sure you end up on a server that has a LoRA in memory and, and, and things like that.

**[12:45](https://www.youtube.com/watch?v=rD23-VZZHOo&t=765s)** We also wanted to support, um... So that's where, like, sticky session comes in here. Um, uh, and yeah, latency low, I guess. Um, but we also wanted to support streaming input, um, uh, mainly because the LLM often, you know, might not be done by the time you wanna start producing audio.

**[13:02](https://www.youtube.com/watch?v=rD23-VZZHOo&t=782s)** But we also wanted to support arbitrarily long, um, generations, so, like, storytelling, things like that. Um, so we, we have, um... So that, that's another reason why, uh, it, I guess, this load balancing problem is interesting 'cause you wanna make sure you end up on the same GPU a-across the whole session.

**[13:19](https://www.youtube.com/watch?v=rD23-VZZHOo&t=799s)** Uh, so we went with, uh, pretty much, like, a by-the-book consistent hash ring setup. Um, so if you've seen hash rings before, this is not that interesting. But basically, the way it works is you hash the servers, um, multiple times.

**[13:31](https://www.youtube.com/watch?v=rD23-VZZHOo&t=811s)** So you want it called virtual nodes, so it distributes around this hash ring. Um, and then when a LoRA w- you know, generation starts, you hash that with the same hashing algorithm.

**[13:40](https://www.youtube.com/watch?v=rD23-VZZHOo&t=820s)** You pick the nearest server to that, and it just works. And re- and the reason this is chosen is 'cause you can, like, remove a server, and it, it doesn't, um, re- re-load balance, like, everything.

**[13:50](https://www.youtube.com/watch?v=rD23-VZZHOo&t=830s)** It just, only a few, um, I guess, migrations are needed. Um, the other nice thing about this strategy is if a clone gets very popular, um, it's pretty easy to handle that.

**[14:02](https://www.youtube.com/watch?v=rD23-VZZHOo&t=842s)** You can just, uh, append, um, to the LoRA. So you can just-- The more popular a LoRA is, you can just add it to more servers and upscale and down-scale that, uh, very elegantly without really a ton of engineering work.

**[14:15](https://www.youtube.com/watch?v=rD23-VZZHOo&t=855s)** Um, so yeah, at the high level, it looks something like this. Um, we have our WebRTC backend that kinda, like, terminates the client connections. Then we use WebSockets, um, to our GPUs, and then the GPUs are talking to Redis.

**[14:28](https://www.youtube.com/watch?v=rD23-VZZHOo&t=868s)** Redis is not the best, um, the best choice, uh, but if we scale beyond needing Redis, uh, for this kinda thing, um, we can just solve that with piles of money, I guess.

**[14:39](https://www.youtube.com/watch?v=rD23-VZZHOo&t=879s)** Um, but yeah, the way it works here is you, uh, start a session. Uh, the WebRTC backend just connects to any GPU. Then it asks, uh, Redis, "Hey, what GPU is this request supposed to be on?"

**[14:51](https://www.youtube.com/watch?v=rD23-VZZHOo&t=891s)** And then it just proxies it with another TCP connection to the correct GPU, um, which is fine 'cause these GPUs are in the same data center, private networking. Um, so low latency TCP, that's totally fine with-within the same network.

**[15:03](https://www.youtube.com/watch?v=rD23-VZZHOo&t=903s)** Um, so that's, that's pretty much it. I mean, the conclusion here is, you know, we're, we're pretty scrappy. Um, and we were able to host voice models on GPUs and handle that infrastructure, so you can too.

**[15:16](https://www.youtube.com/watch?v=rD23-VZZHOo&t=916s)** Um, open source is there. And, um, yeah, it-- I think it's gonna unlock a, a ton of cool use cases. Um, shout-outs. Uh, shout out swyx. Um, he's a supporter of ours, um, and obviously put, put this on or half, half of, half of it, I guess.

**[15:31](https://www.youtube.com/watch?v=rD23-VZZHOo&t=931s)** But, uh, swyx is awesome. We love him. Um, Canopy La-Labs, uh, who created Orpheus. Um, haven't met them. Would love to if they're here. Um, uh, and then just free open source software in general, like Canopy Labs is built on Llama, which is...

**[15:44](https://www.youtube.com/watch?v=rD23-VZZHOo&t=944s)** And, and SNAC. So it's this whole ecosystem is greater than the sum of its parts, I guess. And, um, LiveKit. We're LiveKit, uh, alums, so, uh, love, love those guys.

**[15:53](https://www.youtube.com/watch?v=rD23-VZZHOo&t=953s)** And we're-- Our WebRTC infra is, is built on them. Um, and then vLLM, uh, um, notable open source project.

**[16:02](https://www.youtube.com/watch?v=rD23-VZZHOo&t=962s)** And yeah, that's it. [outro music]
