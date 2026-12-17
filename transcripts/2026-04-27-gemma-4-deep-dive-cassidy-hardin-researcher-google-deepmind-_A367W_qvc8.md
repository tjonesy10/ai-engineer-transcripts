---
title: "Gemma 4 Deep Dive — Cassidy Hardin, Researcher, Google DeepMind"
video_id: "_A367W_qvc8"
url: "https://www.youtube.com/watch?v=_A367W_qvc8"
upload_date: "2026-04-27"
date_precision: "exact"
duration: "19:03"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2912
---

# Gemma 4 Deep Dive — Cassidy Hardin, Researcher, Google DeepMind

[Watch on YouTube](https://www.youtube.com/watch?v=_A367W_qvc8) · uploaded 2026-04-27 · 19:03 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/_A367W_qvc8-gemma-4-deep-dive))

## Transcript

**[00:00](https://www.youtube.com/watch?v=_A367W_qvc8&t=0s)** [on-hold music] Hi, everyone.

**[00:15](https://www.youtube.com/watch?v=_A367W_qvc8&t=15s)** My name is Cassidy, and I'm a researcher at Google DeepMind. Today, I'm really excited to share with you some of the technical improvements and architecture that we have with Gemma 4.

**[00:28](https://www.youtube.com/watch?v=_A367W_qvc8&t=28s)** Last week, we launched Gemma 4, which is the latest addition to our family of open source models. Gemma 4 brought incredible improvements at, at a scale that has not been seen before.

**[00:41](https://www.youtube.com/watch?v=_A367W_qvc8&t=41s)** We have a family of very small models with incredible performance, setting a new precedent for what's possible with small open source models.

**[00:51](https://www.youtube.com/watch?v=_A367W_qvc8&t=51s)** Gemma 4 comes in four sizes. We have two smaller effective models, which are geared towards on-device applications. These models have been adapted and, and improved in order to provide incredible performance at a small scale, which are able to run locally on phones, iPads, and laptops.

**[01:11](https://www.youtube.com/watch?v=_A367W_qvc8&t=71s)** We have two larger models, starting with a 26B mixture of experts model, which is the first ever Gemma MoE. This model has been adapted to have incredible performance while only requiring three point nine billion active parameters.

**[01:26](https://www.youtube.com/watch?v=_A367W_qvc8&t=86s)** And our largest model is our 31B dense. This has insane performance, a huge improvement upon what existed within Gemma 3, at a new precedent that hasn't been seen before.

**[01:39](https://www.youtube.com/watch?v=_A367W_qvc8&t=99s)** Taking a look at our larger models, our 31B and our 26B, these models have both ranked in the top six of all open source models on the LM, the LM Arena.

**[01:54](https://www.youtube.com/watch?v=_A367W_qvc8&t=114s)** One of the most exciting improvements and things that we've launched alongside Gemma 4 is the move to an Apache 2.0 license. This was deliberately done in order to make our models more accessible for the everyday developer.

**[02:06](https://www.youtube.com/watch?v=_A367W_qvc8&t=126s)** You should easily be able to integrate Gemma into your life cycle of development through initial testing all the way to deployment and building within the Gemma i- in, in, within the Gemma universe.

**[02:18](https://www.youtube.com/watch?v=_A367W_qvc8&t=138s)** Now, let's take a little look at what each of these models are and some of the use cases that we've adapted this for. Starting with our 31B dense model.

**[02:27](https://www.youtube.com/watch?v=_A367W_qvc8&t=147s)** This is a state-of-the-art multimodal model, which has been purposely built for advanced reasoning. This model ranked number three on the global arena for the AI leaderboard. This is outperforming models over twenty times its size.

**[02:42](https://www.youtube.com/watch?v=_A367W_qvc8&t=162s)** This is a huge improvement. The 31B has a 256K context length, which has been purpose-built for autonomous workflows with native support for thinking, function calling, and structured JSON outputs.

**[02:59](https://www.youtube.com/watch?v=_A367W_qvc8&t=179s)** We also have a slightly smaller 26B. This 26B is the first addition of a mixture of experts model into the Gemma family. Only requiring three point eight billion parameters during any forward pass, this model is small and efficient.

**[03:16](https://www.youtube.com/watch?v=_A367W_qvc8&t=196s)** Utilizing a total of a hundred and twenty-eight experts while only requiring eight experts during any inference, this is efficient for running while still maintaining some of the incredible performance that we saw with our 31B.

**[03:30](https://www.youtube.com/watch?v=_A367W_qvc8&t=210s)** On the smaller side, we introduced two effective models. These models are geared towards on-device applications with the additional support of audio. These are vision, text, and image... vision, text, and audio input models while remaining being text-only output models.

**[03:47](https://www.youtube.com/watch?v=_A367W_qvc8&t=227s)** Similarly, we have our effective 2B model. Across a variety of benchmarks, these models are incredible. Looking at our performance across agentic capabilities, coding, multimodal, multilingual, we've truly set a new frontier for what's capable with the Gemma models.

**[04:07](https://www.youtube.com/watch?v=_A367W_qvc8&t=247s)** This is significantly outperforming everything we had with the Gemma 3 family of models.

**[04:13](https://www.youtube.com/watch?v=_A367W_qvc8&t=253s)** Now, let's take a look at what's actually new in Gemma 4, and what have we done and how have we actually been able to achieve this incredible performance, starting on the architecture side.

**[04:24](https://www.youtube.com/watch?v=_A367W_qvc8&t=264s)** We have our standard dense model. This is our 31B, as well as our smaller effective 2B and 4B models. We have our standard decoder block. What we've done with Gemma 4 is we've made several improvements within attention.

**[04:38](https://www.youtube.com/watch?v=_A367W_qvc8&t=278s)** We've introduced a five-to-one ratio of interleaving local to global layers with our smaller effective 2B having a four-to-one ratio. This means that within our local layers, we have a sliding window of how many tokens we're attending to.

**[04:53](https://www.youtube.com/watch?v=_A367W_qvc8&t=293s)** And lastly, with our global layers, we've now ensured that the last layer is always a global layer, meaning that our last layer is attending to all preceding tokens.

**[05:03](https://www.youtube.com/watch?v=_A367W_qvc8&t=303s)** In practice, what this looks like is our global layers are attending to every token that is preceded within this, whereas our local models are only attending to a specific number of preceding tokens.

**[05:15](https://www.youtube.com/watch?v=_A367W_qvc8&t=315s)** In our smaller models, we have a sliding window of five hundred and twelve tokens, while in our larger models, we have a sliding window of one thousand and twenty-four tokens.

**[05:25](https://www.youtube.com/watch?v=_A367W_qvc8&t=325s)** This sliding window has provided significant improvements in the efficiency and optimizations of our local layers while still maintaining passing through information to the succeeding layers.

**[05:37](https://www.youtube.com/watch?v=_A367W_qvc8&t=337s)** However, our global layers remain to be quite expensive. Despite this interleaving of local and global layers, all of our global layers are still required to attend to all preceding tokens, which makes it quite memory-intensive and expensive to run.

**[05:51](https://www.youtube.com/watch?v=_A367W_qvc8&t=351s)** And this is where we've looked into introducing grouped-query attention. Within our local layers, we group together two queries to share the same key and value heads. However, in our global layers, we're grouping together eight queries sharing the same key and value heads.

**[06:09](https://www.youtube.com/watch?v=_A367W_qvc8&t=369s)** Since reducing the number of key and value heads can have a big impact on performance, we've doubled the length of the key value heads within our global layers to have a length of 512 as opposed to 256 as used within the local layers.

**[06:24](https://www.youtube.com/watch?v=_A367W_qvc8&t=384s)** This grouped-query attention has provided significant performance improvements without massive memory cost and inference increases in the cost of being able to serve these models. This ratio of eight queries to one key value across all of our models has provided significant improvements in the efficiency of our global layers.

**[06:48](https://www.youtube.com/watch?v=_A367W_qvc8&t=408s)** These attention changes were present across all of our models, but we also introduced a new architecture with Gemma 4, and this is our MoE.

**[06:57](https://www.youtube.com/watch?v=_A367W_qvc8&t=417s)** Our MoE has one shared expert with a total of 128 total experts with eight activated experts on each forward pass. All of these experts are small fed forward neural networks.

**[07:11](https://www.youtube.com/watch?v=_A367W_qvc8&t=431s)** Similar to the architecture that we had with our dense model, we've now replaced that standard fed forward neural network with an MoE. In practice, what this looks like is having our constant shared expert, which is activated on every pass of the model.

**[07:27](https://www.youtube.com/watch?v=_A367W_qvc8&t=447s)** This shared expert is three times the size of our nor-- of our regular experts. We then have 128 experts, each of which-- eight of which are selected by the router during any pass of the model.

**[07:42](https://www.youtube.com/watch?v=_A367W_qvc8&t=462s)** And lastly, on an architecture side, we get into our dense effective models. So what does it mean when we're saying our model is effectively 2B, effectively 4B? This is where we're looking at the difference in the number of parameters which are required to operate the model as opposed to the total number of representational parameters present.

**[08:02](https://www.youtube.com/watch?v=_A367W_qvc8&t=482s)** Our 2B is effectively two point three billion parameters, while having a representational depth of five point one billion parameters. These models have been specifically designated and optimized in order to have the best on-device performance.

**[08:17](https://www.youtube.com/watch?v=_A367W_qvc8&t=497s)** These are designed to run on phones, run on laptops without requiring expensive API calls to models served somewhere else in the world.

**[08:25](https://www.youtube.com/watch?v=_A367W_qvc8&t=505s)** These advancements were made possible through PLE. This is our Per Layer Embeddings, where within each of our layers, we now have a dedicated embedding table.

**[08:36](https://www.youtube.com/watch?v=_A367W_qvc8&t=516s)** Before digging into exactly how our per layer, layer embedding table looks, let's take a look at how the entire token embedding layer works. This hasn't been replaced within our effective models.

**[08:48](https://www.youtube.com/watch?v=_A367W_qvc8&t=528s)** We still have your standard embedding table where you're looking at the mapping of an ID for a token in toward, towards its embedding vector. In our E2B, we have an embedding vector size of 1,536, and in our larger E4B, we have an embedding vector size of 2,560.

**[09:07](https://www.youtube.com/watch?v=_A367W_qvc8&t=547s)** This is where we're storing the vector embeddings of each of these tokens.

**[09:13](https://www.youtube.com/watch?v=_A367W_qvc8&t=553s)** Now, we also have a per-embedding table-- a per-layer embedding table. This is where similarly, we have our entire vocabulary size and have an embedding representation for each of these tokens, but now we also have one of these for each of the layers.

**[09:27](https://www.youtube.com/watch?v=_A367W_qvc8&t=567s)** The big advancement that comes here is the fact that we store our PLE, our Per Layer Embedding table, in flash memory as opposed to VRAM. VRAM is one of the largest constraints on on-device.

**[09:38](https://www.youtube.com/watch?v=_A367W_qvc8&t=578s)** It's where you quickly run out of memory in phones and laptops. So by requiring that we no longer need to store this additional embedding table in VRAM, and we can store it in flash memory, we're able to get incredible improvements on the inference side without having an expensive cost of this additional storage and memory.

**[09:57](https://www.youtube.com/watch?v=_A367W_qvc8&t=597s)** The big difference in our PLE embedding table as opposed to the standard embedding table is our embedding dimension now is only 256. So this is significantly reduced from the size of the full model.

**[10:10](https://www.youtube.com/watch?v=_A367W_qvc8&t=610s)** For each token, for example, hi, we now have an embedding for this token at each separate layer within the model. And as you progress through the layers of the models, 35 for the 2B and 42 for our larger model, you'll see the progression and improvements in the embedding representation for each of these tokens at the next subsequential

**[10:30](https://www.youtube.com/watch?v=_A367W_qvc8&t=630s)** layer. And how does this work in practice? Now, at the end of our decoder block, we're able to look up the per-layer embedding for each of our tokens. This is where we're able to look up the 256 dimension and project this up to the full embedding size that's expected for each of our models.

**[10:49](https://www.youtube.com/watch?v=_A367W_qvc8&t=649s)** Ultimately, these improvements with PLE allow for our E2B and our E4B to be significantly outperforming prior generations of Gemma small models.

**[11:02](https://www.youtube.com/watch?v=_A367W_qvc8&t=662s)** In addition to everything that we've done on an architecture side, we've also really set a new frontier for what's possible with multimodality. In Gemma 3, we introduced Vision for the first time.

**[11:14](https://www.youtube.com/watch?v=_A367W_qvc8&t=674s)** We added Vision in Gemma 3, adding support across all of our sizes, and in the Gemma 3n model, we launched open-sourced audio, vision, and text model for the first time.

**[11:24](https://www.youtube.com/watch?v=_A367W_qvc8&t=684s)** This really paved the way for Gemma 4 being natively multimodal models. Multimodal has been integrated from the very beginning across all of these models with quite incredible performance.

**[11:36](https://www.youtube.com/watch?v=_A367W_qvc8&t=696s)** Starting on the Vision side, our 31B model u-- and 26B model both use a 550 million parameter vision encoder. Our Effective 2B and Effective 4B have a smaller, compact, more designed encoder of 150 million parameters.

**[11:54](https://www.youtube.com/watch?v=_A367W_qvc8&t=714s)** We've made big strides and improvements from Gemma 3 by the introduction of variable aspect ratios and variable resolutions. What this means in practice for you as developers is you now have a choice when you're running a Gemma model to select the resolution and the soft token budget that you want to allocate for images.

**[12:12](https://www.youtube.com/watch?v=_A367W_qvc8&t=732s)** This is available in five different resolutions across all of our models.

**[12:19](https://www.youtube.com/watch?v=_A367W_qvc8&t=739s)** Let's take a second to revisit how our vision encoder works. What we want to understand here is we get an initial image, and this image is split into patches, patches of 16 by 16 pixels.

**[12:31](https://www.youtube.com/watch?v=_A367W_qvc8&t=751s)** These patches are then flattened and linear projected up into patch embeddings. These embeddings are then transformed to account for their positional encodings, and this is what's ultimately showed to our model.

**[12:44](https://www.youtube.com/watch?v=_A367W_qvc8&t=764s)** With this in mind, let's take a look back at variable aspect. We can have images of different variable aspects where we have an image of four by two and an image of three by three.

**[12:55](https://www.youtube.com/watch?v=_A367W_qvc8&t=775s)** What's important to under- Next. Okay, what's important to understand here now is patch four is now in a completely different position. If we're encoding both of these images in the same way, we need our model to understand that patch four in the one on the left is in the second row, it's right below our first, versus patch

**[13:16](https://www.youtube.com/watch?v=_A367W_qvc8&t=796s)** four in the image on the right is now at the very end. So what's been a critical development here is that we need to ensure that their spatial positional encoding is also passed through to our model.

**[13:28](https://www.youtube.com/watch?v=_A367W_qvc8&t=808s)** In addition to variable aspect ratios, we've also had to introduce variable resolution. This is where, despite the fact that both of our images have a ratio of three to two, they're both very different resolutions.

**[13:42](https://www.youtube.com/watch?v=_A367W_qvc8&t=822s)** We have a higher resolution on the right with a lower resolution on the left, and this is where we introduce the variable resolutions where you can select how many images and token-- how many tokens you want to allocate to each image.

**[13:56](https://www.youtube.com/watch?v=_A367W_qvc8&t=836s)** This is critical because it allows you to determine how much of your token budget you want to be spent on images. For tasks such as OCR, spatial object recognition, you want to allocate a much higher budget to ensure that you're processing high quality, high resolution images.

**[14:12](https://www.youtube.com/watch?v=_A367W_qvc8&t=852s)** If your applications are purely text-based and you're not using some of the multimodal capabilities, you can allocate a much smaller and low-lower token budget.

**[14:22](https://www.youtube.com/watch?v=_A367W_qvc8&t=862s)** What's important to understand here is this is a huge improvement from Gemma 3. In Gemma 3, we had to introduce pan and scan, and this is where you would give an image of variable resolutions, variable aspect ratios, and we split it into a sequence of squares and padded whatever else was necessary.

**[14:39](https://www.youtube.com/watch?v=_A367W_qvc8&t=879s)** Then your one image was passed to the model as two, three, four different images, which were each processed sequentially. Now, with these advancements across variable resolution and variable aspect ratios, we're now able to process images with varying number of patches, depending upon the actual image which was provided by the user.

**[15:00](https://www.youtube.com/watch?v=_A367W_qvc8&t=900s)** The next thing to understand here is, how do we actually take these patches of images and patch-- and pass this through to the model? This is where we take three by three grids of patches, and they become a single embedding, and this single embedding is then passed forward to a model.

**[15:16](https://www.youtube.com/watch?v=_A367W_qvc8&t=916s)** So if you're running a Gemma model with a token budget of two hundred and eighty, this actually equates to two thousand five hundred and twenty different patches which will be constructed from each of your images.

**[15:27](https://www.youtube.com/watch?v=_A367W_qvc8&t=927s)** For anything that doesn't fit within a sequence of 16 by 16 patches or 16 by 16 pixels for each of the patches, we'll provide additional padding.

**[15:39](https://www.youtube.com/watch?v=_A367W_qvc8&t=939s)** For an example of square images across the five different soft token budgets and resolutions which are supported with Gemma, here's an instance of the resolutions, patches, and the pooled LM embeddings which would exist at each of these different sizes.

**[15:54](https://www.youtube.com/watch?v=_A367W_qvc8&t=954s)** And this is where you really see that if you're doing something such as object detection, OCR, you really want to be running with a higher quality resolution and token budget, and this is where we have five sixty and eleven twenty available for these use cases.

**[16:11](https://www.youtube.com/watch?v=_A367W_qvc8&t=971s)** And pulling this all together, we start with an image of N patches. These patches are each turned into N patch embeddings. We then pool this together to produce N over nine soft tokens, and these soft tokens are linear projected up to what is actually showed to our models.

**[16:31](https://www.youtube.com/watch?v=_A367W_qvc8&t=991s)** Now for the audio side. Audio has been added into the E2B and the E4B with the goal of being able to support translation and speak rec-- speech recognition. This is made possible through the combination of an audio tokenizer and a conformer.

**[16:47](https://www.youtube.com/watch?v=_A367W_qvc8&t=1007s)** This is a three hundred and five million parameter conformer which processes as an audio encoder, processing embeddings rather than tokens.

**[16:58](https://www.youtube.com/watch?v=_A367W_qvc8&t=1018s)** On the audio tokenizer side, we start with raw audio. This raw audio is run through a Mel-spectrogram, which is able to process fea-features out of the raw audio files.

**[17:09](https://www.youtube.com/watch?v=_A367W_qvc8&t=1029s)** This Mel-spectrogram is then split into N Mel chunks, which are downsampled through two convolutional layers. This ultimately outputs N over four soft tokens. These audio embeddings are what's passed forward into the conformer.

**[17:25](https://www.youtube.com/watch?v=_A367W_qvc8&t=1045s)** Our conformer follows a similar architecture to what we've already seen across the dense models and the MoE architecture, although this time we're adding in a convolutional layer.

**[17:39](https://www.youtube.com/watch?v=_A367W_qvc8&t=1059s)** Returning back to where we started today, the Gemma family of models has four models which we've released to you externally last week. We have two smaller models which have been geared towards on-device applications with support for text, vision, and audio.

**[17:54](https://www.youtube.com/watch?v=_A367W_qvc8&t=1074s)** Our two larger models are designed for more complex and reasoning tasks with support for agentic workflows and coding. And that's what brings us to what can you do with Gemma today, and how can you get started?

**[18:07](https://www.youtube.com/watch?v=_A367W_qvc8&t=1087s)** There's two main options for getting started with Gemma. You have the option to download and self-host all of our models. These are available across Hugging Face, Kaggle, and Ollama.

**[18:17](https://www.youtube.com/watch?v=_A367W_qvc8&t=1097s)** We also have cloud-hosted options for our larger models, our 31B and our 26B, and these can be accessible across AI Studio and Vertex. This is what's gonna allow you to immediately get started with prototyping, building agentic workflows, and testing out function calling in these larger models.

**[18:37](https://www.youtube.com/watch?v=_A367W_qvc8&t=1117s)** Thank you, and I'm happy to answer any questions about Gemma. [applause] [outro music]
