---
title: "RFT, DPO, SFT: Fine-tuning with OpenAI — Ilan Bigio, OpenAI"
video_id: "JfaLQqfXqPA"
url: "https://www.youtube.com/watch?v=JfaLQqfXqPA"
upload_date: "2025-06-23"
date_precision: "exact"
duration: "1:46:15"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 17129
---

# RFT, DPO, SFT: Fine-tuning with OpenAI — Ilan Bigio, OpenAI

[Watch on YouTube](https://www.youtube.com/watch?v=JfaLQqfXqPA) · uploaded 2025-06-23 · 1:46:15 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/JfaLQqfXqPA-model-maxxing-rft-dpo-sft-fine-tuning))

## Transcript

**[00:00](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=0s)** [upbeat music] Amazing.

**[00:15](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=15s)** I think there's still some people coming in toward the back. Um, so I'll do, like, the quick maybe like, uh, administrative stuff in the meantime. This is gonna be super interactive.

**[00:23](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=23s)** Uh, there's also, like, mics around, so if at any, at any point you guys have questions, um, just raise your hand. Um, someone will go to you, or I think we also have mics nearby.

**[00:33](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=33s)** Um, cool. I think that's pretty much it. I'll let a few people finish trickling in, and then we'll get started.

**[00:44](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=44s)** Okay, I think that's long enough. Um, okay, so welcome everyone to Model-Maxxing with OpenAI. Uh, we're gonna be talking about RFT, SFT, DPO. My name is Ilan Bigio.

**[00:56](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=56s)** Uh, I'm on the developer experience team at OpenAI, and so I do a lot of very early testing on new products and new directions that we're taking the API.

**[01:05](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=65s)** So whenever there's a new feature coming out and it's still changing, like every day they're like, "Can you tell us how good this is?" Uh, and make a demo with it.

**[01:13](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=73s)** So this is a little bit of what we're gonna be doing today. It's gonna be a bit of a cross between a presentation. If you've been to any of my talks before, they're very code-heavy.

**[01:23](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=83s)** This one's a little bit less so because it's fine-tuning, and I don't wanna have you waiting for multiple hours watching a progress bar. So I have a lot of like pre-compiled data and some stories to share.

**[01:35](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=95s)** Um, cool. So this is you. Uh, you might be asking, you know, SFT, RFT, DPO, what the heck are all these letters? Uh, that's a great question. You might have some experience with fine-tuning, but be a little bit more asking like, you know, will fine-tuning solve all of my problems?

**[01:51](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=111s)** It's another good question. Um, you might also be wondering if you're, you know, in the right room. Uh, you are most likely. If you wanna learn about fine-tuning, stay here.

**[02:02](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=122s)** Cool. So yeah, we're gonna be talking about optimization at a high level, um, and then the specific subset that is fine-tuning. Um, we're gonna go into each of the different fine-tuning options that OpenAI provides, um, and then some stories, examples, best practices, and then we're gonna do some Q&A.

**[02:18](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=138s)** Um, I think I have like one hour and a half or two hours. I have no idea how long this is gonna take. We'll take as long as we need.

**[02:23](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=143s)** Uh, if we end early, you can all have some food. Uh, cool. So this is optimization. This is everything that it is, right? It's like it's a graph, uh, with a line going up and to the right in some nonlinear path.

**[02:37](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=157s)** Um, this is what you're going for whenever we talk about optimization. Uh, how you actually accomplish this can vary a lot. It can vary, um, you know, you can do like manual optimization, fine-tuning, changing your prompt.

**[02:50](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=170s)** There's a million ways to do this in a million different industries, but, uh, when you say optimization, this is all it means.

**[02:58](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=178s)** Specifically when it comes to LLM optimization, we have a few different ways we can do it. Um, but every LLM system is sort of composed of these three, uh, events or parts, right?

**[03:09](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=189s)** You have your input, which involves the prompt and the context. Um, you have your model, which is the, uh, like actually represented by the weights and whatever was pre-trained.

**[03:19](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=199s)** Um, and then you also have this system that goes around the model. It's the scaffolding, it's the tools. Um, I will go ahead and say this is every single LLM application ever.

**[03:29](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=209s)** Uh, so everything we say will cover all of this. Now, today we're gonna be focusing mostly on this middle part, um, optimizing the weights and optimizing the model choice.

**[03:39](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=219s)** Now, how to optimize like prompt context, uh, like prompt and context and tools and scaffolding, there's like a million ways to do that. Um, I think there's other talks today that are gonna go a little bit more in-depth into that, but we're gonna be focusing on this middle one.

**[03:51](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=231s)** Um, especially since it's a little bit nebulous, uh, and I wanna help clarify some of the topics and especially how you can do it with, um, the different like fine-tuning offerings that you can use on the OpenAI platform.

**[04:02](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=242s)** So this might be your initial reaction to fine-tuning. It's like, so it's like gross idea. It's, it's hard, it's confusing. Um, I would rather just like write prompts, uh, like this and have the model do what I want.

**[04:14](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=254s)** Now, that's fair. I think for a lot of, for a lot of problems, that's actually the case. Um, fine-tuning is really just continued training that optimizes a model for a given domain.

**[04:24](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=264s)** So it might be useful for your case. Um, you might be better off sticking with prompting, and this is one of the things that we're gonna be talking about today.

**[04:34](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=274s)** But I think the idea is to open up your eyes to like all the options that you have. So let's do a quick comparison between prompting and fine-tuning and then move on.

**[04:42](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=282s)** Um, prompting is kinda like a set of tools, like a hammer, um, pliers, whatever. I think those are some made-up tools in the back that don't exist, but we're gonna ignore those.

**[04:52](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=292s)** Uh, it has a very low barrier to entry. Anybody can do it. Um, it's very easy and quick to do small changes to like quickly progress. Um, and it's actually enough for, I'd say, most jobs.

**[05:03](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=303s)** Now, fine-tuning is like a CNC machine, right? You have, uh, like it's a way higher upfront investment. You have to collect data, make sure it's clean. Um, the iteration loops are longer, right?

**[05:14](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=314s)** Like you, you can't just like make a quick tweak and like rerun because the rerun is gonna be multiple hours. So, um, however, they're more automated, right? Like if you have a pipeline set up for fine-tuning, it's a little bit more hands-off.

**[05:26](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=326s)** You don't have to do all this manual thinking yourself. Um, and finally, it is a specialized tool, right? It's not useful for every single use case, but there are certain use cases where it really, really shines.

**[05:35](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=335s)** Um, and with certain kinds of fine-tuning, you can actually push the boundary of what is possible and do things prompting cannot accomplish.

**[05:44](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=344s)** So these are the three main types of fine-tuning that we, uh, support at OpenAI. If you're gonna take pictures, there's another slide later that has this and more. Um, so the first one is SFT, supervised fine-tuning.

**[05:57](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=357s)** And what is this? It's just imitation, right? You just show, uh, the model what you want it to output, and it'll learn to copy exactly that. The next one is direct preference optimization, and it's about doing-- uh, showing the model two samples and you say, "One of them I don't like, one of them I like.

**[06:16](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=376s)** Do it more like the one I like and less like the one I don't like." And then finally, we recently introduced reinforcement fine-training-- uh, reinforcement fine-tuning, which is actually, like, the magic sauce that went into making o1 and o3 and o4-mini and all these reasoning models.

**[06:33](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=393s)** We, like-- You can use this algorithm as well on this platform. Um, and what you're doing, you're essentially providing a way, um... Th-the model essentially figures out how to think about your given problem.

**[06:47](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=407s)** So let's get a little bit deeper into each one.

**[06:51](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=411s)** What does the data for supervised fine-tuning look like? Like I mentioned before, you just collect a set of inputs and outputs that you want. Um, for direct preference optimization, you have inputs, and then for each input, you have a positive output and a negative output.

**[07:06](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=426s)** Um, I think we call them preferred and non-preferred. And then finally, for reinforcement fine-tuning, you provide a set of inputs, um, and then slightly differently, you provide a grader.

**[07:17](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=437s)** And optionally, with the inputs, you can provide some reference in order for the grader to be able to, like, have a ground truth if you want. But really, this grader can be one of a variety of things that we're gonna be talking about later.

**[07:27](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=447s)** Um, which is why s- um, reinforcement fine-tuning is so powerful because it, it does not constrain what you can do as much as these other two, but it still has its caveats.

**[07:37](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=457s)** So we're gonna be going into all of that. Now, what do each of these cases learn? Right, like you can look at the data, maybe you have some idea, um, but, like, from first glance, there's a lot of cases that supervised fine-tuning looks like it might be able to do, like, direct preference optimization versus reinforcement fine-tuning.

**[07:54](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=474s)** Like, how do you think about what each of them is doing? And the way that I find it mo use-- most useful to think about this is thinking about what is the model learning in each of these cases.

**[08:03](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=483s)** So supervised fine-tuning is essentially learning a continuous mapping or, like, a soft mapping from your inputs to the outputs. Um, and so, you know, it, it's, it's not exactly like a, like a direct mapping like a table, but in essence, that is what you're teaching the model.

**[08:20](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=500s)** It's very, very direct. Um, it's just gonna learn to imitate the data that you provided. Um, direct preference optimization is a little bit more interesting. Um, it doesn't actually learn, like, each of the examples.

**[08:34](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=514s)** It learns the delta between the examples. And so if you imagine if you can, like, pull up your, like, mental, uh, embedding, like, latent space, and you project these two ideas there, um, the positive output and the negative output, um, if you can imagine, like, what that difference vector is between them, that is essentially what you're trying

**[08:53](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=533s)** to teach the model. And then finally, and this is also it looks straightforward, but it's actually pretty interesting, is learning to reason, right? So reinforcement fin-fine-tuning learns to reason about a problem by learning to tune and change its chain of thought so that it is able to get this, like, higher success rate on whatever problem that you're

**[09:13](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=553s)** giving it. Um, so what each-- What is each of these good for? So supervised fine-tuning is the simplest of the bunch. Um, it's great for classification use cases.

**[09:26](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=566s)** Um, it's great for formatting and structured data extraction. Pretty much any case where you really wanna constrain what the model is doing, um, and have a very specific kind of output, supervised fine-tuning is it.

**[09:39](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=579s)** And this is helpful for, like, distillation if you wanna teach, like, a very, very, very small model how to do this, like, structured output example, and, like, prompting isn't cutting it, supervised fine-tuning is the way to go.

**[09:49](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=589s)** Now, direct preference optimization is a little bit more, um... I'd say it's the hardest to think about of the three. Um, it's very good at learning tone matching, right?

**[09:58](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=598s)** Because tone and style are these kind of little bit more, um,

**[10:03](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=603s)** intangible things that are hard to evaluate but easy to see if you put two, uh, comparisons together, right? And so this was really made, um, in order to do tone matching and also, um...

**[10:15](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=615s)** I mean, primarily it is when you have A/B tests, right? Like, when you have, uh, positive data and negative data, preferred data, not preferred data. If you've been using ChatGPT and you get, like, both, like, two responses, this is why, right?

**[10:30](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=630s)** Like, this is the algorithm that is being used in order to, like, tune for those preferences. And so it's not saying output exactly the one that I prefer. It's saying output slightly more in that direction, whereas supervised fine-tuning is much more exact.

**[10:45](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=645s)** And then reinforcement fine-tuning is for gradable hard problems. Um, some examples are, like, medical, legal, coding, just, like, things that are pretty hard to do but pretty simple or straightforward to verify.

**[11:00](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=660s)** Um, you really, really, really want unambiguous solutions. And I feel like in a lot of these talks, we always talk about successes. I snuck in a little failure here later, so you're gonna get to see that.

**[11:10](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=670s)** Um, and it's also a really interesting candidate for training an LLM judge model, right? Because grading a problem is actually a problem itself. And so if you... Like, grading that problem is a pretty verifiable answer if you have these, like, golden results that you want your LLM judge to be able to mimic.

**[11:36](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=696s)** Cool. So one thing to note before I get into each of these is that, um, each of these approaches, while

**[11:48](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=708s)** they're very different, we are training only a subset of the model in each of these cases. And so this is why they're not amazing for learning, like, tons of new data, right?

**[11:58](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=718s)** Like, RAG, um, and other solutions like agentic retrieval are much, much better if you wanna teach the model new information. Um, but- This is called, uh, I think low-rank adaptation.

**[12:11](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=731s)** Can anybody check me on that? Yeah, I see some nods. Cool. Um, and essentially for those who are interested, you should look more into it. It's a really, really clever way where you take the model weights, and you decompose them into two matrices.

**[12:23](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=743s)** Um, and then that essentially gives you a much smaller set of weights that you need to update in order to affect the overall model behavior. And so you don't fully readjust the entire model.

**[12:34](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=754s)** You don't make it forget the things it did before, but you still impart some new behaviors into it.

**[12:40](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=760s)** Um, cool. So let's start with a story. Um, when I joined OpenAI, I was working as a solutions architect, and what this meant was I was working directly with companies helping them deploy their, like, AI use cases and applications into whatever, um, domains they are working in.

**[13:02](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=782s)** Now, uh, one of our partners, one of our customers was working on a low latency function calling use case, kind of assistant style based on, like, taking action, right?

**[13:13](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=793s)** And so you would... Uh, the user would say something, um, and the, the model had to act. Um, but it was in an extremely latency constrained, uh, scenario, right?

**[13:23](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=803s)** So they wanted to use, back then it was 3.5, GPT-3.5. Um, GPT-3.5 was very, very fast, um, but not very accurate. Uh, GPT-4 was roughly the level of performance that they were expecting in terms of accuracy, but it was way too slow.

**[13:38](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=818s)** Uh, and so they asked us, "What can we do?" Um,

**[13:43](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=823s)** so, uh... Ooh, actually, [laughs] before I get into this, this would actually be fairly straightforward, and I feel like a lot of you could imagine how to do this if we had a lot of existing examples with, like, inputs and outputs, um, which [laughs] they did not have.

**[13:58](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=838s)** And so we were left to figure out, how do you fine-tune a model when you don't have, like, this, this great amount of data or, or these, like, good examples?

**[14:05](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=845s)** Um, and so we took a few different approaches, but I'm gonna cover the two main ones that we used that proved to be pretty effective.

**[14:12](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=852s)** So the first one is we did have all of the functions that they wanted the agent to use. Um,

**[14:21](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=861s)** one more thing I didn't say. They were trying to do this with 120 functions, which was unheard of at the time. I remember asking, um, some researchers like, "You know, what is like...

**[14:32](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=872s)** Uh, how many do we support usually?" And they were like, "Eh, five to ten maybe." I was like, "Okay. Okay, cool. Cool." Um, so this is actually the first time that anybody fine-tuned the model with over 100 functions because, uh, it did...

**[14:47](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=887s)** It-- The capability was not possible before. We had to have this built for this use case. Um, so what you're seeing here is the first step that we did.

**[14:54](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=894s)** We actually took the function, uh, schemas that the customer provided, um, and, uh, figured out a way to create every possible, like, permutation of the invocations of that function.

**[15:09](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=909s)** So for example, if we have like a toggle... Ooh, typo. If we have like set lights, uh, and it takes one parameter, and it's an enum, uh, here I'm essentially showing that the three permutations that you can have are set lights off, set lights on, and set lights red.

**[15:22](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=922s)** This was actually done completely deterministically. This was just like a, a Python script, um, that I spent way too long working on. Then, uh, search song is kinda similar.

**[15:32](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=932s)** Uh, there's more than one parameter. Here I skip the cases where you provide like multiple parameters, but essentially what this function did is it took a schema, uh, from a function, and then it spat out essentially every possible permutation of that function.

**[15:45](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=945s)** Um, and if it was like more... If like it exploded in complexity, we would like randomly sample from, from those.

**[15:51](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=951s)** Um, so this was the first step. Oh, and then if there were some samples that were non-deterministic like Katy Perry or like were open-ended, we would ask a model to like provide plausible values.

**[16:04](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=964s)** The next step was once we have those function calls, then we asked GPT-4 to go essentially from, "Here's a function call. Give me a command that would have resulted in that function call."

**[16:18](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=978s)** Um, and we did this for a large number of the permutations. Um, and so some of you might already be noticing what we're doing, but essentially if you like flip this in your head, now we have these input/output pairs where the input is the GPT-4 generated command, and the output is the function call itself.

**[16:38](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=998s)** So we're already on a pretty good track, right? We have a lot of data, um, but it's pretty... It's, it's synthetic, and we don't just want it to be synthetic.

**[16:45](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1005s)** We don't know if these are the kinds of inputs that the users will be giving, and if we are very off base, if we are like very out of distribution, we won't have as good, um, of a model in the end.

**[16:56](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1016s)** I will say the models are pretty good at generalizing, even if you do stuff that is slightly out of distribution because they have such a large set of weights in like a preexisting world model.

**[17:07](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1027s)** The second way we did it was distilling some data. Um, so, uh, the engineers we were working with did actually have, um, some unlabeled inputs, and we were like, "Okay [laughs]

**[17:18](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1038s)** . Well, here's what. You said GPT-4 was good enough for most of these cases. So let's do something. Uh, let's just run them through GPT-4 and get what outputs GPT-4 would give us."

**[17:30](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1050s)** Um, after this, I didn't include this in here, we actually did some filtering as well, and like we did a couple stages in this pipeline to essentially generate a lot of like distilled, um, still syn- still, still, uh, synthetic data, but, uh, hopefully very high quality.

**[17:46](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1066s)** And in the end, we took these two data sets, uh, passed them into GPT-3.5, um, and we achieved GPT-4 level performance at 3.5 accuracy. Um, and so this was one of the first like major successes that I saw with a supervised fine-tuning.

**[18:03](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1083s)** Now, note that this is a very constrained use case, so it's actually perfect for fine-tuning. The model doesn't have to do this like open-ended response. You're not trying to strive for a certain personality.

**[18:13](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1093s)** You just want it to call one function, and you want it to do it well, and you want it to do it fast. So this is a perfect use case to do distillation with supervised fine-tuning.

**[18:23](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1103s)** Actually, I wanna keep this interactive. I'll pause every now and then. Feel free to ask any questions. If I don't see any hands, I'll just, like, barrel along. Okay, I see a couple back there.

**[18:37](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1117s)** Uh, yeah, I think they're coming to you

**[18:40](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1120s)** with a mic.

**[18:45](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1125s)** Could you have...

**[18:49](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1129s)** Is it on?

**[18:49](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1129s)** There we go.

**[18:52](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1132s)** Six?

**[18:53](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1133s)** I can just... Yeah. Could you have distilled-

**[18:55](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1135s)** No

**[18:55](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1135s)** ... without synthetic?

**[18:57](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1137s)** So the question is, could we have distilled without synthetic data? Um-

**[19:00](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1140s)** Just for-

**[19:00](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1140s)** I think we would have preferred to distill without synthetic data, right? I think the, the use case that we... Like, the perfect case here is the engineers c-come to us and they're like, "Hey, we wanna get this model to be really, really fast, and we have 1,000 labeled examples."

**[19:12](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1152s)** And we're like, "Great. We'll get back to you in, like, a day." Um, instead, this is what we had to do. But yeah, that's a, that's a good question.

**[19:21](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1161s)** I think there's one back there.

**[19:25](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1165s)** What was the ratio between synthetic and real data? And how many examples would we need to do the

**[19:33](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1173s)** Yeah. So the question was, what was the ratio between synthetic and slightly less synthetic data, and how many examples did we need? Um, I think I'll, I'll answer the second one first, which is...

**[19:47](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1187s)** And we, we, w- I have this in a demo, and we'll, like, we'll look at the performance. So, like, um, at around, like, 50 to 100 examples, you start to see signs of life.

**[19:55](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1195s)** Um, and that might be, like, already enough for some smaller problems. Then if you start, like, pushing more toward production, you might wanna scale up to, like, few hundred, 500 examples.

**[20:05](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1205s)** In the demos I have later, I used fun... 150 examples and 500 examples. Um, but this is for supervised fine-tuning. For the other two kinds, you can actually use, uh, fewer and it's more forgiving, and we will talk about that in a second.

**[20:19](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1219s)** Um, and then the first one was, what is the ratio? I don't remember. [laughs] I, I think I tried some ablations where, like, I only provided one of the, um, one of each, and, like, um, it was best when I provided both together.

**[20:31](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1231s)** But I can't tell you what... I, I don't remember what the ratio was.

**[20:35](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1235s)** Yep.

**[20:36](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1236s)** Okay, so you, you said that there was around 100 functions?

**[20:41](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1241s)** Yes.

**[20:41](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1241s)** Okay. Yeah. I pretty much had the same question. So you're, you're basically saying for each function you had around 50 to 100 synthetic examples.

**[20:50](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1250s)** Uh, I don't rem... It, it was... I-I've said a lot of numbers around 100 and 500.

**[20:56](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1256s)** Yeah.

**[20:56](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1256s)** But I-I think they're being maybe conflated. We had 100 functions, around 100 functions. Each one we generated, um, I think it was, like, between 20 and 200... Like, we tried different amounts.

**[21:09](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1269s)** Like, between 20 and 200 examples, depending on how many permutations each function would give us.

**[21:14](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1274s)** Mm-hmm.

**[21:15](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1275s)** Um, and then also depending on which, which of the inputs. So all in all, I think it was in the, like, l- like, high hundreds, low thousands. Maybe, like, yeah, l-low to mid thousands of examples that we used.

**[21:29](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1289s)** Yeah.

**[21:31](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1291s)** And, uh, sorry if I'm skipping ahead here, but was there, um... Did, did that improve the function call accuracy for, like, choosing which function to call? Or did it just improve, like, how well it would call a function?

**[21:45](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1305s)** So, like, choosing the function versus, like, populating the function parameters?

**[21:49](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1309s)** Yes.

**[21:49](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1309s)** Both.

**[21:50](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1310s)** Okay.

**[21:50](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1310s)** It improved both.

**[21:51](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1311s)** Awesome.

**[21:51](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1311s)** Yeah, yeah. I mean, we, um, if I remember correctly, we got to, like, within 2% of GPT-4 at, like, a very small fraction of the latency.

**[22:00](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1320s)** Nice.

**[22:00](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1320s)** Yeah. Uh, something else that we tried was, like, what happens if you remove all the context, uh, all the functions from context, or, like, the parameters from context? Like, can it learn the parameters?

**[22:09](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1329s)** Like, 'cause we wanted to, like, really squeeze out as much context as we could to, like, reduce latency. And you know when you're cutting input context for latency reductions, you're, like, at, like...

**[22:20](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1340s)** Y-you're out of options, right?

**[22:21](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1341s)** Mm-hmm.

**[22:21](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1341s)** You should never start with that, but we were trying everything. Um, and that was actually not very good results. We, we, we realized, like, having things in context, like, removing them from context makes them much harder to learn-

**[22:32](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1352s)** Mm-hmm

**[22:32](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1352s)** ... through fine-tuning. It's not as, um, as good.

**[22:36](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1356s)** Thanks.

**[22:37](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1357s)** Yeah.

**[22:39](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1359s)** Yeah.

**[22:39](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1359s)** Yeah.

**[22:40](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1360s)** S-So how... Uh, follow-up questions that-

**[22:42](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1362s)** Mm-hmm

**[22:43](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1363s)** ... in the future if they have more functions, then do they need to retrain everything?

**[22:50](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1370s)** Uh-

**[22:51](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1371s)** Let's say they have 100-

**[22:52](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1372s)** Yeah, yeah

**[22:52](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1372s)** ... and, you know, they just have two more.

**[22:55](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1375s)** Yes.

**[22:55](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1375s)** So they would not scale, right? I believe.

**[22:57](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1377s)** This, this does not scale in that way. If you, if you, like, add new functions, you... Like, in this exact setup that we have, you would need to, to retrain.

**[23:06](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1386s)** Um, there are ways to just pick up training from where you left off. Like, you can fine-tune an already fine-tuned model. Um, and it just continues the fine-tune process essentially.

**[23:15](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1395s)** And would that be okay? Like, if you fine-tune on top of this with few examples-

**[23:19](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1399s)** I can try. Uh, I feel like it, it could be, especially for this case. It's so constrained.

**[23:23](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1403s)** Yeah.

**[23:23](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1403s)** I think you can get away with a lot in cases that are this constrained.

**[23:26](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1406s)** Got it.

**[23:26](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1406s)** Yeah.

**[23:27](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1407s)** Thank you.

**[23:27](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1407s)** I'll take maybe one, one more and then we will keep going. Yeah. How did your... How did the prompts change when you did this? How did the prompts change?

**[23:36](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1416s)** Yeah. Uh, how did the prompts change when I did this? Like, did you have... Were you able to reduce context of, like, what does each tool do? I see.

**[23:44](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1424s)** Uh, yeah, in terms of... So I think, um, the, the question is around, like, how much we managed to reduce the prompt size and, like, context that we put into the model.

**[23:52](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1432s)** The answer is a bit, but not that much. Like, we were able to get rid of most of the prompt and just say, like, "Classify into, like, one of these, and then here's all the functions."

**[24:02](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1442s)** But we weren't able to remove, like, types or the different parts of the functions themselves, um, from the context without losing performance. Yeah. Which was much more of an issue then because we were working with, like, a 4K context window.

**[24:16](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1456s)** Uh, this is maybe, maybe... I, I think we, like, had to, like, push, like, uh, Apply to, like, let us fine-tune a 16K model, and it was, whoa, it was crazy.

**[24:24](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1464s)** Now it's like you're fine-tuning, like, 1-million-token models. No, no problem. Okay. Um, cool. This is this case. I'll move on and- We'll have, we have plenty of time for questions.

**[24:34](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1474s)** Um, and if you're more, if you're curious to learn more, we did actually write a lot of this up in, uh, a cookbook called Fine-Tuning for Function Calling. Uh, you can run it, you can play with it.

**[24:44](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1484s)** It has most of what I talked about.

**[24:47](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1487s)** Okay, uh, time for the first live demo. So let's say we have a customer. I, I wanted to find a, um, a data set that would be easy to find.

**[24:56](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1496s)** So here I have Cursor, um, with like a very basic, you know, loading in OpenAI keys, yada, yada, yada, but then I'm loading in this banking data set, and essentially what it does, if we like print out, um,

**[25:16](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1516s)** the first thing in the data... It's not happy.

**[25:23](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1523s)** Oh. Cool. Um, we have some input text, you know, I'm still waiting on my card and a label, and the label is, uh, some like index into an array of labels, right?

**[25:43](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1543s)** Uh, of like actual text labels like, um,

**[25:50](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1550s)** uh, user is [laughs] not waiting for a card, but like, like arrival time or something like that, right? And so what we wanna do is we wanna get a model that can like classify this really, really well, and this is a good case for fine-tuning or for s- uh, supervised fine-tuning.

**[26:04](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1564s)** It's very straightforward, um, it's very direct, uh, and it's very constrained, right? So, okay, so here I load in the data. I load in the label names. I guess I could have just [laughs]

**[26:16](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1576s)** printed these. Cursor abandoned me today. Okay, yeah, activate card. Yeah. Yeah. We got like many of them. And so as you can see, this is not like a super easy task for the models.

**[26:30](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1590s)** This is like a lot of different labels they can pick from. Um, and this is as hard as I tried in my prompt. [laughs]

**[26:37](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1597s)** That's it. That's it. Um, and then it passed it all the labels. Um, and I guess this is a good time to say in supervised fine-tuning, your prompt does not matter as much, right?

**[26:47](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1607s)** You are showing like a direct, uh, like a direct examples, and so it, like you can skip a lot of the prompt engineering. Not all of it, right? If you give it like nothing to work on, it's not gonna like learn very well.

**[26:58](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1618s)** Um, but like... Or sorry. You could actually completely remove your prompt, and if you have a constrained enough example, it will still learn to do the right thing. This is not true about DPO and RFT.

**[27:09](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1629s)** You still need good prompts for both of those. Um, SFT, I, I would recommend having at least a decent prompt. Okay, so we have our data. We have our label names.

**[27:17](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1637s)** Uh, I loaded in the test data, uh, and I wrote my prompt. So now I have my messages. Uh, I'm using the Chat Completions API because fine-tuning right now I think works in that format, so I wanna keep the format consisting, consistent.

**[27:33](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1653s)** Um, so we have our system prompt, [laughs] which is this beauty, and then the user is just the input te- uh, the user messages is just the input text, right?

**[27:42](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1662s)** And then I write this very simple function that calls the API and gives it a classification, right? And so if I like test this out right now, um, look at that.

**[27:53](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1673s)** So how do I locate my card? Card arrival.

**[27:57](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1677s)** I guess that's correct, but like if I run it a few more times, you know, card not working, like

**[28:02](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1682s)** it's not good. To be fair, I don't know if any of us c-could do this with this prompt. Uh, it's pretty bad, but that's part of the point. Okay, so we have this sort of like inconsistent thing.

**[28:13](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1693s)** Um, now before we even start doing fine-tuning, we have to ask like, you know, should we do it, right? And this is one of the most important questions in fine-tuning.

**[28:23](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1703s)** I think this is part of why a lot of you are here. Should I do it? The answer is, how well is it doing on your evals, right? So I wrote this very small like parallel evaluation function, um, that essentially takes in a model string, a system prompt, uh, some like input samples to run over in parallel,

**[28:40](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1720s)** and then a number of workers since I'm like shooting them off in parallel, sort of like asynchronously. Um, I have a semaphore just so I don't like violate any like rate, uh, rate limits or like the number of workers that I have is like fixed.

**[28:53](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1733s)** Um, I'm like logging the progress, and then I have my score function, which just calls classify_intent, um, updates the progress, and then returns whether it equals the correct label.

**[29:04](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1744s)** And I shoot them off in parallel, and there we go. So, uh, this is my evaluation function. You know, people talk about like different, uh, evals, um, platforms. We have a way to do evals as where, as well on our platform.

**[29:20](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1760s)** Um, I think I'm gonna stick to this for this example since I wanna keep things like mostly in this notebook. Um, and we can like see little pretty progress bars that I made.

**[29:30](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1770s)** Okay, so now we have GPT, uh, 4o mini and 4o.

**[29:36](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1776s)** This will come in later, uh, and we can run it, right? And so if we run this evals, we're essentially taking the testing set, um, made up of one hundred and fifty examples, uh, running it.

**[29:48](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1788s)** My progress bars aren't working correctly. That's fine. Uh, it still finished, right? So I just ran 4o mini, and it ran 4o, and now we get the relative accuracies, which is seventy-five percent accuracy for 4o mini and eighty-three percent for 4o.

**[30:02](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1802s)** So, you know, not bad. Let's see if we can do better.

**[30:06](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1806s)** Um, cool. So this is just, I'm taking the actual data sets and then dumping them out into files that we can use for training. Now, if the important part here is the format.

**[30:20](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1820s)** So the format of a fine-tuning model, and like let me see if I can just... I, I just love pulling up docs in talks. Uh, it's, it's what everyone else will be doing.

**[30:32](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1832s)** Um, let's see. Oh, by the way, you should all check this out. Agents SDK TypeScript came out today. Uh,

**[30:43](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1843s)** where are we? There we go. So if we look at the format... By the way, I know this stuff. I'm not doing this for me, okay? This is for everyone to see.

**[30:55](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1855s)** Uh, cool. So here we go. This is the JSONL, which is just like JSON lines, data format that you'll, you'll wanna be passing, which is, um, a messages, uh, array, like a, a field.

**[31:07](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1867s)** It's array that you're used to, the one you know and love. Um, and all it's gonna do is it's gonna take the last assistant message and learn from it.

**[31:16](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1876s)** Um, here, the last assistant message is a function call, so it has, like, the whole schema. Um, but if we look at the data that we're producing here,

**[31:27](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1887s)** these are like, you know, this is my amazing prompt. Uh, these are like the... This is all part of the prompt, right? And then when I get to the very end...

**[31:37](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1897s)** Oh, boy. Okay. Uh, then we just have... So that's the developer message. Then we have the user message, which is the input, and then the assistant message, which is what we want it to respond.

**[31:49](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1909s)** Um, and that's the whole setup, and what it's gonna do is it's gonna learn from that last message. Uh, so we can either shoot this off from the, uh, fine-tuning UI, but I am gonna show you...

**[31:58](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1918s)** I'ma... I'll show you how to do both. Um, cool. So now what we're doing is we're taking the dataset, putting in this format, and saving it, and calling it train.

**[32:08](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1928s)** Uh, we then, like, upload the files. So it's important that we... Like, for, for us to reference files within a fine-tuning job, we have to upload them to the OpenAI API first.

**[32:17](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1937s)** So client.files.create. We have to set the purpose to fine-tune. Give it the file. Here are the file IDs that we have. And now fine-tuning is as simple as, like, this API call, right?

**[32:29](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1949s)** We pass in the base model. Uh, the reason I had the mappings between, like, the base model, like 4o, and, like, the full snapshot is because it can't take in, um, aliases.

**[32:39](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1959s)** It has to take in, like, the full snapshot. Then we pass in the training file, which is gonna actually train on validation file, which is gonna tell us how well it's doing, uh, so it doesn't overfit.

**[32:49](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1969s)** And then I'm just passing the number of epochs. There's many more parameters you can play with. I just wanna give you a sense.

**[32:55](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1975s)** Um, so cool. I already ran this. [laughs] I don't want you all to sit here waiting. Uh, f-fine-tuning jobs can take anywhere from thirty minutes, a-and this is, uh, on the OpenAI API, anywhere from thirty minutes to twenty-four hours.

**[33:12](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1992s)** So give yourself time. Never do this right before a talk.

**[33:17](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=1997s)** Uh, cool. So we have our fine-tuning job. Then we load the model, right? We, like, check the model. Uh, we, we check the job. We see if it succeeded.

**[33:26](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2006s)** We load them in. I actually already saved them here. And now the question is: How well did it do? I fine-tuned, um, as you can see, I made some examples with...

**[33:36](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2016s)** I guess I skipped over this, but I made some examples with 150 examples, and I made some with 500. And I trained both for, uh, GPT-4o and GPT-4o mini with each one, just to do, like, a little comparison.

**[33:50](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2030s)** Uh, and so I ran it, and I also compared it against o4 and o3. And the final results at the very, very end, this is what they look like.

**[34:00](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2040s)** So, uh, baseline eighty-three percent, seventy-five percent. Uh, reasoning models a little bit better, eighty and ninety. Um, but the fine-tuning models blow everything out of, like, blow everything else out of the water.

**[34:12](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2052s)** Um, and this is kind of to, to show, like, how convenient fine-tuning can be, right? Like, it's doing better than o3 at a task that, like, I barely wrote a prompt for.

**[34:23](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2063s)** And I think even 4o mini... Yeah, 4o mini with 500 examples is as, is, like, actually technically better than 4o. But, like, they, they sort of re- like, are reaching much higher levels.

**[34:33](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2073s)** So this is what I wanna show how you can, like, get fine-tuning and, like, when it's worth it. Now, if this was something I could have done with more prompt engineering, maybe.

**[34:41](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2081s)** But, like, this is a case where I have the data, I wanna run it. Pretty straightforward. Uh, maybe, yeah, I'll pause here again for, for questions. Yeah.

**[34:52](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2092s)** Is the fine-- Oh. Do the fine-tune runs check for overfitting? And if they do, do they stop, or do you have to be, like, watching it-

**[35:03](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2103s)** Nope

**[35:03](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2103s)** ... while you're like, "Ah."

**[35:04](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2104s)** Nope. So the question is: Do the fine-tuning runs check for overfitting? No, they don't. I mean, you can see it. You can see it on, like, the diagrams.

**[35:10](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2110s)** Let me see if I can actually pull up these jobs. Um,

**[35:15](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2115s)** maybe this last one.

**[35:19](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2119s)** I guess the second question then is: Do you just kill it after the diagrams show you that it's crappy? Or, like, how do you know what to do next? [laughs]

**[35:26](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2126s)** Um, am I in a different org? Okay. I may have done this in a different org, [laughs] so I'll pull it up at a different time. But, uh,

**[35:39](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2139s)** yeah. Um, I don't wanna leak anything. Sorry. Uh, sorry, what was the question again? Uh, do you ha- You, you do have to s-

**[35:45](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2145s)** When you see the overfitting, like, what do you do?

**[35:48](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2148s)** Well, I mean, yeah, you, you can stop it and try again. Uh, I think you're asking me a very, like, data science general question. What do you do when you see overfitting?

**[35:56](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2156s)** So many things you can do.

**[35:57](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2157s)** But in this case specifically, it's like, you know, you don't wanna have a twenty-four hour job-

**[36:01](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2161s)** Yeah

**[36:01](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2161s)** ... doing a thing. Like, yeah.

**[36:03](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2163s)** You, you can stop it. Yeah, you can stop it. Uh, you can stop it, and I think you'll still be able to test with the latest snapshot maybe. Uh- Right here.

**[36:12](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2172s)** Here? Yeah.

**[36:12](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2172s)** Yeah. Hey. Um, couple of questions. How do you decide between, like, when do you wanna fine-tune versus not? Like, do you just lean to a-always using o3, or, like, when do you sort of pick up to, like, actually go fine-tune?

**[36:23](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2183s)** I'll, I'll get into this more later, but I think the short of it is always start with prompt engineering and see how far you can go, and then run evals, right?

**[36:33](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2193s)** And so i-if, if it's as good as you want it to be, that's great, right? Um, and if you, if you are still changing the prompt and you are still getting better results- There's no reason to fine-tune yet, right?

**[36:44](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2204s)** I think fine-tuning is something you wanna consider, like, when you have enough data for it to be worth it, and the data is, like, pretty clean, and, like,

**[36:54](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2214s)** it's not really like a, eh. Like, y- y- you kinda have to have, like, the, the, the resources ready for t- to do the fine-tuning.

**[37:01](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2221s)** Fair enough. And then, like, which models do you, like, support fine-tuning for right now? And, like, does it keep changing over time? Like, I know it used to support like, you know, 3.5 and then 4, like-

**[37:09](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2229s)** Yeah

**[37:09](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2229s)** ... is everything, like, when it comes out, like, instantly gonna support fine-tuning or is there like... What's the lag period behind it?

**[37:14](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2234s)** I think we have... Ooh. [laughs] [laughs] [laughs] Oh, man. Uh, where are we? I think we now, like, say... Yeah, which ones support fine-tuning on the models page.

**[37:30](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2250s)** This is why I like docs [laughs] and live, uh, browsers. Uh-

**[37:35](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2255s)** Yeah, did you have to do any, uh, hyperparameter tuning?

**[37:38](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2258s)** Not for this.

**[37:39](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2259s)** Okay.

**[37:39](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2259s)** Uh, not for this. Yeah.

**[37:41](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2261s)** Does it have any, any impact on the results, like updating, learning rate?

**[37:46](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2266s)** Sh- sure.

**[37:46](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2266s)** Yeah.

**[37:46](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2266s)** But I'd say that falls into the, like, the, the ca- the, the field of, like, it's gonna, it's gonna be,

**[37:53](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2273s)** uh, very case by case. You have to, like, run different, different things. Th- there's not a lot of good intuition that I have built that I can share with you.

**[38:01](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2281s)** Um, but I'm sure if you, like, look online, everyone will have their own opinions. Yeah.

**[38:05](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2285s)** Thank you.

**[38:06](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2286s)** Yeah, I'm curious on, um, after you fine-tune, can you still tweak the system prompt? Or if you do, do you need to then fine-tune again?

**[38:15](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2295s)** Yeah, that's a good question. You can tweak the system prompt, but, um, you are now out of distribution, and you are sort of hoping the model was able to learn from your, like,

**[38:27](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2307s)** enough out of distribution behavior that it won't. I would recommend if you fine-tune with a prompt, always use that prompt. If you're gonna change the prompt, fine-tune again. Um, or just, like, use many different prompts during your fine-tuning.

**[38:40](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2320s)** You don't have to use just one. Uh, if you use multiple different prompts, you might, like, you might prevent it from collapsing too much into, like, one specific kind of behavior.

**[38:49](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2329s)** Um, but g- good question. Uh, yeah.

**[38:55](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2335s)** Uh, can you go back to the notebook for one second?

**[38:57](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2337s)** Yep.

**[38:58](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2338s)** It appeared to me like fine-tuning the 150 4o made it worse. Is that true? And if that happens, how do you know when to stop and tune?

**[39:06](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2346s)** Fine-tuning for 4o mini. For f-

**[39:13](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2353s)** 4o.

**[39:13](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2353s)** 4o. Oh.

**[39:13](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2353s)** The fine-tuning made it worse, but fine-tuning made it too so that... How do you know when it's gonna start to go up? Because really it went up.

**[39:22](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2362s)** Well, yes, that's a good question. I don't know what happened. [laughs]

**[39:25](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2365s)** Yeah.

**[39:26](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2366s)** I think, um, either I made a mistake or I, um...

**[39:34](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2374s)** I would love to pull up the graphs right now. Uh, the reason I'm not is because they-- I think I ran these on the OpenAI org, and I don't wanna pull that up on screen live.

**[39:44](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2384s)** Um, but that's what I recommend you do.

**[39:46](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2386s)** Understood.

**[39:46](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2386s)** Yeah.

**[39:46](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2386s)** Ask them.

**[39:48](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2388s)** Uh, yeah.

**[39:50](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2390s)** Um, regarding like overfitting, do you have like, uh, ergonomics to do that in the SDK? Like, like defining-

**[39:57](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2397s)** No

**[39:57](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2397s)** ... a test set and then-

**[39:58](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2398s)** Oh, yeah, yeah. I mean, you, you, you can define a test set, validation set, and it'll like do both.

**[40:02](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2402s)** And can you determine when, when you see the, like, the curve go, go up of like the test set?

**[40:08](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2408s)** Yeah.

**[40:08](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2408s)** Like when you see them cross, do you stop the job or you have to check it ma- manually?

**[40:12](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2412s)** I guess we can just pull up like an old, older one. Um, I just don't know how successful it'll be.

**[40:19](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2419s)** But like, you know, you get these... What were, what was I doing?

**[40:25](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2425s)** Yeah, but like the, the blue line is validation loss and the, the green one is... This is clearly like not an amazing fine-tune run. I think this was pretty old, but this is like what the graphs look like.

**[40:36](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2436s)** Yeah. Okay, uh, I'm realizing, uh, we still have a lot left, and I'm running out of time, so let's keep it chugging along. Um,

**[40:47](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2447s)** cool. Okay, so rules of thumb for supervised fine-tuning. It's best for simple tasks. Um, models can regress on other tasks, so I mean, this regression that you called out, confusing.

**[41:01](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2461s)** I'm not sure what it was. Um, and but the thing is if you, if you then test it on different things that you did not fine-tune for, you may see regressions.

**[41:09](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2469s)** So this is for very constrained cases. Data diversity is critical for that reason. Anything you don't include might regress. Um, hundred samples to start, five hundred plus is best.

**[41:19](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2479s)** Okay, DPO. Uh, training a model on jokes. Uh,

**[41:27](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2487s)** so [laughs] I, my, my, my thinking here was like if we take a mo... Like jokes, like this funniness principle is like very hard to evaluate for, but you know between two options whether something is funny or not, so this feels like a good candidate for DPO.

**[41:41](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2501s)** Uh, so I generated a bunch of, a bunch of jokes for, with 4.5, hoping they were gonna be good. Um, m- most of them were not, some of them were.

**[41:49](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2509s)** Uh, I really wanted a data set, and this is really what it comes down to. All of these are about the quality of data. I did not have high quality data.

**[41:56](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2516s)** I had some medium quality data with a, um, like mediocre validator. So like w- uh, then did some manual filtering. Like, did I laugh? Uh, did I, did I like exhale a little bit more?

**[42:09](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2529s)** And then, um, okay, the interesting part is once I have this subset of good jokes, uh, which really should have been like a nice data set,

**[42:17](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2537s)** uh, remember what we're trying to do, right? We're trying to get some inputs and then two pairs. So I went backwards again t- from joke, I extracted the topic,

**[42:26](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2546s)** um, and once I had a topic for each joke, I once again went forward, uh, with 4o and asked it to like generate a corny joke for that topic.

**[42:36](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2556s)** Um, and so what we're left with is once again input topics and then good jokes and bad jokes. For that topic. Um, and so hopefully the, like, main delta between those jokes is gonna be one is good, one is bad, they're about the same topic, so, like, that delta should be stronger, um, as opposed to just giving

**[42:54](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2574s)** it two unrelated jokes. Maybe it's like, ah, like, you know, he's looking for, like, cat jokes or something. No, it's like similar jokes, one's funny, one is not. Um, did it work?

**[43:05](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2585s)** Sort of. Um, this is one of the results that I got. So two guys are hunting when one collapses, suddenly stops breathing, and appears lifeless. Panicked, his friend calls emergency services.

**[43:16](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2596s)** "Help, my friend collapsed. He's not breathing. I think he's dead. What should I do?" The operator calmly replies, "Stay calm. First, let's make sure he's really dead." Then there's a short silence followed by a loud gunshot, and then the guy comes back on the phone, "Okay, now what?" [laughing]

**[43:30](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2610s)** Okay, so, uh, is it original? I don't think so. No. But, like, you know, it's funny. Uh,

**[43:39](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2619s)** cool. So, um- It's based. Yeah, but, like, can you tell me an original joke right now? It's exactly that joke. Exactly that joke? Ten years ago, I would have been with it. [laughing]

**[43:51](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2631s)** I agree. Me too. I would say almost all the jokes that the models generate, h-- like y- you are hard-pressed to make, like, a, a good one. But I think it's still, like, it's not a null result because the fact that it was able to, like, give me a good joke on command is a hard thing to

**[44:08](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2648s)** do, right? Like, I think if you ask ChatGPT for a good joke now, it's, like, harder to get that to happen. So even though these are, like, not new jokes, the idea is to, like, elicit the good jokes.

**[44:18](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2658s)** Um, what was I gonna show you? Where's my notebook?

**[44:24](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2664s)** Um, yeah. So here is the data in the format that we said, right? So we have the user input, then tell me a joke about topic, and then we have the preferred output, and then the not preferred output.

**[44:40](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2680s)** Amazing. Cool. Let's keep going. Um, okay. So DPO, it's more forgiving about data diversity because if you give it, like, a bunch of examples that are all specifically jokes, and then I ask for, like, um, a speech about something, um, it's not gonna give me a joke necessarily, right?

**[45:04](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2704s)** Because it didn't learn to say jokes, it learned to get funnier, hopefully. Um, so it's like th- that delta is, is important, and it is less constraining than SFT.

**[45:15](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2715s)** Um, it's, it's much more for, like, these which do you prefer, uh, scenarios, and, like, it's hard to evaluate unless you have, like, humans or, like, some, like, natural signal.

**[45:25](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2725s)** Um, and you can actually run it after SFT. Okay, reinforcement fine-tuning, the one I wanted to save time for, which I didn't. Eh, I still have some time. Um, the shape of it, as we talked before, th- this is, I think, a pretty exciting one is, like, as time goes on, um, I think more and more use

**[45:42](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2742s)** of this is gonna, is gonna start happening because this is the first way, um, that I see that, like, we are really making this algorithm public, like, this reinforcement learning algorithm public, and you can, like, become, like, get SOTA, like, state-of-the-art results on whatever your task is, um, like, beyond o1 and o3.

**[46:01](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2761s)** Um, cool. So what does this algorithm look like?

**[46:05](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2765s)** You have a bunch of inputs. Give it to the model. Model, for each of the inputs, generates this, like, chain of thought to the output. Then you have your grader.

**[46:13](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2773s)** Your grader evaluates the results, right? Um, how does it do this? However you want, uh, and we'll get to that in the next slide. But importantly, when it performs well, it reinforces those behaviors specifically and whatever led to that chain of thought.

**[46:29](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2789s)** And so good chain of thoughts, um, that, like, get high scores are more likely, like, to, to, to keep going, like, to... It's more likely to generate those chains of thoughts that lead to high results, which is exactly how, like, o1, o3, and these reasoning models are trained in the first place.

**[46:45](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2805s)** So you can do this. Um, now, these are the very, very important things to keep in mind. You wanna have, uh, unambiguous grading. Um, in an example you'll see later, the grading was a little bit less, uh, unambiguous, and the results varied.

**[47:02](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2822s)** Um, you want very low noi-- and, and by unambiguous, it just means, like, if you ask a bunch of people, uh, who are, like, fairly smart and have the same rubric how to get to the answer, they will all give you the exact same answer.

**[47:13](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2833s)** Um, you want very low noise data, so if you have, like, any mistakes in your data, they're gonna, like, magnify in a way that is not normal for, like, SFT and DPO.

**[47:22](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2842s)** So it's very, very, very important for you to clean your data and not have, like, noisy signal. You want, you want it to be high signal, like, a- and this kinda goes with the last one.

**[47:31](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2851s)** You want it to be able to actually get to the solution, um, 'cause it's learning to reason. It's not necessarily learning, like, new facts or, like, new, new things.

**[47:39](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2859s)** It's like, it's learning how to, how to get to the solution. Um, and because it is, like, so... It's, it's very data efficient. You can give it, like, forty to eighty very high quality, very high signal examples, and it can, like, learn to reason over them and generalize, uh, to other examples in that set.

**[47:58](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2878s)** Uh, cool. So now let's talk about graders. Uh, there's a whole myriad of graders you can pick from. There's stringy, like, string checks. Um, there's text similarity. Um, you can write Python code, sandboxed, no internet access, a few libraries preloaded.

**[48:14](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2894s)** Um, and you can have that Python code be the grader itself. You can have a score, like mo- uh, model graders. So model graders are just, like, the, like, using the LLM with a prompt, um, one that outputs a score, one that outputs a label.

**[48:28](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2908s)** And we have a multi-grader. You can nest these as much as you want, and then you write a combination function. Um, and so this is how you can define the grader.

**[48:37](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2917s)** I'd say it covers most of the cases where you would wanna have something graded. Um, and you can get pretty, pretty good results.

**[48:46](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2926s)** So, uh, this was my idea for the talk. Um, I hate email. Let's make a model that can, uh, do the thing... Like, I-- It's not that I want it to respond to email.

**[48:56](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2936s)** It's I wanna know whether it has to show it to me or whether I can ignore it and never have read it in the first place. Uh, so that was the idea.

**[49:04](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2944s)** So I made this little, like, email labeler for myself, and I became a little data labeling [laughs] person for a day. Um, turns out if you make an interface that is nice, you can go so much faster.

**[49:18](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2958s)** Um, so I labeled around six hundred emails. Uh, my, my categories were like, uh, am I gonna glance, ignore, archive it, which is like receipts, store it, which is like I wanna see it later, respond within different time frames, take action within different time frames.

**[49:33](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2973s)** I actually didn't end up using the topic.

**[49:36](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2976s)** Um, and I can download it as a JSONL. Now, what do the instructions look like? I have some formatting. I have some classification instructions with, like, a little bit of extra instructions, but I didn't try very, very hard with this prompt.

**[49:51](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=2991s)** This will come back to bite me. Um, and then the input itself I formatted as, um, uh, like, th- this, like, XML-ish. So I wrapped each, uh, each in an email.

**[50:02](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3002s)** The input is in an email with sender, subject, date, and then the stringified body, uh, plain text, uh, email.

**[50:11](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3011s)** How, um... Yeah. So this is... Then I formatted the data for reinforcement fine-tuning, which is a set of messages in the same way that you would for SFT or all the others.

**[50:21](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3021s)** Um, and then I use reference answer. You can use any other fields that you want, but that is essentially, uh, fields that are accessible to your grader. Uh, and then the grader, which I define below, uh, is just a string check grader that takes the, uh, reference answer action and compares it to the sample output.

**[50:39](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3039s)** And if they're equal, we're, we're good. Um, now, how'd it go?

**[50:45](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3045s)** Like, okay. Not amazing. Um, and I ha-- I, I, I think I know why, right? So first of all, like, this is just my whim. Like, I was just, uh, like, wh-whimsy deciding whether an email is important or not.

**[51:01](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3061s)** It's a very hard function to model. If I w-- If I was asked to label the same emails again, would I hit, like, a hundred percent the same classifications for all of them?

**[51:10](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3070s)** Probably not. And that's exactly the scenario you wanna avoid. Um, it was somewhat noisy. I think I, like, screwed up, like, one or two, uh, and that, like, uh, compounds.

**[51:20](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3080s)** Um, a hundred and fifty examples, that was actually fine. Like, if they were very high signal, this would've been, like, a better result, but they weren't. Um, and I didn't really try with a prompt.

**[51:30](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3090s)** The model doesn't know what I want, and it's trying to figure it out. It's like, it's like as if I gave you this task with the emails and I locked you in a room and you get to, like, maybe write some notes, uh, and I, like, slip you some food and water.

**[51:43](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3103s)** Um, and then the grader, uh, you know, string equality, that was fine, but there's only, like, a few categories, so the model could guess some, and you wanted to make it not, uh, very guessable.

**[51:55](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3115s)** Um, okay. So that was my failure. Now let's take a look at something that, like, reinforcement fine-tuning is actually quite good at, right? So, um, predicting the number of hydro bond, uh...

**[52:05](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3125s)** Sorry. Yeah, hydro bond... I think it's... Yeah, hydro bond donors and acceptors. Um, this is actually fully out of what I understand, um, but the model can learn to do this quite well.

**[52:16](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3136s)** So the task is to take in some chemicals, um, formatted in a specific format, and then predict the donors and acceptors, uh, to analyze it. And this is an example of one of the inputs.

**[52:29](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3149s)** Um, now the output schema is defined on the left. We have acceptors and donors, uh, which are just two numbers, uh, and it just has to output these two fields.

**[52:38](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3158s)** And then on the right, uh, I have my grader, which is a multi-grader. It just checks for each of them, right? And the weight is, it gets half if it gets the donor right, half if it gets the acceptor right.

**[52:53](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3173s)** Um, I'm gonna pause here 'cause this is an important slide, if there's any clarifying questions. Otherwise, I'll move on.

**[53:01](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3181s)** Amazing. Um, so what were the results? Much better. This started at roughly, like, sixty-five percent. Um, it ended up going to... I think it started, like, touching eighty percent, right?

**[53:15](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3195s)** And this is o4-mini. Um, o4-mini, like, does not have a very vast world knowledge. It really has to, like, learn to reason through things. Um, I'd say even this result is not, like, fully exemplary of how good it can get.

**[53:29](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3209s)** The reason it's not as good is because it does need some world knowledge to understand, um, like, this sort of simulation that you have to do with the hydro bonds.

**[53:37](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3217s)** Um, but you still see this, like, very, very high performance that it-- like, you would not get with something like supervised fine-tuning.

**[53:45](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3225s)** Yes.

**[53:46](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3226s)** Did you use DPO before this? Would you like to hear an email example with DPO first and then do this second?

**[53:53](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3233s)** Yeah. One thing I forgot to put in the slides, SFT and DPO you can do with non-reasoning models. RFT you can do with reasoning models, and there's no interplay.

**[54:01](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3241s)** Can you repeat his question?

**[54:03](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3243s)** Yes. Sorry. He asked, um, if there... [laughs] I'm blanking.

**[54:09](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3249s)** It-- whether you can do DPO before RFT, and the answer was, uh, SFT and DPO are for non-reasoning models, RFT is for reasoning models, and it's like an IFF.

**[54:19](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3259s)** Um, cool. So some thoughts on, uh, notes on reinforcement fine-tuning, only for reasoning models. Uh, it's extremely sensitive to noisy data. Um, agentic use cases are limited by a single turn, right?

**[54:31](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3271s)** So you can't yet have these, like, long horizon tasks with multiple turns and function calls. Uh, and reinforcement fine-tuning, I would love to see that. We'll see if we ship it at some point.

**[54:42](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3282s)** And then, um, you want the data to be high signal, uh, and you want a solid grader, and if you provide both, you are likely gonna reach, like, state-of-the-art performance on the task that you are going after.

**[54:55](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3295s)** Um, cool. So this I think is one of like the most telling slides. I believe

**[55:03](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3303s)** that is most of what I have for today. Um, I have a notebook. I have a ton of stuff that I didn't quite go through. Um, I'm happy to dive into that, but I kinda wanna leave this open for questions and like poking around, um, different parts.

**[55:18](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3318s)** Actually, how much time do I have left?

**[55:20](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3320s)** It's like an hour.

**[55:22](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3322s)** An hour? Oh, great. We can do so much in this time. [laughs] Uh, you guys are, are captive. Okay. Yeah. I, I do wanna do a little quick questions, and then we'll move on.

**[55:33](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3333s)** One thing I started and didn't do is another kind of tuning, um-

**[55:38](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3338s)** He's gonna-

**[55:38](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3338s)** ... which I can do live, which is prompt tuning, um, which I'm gonna make up on the spot. So if you wanna see that, stick around. Um, but yeah.

**[55:47](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3347s)** Questions. Yeah.

**[55:48](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3348s)** Yeah. Hi. Uh, so I had a small question. Uh, so you're saying that if I have a non-reasoning model, and let's say I do an SFT step with it, uh, can I induce thinking into it?

**[56:01](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3361s)** For example, if I create a dataset input/output pairs, which has, let's say, thinking into it as well. So would you call it the same amount of thinking as you would get in a, a reasoning model?

**[56:15](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3375s)** Um, you would get thinking. It's a very kind of... a very different kind of thinking because it's, it's purely, it's learning by imitation. Um, so it's not learning to like, uh,

**[56:27](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3387s)** reason in order to get to an answer. It's learning to imitate the thought process, um,

**[56:33](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3393s)** regardless of whether it's actually useful to it or not, right? Um, however, on the other... Like, whereas reinforcement fine-tuning, like it is, it is the one producing the chain.

**[56:43](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3403s)** And so, like if it gets to the right answer, it means that chain was useful like, in, in practice. And that is true for like every single time that it gets reward, it's because like it managed to get there.

**[56:54](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3414s)** So it's, it's like, it's pretty different. I'd say like, yeah, SFT with a, um, reasoning is like what we started to see a little bit like maybe a year ago.

**[57:04](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3424s)** Um, but reinforcement, uh, learning is really how you get like high quality learning. Yeah, like chains of thought.

**[57:11](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3431s)** Uh, yeah.

**[57:12](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3432s)** Yep.

**[57:13](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3433s)** Or sorry, somebody has a mic. Yeah.

**[57:14](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3434s)** Here we go. Yeah. Um, thanks, Ilan. Could you go back to the slide, um, where you showed the inputs to the RFT? Yeah, this one. Um-

**[57:21](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3441s)** This one

**[57:22](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3442s)** ... showing the weights. Is-

**[57:23](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3443s)** Sure.

**[57:23](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3443s)** Does it, um... So for the calculated output, can I, um, basically instead of just like a, a, a lookup into a dictionary, can I have functions there, like, like to...

**[57:35](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3455s)** So, so can I pass in, uh, a function to check if the code runs and output a number, like a one or a zero to see if it runs, for example?

**[57:44](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3464s)** Um, can you, can you say it again?

**[57:46](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3466s)** So if, um, I was just thinking, um, one of the guys in the team is fine-tuning a model at the moment to write, uh, Triton code, and one of the checks he has is like, does the code actually run?

**[57:55](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3475s)** Yeah.

**[57:55](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3475s)** Like is it valid Python? Is it possible to encode that as a grader, this-

**[58:00](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3480s)** You could do that in a hacky way.

**[58:01](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3481s)** Yeah.

**[58:02](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3482s)** Right?

**[58:02](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3482s)** Yeah.

**[58:02](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3482s)** So you could use like a, um, a Python grader and inject the model response. Like just do like, um, eval or like-

**[58:15](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3495s)** Yeah

**[58:15](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3495s)** ... exec.

**[58:16](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3496s)** Yeah.

**[58:16](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3496s)** Which if you've come to my previous AI engineer talk, I did the same thing. Don't do this.

**[58:20](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3500s)** Yeah.

**[58:20](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3500s)** But you could, you could, uh, get it to work.

**[58:23](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3503s)** Yeah.

**[58:23](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3503s)** Uh, i- if it has all the right libraries and doesn't need internet access.

**[58:26](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3506s)** Yeah.

**[58:26](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3506s)** Which it might not. Yeah.

**[58:27](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3507s)** And, um, just the... And then on the, the weights you have there, does it matter the

**[58:33](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3513s)** magnitude, I guess, of like what you're calculating? Like you should, should you like aim for it to sum to, to one or, or a hundred or like it doesn't really-

**[58:40](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3520s)** Um-

**[58:41](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3521s)** ... like make a difference?

**[58:41](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3521s)** I don't think it matters.

**[58:42](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3522s)** Yeah, yeah.

**[58:43](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3523s)** Yeah. Um, it asterisk in the way that like...

**[58:49](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3529s)** It, it doesn't really matter, asterisk. You can look into the asterisk.

**[58:52](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3532s)** Yeah, yeah.

**[58:52](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3532s)** Yeah.

**[58:52](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3532s)** Okay. Cool. Thanks. Um-

**[58:56](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3536s)** Um, I wanna do some in the back 'cause I feel like I've been missing some in the back. Yeah.

**[58:58](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3538s)** Y- yeah. You, you mentioned that it wouldn't, the RFT wouldn't work for multi-step, uh, agent stuff. Could you talk a little bit more on like why, and if, if you, if OpenAI were to make it work for that, what that would look like?

**[59:14](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3554s)** Mm.

**[59:14](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3554s)** I just kinda didn't understand.

**[59:15](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3555s)** Yeah, yeah. So, so the reason I said that, um, is because right now it only does a single turn, and it only evaluates the output of the model. If the model say like calls a function, there's no way to provide it the result and let it keep going, right?

**[59:32](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3572s)** And so that's really what you want for like an agentic evaluation loop, which RFT does not currently have. Um, I, I think that would be awesome if like we did have a way to like, um, provide the output of the model and like do these more end-to-end training.

**[59:49](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3589s)** Um, but this is what we have right now.

**[59:52](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3592s)** Gotcha.

**[59:53](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3593s)** Yeah.

**[59:53](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3593s)** Thank you.

**[59:56](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3596s)** I, I wanna do in the back first a little bit. Yeah.

**[59:58](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3598s)** For, for the hydro bond example with RFT-

**[1:00:01](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3601s)** Yeah

**[1:00:01](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3601s)** ... you used a generic string check, but you could inject more domain expertise to check if it's valid SMILES, if it's only using like chemical examples. You know, when do you need to design that type of custom grader, and when is a generic grader sufficient?

**[1:00:17](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3617s)** Yeah. So the beginning of the question was in the, uh, hydro bond example, um, we use like yeah, this, this string checks. When is it worth using more complex, um, graders?

**[1:00:31](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3631s)** I think the answer is like, where you think it would benefit. Uh, like is it a more accurate score? Is it a higher signal grade? Because if the answer is yes, then you might actually just get higher, like better results, right?

**[1:00:44](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3644s)** It's gonna maximize whatever this grader says is good. And so if you can better tune what that means, like what good means, you will just get better results. Yeah.

**[1:00:54](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3654s)** Um, or does someone else have the mic other?

**[1:00:57](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3657s)** Hi.

**[1:00:57](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3657s)** Yeah, yeah.

**[1:00:58](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3658s)** Uh, can you tell us more about the RFT algorithm or some details about how it works?

**[1:01:02](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3662s)** Yeah, yeah, yeah. Here, here. Just come here. No, I'm kidding. No. Um, I mean- It, I think obviously I can't share like the, the exact details, but like it is, it is fundamentally like a, a very, very similar algorithm to the exact algorithm that we used for o1 and o3, right?

**[1:01:17](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3677s)** Like, this reinforcement learning with language models is like exactly how we did our reasoning models, um, and we are putting as much out as we can, right? And so like you can actually get these like really, really insane results, um, if you have clean data in, uh, in your scenarios.

**[1:01:36](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3696s)** Yeah. The reason... I, I really wanted to come with like a lot of really good examples. The reason I can't come with a lot is like, A, a lot of them are like proprietary and I can't share, and B, I wasn't able to do many myself because I don't have a lot of really good data that I

**[1:01:48](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3708s)** work on. Um, yeah. So back there.

**[1:01:54](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3714s)** So our time is our most precious resource.

**[1:01:57](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3717s)** Mm-hmm.

**[1:01:58](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3718s)** How do you determine when fine-tuning is worth it versus integrating with a new model or getting better data?

**[1:02:06](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3726s)** Yeah. Maybe this is a little bit of a hot take, but I would avoid fine-tuning until you need it. Um, right? Like if you, um,

**[1:02:20](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3740s)** if you can get away with prompting, you should just use prompting. Yeah. Uh, and fine-tuning, the, the way you actually know... Sorry, I blanked for a second. Um, you really wanna evaluate, right?

**[1:02:31](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3751s)** Like if you, if your evals are showing that like you are reaching the limits of what you can accomplish through prompting, but you know it's better to do pos- uh, you know it's possible to do better, then that's when you can pull out fine-tuning, if you have the data, if you have everything set up.

**[1:02:46](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3766s)** Um, it is a big upfront cost, right? But if you, if you are in a space like, uh, you know, legal or like, uh, in like, um, hard sciences, like it can really be worth it to do something like reinforcement fine-tuning because the results you get are like impossible to achieve otherwise.

**[1:03:06](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3786s)** I have a question.

**[1:03:06](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3786s)** Mm-hmm.

**[1:03:08](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3788s)** Uh, what's happening on the OpenAI platform side when we do fine-tuning? So is it generating like a new set of weights, and then when you actually go to run inference, does it load those weights into memory and run on that?

**[1:03:20](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3800s)** Or like how does that work?

**[1:03:23](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3803s)** Yeah. So it is generating new weights. It's generating this LoRA component, right? So it's generating like this little piece that we use with the models. Um, the rest of the weights are the same in the model.

**[1:03:32](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3812s)** And so what it does when you use your inference is it loads in that part of the weights and then uses those. Yeah.

**[1:03:40](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3820s)** I had a question on DPO.

**[1:03:42](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3822s)** Mm-hmm.

**[1:03:42](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3822s)** Um, how bad should your bad examples be? [laughs] Like with a joke, should it be just barely bad, like it's non-obvious, and so you're squeezing out nuance, or should it just be like really bad?

**[1:03:53](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3833s)** I, I think you sort of answered your own question, right? If you make it too bad, then you are learning, um, how to go from like really bad to like good, which might not be what you wanna teach the model.

**[1:04:05](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3845s)** You might wanna teach the model how to go from like mediocre to really good.

**[1:04:09](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3849s)** Mm-hmm.

**[1:04:09](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3849s)** Right? And so yeah, like you wanna sort of mimic what you would expect to see. Um,

**[1:04:15](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3855s)** or, or you wanna think like what is that, um,

**[1:04:18](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3858s)** delta. I, I think... I haven't actually heard of too many other people doing like synthetic DPO with generated bad examples. Um,

**[1:04:28](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3868s)** most often it's just used for A/B tests, because the, the signal from an A/B test is real and pure, right? The signal from synthetic DPO is as good as your imagination, maybe, and like your intuition.

**[1:04:43](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3883s)** So I... Yeah. Like the best would be to like actually have people sit in front... I was thinking about doing this, like sending, sending everyone like a little website and having you label a bunch of examples.

**[1:04:53](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3893s)** But then I realized even if we did that, I wouldn't be able to train it live. Um, but that would be, that would be like good real signal, right?

**[1:05:00](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3900s)** Perfect signal for DPO. Uh, yes. You're gonna have to yell.

**[1:05:07](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3907s)** So I'm kind of curious about why RFT doesn't show up for non-reasoning models. Like say I wanted to give a model that only produced output with precisely 30% emojis.

**[1:05:19](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3919s)** I don't think I can do that with DPO, could I?

**[1:05:22](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3922s)** Uh, the question is why RFT doesn't work with non-reasoning models. What was the bit about emojis? I missed that.

**[1:05:28](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3928s)** Sorry. Um, if I wanted to get a non-reasoning model to-

**[1:05:34](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3934s)** Okay. Let me get you a closer

**[1:05:35](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3935s)** ... only output with 30% emojis exactly, I don't think I could do that with DPO, could I?

**[1:05:42](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3942s)** Um, exactly is tough, but I, I would bet that you could get somewhat close. Um, I mean, it depends. Are you trying to do like a v-- If it's a very specific constrained example-

**[1:05:56](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3956s)** The... Sorry. No, the more general one was there was an example for like where reinforcement learning with non-reasoning models might be, might work.

**[1:06:06](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3966s)** Yeah. Um-

**[1:06:07](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3967s)** Or it wouldn't be appropriate.

**[1:06:08](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3968s)** The main reason it doesn't work is because we don't support it.

**[1:06:11](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3971s)** Oh. [laughs]

**[1:06:12](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3972s)** Uh-

**[1:06:14](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3974s)** Can you repeat her question?

**[1:06:15](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3975s)** Yeah. So the question, the question is why doesn't reinforcement fine-tuning work with non-reasoning models? And it's because we don't support it. [laughs] Yes.

**[1:06:23](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3983s)** Stand up if you have a question.

**[1:06:26](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3986s)** Yeah.

**[1:06:26](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3986s)** Yeah, I have a couple of questions. So yeah, yeah. Uh, so does, does custom GPT you have right now, does it use one of those fine-tuning?

**[1:06:34](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3994s)** Custom GPTs?

**[1:06:35](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3995s)** Yeah.

**[1:06:35](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3995s)** No.

**[1:06:36](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3996s)** No.

**[1:06:36](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3996s)** It's just a prompt.

**[1:06:37](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=3997s)** Okay. And second question is that, uh, for us certain applications, it's also important to have good thinking, CoT, you know?

**[1:06:46](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4006s)** Yeah.

**[1:06:46](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4006s)** But it looks like there is no reward for or penalty or anything for that. Like if, uh-

**[1:06:52](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4012s)** Um, yeah, I mean, we released a paper recently that talked about how you should avoid, um, directly evalu- like directly, uh, rewarding or penalizing certain behaviors in your chain of thought.

**[1:07:02](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4022s)** Because if you don't touch the chain of thought portion and only, um, put pressure on the results, um, essentially You get faithful chains of thoughts. You, you, you can actually see, um, you hopefully close to what the model is like actually thinking through.

**[1:07:20](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4040s)** Um, and so if it's doing something you might not want, it'll be clear. Um, but if you like, for example, reward, like investigate the chain of thought and like penalize it if it starts thinking about bad things, um, turns out, uh, you do reduce the ratio-- like the, the percentage of bad things by a little bit, but

**[1:07:38](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4058s)** you reduce the cases where you can catch them by looking at the chain of thought to like zero. And so it's like not a good idea to do it.

**[1:07:45](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4065s)** There's a, there's a paper on this you should, you should look it up, we released.

**[1:07:48](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4068s)** So o-o-other question is, uh, you know, like if you have a really good training data, right? Uh, then you can just distill the any small models or even open source ones, right?

**[1:07:59](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4079s)** I believe. So how... So like supervised training, and you also showed DPO.

**[1:08:05](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4085s)** Mm-hmm.

**[1:08:05](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4085s)** If you have a really good quality data and where things are deterministic, especially the questions, then I believe there is no point in going to bigger models like OpenAI, right?

**[1:08:17](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4097s)** Any open source models would do it. What, what, what do you think about that, you know?

**[1:08:20](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4100s)** Well, you know, if it's, if it's doing what you want, that's awesome. Like, yeah. Like j- go with every-- go with whatever is gonna get you the performance that you're looking for.

**[1:08:30](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4110s)** I think just in practice, you know, the... I think the real consideration is like, do you wanna fine-tune an open source model and deal with like, um... Like if you have the data for it, that's amazing.

**[1:08:43](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4123s)** If an open source model does what you want, use that. But if you like, if you have the choice between like fine-tuning an open source model, um, which involves all the like pitfalls that I just talked about, versus just like asking 4o, like with no fine-tuning, it's like

**[1:09:00](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4140s)** o-one of the is gonna let you move faster. You can always start with a bigger model and then like tune a smaller one, right? So I'd say always start with, always start with the biggest, most expensive thing that'll make your thing work, and then work on getting more efficient.

**[1:09:15](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4155s)** Yeah.

**[1:09:16](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4156s)** Over here.

**[1:09:17](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4157s)** Yeah. Given, uh, the knowledge that you shared with us, uh, today, can you give us a little bit of insight why o3 scores higher but, uh, hallucinates more than o1?

**[1:09:30](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4170s)** In general? Like why o3 hallucinates more than o1?

**[1:09:34](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4174s)** Yeah.

**[1:09:34](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4174s)** No.

**[1:09:34](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4174s)** You have that on the, in the system card, right?

**[1:09:37](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4177s)** Yeah, yeah, yeah. I mean, I don't have a, like a reason that I can give you. I think that's something we're investigating. Obviously, it's something that we wanna avoid, but like, um,

**[1:09:47](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4187s)** yeah. I don't think we have like a super solid un- like understanding we can share about why that happens. Um, and speaking for myself, I don't know. Yeah.

**[1:09:58](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4198s)** I, uh-

**[1:09:58](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4198s)** Yeah.

**[1:09:59](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4199s)** Thanks a lot. Th-this is great. Um, it seems like the hardest thing to do for, uh, reinforcement learning is the reward modeling or like defining the reward functions. Do you have any heuristics or tips or resources on like, uh, the number of reward functions or like the type of problems that it suits or doesn't?

**[1:10:17](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4217s)** I just feel like that there's like not that much to know when I'd like to reach for reward functions now and, you know, how, how I'd find that... It's, it's, it's almost like it's a s- a, a solution in search of a problem, you know?

**[1:10:30](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4230s)** I don't know when I would, when I would do this, you know?

**[1:10:33](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4233s)** When you would, when you would-

**[1:10:34](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4234s)** When I would use reinforcement learning and like kn- like find five perfect reward functions that model some behavior I want, want to capture.

**[1:10:43](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4243s)** Um, yeah. I, I think, I think when... It's not for a beginning of the problem, right? Y- let's say you already have something in place that's already working and like you're wondering if you could do even better.

**[1:10:56](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4256s)** Like the fact that you're asking yourself can you do even better means you already have a way to evaluate it and already have a way to grade it. And so that's the beauty of it, is like by the time that you're asking yourself, like, "Should I use reinforcement fine-tuning?"

**[1:11:11](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4271s)** You should already have all the data ready or almost close to ready, because all you need is like your-- whatever eval setup you have. Because that-

**[1:11:19](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4279s)** Yeah. So I, so I have like a good LLM judge, uh, that I'm using for evals, and then I take that LLM judge and use it as a reward function-

**[1:11:26](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4286s)** You can

**[1:11:27](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4287s)** ... to, to, to fine-tune.

**[1:11:27](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4287s)** You can, yes.

**[1:11:29](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4289s)** Okay. So that's the kind of path. It's like start off, build a good LLM judge that captures the task you wanna do well on, and then-

**[1:11:35](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4295s)** That's-

**[1:11:35](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4295s)** If, i- you know, try milk a model with like R- RL to make it better.

**[1:11:40](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4300s)** Yeah. I mean, that, that's one way for sure. And like, if that is the path that works for you, that's great. I wouldn't say there's one, like necessarily one path.

**[1:11:48](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4308s)** Okay.

**[1:11:48](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4308s)** So actually in the crowd is Teo. Can I-- Can, can you wave? So, um, he wrote a cookbook that I used to base a lot of this examples for.

**[1:11:57](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4317s)** Um, you should check it out. It's, I, I believe... What's it called? Can you yell out the name?

**[1:12:03](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4323s)** Exploring... I think it's Exploring Model Graders for Reinforcement Fine-Tuning.

**[1:12:09](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4329s)** Yeah. Yeah. Incredible cookbook. You should all check it out. It goes into like the nitty-gritty of like how to do each of these different parts. It talks about different graders.

**[1:12:17](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4337s)** It talks about like all the different pieces. So you should really check out, uh, that cookbook and the function calling one if you're curious. I'll see if there's a way for us to send it out.

**[1:12:26](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4346s)** Maybe I can just like pull it up real quick. Um,

**[1:12:34](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4354s)** I think it's this one. Yeah. So you should really check this out. Um, it's long, it's comprehensive, and it's like really good. Um, cool. Any-

**[1:12:43](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4363s)** Yeah. Uh, I had a question. Here.

**[1:12:46](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4366s)** Yeah.

**[1:12:46](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4366s)** Uh, does the fine-tune API support different modalities as well, or it's just text and-

**[1:12:51](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4371s)** Oh, we do have image fine-tuning. [laughs] I forgot. Yes. Wow. Okay. We have image fine-tuning. Uh, and so you can do image input and, um,

**[1:13:04](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4384s)** I believe it's text output. So it's really good for like bounding boxes and all these other parts. Wow. Thank you. It's like you're a plant. Uh-

**[1:13:13](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4393s)** Stand up.

**[1:13:14](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4394s)** Yes.

**[1:13:15](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4395s)** Um, so how do you, um, teach model, uh, new knowledge or domain knowledge? So, and then how do you use that work with, uh, reasoning? And, and one example is, like, if I have my personal experience, personal preference, should I do fine-tuning or should I kind of put it in context?

**[1:13:33](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4413s)** Um, I would say always try starting by putting things in context. Um, yeah, fine-tuning you wanna, like, leave for, like, a later stage thing. You already, you already have some data to, like, show one way or another.

**[1:13:46](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4426s)** Um, in order to, like, give models new knowledge, you know, you have, like, all, like, different ways you can do RAG and search. Um,

**[1:13:55](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4435s)** technically, when you fine-tune, you can put in small amounts of new information into the models. But in general, you should treat it as more of a methodology, right? Um, like, if you consider an algorithm data, like, in that it requires bits to describe the procedure, you're sort of teaching that.

**[1:14:15](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4455s)** But you, you can't really give it, like, um, too, too much data. However, you... I-it can, it can learn a bit, right? Like, SFT starts to memorize certain things that you give it.

**[1:14:27](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4467s)** Um, I just wouldn't say it's, like, the best way to give, like, correct information or, like, correct, like, referenced information. I'd say maybe it's good to, like... I would focus it more on formatting.

**[1:14:41](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4481s)** You can use it. Right, like, think, like, two years ago at this point, um, when we released, um, fine-tuning for GPT-3.5, one of the interesting things you can do is, um,

**[1:14:55](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4495s)** if you do retrieval, you can teach a model, like, with, um, like, embedding search, and you need to, like, embed the query. First, sometimes you wanna k- like, transform the user's query into something that looks more like your search results.

**[1:15:10](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4510s)** Um, I think it's, like, hypothetical document embeddings.

**[1:15:13](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4513s)** Mm-hmm.

**[1:15:14](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4514s)** Um, you can fine-tune a model to, like, do, like, essentially hallucinate that better, right? Like, if you train it on, like, the actual outputs, uh, uh, like, in your actual, like, knowledge base, then it's more likely to out- output something that is in distribution, um, for your knowledge base, and so you'll get, like, more direct mappings, if

**[1:15:33](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4533s)** that makes sense. So, but, but it's like you're not really teaching it too much new information. It's just helping you find... It's giving you a better intuition to find it.

**[1:15:39](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4539s)** Yeah. So, like, for, for a reasoning model, sometimes if I want to reference to custom definition or custom, custom knowledge in certain domain, is it good to kind of combine with RAG and then generate that kind of training data, train with RL or, or just, like...

**[1:15:55](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4555s)** I guess that's in general how to solve that problem.

**[1:15:57](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4557s)** Um, for that case, uh, I would just let the model... Like, give the model some search functions.

**[1:16:04](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4564s)** Oh.

**[1:16:05](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4565s)** Like, let the model do search. Um, if you have explicit search steps that you do beforehand, um, then you can maybe fine-tune, like, specific parts. But we-- Like, because search is, like, inherently a two-step process, it's like searching and then interpreting, you can't do that with reinforcement fine-tuning right now.

**[1:16:23](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4583s)** Mm-hmm. I see, I see. Thank you.

**[1:16:26](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4586s)** Yeah.

**[1:16:26](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4586s)** Uh, so for your ques- for your thing about the email classifier-

**[1:16:30](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4590s)** Mm-hmm

**[1:16:30](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4590s)** ... did you do the reinforcement learning just to kinda show us, like, a bad example, or?

**[1:16:33](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4593s)** No, no, no, I really hoped it worked.

**[1:16:35](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4595s)** Oh, okay. Uh-

**[1:16:36](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4596s)** That was me learning.

**[1:16:36](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4596s)** Well, it's so ambiguous, right? And then you were like: "Well, don't be ambiguous with it." And I'm like, "Okay." Uh, okay.

**[1:16:40](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4600s)** Yeah, yeah, no, thanks for calling me out publicly in a talk. But keep going. [laughs]

**[1:16:44](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4604s)** Well, I'm not trying to do that, but, um-

**[1:16:45](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4605s)** I'm joking, I'm joking

**[1:16:46](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4606s)** ... for the supervised fine-tuning, that would have been the... What, what was the correct answer there, then? Like, supervised fine-tuning given your dataset?

**[1:16:53](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4613s)** Um, so what I, what I wanted to try and, like, maybe if we have enough time, I'll, like, do a little bit of this, was, like, there are a lot of nuances around the email that I ha-- like, my preferences that are extremely low signal.

**[1:17:09](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4629s)** Like, I might see it once. Like, I might get two very similar emails from two very similar, like, uh, people, uh, or, like, like, sources, and one I decide to, like, glance and one I decide to, like, ignore.

**[1:17:24](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4644s)** How is it gonna learn that, right? Um, like, what I was imagining is, like, if you find cases that are similar, and you could do that with embeddings, um, but that have different results, you might be able to give them to, like, a reasoning model and be like, you know, figure out what's different here, and then make

**[1:17:41](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4661s)** a note of it. And then you can compile this set of, like, principles, essentially, that hopefully guide what it does. And so this is, like, what I would consider almost like prompt tuning, where you, like, are finding the right context to provide the model based on a lot of examples.

**[1:17:59](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4679s)** Uh, w-we can try in a little bit.

**[1:18:01](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4681s)** That would be cool to see. Uh, like, I feel like embedding-

**[1:18:04](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4684s)** Here

**[1:18:04](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4684s)** ... fine-tuning the embedding model itself, though, would almost be critical then to get... Right? For an individual, for an individualized, like-

**[1:18:12](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4692s)** Why? What-- How so? Why?

**[1:18:14](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4694s)** Because embeddings naturally don't understand the nuance of, like, how you-

**[1:18:17](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4697s)** Oh, no, no. I'm not saying using embeddings to find ca-- to, like, find the nuance. I'm saying using embeddings to find similar ones.

**[1:18:23](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4703s)** Right, but how would it know what's similar based on your preferences?

**[1:18:26](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4706s)** Not based on my pre- preference. Based on, like,

**[1:18:29](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4709s)** whatever embedding similar... Like, does it... Like, finding similar in the naive sense and then showing the model sim-- like naive similar cases that are actually different and being like: "Look, these are...

**[1:18:43](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4723s)** The embedding model thought these were similar, but they're actually profoundly different for some nuanced reason. Figure out what that is." Does that make sense?

**[1:18:52](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4732s)** That makes sense. Yeah.

**[1:18:53](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4733s)** Yeah. Um, yeah. I feel like people kinda wanna see me try this. [laughs] Okay, so I did start trying this. [laughs]

**[1:19:07](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4747s)** Um, I'm also gonna try not to flash too much of the data because this is my actual emails. Um, okay, so I have the email dataset.

**[1:19:17](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4757s)** I'm loading it. I have this, like, eval function. I have my instructions, and then I just made a little, like, helper that

**[1:19:27](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4767s)** essentially, I just did a little, like, fancy evaluation loop where you can define

**[1:19:34](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4774s)** an evaluator, and you can... Where's my code? Oh,

**[1:19:41](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4781s)** yeah. I'm sorry. The eval_model takes in a run function that just returns a result. This is where I'm gonna pass the model. There, it, uh, takes in an evaluate function and then a dataset and workers.

**[1:19:51](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4791s)** This is just like a generic version of the other function I implemented. Um, cool, and let's see how it's doing. So,

**[1:20:00](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4800s)** you know, I have this prompt. Tried out all the models, and what am I getting right now? 4o mini, it's fifty-eight percent, fifty-one percent worse, fifty-six, fifty-seven. So this kinda goes to show [chuckles]

**[1:20:14](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4814s)** there's no signal to learn right now, right? Like, uh, it's kinda random. Or like there's, there's no-- the very little signal there. So

**[1:20:23](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4823s)** let's think about this. How would you do this sort of prompt tuning? Um,

**[1:20:29](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4829s)** maybe even without the embedding models. We can, like, do these-- Oh, I think I started writing an algorithm somewhere. Where is it?

**[1:20:39](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4839s)** Ha. There we go. Look at that. Um, so this was sort of the idea that I had for fine-tuning, for prompt tuning, was, like,

**[1:20:48](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4848s)** run a forward pass, um, then sample from that training subset. Or, or sorry, split up into mini batches. Run a forward pass, um...

**[1:21:02](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4862s)** Sorry. Split into mini batches, each of which has a training subset and a test subset. Run a forward pass on the training subset, and then reason over it to see how it could have done better,

**[1:21:16](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4876s)** um, and then take that, put it back in the prompt, and then use that, run it forward again on the test subset, and then update the prompt and keep going.

**[1:21:25](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4885s)** Does this make sense? I don't know. I'm kinda, like, coming up with this on the spot, so we can see how it goes. Maybe before I jump into this, I wanna make sure there's no more questions if I, like, lose myself here.

**[1:21:37](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4897s)** No? Okay. People wanna see me. [laughs] Okay. So,

**[1:21:44](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4904s)** you know, what are we gonna do? Uh,

**[1:21:49](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4909s)** let's do training loop. And yeah, f- Should we just do this? Let's, let's do one run, right? So, like, we,

**[1:22:03](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4923s)** we have some, like, mini batch. Um, and then we have training

**[1:22:19](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4939s)** and te-- like, train test. Yeah. Now, if we have that,

**[1:22:31](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4951s)** then I want to run a forward pass. So for...

**[1:22:40](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4960s)** Is it just evaluate? I'll do this in a lazy way right now. So, you know, so sample in train. Let's do results.

**[1:23:01](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4981s)** Okay. So-

**[1:23:06](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4986s)** With the train test split, no?

**[1:23:08](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4988s)** Hmm?

**[1:23:09](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4989s)** How did you write the model?

**[1:23:10](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4990s)** Sorry, the model was so fast. Cursor is amazing. Uh, okay. So,

**[1:23:19](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=4999s)** yeah, let's pretend that's correct. Okay, so we get train, we get test, we sample train. Um,

**[1:23:29](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5009s)** we should, yeah, we should also have some labels.

**[1:23:34](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5014s)** Here, shall we print what one of these... So we have-- Let's, let's go, let's do this, like, more accurately. So the samples have an action, and they have a text.

**[1:23:45](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5025s)** So for each sample, we wanna run it on...

**[1:23:58](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5038s)** Does the model take in the whole thing?

**[1:24:01](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5041s)** Yeah, it takes in a sample. Okay. So, so then this should--

**[1:24:07](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5047s)** Let's just, let's start here. Um, you know, process mini batch of, like, I don't know. Let's do twenty. [laughs]

**[1:24:24](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5064s)** Do I wanna print this? Well, let's see if this runs correctly, if this works. Okay. Um, I'll risk one.

**[1:24:35](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5075s)** This is one of the worst ideas I've had. [laughs]

**[1:24:41](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5081s)** Ah. I didn't know you could do top-level await, by the way, in Notebooks. It's really nice. Um,

**[1:24:51](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5091s)** yeah, this should be in parallel. I'll just do ten for now.

**[1:24:56](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5096s)** Did it-- Was it happy? Uh, okay, so it's just the results. So maybe I wanna append,

**[1:25:05](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5105s)** like, sample. And then model output

**[1:25:36](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5136s)** Okay. Wow. Very, uh, topical. And in [laughs] what, what did it say was the output? Was it ignore? [laughs]

**[1:25:44](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5144s)** I don't know, that feels correct. [laughs] Um, okay, so now we have a... Oh, and then what was the

**[1:25:52](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5152s)** actual... Okay, wait, let's print, you know, uh, let's dump it, right? Um.

**[1:26:11](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5171s)** Huh, we have a blank inputs. My package has

**[1:26:17](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5177s)** ignored us. [laughs] Okay. Okay, no, this is good, right? So we have-- Let me just, like, quickly, eh.

**[1:26:24](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5184s)** There's a lot of blank ones. Hmm. Uh.

**[1:26:41](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5201s)** It's... I don't know what it's doing.

**[1:27:10](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5230s)** Whoa, whoa, whoa. Why is it still running?

**[1:27:17](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5237s)** Okay. Hmm?

**[1:27:34](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5254s)** Hmm. Good call. Oh, this is so much more fun with people, like, debugging with me. [laughs] [sighs]

**[1:27:49](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5269s)** Okay. Uh, okay. So how should we do this? Should we like-- I guess we could just give the entire mini batch to a model. That's the easiest thing. And then just be like, you know, what did...

**[1:28:04](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5284s)** Like, think about what you got wrong, and then give me some notes.

**[1:28:09](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5289s)** Uh, so we'll have results, and then we can make a, you know, like...

**[1:28:15](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5295s)** Where is it? You know, um, extract_insights, and then we can do, uh...

**[1:28:32](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5312s)** I'll use o3.

**[1:28:57](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5337s)** Okay. Any prompt engineers wanna shout out some prompts? Let's see. So we have model.

**[1:29:03](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5343s)** We have the results. We'll say like, you know, um,

**[1:29:10](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5350s)** uh, you are provided a set of results, um, from a forward pass to a model.

**[1:29:24](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5364s)** Um, given these results, task is to... Let's see. [laughs]

**[1:29:42](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5382s)** It doesn't need to know the format. Um, it's critical these results follow,

**[1:29:50](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5390s)** um, [laughs] uh, not, not that fast. [laughs] Uh, you know.

**[1:30:05](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5405s)** Um, um- You know there's an app that's really good at making prompts for you, ChatGPT. Yeah. Well- It's insane. Okay, here's the funny part. So there is a,

**[1:30:21](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5421s)** um, uh... It was actually with, uh, with, um... I helped create this, uh, prompt generator.

**[1:30:30](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5430s)** I just don't wanna go that far 'cause then it's more for me to read. [laughs] Okay. Um, gen to,

**[1:30:39](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5439s)** you know, emails outside of this batch of results. Um, deduplicated. In general, the output should be at most

**[1:30:57](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5457s)** one word. Uh, eh. And then what's the last one? It's like...

**[1:31:21](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5481s)** Is this, uh... Oh, uh, you know, do not...

**[1:31:28](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5488s)** I'll do this here Make sure the insights do not

**[1:31:37](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5497s)** overfit to the current batch of results. Uh, should it be a JSON array? I'll keep it as a string for now.

**[1:31:54](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5514s)** Simple string. Okay, so now we have that. Let's see how it does on this.

**[1:32:05](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5525s)** Um, man, this is like... Okay, yada, yada, yada.

**[1:32:16](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5536s)** Code. What did I call it? extract_insights. Maybe I'll give it reasoning. Uh, I'll, I'll do like that, and then results.

**[1:32:44](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5564s)** Huh?

**[1:32:53](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5573s)** Okey-dokey.

**[1:33:13](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5593s)** How do we feel about this prompt? I don't know. I feel like everyone's kinda just watching, thinking this is gonna work. I don't think this is gonna work, but, like, it'll be an interesting experiment.

**[1:33:26](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5606s)** Okay. I'd say this is too long. Process.

**[1:33:46](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5626s)** Um, okay. So let's run this on some other ones,

**[1:34:12](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5652s)** and now let's take this and use this as a negative example. Be like,

**[1:34:20](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5660s)** numbers. And I'm not using the exact same one for anyone who

**[1:34:41](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5681s)** might point that out. Am I? Hmm, maybe I was.

**[1:34:49](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5689s)** Well, it's fine. We'll see. In the meantime... Okay, so let's say let's pretend this is good, right? Let's pretend this is good. Then what do we continue doing in this, in this process mini batch?

**[1:35:01](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5701s)** So we, um, so here we did the forward pass, so we did results. Um, and so now we can say insights is await those. Maybe I'll move that up.

**[1:35:18](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5718s)** What's it say? Eh. We can, we can, we can see. We can work on the prompt later.

**[1:35:29](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5729s)** Um, so I'll take extract_insights, move this up.

**[1:35:43](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5743s)** Now I have it in here. Okay, so now we have insights. So now what do we do? Um, maybe we can do, like, a while True. So,

**[1:35:59](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5759s)** so we get the insights, and then maybe let's... [coughs]

**[1:36:04](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5764s)** Actually, let's measure performance on tests. So we can do, no, eval_model.

**[1:36:17](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5777s)** This is correct, valid sample. Um, validated results.

**[1:36:27](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5787s)** Let's print these. Let's skip this for now.

**[1:36:42](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5802s)** So zero point six. So then I guess the idea is if we keep doing this and putting it back into the prompt,

**[1:36:50](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5810s)** it should get better, maybe. And then I'll try the bigger, with a bigger mini batch.

**[1:36:59](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5819s)** Well, you know what? Let's, let's cheat a little and try with both the tests and the training. So, you know,

**[1:37:08](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5828s)** uh, test results, and then we can see how, how much we're overfitting. Train results.

**[1:37:18](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5838s)** Um, cool. Okay, so we have-- We're printing both. We have our insights and what we wanna do. Maybe just, like, we could just, like,

**[1:37:31](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5851s)** have a little portion that is ready. So model,

**[1:37:38](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5858s)** make model Of... Oh, are we even passing in the prompt?

**[1:37:52](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5872s)** Yeah, 'cause it's default to that. So we could,

**[1:37:59](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5879s)** you know, always make a new model. Instructions equals,

**[1:38:11](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5891s)** you can say equals that. So at each, and then we have a notes that starts out empty.

**[1:38:29](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5909s)** And then we do instructions plus notes. I don't know. [laughs]

**[1:38:53](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5933s)** What do people think? What's gonna happen? Okay.

**[1:39:01](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5941s)** Are you updating the prompt?

**[1:39:04](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5944s)** No. [laughs] Very good call, very good call. So we could just make the notes this.

**[1:39:16](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=5956s)** Um, maybe I should print out what the notes are each time.

**[1:40:02](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6002s)** So while this happens, I think the idea here would be... Oh.

**[1:40:16](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6016s)** That's, that's pretty surprising. We're already doing pretty good. Um,

**[1:40:24](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6024s)** so yeah, I, I guess I have zero confidence this is gonna work, but I think this style of approach can work, right? Where, um, you can take, and you can do this in, in like a tree-like structure as well, where you can take, um, maybe subsections, these mini batches, and then let it reason over the failures, and

**[1:40:43](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6043s)** then maybe produce these insights. Then you have a choice as to how you want to, like, c- um, aggregate those insights. Here, I'm just s- replacing the notes and within each mini batch, and then the plan was to like, um, append all the different notes together from all the different mini batches and put it in the prompt

**[1:41:02](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6062s)** and see if that can, um, perform better. Why is it stopping?

**[1:41:08](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6068s)** You got a return in the loop. [laughs]

**[1:41:13](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6073s)** Thank you. Um, I'll leave this up in case anyone sees any other mistakes. This is good to have there. But yeah, uh, this is like the skeleton of something that could be very interesting, obviously with a better prompt, obviously with better pieces.

**[1:41:30](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6090s)** Um, but yeah, I don't know. Any, any questions, ideas, thoughts? If not, I might just like call it, uh, after we see what the results are.

**[1:41:41](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6101s)** Can you share some examples that work?

**[1:41:45](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6105s)** For this?

**[1:41:47](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6107s)** Yeah, between the tasks.

**[1:41:47](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6107s)** For this? I'm making this up in front of you.

**[1:41:50](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6110s)** Anything, yeah.

**[1:41:51](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6111s)** Any examples that work for anything? [laughs]

**[1:41:54](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6114s)** No, no, no. Any example in your file work for it, you know? Except this.

**[1:42:00](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6120s)** Um, can I show examples that have worked for this technique?

**[1:42:04](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6124s)** You don't have to share this data, but any prompt engineering that you provide, can you share some examples? That would be good to get inside people's minds. Like, I understand, uh, this example, but is there any other example you can share?

**[1:42:20](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6140s)** Well, so y- you're, you're asking... Are the numbers moving? Not significantly. Okay, I'm gonna call it. This, this doesn't work right now, but it's good, it's good enough to like be an example.

**[1:42:30](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6150s)** Um, I think to, to answer your question about, you know, what, what are the good techniques, um, for prompt engineering, like if I can share some, I, I think they've just been changing so much.

**[1:42:38](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6158s)** There's many, many, many like prompt engineering guides and like what you would wanna do is like...

**[1:42:44](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6164s)** I guess you're, you're asking both about prompt engineering, but maybe also something like this. Prompt engineering, there's so many resources. I'd say the biggest one is just be clear and don't have any like contradictions.

**[1:42:55](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6175s)** Um, and then few-shot examples are really, really good.

**[1:42:58](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6178s)** Um, for something like this, I'm like making this up as we go. Uh, I think like, again, I think the shape of this is something that can make sense.

**[1:43:06](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6186s)** Um, I would've been very surprised if I would've gotten any like good results. Maybe I'll say like a few minutes after trying to get this work. But, um, yeah, question back there?

**[1:43:19](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6199s)** Can you explain what the hell you're doing?

**[1:43:21](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6201s)** Yes. So the question is, can I explain what the hell I'm doing here? Um, I think the idea here is to instead of tuning the model itself, um, tuning the, the prompt and specifically tuning a subsection of the prompt that I'm calling notes that essentially, hopefully

**[1:43:46](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6226s)** contains like- jots about the emails that it's seen and anything that they might have found unintuitive about classifying that email. Maybe that's something I should include in the prompt.

**[1:43:59](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6239s)** And so the hope is that as it sees more emails, uh, like with the what it actually classified it as and what it was supposed to classified as, um,

**[1:44:11](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6251s)** b- by using these reasoning models, hopefully extract some like explicit insights of like, oh, you know, like maybe Ilan like, um, wants to like, you know, if, if, if he sees like a package has been delivered, um, I'm ac-- This one's probably glance.

**[1:44:27](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6267s)** This is what I mean, like my data is very noisy. Um, but like he will want to like glance at like, um... Oh, I said ignore. [laughs]

**[1:44:36](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6276s)** Like he-- I might wanna glance at this instead of like archiving, right? And so like, but, but the question is like, but why, right? I didn't say why. I'm just saying what the correct answer is.

**[1:44:47](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6287s)** Um, and this is why I thought RFT might be, might be good, but like this is way too noisy and subjective. But that doesn't mean you can't use reasoning models to still extract interesting insights.

**[1:44:57](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6297s)** So the idea would be like give enough examples of both successes and failures, um, that the model itself has done to a reasoning model and have it come up with like

**[1:45:09](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6309s)** notes or techniques that the model can use to hopefully improve the next time.

**[1:45:15](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6315s)** So in this scenario, could you go a step further and also like use this to identify, um, data points that you might be missing, like what time of day does your hard work happen?

**[1:45:28](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6328s)** Is it helpful to-

**[1:45:29](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6329s)** Yeah. So the question is like, can I use this to identify pieces of information that are missing? And I think yes, absolutely, and I think that's like very important for even our...

**[1:45:38](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6338s)** Like if you w-- if you do wanna fine-tune, but even if you don't, like this, this approach can like tell you a little bit about your data as well.

**[1:45:46](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6346s)** Yeah. So like just... It's like having someone read through it, um, and like write these things. Yeah. Um, if there's more questions, I'm happy to keep answering. Um, otherwise, I'm going to officially call this.

**[1:46:00](https://www.youtube.com/watch?v=JfaLQqfXqPA&t=6360s)** You have now seen two failures today, but that's okay. We learn from those. Um, so thank you. [laughs] [clapping] [outro music]
