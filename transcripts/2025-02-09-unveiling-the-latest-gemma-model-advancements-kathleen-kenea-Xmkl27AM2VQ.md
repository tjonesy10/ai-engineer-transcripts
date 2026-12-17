---
title: "Unveiling the latest Gemma model advancements: Kathleen Kenealy"
video_id: "Xmkl27AM2VQ"
url: "https://www.youtube.com/watch?v=Xmkl27AM2VQ"
upload_date: "2025-02-09"
date_precision: "exact"
duration: "16:25"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2330
---

# Unveiling the latest Gemma model advancements: Kathleen Kenealy

[Watch on YouTube](https://www.youtube.com/watch?v=Xmkl27AM2VQ) · uploaded 2025-02-09 · 16:25 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/Xmkl27AM2VQ-unveiling-latest-gemma-model-advancements))

## Transcript

**[00:00](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=0s)** [upbeat music] My name is Kathleen Kenealy.

**[00:15](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=15s)** I'm a research engineer at Google DeepMind, and as was just mentioned, I'm the technical lead of the Gemma team. Before I get started, I just wanted to say, uh, how awesome it is to get to be here with you all today.

**[00:30](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=30s)** When we were building Gemma, our North Star, the, the thing we were most excited about, was building something to empower and accelerate the amazing work being done by the open source community.

**[00:43](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=43s)** And since we launched our first models in February, I have been absolutely blown away by the incredible projects and research and, and innovations that have been, already been built on top of Gemma.

**[00:58](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=58s)** Um, so I'm particularly excited to be here with so many developers today, and especially delighted to unveil the latest advancements and additions to the Gemma model family. So without further ado, we'll get started.

**[01:15](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=75s)** As many of you probably know, Google has been a pioneer in publications of AI and ML research for the past decade, including publishing some of the key research that has sparked recent innovations we've seen in AI, research like the Transformer, SentencePiece, BERT, to name a few.

**[01:38](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=98s)** Google DeepMind has really continued this tradition and is actively working to share our research for the world to validate and examine and build upon. But Google's support of the open community for AI and ML is not just limited to publishing research.

**[01:56](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=116s)** We've also been doing work to support ML across the entire technical stack for a long time, from hardware breakthroughs of TPUs, um, which I imagine is especially relevant for this crowd [laughs] and this track, um, all the way to an evolution in ML frameworks from TensorFlow to JAX.

**[02:15](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=135s)** Throughout all of this, open development has been especially critical for Google. Our ability to collaborate with the open source community has helped us all discover more, innovate faster, and really push the limits of what AI is capable of.

**[02:34](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=154s)** So this long history of support of the open source community leads us to today and to Google's latest investment in open models, Gemma.

**[02:45](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=165s)** Gemma is Google DeepMind's family of open source, lightweight, state-of-the-art models, which we build from the same research and technology used to create the Gemini models. I'm so sorry. I think that's my phone going off during this talk [laughs].

**[03:01](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=181s)** Please feel free to rummage through that bag. Wow, lesson learned that even the speaker needs to remember to silence her cell phone. All right, back to Gemma. There are a couple of key advantages of the Gemma models that I want to highlight today.

**[03:18](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=198s)** The first is that Gemma models were built to be responsible from des- by design. I can tell you from personal experience that from day zero of developing a Gemma model, safety is a top priority.

**[03:32](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=212s)** That means we are manually inspecting data sets to make sure that we are not only training on the highest quality data, but also the safest data we can. This means that we are evaluating our models for safety, starting with our earliest experimentation and ablations so that we are selecting training methodolies- methodologies that we know will result in

**[03:55](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=235s)** a safer model. And at the end of our development, our final models are evaluated against the same rigorous state-of-the-art safety evaluations that we evaluate Gemini models against. And we really do this to make sure that no matter where or how you deploy a Gemma model, you can count on the fact that you will have a trustworthy and

**[04:18](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=258s)** responsible AI application. No matter how you've customized Gemma models, you can trust that it will be a responsible model.

**[04:27](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=267s)** Gemma models also achieve unparalleled breakthrough performance for models of their scale, including outperforming significantly larger models. But we'll get to more on that very shortly.

**[04:43](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=283s)** We also designed the Gemma models to be highly extensible so that you can use a Gemma model wherever and however you want. This means they're optimized for TPUs and GPUs, as well as for use on your local device.

**[04:57](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=297s)** They're supported across many frameworks: TensorFlow, JAX, Keras, PyTorch, Ollama, Transformers. You name it, Gemma is probably there.

**[05:07](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=307s)** And finally, the real power of the Gemma models comes from their open access and open license. That, period, that's what's powerful about Gemma. We put state-of-the-art technology into your hands so you can decide what the next wave of innovation looks like.

**[05:26](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=326s)** When we decided to launch the Gemma models, we wanted to make sure that we could meet developers exactly where they are, which is why Gemma models are available anywhere and everywhere you can find an open model.

**[05:40](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=340s)** I will not list all of the frameworks on this slide, but this is only a fraction of the places where you can find Gemma models today. This means you can use Gemma how you need it, when you need it, with the tools that you prefer for development.

**[05:57](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=357s)** Since our initial launch back in February, we've added a couple of different variants to the Gemma model family. We, of course, have our initial models, Gemma 1.0, which are our foundational LLMs.

**[06:10](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=370s)** We also released shortly after that CodeGemma.

**[06:13](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=373s)** Which are the Gemma 1.0 models fine-tuned for improved performance on code generation and code evaluation. And one variant that I am particularly excited about is RecurrentGemma, which is a novel architecture, a state space model, that's designed for faster and more efficient inference, especially at long contexts.

**[06:35](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=395s)** We've also updated all of these [laughs] models since their initial release. We now have Gemma 1.1, which is better at instruction following in chat. We've updated CodeGemma to have even more improved code performance, and we now have RecurrentGemma at not only the original 2B size, but also at a nine billion parameter size.

**[06:58](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=418s)** So there's a lot going on [laughs] in the Gemma model family, and I'm especially excited to tell you about our two most recent launches. Um, the first one is actually our most highly requested feature since day zero of launch, and that was multimodality.

**[07:19](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=439s)** So we launched PaliGemma. PaliGemma... [applause] Ooh, thank you. I appreciate it. [laughs]

**[07:26](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=446s)** This is why I love the open source community, truly the most passionate developers that there are. PaliGemma is a combination of the SigLIP vision encoder combined with the Gemma 1.0 text dec- decoder.

**[07:40](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=460s)** This combination allows us to do a variety of image text sort of tasks and capabilities, including question answering, image and video captioning, object detection, and object segmentation. The model comes in a couple of different variants.

**[07:57](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=477s)** It's currently only available at the 2B size. We have pre-trained weights that are available that can be fine-tuned for specific tasks. We have a couple of different fine-tuned variants as well that are already targeted towards things like object detection and object segmentation.

**[08:13](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=493s)** And we also have transfer checkpoints that are models that are specialized to target a couple of academic benchmarks.

**[08:23](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=503s)** Up until this morning, that was our latest release, but I'm very excited to be here today with you guys because it is Gemma 2 launch day. Woo. [laughs] [applause]

**[08:37](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=517s)** Wow, thanks. We have been working very hard on these models since Gemma 1.0 launch date. We tried to do as much as we could to gather feedback from the community to learn where the 1.0 and 1.1 models fell short and what we could do to make them better.

**[08:56](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=536s)** And so we created Gemma 2. Gemma 2 comes in both a nine billion parameter size and a 27 billion parameter size. Both models are, without a doubt, the most performant of their size, and both models also outperform models that are even two to three times larger than these base models.

**[09:21](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=561s)** But Gemma 2 isn't just powerful. It's designed to easily integrate into the workflows that you already have existing. So Gemma 2 uses all of the same tools, all of the same frameworks as Gemma 1, which means if you've already started developing with Gemma 1, you can, with only a couple of lines of code, automatically switch to using

**[09:42](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=582s)** the Gemma 2 models and have increased performance and, um, more power behind your applications. We also have the same broad framework compatibility. Again, TensorFlow, JAX, Transformers, Ollama, all of the ones I previously named, we have them for Gemma 2 as well.

**[10:02](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=602s)** We also have significantly improved documentation. We have more guides, more tutorials so that we can coach you through how to get started, not only with inference, but with advanced and efficient fine-tuning from day zero.

**[10:17](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=617s)** And finally, we really wanted to target fine-tuning as one of the key capabilities of these models. We did extensive research into how our core modeling decisions impact users' ability to do downstream fine-tuning.

**[10:33](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=633s)** So we believe these models are inc- going to be incredibly easy to fine-tune, so you can customize them to whatever your use case may be. In addition, to make it especially easy to get started using Gemma 2 models, we have made the 27B model available in Google AI Studio.

**[10:53](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=653s)** This means you can go to the AI Studio homepage and select Gemma 2 now, if you wanted to, and start playing around with prompts right away. You shouldn't have to do anything except come up with an idea for how you wanna push the limits of our model.

**[11:09](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=669s)** I am, I am especially excited to see what you all end up doing with AI Studio and Gemma. Um, and we have a couple of different ways for you to let us know what you're building, which I'll get to down the road.

**[11:22](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=682s)** Um, but if you have ideas, I'll be here all day and wanna hear what you're doing with the Gemma models.

**[11:29](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=689s)** But let's dive a little bit more into performance. We are incredibly proud of the models that we've made. As I mentioned, they are, without a doubt, the best, most performant models of their size and are also competitive with models two to three times larger.

**[11:46](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=706s)** So our 27B model is, has performance in the same ballpark as Llama 3 70B and outperforms Grok models on many benchmarks by a fairly significant margin [laughs] in some cases.

**[12:02](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=722s)** Um, but I think academic benchmarks are only part of the way that we evaluate Gemma models. Sometimes these benchmarks are not always indicative of w- how a model will perform once it's in your hands.

**[12:15](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=735s)** So we've done extensive human evaluations as well, where we find that the Gemma models are- Consistently, heavily preferred to other open models, including larger open models. Um, and I'm also proud to say that the Gemma 27B model is currently the number one open model of its size, and it currently outranks Llama

**[12:40](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=760s)** 370B, Nemotron 340B, Grok, Claude 3, many, many other models as well. Um... [audience applauding] Thank you. Wow, you guys are very supportive. [laughs] I appreciate it.

**[12:56](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=776s)** Um, the only other open model of any size that outperforms the Gemma 27B model is the Yi-Large model on, on LMSYS. Um, so we expect that you should have some fun playing around with it, especially for chat applications.

**[13:13](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=793s)** We found in our evaluations that the Gemma 2 models are even better at instruction following. They're even more creative. They're better at factuality, better all around than the Gemma 1.0 and 1.1 models.

**[13:28](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=808s)** The other important thing that I wanna make sure to highlight from our most recent launch is the Gemma Cookbook. Cur- the Gemma Cookbook is available on GitHub now and contains 20 different recipes of ranging from easy to very advanced applications of how to use the Gemma models.

**[13:46](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=826s)** And the thing that I am most excited about is the Gemma Cookbook is currently accepting pull requests. So this is a great opportunity to share with us what you're building with the Gemma models, and so we can help share it with the rest of the world.

**[14:03](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=843s)** And of course, I have to say, we also wouldn't mind if you starred the repository. [audience laughing] Come, go take a look and tell us what you're building with Gemma.

**[14:11](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=851s)** So there are a couple of different ways you can get started with the Gemma 2 models. Of course, I just mentioned the cookbook. You can also apply to get, uh, GCP credits to accelerate your research using Gemma 2.

**[14:25](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=865s)** We have a lot of funding available to support research. I would really encourage you to fill out an application regardless of how small or big your project is. We also, as I mentioned, have significantly improved documentation.

**[14:41](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=881s)** We have many guides, tutorials, Colabs across every framework, so you can get started doing inference, fine-tuning, and evaluation with Gemma 2 models. You can download them anywhere open models are available, and please chat with us on Discord or other social media channels so we can learn more about what you're building.

**[15:03](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=903s)** And that's about all from me today. I am so excited to see what you all build with Gemma. I have been working on this project for almost two years now and started working on this project because I, as a researcher in academia, was disappointed to see how far behind open foundational LLMs were

**[15:28](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=928s)** compared to the rapid improvements we were seeing in proprietary models. So this is something that's very near and dear to my heart and that I wish I had had when I was actively part of the open source community.

**[15:42](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=942s)** So I'm very excited to see the projects and the research that you all do with these models. Please engage with us on social media, on GitHub, on Hugging Face, here at the event, and let us know what you think of the models.

**[15:56](https://www.youtube.com/watch?v=Xmkl27AM2VQ&t=956s)** Let us know what you think we can do better for next time. And thank you all very much. Really appreciate your time. [audience applauding] [outro music]
