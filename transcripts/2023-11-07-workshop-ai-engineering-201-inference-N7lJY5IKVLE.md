---
title: "[Workshop] AI Engineering 201: Inference"
video_id: "N7lJY5IKVLE"
url: "https://www.youtube.com/watch?v=N7lJY5IKVLE"
upload_date: "2023-11-07"
date_precision: "exact"
duration: "1:43:16"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 17703
---

# [Workshop] AI Engineering 201: Inference

[Watch on YouTube](https://www.youtube.com/watch?v=N7lJY5IKVLE) · uploaded 2023-11-07 · 1:43:16 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/N7lJY5IKVLE-ai-engineering-201-inference))

## Transcript

**[00:00](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=0s)** [upbeat music] Uh, in the workshop today was everything that comes after once you've, you know, written your thin wrapper

**[00:25](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=25s)** around the OpenAI API to make your ChatGPT-powered app. You've acquired $100 million in venture funding at a four billion valuation, and now you're like, "Uh, g- what, what am I supposed to do next?"

**[00:40](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=40s)** Um, so we're gonna-- I'm split this into two parts so we can take kind of a break. It's like a three-hour long workshop. It's a long time. Uh, so in the first half, we're gonna talk about, uh, inference.

**[00:53](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=53s)** So about the... what exactly this workload is that we have given over to the, uh, the inference-as-a-service provider. What-- you know, what's the shape of it? Um, why do we need these expensive accelerators?

**[01:06](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=66s)** What are the other options available? Um, and we're gonna spend half of our time on that because that's a place where we can actually talk, you know, in engineering terms about constraints, uh, about, uh, service-level objectives and service-level agreements, uh, the kinds of things that, that lead to robust systems.

**[01:26](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=86s)** Um, and then we'll spend ninety minutes on the rest of the owl, uh, the rest of what it takes to make a successful AI-powered app, just because there's so, uh, very little to say just yet about how to engineer these robustly.

**[01:37](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=97s)** But we'll talk about what the, what the emerging consensus on what to do is, uh, so far and what tools are out there and available to start accelerating that process.

**[01:49](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=109s)** Um, so yeah. So for inference, what, uh, what are we talking about when we're doing inference workloads? How do we decide between using open and proprietary models, uh, to do that inference?

**[02:00](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=120s)** Um, where do those models live? Do they live on a device? Do they live in a cloud server? Um, uh, and then we'll, uh, spend some time talking about what it takes to self-serve inference.

**[02:14](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=134s)** Um, for the rest of the owl, we'll talk about architectures and patterns. So what are the emerging kind of, uh, patterns for usage of, of large language models in AI applications?

**[02:26](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=146s)** And we'll talk about monitoring, evaluation, and observability, which is how we try and actually improve applications that fit those patterns over time.

**[02:37](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=157s)** Um, yeah. Any high-level questions? Um, my mic's off. The Zoom is not hooked up. No questions?

**[02:47](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=167s)** Probably not. Still at a very high level. Um,

**[02:51](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=171s)** no? Just stretching. Great. Yeah, maybe we should all stretch. Um, yeah. So who, uh, who am I? And before we dive in, like, who am I and why should you listen to me tell you about any of these things?

**[03:02](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=182s)** So, uh, my name's Charles. I like to teach people about AI. I've been doing it for a while now. Uh, I went to Berkeley, studied neural networks back in the twenty tens.

**[03:11](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=191s)** Um, taught people about, uh, how to use them and Bayesian networks, RIP, um, for data science. Um, and then I worked, uh, in developer relations and education for Weights & Biases, um, a previous generation MLOps tool.

**[03:26](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=206s)** Um, generation times being shorter than Moore's doubling times, I guess, at this point. Um, and then for the last two years, I've been working with Full Stack Deep Learning, uh, teaching not just things like the math of machine learning or how to do monitoring of an ML application, but how to build an application that uses ML from

**[03:46](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=226s)** soup to nuts, uh, from the GPUs up to the user experience.

**[03:52](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=232s)** All right. So now let's dive into the first half here on inference and specifically what is actually going on. Why does it cost, um, so much to, uh, to ping OpenAI?

**[04:05](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=245s)** Um, and so generative model inference, the kind of inference that's done, uh, by these-- the generative AIs is, uh, you see when you use it as a-- via an API, you see a kind of data-to-data function where both sides of that data are, are human interpretable data.

**[04:24](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=264s)** So things like text, images, sounds and out come back new generated text, image, and sounds. So for example, this is from the PaLM-E paper from Google. You might show a picture of a restaurant and the question, "If a ro- robot wanted to be useful here, what steps should it take?"

**[04:39](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=279s)** And the output of this, uh, uh, language modeling generative API would be, you know, clean the table, pick up trash, pick up chairs, wipe chairs, put chairs down. Um, which could then be sent to a cleaning robot and now you've got something, you know, that's a, that's a pretty useful system there.

**[04:56](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=296s)** So this is what you see from the outside. Um, but as you start, like, digging in a little bit, you'll start hearing about things like tokens, um, and, and log probs and temperatures and, um, to understand what's going on and, and weights and networks.

**[05:13](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=313s)** And to understand what's going on, you have to realize that this has been broken down into kind of three pieces. One part that goes from what humans understand, like text and images and sound, to what neural networks understand, uh, and then one part that goes back, uh, and in between the operations of a neural network that operates

**[05:31](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=331s)** on arrays and returns arrays. So tokenizers take in text that a human can read and turn it into an array of numbers, a tensor. Um, just due to the kind of physics-y background of people in the ML community, they ca-- what people would call array is, I guess, in other software engineering communities, they get called tensors.

**[05:53](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=353s)** They also-- because they have, um, uh, derivatives attached to them a lot of the time. It's like there's a connection there, but really are an array of numbers.

**[06:02](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=362s)** Um, those tensors get turned back to things that humans care about, um, and in between neural networks map tensors to tensors.

**[06:13](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=373s)** This step is the bottleneck. This step is the hard part. There's interesting stuff going on in the sampling process. There's interesting stuff going on in tokenization. There's cursed stuff going on in tokenization.

**[06:23](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=383s)** Um, but this step is the bottleneck. This is where the me- vast majority of the engineering time is spent. This is where the vast majority of the compute time, the memory are spent, and this is the interesting part, and this is the part where the engineering focus, uh, needs to be.

**[06:38](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=398s)** Um, or this is the part that you farm out to somebody else. Um, so diving in, double-clicking on that, uh, tensor-to-tensor arrow at the bottom, that, uh, a neural network is kind of a, a fancy term for a composition of a bunch of tensor-to-tensor functions.

**[06:57](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=417s)** If you have a function that takes in an A and returns an A, you can just stack those one after another. Um, and that's what gives neural networks their kind of LEGO-y flavor.

**[07:06](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=426s)** You can grab, uh, bricks from one set and bricks from another set and, uh, attach them to each other.

**[07:12](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=432s)** Um, so this neural network, this is an ancient neural network, uh, the Inception v3 model from Google that was state-of-the-art in computer vision for a few months in the twenty tens.

**[07:21](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=441s)** Um, and each of those little blocks there takes in a tensor and returns a tensor. Uh, and so it starts with a tensor that looks like an image, so it's got a red, green, and blue channel.

**[07:33](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=453s)** It comes out something, uh, that 8-by-8-by-2048 example there. That's probably somewhere in the middle of the network. It's not the final classification output. Anyway, big block of numbers, and they get passed into each other.

**[07:46](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=466s)** Uh, and then each one of those is itself parameterized by a tensor. So it's not just like, uh, a map that you could kind of like write down by hand that's like add one to every entry or something like that.

**[07:57](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=477s)** Um, it's, uh, it's defined by like another big pile of, uh, of numbers, the weights and biases of the neural network. So this is, uh, the weights from the first layer of a computer vision network, the AlexNet that kicked off this, uh, whole deep learning revolution, um, and it's these, these are, these are little-- this is a

**[08:19](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=499s)** visualization of a little block of red, green, blue, uh, n-- uh, like tensor with three color channels in it. So humans can actually look at it and interpret it unlike the rest of them and see what's going on, that it's got little things for detecting edges and textures and color differences and things.

**[08:39](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=519s)** And so, uh, we want to run a big tensor-to-tensor map, and we are going to parameterize that with a big pile of tensors. And before it's time to actually serve users, those tensors need to be generated by the training process.

**[08:56](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=536s)** And back a, a couple of years ago, um, or even as recently as eighteen months ago, this would be the part where we would stop, talk about gradient descent, optimization, statistical learning theory, and, uh, you know, GPU acceleration and all the things that are needed to turn something into-- to, like, get those numbers, to get things like

**[09:17](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=557s)** that involving like grabbing, you know, Hoovering up a bunch of information from the internet, uh, without consent, um, and then crystallizing it into those piles of numbers. But nowadays, you don't have to do that anymore.

**[09:31](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=571s)** Specialized foundation modeling teams, uh, generate these weights, and then they either put them behind proprietary service or they share them with everybody else to use, um, and so we can skip past all of that stuff and jump into the actual application.

**[09:45](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=585s)** Um, uh, yeah. So any questions before we start talking about, you know, where those, you know, where those weights come from, uh, or, or rather what the various ways to get ahold of such a set of weights or to be able to use such a set of weights are?

**[10:00](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=600s)** Um, any questions at the level of what we're trying to do with inference?

**[10:06](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=606s)** Probably pretty clear. That's, uh, maybe a reminder from the one-oh-one stuff. All right, so now let's start diving a little bit deeper.

**[10:16](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=616s)** So you want to run an AI. Uh, your fir-- one of the first choices that you need to make, as is, you know, pretty common with, um, with software, is a build versus buy question.

**[10:28](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=628s)** Um, are you going to like m-- Are you gonna make this, uh, you know, out of existing open components, or are you going to, uh, are you gonna kick it off to a service?

**[10:39](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=639s)** So, um, there's in the proprietary corner, there are a couple of players. In the open corner, there are a couple of players. Let's walk through what those are and, um, what the sort of dividing lines are and why to choose one or the other.

**[10:54](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=654s)** So there's, uh, a number of proprietary modeling services, uh, like Anthropic's, though, uh, from whom we just heard. Uh, and the good thing about these proprietary models is that they are the most capable models out there.

**[11:09](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=669s)** Uh, so this is from the LMSYS, uh, leaderboard, maybe the, uh, the Hugging Face hosted version of that leaderboard. If you look at the, the top five models on that are all proprietary models, and they're all from OpenAI or Anthropic.

**[11:26](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=686s)** Um, so there are a couple of other players out there in, in the future that, you know, they could release really high-quality models. Um,

**[11:35](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=695s)** but for now, this is the, the, the state of things. So if you need the absolute highest level of intelligence in your application, uh, then you wanna roll with one of these.

**[11:47](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=707s)** Um, it's also often common to start with some of the most highly capable models and then kind of, uh, prove out your application there and then move to doing it, uh, like with a less capable model that's cheaper or easier to run, uh, the sort of like rewriting it in Rust or something.

**[12:06](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=726s)** Um, so the usual concern with using a proprietary service, there's a number of them, including things like vendor lock-in, um, but one of the, one of the ones that comes up immediately is like how much is it gonna cost me to use a proprietary service and can't I save money by doing it myself?

**[12:23](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=743s)** So the fact that the capabilities are higher with the proprietary models is one reason to say, well, you're not going to get exactly the same thing right now, um, using an open model.

**[12:33](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=753s)** Um, but then the other kind of kicker here is that the proprietary models are priced very affordably. Um, so this is something that's, that has been the case. Uh, this right quote here is from a blog post I wrote back in like January, um, when the only open large model was GLM-130B from Tsinghua.

**[12:53](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=773s)** Um, and at that time just like trying to get the thing running, uh, in a day I got to within an order of magnitude of the cost of OpenAI, but you know, on the up, on the upper end.

**[13:04](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=784s)** Um, and then more, for a more recent, uh, and more serious example, the folks at Honeycomb, uh, made a natural language SQL, uh, kind of transformation, maybe not SQL, but query language, uh, transformit- transformation, uh, AI product and like their opinion was that OpenAI was very inexpensive to run for their task.

**[13:24](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=804s)** Uh, and so you'll find it seems that like nobody's attempting to, uh, like extract rents from monopoly pricing the way that you can get with some proprietary services, uh, where they know that you have no choice but to pay them $10 million for a MATLAB license every year or whatever.

**[13:42](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=822s)** Um-

**[13:43](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=823s)** Not to pick on anything

**[13:45](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=825s)** ... not to pick on it. Sorry. For a license for an array programming language. [laughs]

**[13:50](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=830s)** Um. [laughs] Uh, yeah so and the costs here, you know, a, a dollar per a million tokens for Claude Instant, $10 for a million tokens for Claude 2, uh, relative to how much we're used to paying like humans for text.

**[14:04](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=844s)** You know, that's, that's like a pretty decent deal. Anthropic has been slightly more expensive than OpenAI without like a clear win on, um, capabilities, uh, but that's the current state of things.

**[14:17](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=857s)** They do have longer context windows which is kind of nice but, um, uh, but yeah most people for the pricing reason and the capability reason, uh, choose OpenAI at this time.

**[14:29](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=869s)** Um, so the bad thing about proprietary models besides like, you know, uh, hearing Richard Stallman screaming in the back of your mind all the time, uh, is that proprietary mode- models cannot offer you full control by dint of their like very nature as proprietary models.

**[14:47](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=887s)** Um, so Alex Graveley created, uh, Copilot, part of the team that created Copilot at GitHub, um, was celebrating that gpt-3.5-turbo-instruct, a recent release from OpenAI, had brought back log probabilities.

**[15:00](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=900s)** So you can see what... not just like what text did the model generate, but what probabilities the model gave each token along the way. And back when the, back when it was just the GPT-3 API and the playground you could see that information and that's where a lot of the like early work on sort of like

**[15:18](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=918s)** intuition about prompt engineering came from being able to see those numbers and there's all kinds of cool techniques that you can get up to if you have those log probs, um, and if you can manipulate those log probs.

**[15:28](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=928s)** Uh, so yeah you can read out confidence information, you can use it like during your development process to sort of like more gather more rich information about the system.

**[15:37](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=937s)** Um, and there's really, you know, you are, you're interacting with a probabilistic model and you can't see the model's probabilities you're like fundamentally hamstrung. Um, and so that was mid-September and then like a couple of days ago they turned that off.

**[15:52](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=952s)** Um, [laughs] and the reason why is because if you give somebody that amount of information they can start to reverse engineer your model pretty quickly. Um, and then you are stuck in the situation of IBM creating the personal computer and then a bunch of people with soldering irons and oscilloscopes turn around and make clones of your machine

**[16:09](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=969s)** like within a year. Uh, so proprietary models are like fundamentally disincentivized from giving you that level of control despite the fact that it's very critical for, um, for like actually effectively operating the system.

**[16:24](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=984s)** So there needs to be that capabilities edge, um, that like raw capabilities edge in order to, uh, make up for this fact.

**[16:33](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=993s)** Um, then lastly maybe some people work in an enterprise, uh, in this room. Don't, you don't have to out yourself, but maybe some. [laughs] Um, and if you're operating in this sort of situation you can't just ship a ping to an external API out there, uh, into your business.

**[16:52](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1012s)** You know, people want to know about governance. People want to know about GDPR compliance. Um, and the, one of the nice things about OpenAI's offering probably true about Anthropic by this point and definitely true about Google AI soon is there's a nice white glove enterprise tier of, uh, around this that gives you like right underneath like, you

**[17:15](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1035s)** know, launch an artificial intelligence application and achieve your childhood sci-fi dreams is built-in security and compliance.

**[17:22](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1042s)** Um, we will spend $20 billion on cybersecurity so that you don't have to. Um, so this like if you are in a situation where you need to like, you know, assuage concerns about data privacy, um, this sort of enterprise tier, um, yeah SOC 2 compliance et cetera is, uh, can be really critical for making your life easier.

**[17:45](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1065s)** Uh, any questions about proprietary models and such?

**[17:48](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1068s)** How much more expensive is it to run consuming the API versus the cloud rights?

**[17:53](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1073s)** Hmm. With, uh, with Azure?

**[17:55](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1075s)** Yeah.

**[17:56](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1076s)** I want to say that Azure was cheaper at the start. Um, but maybe it m- uh, I haven't ha- had any reason to use it. Um, so I'm, I'm not sure.

**[18:05](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1085s)** And uh, just a follow-up question. Like are there like any, um, trade-offs in general with regards to performance? I know-

**[18:15](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1095s)** Ah, so for... You mean for the enterprise tier versus... Yeah. So the o- the enterprise tier also offers, like, an actual SLA, which the OpenAI API, like, doesn't, um, and is, like, geared...

**[18:28](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1108s)** That's, that's, you know, that's maybe another very critical feature besides security and compliance. Like, they will promise that you will get a response and not, like, a 500. Um, and they have much more generous, uh, rate limits and things like that.

**[18:42](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1122s)** And I think they also offer, like, a little bit more control over stuff, so you might be able to do some fine-tuning that you can't do via the generic OpenAI API.

**[18:51](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1131s)** Oh, the fine-tuning for, for Azure, uh, limited to just, like, three models? Okay. Yeah. But there's also limits on the public API for fine-tuning, right? Yeah. Um, I personally did not find it particularly useful, the, like, fine-tuning API, both, like, hard to use and not clear benefits.

**[19:09](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1149s)** Um, I think the example from Gradient did show that, like, if you want to achieve a style and you don't want to spend money on, like, context to set up that style, uh, then maybe you can win with fine tunes.

**[19:21](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1161s)** But it's, like, it's not really a successful way to inject new information, so you aren't saving on the tokens that you would retrieve, um, and you have to pay more to inference a fine-tuned model, and that just goes down to the fundamental, like, you're asking them to do more work for you, um, and they can amortize that

**[19:38](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1178s)** cost over fewer users. And so it's just always going to be more expensive. Um, and so, uh, yeah, so that limits the utility of those fine-tuning APIs. Yeah. Please definitely, like, ask questions, um, uh, customize to what people are interested in.

**[19:55](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1195s)** And also, if I don't know about something, like, please do, uh, interrupt.

**[20:02](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1202s)** Great.

**[20:03](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1203s)** Google has Vertex.

**[20:04](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1204s)** Yeah. Yeah. So-

**[20:05](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1205s)** Do you know about it?

**[20:06](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1206s)** Uh, well, so Vertex is a little bit different from this, I think. Um, I think of Vertex, which I was gonna talk about later, as sort of like a...

**[20:16](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1216s)** something that I can launch my own services into as opposed to, like, uh, oh, here's a private version of the PaLM Bison API. But maybe, maybe... Is that part of Vertex?

**[20:27](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1227s)** Yeah, it's after the-

**[20:27](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1227s)** Okay. Great. Yeah. Um, so yeah, that's, um... So they're already available for Google AI. Does anybody know if Anthropic's AWS, like, uh, pri- like, enterprise offering is up yet?

**[20:41](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1241s)** Bedrock?

**[20:42](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1242s)** Yes. Yes.

**[20:43](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1243s)** It is. Yes.

**[20:45](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1245s)** Great. Yeah. I, like, refuse to make slides about this stuff more than, like, forty-eight hours in advance, and I still find myself getting cut. Like, yeah.

**[20:56](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1256s)** Yeah. So proprietary models and open source models, like, which ones you, are you betting on? Which one's good to invest? [laughs]

**[21:05](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1265s)** So the question was, uh, between proprietary and open models, which ones are you betting on? Um, gambling is illegal in the state of California, so yeah. [laughs] Um, uh, we'll get, we'll get there.

**[21:15](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1275s)** So, um, let's talk about the open models, and then we can answer or, uh, open up that discussion. Um, so open models are less capable but catching up, um, and their hackability is very powerful.

**[21:28](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1288s)** Um, so going back to that leaderboard that I showed, if you look at the next five out of ten, um, four of them are Llama 2 model. Uh, actually, so this column here, to be clear, is the license.

**[21:42](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1302s)** Uh, so the top five are proprietary, like there's no, uh, there is no license for those weights. Um, for the bottom five, they have, uh, special licenses. Um, so these are fine tunes of Meta's Llama model series, and this model series has, like, kind of captured mind share in the free and open source software world.

**[22:05](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1325s)** So m- a lot of the people who are, like, hacking independently, um, and, uh, you know, making public Git commits, um, and, you know, funded by the Linux Foundation and things like that, these people are working in the main on, uh, adjustments to or improvements to the Llama model series.

**[22:24](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1344s)** Um, and this is really critical because the secret to, like, the success of open source software in general is the ability to do this kind of, like, highly parallelized development where lots and lots of people are adding tiny little features and, like, you know, going out into the last mile and, and adding those tiny little things that

**[22:43](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1363s)** they need, um, and sort of like making use of all that, uh, work by others. So insofar as you're able to do that, you are able to provide useful open source software that can compete with software that's made by, you know, highly remunerated teams, um, you know, in, in Northern California.

**[23:03](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1383s)** Um, so the important question, uh, is this actually, uh, open source? So you'll notice these licenses here do not have friendly beloved names like LGPL or MIT or Apache.

**[23:16](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1396s)** They, they have, uh, a special unique name. Um, and that's because Meta's license for the Llama 2 weights, the Llama 1 weights were released under a research-only license and were only sent to certain people and then were immediately, like, torrented and the license was violated.

**[23:31](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1411s)** So they gave up on that, uh, on, like, fully controlling it. But they did say you cannot use the, uh, data or output to improve other large language models.

**[23:41](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1421s)** You can only use it to improve Llama models, um, and also release under the same license, which is pretty typical with open source, um, which, uh, is partly an attempt to sort of like capture this, like, as people are doing parallel development, they should only be contributing to the development of this, um, this branch.

**[24:00](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1440s)** Um, and then also, if your product's monthly active users in June of two thousand twenty-three was seven hundred million users or above, um, you're not allowed to use it.

**[24:09](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1449s)** Or sorry, you have to pay for a special license. Um, and that, uh... So apologies to anybody, you know, who's, um, you know, if you're running an app with more than seven hundred million users, um, uh, you'll have to go elsewhere, I guess.

**[24:23](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1463s)** But the Um, the key thing is that these are violations of the, like, sort of agreed terms of what makes something an open source license according to the Open Source Initiative, who, you know, has some, uh, claim to controlling how that term is used.

**[24:41](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1481s)** I didn't... They... I don't think they ever ended up getting a trademark. Um, but they, uh, you know, they are... got the community aligned around a small number of licenses that...

**[24:51](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1491s)** and around a key set of principles that include, like, you can't tell... You can't say who's allowed to use this software, for example, which is included in the Llama license.

**[24:59](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1499s)** So there's, like, uh, uh, they're... They have opened up a multi-stakeholder process to define open source AI. This is occurring at a time in which o- like, the meaning of open source is also being contested in sorta like software as a service, so things are a little, things are a little tense there.

**[25:16](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1516s)** Um, but hopefully we'll come to, uh, an agreement as a community on what that means. Um,

**[25:23](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1523s)** so this is a fast-moving space still, so just because you get mind share early on, if, like, things change rapidly, that doesn't mean, like, Llama's locked in forever. Um, so Mistral, for example, dropped a model like two weeks ago, um, that y- at only seven billion parameters was outperforming, um, like larger models in the 13 to 30

**[25:42](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1542s)** billion parameter range, and those models were outperforming the previous models, um, at their size. So there's, like, except insofar as those things, like, continue to get updated, um, you know, they, uh, yeah, they can be outcompeted.

**[26:00](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1560s)** Um, the other thing to watch out for is that there are a lot of people who are very excited about, like, taking on the Death Star of OpenAI or whatever and, um, get very excited about these open models.

**[26:10](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1570s)** There's also some political things about the politics of how ChatGPT likes to respond to questions versus the politics of how people who meet other people in Discords like to respond to questions.

**[26:21](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1581s)** Um, and that can, that sort of, like, enthusiasm can lead to, like, pretty big errors. So for example, there was a lot of excitement about these models that were take, take an open Llama model, uh, the, the weights from that, and then grab like 10,000 requests from the OpenAI API or scrape like r/ChatGPT or whatever, and then

**[26:45](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1605s)** just fine-tune. Like now there's a data set, use it to fine-tune the model, and those are the ones that were, like, up there on the arena, uh, on that, uh, like ELO ranking, um, from the leaderboard that I showed before.

**[26:59](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1619s)** Um, and the, there was a claim that these, uh, had like 90% of ChatGPT's quality. They're only seven billion parameters. Like, you know, people were, like, very enthusiastic about this back in April when I was talking about this.

**[27:13](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1633s)** A lot of people were like, "Why are you even talking about OpenAI anymore? We've, like, you know, Vicuna's done it." And like, yeah. Uh, so, um, this is a fake screenshot, uh, that's, uh, from a paper or that I modified from, from a paper about, uh, about this, this topic of how well these models work.

**[27:31](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1651s)** Um, so this is one output from a language model anonymized, um, on answer, uh, how does actor critic improve over REINFORCE? Um, so this is an algorithm from reinforcement learning.

**[27:43](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1663s)** So one language model says, um, actor critic algorithms are an extension of REINFORCE that combine both policy-based and value-based methods. Um, it's got a critic network, it's got advantage estimation, it's got function approximation.

**[27:57](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1677s)** So that's one answer. That's A. Answer B, uh, actor critic algorithms are a type of reinforcement lear- learning algorithm that improves the reinforcement algorithm by combining actor, policy, and critic value components.

**[28:09](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1689s)** Actor critic algorithms use a single critic. REINFORCE has a separate critic for each action. Actor critic algorithms learn a policy and actor simultaneously, but s- REINFORCE learns them separately.

**[28:19](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1699s)** Um, so, you know, those might seem fairly similar. So does anybody have a strong preference for, uh, answer A here?

**[28:31](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1711s)** Anybody have a weak preference for answer A over answer B here?

**[28:37](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1717s)** Some people raising like a, like a, a soft hand maybe. Yeah. Um, anybody have a strong preference for answer B?

**[28:48](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1728s)** Maybe one, maybe two. And a weak preference for answer B?

**[28:52](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1732s)** This one's got like a... They, they, they both got these nice numbered lists, you know, which looks very authoritative. Reminds me of a medium article, which is likely to be true, of course.

**[29:01](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1741s)** Um, uh, so the, uh, so, uh, answer B comes from, uh, I wanna say this was GPT-4. Yeah. Um, answer B comes from GPT-4 and... Oh, wait, wait.

**[29:18](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1758s)** Sorry. Answer A comes from GPT-4 and has the advantage of being correct. Um, answer B comes from one of the, uh, fine-tuned models, um, and is like gibberish, basically.

**[29:31](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1771s)** Um, and so this just, you know, like just having humans rate the outputs of, of language models in the way that a lot of those, uh, leaderboards were constructed, um, did not, like, it didn't have any grounding in the actual utility of the answers.

**[29:46](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1786s)** It was just a lot of people going like, "Looks good to me." Like, "Nice. Yes. Merge." Um, and [laughing]

**[29:53](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1793s)** um, without, like, knowing whether it was actually right or not. Um, and so, uh, there's a nice paper from some folks at, uh, Berkeley about, um, sort of walking through, like, what's going on.

**[30:04](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1804s)** Basically, the models are picking up style from a fine tune, which is things like that delightful little split into bullet points and like, you know, like a very authoritative and friendly educational style, um, but not like actual knowledge, not like reasoning capabilities.

**[30:21](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1821s)** And like a lot of people in the open modeling communities, like, sort of missed this or, like, willfully ignored it. Um, some of the sharpest people were definitely up on this.

**[30:30](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1830s)** Like, the Guanaco paper, for example, mentions that there's, uh, some issues with evaluation. Came out before this paper, um, but definitely a lot of people missed it.

**[30:40](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1840s)** Um, so the, the immediate question that comes up is like between these open models and these, uh, proprietary models, who's going to win long-term? Like, who should I bet on?

**[30:51](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1851s)** Um, and in some ways, I think that's a bit of a misguided question. Um, so consider operating systems, uh, like the first operating system roughly was System/360 from IBM on mainframes, extremely closed.

**[31:07](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1867s)** Um, in the '80s, there was a rash of operating systems, most of them closed. The original Xerox pilot on the Xerox Star, uh, was extremely closed. DOS and Win-- DOS was closed.

**[31:19](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1879s)** Uh, Mac OS at the time was like completely closed. Um, and there were Unix operating systems that were kind of like mixed. Um, then over time, the like closed versions of Unix lost out to more like friendly licensed ones, and in particular to GNU/Linux.

**[31:35](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1895s)** Um, and there's been a bit of a trend towards open, uh, open operating systems kind of taking more mind and market share over time. Like data centers have more Linux in them now than they did in two thousand and five and than, than they did in nineteen ninety-five.

**[31:49](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1909s)** But, uh, from what I can tell, it's still like seventy percent plus Windows,

**[31:54](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1914s)** um, for, uh, for operating web servers. In mobile phones, we also have an open operating system and a closed operating system, and these things have been able to coexist and serve different needs for different organizations throughout like the history of operating systems.

**[32:09](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1929s)** Um, and the same is true of databases. Uh, so back in the '70s and '80s, it was Oracle and IBM's DB2, um, which is still around, I found out.

**[32:22](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1942s)** Um, [chuckles] like you live too long in, in the, in San Francisco, and you forget that there are people who use IBM DB2. Um, in the '90s, there was some like consolidation around more open implementations of, of SQL, uh, and in the 2000s to 2010s, there was the NoSQL movement, but that was still like mostly open source databases.

**[32:45](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1965s)** Uh, so there's been a lot of like movement in the direction of open databases. Um, with streaming databases, we have both pro-proprietary and open options. If you look at the top ten, uh, databases as ranked by db-engines.com, which is...

**[32:59](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1979s)** Uh, you could quibble with the ranking thing, but the, the key point is that there are like... It's like half and half split between, um, between proprietary databases and, um, and open source databases.

**[33:12](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=1992s)** Uh, and that has been like relatively stable over time with like a soft, maybe a soft trend in the direction of open, uh, databases. Uh, so with these like very like la-language models, foundation models are this very like low-level s- uh, component of a software stack, more like an o- like an operating system or a database, I

**[33:32](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2012s)** think, than like, um, you know, than a SaaS app or a, or a UI. Uh, and because of that, they're likely to be subject to some of these same forces that say there's some people who want to work s- one way, there's some people who want it to work in another, and for some of them, that openness,

**[33:48](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2028s)** that hackability is gonna be critical. For others, the like reliability, the existence of a white glove enterprise version is gonna be really critical, um, and those will allow these two things to coexist.

**[33:58](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2038s)** Um, and, uh, yeah, and the CEO of Hugging Face liked my tweet when I said that, so it's probably true. [laughing]

**[34:09](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2049s)** Um, but I think a lot of people are like, "Well, no, but like who's, like who's gonna win? Like, um, who should I bet on?" Um, and I think the closest thing to an answer that I have is that if capabilities requirements saturate, if people no longer want the absolute smartest model out there, they just want a

**[34:26](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2066s)** model smart enough for XYZ, then open models will probably catch up and then like start to dominate. Um, the thing that keeps open models behind proprietary models is the extreme expense of maintaining a large research team and like, you know, continually constructing new data centers at an increased scale, um, uh, to the tune of like five hundred

**[34:46](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2086s)** million dollars in order to hit that next capability level before everybody else. But, you know, uh, uh, at a certain point, processors got fast enough that people were not like clamoring for the next upgrade as soon as possible.

**[34:59](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2099s)** Um, and at that point, we're starting to see like a little bit more opening up in the sort of like in the chip space with like RISC-V. Um, and so like a- like with, in any number of other technological domains, you've seen that when requirements start to saturate, um, then like open, uh, like open versions can catch

**[35:16](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2116s)** up. Um, if they are unbounded and it's like, you know, uh, what's a good example? Like RAM, like nobody has enough RAM, everybody wants more RAM. I don't think there are any like open like attempts to make like an open RAM architecture or something.

**[35:32](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2132s)** Um, and that's becau- and one reason why I think is capabilities requirements there are re-remain unbounded. Um, and so, um, if that's the case for, uh, cognition and AI models, then proprietary models should be able to maintain that edge in, in capabilities, which would sort of tilt the balance in favor.

**[35:51](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2151s)** More people would say, "Oh, no, I need this, this proprietary thing." Um, so it's the closest to an answer that I have. Um, yeah. Any questions on that front before we dive into, uh, um, where we actually run these models?

**[36:05](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2165s)** No.

**[36:05](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2165s)** I was curious, uh, what's the language support for these language, for these models? Like-

**[36:11](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2171s)** Yeah

**[36:12](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2172s)** ... can you use, um, you know, like a language other than English with these models?

**[36:17](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2177s)** Yeah. Um, so the question was what kind of language support do these models have? Um, and because it's only an API call away, you can of course use Python or Node or whatever you want.

**[36:29](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2189s)** Uh, no. So the question was about like these, these are language modeling like machines, what languages do they model? Um, and the basic answer is that the more text in that language that is available on the open internet, the better the language models will be on, on that language.

**[36:46](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2206s)** So they are like I wanna say GPT-4 is smarter in

**[36:53](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2213s)** m- maybe smarter in Malayalam than it is in Mandarin. Um, I forget. There's like some interesting inversions of like number of people who speak the language versus how, uh, how intelligent the language models are.

**[37:06](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2226s)** Um, so I think a lot of them release benchmarks that say like how multilingual is this language model and for which languages. Um,

**[37:15](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2235s)** there is... You run into the fundamental token constraint of like you need, uh, you need

**[37:22](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2242s)** existing la-- like you need examples of that language that you can get ahold of in order to train the model in them. Um, and there just are more English tokens.

**[37:32](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2252s)** Um, but for a given capacity, you can probably achieve like higher quality in a specific model by looking for, um, by looking for a model trained in that language.

**[37:44](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2264s)** So there's definitely some like good [REDACTED:age] [REDACTED:political_affiliation] European endeavors to make like a French language model that insults you if you ask it for stuff in English. Um, which it of course picks up just from reading French.

**[37:56](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2276s)** Um [audience laughing]. Um, but yeah. But the, but the core models, like they support English really well. The instruction fine-tuning and the RLHF is actually mostly applied to them in English since the annotators who, uh, enforce that policy, uh, through their examples are mostly writing in English.

**[38:15](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2295s)** Um, so fun fact, you can get ChatGPT to te-- and Claude probably to tell you how to build a bomb if you ask in the right low resource language.

**[38:22](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2302s)** Um, uh, just, uh, fun facts about language models. Um, yeah. So that, that does, that, that is a problem and it does sort of like inge-- uh, it has a multiplying effect on Engl-- the English language's kind of like cultural hegemony, um, which is a bit unfortunate.

**[38:39](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2319s)** Yeah.

**[38:40](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2320s)** So for the, for languages that are less represented-

**[38:44](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2324s)** Mm-hmm

**[38:44](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2324s)** ... is, um, is reasoning capability lower or is understanding lower? And also are there arbitrage opportunities in translating first, uh, English prompts for example translating first, um, and then doing the reasoning at that time?

**[39:01](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2341s)** Yeah. I'm unaware of any aca-- like, you know, any benchmarking work on this. My gut tells me that translating to English first, doing chain of thought, and then translating back to the original language would work better.

**[39:14](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2354s)** Um, you'd, you're kind of like wondering whether the lost in translation effect is bigger than the like boost of chain of thought in English. A lot of the like circuits in language models are very token specific.

**[39:27](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2367s)** Um, and then, yeah. So this is like the, like just one example. If you ask it who Tom Cruise's mother is, then it answers better than if you ask it that [REDACTED:gender]'s name's son.

**[39:39](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2379s)** Uh, I don't know her, her name at all, um, so I can't really do this example effectively. Um, ChatGPT wins again. Um, but the, uh, there-- So that's like an example of a very, of a token specific circuit.

**[39:50](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2390s)** It's like related to Tom Cruise. Uh, and so you can see like it's not reasoning the way that a person would or that, or that you would guess from like, you know, how, how you would think about a knowledge graph or something like that.

**[40:03](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2403s)** Um, and so that's where you get these unintuitive things. Um, but yeah.

**[40:09](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2409s)** So I saw you, um, used to or maybe still do a deep learning bootcamp-

**[40:15](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2415s)** Oh yeah

**[40:15](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2415s)** ... that you offer. And I was wondering, like one of the pieces of the whole event is, okay, there's these reasoning-as-a-service APIs now, right, where you can do a lot more things without having your own ML team.

**[40:29](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2429s)** Um, in your opinion, for the typical AI engineer who wants to build things, does it still make sense to learn some amount of deep learning, some amount of ML, you know?

**[40:40](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2440s)** And is it like just watch some videos, read some blog posts? Is it like actually do like a bootcamp? Is it like actually read some papers? Like what would you recommend?

**[40:51](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2451s)** Yeah. That's a great question. Um, for individuals, I think it's a matter of your personal interest in understanding the modeling. Like,

**[41:06](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2466s)** the, I guess the analogy I would immediately jump to is as an individual developer, you can get away with not knowing anything about databases. Like, I have done that.

**[41:15](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2475s)** I couldn't write a B-tree right now. I don't wanna ever learn how to do that, like, and to think about page sizes and yeah, it makes me ill to think about that.

**[41:24](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2484s)** And whereas I get excited if I wake up in the morning and I can think about Bayesian inference in language models. And so as an individual, I think you can like kinda be guided by your, like what you find most exciting.

**[41:36](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2496s)** As a team and as an organization though, if you have nobody who understands databases in your organization, you're probably gonna be in trouble. Um, just like it ends up like most applications require like pretty decent knowledge of databases and when they go down or when they need to be configured.

**[41:53](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2513s)** Even if you are using Redshift or, you know, you're using some managed service, being able to like understand some stuff about them is actually critical for debugging and being able to know when you need to switch managed services or like, yeah, or how to reconfigure them.

**[42:08](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2528s)** So I think like the direction that we're gonna go is to evolve there. It's a question of whether you wanna be a, a, a

**[42:17](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2537s)** site reliability engineer focused on LLM reliability or, um, you know, a, um, um, a modeling engineer or whether you want to be like more at the like application layer.

**[42:27](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2547s)** Um, yeah.

**[42:30](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2550s)** So just an interesting one. What's your personal opinion on this? There's a handful of companies that have got recent funding to build like vertical oriented commercial models for finance, healthcare, et cetera.

**[42:41](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2561s)** Yeah.

**[42:41](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2561s)** What's your opinion on those?

**[42:43](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2563s)** Yeah. So the question was what about these models that are foundational but s- like less broad? So it's like a foundational model for law, a foundational model for, um-

**[42:55](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2575s)** Healthcare

**[42:55](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2575s)** ... for healthcare. Yeah. I- Um, my experience has been that if you bet that some capability is not gonna be available in a language model, um, or in a foundation model, like you will get-- you will lose that bet.

**[43:12](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2592s)** Um, uh, so just as an example, in the deep learning boot camp, uh, we spent a long time trying to make an optical character recognition system. Uh, and it's like, you know, it's the like pinnacle of the class when you can finally like deploy a web service that does optical character recognition.

**[43:29](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2609s)** And that's like an accidental side feature of GPT-4V, and it's like better at it than the thing that we built. Um, and a lot of ML teams have experienced something like that.

**[43:39](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2619s)** Um, so I worry-- I would worry if, if somebody were like offering me that as a job opportunity, for example, I would worry that it's gonna get like scooped on either side by a hyper-specific model that's like ten times more efficient and isn't like a generic healthcare model, but is like a, um, uh, ultrasound for the heart

**[43:59](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2639s)** model. This is one I worked on before. Um,

**[44:03](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2643s)** yeah. Uh, or just send it to the ChatGPT API or to the GPT API.

**[44:11](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2651s)** Great questions. Um, so, uh, maybe another reason to think that there might be like a little more alpha in, in actually learning more about the models is, um, inference doesn't have to be executed over a network.

**[44:26](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2666s)** It doesn't have to be executed like in some central server. There are lots of reasons why you might want to execute your, uh, uh, your inference on an end user device.

**[44:39](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2679s)** Um, so we'll talk about the different types of end user devices and the different constraints they put on inference and the implications,

**[44:46](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2686s)** um, like engineering and strategic, and then also, um, talk about what the options are for doing things over a network.

**[44:54](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2694s)** Um, so running stuff for end users is li-- uh, like where the-- Sorry, the end user actually executes it themselves is not quite there yet, but it's like, uh, it's getting there and maybe a little bit faster than I personally expected.

**[45:07](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2707s)** Um, like I've run Llama 2, uh, thirteen B on this very laptop, um, without it catching on fire. Um, so there's, uh, there's some hope, uh, that there will-- that that will continue to get better.

**[45:23](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2723s)** Um, and so this, uh, this is critical for latency sensitive applications. So like being able to actually execute the inference at the same place that the user-- where-- at the same place where the user is.

**[45:37](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2737s)** Um, and the reason why it goes back to this, like this famous set of numbers every engineer should know from, uh, Peter Norvig and Jeff Dean at Google, um, which is that the time it takes to send a packet, just one packet.

**[45:51](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2751s)** So probably-- This probably isn't even a whole HTTP request. I'd have to check again. But let's just say you send information back and forth from like here in California to Europe and back.

**[46:02](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2762s)** It's a hundred and fifty milliseconds. Um, and there's like a number of kind of made-up numbers in the UX world about like how fast you need to be for something to feel interactive.

**[46:15](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2775s)** Um, so one of them going back to like the seventies or eighties is the Doherty threshold, which says, "If the user and the computer can interact with each other in under four hundred milliseconds," then the like human won't feel like they're waiting on the computer.

**[46:28](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2788s)** And as you're programming things, you won't like end up blocked on human input. Um, but you'll-- and you'll still have plenty of time for doing stuff in, in side threads and things like that.

**[46:38](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2798s)** Uh, so if you were s-- like if you have this like do a network call every single time, you're using up like a third of your budget just on like waiting for information to come back.

**[46:47](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2807s)** And now you're gonna spend a ton of engineering effort on like trying to find ways, things that you can do asynchronously during that like pa-- like that network call and like you can, you can work around it, but it is punishing.

**[46:59](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2819s)** Um, and that's like there are even tighter like reaction time things like if you have a self-driving car, um, you can't wait a hundred and fifty milliseconds to, uh, to find out that you need to brake.

**[47:11](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2831s)** Um, so, uh, yeah. So and the nice thing about this, uh, the other benefit to it, beside it being necessary in some places, is that if end users run the computation, then you don't need to pay for it.

**[47:27](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2847s)** Um, so your inferencing costs can be zero dollars, which would be, which would be great. Um, so the cost that you pay, um, is control. So you have less control over the execution environment.

**[47:41](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2861s)** Um, your ability to do telemetry and see what is going on is limited. Uh, people don't like it when you like carefully observe their activity using software on their machine.

**[47:52](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2872s)** But if they-- you put the same software at a URL, you can spy on them as much as you want, and they don't get mad. Um, so you lose out on telemetry.

**[48:01](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2881s)** You, uh, have to worry about compatibility with different execution environments, and you have to actually support past versions, unlike, uh, if you're running it as a service. Um, or rather if you like, you know, con-control the execution environment.

**[48:15](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2895s)** Um, so the things that are unlocked by this are some of the best applications here, uh, like some of the most exciting ones, especially to me. So, uh, used on smart-- used in smartphones, used in robots, used in wearables.

**[48:28](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2908s)** Um, so Google just in the past couple of days announced that the Pixel Pro 8, um, is gonna have, uh, large language models directly on device. Um, they mostly showed off stuff that looked like kind of like summarization and some like light image editing.

**[48:42](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2922s)** So not like full on like, you know, like, "Hey, Siri, um, why did the Ottoman Empire fall?" Like, I don't know what you talk about with ChatGPT, um, but, uh, like it's not quite that level, but it's a move in that direction and a trend we can expect to kinda continue getting that in-inference onto the device.

**[49:01](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2941s)** Um, so And, uh, there was also a recent hardware hack, um, on, like, using, you know, getting this inference on mobile robotics platforms. Um, and so there's- there was a ton of cool applications there like, um, yeah, some stuff with like three, like, point cloud rendering for, for your, for inside your house, like a Roomba you can

**[49:22](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2962s)** control with your voice. Very cool stuff. Um, the, the constraints that appear here, uh, that you'll have to engineer around are, like, very tight hardware constraints. So, um, there, there's memory limits, both disk and, like, VRAM and RAM are, like, are extremely tight and, like, current language models you can always trade more

**[49:47](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=2987s)** up to points where you're spending like ten... hundred thousand dollars on a machine, you can trade more money for smarter models. Um, and phones are down at like gigabytes, uh, low gigabytes of RAM.

**[50:00](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3000s)** Uh, like, yeah. Um, was running a language model on a single board computer, and that had like two gigabytes of shared RAM between the CPU and GPU. Not a lot of space.

**[50:10](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3010s)** Um, and the like real, uh, deep limit is power. Um, it's, uh-

**[50:19](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3019s)** Uh, or the-- Sorry, there's a limit on power, which is like an A100, uh, which you might use for inference, draws three hundred watts of power, and something like the single board computer was using the Jetson Nano, that's ten watts of power.

**[50:30](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3030s)** So a factor of thirty. Not gonna make that up anytime soon. Um, and underneath both of these is the problem of heat dissipation. Um, there's-- that's like a really, like, tough thing to deal with when you are in these like small environments, um, and like prevents them from just being like, "Oh, I'll just like make a chip

**[50:49](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3049s)** where you can actually move like nine petabytes a second," um, or like across an inch, and it's like, uh, like you just do some like back of the envelope math, and it's like that's gonna like egress so much heat, the thing's gonna catch on fire.

**[51:04](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3064s)** Um, so, um, yeah. This is-- We're talking about some hardcore engineering stuff here. Um...

**[51:13](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3073s)** All right. So the like mobile environments, uh, may be like further out in the future to get, uh, large capabilities onto them, but, um, not impossible. What about, um, what about other consumer hardware?

**[51:25](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3085s)** Desktops, um, which are a place where you could have video games with actual artificial intelligence in them, uh, operating system level assistance, na-native apps with these like kinds of features that we're starting to see in, um, in browser apps.

**[51:40](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3100s)** Uh, so you still ru- Like you run into even more heterogeneous hardware, and that's gonna give you different constraints depending on the system that you're on, and that is gonna require like really heterogeneous software to meet those constraints.

**[51:53](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3113s)** Like, you probably can't assume that everybody has an NVIDIA thirty series or later GPU, even though it would make your life a lot easier, and you probably can't assume that you can use up all the RAM on that, uh, uh, uh, you know, on that chip, even if it would make your life easier.

**[52:09](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3129s)** Um, I think the long term, we might be able to expect ecosystems to adjust around the requirements of these workloads a bit. So like kind of, uh, like make it, uh, like make cleaner interfaces for using these things, so you don't have to write fifteen different versions, um, or write a Makefile that looks like llama.cpp's.

**[52:27](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3147s)** Don't look at it. Um, uh, very scary. Uh, there's kind of a sweet spot actually in what look like next generation of video game consoles, 'cause you have, you've total authority to just use up as much of the system as you want.

**[52:40](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3160s)** People pay lots of money for them. They often build custom silicon based on what developers want. So that could be, if you're thinking about what you wanna be doing in like five years, seven years in this field, consider that as a possibility.

**[52:54](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3174s)** Lots of people would love to have, um, a real like human-like intelligence in the, um, uh, in the things they're shooting in their first-person shooter. You know? Like that, that I think that would make a lot of money.

**[53:08](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3188s)** Yeah.

**[53:08](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3188s)** Uh, when it comes to building, especially for mobile hardware with those constraints you're talking about-

**[53:12](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3192s)** Yeah

**[53:13](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3193s)** ... can you say a little bit about quantization and what that looks like?

**[53:17](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3197s)** Yeah. So the question was for mobile hardware, like what are solutions and specifically quantization. So, um, when one of the key constraints is memory, like just trying to make the size of the model smaller and the size of the computation smaller is helpful.

**[53:34](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3214s)** So the, like, people are pushing to try and take the parameters of language models down from being two bytes to one byte to half a byte to like a single bit.

**[53:46](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3226s)** Um, and I think people are kinda stalling out at the like half byte level. Um, and often to actually recognize those gains, you need to like write assembler and stuff.

**[54:00](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3240s)** It's like it can get pretty gnarly. Um, so that's often only like highly resourced teams working for a long time that they can actually see those benefits. Um, the other thing that people talk about a lot, uh, for like making models work on smaller devices is sparsity.

**[54:15](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3255s)** Um, and so sparsity means like, oh, there's this giant weight matrix, maybe most of them are close to zero, and maybe we can just like get rid of those.

**[54:24](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3264s)** Like, if we were gonna go to one bit, there's zero or one, like why not? There's zeros, and then zero is like a very easy number to work with.

**[54:31](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3271s)** Like you-- the number that comes out is multiply, it's zero. Add, you just keep the number. So it's-- you don't need like a full logic circuit to handle it.

**[54:39](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3279s)** Um, so there are some things that make use of sparsity. The problem is that the type of sparsity that neural networks need is called unstructured sparsity. You have just have zeros kind of like scattered around your matrix multiply, and the all the like existing easy to use has like, you know, Python API, uh, stuff is, um, uh,

**[55:01](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3301s)** is in structured sparsity. And so you get gains there, and it's like you might need, yeah, a lot like, yeah, hand-tuned CUDA kernels or yeah, to like actually take use- make use of unstructured sparsity.

**[55:13](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3313s)** So that's something y- if there's a ton of pressure, we could see those developments in five years or so, but, um, we haven't seen-- People have been thinking about that for almost, for like seven years, and it's like not made a ton of progress.

**[55:25](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3325s)** But yeah, helps definitely, has made it easier. And like Google has been able to fit decent amount of m- language modeling capabilities on a, uh, on a mobile device, um, using distillation and quantization and probably more secrets they won't share.

**[55:42](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3342s)** I had a dumb question. What's the size of these models in terms of memory? Like if you have-

**[55:48](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3348s)** Yeah

**[55:49](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3349s)** ... suppose you have to keep the whole model in memory-

**[55:51](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3351s)** Mm-hmm

**[55:52](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3352s)** ... for instance.

**[55:52](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3352s)** Yeah. Um, so the-- if somebody tells you a number like fifty B, you know, like Llama s- Llama-- Anthropic fifty-two B, Llama seventy B, that's billions of parameters.

**[56:07](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3367s)** And then the question is like how-- what, what-- how big is a parameter? Like, how many bytes? And the like-- They're trained or where they, the way, the way they come out of the factory is two bytes per parameter.

**[56:18](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3378s)** So take the number that somebody gives you, multiply it by two, and then the B is giga. So like a small Llama model is like fourteen gigabytes, seven B times two, fourteen gigabytes.

**[56:32](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3392s)** So not gonna fit that in phone RAM. Uh, and that does make, yeah, doing this, uh, a lot harder. Um, you can do thing-- You can like try and do stuff with paging, like put stuff on the disk, bring it, bring it into RAM, then like execute with it.

**[56:46](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3406s)** Um, but that like slows things down a ton. Um, so in general... Yeah?

**[56:52](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3412s)** Four bytes per parameter?

**[56:53](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3413s)** Hmm?

**[56:54](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3414s)** Four bytes per parameter?

**[56:55](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3415s)** So y- people used to train in float thirty-two and release models in float thirty-two. Maybe-

**[57:00](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3420s)** Yeah

**[57:00](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3420s)** ... I thought the Llama models were released in float sixteen. No?

**[57:03](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3423s)** It's only float sixteen usually.

**[57:05](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3425s)** Yeah, a lot of the, like a lot of people would train in this new like Google Brain float, uh, thing, and then they, they're doing that because they want to be able to use float sixteen and so have two bytes per parameter.

**[57:16](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3436s)** But like definitely the... So the like the default before that was four bytes per pa- per parameter. And e- before that, when people were doing scientific computing with graphics, with graphics cards, like, um, people at the national labs, the default was like four bytes per parameter.

**[57:32](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3452s)** Like, um, or sorry, eight bytes, sixty-four bits, um, because they really needed that like high precision and high range. Um, and yeah, but now the trend has been to push them lower, and many model releases are now like already two bytes, sixteen bits.

**[57:49](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3469s)** Yeah. Um, and now Georgi Gerganov is like immediately converting them down to four bits, uh, and three bits, um, which is like wild. Like, what does that even mean?

**[58:01](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3481s)** Um, like a non-power of two. It's scary. Unsettling. Um, okay. So, uh, with-- There's another execution target that gets you a lot of the benefits of desktops, which is like you have a beefy machine to run on, and it's not yours, so you don't have to pay for it.

**[58:23](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3503s)** Um, but then you get a more homogeneous execution environment, which is the browser. Um, so this is not like a web app where they like talk to a model running a service, but like there is a model inside of the browser that runs inside the browser's like runtime.

**[58:37](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3517s)** Uh, and that like the homogen- homo- homogenization environments would be very huge. Um, right now, this is kind of like awaiting some technical improvements in the world of browsers.

**[58:47](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3527s)** So there is a target in WebAssembly that you could compile your programs down to, um, and in principle run them. Uh, the support for, uh, GPUs is very gross.

**[59:00](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3540s)** Um, there is, uh, a working draft from the WWW Consortium for WebGPU, which would make it cleaner and easier to use. Um, so that would help the like ecosystem, the like stack and ecosystem around this for other kinds of web applications is developing, will ma- like maybe lead developments in using this for, uh, delivering inference.

**[59:21](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3561s)** Um, you have a new constraint distinct from the other ones, which is you now, at least as it stands right now, you would need to deliver weights over the network.

**[59:31](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3571s)** And so now it's like you're, you're, you have kind of the model size constraints that you might associate with mobile hardware, um, but only during the like first load.

**[59:41](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3581s)** Um, so, um, there are probably clever ways to get around that, like progressively delivering them, um, or, uh, like browser, uh, companies sort of agreeing to incorporate some foundation models into the actual browser runtime thems- itself.

**[59:57](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3597s)** Um, so like inside of, uh, like a, uh, like V9, uh, an update to V8 with a foundation model already built into the runtime, that would make your life a lot easier.

**[1:00:10](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3610s)** Um, so this like would, uh, yeah, browser assistance, maybe sort of like general, uh, like executing apps inside of a browser that feel more like native apps, um, that's the potential applications here.

**[1:00:23](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3623s)** But, um, still a little, um, at the edge.

**[1:00:30](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3630s)** That was a pun, I guess, at the edge.

**[1:00:33](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3633s)** Um, okay. So because... Oh, yeah. Question.

**[1:00:38](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3638s)** Uh, how many gigabytes is a small and a large model right now?

**[1:00:42](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3642s)** A small and a large model. So when I hear

**[1:00:46](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3646s)** small, large language model, first I cringe internally, and then I accept GPS system, ATM machine, whatever. Um, so a small large language model, in my mind, is something that has like kinda limited Ability to like speak and interact with.

**[1:01:06](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3666s)** And that's what you see at like the like thirteen billion to thirty billion parameter range. The like the medium size is like the seventy billion parameter range, which is like the largest open models.

**[1:01:18](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3678s)** And then like a true large language model, the ones that like make people scared about losing their jobs, are generally like mixtures of seventy to a hundred billion parameter models or maybe they are themselves two hundred billion, 280 billion parameter models.

**[1:01:33](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3693s)** Yeah. So then for all of those, take that and multiply it by, we'll call it two, um, to get the number of gigabytes. So like half a terabyte for the, um, for like a, you know, PaLM.

**[1:01:45](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3705s)** Well, a whole terabyte for PaLM 540B, um, which is one of the larger ones ever trained.

**[1:01:50](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3710s)** I guess the context was like if they are preloaded in the browser-

**[1:01:54](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3714s)** Mm-hmm

**[1:01:54](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3714s)** ... it would have to be a smaller one, right? It's still in the tens of gigabytes. Am I missing something?

**[1:01:59](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3719s)** Um, yeah. I... It's been a long while since I downloaded a browser to my computer, but I wanna say the, the package that you download to install a browser is in the like couple of gigabytes range, right?

**[1:02:09](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3729s)** No, I think it's like hundreds of megs.

**[1:02:11](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3731s)** Hundreds of megs?

**[1:02:12](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3732s)** Yeah.

**[1:02:12](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3732s)** Really?

**[1:02:13](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3733s)** Yeah. They actually download the whole thing in the installer.

**[1:02:16](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3736s)** Uh, yeah. Oh. Uh, no. Wait, so you download an installer and then you have to download... Anyway. Yeah, so if, if people want in- to install stuff that's only a few hundred megabytes, then that's a non-starter.

**[1:02:29](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3749s)** Um, I guess I expect a Linux distro image to be in the like couple of gigabytes, like if I'm playing around with containers. So that's, um, uh, that's like another anchor point.

**[1:02:41](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3761s)** Um, and also if for those things we're probably talking like two, four, eight years before that kind of like standardization effort agreement like happens. And we can hope that internet speeds will increase in that time to match the increasing needs, uh, uh, of the internet.

**[1:02:59](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3779s)** Um, but yeah. The, that's... It's a pretty tight constraint and like probably looks a lot more like mobile stuff for a very long time.

**[1:03:07](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3787s)** Um, yeah.

**[1:03:08](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3788s)** Uh, programming languages like Mojo or Modular, do they change any of this math?

**[1:03:15](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3795s)** No. I think like right now w- I've been kind of assuming that you're doing stuff relatively efficiently. And to be honest, like PyTorch is like pretty good at this already.

**[1:03:24](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3804s)** Like, um, the fact that the application layer is written in Python isn't the problem. Um, but yeah. Good question.

**[1:03:33](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3813s)** I have a question. I was curious, what's the cost of inference like?

**[1:03:36](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3816s)** Yeah.

**[1:03:37](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3817s)** Inference on CPU versus inference on GPU. Uh, is it like just the latency or?

**[1:03:43](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3823s)** Yeah. Um, I think we'll come to that in, uh... Once, like wanted to talk about, um, after we talk about running AI over network, talk about the actual inference workloads.

**[1:03:53](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3833s)** Um, so we'll definitely get to talking about that. I don't think... I'm not gonna have a price number to give to you. Um, but you have to take whatever tokens per second you can get and then like however much you're spending on GPUs, um, and then convert that into a dollars per token.

**[1:04:10](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3850s)** Um, and that's gonna give you something you can compare to the like model providers. Um, and until you put some decent optimization into it, you aren't gonna match them.

**[1:04:20](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3860s)** Um, you did ask about CPU inference. That is rapidly evolving. I think there are cases where you can kind of like compete in price there, but um, yeah. We'll cover that more later.

**[1:04:32](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3872s)** Uh, it seems like... Well, let's put a pin in those two things, and we'll come back to them after we talk about the, like... Really the thing that almost everybody's gonna do like immediately after they leave is gonna be run AI somewhere in a data center.

**[1:04:45](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3885s)** Um, but those are important questions long term. Okay. So, uh, like, uh, the running stuff on end user devices has a lot of reasons why it's not so great right now.

**[1:04:57](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3897s)** So what, what, what do you get when you run AI in a, in a, AI workloads in a data center? Um, the biggest win is simplicity. Uh, the biggest pain point is latency, as we've already discussed.

**[1:05:08](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3908s)** Um, so simplicity, like you just, you control the whole environment. It makes your life a lot easier. Yeah.

**[1:05:13](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3913s)** You said that latency is the biggest pain point. Is that really a thing for LLMs compared to like vision models? Because like anyway the tokens that you can infer per second are quite a bit slower than any of the network latencies that we talk about.

**[1:05:28](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3928s)** Yeah. So I would say that you can... Let's see. So the question is whether latency is actually a problem. So, um, if you need to do like back and forth, like you need to get something back from the OpenAI API, then possibly like call it again with some added context or like run some if statements and then

**[1:05:48](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3948s)** send it back. Now you're looking at like multiple network calls, and you could avoid all of that overhead if you were running things locally. So that's an example of the case where people would run into a latency problem.

**[1:05:59](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3959s)** But locally, you're gonna get way lower tokens per second anyway. So you're completely dominated by the time it takes to generate tokens.

**[1:06:09](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3969s)** So tokens per second is a throughput number, not a latency number, right? So it doesn't matter if your tokens per second is half-

**[1:06:16](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3976s)** So it doesn't-

**[1:06:16](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3976s)** If your tokens per second is half that of what OpenAI is getting, but you only need to generate thirty tokens, right? That then it, like the, the latency number is going to be the larger one even though your like throughput is lower.

**[1:06:32](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=3992s)** Like this is definitely something that people have run, like run into when you have like highly interactive things. Um, like there definitely... So there-- To be clear, there are tons of applications in which you don't feel this pain.

**[1:06:44](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4004s)** Um, and like ChatGPT, for example, is at this point, like the latency of the response from the machine is not really the problem. Um, so yeah. It's not guaranteed to be a pain point, uh, I would say as well.

**[1:06:57](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4017s)** Um, yeah. Um, so Yeah, and I guess I'm also kind of maybe imagining situations that are closer to the computer vision case in which you need cognition.

**[1:07:13](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4033s)** Well, in the, in the computer vision case, you need rapid responses because it's like in the motor loop of a system, for example. And if we want to use language models as the cognitive component of a m-- of a moving system, then they would need latencies like that, um, like in the tens of milliseconds or something.

**[1:07:28](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4048s)** Yeah. Um, and, uh, you are never going to be able to achieve that over a network.

**[1:07:36](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4056s)** But yeah, great question. Um, all right, so inference-as-a-service providers, this, it makes it re-- super easy to get started. It's what, you know, when you're using OpenAI, they are inference-as-a-service provider.

**[1:07:46](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4066s)** Um, also all the proprietary models basically live here. There's not some, like, way that they would ship you the model and you could run it in its proprietary license, um, that doesn't exist yet.

**[1:07:56](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4076s)** Um, open models are also available. So like, if you want, if you want to bet on the, the like open ecosystem, uh, you can use a service like Replicate, um, that will, like they'll run, uh, open models for you.

**[1:08:10](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4090s)** It's, uh, generally like easy to get started. It's not that much more expensive than running it yourself in a lot of cases. Um, but you have limited control of the model.

**[1:08:20](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4100s)** Um, for proprietary models, we already talked about how you would have less control kind of inherently. Um, for even for people who are providing open models since they don't have IP they wanna protect, in order for them to like serve it cheaply to you, they need to have like, and to have like an economic win that they

**[1:08:37](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4117s)** can like pass on to you, um, and like keep a little bit for themselves. They need to do something like amortize costs across many users of models, many more than, than you have.

**[1:08:47](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4127s)** And that requires some amount of homogeneity of usage. Um, and it's like right now it's proven to be like pretty hard to give people control while also giving them homogeneity of usage.

**[1:08:56](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4136s)** Um, for something like AWS, they came up with really smart ways to cache pieces of containers so that the fact that everybody's using kind of the same software allows them to amortize while also giving customization.

**[1:09:09](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4149s)** Um, but people have not figured out a similar trick for, um, for language models or image generation models yet. Um, so y- you don't have as much control as you would have yourself.

**[1:09:23](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4163s)** Um, so new constraints arise. So there are things like API rate limits. Um, and now this is sort of like a cost management game. You look at this as like, um, rather than like paying up front, uh, for compute that you have, and then you think about maximizing the use of that compute, you think the other direction.

**[1:09:43](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4183s)** You try to minimize your use of compute while fitting the rest of your constraints. So it's a very different feeling if, you know, if you ever switch between having your own compute and switching to cloud.

**[1:09:52](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4192s)** It's the same idea. Um, yeah. Uh, so,

**[1:10:01](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4201s)** right, I-- so you could do that inference yourself, so rather than having somebody else do it for you. Um, and this works pretty well and is getting easier every day.

**[1:10:11](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4211s)** So cloud, like this is like running stuff on a public cloud, um, is like one of the most popular choices for how to run ML workloads. Um, and for like SaaS in general, um, there's some specialist cloud providers in this space, um, like Lambda Labs, that can be like very competitive.

**[1:10:30](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4230s)** They're like often cheaper than the, um, than the like big three. Um, and it's a nice balance of control with like complexity and ha-- like which things you actually care about having to deal with versus not.

**[1:10:43](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4243s)** Um, it can get expensive over time. It's definitely like, you know, more expensive than, um, uh, like over a long period of time than if you bought the stuff yourself.

**[1:10:52](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4252s)** Uh, GPUs sometimes feel like second-class citizens in especially a lot of the like big public clouds. Um,

**[1:10:59](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4259s)** uh, Google Cloud's a bit of a distinction there in that you can just a- add GPUs to any instance, which is kind of nice, but in other, other, uh, public clouds that's not really the case.

**[1:11:10](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4270s)** Uh, and again, this is like, uh, a cost management problem. And, um, the-- one of the popular ways to solve the cloud costs is to just agree to a large deal up front, and now you're starting to get, uh, some of the illiquidity associated with actually build-- buying hardware.

**[1:11:27](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4287s)** Um, and you start to get some of the like vendor lock-in, um, that you would also associate with that. Um, so the, you have the opportunity to kind of like trade those things off, but, um, they are your constraints to work with.

**[1:11:40](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4300s)** Um, did wanna call out that there are some serverless approaches which gives you some of the like usage ba-- like really tightly usage-based pricing associated with inference-as-a-service providers, um, but also the like control associated with like, you know, have, uh, renting servers in the cloud.

**[1:12:00](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4320s)** And by this, by serverless, I mean anything with like scale to zero semantics and pricing, um, uh, that doesn't involve you having to like literally manage servers. So like thinking about the operating system, uh, for example.

**[1:12:13](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4333s)** Um, and that offers high availability. Um, this is an, like a relatively new category in software in general, and especially in machine learning. There's a couple of players here.

**[1:12:22](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4342s)** Um, Modal, uh, Labs is one that I like quite a bit 'cause it doesn't just do the ML stuff, though it is very good at it. Um, Replicate, which also does inference as a service, will do this.

**[1:12:33](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4353s)** Uh, Hugging Face Spaces recently changed their endpoints to scale to zero. Um, and there's also, yeah, Banana.dev and, and others. Um, the good thing is that it's like easier to get started, especially if you're not like a cloud ops person, um, and very inexpensive at low traffic.

**[1:12:50](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4370s)** Like you only have to pay when you have traffic. And if you're like running a small-- If you're running a demo that only needs to be up when you're showing it to, um, investors or if you are working on a tiny feature at a large organization, then you might have very low traffic patterns. [plane flying]

**[1:13:08](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4388s)** Oh my. It's, uh, it's Fleet Week, I think, so that might be the Blue Angels. Um, yeah. Um-

**[1:13:17](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4397s)** Scale to zero means that you, um, when there are no requests, you are not... When your requests go to zero, the amount of resources that you are using and being charged for also goes to zero.

**[1:13:32](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4412s)** Yes. Um, so yeah, for a while, Hugging Face, uh, end- spaces, endpoints, they changed the... There's inference endpoints, and yeah. They, uh, for a while it was like it could scale down to one, and it would auto-scale.

**[1:13:48](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4428s)** So there's like having a cloud server with auto-scaling built in, and then there's that thing, but then it also scales to zero, and you don't have to think about server management.

**[1:13:57](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4437s)** And that, that like is the combination that it's the original like AWS definition of serverless that has kind of fallen. Not everyone goes by the [REDACTED:age] ways. Um,

**[1:14:08](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4448s)** yeah. So inexpensive at low traffic. When nobody's calling your API, um, you don't pay for anything. If you like come up with a feature, it doesn't work, then doesn't matter.

**[1:14:17](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4457s)** Um, the bad news is that you kind of generally lose like tight control over auto-scaling behavior that you could have if you were like, you know, if you have a, you know, Kubernetes team to work with, they can very tightly set it up so that the auto-scaling is- delivers exactly the throughput and latencies P99s that you promised.

**[1:14:40](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4480s)** Um, and you kind of give all over some of that control to these serverless providers who are themselves probably running Kubernetes, but for a lot of people. Um, and then the re- the thing that has kind of prevented this from being as successful as maybe serverless architectures in many other places is latency.

**[1:15:00](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4500s)** Um, so when your... It shows up as, uh, kind of P99 latency, so the 99th percentile of requests that hit a point when you need to do auto-scaling. Um, the...

**[1:15:14](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4514s)** You need to get the weights of the model you're using into, uh, not just off of disk and into RAM, but then from there into the RAM of the accelerator, and that takes, uh, like that can take a very long amount of time.

**[1:15:31](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4531s)** And so you're looking at like thirty-second, one-minute, three-minute cold boots in some cases, 'cause you are moving, uh, half a terabyte of data around. Um, and so that's a place where people could maybe come up with these like clever ways to, to cache and share.

**[1:15:47](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4547s)** Um, but yeah, it's the memory constraint that you hit in other domains showing up like in disguise as latency. Um, and, uh, yeah. So the... Like you still are probably gonna be thinking of this in terms of like cost management and, and cost reduction as opposed to like resource maximization.

**[1:16:06](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4566s)** Um, yeah.

**[1:16:07](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4567s)** Uh, yeah. So like that's not necessarily always true, like with, with large models-

**[1:16:16](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4576s)** Yeah

**[1:16:16](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4576s)** ... things like Cloudflare Workers, um,

**[1:16:24](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4584s)** Yeah. So, uh, the point was about Cloudflare Workers. So I did see that Cloudfl- I didn't include them on the slide, but Cloudflare actually recently released these like GPU workers, which is their entry into this, and I haven't had time to play with it, so I don't know that much about it.

**[1:16:37](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4597s)** Um, I think if I need to go from not consuming any of your resources to having a terabyte of my own personal bytes like in the VRAM of a GPU, I find it hard to believe that they don't have a latency problem there.

**[1:16:57](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4617s)** Like, so that was-- But so I'd be cur- I'm curious what the s- what you know about the solution. Yeah.

**[1:17:01](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4621s)** I work there. [laughs]

**[1:17:01](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4621s)** Yeah, yeah, yeah.

**[1:17:03](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4623s)** Um, with, with these new-

**[1:17:04](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4624s)** Yeah. That's interesting. I'd, yeah, I'd love to hear about that. That's been my experience with the other serverless GPU providers. So I'd love to hear more about the Cloudflare Workers and, um, yeah, if that goes away, then serverless becomes a much more competitive way of delivering inference.

**[1:17:20](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4640s)** So yeah. Um, so, uh, I maintain a page for Full Stack Deep Learning that has information about, uh, like cloud GPUs and serverless providers' pricing and, um, uh, and what compute they provide.

**[1:17:34](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4654s)** Um, so you can check that out from the slides later if you're interested. Um, all right. And then last, uh, let's talk, um, like actually what if you actually physically owned the computers that the inference ran on?

**[1:17:51](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4671s)** Like, uh, you can do that. Uh, and rather than having to like actually, you know, construct a building which onl- y- which maybe the largest, uh, enterprises could go, uh, go about, uh, using a co-location facility isn't so bad.

**[1:18:07](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4687s)** Um, and there's more reason to do this than for other kinds of workloads. And in particular, there's actually room to beat a lot of the major public clouds, which is why there's competitive clouds like alternatives in this space.

**[1:18:21](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4701s)** Uh, a lot of data centers that have been like around or which-- w- that were designed before twenty twenty-one or so are configured for like disk and network-heavy workloads rather than power-heavy workloads.

**[1:18:33](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4713s)** So even if you can, uh, get a hold of like, uh, thirty thousand A100s, you can't just necessarily put them in the same US East data center that used to run, uh, u- that was designed for like, uh, running databases.

**[1:18:48](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4728s)** Um, it's-- so it's capital intensive but ends up being cheaper in the long run. You have total control if you, if you need it, uh, which is awesome. Um, but it's very hard, very rare skill set, um, because it like kinda crosses this like the ML stuff and the, the, the hardware stuff.

**[1:19:06](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4746s)** Um, and all of these people can go and work for OpenAI for like a million and a half a year. So, uh, uh, good luck holding on to them.

**[1:19:13](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4753s)** Um, yeah. Uh, and the biggest constraint that shows up is illiquidity. So you're gonna make a big bet on what this looks like. For example, that inference is not gonna move onto CPU or not gonna move onto custom silicon that behaves very differently from graphics cards.

**[1:19:28](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4768s)** Um, there's a great talk from Nitesh Agrawal of Lambda Labs about this that goes into kinda detail. I think it's, it's only like a year [REDACTED:age] if I, if I remember this talk right.

**[1:19:38](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4778s)** Um, and of course, he makes it sound very hard because he wants you to use their cloud, um, or to pay them to, like, help you build, uh, your co-location...

**[1:19:49](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4789s)** uh, um, uh, yeah, help you actually build it. Um, but it is a detailed explanation of everything involved and, uh, you know, there's not very many of those out there.

**[1:20:01](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4801s)** Um, all right. We're at half time. Uh, so I plan to take a break when I finished part one, which goes the rest of self-serve inference, which will... I'll say is another fifteen minutes.

**[1:20:12](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4812s)** So let's do that, and we'll leave, uh, an hour for part two after a little break.

**[1:20:19](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4819s)** Um, all right. So let's... uh, we actually haven't talked in great detail about, uh, like, you know, why, why are we using GPUs in the first place? Like, what, what is actually going on here?

**[1:20:33](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4833s)** When we run this, uh, this, like, tensor-to-tensor map with neural networks, um, like, what, what, what actually does that workload turn into? We have two tasks. We need to load numbers from memory, and then we need to do math on those numbers.

**[1:20:49](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4849s)** Those are our, are like two basic tasks. Um, and that is the reason why we ha- why we end up using graphics processing units, um, because memory is slow and math is fast.

**[1:21:03](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4863s)** And in most... in the, in the Transformer architecture in particular, but in many, like, sort of most neural network architectures you might write down, um, you only need a given number from the weights on- like one time per input.

**[1:21:21](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4881s)** So that means you need to do a memory read, like, uh, of this... of like a couple of bytes for a particular parameter to use it in a single floating point operation, and the memory read is gonna be very slow, and the floating point operation is gonna be basically instant.

**[1:21:37](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4897s)** Um, so in order to do this economically, you need to do a lot of math for each read from memory. Uh, you need to, like, load, uh, you know, load the weight, um, out.

**[1:21:49](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4909s)** And in particular, we're talking here about, like, getting out of the VRAM and into the place where the, you know, into the, like, um, the... What is it called?

**[1:21:59](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4919s)** Well, yeah, it's basically like an L1 cache, like closer to the actual comput- uh, uh, computation. Um, and so you wanna do that and then, like, use it multiple times, you know, and, uh, that means you want to run on multiple inputs at once, and that is memory intensive, single, uh, instruction, multiple data, parallel linear algebra, the

**[1:22:22](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4942s)** same thing you need for graphics workloads. So the, uh, like, graphics cards have turned out to be, like, pretty good at solving this problem.

**[1:22:31](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4951s)** Um, and the, the numbers there in the corner are, um, uh, show-- like demonstrate this, uh, like general fact of like memory is slow, logic or math is fast.

**[1:22:46](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4966s)** The... You can do three hundred and twelve teraflops per second, uh, in... for two byte numbers, uh, two byte floating point numbers in a tensor core in an A100.

**[1:22:57](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4977s)** Um, and you only get one and a half terabytes a second of memory bandwidth. Um, and when you're using like, you know, optimized existing CUDA kernels, these two things are like multiplexed.

**[1:23:11](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=4991s)** So like you load a weight, well, you start doing math on it, and then the next weight gets loaded like, you know, uh, concurrently. Um, but you do still have this like mismatch in the bandwidths that means that you want to be able to, like, amortize a memory load across as many computations as possible.

**[1:23:29](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5009s)** And like, in principle, this could be flipped around and we would have like very, you know, things would look very different. Um, uh, so you can get like very, very large throughput gains by amortizing memory reads, where basically if you are operating on a very small number of tokens, uh, then you'll see that as you add...

**[1:23:49](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5029s)** Like if you're running th-this workload yourself, as you add more tokens, you would think like you should expect like a s- a slight increase in the amount of time that it takes, and you'll see like basically a flat curve for a very long time.

**[1:24:01](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5041s)** Um, and then once you hit the point where the, um... Yeah, so if you look batch size at which you'll see that flip. So for an A100, it's about two hundred, uh, el- uh, elements in the batch.

**[1:24:21](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5061s)** Um, and you'll see for an H100, you'll see that that ratio's... These numbers both go up, but the ratio becomes more extreme. Um, so you, uh, there's a great blog post from Carol Chen on like inference arithmetic that both goes through in greater detail and then like matches that onto some like actual experimental results and is able

**[1:24:43](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5083s)** to like track where did each, you know, microsecond basically of, uh, of inference time come from. Um, so the like key takeaway from this is that if you want to get large throughput in like an inference system that you're running yourself, you're gonna need batching, you're gonna need to like collect up multiple inputs, uh, from multiple users

**[1:25:04](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5104s)** and operate on them at the same time. Uh, so this is, uh, it's challenging to achieve the same thing in an end user device. Um, you are... Like, if you're only working for one person, then they might not make ten requests, uh, you know, quickly enough for you to fill up a batch.

**[1:25:22](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5122s)** Um, and that actually might kind of tilt things in the direction of, uh, of CPUs or of, uh, you know, uh, different, uh, different architecture with different, um, uh- You know, memory bandwidth versus tensor core, uh, versus, uh, math bandwidth, um, uh, trade-off.

**[1:25:43](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5143s)** Um, the... One of the useful things that came out of this, I guess, as a restatement of kind of what I just said, when you have a, like, low load API, um, you will end up with smaller batch sizes because maybe you have, you have to deliver with a certain latency, so you can't just wait forever.

**[1:26:00](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5160s)** Um, and so you will make different decisions about compute memory trade-offs. For example, like caching past computations of, uh, keys and values is very common when you're doing batch inference, but it's actually not necessarily the right choice when you are already memory bound.

**[1:26:16](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5176s)** Trading off memory for compute, um, isn't a good idea. Um, if you're like at... For larger batch sizes, um, you- if you're doing something that's an API where you're, like, serving requests directly, then you would want to, like, roughly balance being, uh, flop bound and memory bound so that you can get quick latency of responses even though

**[1:26:38](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5198s)** your throughput is less than it would be otherwise. Um, whereas if you're doing like a batch job, like an overnight type job, um, or that is like typical of data science or, or big data workloads, then you would just go for the largest batch that you can, and that's what people do during training.

**[1:26:54](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5214s)** They go for the absolute largest batch that they can because there's no latency requirement. Uh, there's only throughput.

**[1:27:00](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5220s)** I'm assuming all this still applies to like other accelerators like TPUs and like CuCNAs or these kind of chips?

**[1:27:07](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5227s)** Uh, yeah, yeah. So TPUs end up... I, I, like, looked around and they... I, I've never personally used them for anything serious, so I wasn't able to, like, directly map on, like pull out the equivalent of a tensor core, um, like flop bandwidth and the, and V- and VRAM to L1 latency.

**[1:27:25](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5245s)** Um, but the results and benchmarks that I've seen is that they're like thirty percent better. Um, like they, they have a di- they do have a slightly different choice of trade-off, um, and they...

**[1:27:36](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5256s)** And, and it's better for neural network workloads than graphics workloads, and that gets what, from what I have seen, like thirty percent improvement, but not like a ten to fifty X improvement, which is what you would really like to see if you're making as drastic of a, a decision as, like, going over to a completely different accelerator

**[1:27:55](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5275s)** with a completely different software stack. Um, yeah, I guess... Yeah, I, I got into a discussion with, uh, one of the people on the TPU team about, like, the hardware lottery, and he, his, he was like, "The GPU is already, like, is just an excellent machine.

**[1:28:12](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5292s)** Like, it does this workload really, really well." Um, s- and I think that is bo-borne out in the numbers. Yeah.

**[1:28:18](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5298s)** From what I heard, the main advantage of TPUs is, uh, operational efficiency and power efficiency, not like-

**[1:28:26](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5306s)** Mm

**[1:28:26](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5306s)** ... throughput or performance.

**[1:28:27](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5307s)** Yeah. So, um, for the folks listening online, repeating the point, uh, the, one of the benefits of TPUs is power. I totally buy that. Um, yeah. Uh, I think, yeah, the numbers that tend to get reported in things like Google's Pathways paper and PaLM papers are open and, like, what is known about OpenAI, it's like, it's all

**[1:28:46](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5326s)** about, like, flop utilization and, and total flops and stuff like that and not things like power that do matter. Um, I'd say, like, people have not gone rushing to try and get a hold of them, which feels, uh, uh, like a strong signal, um, similar with, like, other types of custom silicon like Cerebras' um, uh, chip.

**[1:29:08](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5348s)** Uh, but, you know, who knows? I think this is getting back to a question that got asked earlier. Um, I believe the, like, having custom chips works really well when workloads stay very fixed in, like, kind of precise detail.

**[1:29:22](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5362s)** Not just this like, "Oh, we need to load from memory, and then we need to do it," but like, "No, we need to do this shaped thing, like with this many..."

**[1:29:28](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5368s)** Like, that works super well, and you can see that in blockchain mining where there is, like, for a, for many chains for a long time, ASICs were the, like, only profitable way to mine, um, or like the most profitable way, way to mine, and that's the workload is, like, unchangeable except by, like, distributed consensus.

**[1:29:48](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5388s)** Um, and that w- allows you to, like, very tightly target a specific workload. Whereas, like, neural network architectures actually kind of change reasonably often and the like, you know, even the difference, the difference between a seven billion parameter model, a thirteen billion parameter model, a hundred and seventy billion parameter model, that's like a bigger difference than you

**[1:30:07](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5407s)** would see between workloads for, um, like the same blockchain over time. Um, and so that's, that, like, difference in tech- like, that technical difference is I think a big reason why we haven't seen, uh, much uptake of custom, custom-

**[1:30:24](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5424s)** Yeah, I think th- like they are one of the, um, they're one of the providers for, um, like they're one of the startups working on this. P- They come up most frequently.

**[1:30:38](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5438s)** Um, uh, I don't... It's still like, uh, fairly experimental, I think. Like, it's not, it's not the, um... It's not like generally available in a public cloud or something.

**[1:30:51](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5451s)** So, um, yeah, I don't have much to say about it, I guess. Yeah.

**[1:30:56](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5456s)** I think the main thing you can see there is their, the, the memory that they have-

**[1:31:02](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5462s)** Yeah

**[1:31:02](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5462s)** ... is forty gigabytes. Compare that with an A100 which has eighty-

**[1:31:06](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5466s)** Yeah

**[1:31:07](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5467s)** ... and for most of LLMs, memory is your biggest problem. So-

**[1:31:10](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5470s)** Only LLM they trained was like Jais, that Arabic thing, right? But-

**[1:31:13](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5473s)** Mm-hmm

**[1:31:13](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5473s)** ... they, they trained this Arabic LLM on this one, but you haven't worked with GPUs or-

**[1:31:19](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5479s)** Yeah, yeah. So Cerebras has done some large model training, so it's definitely, like, possible. Um, they, um, the, the... They have this very fast memory bandwidth, I think is like maybe the, the big one, twenty petabytes memory bandwidth.

**[1:31:32](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5492s)** Now, like the, the point that was raised about the bottleneck being the memory capacity is very, is, uh, is well taken. Um, you can network multiple s- multiple chips together, and then you have more storage.

**[1:31:45](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5505s)** But, um- Yeah. And so, like, bal- better balancing of, of memory bandwidth and math bandwidth would maybe get you more effec... Like, more efficacy at lower batch sizes. Um, but you can't exactly put that chip in a phone, um, so that-- Yeah.

**[1:32:03](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5523s)** Um, but definitely, uh, uh, like, people are really converging on transformer architectures, so that could mean that this, um, custom silicon works better, um, in five years. Um, yeah.

**[1:32:16](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5536s)** I think I... Yeah. The way that you, like... The way that you solve this problem is if you have multiple GPUs, these, the, like, memory per second and FLOPs per second s- like, scale at the same amount, right?

**[1:32:27](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5547s)** You have... Now you have two GPUs loading. You have two GPUs doing operations. They both scale linearly. If you're really clever, you can, like, actually get that linear scaling in practice.

**[1:32:36](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5556s)** Um, the GPU memory goes up as well. Um, and so you can serve larger batches and eventually hit this ratio as staying the same, so you can eventually hit that point.

**[1:32:46](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5566s)** Um, and that's what... And then, like, once you hit the point where you're actually, uh, you know, FLOPs bound, um, you can just, like, crank it, you know, just crank it up.

**[1:32:56](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5576s)** Uh, just get really big, uh, uh, really big batches, speed up, uh, speed up the computation, and that is what people do during... Are, are, like, used to do, used to doing during training.

**[1:33:07](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5587s)** Um, and so you'll very commonly see people talking about this way of making inference efficient. Um, so if you are running a, um, like a web service, this is gonna give you your sort of like, uh, pod size, roughly.

**[1:33:20](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5600s)** Like, um, like a pod in Kubernetes is, like, a bunch of services that end up on a single physical machine. So this is your, like, unit, uh, um, uh, is determined by, like, how many GPUs do you need to hit the, like, batch size, um, for efficiency implied by the, like, uh, this FLOPs memory per second.

**[1:33:40](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5620s)** And you're checking to make sure this is also true for your architecture. Um, yeah.

**[1:33:46](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5626s)** Um, all that's, like, kind of theoretical stuff or, or sort of like trying to be relatively first principles. Uh, when you... When it comes time to actually check whether you're doing things correctly, make sure to use, like, a profiler or a tracer and actually, like, look at these things.

**[1:34:00](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5640s)** Um, even, like, people who are pretty good at this will, like, miss stuff that shows up on a, on a tracer. Um, like the vLLM, uh, implementation was launching a CUDA kernel for, like, every individual element of a batch.

**[1:34:15](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5655s)** And, like, a s- a tiny change ch- made it switch to, like, one CUDA kernel launch, and that saved them, like, uh, uh, increased their throughput by thirty, thirty-three percent.

**[1:34:27](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5667s)** Um, and it's something that shows up as, like, a t- like way more CUDA kernel launches, which would show up as, like, I guess, yeah, if I had the interactive version of this, would show up as this, like, huge thing of red lines.

**[1:34:40](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5680s)** Um, and also just the, like, general utilization shows up as these big, uh, like, patches of gray here, which shows you where you're, like, not actually using your GPU at all.

**[1:34:49](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5689s)** Um, and, uh, I found, like, looking directly at these, um, at these traces, not just at statistical profiles, helps, like, catch those, uh, those kinds of, um, easy to fix eighty/twenty kind of bugs.

**[1:35:04](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5704s)** Um, you can also profile and trace memory, uh, and that's gonna be, like, given that memory is this key constraint that's likely to be at least as useful. Um, and these two are examples from PyTorch.

**[1:35:16](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5716s)** Um, these, uh, this, the c- compute trace and the, um, the memory trace both from PyTorch. You might not be using PyTorch, um, so you might have to fall back on generic, like, GPU profiling or CPU profiling or memory profiling and tracing tools, um, if you're using, like, a custom inference solution.

**[1:35:39](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5739s)** Um, yeah. Speaking of which, there's a bunch of specialized LLM inference libraries out there. There's a nice blog post from Hamel Husain about using these, and this is specifically for, like, batch size one.

**[1:35:50](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5750s)** Um, and so the, the vLLM is people are, like, pretty... That seems to be getting, like, the most community excitement and community contribution. Um, but Hamel suggests some reasons why you might be into MLC and CTranslate2 instead, um, for doing your, uh, Llama inference.

**[1:36:11](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5771s)** Um, so actually, so all that was about, like, just thinking in terms of, like, an individual workload.

**[1:36:19](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5779s)** Um, setting up an entire inference service, um, which is now something that maybe s- like, somebody in the company sets up an inference service or a inference platform, and then, uh, people can, you know, submit workloads to it.

**[1:36:32](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5792s)** That can be fairly challenging. Um, containerization for GPU accelerated workloads is less painful now than it used to be. Um, like NVIDIA Docker actually works in a way that it did not, um, like, early on.

**[1:36:47](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5807s)** Um, but, uh, containerization is, like, fundamentally, uh, you know, more dubious for these, uh, these workloads than a lot of other ones. So one is that the, like, application layer of the container is probably where the weights are gonna live.

**[1:37:04](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5824s)** Like, it doesn't live in the operating system yet. Um, it's not built into the Docker engine. So it's like that's up there, and that's, like, maybe half a terabyte in, in, in bad situations.

**[1:37:15](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5835s)** Um, so now your container images are really large, and that's, um, that can be pretty unpleasant. Um, you could try and do the things that people do with databases and, like, move it into remote storage.

**[1:37:26](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5846s)** But, um, yeah, then the container is not as, like, u-unitary. Um, and then the, like, the worst problem maybe is that the CUDA driver- Changes the choices that you need to make kind of at the, like, application level of, like, we were just talking about actually going one level down, but, like, which GPU it's gonna run on

**[1:37:48](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5868s)** changes the point at which you switch from being memory bound to FLOPs bound because that has a different, uh, like, memory bandwidth to math bandwidth ratio. Um, so things at the level of the NVIDIA-- of the GPU are entangled with things at the application layer, um, like choices of, like, batching strategy.

**[1:38:07](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5887s)** Um, so that's... And a similar thing can be said for the CUDA driver. I was, like, naive about containers, and I was like, "Why is the, like, CUDA driver showing up as 12.0, which is what I have installed in my host operating system, when I specifically downloaded the CUDA 11.2 container?"

**[1:38:25](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5905s)** And it's like containers can only virt- only virtualize so much. Um, and so that also changes, like, which kernels are available by default. Um, uh, I guess, well, kernels would be a layer above.

**[1:38:39](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5919s)** So there are features of CUDA, of CUDA drivers that change the, like, you know, how Hugging Face Transformers or PyTorch will work, um, and so that will, and that will also change decisions that are made at the application layer.

**[1:38:51](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5931s)** So when you're in these, like, super per-- like, this is clearly a performance limited regime that we're talking about here. Like, the inference is, like, extremely expensive, um, and we're, like, trying to maximize performance really aggressively, and that, like, s-starts to reveal the limitations of virtualization and containerization.

**[1:39:09](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5949s)** Um, so that doesn't mean it's impossible, it just means it's hard. Um, and yeah, I don't know, if you've ever worked with, like, you know, trying to set up a heterogeneous compute Kubernetes cluster where there's, like, some have GPUs, and some have Arm, and some have, uh, like, x86, you, like, this-- dealing with this requires a, a

**[1:39:31](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5971s)** better, um, uh, ops engineer than if you can ignore that. Um, speaking of which, this, like, application serving can be and is in fact done with the, like, industry standard for container orchestration in Kubernetes.

**[1:39:44](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5984s)** Um, I would note that now the, like, NVIDIA stuff is showing up here again and, like, all the problem, like the entangling th- And now Kubernetes is in between them.

**[1:39:54](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=5994s)** So now there's, like, a lot of opportunity for crosstalk, a lot of opportunity for tears. Um, and, uh, so this is a hard mode version of that problem, which is not notorious for being easy.

**[1:40:08](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=6008s)** Um, so you might choose and need to do it, uh, by hand. There was a comment on r/MLOps that was like, "Oh yeah, we loo-- uh, you know, I was looking around to see what the opinions are on these tools," and, uh, a opinion I saw in a couple places was like, if you care about, like you've

**[1:40:27](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=6027s)** chosen to do serving of inference yourself and not do, like, just API calls, then, um, maybe you should make MLOps a core competency of your company, and you're gonna want to do something more like building it out of the, like, Kubernetes aff- uh, affiliated ecosystem of open source tools or other open source things, um, like KubeRay

**[1:40:50](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=6050s)** to do, um, to run Ray on Kubernetes for serving or, uh, Seldon Core to run that on, uh, again on Kubernetes as your container orchestration layer. Um,

**[1:41:03](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=6063s)** but given how, like, painful that is and the fact that there are so many people who are trying to run a relatively similar workload, um, you might consider, um, like either of two kind of tiers of managed services, either the, like, white glove end-to-end kinda cloud provider approach, the oldest one, Amazon SageMaker, um, more recently Vertex AI

**[1:41:24](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=6084s)** from Google. I'm sure there's an Azure version that I'm forgetting. Um, there are also from s-some startups a sort of more toolboxy approach, a less end-to-end approach, in part 'cause it's not, like, integrated all the way at the layer of the, like, actual hardware like the cloud providers are.

**[1:41:40](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=6100s)** Um, so, uh, BentoCloud, uh, Seldon, and Anyscale. Anyscale, um, being a managed version of Ray. Seldon offers a managed version of Seldon Core. BentoCloud, managed version of BentoML. Um, so, uh, depending on where you want to...

**[1:41:58](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=6118s)** Maybe you have a really great suite deal with GCP, and so Vertex is the right choice. Um, but yeah, I think from... I have had limited experience with these things, so I've tried to keep my life, uh, simple and happy.

**[1:42:11](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=6131s)** Um, but if you're, uh, if you end up in this space, I've, I've seen some nice things and played around with Ray Serve, um, and Anyscale. Um, Ray's the tool that a lot of people use for cluster management for training, so a lot of the teams that train the foundation models use Ray.

**[1:42:29](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=6149s)** Um, and so there's kind of like a natural competency for them, uh, both in the open source library and Anyscale as a, as a, um, layer around that, so maybe it'd be a good choice for, um, for inference as well.

**[1:42:45](https://www.youtube.com/watch?v=N7lJY5IKVLE&t=6165s)** All right, um, so rather than take questions, I think I'm gonna do a five-minute break in which you can ask me questions up here while we all get a little stretch, maybe a little air, um, and we'll come back for the rest of the hour in five minutes. [outro music]
