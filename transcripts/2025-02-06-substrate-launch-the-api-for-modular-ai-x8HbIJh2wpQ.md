---
title: "Substrate Launch: the API for modular AI"
video_id: "x8HbIJh2wpQ"
url: "https://www.youtube.com/watch?v=x8HbIJh2wpQ"
upload_date: "2025-02-06"
date_precision: "exact"
duration: "5:20"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 747
---

# Substrate Launch: the API for modular AI

[Watch on YouTube](https://www.youtube.com/watch?v=x8HbIJh2wpQ) · uploaded 2025-02-06 · 5:20 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/x8HbIJh2wpQ-substrate-launch-api-modular-ai))

## Transcript

**[00:00](https://www.youtube.com/watch?v=x8HbIJh2wpQ&t=0s)** [on-hold electronic music] Yeah, it's really good to be here. Um, this is a particularly exciting talk for us because we've been working with private clients for about a year now, but this is the first time we've really talked about it in public, um, since our

**[00:25](https://www.youtube.com/watch?v=x8HbIJh2wpQ&t=25s)** launch last week. Um, I'm incredibly proud of the work we've done so far and, um, excited to take a few minutes to tell you about it. Um,

**[00:36](https://www.youtube.com/watch?v=x8HbIJh2wpQ&t=36s)** so if you look at the products out there that have really successfully leveraged this generation of AI, I think one thing is true about nearly all of them is that they're using more than one inference run, often many different types of models in tandem to accomplish a specific kind of task really well.

**[00:54](https://www.youtube.com/watch?v=x8HbIJh2wpQ&t=54s)** And I think people really quickly realize that the foundation model is not enough, and even very simple tasks like summarizing a document to much, much more complex tasks like solving coding problems end to end, I think the best products right now are all using systems of inference runs in a logical structure.

**[01:17](https://www.youtube.com/watch?v=x8HbIJh2wpQ&t=77s)** So I think at Substrate we believe that building with modular intelligence is always going to be more effective than building with a monolithic intelligence. Um, these systems are inherently more legible, which means you can understand them structurally, which means that they're debuggable and they're extensible.

**[01:38](https://www.youtube.com/watch?v=x8HbIJh2wpQ&t=98s)** And evals become a lot easier because the decision trees are explicit, and you can sort of verify at every step what's going on and what's going wrong. Um,

**[01:50](https://www.youtube.com/watch?v=x8HbIJh2wpQ&t=110s)** so Substrate, I think, is a, is a sort of new way, a new approach to this. Um, I think our model is sort of fast in ways that other paradigms can't be.

**[02:01](https://www.youtube.com/watch?v=x8HbIJh2wpQ&t=121s)** It's sort of flexible enough to build any s- AI product out there, and it works at scale by default. So what is it? Um, I think at its core, Substrate is a coupling of two things.

**[02:14](https://www.youtube.com/watch?v=x8HbIJh2wpQ&t=134s)** First, I think it's a really elegant developer SDK that lets you describe a computation graph over any number of nodes. Um, and the abstractions here are, are really general, and so we have, we have a bunch of intelligence nodes across all the modalities that you might care about, which is like generating images, transcribing speech, generating text, JSON,

**[02:39](https://www.youtube.com/watch?v=x8HbIJh2wpQ&t=159s)** embeddings, executing code. Um, but second, Substrate is also an inference engine specifically built to run these computation graphs as efficiently as possible. Um, so these graph representations here, um, are ...

**[02:57](https://www.youtube.com/watch?v=x8HbIJh2wpQ&t=177s)** It's a representation of many tasks and their relationships, and since we run a very coordinated compute cluster, um, we can statically and dynamically optimize things like batching, caching, sort of networking, concurrency, physical placement, um, which really makes a big difference.

**[03:14](https://www.youtube.com/watch?v=x8HbIJh2wpQ&t=194s)** Uh, and if you look at most frameworks out there, um, they're typically involving dispatching a bunch of API calls separately, and if you look at what happens mechanically when you do that, it's every step means you've gotta resolve DNS, you've gotta go through proxies, you've gotta go through authentication, like balance checks.

**[03:34](https://www.youtube.com/watch?v=x8HbIJh2wpQ&t=214s)** Um, and all of that sort of adds hundreds of milliseconds of latency on every single step. And if you contrast that with Substrate, we, we transfer data from node to node, process to process, on the order of microseconds versus some 10,000 times faster, meaning that it's actually feasible now to run online applications that involve dozens of nodes.

**[03:58](https://www.youtube.com/watch?v=x8HbIJh2wpQ&t=238s)** Um, we've also noticed that JSON decoding is, is one of the most useful patterns for multi-inference runs, and I think we've invested a lot into offering a, a best in class, um, JSON mode, both in terms of reliability and speed.

**[04:15](https://www.youtube.com/watch?v=x8HbIJh2wpQ&t=255s)** And if you look at all of this together, I think what it means is that Substrate is, is, is really a way that, way to enable higher quality outcomes with AI, letting you work in a system that's more flexible, it's more legible, it's more verifiable than any of the current paradigms that sort of exist now.

**[04:36](https://www.youtube.com/watch?v=x8HbIJh2wpQ&t=276s)** Um, I think there's a lot more to say. That's all the time I really have today. It's only five minutes. Um, but if you're curious, um, please come out and say hi on the expo floor.

**[04:48](https://www.youtube.com/watch?v=x8HbIJh2wpQ&t=288s)** Um, you can scan this QR code we ... and get some credits, um, and go to the website substrate.run, um, or give me an email at, uh, [REDACTED:email_address]. [on-hold electronic music]
