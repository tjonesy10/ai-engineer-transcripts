---
title: "Building AI For All: Amjad Masad & Michele Catasta"
video_id: "ju73sWVtvU0"
url: "https://www.youtube.com/watch?v=ju73sWVtvU0"
upload_date: "2023-10-23"
date_precision: "exact"
duration: "25:13"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4585
---

# Building AI For All: Amjad Masad & Michele Catasta

[Watch on YouTube](https://www.youtube.com/watch?v=ju73sWVtvU0) · uploaded 2023-10-23 · 25:13 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/ju73sWVtvU0-building-ai-all))

## Transcript

**[00:00](https://www.youtube.com/watch?v=ju73sWVtvU0&t=0s)** [upbeat music] Excited to be here.

**[00:16](https://www.youtube.com/watch?v=ju73sWVtvU0&t=16s)** I agree with, uh, Swyx and Ben that it feels like, it feels like a moment. It feels like a historical moment here. Um, my name is Amjad. I'm the co-founder of Replit, where we aspire to be the fastest way to get from an idea to a deployed software that you can scale.

**[00:32](https://www.youtube.com/watch?v=ju73sWVtvU0&t=32s)** So I'm gonna take you back a little bit, not like Swyx to the six- uh, 600 AD, but perhaps to the start of computing.

**[00:42](https://www.youtube.com/watch?v=ju73sWVtvU0&t=42s)** All right. So, um, very early computers, the ENIAC was the first Turing complete, uh, you know, programmable, uh, von Neumann machine computer. The way you programmed it is, like you literally punched cards.

**[00:54](https://www.youtube.com/watch?v=ju73sWVtvU0&t=54s)** Um, not physically, but you had a machine that sort of punched these cards. These are sort of binary code for the machine to interpret. It was really hard. There wasn't really a software industry because this was really difficult.

**[01:06](https://www.youtube.com/watch?v=ju73sWVtvU0&t=66s)** It automated some tasks that human computers did at the time, but it wasn't this-- It, it didn't create the software industry yet.

**[01:14](https://www.youtube.com/watch?v=ju73sWVtvU0&t=74s)** But then we moved to text from, from punch cards, and, um, we had first assembly, and then we had compilers and higher level languages such as C, and then someone invented JavaScript, and it's all been downhill since then. [laughs] [laughing]

**[01:32](https://www.youtube.com/watch?v=ju73sWVtvU0&t=92s)** But text editors were really, uh-- or like text-based programming was a, at, at minimum a ten X improvement, if not a hundred X improvement in programming. So we've had these moments where we've had orders of magnitude improvements in programming before.

**[01:48](https://www.youtube.com/watch?v=ju73sWVtvU0&t=108s)** And then, you know, the IDE became a thing 'cause, you know, we had large scale software. This is a screenshot from like twenty seventeen or eighteen when we added LSP, uh, to every programming environment on Replit, so anyone with an account can get IntelliSense, and we're really proud about that at the time.

**[02:07](https://www.youtube.com/watch?v=ju73sWVtvU0&t=127s)** We're burning a lot of CPU doing sort of inference and, uh, you know, if you've run TypeScript server, that's like a lot of RAM. But we were really proud that we were giving everyone in the world tools to create professional-grade software.

**[02:23](https://www.youtube.com/watch?v=ju73sWVtvU0&t=143s)** About three, four years ago, we started kind of thinking about how AI could change software. It actually started much sooner than that, but with the-- with GPT-2, you know, you could sort of, kind of, you know, give it some code and it kind of completes part of it.

**[02:39](https://www.youtube.com/watch?v=ju73sWVtvU0&t=159s)** And we're like, "Okay, this, this thing is actually happening, and we, we better be part of it." And so we started building, and we built this, uh, product called, uh, Ghostwriter, uh, which does auto-complete chat and all sorts of things ins-inside the IDE.

**[02:56](https://www.youtube.com/watch?v=ju73sWVtvU0&t=176s)** And in just those two years, I mean, the, the pace of progress across the industry, the tools, basically AI, y-you know, was deployed, um, and a lot of different engineers were using it.

**[03:08](https://www.youtube.com/watch?v=ju73sWVtvU0&t=188s)** The AI enhanced engineer, as Swyx kind of called it. Everyone is sort of using these tools. And so, uh, we have a world now where a lot of people are gaining huge amount of productivity improvement.

**[03:21](https://www.youtube.com/watch?v=ju73sWVtvU0&t=201s)** I don't think we're at a order of magnitude improvement yet. We're probably in the fifty, eighty, perhaps a hundred percent improvement for some people, but we're still at the start of this.

**[03:32](https://www.youtube.com/watch?v=ju73sWVtvU0&t=212s)** And we think that's gonna, gonna be ten X, a hundred X, perhaps a thou-thousand X over the next decade. The problem, however, Replit's mission has always been about access.

**[03:42](https://www.youtube.com/watch?v=ju73sWVtvU0&t=222s)** Our mission is to, uh, empower the next billion developers. And so we really didn't wanna create this world where some people have access to Ghostwriter and other people don't have access to it.

**[03:54](https://www.youtube.com/watch?v=ju73sWVtvU0&t=234s)** And we started thinking about, okay, what does it-- If, if you really take into heart everything that the AI engineer conference is about, that we're at a moment where software is changing, where AI is gonna be part of the software stack, then you have to really step back a little bit and try to rethink how programming changes.

**[04:11](https://www.youtube.com/watch?v=ju73sWVtvU0&t=251s)** So our view is these programming add-ons such as Copilot and Coding, Ghostwriter, and all these things, we're giving them cute names. We think that's not the way forward. We think that AI needs to be really infused in every programming interaction that you have, and it needs to be part of the default experience of Replit, and I'm sure

**[04:30](https://www.youtube.com/watch?v=ju73sWVtvU0&t=270s)** other products in the future. That's why we're announcing today that we're giving AI for our millions of users that are coding on Replit. And so we think this is gonna be the, the biggest deployment of, um, AI enhanced, uh, coding in the world.

**[04:46](https://www.youtube.com/watch?v=ju73sWVtvU0&t=286s)** Uh, we're gonna be burning as much GPU as we're burning CPU, so pray for us. Uh. [laughs] [cheering] [applauding]

**[05:02](https://www.youtube.com/watch?v=ju73sWVtvU0&t=302s)** We have people all over the world coding on all sorts of devices. We have people coding on Android phones, uh, and, and they're all gonna get AI now. So they're all gonna be AI enhanced engineers.

**[05:14](https://www.youtube.com/watch?v=ju73sWVtvU0&t=314s)** But, you know, as Swyx showed, it's, it's not just about AI enhanced engineering, there's also product. So AI being part of the software creation stack makes sense, but AI part of the call stack is also where a lot of value is created.

**[05:29](https://www.youtube.com/watch?v=ju73sWVtvU0&t=329s)** So, um, uh, so that's why we're also-- we, we have this new product called Model Farm, and Model Farm basically gives you access to, um, uh, models right into your IDE.

**[05:43](https://www.youtube.com/watch?v=ju73sWVtvU0&t=343s)** So all it takes is three lines of code to start doing inference. We launched with Google Cloud, uh, LLMs, but we're adding, uh, Llama, uh, pretty soon. We're adding, uh, Stable Diffusion.

**[05:55](https://www.youtube.com/watch?v=ju73sWVtvU0&t=355s)** And if you, if you're an LLM provider and wanna work with us and provide this, uh, on our platform, we'd love to talk to you. But basically, um, everyone will get, uh, there's some free tier here.

**[06:06](https://www.youtube.com/watch?v=ju73sWVtvU0&t=366s)** Everyone will get free access, at least until the end of the year, uh, to Model Farm, so you can start doing inference and start building AI-based products.

**[06:17](https://www.youtube.com/watch?v=ju73sWVtvU0&t=377s)** So, uh, next up I'm gonna bring up, uh, my colleague, the head of AI at Replit, Michele Catasta, to talk about how we train our own AI models, and we have, uh, one more announcement for you coming up. [cheering] [clapping]

**[06:43](https://www.youtube.com/watch?v=ju73sWVtvU0&t=403s)** Do you need a clicker? [laughs] All right. Thank you. All right. Hi, everyone. So today I'm gonna be talking about how we're training LLM for code at Replit, and I will explain why this weird title.

**[06:57](https://www.youtube.com/watch?v=ju73sWVtvU0&t=417s)** Uh, if you've been around Twitter, I think, um, a bit more than a month ago, you mu- you must have read this study from SemiAnalysis. And their point was, it's meaningless to work on small models trained on a s- you know, a limited amount of GPUs.

**[07:12](https://www.youtube.com/watch?v=ju73sWVtvU0&t=432s)** And that came as a shock to us because we had a very good success story back in May where we started to train our models from scratch and then, you know, Amjad and I and the AI team started to think, "Are we really wasting our time here?"

**[07:25](https://www.youtube.com/watch?v=ju73sWVtvU0&t=445s)** Um, I'm gonna try to convince you this actually is not the case. So our code completion feature on Replit is powered by our own bespoke large language model. We trained it on open source code, both published on GitHub and also developed, uh, by the Replit user base.

**[07:42](https://www.youtube.com/watch?v=ju73sWVtvU0&t=462s)** It's a very low latency feature, so we try to find a different sweet spot compared to what you might be used with other plugins. We try to keep our P-95 latency below two hundred and fifty milliseconds, such as the developer experience is almost instantaneous.

**[07:55](https://www.youtube.com/watch?v=ju73sWVtvU0&t=475s)** You don't even have to think about it, and the code is gonna be completed for you. At the model size that we were using, we have been state-of-the-art across the past few months.

**[08:05](https://www.youtube.com/watch?v=ju73sWVtvU0&t=485s)** And let's do a show of hands. Who has heard about our V1 model back in May?

**[08:12](https://www.youtube.com/watch?v=ju73sWVtvU0&t=492s)** All right. That feels good. [laughs] For a second, I feel like an AI star. Uh, jokes aside, so we released Replit Code V1 3B, uh, back in May. We got a lot of adoption, a lot of love, and also a lot of contribution.

**[08:25](https://www.youtube.com/watch?v=ju73sWVtvU0&t=505s)** And that's one of the key reasons why we decided to give it back. Uh, Replit's history has been built on the t- on the shoulders of giants, of all the people contributing to the open source space.

**[08:36](https://www.youtube.com/watch?v=ju73sWVtvU0&t=516s)** So we thought we should do exactly the same here. We should give back our model. And today I'm gonna be announcing Replit Code V1.5 3B, so the evolution of the model that we, we released back in May.

**[08:50](https://www.youtube.com/watch?v=ju73sWVtvU0&t=530s)** Let's go in detail, as Amjad was saying. So the next ten minutes we're gonna do a technical deep dive, and I'm gonna tell you how we built it and why it's so powerful.

**[08:58](https://www.youtube.com/watch?v=ju73sWVtvU0&t=538s)** So first of all, we followed a slightly different recipe compared to the last time. If you recall back, uh, in May, our V1 was a Llama-style, uh, c- code model, which means we followed a lot of the best recipes that Meta pioneered.

**[09:12](https://www.youtube.com/watch?v=ju73sWVtvU0&t=552s)** Uh, now we went, you know, one level up, and we are training up to three hundred tokens per parameter. So if you have been following a bit the history of LLMs, uh, even in, you know, two years ago, most of the models were undertrained.

**[09:24](https://www.youtube.com/watch?v=ju73sWVtvU0&t=564s)** Pardon me for the, for the word. It's not exactly, you know, technically speaking is not correct. But the truth is, you know, uh, mid-2022, the Chinchilla paper from DeepMind came out and it was like a big warning for the field.

**[09:37](https://www.youtube.com/watch?v=ju73sWVtvU0&t=577s)** Basically what that paper tells us is that we were undertraining our models. We should give them way more high-quality data, and in exchange we could train smaller models. So in a sense, we're amortizing training time for inference time, spending more compute to train a smaller, more powerful model, and then at inference time the latency will be lower.

**[09:56](https://www.youtube.com/watch?v=ju73sWVtvU0&t=596s)** And that's the key insight that we're gonna be carrying along, you know, this whole, uh, keynote today. Now converse differently from the V1, this time we also doubled the amount of high-quality data.

**[10:07](https://www.youtube.com/watch?v=ju73sWVtvU0&t=607s)** So we trained it up to one trillion tokens of code. It's ... The data mixture is roughly two hundred billion tokens across five epochs plus a linear cool down at the end that really allows us to squeeze the best possible performance for the model.

**[10:20](https://www.youtube.com/watch?v=ju73sWVtvU0&t=620s)** And Replit Code V1.5 this time supports thirty programming languages. And we also added a mixture coming from Stack Exchange posts that are oriented towards developers, so questions abou- about coding, questions about software engineering, and so forth.

**[10:36](https://www.youtube.com/watch?v=ju73sWVtvU0&t=636s)** So this is the basis of our data. Now let's go and take a look inside of the dataset that we used. So we started from The Stack, which is an initiative led by BigCode.

**[10:47](https://www.youtube.com/watch?v=ju73sWVtvU0&t=647s)** It's a group, you know, under the Hugging Face umbrella. Uh, very, uh, grateful about the work that these people have been doing. So basically they have built a big pipeline getting data from GitHub, selecting top repositories, cleaning up parts of the data, and then especially leaving only code that is licensed under permissive licenses such as MIT, uh,

**[11:07](https://www.youtube.com/watch?v=ju73sWVtvU0&t=667s)** BSD, Apache 2.0 and so forth. Out of this mixture we selected thirty top languages. And then really the key, uh, s- secret ingredient here is how much time we spent working on the data.

**[11:21](https://www.youtube.com/watch?v=ju73sWVtvU0&t=681s)** You must have been hearing this again and again. You know, every time you go to an LLM talk there is a guy on stage saying, "Uh, you should pay attention about the data quality."

**[11:28](https://www.youtube.com/watch?v=ju73sWVtvU0&t=688s)** Uh, I'm here to tell you exactly the same once again. That's probably the most important thing that you could be spending your time on, especially because the model I'm talking about today is trained from scratch.

**[11:38](https://www.youtube.com/watch?v=ju73sWVtvU0&t=698s)** So this is not a fine-tuning. All the models that we released have been trained from the very first token prepared by us. So it's extremely important to have high, uh, data quality.

**[11:48](https://www.youtube.com/watch?v=ju73sWVtvU0&t=708s)** So we, we took inspiration from the initial quality pipelines built by Codex, by the PaLM paper, and then we applied way more heuristics there. So we're filtering for code that has been auto-generated, minified, non-parseable.

**[12:02](https://www.youtube.com/watch?v=ju73sWVtvU0&t=722s)** Basically all the code that you wouldn't want your model to recommend back to you because it's not something that you would be writing yourself. We also remove toxic content.

**[12:10](https://www.youtube.com/watch?v=ju73sWVtvU0&t=730s)** And all this pipeline have been built on Spark. So I'm trying to encourage you to also think of working on your own models because pretty much a lot of the base components are out there available open source.

**[12:22](https://www.youtube.com/watch?v=ju73sWVtvU0&t=742s)** So you, you could really build the whole pipeline to train and serve an LLM with a lot of open source components. And as Swyx was saying, we have seen this crazy acceleration in the last nine months.

**[12:32](https://www.youtube.com/watch?v=ju73sWVtvU0&t=752s)** If you wanted to do this in twenty-twenty two, good luck with that. Uh, it feels like we're a decade ahead compared to last year. So it's pretty amazing, and I didn't even expecting myself, uh, the speed to move this fast.

**[12:44](https://www.youtube.com/watch?v=ju73sWVtvU0&t=764s)** The other insight that we kind of pioneered for the-- our V1 model and turns out to be very powerful also for this new one. So when we released the V1, a few weeks aft-after coincidentally, a very interesting paper has been published called Scaling Data-Constrained Language Models, and I highly recommend it.

**[13:02](https://www.youtube.com/watch?v=ju73sWVtvU0&t=782s)** It's a, it's a great read, and it's probably one, one of the most inst- interesting results in LLM, in my opinion. And this intuition allowed us to basically train the model to completion.

**[13:12](https://www.youtube.com/watch?v=ju73sWVtvU0&t=792s)** Rather than making trade-offs on the data quality, it allowed us to select a small, high-quality subset of data and then repeat it several times. The key finding of this paper is basically in these two plots.

**[13:23](https://www.youtube.com/watch?v=ju73sWVtvU0&t=803s)** I'm gonna be sharing the slides, so you know you can go and check the links. And the idea is your loss curve after you repeat data four or five times is gonna be comparable to training on a novel data set.

**[13:34](https://www.youtube.com/watch?v=ju73sWVtvU0&t=814s)** Okay? Now, not only this is very useful because it allow us to work only on high-quality data, it also allowed us to work with data that is exclusively released under permissive license.

**[13:44](https://www.youtube.com/watch?v=ju73sWVtvU0&t=824s)** Therefore, once again, for our w- one point five model, we're gonna be releasing it open source, and it's gonna be released with a permiss-- commercially permissive license. So you can use it. [audience applauding]

**[13:55](https://www.youtube.com/watch?v=ju73sWVtvU0&t=835s)** There we go. Just shoot us an email when you use it because I'm very curious [laughs]

**[14:05](https://www.youtube.com/watch?v=ju73sWVtvU0&t=845s)** if you're having a good time. So details about the model training. We changed a few things here and there. Slightly larger model. It's a three point three B. Uh, it's four K context where the old one was a two K.

**[14:15](https://www.youtube.com/watch?v=ju73sWVtvU0&t=855s)** We train a new domain-specific vocabulary, thirty-two K, so a small one. Uh, it, it helps us to achieve even higher compression on the data. Uh, if you've been reading again about LLMs, you know that s- in a simplistic-- from a simplistic point of view, they are data compressors, lossy data compressors.

**[14:32](https://www.youtube.com/watch?v=ju73sWVtvU0&t=872s)** So if your vocabulary allows you to get to pack even more data on fewer tokens, then you're basically bringing more signals to the model while you're training. And with this new vocabulary, we're squeezing, you know, a few percents extra, and it's a better vocabulary for code compared to what StarCoder or Code Llama are using today.

**[14:48](https://www.youtube.com/watch?v=ju73sWVtvU0&t=888s)** We trained on one hundred twenty-eight H100 eighty gigs GPUs, which are as rare as, you know, uh, gold at this point. [laughs] We, we've been on the MosaicML platform for a week.

**[14:59](https://www.youtube.com/watch?v=ju73sWVtvU0&t=899s)** And to our knowledge, this is the first model officially announced to be trained on H100s and released open source. So we're very excited about it. And we follow a list of LLM best practices.

**[15:11](https://www.youtube.com/watch?v=ju73sWVtvU0&t=911s)** So of course, we support FlashAttention. We have grouped-query attention, which allow us to achieve better inference performance. ALiBi position embedding, uh, latest optimizers in the game. And that, you know, is really the reason why at the end you will see very exciting numbers that I don't wanna spoil right away.

**[15:27](https://www.youtube.com/watch?v=ju73sWVtvU0&t=927s)** So let's start from the base model, and then there is surprise coming. Um, this is the evaluation Pass@1 on HumanEval. For those of you who never heard about it, HumanEval is a benchmark released back in twenty-twenty one by OpenAI, if I recall correctly.

**[15:42](https://www.youtube.com/watch?v=ju73sWVtvU0&t=942s)** The format is the following. You have a natural language description of a task in English and then expect the model to generate a self, a self-contained Python snippet that then is gonna be tested with a test harness.

**[15:55](https://www.youtube.com/watch?v=ju73sWVtvU0&t=955s)** So you generate code, and then you execute it, and you see if the, if the values, uh, in output are exactly what you expect. Now, an interesting evolution in the last few months in the field is we were not content on benchmarking exclusively on Python.

**[16:10](https://www.youtube.com/watch?v=ju73sWVtvU0&t=970s)** So we're also doing that across several different programming languages. And this is coming from the multilingual code eval harness, again, uh, built by BigCode, and they also maintain a very interesting leaderboard.

**[16:21](https://www.youtube.com/watch?v=ju73sWVtvU0&t=981s)** So what they do is they take models across, you know, uh, several companies and several open source contributors. They run the evals themselves, and then they compile this very interesting leaderboard.

**[16:30](https://www.youtube.com/watch?v=ju73sWVtvU0&t=990s)** So you will find us there, I guess, uh, in a few days. So, uh, from the left column, we have StarCoder 3B, which as of yesterday was the state-of-the-art model at the 3B, uh, parameter size across, uh, languages.

**[16:45](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1005s)** And today our V1.5 is basically optimal across every single language that you see on the list. But what gets me excited is not that much of the fact that we are, you know, more powerful than StarCoder with-- which has been released a few months ago.

**[16:59](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1019s)** What got me hyped, you know, when we were training it is that we're very, very close to Code Llama seven B. So as a reminder, Code Llama seven B is a Llama 2 model from Meta, the seven B version which has been trained on two trillion tokens of natural language.

**[17:14](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1034s)** And then it has an additional pre-training phase of five hundred billion tokens exclusively on code. So it's a model that is twice the size. It's two point five x more data, way more GPU compute.

**[17:26](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1046s)** So you see where I'm going. You know, we're getting very close.

**[17:30](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1050s)** How do we surpass Code Llama? Uh, here is the trick. [laughs] This is the, the other model that we've been training in parallel, and this is the repl-tuned version. And it means the following.

**[17:40](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1060s)** We further pre-trained it on two hundred billion tokens of code, this time coming from our own developers. So on Replit, when you create a public repl, it's automatically published under MIT license.

**[17:54](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1074s)** So we use this code to further pre-train our model. And we extract again thirty billion tokens of code, same languages, same data filtering pipeline to retain only the top quality ones.

**[18:06](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1086s)** We do these three epochs, then we do also linear cool down And we are using basically the languages that are predominantly popular for Replit users. So not the same list as we saw before.

**[18:18](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1098s)** If you go on Replit, I would say ninety-five percent of the people are mostly writing Python and JavaScript. These are the cool, cool languages of today.

**[18:26](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1106s)** Another key insight is our cutoff for this model is literally a few weeks ago. So if there is a cool new library that everyone is, you know, writing software for in the last month, our model is gonna be capable of generating code that, you know, follows that library.

**[18:42](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1122s)** So and we're gonna keep basically these models up to date so that we can follow the trends and we can make our developers more happy.

**[18:51](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1131s)** Here is the table that I love. So [laughs] we're back to this, uh, back-to-back comparison. Uh, on the very left we have our base model. Uh, we didn't add StarCoder here, you know, for sake of space, and also the mod- the base model is already, uh, topping it on every other language, so it didn't make sense.

**[19:09](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1149s)** Now we have Llama in between, and you can see why. Uh, we are on pretty much every language, uh, substantially better. So we have thirty-six percent on the OpenAI, uh, HumanEval benchmark.

**[19:21](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1161s)** As a reminder, um, I-- when I was working on PaLM-Coder [laughs], for example, that was our Pass@1 result, uh, that we publish, uh, in early 2022. Uh, that model was a five hundred forty billion tokens, so almost two hundred x larger [laughs] than this model and it achieves exactly the same HumanEval Pass@1 performance.

**[19:41](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1181s)** Uh, same code-davinci-001, if you go back to the paper, is getting exactly thirty-six percent. So we were pretty much amazed when this happened.

**[19:52](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1192s)** Now, why do we go through all this struggle of training our models? Not only because it's cool, you know, uh, we love to do this stuff, but there is a, there is a rationale behind it.

**[20:02](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1202s)** So we really want to go as fast as possible with the most powerful small model we could train. And the reason is all of our models are actually optimized for inference rather than for being awesome at benchmarks.

**[20:17](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1217s)** The fact that that happens gives us a lot of pride and also makes us feel good when we do a vibe check with the model and it performs as we expect or even better.

**[20:26](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1226s)** But it turns out that our key result is on a single model with no batching, we're generating, you know, above two hundred tokens per second. And we tune the architecture for speed in every possible way.

**[20:38](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1238s)** We're training a smaller vocabulary, as I was saying before. We're using a FlashAttention with a Triton kernel. We're using the latest GQA. So every single aspect is there to make sure that we can go as fast as we can.

**[20:50](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1250s)** And we optimize basically for the usage on the Triton Inference Server and acceleration frameworks such as TensorRT-LLM. They really squeeze, you know, the [laughs] last drop for NVIDIA GPUs. Now, the other very interesting insight is we work very hard also to make the model deployment go much faster.

**[21:09](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1269s)** So if you ever, you know, had the bad luck to work with Kubernetes in your life, uh, [laughs]

**[21:15](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1275s)** you know? You know how painfully it can get, you know, to get your pod, I mean, download all the dependencies and build it and yada yada, you know? So the very first time we brought this infrastructure up, it took eighteen minutes to go, you know, from clicking until the model was deployed.

**[21:29](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1289s)** Now if you wanna, you know, adapt to the load that the application is receiving, eighteen minutes, you know, looks like an eternity. Like, if, if there is a traffic spike, good luck with that.

**[21:38](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1298s)** Um, so one of our awesome engineers, Bradley, you're gonna find him at the booth later today-

**[21:42](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1302s)** Yes

**[21:43](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1303s)** ... brought this number from eighteen minutes to just two minutes. There is a long list of tricks that he used. I'm not gonna go through them. Just talk to Brad.

**[21:51](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1311s)** Uh, [laughs] the, the cool insight here is the fact now whenever we get more load, we can react very quickly, and that's how we serve a very large user base.

**[21:59](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1319s)** So the moment that Amjad announced AI for All literally ten minutes ago, we flipped the switch and now code completion is in front of all our users. And that's the way we made this happen.

**[22:11](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1331s)** Now, I've been asked several times, "Guys, why are you releasing your model open source? You put so much effort. Maybe, you know, that's a, that's an advantage for a company."

**[22:20](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1340s)** Um, it turns out that the moment we did it, we got a lot of adoption. And apart from a lot of love, which, you know, always feels good [laughs] and it feels good, you know, to chat with other people in AI, uh, that are using what we build, uh, we also started to get fine-tune versions, instruct tune versions

**[22:35](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1355s)** of that. And we are seeing a lot of people using our small model deployed in local, say with GGML, which goes super fast on Apple silicon, and they built their own custom prompts here where like GitHub Copilot alternative with Replit V1.

**[22:51](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1371s)** So we expect the same to happen with, uh, V1.5 in the next few days. As we speak also, if you go on Hugging Face, the model is available.

**[23:00](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1380s)** Uh, we're working on the README. Come to talk with Madhava at the booth. He's the mastermind behind it, so he's gonna tell you every single detail on how to make it run in production.

**[23:07](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1387s)** And we're gonna be here until tonight, so more than happy to play with the model together. Now, in the last minute I've left, I wanna give like a teaser of what we're gonna be doing in the next weeks.

**[23:18](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1398s)** So we align a few very exciting collaborations. The first one is with Glaive AI, and it's a company that is building synthetic datasets. And we're working on, on an IFT version of our models, so instruct fine-tune version over two thousand, uh, two hundred ten thousand, uh, coding instructions.

**[23:37](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1417s)** We're already seeing very exciting results. We wanna triple-check them and, you know, follow our Twitters, and the moment that we're sure that this is performing as we expect, it's gonna be out there and you're gonna be able to play with it.

**[23:50](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1430s)** Second announcement, we're also collaborating with Morph Labs. I think Jesse's here today and he's gonna run a session later explaining you exactly what, uh, this new format does. I'm gonna give you a teaser, and then, you know, go to Jesse's talk and he's gonna explain you all the details.

**[24:05](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1445s)** So we are design partners on the FIST format, which is Fill In the Syntax Tree. You might have heard of Fill In the Middle, this concept where you can take your file, split it in a half, and then basically if you're writing co- writing code in between, you can tell the LLM that the top of the file

**[24:22](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1462s)** is your prefix, the bottom of the file is your suffix, and you give this context to the model so that it knows which part it should fill. Now, we found that this format is even more powerful, is aware of the abstract syntax tree underlying the source code.

**[24:36](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1476s)** We're seeing very, uh, promising results already. And again, this will be out, you know, in just a matter of like a few days or weeks. Last thing, we have collaborations with, uh, Perplexity AI guys.

**[24:47](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1487s)** You might have used their labs. So it, it's a place where they host models incredibly fast, and the Replit V1.5 will appear there and you can start to play with it and get a vibe check by tonight.

**[25:00](https://www.youtube.com/watch?v=ju73sWVtvU0&t=1500s)** Thanks everyone. [audience applauding] [upbeat music]
