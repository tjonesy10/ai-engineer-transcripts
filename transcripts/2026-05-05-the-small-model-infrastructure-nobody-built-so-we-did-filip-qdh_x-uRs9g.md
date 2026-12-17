---
title: "The Small Model Infrastructure Nobody Built (So We Did) — Filip Makraduli, Superlinked"
video_id: "qdh_x-uRs9g"
url: "https://www.youtube.com/watch?v=qdh_x-uRs9g"
upload_date: "2026-05-05"
date_precision: "exact"
duration: "18:30"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2708
---

# The Small Model Infrastructure Nobody Built (So We Did) — Filip Makraduli, Superlinked

[Watch on YouTube](https://www.youtube.com/watch?v=qdh_x-uRs9g) · uploaded 2026-05-05 · 18:30 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/qdh_x-uRs9g-small-model-infrastructure-nobody-built-so))

## Transcript

**[00:00](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=0s)** [on-hold electronic music] Hello, everyone.

**[00:16](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=16s)** Um, welcome to this talk. I'll be speaking about small model inference and a gap that we've recognized in the market, and what we did about it, and why we kind of made this approach.

**[00:33](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=33s)** And as you can see, this background slide here, um, this is no accident. So if you can guess what this is, I'll prompt you at the end of the slides.

**[00:42](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=42s)** You win a little reward, so you can catch me at the break afterwards. So think about this, but also listen to me, so don't think too hard.

**[00:53](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=53s)** So the story starts with me posting an article a few months ago on Substack that got a bit of traction, got a few people interested, and I explained FlashAttention, I explained how models worked, how processes can be memory-bound, compute-bound.

**[01:11](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=71s)** And I felt really good 'cause I kind of went deep into this, and as a person who's been in AI for a few years, I felt very confident. And that was true.

**[01:23](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=83s)** But then some people pointed out that actually I had overlooked one key aspect around what, uh, makes these models fast in the real world.

**[01:36](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=96s)** And that aspect that I overlooked was inference. So as someone who kind of wants to understand things in first principles and work to understand the problems and the solutions deep, I realized, okay, I need to figure this out.

**[01:53](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=113s)** I need to know kind of where I've made my mistake, and as a AI researcher and engineer, I need to find more about inference. So I've done a lot of work with vLLM, training models, fine-tuning, kind of doing applied, uh, ML and AI.

**[02:12](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=132s)** Did a bit of also research in academia as well. But this part around kind of how models run in production, scheduling GPUs, routing, and automation, I guess, was a bit of a b-blind spot for me.

**[02:26](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=146s)** So I realized, okay, this is the time I have to now figure this out, learn and make it work. And what better way to do this than to actually build stuff?

**[02:38](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=158s)** So I decided to join a team, um, a team at Superlinked, uh, comprised of very good, uh, infrastructure engineers and actually work with them and build something around inference.

**[02:54](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=174s)** And that something is, um, this, uh, repo, the Superlinked Inference Engine that we have open-sourced, and this is kind of like the soft launch that I'm doing today, so you can have a look at that later.

**[03:06](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=186s)** So basically, it's inference for small models around AI search and document processing. And we've tested this out, as you can see, with some of our partners. So we've tested it out with Chroma, Qdrant, Weaviate, so a lot of the vector DBs, uh, as well as LanceDB.

**[03:23](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=203s)** And as you can see, they've tried it out a bit. Sounds fun, sounds interesting, so this is working. And, uh, it was the right step for me to kind of figure this out and learn where inference, um, kind of truly is and how that combines with my ML experience.

**[03:42](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=222s)** So the three key points I want you to, uh, go away with from this talk are these. So first, I want to tell you why this matters, so why doing inference for AI search and document processing actually matters when you're building agents or when you're building workflows that involve, uh, agents.

**[04:04](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=244s)** So this is very important, the why. Then I want to talk to you about the second thing, which is what inference is not about. So there are some misconceptions or ideas of how inference looks like, but it's not all about those things.

**[04:20](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=260s)** And the third thing is how we see inference, and I call this as like the yin and yang of model inference, and it's a way of combining a few things around model support and infrastructure.

**[04:35](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=275s)** So why this matters for your agentic workflow. Well, what you have encountered for sure is context rot. And as we probably all know, this research paper from Chroma from some time ago, um, showcases this effect that no matter what you do, there is this effect of context rot.

**[04:55](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=295s)** So quality degrades as context increases. So being able to manage this context and do some context management is very important and a useful way to solve this. So using small models that can pre-process your data so that then you can actually use your agents and build your workflows is a very powerful technique.

**[05:18](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=318s)** You can also use the small models for tool calling to, again, do similar things and tackle this, uh, problem of context management. And you might say, "Okay, why would I not use like Claude Code and grepping?"

**[05:31](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=331s)** And that's a valid point. However, you can still do that, and having your data being pre-processed is actually making the grepping and file systems that you build even better.

**[05:44](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=344s)** And it's not just me saying this, so this is how the community has responded to this problem. So Andrej Karpathy is building knowledge bases, graph-based. So for example, you can use named entity recognition models, um, to generate ontologies and then build knowledge graphs.

**[06:00](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=360s)** Or- You generate your file systems in that way. Chroma have also, uh, shipped their own model that actually does this. It kind of pre-processes and filters the input, manages the context in order to tackle and achieve the same problem.

**[06:17](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=377s)** And there's also people in the community building a lot of solutions that, um, lower this, um, context and kind of reduce the token amount so that the agents can be even more effective.

**[06:32](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=392s)** And we've done this in production as well. We have a use case where this repo that I showcased, the, um, Superlinked Inference Engine, um, we've used it as a tool calling basically, uh, solution where it was around taxonomy classification for like an e-commerce store.

**[06:50](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=410s)** So going directly, uh, with tool calling, where the small models are tools that can retrieve and go through your data is also a powerful way to approach this.

**[07:03](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=423s)** So now I'll go about inference and what inference doesn't look like. So the traditional maybe perspective is, okay, I will just chuck in more GPUs, get more compute, all good, I've solved inference.

**[07:19](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=439s)** However, um, with small models, where actually each model, um, takes up only a small space in memory. So you can see, for example, Stella, which is an embedding model, then other rerankers, um, the named entity recognition GLiNER model, they only occupy like a few gigabytes of memory, and if you provision a GPU for each model, you're wasting

**[07:43](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=463s)** a lot of, um, idle space. Your GPU stays idle, and it's not used. So in this case of small model inference, it's very important to be able to hot-swap models.

**[07:54](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=474s)** So what we've done is we've built the ability for you to swap all of these models in one GPU so that per GPU, you get much higher utilization. So this lowers your costs, but also enables you to hot-swap and switch around between models quickly.

**[08:10](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=490s)** If you want to have one tool that's one reranker or another tool that's another model, you can switch them around quickly, and we have this least recently used eviction policy that we've built in.

**[08:23](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=503s)** And also, what inference is not about is, um, only the server or only kind of the production situation. So we have solutions for both the server and the production, but building something, so for example, like using TEI or vLLM or having even, uh, some API wrapper, in order to get that in production where you actually do routing,

**[08:48](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=528s)** autoscaling, um, you do kind of monitoring with Prometheus metrics and Grafana, you have to write that code yourself. And on the market currently, there is no open source solution that leads you from creating the model inference to actually productionizing this at a scale, um, of this size.

**[09:09](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=549s)** So that's why we've kind of wanted to fill this gap as well. So, um, we've included a lot of stuff around ri- uh, routing, autoscaling, queuing mechanisms, and provisioning GPUs.

**[09:24](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=564s)** So I've talked about what inference isn't, why this is important, and let me tell you now about, um, what actually inference is about. And I call this the yin and yang of inference because I feel like this is a holistic approach that has to combine two key things.

**[09:45](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=585s)** So first, the yin is model support. So your inference is worthless if you're not supporting the right models or you're not offering enough breadth of, um, options for your users.

**[10:01](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=601s)** And open source models, so on Hugging Face currently there are millions of models. Um, this is from March. Now there might be even more like close to three million models.

**[10:12](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=612s)** And open source is moving very quickly, both in size but also in accuracy. So you need to support these models because people want to use them, people want to work with open source, and the performance is also getting better and better.

**[10:26](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=626s)** So it's not even a sacrifice anymore. It's actually you're being able for specific tasks. So if you look at MTEB or different benchmarks, you can see that for very narrow tasks, um, open source models are beating managed services.

**[10:43](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=643s)** And we see this even with more general purpose models like, uh, what Gemma have done. So they've released very low parameter models that have Elo scores that are higher than, um, much, much bigger models.

**[10:58](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=658s)** So open source small models are very relevant, and you need an infra, um, to support, to support them.

**[11:10](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=670s)** And we decided to do exactly this. Okay, let's do it. We'll build and support hundreds of models. However, uh, that's not as straightforward as it might sound because all of these models have different runtimes.

**[11:27](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=687s)** So for example, with if you use BERT and Qwen as, um, models, they have different implementation of FlashAttention, they have different positional embeddings, and you need to adjust this in order to make, um, make this kind of applicable to your case and, uh, make it more general.

**[11:47](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=707s)** So there is no universal engine that can handle BERT, Qwen, and ModernBERT as well because the architectures are different. So what, what we've done is we've set up, um, a way of re-reimplementing this forward pass in order to adapt attention, in order to do padding where needed, so have variable length attention as well.

**[12:09](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=729s)** Uh, work with kind of fuse- fusion of the, uh, query key and value, um, and this is kind of an underrated component, especially if, um, you look at supporting models like ColBERT that has multiple vectors as output, so late interaction models.

**[12:27](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=747s)** Also, cross encoders and re-rankers that do not output a vector at all, but they output kind of scores. So it's very important to, um, figure this out, and one example of this is, for example, this, which is, um, a comparison of a few models that are totally different in this five aspects.

**[12:49](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=769s)** So normalization is done differently in BERT and Qwen, so that needs to be accounted for. In ColBERT, um, it's also totally different. Uh, the q- uh, the query key and values are also can be fused somewhere.

**[13:06](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=786s)** In others, um, for example, in Qwen, it cannot be because there is, um, grouped query attention, so that's another problem. The positioning- positional embeddings are also different. You can do in BERT absolute lookup where at w- with Qwen, there is, uh, rotary positional embeddings.

**[13:24](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=804s)** So these are problems that maybe, uh, people don't think about straight away, but if you want to support a lot of models, there needs to be a consistent way of doing this.

**[13:34](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=814s)** So we've set up this with kind of working with agents as well as with humans to be able to support this and re-implement this forward pass in order to make, um, the, the inference of this model efficient.

**[13:48](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=828s)** And we've also worked, uh, to do FlashAttention, um, where it's variable-length FlashAttention so that you can do, uh, padding and that there is no waste. Because what happens is if you wanna do token-based batching, you can have tokens that are kind of, um, lower number of tokens, one request, and then another is a higher amount, and then

**[14:11](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=851s)** if both are padded at the higher amount, you basically are wasting compute on empty tokens. So you need to adapt this in order to make the models, uh, work even better and quicker.

**[14:23](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=863s)** Um, and that's a key differentiator in our way of approaching inference. The other part, the yang, is around

**[14:36](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=876s)** infrastructure. So this is the complex plot. Um, it's kind of this is the deep dive. We have this in our website and in our repo. I won't go into each component here.

**[14:46](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=886s)** But basically, what's up there is the three primitives of our A- API, so encode, score, and extract. And then the infrastructure layer happens, and this is kind of the summary of it.

**[14:57](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=897s)** So basically, we have the three primitives of the API, and then we have a router and also a queuing mechanism depending on, uh, the load, so we're adjusting between, uh, these and also different pools of different GPUs and resources that, um, we use in order to kind of distribute the workload.

**[15:18](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=918s)** And we, we use spot instances but also bigger GPUs. So it's about being able to provision the hardware and also have the metrics to autoscale this. So we're doing KEDA autoscaling with Prometheus metrics in order to be able to kind of switch models around, not keep GPUs idle and kind of waste resources.

**[15:41](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=941s)** So the key driver here is that we want you to have the cluster as well as the model support. So not just one or the other, and then you have to merge them together and write all that code.

**[15:54](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=954s)** But we want to give you the whole end-to-end thing so that you can work with these models quickly, and the models are basically just a config that you can switch around and then do terraform apply, and that's it, and we also have published Helm charts and Docker images as well.

**[16:11](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=971s)** And that's how I learned my lesson. Um, uh, we've built SIE, so this is kind of our soft launch in a way. And we've open sourced both the model inference that I talked about with kind of adapting this forward pass, working with attention, re-implementing different aspects on the model, but also the cluster so that you can actually

**[16:31](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=991s)** use this straight away without having to think about hardware, provisioning GPUs, and all of those problems that arise in, in the real world. Um, you can scan the QR code to look at the repo, and it's called SIE, so S-I-E.

**[16:47](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=1007s)** Um, and the company is Superlinked. And also now we have the, the background as well, so a quick reminder on that. Um, does anyone have any ideas maybe from the audience?

**[17:01](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=1021s)** I'll reveal it in the next slide, but yeah, I don't want to maybe do it too quickly. If anyone knows what this is, think of it machine learning a bit, kind of, uh, foundational knowl- I was talking about attention and all that, so it's a bit around embeddings, but also how transformers work.

**[17:21](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=1041s)** Okay. No, no, no reward, I guess, for you, sadly. Or yeah, yeah. Sorry?

**[17:28](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=1048s)** Can't remember exactly, but there was one with, like, all the embeddings were clustering on, like, one area and wasn't using most of the embedding space-

**[17:36](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=1056s)** Okay

**[17:36](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=1056s)** ... because of the way we were doing the positional encoding. As much as I remember.

**[17:43](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=1063s)** So I will take that as a correct answer. So it was around positional, uh, encodings, and yes, this is basically... Yeah. Congrats. [audience applauding] So yes, this is a- around vector visualization of positional encoding.

**[17:57](https://www.youtube.com/watch?v=qdh_x-uRs9g&t=1077s)** So this is done when transformers are trained. This is how positions are encoded, and it's sinusoidal. That's why you get this pattern because it- they're embeddings. And yeah. Thank you very much. [audience applauding] [upbeat music]
