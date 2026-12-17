---
title: "Training Albatross  An Expert Finance LLM: Leo Pekelis"
video_id: "of-SV35YqvY"
url: "https://www.youtube.com/watch?v=of-SV35YqvY"
upload_date: "2025-02-13"
date_precision: "exact"
duration: "16:20"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2836
---

# Training Albatross  An Expert Finance LLM: Leo Pekelis

[Watch on YouTube](https://www.youtube.com/watch?v=of-SV35YqvY) · uploaded 2025-02-13 · 16:20 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/of-SV35YqvY-training-albatross-expert-finance-llm))

## Transcript

**[00:00](https://www.youtube.com/watch?v=of-SV35YqvY&t=0s)** [on-hold music] Hi, everyone. Uh, I'm Leo.

**[00:15](https://www.youtube.com/watch?v=of-SV35YqvY&t=15s)** I'm the chief scientist at Gradient. And, uh, today I'll be talking about how we trained, uh, large language models to be finance experts. Um, yeah, let's go ahead and dive right into it.

**[00:29](https://www.youtube.com/watch?v=of-SV35YqvY&t=29s)** Uh, so, so before kind of I, I start getting into the, the details here, I wanted to make a couple of observations. And the, the first one is that, uh, foundational models have been growing at an exponential rate.

**[00:42](https://www.youtube.com/watch?v=of-SV35YqvY&t=42s)** Uh, right? So not only do kind of bespoke AI companies each have their own foundational models, but data companies, uh, general tech companies, uh, they all have their own flavor of a language model, each with its own features, uh, and use cases.

**[00:59](https://www.youtube.com/watch?v=of-SV35YqvY&t=59s)** And, uh, another observation, which is, which is pretty related, is that the context length, right, the, the number of tokens that, that you can fit into a prompt, uh, has increased quite a bit over the past year.

**[01:11](https://www.youtube.com/watch?v=of-SV35YqvY&t=71s)** Um, the, the largest context length models about a year ago were something like a hundred K. Um, and, uh, in the past year, they've grown to about forty times that, uh, just in models released in the past few months, including one released by Gradient.

**[01:26](https://www.youtube.com/watch?v=of-SV35YqvY&t=86s)** Um, and, and both of these, uh, observations are evidence to kind of one, one point, and that's that large language models are not one size fits all. Um, especially when you get to kind of more complicated use cases, uh, taking a, a generalist language model, uh, or, or a base language model kind of off the shelf is,

**[01:46](https://www.youtube.com/watch?v=of-SV35YqvY&t=106s)** isn't really gonna get you too far. Um, and, and I realize I'm, I'm talking at the open models track of a conference. I probably don't need to convince you guys, uh, too much of this statement.

**[01:57](https://www.youtube.com/watch?v=of-SV35YqvY&t=117s)** But, um, it is pretty important for us at Gradient, and it was actually our, our foundational thesis for, for what we built, uh, which is an AI foundry. And, uh, for us, what an AI foundry is, is it's a collection of custom language models, uh, as well as a number of workflow primitives.

**[02:14](https://www.youtube.com/watch?v=of-SV35YqvY&t=134s)** And what we do is we take all these pieces and components together, uh, to create solutions that are a custom fit, uh, for our customers. And, and today I'm gonna talk about specifically, uh, our solutions for the finance domain, right?

**[02:28](https://www.youtube.com/watch?v=of-SV35YqvY&t=148s)** Building financial experts. Um, and, and for those solutions, really, uh, two components have been incredibly useful. Uh, one, uh, should be fairly, fairly straightforward is our, uh, domain-specific finance language model, and the other one is a context length, uh, extension that we've worked on.

**[02:49](https://www.youtube.com/watch?v=of-SV35YqvY&t=169s)** Um, and, and so why are these important specifically for finance? Well, uh, a little while ago, we, we got together and wrote down kind of six requirements for finance applications of language models that, that generalist models, uh, tend, tend to lack or fall a bit short on.

**[03:03](https://www.youtube.com/watch?v=of-SV35YqvY&t=183s)** Um, you know, i-if you look at these, uh, requirements, they're, they're fairly general. They kind of apply across, uh, industries, but in particular for finance, they seem pretty important.

**[03:13](https://www.youtube.com/watch?v=of-SV35YqvY&t=193s)** Um, and today I'm just gonna talk about two of them, uh, that happen to be paired, uh, with, uh, the two solutions, uh, that I also wanna talk about, the finance language model and, and the extended context length.

**[03:28](https://www.youtube.com/watch?v=of-SV35YqvY&t=208s)** So, um, jumping, uh, jumping right into it, uh, the first one is the, uh, finance language model. Um, you know, may-- you might be wondering, uh, why, why even have a domain-specific language model?

**[03:42](https://www.youtube.com/watch?v=of-SV35YqvY&t=222s)** Uh, why is domain knowledge important? Uh, the, the reason is, is that your, your general purpose language models like, like the GPTs of the world, um, they are, uh, trained on a, on a very broad set of data, uh, kind of broad and not deep, uh, especially in, in kind of like more technical situations like technical financial

**[04:01](https://www.youtube.com/watch?v=of-SV35YqvY&t=241s)** information. Um, and as kind of like an illustrative example on why this is important, uh, here's a chart from a recent research paper, and it shows that even for very large models, right, the, the red line at the top there is for a hundred and seventy-six billion parameter model.

**[04:18](https://www.youtube.com/watch?v=of-SV35YqvY&t=258s)** Um, you need something on the order of thousands of relevant documents in the model's pre-training, uh, in order for the model to get decent... I mean, here it's even above fifty percent accuracy, uh, on answering a related question, right?

**[04:31](https://www.youtube.com/watch?v=of-SV35YqvY&t=271s)** And so, uh, kind of what this implies is that if you ask, uh, a language model questions, uh, about, uh, data that's kind of like in the tails of its training data, um, then it-it's gonna do a poor job at answering those questions, right?

**[04:45](https://www.youtube.com/watch?v=of-SV35YqvY&t=285s)** And so, um, you know, the, the natural way to fix this is to ca-- is to say, okay, uh, base model doesn't know a lot about finance. Let's train it some finance.

**[04:56](https://www.youtube.com/watch?v=of-SV35YqvY&t=296s)** Um, an issue there, um, and, and here I'm gonna talk about kind of how we trained our, our finance-specific language model, is, uh, so an issue there is that there's, there's a whole lot of financial data out there, right?

**[05:09](https://www.youtube.com/watch?v=of-SV35YqvY&t=309s)** Like way more, uh, than you could possibly, uh, review or look at manually. Um, and so that requires creating an automated data pipeline. Um, and we, that's what we did.

**[05:19](https://www.youtube.com/watch?v=of-SV35YqvY&t=319s)** We created one. Uh, probably the, the most, uh, compelling or interesting part of this data pipeline is the automated data curation, uh, where we borrowed ideas from, uh, the membership inference literature.

**[05:34](https://www.youtube.com/watch?v=of-SV35YqvY&t=334s)** And so what we do is we amass a, a whole large corpus of, of training data. Um, and then, uh, we use techniques to, to try to see if a particular document, uh, if there's a high chance that it was already in the model's training data, right?

**[05:48](https://www.youtube.com/watch?v=of-SV35YqvY&t=348s)** So maybe you have like a Llama base model, you have a document, uh, and you can run some of these techniques to, to get a probability of whether or not the model has already seen that data in training.

**[05:57](https://www.youtube.com/watch?v=of-SV35YqvY&t=357s)** Uh, so you filter out all the data that the model has seen before.

**[06:00](https://www.youtube.com/watch?v=of-SV35YqvY&t=360s)** Uh, what you're left with is a much smaller set of data now that's, uh, manageable to, to look at through human review. Uh, and then finally pass through to a synthetic data augmentation, right?

**[06:11](https://www.youtube.com/watch?v=of-SV35YqvY&t=371s)** Both to up-sample data, uh, and to handle, uh, some variations in, in data representation and formatting.

**[06:20](https://www.youtube.com/watch?v=of-SV35YqvY&t=380s)** Um, and, and kind of like the, the last part of, of the recipe for, for how to train, um, domain-specific, uh, language models, uh, is to take that data set that you created and, and to pass it through a training pipeline.

**[06:35](https://www.youtube.com/watch?v=of-SV35YqvY&t=395s)** Um, uh, I think by now a training pipeline like this is, is fairly standard. Uh, there, there's two main parts. One is the continuous pre-training. So you take that data set, uh, that you created on, on the previous slide, uh, and you do kind of next token prediction, uh, on it, uh, o- off of a, a, a

**[06:54](https://www.youtube.com/watch?v=of-SV35YqvY&t=414s)** base existing model, right? So again, uh, we're taking a, a base foundational model like a Llama model, uh, to start with. And then the second part, uh, is you do, um...

**[07:03](https://www.youtube.com/watch?v=of-SV35YqvY&t=423s)** i- is you run alignment on the model. Uh, here we ran both supervised fine-tuning a- and preference optimization. Um, and, and kind of the way I like to think about, uh, the division between, uh, these two tasks is pre-training i- is something like if you had a bunch of textbooks and you wanted, uh, a model to read

**[07:22](https://www.youtube.com/watch?v=of-SV35YqvY&t=442s)** all those textbooks and, and understand all, all that information or retain all that information. And alignment i- is kind of like, uh, then instructing the model on how to use that information or, or best practices and what to do with that.

**[07:35](https://www.youtube.com/watch?v=of-SV35YqvY&t=455s)** Um, and so if pre-training is like reading textbooks, alignment is like maybe like taking an exam, uh, on a class or working on a project.

**[07:44](https://www.youtube.com/watch?v=of-SV35YqvY&t=464s)** Right. And, um, that's really all I wanted to say about the domain-specific language model. Um, now I want to talk about the... See how much time I have. Great.

**[07:53](https://www.youtube.com/watch?v=of-SV35YqvY&t=473s)** Um, about the other part, which is the, uh, extended context and, uh, how extended context or long context language models, uh, help us address hallucinations.

**[08:04](https://www.youtube.com/watch?v=of-SV35YqvY&t=484s)** Right. Uh, to give a quick refresher, what are hallucinations? Well, it's a pretty broad term, uh, and it's used quite frequently nowadays. It's, it's whenever, uh, you run inference on a model wh- when you give it a query and it generates content that is irrelevant or, or made up or inconsistent with the input data.

**[08:21](https://www.youtube.com/watch?v=of-SV35YqvY&t=501s)** Um, there's been a fair amount of research as to the cause of hallucinations. A lot of that research points to deficiencies in the underlying training data, right? So some, some causes might be just the training data is outdated, right?

**[08:36](https://www.youtube.com/watch?v=of-SV35YqvY&t=516s)** You're asking the model a question on information that is now updated since the training data. Uh, another one is, uh, a lot of the training data, uh, practices require automated data collection, and if there's ever inconsistencies or bugs in that, uh, data collection, um, you can get source reference divergence, right?

**[08:56](https://www.youtube.com/watch?v=of-SV35YqvY&t=536s)** So the model's just trained on data that doesn't quite make sense. Uh, and, and there's a few other reasons. All of these, uh, can, uh, encode information in the model's memory banks that there isn't quite accurate, uh, and, and that'll cause the model to hallucinate.

**[09:11](https://www.youtube.com/watch?v=of-SV35YqvY&t=551s)** And while, uh, alignment or, or, uh, continued training o- of the model can alleviate hallucinations, um, at Gradient we find that actually in-context learning, so, uh, working directly on the prompt during the execution pipeline, uh, is the most direct and, and sample efficient way to reduce hallucinations, right?

**[09:32](https://www.youtube.com/watch?v=of-SV35YqvY&t=572s)** Because, uh, what you can do is you can put in a, a relatively small amount of information directly into the prompt, uh, kind of at inference time, uh, and sort of, uh, plaster over or Band-Aid over, uh, issues, uh, with, with the model's training data.

**[09:47](https://www.youtube.com/watch?v=of-SV35YqvY&t=587s)** Um, and so that's great. In-context learning works really well. Um, the issue is it works so well that once you start doing it, you wanna do more and more of it, and, and then kind of you run into the...

**[09:58](https://www.youtube.com/watch?v=of-SV35YqvY&t=598s)** one of, one of the biggest pain points, uh, with this practice or one of the biggest bottlenecks, uh, which is the context length. Um, and I'm guessing that this is an issue that, that many of you in this room have, have come across yourselves.

**[10:12](https://www.youtube.com/watch?v=of-SV35YqvY&t=612s)** Um, and that's, uh, you, you just run out of prompt, uh, in, in terms of for in-context learning. Um, a few examples, uh, for why that can be an issue.

**[10:22](https://www.youtube.com/watch?v=of-SV35YqvY&t=622s)** Uh, if you're trying to put in a few short examples into the prompt, you run out of prompt space before you run out of examples, so now you have to spend a lot of time in choosing the particular example or, or working on some kind of like lossy summarization technique.

**[10:35](https://www.youtube.com/watch?v=of-SV35YqvY&t=635s)** Um, for more complex produ-- problems, they may require some brittle, uh, pre-processing pipelines. Each can have errors. Um, and also if you do some kind of external memory management such as RAG, uh, those systems tend to have poor performance when the chunks that get pulled, uh, require them to be interrelated, right?

**[10:56](https://www.youtube.com/watch?v=of-SV35YqvY&t=656s)** So if you pull one chunk and another chunk that you need to pull, uh, has to reference a previous chunk to, to know if it needs to get, uh, queried, right?

**[11:05](https://www.youtube.com/watch?v=of-SV35YqvY&t=665s)** And RAG does, uh, typically does a pretty poor job at that.

**[11:09](https://www.youtube.com/watch?v=of-SV35YqvY&t=669s)** Um, right. So context length, uh, is the bottleneck for this. So the most natural thing to do is just extend the context length. Um, and, and so that's, that's what we did with, with some of our models.

**[11:22](https://www.youtube.com/watch?v=of-SV35YqvY&t=682s)** Uh, and here really I just wanted to talk about a couple of examples of what suddenly becomes possible, uh, when you have a context length that, that's sort of in the realm of, of a million tokens long.

**[11:35](https://www.youtube.com/watch?v=of-SV35YqvY&t=695s)** Um, here on, on the left-hand side, uh, is an example showing that you can now actually put thousands of examples directly into the prompt. Uh, and that kind of gets you back into this kind of like domain learning regime that I talked about earlier.

**[11:49](https://www.youtube.com/watch?v=of-SV35YqvY&t=709s)** Uh, it's just now it is, uh, on the fly and at inference time, right? So it can be very adaptive to the problem. Um, and, uh, you, you do find that, uh, for a lot of tasks out there, this like thousands of examples mark is actually necessary, uh, to get kind of production-grade accuracy or, or dangerous levels

**[12:07](https://www.youtube.com/watch?v=of-SV35YqvY&t=727s)** of, of accuracy for a model. Um, and, and the other example is, uh, with the long context length Um, you can leverage what transformer models are, are natively really good at, which is being able to attend to every single token in the prompt.

**[12:23](https://www.youtube.com/watch?v=of-SV35YqvY&t=743s)** Um, and by doing that, you can actually have the model perform, uh, fairly complicated reasoning, uh, implicitly just, just in through, through going through its, uh, layers and attention layers.

**[12:34](https://www.youtube.com/watch?v=of-SV35YqvY&t=754s)** Um, and an example that, um, that we kind of, uh, cooked up, uh, i-in-house, uh, was we took, uh, books that were written by Mark Twain, the author. Uh, and first, we scrubbed the books of any kind of identifying information, right?

**[12:49](https://www.youtube.com/watch?v=of-SV35YqvY&t=769s)** So, so no mention of the author or anything like that. Uh, and then we gave that into the model, uh, into its prompt, into its context, and asked the model to generate, uh, new stories in the same style.

**[13:00](https://www.youtube.com/watch?v=of-SV35YqvY&t=780s)** Uh, and after kind of five books of, of reference prompts, the model was, uh, able to generate stories, um, that convinced, uh, a separate critic model, uh, that those short stories could have been actually written, uh, by that same author, right?

**[13:15](https://www.youtube.com/watch?v=of-SV35YqvY&t=795s)** Uh, and, and in pretty actually, like, deep and intricate ways, not just kind of like stylistic similarity or language, uh, but down to theme and characters and setting and, and things like that.

**[13:26](https://www.youtube.com/watch?v=of-SV35YqvY&t=806s)** So, uh, kind of the punchline is, is that long context language models give you more, uh, grounded and robust systems, and there's fewer moving parts. Much more is contained in the language model, which, which is the thing that we all care about, um, and, and that in turn reduces hallucinations.

**[13:45](https://www.youtube.com/watch?v=of-SV35YqvY&t=825s)** Right. So, um, you know, the-- those are basically the, the two components, um, two solutions of our platform that I wanted to, to describe to you all today. Um, one of the things that, that we believe in pretty strongly at, at Gradient is to have transparent and verifiable benchmarks.

**[14:03](https://www.youtube.com/watch?v=of-SV35YqvY&t=843s)** Uh, and also we're pretty passionate in giving back to the open source community because a lot of what we've, uh, built our work on are our open source, uh, models and techniques themselves.

**[14:14](https://www.youtube.com/watch?v=of-SV35YqvY&t=854s)** Uh, and so for both of those solutions, we've open sourced models, uh, on our, um, company page at Hugging Face. Um, one of them is the, the v-alpha-tross model.

**[14:23](https://www.youtube.com/watch?v=of-SV35YqvY&t=863s)** So that's the result of applying our, uh, finance domain training on a Llama 2 base model. Um, and here the, the benchmarks show that after doing that, uh, it ends up being competitive, uh, and actually better, uh, competitive at kind of open LLM general, uh, benchmarks and better at finance-specific benchmarks, uh, to models in, in the same

**[14:45](https://www.youtube.com/watch?v=of-SV35YqvY&t=885s)** class to its peers. And the other model is, um, a one million context length extension of, uh, a Llama 3 base model that we released pretty recently. Um, and with it, uh, we were able to get, uh, a hundred percent needle in a haystack scores, actually, uh, above one million context lengths.

**[15:06](https://www.youtube.com/watch?v=of-SV35YqvY&t=906s)** That's the first image. Uh, and also had, uh, pretty substantial performance improvement, uh, over the base model on a RULER long context length benchmark. That's a benchmark put out by NVIDIA.

**[15:18](https://www.youtube.com/watch?v=of-SV35YqvY&t=918s)** Um, and that brings this model kind of in the realm of, uh, flagship long-context models, uh, like Gemini 1.5 Pro, GPT-4 and, and Command R+.

**[15:31](https://www.youtube.com/watch?v=of-SV35YqvY&t=931s)** Right? And so the- these models are open source, publicly available. Invite you all to, to go and check them out.

**[15:37](https://www.youtube.com/watch?v=of-SV35YqvY&t=937s)** Um, and I have about a, about a minute left, so, uh, I'll finish off, uh, here. Uh, there's of course lots more to building, uh, an AI financial expert.

**[15:49](https://www.youtube.com/watch?v=of-SV35YqvY&t=949s)** These are just two pieces of the puzzle, even though they're two important ones. Uh, and if you guys are interested in finding out more, uh, feel free to check us out on our, on our website or reach out and contact us.

**[15:59](https://www.youtube.com/watch?v=of-SV35YqvY&t=959s)** Cool. Thank you. [upbeat music]
