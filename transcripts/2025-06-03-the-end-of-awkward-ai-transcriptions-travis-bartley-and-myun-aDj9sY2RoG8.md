---
title: "The End of Awkward AI Transcriptions - Travis Bartley and Myungjong Kim"
video_id: "aDj9sY2RoG8"
url: "https://www.youtube.com/watch?v=aDj9sY2RoG8"
upload_date: "2025-06-03"
date_precision: "exact"
duration: "16:24"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2307
---

# The End of Awkward AI Transcriptions - Travis Bartley and Myungjong Kim

[Watch on YouTube](https://www.youtube.com/watch?v=aDj9sY2RoG8) · uploaded 2025-06-03 · 16:24 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/aDj9sY2RoG8-end-awkward-ai-transcriptions))

## Transcript

**[00:00](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=0s)** Hi, everyone. I'm Travis.

**[00:03](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=3s)** Hello, I'm Byungjoong.

**[00:04](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=4s)** I'm Jaehan.

**[00:06](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=6s)** And we're here to talk to you today about the end of awkward AI transcripts from NVIDIA.

**[00:12](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=12s)** So what we're gonna go over today is basically how we develop models at NVIDIA Speech, um, for NVIDIA Speech AI. We're gonna go over the model architectures, um, our main approach to how we develop models for our customer base, um, the entire development process, and our focus on deployment and customization.

**[00:32](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=32s)** So who are we? Well, we're with NVIDIA Riva. We focus on enterprise-level s- um, speech AI model deployment. We cover speech translation, text-to-speech development, speech recognition, speech translation. Basically everything so that, um, we can at an enterprise level allow customers to provide the best possible conversational AI that is possible.

**[00:56](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=56s)** And we... Our focus is generally on low latency, highly efficient models that, uh, can be used, um, on embedded devices.

**[01:06](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=66s)** So, um, at NVIDIA there's generally, like, four categories we focus on when we're thinking about model development. First is robustness. Are our models going to work in noisy environments a- as well as they work in clean environments?

**[01:20](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=80s)** What type of sound quality are we trying to meet? Are we going to worry about telephony? Are we going to worry about a bunch of environmental contamination factors? Um, we also consider ourselves with coverage.

**[01:32](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=92s)** What are the domains that our customer base wants? Is it gonna be medical? Is it going to be entertainment? Is it going to be, um, just straight up call center based?

**[01:42](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=102s)** What is the language demands that we need? Do we wanna focus on monolingual development or multilingual development? How will dialect play into our model cases? And is there a pro- problem of code switching that we should accommodate for in development?

**[01:57](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=117s)** We also focus on personalization. We want to make sure that our customers are able to have the exact model that they need for their needs. Sometimes we gotta focus on target speaker ASR.

**[02:09](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=129s)** Sometimes we gotta focus on word boosting for uncommon vocabulary. Sometimes we just get down and dirty with old-fashioned text normalization FST models just to make sure that you're getting the exact output you want.

**[02:21](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=141s)** And then finally, we focus on deployment cases. How does speed and accuracy trade off here? Which is more important, or do we want a middle ground of the two?

**[02:30](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=150s)** Um, do we want our models to be, have h- high variety, or are we gonna focus on efficiency and kinda leave like, um, the Swiss ar- army knives in, in our back pocket?

**[02:42](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=162s)** So what type of models do we use to accomplish this? Well, if you're from a speech AI background, a lot of this is really familiar stuff. First off, we still rely on the old-fashioned CTC models, 'cause we keep finding that non-autoregression, um, decoding cases is really optimal if you need high speed inference, especially in streaming environments where

**[03:04](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=184s)** you can just run CTC over a, um, chunk data set, use that as a streaming model, and you can move on with your, um, next project.

**[03:14](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=194s)** But of course, we still like high accuracy. So when we find that just simply non-autoregression is not, um, a ideal, then we s- rely on the old-fashioned RNN-T or, um, you use TDT models, which is a variant, um, developed at NVIDIA.

**[03:29](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=209s)** Here we've used the audio output of an encoder with an internal LM so that we can have aut- autoregressive streaming setups, um, for deployment. Then sometimes you want even more accuracy.

**[03:43](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=223s)** Sometimes you don't want to worry about streaming, in which case we also offer, um, attention encoder-decoder setups. We are all familiar with them at this point. Whisper, ChatGPT, LLMs, and yeah, we offer those here.

**[03:59](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=239s)** We find that they're really good if you want a highly accurate model, um, with less focus on alignment, and more importantly, accommodate a lot of ta- tasks within a single model.

**[04:10](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=250s)** We find, um, auto, um, we find transformer decoders really great when you need to incorporate speech translation, timestamp prediction, language identification, and speech recognition all within a single model with simple prompt changes.

**[04:26](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=266s)** But across all of our different, um, decoding platforms, we have one unifying tool, which is that our fundamental architecture is the Fast Conformer. Through a lot of empirical trials, we found that the original Conformer model can be even greatly, um, subsampled so that instead of just the conventional forty millisecond time s- step compression, you can switch...

**[04:48](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=288s)** You can add in a next, another step of subsampling and get eighty millisecond compression. And we find that along with allowing you to have very small audio inputs and thus really lightens your memory load on training, it also makes training a lot more efficient because you can get way quicker convergence with, um, n- not as much data

**[05:10](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=310s)** as needed. Further, it allows really fast inference because now you're chunking all your data into just eighty millisecond time steps. And so we found that this is a really strong architecture that we have at the backbone of all of our previous m- um, decoding offerings.

**[05:27](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=327s)** And this allows us to split our model offerings into two options. On the left we have Riva Parakeet, which is focused on our streaming speech recognition cases, and this is where we put our CTC and our TDT models, and the focus is on streaming.

**[05:44](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=344s)** If you want speech recognition, speech translation, target speaker ASR, you're gonna run it through a K- Parakeet model so that you can have very fast, um, and efficient, um, recognition Meanwhile, on our other option, we have Riva Canary, which is where we put our Fast Conformer models.

**[06:05](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=365s)** This is where we focus on accuracy and mul- and multitask modeling. This is where we're going to get the best accuracy as possible while not really caring that much about speed, though we do push for strong speed.

**[06:23](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=383s)** And so be- being able to cover all this, we get a really, really comprehensive toolkit in which we can offer to our customers, um, a mixture of fast multitasking or high-accuracy models.

**[06:36](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=396s)** And most important is that our focus on we have the model to meet the need, as opposed to an idea that one model fits all. We focus on variety and coverage rather than, um, unifying and, um, keeping everything under one hood.

**[06:57](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=417s)** Given the success of the Parakeet ASR model, it can be easily extended to the multi-speaker and target-speaker, uh, scenario with the integration of the diarization model Sortformer. The Sortformer is a end-to-end neural diarizer that following the arrival time sorting principle.

**[07:16](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=436s)** In the simply words, it's standing for who comes first. So the Sortformer behaves as a bridge between the speaker timestamp from the diarization and the speaker token that can be recognized by the ASR model.

**[07:29](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=449s)** In our mo- in our model architecture development principle, we fuse the ASR encoder embedding and the Sortformer embedding through the speaker kernel in providing the full-fledged who spoke what and when problem.

**[07:43](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=463s)** And this objective, the, this model can be fine-tuned with a really simple objective similar to the any ASR model training, uh, perspective. And also, by feeding the model, or feeding the model with the optional query audio or not, we can make the model to conduct the target-speaker ASR task or the sing- or single multi-speaker, uh, ASR

**[08:06](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=486s)** task. And moreover, our unified model architecture consists of ASR encoder and Sortformer, but it can not only be applied in the parallel joint manner, but can also be used as the cascade system, just like conventional multi-speaker system.

**[08:26](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=506s)** Yeah, uh, we have additional models we offer to improve further accuracy, customization, and readability. Um, the voice activity detection, VAD, uh, detects speech segments for better noise robustness, and we offer DistilBERTaVAD and the MarbleNet-based VAD models.

**[08:47](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=527s)** The external language model, uh, rescores ASR transcription for better accuracy and customization. We have n-gram-based language models, uh, in our, uh, the Riva ASR pipelines. Text normalization and the inverse text normalization convert spoken terms to, uh, written forms in text for better readability, and we have, uh, the

**[09:11](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=551s)** WFST-based ITN models. Punctuation capitalization, PNC, uh, adds punctuation and capitalization to the transcription for better readability, and, uh, BERT-based PNC models is supported.

**[09:27](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=567s)** Uh, finally, the speaker diarization identifies, uh, multiple speakers in conversation, uh, and we have the Sortformer-based speaker diarization models, uh, in Cascade model, as well as the, uh, upcoming for the, uh, end-to-end, uh, models.

**[09:50](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=590s)** And so, um, given this level of customization, it doesn't, like, really surprise that, like, it pays off, um, when it comes to, um, rankings. On the Hugging Face Open ASR leaderboard, the majority of the top five models do come from NVIDIA, and all of it does is come down to this approach on a focus on customization and

**[10:11](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=611s)** variety. But, you know, rankings aren't everything. So let's try out a demo.

**[10:19](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=619s)** So let's say you're trying to run a recognition system, but you have a... but it, it's a song you're going over. Can our models work?

**[10:27](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=627s)** Living for the now, long as time allows. I'ma keep on switching different styles, keep creative on a cloud. Sweat is on my brow 'cause I'm running on these tracks just to keep the running back, you know the drill, the quarterback.

**[10:37](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=637s)** And I've been practicing my craft, dedicate this play to Kobe. What could be a bigger legacy than making it as-

**[10:44](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=644s)** Yeah, seems to work pretty well. Accurate transcription even in a noisy setting.

**[10:53](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=653s)** Okay, so that's our architectures, that's our approach to development. So how does it actually go into training? Is there anything special we do with training to, um, uh, to meet this demand?

**[11:04](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=664s)** And the answer is honestly not really. We really focus on to met the fundamentals when it comes to data development. Like many labs, um, our focus is on robustness when it comes to sourcing data, multilingual coverage, and a, a, an ear for dialect sensitivity.

**[11:22](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=682s)** We try and get as much language documentation as possible before, um, so that we know exactly what type of data spans we wanna get. We incorporate both open source and proprietary data, with the former allowing us to focus on variety and domain shift, while the latter lets us focus on high-quality NC data.

**[11:44](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=704s)** We incorporate pseudo-labeling, where we use, um, the top-of-the-line models that are available for commercial use, and we take transcripts from them, allowing us to benefit from further developments in the community and further developments from our own releases.

**[12:01](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=721s)** And then for training, again, a lot of it is just standard available stuff. Um, the NeMo research, um, toolkit that is used for our model training is an open source available, um, library available for anyone in the community to use.

**[12:19](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=739s)** It's, um, it's tools for GPU maximalization, data bucketing, um, high-speed data loading through the Lhotse backend, all available for just general use. And so we just focus on this approach where we can maximize our data, we can maximize the, um, speed in which we can ingest data across different settings.

**[12:41](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=761s)** Most of our data is in stored on a object store infrastructure in which we can quickly migrate between different cluster settings.

**[12:50](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=770s)** And then for validation, just as much as with training, we focus on a nice mixture of coverage in both open source and proprietary data. We make sure that by the time data be-- by the time our models actually reach end users, we've gone through as much, um, bias and domain testing as possible across all possible language categories,

**[13:14](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=794s)** just to make sure that our models are as robust as possible.

**[13:22](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=802s)** The trained model, uh, is now deployed to, uh, NVIDIA Riva through NVIDIA NIM for low latency and high throughput inference. The high performance, uh, inference is powered by NVIDIA TensorRT optimizations, um, and the NVIDIA Triton Inference Server.

**[13:41](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=821s)** And it is available for gRPC-based microservice for low latency streaming, as well as the high throughput offline use cases. The NVIDIA Riva is fully containerized, and it can, uh, easily scale to hundreds of the, um, the parallel streams, and, uh, it can be run on-prem in any cloud at the edge or, uh, embedded platforms to

**[14:05](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=845s)** support a variety of the applications, including contact centers, consumer applications, and video conferencing.

**[14:15](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=855s)** NVIDIA NIM offers prebuilt container industry-standard API support for custom models, uh, and optimized inference engines.

**[14:27](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=867s)** So one of the pain point in real scenarios from customers is, um, customization, because every use case, um, uh, every application requires domain knowledge, including the medical terms in medical use case, um, menu names in food ordering, and, um, some of the acoustic conditions, telephony, uh, and noisy environment in contact

**[14:52](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=892s)** centers. So NVIDIA, uh, Riva offers, um, the, uh, customization features at every stages. So, uh, we can fine-tune our acoustic model from the Parakeet-based model, Canary-based models, and then we can fine-tune the n-gram, um, external language model, punctuation model, and the inverse text normalization models.

**[15:17](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=917s)** And also we offer the word boosting to, uh, recognize, uh, better on some of the, uh, product names, jargon, and context-specific, uh, knowledges.

**[15:32](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=932s)** So, um, we are offering our, uh, the Riva models in NVIDIA NIM. So, um, you can, um, visit, uh, our website, build.nvidia.com/explore/speech.

**[15:47](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=947s)** Then you can find more, um, the available, uh, Riva models, uh, in the website.

**[15:56](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=956s)** Here is the more thing, uh, how to get started with NVIDIA Riva, uh, quick starter guide, uh, developers pro-- uh, developers forum, and, uh, uh, the fine-tuning guide, how to fine-tune our models in the, in, uh, NeMo frameworks.

**[16:19](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=979s)** Yeah, so that's it. Thank you.

**[16:22](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=982s)** Thank you, everyone.

**[16:22](https://www.youtube.com/watch?v=aDj9sY2RoG8&t=982s)** Thank you
