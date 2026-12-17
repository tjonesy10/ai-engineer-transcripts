---
title: "Gemma, DeepMind's Family of Open Models — Omar Sanseviero, Google DeepMind"
video_id: "_gVFUEdhCyI"
url: "https://www.youtube.com/watch?v=_gVFUEdhCyI"
upload_date: "2026-04-20"
date_precision: "exact"
duration: "15:26"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2982
---

# Gemma, DeepMind's Family of Open Models — Omar Sanseviero, Google DeepMind

[Watch on YouTube](https://www.youtube.com/watch?v=_gVFUEdhCyI) · uploaded 2026-04-20 · 15:26 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/_gVFUEdhCyI-gemma-deepminds-family-open-models))

## Transcript

**[00:00](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=0s)** [upbeat music] All right.

**[00:15](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=15s)** Uh, hi everyone. It's Pol here. Uh, so I'm super excited to give this talk because just seven days ago, we released Gemma 4. Uh, so before this conference, who here has heard about Gemma already?

**[00:28](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=28s)** Okay. So most of you. Great. So Gemma is Google DeepMind's, uh, family of open models. Open models means that these are models that you can, uh, take, you can download, you can run in your own infrastructure, your own devices, you can fine-tune for your own use cases.

**[00:42](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=42s)** So about a year ago, we released Gemma 3. Back then, Gemma 3 were the most capable open models that could fit in a single consumer GPU. So, uh, we designed models from one billion parameters all the way to twenty-seven billion parameters.

**[00:54](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=54s)** And back then in LM Arena, it was a very strong model. So you see here like different open models, uh, and their LM Arena scores, and those small dots at the bottom represent how many H100s or A100s you would need just to be able to load the models.

**[01:09](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=69s)** So, uh, this is again Gemma 3. That's from one year ago. Uh, but you can see that even if it's a model from a year ago, it's a tiny model or a relatively small model that is extremely capable.

**[01:20](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=80s)** But yeah, so last week, uh, we released Gemma 4, and this is my first conference talking about Gemma 4, so very excited about that. So Gemma 4 is the family of most capable of open models that, uh, Google has released ever.

**[01:31](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=91s)** These are models that go from, uh, two billion parameters all the way to thirty-two billion parameters. Uh, these models have very different capabilities, so I'm going to talk a bit about these different things.

**[01:41](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=101s)** And if you are wondering what's the E there, I also explain that in a second. So the smallest two models can run in an Android phone, in an iOS, in a iPhone phone as well, even in a Raspberry Pi.

**[01:52](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=112s)** These are really small, small models that are multimodal, have reasoning, can do like very cool on-device agentic things. Then there's a MoE, a Mixture of Experts model that's, uh, like super fast, high...

**[02:04](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=124s)** uh, very low latency. A model that you can do, uh, that can do very cool things. And then you have the 31B. That's the most, uh, intelligent model, the most capable.

**[02:13](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=133s)** So when you want like the most raw intelligence, you would use this large model. But even the 31B is a model that can run in a consumer GPU. So all of these models have been in, uh, developer-friendly sizes, which is quite important to us.

**[02:27](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=147s)** So let me show you a couple of demos,

**[02:31](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=151s)** assuming the videos load. Uh, so there's a lot happening here. So let me, uh, begin with the one at the right. That's, uh, an application where you have Gemma running directly in an Android phone where you can pick different skills.

**[02:44](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=164s)** So pretty much here you have a full agentic setup where the model is picking maybe like a skill to play the piano, and then you have Gemma playing the piano, right?

**[02:53](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=173s)** Uh, the one at the left is Gemma live coding, also on device. Uh, this is again airplane mode, no API calls, fully running in a phone. And the example in the middle is, uh, in a laptop computer.

**[03:04](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=184s)** We have twenty instances or ten... sorry, ten instances of Gemma running in parallel. Uh, each of them is doing a different SVG. And in a couple of seconds you are going to see like, uh, ten SVGs generated by different agents, all of these running on device with llama.cpp.

**[03:19](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=199s)** And even then it's like a hundred tokens per second. And there you can see the SVGs that were generated by the ten different, uh, Gemma models. Uh, Gemma is a good coding, uh, model.

**[03:29](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=209s)** It can do agentic stuff. It can do coding. It can do even Android, uh, app development. Uh, and again, all of this offline. So, uh, the LM Arena scores are quite nice.

**[03:39](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=219s)** Uh, here you can see like bunch of different models. X-axis is how many billion parameters the model has. Y-axis is the LM Arena score. And I know like LM Arena is not the perfect benchmark, but it does give you like some proxy of how much the community likes the model for general use cases like conversations and so

**[03:57](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=237s)** on. Uh, and Gemma has like a nice kind of a mix between being friendly and like, uh, helpful and at the same time being very capable. Uh, and you can see like this corner at the top left, that means that these are very small models that are very capable, which is quite exciting.

**[04:14](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=254s)** Uh, it's been exciting to see how the models have progressed over the last two years. So last year it was Gemma 3. Two years ago, it was Gemma 1.

**[04:22](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=262s)** Uh, sorry, yeah, Gemma 2. And you can see like for a bunch of different things, uh, the models have get, get, getting better and better without going, uh, bigger.

**[04:30](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=270s)** Which for me is quite exciting because if I think where we'll stand in a year from now or in two years from now, uh, I do think we'll have extremely capable models running directly in our own devices, in our own pockets.

**[04:42](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=282s)** Uh, I'll skip the benchmarks. Uh, but yeah, what is exciting is that, uh, Gemma can fit in a desktop computer, it can fit in a laptop, it can fit in a phone.

**[04:51](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=291s)** Uh, I saw yesterday or two days ago that someone put llama.cpp in a Nintendo Switch, and they are using llama.cpp, uh, to try Gemma directly there. So I don't know how things will be in a couple of years, but [audience laughing] uh, I'm excited for it.

**[05:06](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=306s)** Uh, something that we heard a lot with the previous Gemma versions is... wa-was that the license that we had was not great. Like, people wanted a proper open source license.

**[05:14](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=314s)** So with Gemma 4, we changed our license to an actual Apache 2 license that gives you control to, uh, pretty much you have the flexibility of the Apache 2 license.

**[05:23](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=323s)** So, uh, that's quite nice as well. Now, uh, you have probably heard about Mixture of Experts. That's the 27B model, uh, 26B model. You have heard about transformers and dense models, but you have probably never heard about the E here.

**[05:39](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=339s)** So E2B stands for, uh, effectively two billion parameters. So actually Gemma E2B has more parameters. It has four billion parameters or so. And it has a new novel kind of architecture, uh, called per-layer embeddings.

**[05:51](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=351s)** Uh, that was something that we released, uh, summer of last year. So there's this small block at the bottom, and the TLDR here is that pretty much there is like a embedding kind of a per each layer, as the name indicates.

**[06:04](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=364s)** And it works more of a-

**[06:07](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=367s)** Pretty much as a lookup table rather than a computation that you need to do. So pretty much this is an extremely fast thing. You don't need to have this in the GPU.

**[06:14](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=374s)** You can have this in the CPU. You can have this in the disk. And this is a architecture decision that is really optimized for on-device, like mobile use cases.

**[06:23](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=383s)** So that's why the smallest models that can run in an Android or in an iPhone are using this E2B, uh, or E4B architecture. So even if the model is five billion parameters, you actually just load two billion parameters into the GPU, and then the rest can be, like, much lower memory because you are not doing any of

**[06:39](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=399s)** the matrix multiplications that you would usually do with a transformer architecture. And this can be done by leveraging llama.cpp with a simple flag, --override-tensor, and then you move the per-layer embeddings to CPU or even to disk, and it should work quite well out of the box.

**[06:55](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=415s)** Uh, a couple of other exciting things. The smallest models can do multimodal understanding for images, for videos, and even for audio. So you can do speech recognition. You can do speech to translated text.

**[07:08](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=428s)** So I can speak in Spanish, and the text can be, uh, transcribed to, I don't know, French. Uh, and then the larger model can do, like, extremely capable multimodal understanding.

**[07:18](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=438s)** So, uh, videos, uh, fine-grained details. Uh, I actually have a couple of examples in here. So, for example, it can do things such as pointing where the llama is in the picture.

**[07:29](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=449s)** Uh, it can, uh, do object detection, so it can detect different objects in a picture. And what is cool is that this model is heavily multilingual. So Gemma 4 has a...

**[07:39](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=459s)** Well, it was trained with over one hundred and forty languages, and it uses the tokenizer, uh, that is based on Gemini as well. So pretty much all of the multilingual research that powers Gemini, uh, is also enabling Gemma.

**[07:50](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=470s)** Uh, the tokenizer piece is quite interesting because independently of the raw capabilities of Gemma, this tokenizer was designed for multilingual use cases, uh, and we took lo- lots of care with it.

**[08:02](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=482s)** Uh, which is interesting because if you want to fine-tune Gemma for a different language for which there are, uh, low digital resource languages, so let's say like an indigenous language in Peru, Quechua, or I don't know, one of the official languages in India, you can pick the model, you can use, uh, your data, you can train the

**[08:19](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=499s)** model. And independently of the raw capabilities of Gemma, just because of the tokenizer decisions, things tend to work quite well out of the box. So then you can mix the multilingual with multimodal capabilities.

**[08:31](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=511s)** So for example, here to get the text, uh, or an explanation of, uh, an image with Japanese text, and that's quite cool.

**[08:43](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=523s)** Uh, so we released the model a week ago. Uh, just last, uh, yesterday, we got to ten million downloads just for Gemma 4-based models. There are over one thousand models based on Gemma 4 already, so quantizations or fine-tunes by the community.

**[08:58](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=538s)** Over five hundred million downloads of the whole Gemma family. So what is very cool for me is that Gemma is not just about always some model that you can use, but it's more about enabling the ecosystem to build on top of it.

**[09:10](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=550s)** And that's what the community has done over the last few days. Uh, it was top of at Hugging Face. People have been building, like, cool examples. The Unsloth people have been doing, like, full repository audits using Gemma.

**[09:21](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=561s)** People are putting Gemma, like, in, in all kinds of devices and exploring all of the capabilities, which is quite nice. And all of this is not done just by us.

**[09:27](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=567s)** We collaborate with an open source ecosystem. We work with Unsloth, MLX, Ollama, Hugging Face, vLLM, SGLang, and pretty much we want to ensure that when we launch a new tool, both for Gemini and for Gemma, people can leverage the capabilities out of the box, right?

**[09:41](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=581s)** Like, they should not need to switch to, uh, Keras if they want to fine-tune Gemma. Like, if they are fine-tuning with, uh, Hugging Face transformers, they should be able to do that.

**[09:50](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=590s)** So for us, it's very important and critical to be where the community is, and that's why really shout out to all of those of you that are working in the open, uh, source ecosystem, that are contributing to, uh, different tools, uh, maintainers of all of these repositories, because it's really a way to enable the ecosystem to do

**[10:05](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=605s)** amazing things. Uh, another part that I like about Gemma is all of the product integrations that we can do. So Android Studio, uh, I don't know if anyone here is an Android developer, but Android Studio has, like, a, a agent mode where you have a agent that helps you write code and develop.

**[10:20](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=620s)** And there's a offline mode now where you can have a llama.cpp or a Ollama or vLLM-powered, uh, uh, system in which you have Gemma, uh, helping you write code, uh, for Android development.

**[10:33](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=633s)** And we did include some Android-related datasets and benchmarks while training Gemma, so it's actually a very capable model for Android development. So I talked a bit about how many, like, people are fine-tuning and about how many people are sharing.

**[10:45](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=645s)** So let me share a bit about the, the Gemma numbers. Uh, so this number is, uh, outdated. This is from last week. Now we have five hundred million downloads, as I mentioned.

**[10:54](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=654s)** And in total, Gemma has over one hundred thousand, uh, models. So again, uh, maybe you just want to use Gemma out of the box, like open models may work great for you.

**[11:03](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=663s)** But maybe you want to, uh, improve the capabilities. Maybe you want to change the style in which the model is talking with the users. Maybe you don't want a conversational model, right?

**[11:12](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=672s)** Maybe you just want a model that can predict certain thing in your own context. Uh, or maybe you just have too many GPUs at home, and you just want to burn them.

**[11:21](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=681s)** Uh, I don't know what's your reason, but you can fine-tune models for many cool things. So Google has done a couple of what we call official Gemma variants. We did a ShieldGemma, which is a family of guardrail models.

**[11:32](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=692s)** Those are great for production use cases where maybe you don't want users to put, uh, let's say toxic images or toxic text that does not match the policies that you have set up.

**[11:43](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=703s)** Uh, so ShieldGemma is the family of models that allows you to do that. But then there are also other kind of use cases. So for example, for medical use cases, we have released MedGemma, which is a multimodal Gemma, uh, three-based model for different, uh, medical tasks.

**[11:57](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=717s)** So radiology, uh, X-ray, uh, chest X-ray understanding, and a bunch of other things. And again, these are open models. You can use them, and you can also fine-tune them even more if you have, like, a even, uh, more niche kind of use case.

**[12:13](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=733s)** So that's what Google has done. But the community is also doing cool things. So for example, there is AI Singapore. It's a group that is training models for, uh, Southeast Asian languages.

**[12:23](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=743s)** Uh, there are a bunch of them, and they have been building quite a bit of research with open models to push even further the state-of-the-art capabilities in terms of multilinguality.

**[12:33](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=753s)** Or another example is Sarvam. Uh, so in India, uh, there are many official, uh, languages, and there is this effort by the government. They are investing in a couple of, uh, big startups to train national models.

**[12:45](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=765s)** So, uh, this is more on the sovereign AI and official, like, languages, uh, point of view. But people are doing, like, very interesting stuff on the multilingual side of things.

**[12:56](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=776s)** Apart of that, there is quite a bit of other, like, cool research happening. So there was this paper we released in December of last year about how some researchers from DeepMind were able to use Gemma 3 to propose some, uh, cancer therapy pathways, which was actually taken to an actual lab.

**[13:11](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=791s)** And they were able to validate that the pathways that were proposed by this, uh, Gemma-based model were able to actually, uh, lead to actual results that could be validated.

**[13:21](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=801s)** So that was quite exciting because it's not just about, uh, having your assistant or chat-chatting with, uh, yeah, your... I don't know, like doing role-playing and whatnot. It's also about building models that can be used for actual things that help the community for many different things.

**[13:36](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=816s)** So, uh, be that like finance or be that, uh, I don't know, like legal reviews, uh, offline use cases where you don't want your data to leave your servers.

**[13:46](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=826s)** Uh, if that's like for offline modes, if you're in, in, uh, I don't know, in the subway, if you're in an airplane and you need to use AI for something.

**[13:54](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=834s)** If you want to have a Chrome extension that has, uh, Gemma in there and help you understand what is in your screen. If you want to do on-device control.

**[14:03](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=843s)** The open models are getting there. And for me, that's quite exciting because if you compare where we are now versus how we were like one year ago, two years ago, open models now can do very cool, very interesting, highly agentic, complex tasks entirely on device, entirely in your phone.

**[14:19](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=859s)** Uh, so I really like recommend all of you to just spend like one hour in the next two weeks, just play with open models, uh, the latest open models, and try to understand which are the capabilities.

**[14:30](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=870s)** Of course, there are many things for which you will want to use a API-based model. If you want like the most raw intelligence, you will go and use like Gemini or, uh, your model of choice.

**[14:40](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=880s)** But if you want to have things on device, there are many exciting things that you can already do. Uh, and for me, what is more exciting is I don't know how things will be in six or twelve months from now, but I think we are heading towards a very exciting direction where people will be able to have

**[14:54](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=894s)** extremely capable open models i-in their own devices that are customized for their own use cases with their own data, uh. So yeah, uh, please try the models, build something, and share that.

**[15:07](https://www.youtube.com/watch?v=_gVFUEdhCyI&t=907s)** All right. Thank you. [audience clapping] [outro jingle]
