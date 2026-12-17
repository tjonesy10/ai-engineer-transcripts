---
title: "Hyperspace  More Nodes Is All You Need: Nicolas Schlaepfer"
video_id: "-zzP0EUsZz4"
url: "https://www.youtube.com/watch?v=-zzP0EUsZz4"
upload_date: "2024-09-04"
date_precision: "exact"
duration: "5:48"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 699
---

# Hyperspace  More Nodes Is All You Need: Nicolas Schlaepfer

[Watch on YouTube](https://www.youtube.com/watch?v=-zzP0EUsZz4) · uploaded 2024-09-04 · 5:48 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/-zzP0EUsZz4-hyperspace-more-nodes-is-all-you-need))

## Transcript

**[00:00](https://www.youtube.com/watch?v=-zzP0EUsZz4&t=0s)** [upbeat music] Hello, everybody. Uh, my name is Nicolas Schlaepfer.

**[00:16](https://www.youtube.com/watch?v=-zzP0EUsZz4&t=16s)** I'm an AI engineer. I think I'm at the right place. Um, today I'm gonna be announcing, uh, a new product we've been working on at Hyperspace. Um, a little bit about us.

**[00:28](https://www.youtube.com/watch?v=-zzP0EUsZz4&t=28s)** Uh, we are a decentralized AI network. Uh, we have no GPUs. Um, we're building a community who takes, uh, the resources from their personal computer and contributes, uh, to our decentralized network.

**[00:44](https://www.youtube.com/watch?v=-zzP0EUsZz4&t=44s)** Um, we have a product currently out called AI OS. Um, you can download it for Windows and Mac. It uses llama.cpp and does inference. So technically you can download it, get inference from somebody in Belgium, and you can have a chat experience like that.

**[01:00](https://www.youtube.com/watch?v=-zzP0EUsZz4&t=60s)** So we're hoping to... Oh, actually, sorry. Um, we really believe in, uh, diverse models. Uh, we think, uh, not having, um, just one big closed source model is the answer for the best AI experience.

**[01:17](https://www.youtube.com/watch?v=-zzP0EUsZz4&t=77s)** Um, having a mixture of a bunch of great experts will provide the best AI experience.

**[01:24](https://www.youtube.com/watch?v=-zzP0EUsZz4&t=84s)** Um, so that gets us to our self-titled product, Hyperspace, which will be built on our network. Um, this is a really interesting product. It's a mix of prompt engineering, um, visual, uh, React Flow, uh, Python execution, and, uh, RAG-like, uh, web browsing.

**[01:46](https://www.youtube.com/watch?v=-zzP0EUsZz4&t=106s)** So for the first thing with this product, we wanted to build a, uh, fine-tuned model that outputted agentic planning experiences. So you'd put in a query, you get in a DAG, or you get out a DAG in a JSON format, and this is a, uh, a methodical plan from that query.

**[02:06](https://www.youtube.com/watch?v=-zzP0EUsZz4&t=126s)** Um, we also wanted to have a primitive of having a in-house web scraping experience for LLMs. So we're using Puppeteer and Beautiful Soup to scrape websites, convert that, uh, HTML into, uh, a Markdown, something easier to read for LLMs to digest.

**[02:28](https://www.youtube.com/watch?v=-zzP0EUsZz4&t=148s)** Um, kind of the product we're gonna talk about is, uh, we have a node editor and a terminal, and this is gonna be a power tool for the power users.

**[02:37](https://www.youtube.com/watch?v=-zzP0EUsZz4&t=157s)** Um, this node editor will allow you to change each node in the React Flow to, uh, fit your needs, and this is coming from the DAG org- or DAG orchestration model we have.

**[02:49](https://www.youtube.com/watch?v=-zzP0EUsZz4&t=169s)** Um, here's a little video demo of, uh, our product. I recorded it yesterday in the hotel, so I'm sorry for the audio, and here we go. [gentle music]

**[03:08](https://www.youtube.com/watch?v=-zzP0EUsZz4&t=188s)** Welcome to a very early look at Hyperspace. Let's begin with a sample query.

**[03:20](https://www.youtube.com/watch?v=-zzP0EUsZz4&t=200s)** Once you submit your query, you're brought into our node editor view, where each node is streamed in from our DAG orchestration model, HyperEngine V3.

**[03:31](https://www.youtube.com/watch?v=-zzP0EUsZz4&t=211s)** We want to emphasize that the user's still in full control. They can edit the title, task description, and expected output.

**[03:39](https://www.youtube.com/watch?v=-zzP0EUsZz4&t=219s)** They also have the freedom to add as many nodes as they like.

**[03:46](https://www.youtube.com/watch?v=-zzP0EUsZz4&t=226s)** Let's execute. Now that our outputs are done, we can talk a little bit about the outputs. Each output is coming from each node, and each node is creating a query based on that task.

**[04:06](https://www.youtube.com/watch?v=-zzP0EUsZz4&t=246s)** It's combining the overall goal, the local goal, and whatever's happened in the previous node.

**[04:13](https://www.youtube.com/watch?v=-zzP0EUsZz4&t=253s)** We're using a reasoning model and a summarization model. For reasoning, we're using Qwen2 Instruct, and then for summarization, we're using Llama 3 70B. This helps provide a diverse set of synthesized answers.

**[04:30](https://www.youtube.com/watch?v=-zzP0EUsZz4&t=270s)** For the outputs that do have Python, we can go ahead and run them and see them in our terminal.

**[04:39](https://www.youtube.com/watch?v=-zzP0EUsZz4&t=279s)** Terminal will automatically open it up with the output.

**[04:43](https://www.youtube.com/watch?v=-zzP0EUsZz4&t=283s)** We want to provide the groundwork for agentic behavior in the future by providing these core primitives.

**[04:52](https://www.youtube.com/watch?v=-zzP0EUsZz4&t=292s)** Over here on our right, we have our virtual file system that changes our directory.

**[04:58](https://www.youtube.com/watch?v=-zzP0EUsZz4&t=298s)** We're trying to build out all the primitives to what an agent would need: memory, Python execution, planning, and code generation.

**[05:08](https://www.youtube.com/watch?v=-zzP0EUsZz4&t=308s)** Thank you so much for watching. We're very excited to get this out in the coming weeks. [upbeat music] [audience applauding]

**[05:18](https://www.youtube.com/watch?v=-zzP0EUsZz4&t=318s)** Um, happy to announce that'll be available later this week via waitlist, so go ahead and pay attention to our Twitter, Hyperspace AI. All right. Thank you. That's my time. [upbeat music]
