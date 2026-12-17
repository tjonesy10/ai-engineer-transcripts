---
title: "Optimizing inference for voice models in production - Philip Kiely, Baseten"
video_id: "gmTHs5T_YAE"
url: "https://www.youtube.com/watch?v=gmTHs5T_YAE"
upload_date: "2025-07-01"
date_precision: "exact"
duration: "15:13"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2852
---

# Optimizing inference for voice models in production - Philip Kiely, Baseten

[Watch on YouTube](https://www.youtube.com/watch?v=gmTHs5T_YAE) · uploaded 2025-07-01 · 15:13 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/gmTHs5T_YAE-optimizing-inference-voice-models-in-production))

## Transcript

**[00:00](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=0s)** [upbeat music] Uh, hello everyone.

**[00:15](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=15s)** Thank you so much for being here, for, uh, sticking around for this talk. Um, I'm gonna be talking about optimizing inference for voice models in production. I'm going to be talking mostly about the runtime component, but also just a little bit on the infrastructure side.

**[00:30](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=30s)** Um, just a quick introduction. Um, I'm Philip from Baseten. Baseten is a model inference platform. Uh, we run production workloads for a wide variety of AI native startups and enterprises.

**[00:41](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=41s)** Um, I'm based in here in SF. Um, I actually just moved here. It's really awesome. My favorite part about being in SF is much better sports teams than I had in Chicago.

**[00:50](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=50s)** Um, and uh, one of my favorite voice models is Orpheus TTS, um, which we're gonna be talking about a whole bunch today. Um, quick agenda. So we're gonna talk about TTS model architecture, like what is a text-to-speech model actually when you look on the config in Hugging Face.

**[01:07](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=67s)** Uh, what sort of performance metrics are we looking at? What sort of optimization techniques can we do to make the model better? Um, how do we measure whether or not we've succeeded?

**[01:16](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=76s)** And then finally, what can we do on the infrastructure and client code to not shoot ourselves in the foot after doing a ton of runtime work and then just adding all that latency back by not doing our client code correctly.

**[01:29](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=89s)** So architecture. This is one of the things I've been learning this year, which has been pretty great, uh, to, to realize. It's made life a lot simpler at the runtime level.

**[01:39](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=99s)** Now, this is wrong. Like the, the, the thing up here, uh, that, that I'm gonna say is that like everything is an LLM, uh, that is, that is wrong, but it's useful.

**[01:48](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=108s)** Um, there's kind of like two types of models. There's autoregressive transformers models that are LLM or very LLM adjacent. Um, you see this in embeddings, you see this in transcription with stuff like Whisper.

**[01:59](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=119s)** TTS, um, is another example. You also have the more like diffuser image type models, um, which is like a very different optimization problem. But something that's cool is because TTS models are so architecturally similar to LLMs or in many cases derive directly from LLMs, we can access the rich ecosystem of LLM tooling and use it to make

**[02:19](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=139s)** TTS models better. So the TTS model that we're going to be using and as an example all day, um, is Orpheus TTS. We're using it for two reasons. Okay, three reasons.

**[02:31](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=151s)** The two reasons are 'cause it's open source and it's really good. And also I think, uh, Elias and Amoo and everyone at Canopy Labs is really awesome. So, uh, that's the, that's the third reason we're, we're talking about their model.

**[02:42](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=162s)** But it's a Llama 3.2 3B backbone. So like if you look at this is the little like config from Hugging Face copy and pasted onto the screen. It's a LlamaForCausalLM architecture.

**[02:54](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=174s)** And so because of that we can do like all of our normal Llama stuff to this model and make it faster. Um, they did a couple things. I mean they did a bunch of things to make it work.

**[03:03](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=183s)** But a couple things that are relevant here. There is a larger vocab size because you need all the speech specific tokens like laugh and stuff. Um, and then they also extended the context lengths with RoPE scaling.

**[03:14](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=194s)** So we gotta make sure everything we do supports that. So performance metrics, like what do we wanna actually do here?

**[03:22](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=202s)** Uh, we, we think about LLM metrics, um, a little bit here. Uh, we, we just look at them a little bit differently. So in LLMs you talk about time to first token.

**[03:31](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=211s)** Now we're talking about time to first byte or sometimes even time to first sentence. Uh, we, we need a little bit more of a useful output, um, from the model before we really start feeling good about our response time.

**[03:42](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=222s)** We do think about tokens per second, although we're gonna think about it differently, which I'll explain later. And we mostly think about throughput, which is, you know, how many requests are we able to serve at a given time.

**[03:52](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=232s)** So on that, you know, goals perspective, if you ask me like, "Hey Philip, how do you wanna optimize Llama in general?" I'll like, I'll say, "Well, we want a lot of TPS.

**[04:01](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=241s)** We want hundred, we want five hundred TPS. We want a thousand tokens per second. We want as many tokens per second as we can get." With voice models, you actually don't necessarily need that.

**[04:11](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=251s)** In many cases, you only want as many tokens per second as you need for a real-time stream. For Orpheus, that's like eighty-three tokens per second, which for like a three billion parameter LLM is nothing.

**[04:22](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=262s)** Um, but what we actually wanna do instead is we want to, once we hit that mark, start optimizing for time to first byte so that our latency's really good and start optimizing for concurrency so that we can get more connections and spend less on GPUs.

**[04:39](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=279s)** So our goal in general, if all of these very nice and definitely not AI generated people, all the different like voices that our, that our model is capable of creating, these are all the voice agents that we're running.

**[04:50](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=290s)** How can we make all of these people fit on one or even less than one GPU? That's the goal. So how do we do it?

**[05:00](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=300s)** Bunch of ways. Um, so first off, it's an LLM. Um, if you are running an LLM with like vLLM, for example, um, you can generally in many cases get better performance with TensorRT-LLM.

**[05:12](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=312s)** Uh, TensorRT is something that we've been using at Baseten a lot. I like to joke that I'm the unofficial marketing department for TensorRT-LLM because of how much I talk about it.

**[05:21](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=321s)** Uh, but it really is fast. It can be a little bit complicated from a developer experience perspective to get up and running with it. But once you are up and running, um, it, it works really well.

**[05:30](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=330s)** Uh, we can also just like quantize the model. Um, even though it's small, you can always make it faster by making it smaller. Uh, with Hopper architecture, we quantize this model to FP8 pretty successfully.

**[05:41](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=341s)** I know usually quantizing really small models like this can lead to performance degradation, but for this model it's working pretty well in FP8 even when we quantize the KV cache

**[05:51](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=351s)** And then a lot of the other runtime stuff is actually more like audio specific than it is LLM specific. So one of the big challenges that we don't have with LLMs, which are just parsing nice convenient bits of text back and forth, is you have your audio, you have your audio codec, you have your decoding, all that

**[06:06](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=366s)** kind of stuff. So we use SNAC, which I was very disappointed to learn is not an actual tasty snack, um, but an audio decoder. And we actually use torch.compile.

**[06:16](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=376s)** Um, and torch.compile you might be used to running, uh, on, you know, a, a model, um, co-compiling your model weights to make your runtime faster. We're actually using the same kind of system with torch.compile and with, um, PyTorch inference mode on the audio decoder and running that on the GPU.

**[06:35](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=395s)** Um, we make sure that all the token batching, um, token level batching works well throughout the entire pipeline and support multiple streaming protocols. Um, yeah, so these are the engine settings that you would need.

**[06:47](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=407s)** Um, you've got the, you know, quantization type of FP8KV, the FP8 context, uh, FMHA, um, in order to, you know, support the, uh, support the, um, Hopper architecture and the, uh, quantization there.

**[07:05](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=425s)** Um, and here's a quick code sample of... I got a little ahead of my slides, I guess. Here's a little quick code sample of the audio decoding. Um, so we are basically, you know, batching.

**[07:16](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=436s)** Um, usually we would talk about continuous batching when we're talking about LLM optimization. We wanna package all those tokens together. In this case, we are doing dynamic batching, um, so we're trying to pack as much into a batch as we can, but every fifteen milliseconds we're gonna, uh, shoot it out.

**[07:33](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=453s)** Um, you've got that timeout set up here. Um, if you wanna trade off, um, for a little bit of latency for more throughput, you can make that batch bigger.

**[07:41](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=461s)** Um, so yeah. We don't have token level continuous batching yet here, but we do have dynamic batching, which is gonna get you pretty close. Um, and because of this, actually, something that's, that I was surprised about, uh, when we profiled this is that our TTS imple-implementation with Orpheus is actually in many cases CPU bound, which is kind

**[08:00](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=480s)** of where you wanna be. Um, you can throw more CPUs at a resource, uh, pretty, pretty efficiently. Um, even though the next token prediction and the audio co-decoding are both on the GPU, um, both of those loops hit the CPU at different points, um, and that can actually be the bottleneck in the number of simultaneous streams that

**[08:17](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=497s)** we're able to create. So how'd we do? Like, I just showed you a lot of code and talked through it really quickly without really getting into depth. Uh, that could all just be smoke and mirrors.

**[08:28](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=508s)** Uh, let's see, let's see if it's actually any faster. Um, so again, the number one thing is gonna be simultaneous streams because you want to be able to be very cost efficient and use fewer GPU resources to serve a, you know, large amount of traffic.

**[08:44](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=524s)** And in this case, a, a base implementation, I don't necessarily wanna like call anyone out because there's a lot of really good ways to run this model. Um, you can get really good performance with vLLM, um, but this is just kinda like the off the shelf, um, just take it, run it completely standard, uh, implementation.

**[09:02](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=542s)** So with variable traffic, we're able to support sixteen simultaneous streams and with constant traffic, twenty-four simultaneous streams on, um, an H100 MIG. So this is actually half an H100 GPU.

**[09:13](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=553s)** It's a SKU that we do a lot because it's really good for these small models where you want the Hopper performance, the Hopper architecture uplift in TensorRT-LLM, the FP8 support, but you don't wanna pay for like an entire eighty gigabyte GPU for just a three billion parameter model.

**[09:29](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=569s)** So, you know, we're, we're seeing much better, um, mu-much better concurrency. So if you kinda like price that out with like our list prices and stuff, um, you can get, you know, a few cents per hour of, of conversation, um, which is going to be, you know, substantially better than if you...

**[09:45](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=585s)** If you have the volume for it, it's gonna be substantially better than paying for a sort of like per token type API. But okay, so maybe it's cheap at scale, but is it fast?

**[09:57](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=597s)** Yes, it's fast. Um, so with the, you know, with the TRT implementation on the MIGs and on the H100s, we can actually get all the way down to a hundred fifty millisecond time to first bytes, um, in like real world, uh, testing that we've done.

**[10:12](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=612s)** Now that we'll, we'll talk in a minute, like that doesn't mean your whole pipeline is that fast. That's just like one part of the pipeline. Uh, but it's, it's important because, you know, you definitely don't want to be spending a lot of time waiting around for that first token.

**[10:27](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=627s)** So to kind of transition into that, that discussion of like what can go wrong here. Like you have this graph and you have this, you know, nice, uh, config that I had up here, and you're like, "All right, cool.

**[10:40](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=640s)** I'm gonna take this, I'm gonna put it in production, and I'm gonna see the results that, uh, that he put up on screen and it's gonna work great." And the answer is no, it's not.

**[10:49](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=649s)** It's a little bit harder than that. Um, so the thing is like non-runtime factors when we get, especially with these small models and with these multimodal systems can actually be like way more important than your runtime.

**[11:03](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=663s)** Um, and that's your lat- your infrastructure and your client code because, you know, I, I showed here... All right, maybe, maybe I got it, you know, I, I cut the runtime in, in half, um, from, from the base implementation.

**[11:16](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=676s)** I, I saved a couple hundred milliseconds. Very easy to add those couple of hundred milliseconds back and well beyond that by, you know, sending my query to New York instead of California or by having to establish a session every time I, uh, you know, run my client code.

**[11:32](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=692s)** Um, so a few like pitfalls to avoid. Um, number one, like if you go in, you know, a, a model library or something and we're just trying to get you started very quickly, um, with this, with this kind of inference sample, um, it's basically gonna be, hey, use requests, make a stream, stream it to your local computer

**[11:51](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=711s)** and start, you know, playing it on FFmpeg or something. The issue is that here, like the requests are gonna be sent sequentially and you need to create a new session every time.

**[12:01](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=721s)** Um, that takes time. So if you're using this in production, you want a code sample. Uh, by the way, this is all up on, uh, GitHub. Um, you'll want a code sample that looks a lot more like a benchmarking script where you're using a, um, multi-process pool.

**[12:17](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=737s)** Um, you're sharing the, you're sharing the session between all of these different requests, and you're actually sending traffic with the concurrency that allows you to, you know, saturate this benchmark with, you know, the, the multiple concurrent requests.

**[12:34](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=754s)** Finally, both of these code samples, they do sit on top of HTTP and HTTP streaming. Um, in many cases, if you're implementing voice pipelines, you're gonna use something like LiveKit or Pipecat or something, and you're also potentially going to be using a different protocol.

**[12:49](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=769s)** You're gonna be using something like WebSockets or gRPC, which we do have support for. Um, and finally, I wanted to leave you on the thought that these, uh, you know, these models are only one part of a voice agent pipeline.

**[13:02](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=782s)** So, like, we can spend a lot more than 15 minutes actually talking about, like, the very detailed, uh, implementation mechanics of making your voice model faster. Of, you know, we, we haven't even touched on stuff like fine-tuning the model, um, you know, custom voices, zero-shot voice cloning, um, being able to, you know, remove static and popping at

**[13:23](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=803s)** the end of messages. There's, there's, there's a lot of work to do just on the voice part, but it really only is one-third of the problem. When I think about voice agents, I think about three parts: listening, thinking, talking.

**[13:35](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=815s)** Um, and the most important thing here is, again, while you can have great runtimes, the infrastructure to connect these three together is really what's going to determine your latency.

**[13:45](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=825s)** Being able to go from one model to have the next one running in the same data center with, you know, minimal, like, minimal network overhead in between the two.

**[13:57](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=837s)** Uh, even things as simple as not having to go off and do a hairpin, um, at the DNS level and come back. If that saves you ten milliseconds on every step and your voice pipeline has this and, you know, a chunking algorithm, it's got an interruption model, and so a- you end up having four or

**[14:12](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=852s)** five steps, well, they'll-- Just hairpinning alone is costing you forty or fifty milliseconds, and that can be ten percent of your SLA for, for a voice model. So yeah, uh, that's, that's my, that's my main point here, is that as much fun as it is to talk about the runtime stuff and as much work as we

**[14:30](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=870s)** do there, the, the infrastructure and the client implementation is equally important, if not more so. Anyway, thank-- Uh, so yeah, that's the, that's the review. Um, thank you all for coming through.

**[14:41](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=881s)** Uh, I have a-- We're doing an, an event next week at, uh, [REDACTED:location], which is gonna be pretty fun. I'm gonna be talking in more detail about building some, uh, systems with open source models, and there's also gonna be a lot of steak.

**[14:54](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=894s)** So definitely come on through, uh, if you're interested and, um, I'm on, I'm on Twitter, I'm on LinkedIn, so it's Baseten. Um, hit me up if you have any questions about this or anything else model performance.

**[15:04](https://www.youtube.com/watch?v=gmTHs5T_YAE&t=904s)** Thank you so much, and I'll let you go eight seconds early. [outro music]
