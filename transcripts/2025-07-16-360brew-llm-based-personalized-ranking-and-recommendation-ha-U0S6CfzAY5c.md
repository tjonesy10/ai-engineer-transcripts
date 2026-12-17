---
title: "360Brew: LLM-based Personalized Ranking and Recommendation - Hamed and Maziar, LinkedIn AI"
video_id: "U0S6CfzAY5c"
url: "https://www.youtube.com/watch?v=U0S6CfzAY5c"
upload_date: "2025-07-16"
date_precision: "exact"
duration: "22:00"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4291
---

# 360Brew: LLM-based Personalized Ranking and Recommendation - Hamed and Maziar, LinkedIn AI

[Watch on YouTube](https://www.youtube.com/watch?v=U0S6CfzAY5c) · uploaded 2025-07-16 · 22:00 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/U0S6CfzAY5c-360brew-llm-based-personalized-ranking))

## Transcript

**[00:00](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=0s)** [on-hold electronic music]

**[00:14](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=14s)** Hi, everyone. Uh, very excited to be here. And, uh, I'm Hamed, uh, this is Maziar, and, uh, today, uh, uh, we're gonna talk about our journey in leveraging large language models for personalization and ranking, uh, and our path to productionize such a large model for, uh, uh, for LinkedIn use cases.

**[00:35](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=35s)** Oops! Okay. Uh, recommendation ranking and personalization is, uh, deeply integrated our, our daily life. Uh, when you go to a feed to, uh, to read an article, when you're looking for a, for a job, when you are searching for something, when you're buying something online, the, the, uh, the backend, uh, powered by recommendation system tries to find

**[00:56](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=56s)** the, the, the best, uh, content or best entity based on your, uh, your interest and, and relevancy to, to your, uh, to, to you. Uh, however, this, uh, this system usually, um,

**[01:11](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=71s)** um, suffer from some, some challenges, especially they are, they are, they are being, being trained on a specific task. So they are disjoint, uh, optimized. Um, they are usually not leveraging...

**[01:24](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=84s)** For, for leveraging the, the most advanced architecture that are being rolled out one by one, which is very time-consuming and, uh, and unproductive. Um,

**[01:33](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=93s)** so what the question that we are asking is that, what if we have only one model to, to solve all the tasks, uh, at, at, uh, at the same time?

**[01:43](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=103s)** So the mission that we started was to build a large foundation, uh, model based on large language models that understand the, the holist- have a holistic understanding of the user, uh, journey on LinkedIn platform and can solve all the personalization tasks that, that LinkedIn has with just one model.

**[02:02](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=122s)** And in addition to that, we wanted this model to have three, uh, three other main characteristics. One, we want this model to have zero-shot capability so that when you have a new problem or new surface, instead of basically collecting the data, building a new recommendation, uh, ranking, uh, ranking model and, and, and putting into production, which is

**[02:20](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=140s)** a very time-consuming, uh, journey, we can basically leverage this model out of the box to solve your task. You just basically prompt the model and, uh, tell the model that this is the task that I want to solve, this is kind of recommendation, this is the, this is the entity, this is the user, and what do you

**[02:35](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=155s)** think about the relevancy between these two entities?

**[02:39](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=159s)** Uh, the second characteristic that we want to have this model to have is to leverage in-context learning as much as possible, so that for a cold start user's problem, for example, uh, we can leverage this model by just giving a very few examples or, or just by explaining what the user might be interested in, and the model

**[02:55](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=175s)** can solve that problem for the cold start users.

**[02:58](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=178s)** And the last one is following instruction. We want basically give our users and members the ability to, uh, to tell the model what they're interested in. Like, imagine that next time that you go to LinkedIn feed or, uh, uh, you can tell the model that these are the, these are the niche, these are my niche interests, and

**[03:16](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=196s)** these are the, the topics that I'm interested to, to explore. And the model is basically the recommendation system start finding the relevant information for you and recommend it to you.

**[03:27](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=207s)** Now, Maziar will talk about how we build this model, uh, and then I'll talk about how to serve this model.

**[03:32](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=212s)** Okay. So it's on. So let me talk a little bit about the, uh, the brewing part, the building of the model. So in order to make use of the LLMs, which is what I think most of you guys are here for, is that we need to convert all the information we have about the users and the interactions

**[03:50](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=230s)** and everything that they had into prompt. And this is what we call the magical promptification. So we take the, uh, all the information we have about the user history and their profiles and a lot of interactions that they have had, and we turn it into a prompt, something like the one on the right-hand side here.

**[04:05](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=245s)** So there is, as you can see, there is an instruction for the model to follow, for example, what we want the model to do in this case, so that we can actually generalize over the different instructions.

**[04:14](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=254s)** We give some information about the member profile, and we have some, uh, past, for example, interactions that they have had with the data that we have already shown to them.

**[04:22](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=262s)** And then the question comes in: What do you think the user is going to do with this data or this, this new piece of information or this new item that we are showing to you?

**[04:31](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=271s)** So that's basically how we formalize the problem in order to feed it into an LLM. So obviously, I mean, if you take one of the LLMs out of the box and try to solve this problem with, it's gonna work a little bit, but it's not gonna be perfect.

**[04:44](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=284s)** So in order to do that, we have to train the model. So this is actually the pipeline that, uh, we have for developing the model and making it productionized.

**[04:51](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=291s)** So as you can see, the left-hand side, we start with the open source model. Then we do some, uh, magic of upcycling to, uh, to basically so that we can actually control the size of the model and the throughput versus the quality of the model.

**[05:04](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=304s)** And then we have like a few, uh, blocks of training, uh, continuous pretraining, uh, fine-tuning and inf- uh, instruction fine-tuning and also alignment. And at this point, we have this, uh, large model, which is, we call Brew-XL, which you can think of it as a large model with one hundred and fifty billion parameters that does really, really

**[05:22](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=322s)** well. And we are, we have maximized the quality. But obviously, this model is not going to be able to serve online because as you, as you know, the recommendation systems are very, very, uh, QPS-hungry.

**[05:33](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=333s)** So from here, we go all the way down to try to distill the model, so maximize the efficiency, and we're gonna talk a little bit about that. But basically, we go all the way down to, let's say, 3B model, which is actually something that can be productionized.

**[05:45](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=345s)** But as you can see, there are so many s- uh, different boxes here. And in order to make sure that the, the, the development cycle is actually smooth, we had to do a lot of automation.

**[05:54](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=354s)** So one of the key lessons from here is that you build a lot of automation into this, uh, into these pipelines in order to make, uh, ma-make the fact that making these models is actually very complicated into much easier and more manageable, uh, situation.

**[06:09](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=369s)** Uh, one big question that might actually come up here is that why do you actually need the XL model? And in fact, we did a lot of experimentation to see if we can actually get away from, uh, with not having the XL model.

**[06:19](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=379s)** Unfortunately, that's not actually the case. You have to first go big and then go small. If you do, uh, try to train the model from scratch with a small model, it doesn't actually work that well.

**[06:28](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=388s)** So in this case, we did this, and we show that the distillation is actually something that is very important for, for the smaller models. But now let me tell you a little bit about the levers that you can use in order to improve these models over time.

**[06:40](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=400s)** This is actually something that's very important. I mean, if you look at all the literature, there is a lot about scaling laws, how these models actually scale with data, with compute, and, uh, with this and that.

**[06:50](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=410s)** So in this case, we have three different levers, and I'm gonna talk about. The first one is obviously the data scaling. So what if we have actually more and more data?

**[06:57](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=417s)** This is something that we... it comes up a lot in the, uh, in the recommendation systems. We actually have a lot of data. Depending on how much you actually log about the user behavior, you might have a lot of data that, uh, goes back to six months, one year, or whatever.

**[07:11](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=431s)** And in this graph, as, as, as you see, as we increase the amount of data, the performance of the model actually improves. And, uh, uh, we hope that we can actually improve the model even further with having more and more data feed, feed into it.

**[07:25](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=445s)** Um, the... another lever that you can actually pull in order to improve the quality of the model, especially the XL model, is, uh, to increase the size of the model.

**[07:33](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=453s)** And in this experiment, we actually did this experiment o-over Mixtral, uh, architecture. You can see if you go from seven B to 8x22B, the performance of the model actually increases and improves.

**[07:45](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=465s)** And finally, this is another thing that is kinda like, I think one of the take, take-home message from here would be that the context length actually matters a lot for these kinds of applications with the recommendation systems.

**[07:56](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=476s)** And the context length actually defines how much history from the user you can actually give to the model. So in this experiment, we actually show that if you increase the context length by, uh, feeding more history from the user to the model, you can actually improve the, uh, the performance of the model by feeding more and more

**[08:13](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=493s)** data to the model. As you can see, towards the end of this graph, the performance actually drops. Uh, we don't believe that this is because of the fact that the context is actually less informative.

**[08:23](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=503s)** The problem is that the models, I mean, at least the model that we were using in this experiment, doesn't generalize that well to the longer context. Actually, they are...

**[08:30](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=510s)** I mean, if you look at most of the literature, they tell that the, the, the performance of the model actually drops if you go beyond some context. So

**[08:39](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=519s)** I, uh, actually, I, I have to give it back to you.

**[08:41](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=521s)** Okay.

**[08:42](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=522s)** Okay. Uh, let's, uh, talk a little bit about the, uh, the results and see if we can actually, uh, deliver on some of the promises that I, that we had.

**[08:52](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=532s)** So one of the things that we promised was that we can actually improve the performance of the model or performance of the behav- the behavior of the system on cold start users.

**[09:01](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=541s)** In this case, we actually show the gap between our model and the production models, uh, uh, on the users that have few, uh, interactions, like for example, less than five interactions, less than hundred interactions, and, uh, so on.

**[09:16](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=556s)** And y- as you can see, the gap between the, uh, the, the 360Brew model and the production model actually grows, uh, as the number of interactions decreases. So this actually shows you that having the world knowledge, uh, that the model, uh, inserts into these, these systems actually improves the q- the quality, uh, of its, uh, predictions.

**[09:37](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=577s)** Finally, uh, uh, we, we were, uh, promising to give you some generalization to the new domains, meaning that the problems that model has never seen inside its training. And in this graph, as I show, these are four different tasks, and these tasks are completely out of domain, not...

**[09:56](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=596s)** no information about that surface the model has seen during the training. But as you can see, it can actually, uh, be on par or even beat, uh, some of the, um, the, the production models.

**[10:08](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=608s)** And just to say, these production models are specific for that specific task, so they have been trained on that task. So this is not actually a, the, the small feat, so it's actually something that's significant.

**[10:19](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=619s)** So as you can see, this gives the, uh, the people who are developing these, uh, uh, develop-developing these platforms to roll out, uh, features and roll out surfaces much more quickly because they can actually use these models to do, uh, to do, uh, recommendation for them.

**[10:35](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=635s)** And now I give it back to Hamed to talk about serving.

**[10:38](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=638s)** So let me walk you through that how can we production such a large model in an environment that requires a very high QPS and low latency. Many recommendation systems have tens of thousands of the, of the QPS, and they also require more...

**[10:53](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=653s)** less than a second, like a five hundred, four, four hundred millisecond latency, uh, at, at, at best. Um,

**[11:00](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=660s)** there are, there are three levers that we can, we can pull in, in order to make the model more efficient and improve the throughput and, and reduce the latency for these models: uh, sparsification, uh, going to the smaller model, and quantization.

**[11:17](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=677s)** Uh, as, uh, as, as Maziar, uh, uh, explained before, uh, smaller models definitely have a better throughput, but our recipe is that we need to go big and then go small.

**[11:28](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=688s)** If you go with a smaller model initially, it doesn't have enough capacity, it doesn't have enough reasoning power to, to, to solve the, the complicated task that we have.

**[11:37](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=697s)** So we go with a larger model, and then we start this, uh, two hundred and fifty billion parameter model, and then we start distilling it to the smaller model.

**[11:45](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=705s)** And one of the recipe here is that we need to do the distillation step by step, and that means that we go with the, for example, uh, eight B mo- uh, eight B model, then three B model, and then one B model.

**[11:55](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=715s)** So we slowly decrease the size of the model, and we, we, we, we, we distill over and over from the, from the, from the, uh, from the previous model.

**[12:04](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=724s)** Um, and that recipe shows to be much, much, much more effective rather than com- basically directly going from hundred and fifty billion parameter model to one B parameter model

**[12:14](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=734s)** Uh, same thing for pruning. Uh, so p-p-pruning is a matema-optimiza-mathematical optimization problem. You want to re-re-either reduce the, uh, reduce the, your s- your number of heads in the transformers.

**[12:26](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=746s)** You can reduce the number of M-MLPs. Overall, these transformer models tends, uh, uh, proven to be very, very redundant in terms of keeping the information. So we can start pruning and removing some of these layers, uh, or, or reduce basically the precision for, for, uh, for the, for the, for, for each of the activations and parameters.

**[12:46](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=766s)** Uh, however, uh, again, if, if you do the pruning, uh, uh, very aggressively at the beginning, your performance will significantly suffer. So the, the recipe here is also do the gradual pruning.

**[12:57](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=777s)** Uh, we, we do... we, what we, we do is that we start pruning the model, very s-small pruning to the model. We, we, we distill, uh, to the smaller model, and, uh, we do it over and over again.

**[13:08](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=788s)** More, more pruning, more distillation. More pruning, more distillation. And as you can see from this plot, uh, doing the gradual pruning, uh, has, uh, can, can be as effective as basically, um, no, no information loss.

**[13:22](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=802s)** Whereas if you just basically do aggressive pruning at the beginning, you can have up to one percent reduction in the, in the model quality.

**[13:31](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=811s)** Another lever is, is, is quantization, going to lower precision. Uh, we are leveraging FP8, uh, uh, for activations and model parameters. However, uh, doing just FP8, uh, in all the layers, uh, hurts the performance of the model or the quality of the model significantly.

**[13:48](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=828s)** So now basically your, your tool would be to do mixed precision. And one of the important aspect when it comes to ranking recommendations and, and, uh, overall, uh, prediction tasks is you want the model, the, the prediction or the probability output of the model to have a very good precision.

**[14:03](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=843s)** So in, uh, the LM head at the end, end of the language model has to be in FP32. If you do it in FP16, BF16 or FP8, uh, what, what happens is that the numbers collapse, and you don't have a very good calibration on top of that, and you cannot, uh, distinguish between different i-item recommended.

**[14:22](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=862s)** Uh, last part is, uh, is sparsification. We can sparsify basically the, the, the attentions. The most expensive part of the transformers is, uh, is attention scores, and we can leverage sparsification.

**[14:34](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=874s)** Not every item needs to attend to every items. And when you know your task, when you know that this recommendation, these are the items that you want to, uh, in the history, you can sparsify and not have every item attend to each other.

**[14:46](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=886s)** And same, same goes with when you are recommending the items. Instead of recommending one item, you can recommend fifty item, five hundred item at the same time. But you wanna make sure that these items are not attending to each other, so you, you sparsify, uh, the, the attention scores, uh, uh, for the output and for the, for

**[15:02](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=902s)** the query. If you put everything together, uh, we can, we can see that basically this, this... we can, we can have a significant reduction in the latency. What we have done is that in the, in a, in four or five of our release, uh, uh, one release after the other, we were able to reduce the latency by

**[15:23](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=923s)** seven X. And at the same time increasing the throughput, which is basically the number of queries that we can handle by one GPU, uh, by thirty X. So we are improving basically the, the amount of the work, work that a GPU is doing.

**[15:35](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=935s)** At the same time, we are reducing the latency that each query is seeing.

**[15:43](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=943s)** Uh, these are some of basically technical report and, and, and, um, uh, papers that we published, uh, during our journey to share with the community basically our, our, our lesson learned.

**[15:54](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=954s)** Um, and that's the end of our talk. So we have some time also to answer some questions.

**[16:03](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=963s)** Thank you.

**[16:03](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=963s)** Thank you. [audience applauding]

**[16:07](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=967s)** Please come to the microphones, um, if you wanna ask a question. Yeah.

**[16:11](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=971s)** Yeah. Uh, thank you. Great talk. One question. How did you measure that it doesn't lose generalization power? Obviously, you've done a lot of fine-tuning, uh, and you, you mentioned it works for four or five tasks, uh, instead of task-specific models.

**[16:22](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=982s)** How do you know it's gonna work for the next five tasks?

**[16:24](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=984s)** That's a good question. So we have a lot of... I mean, the answer overall is having a very comprehensive benchmarking set. We have something around like, uh, fifty to sixty benchmarking.

**[16:34](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=994s)** Some of them are internal, some of them are external. For example, we leverage IFEval to make sure that the model still follows a very good instruction. Um, and, uh, as Maziar mentioned, some of the tasks are not never been part of our training data, and that's how we are j- measuring basically the generalization to the new, new

**[16:50](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1010s)** domain within LinkedIn use cases, for example. Yeah.

**[16:54](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1014s)** Hi. Thank, thanks for the talk. Um, I'm wondering what a small, uh, listing website, uh, can use out of the box. Um, have you heard of NLWeb, which was launched recently by Microsoft?

**[17:06](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1026s)** Uh, if yes, what are your views on that as a recommendation system?

**[17:10](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1030s)** NLWeb? What?

**[17:11](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1031s)** NLWeb.

**[17:11](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1031s)** No, I haven't actually heard of it.

**[17:12](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1032s)** No. Okay. Okay, cool.

**[17:13](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1033s)** Sorry about that.

**[17:14](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1034s)** Anything you... for smaller ones, listing, let's say real estate listing website has like thousands of, uh, real estate listings. What are the out-of-the-box recommendation models that, uh, people can start using?

**[17:27](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1047s)** Uh, I mean, that's the... [chuckles] I, uh, I wish that, that such a model would exist. I, I don't really... I mean, that's why I think we started this work.

**[17:35](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1055s)** We try... we are trying to see if we can actually make it a foundation model so that you can actually solve those kinds of problems. I think there is a lot of potential for, for this to be able to serve a lot of the use cases that are beyond the bigger companies.

**[17:47](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1067s)** But definitely I don't know any of-

**[17:48](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1068s)** I think, uh, you should check out NLWeb one.

**[17:51](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1071s)** Okay. I'll look at that.

**[17:52](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1072s)** Yeah. Yeah. Thanks.

**[17:55](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1075s)** Okay.

**[17:55](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1075s)** Uh, thank you for the great talk. Um, uh, on the slide where you mentioned you have a multi, uh, item scoring-

**[18:02](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1082s)** Uh-huh

**[18:02](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1082s)** ... uh, I'm curious, like, uh, what does that, uh, effectively mean? Does it mean that you need to do multi-step decoding, or it's just a one-step or just processing the logits for multiple items?

**[18:13](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1093s)** What does it ensure?

**[18:14](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1094s)** It's not multi-step. We don't wanna basically... We didn't want to go to the, uh, for example, complication of speculative decoding or-

**[18:21](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1101s)** Mm-hmm

**[18:21](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1101s)** ... basically the decoding aspect. We wanted to have everything at the prefill. So what we did was that basically all the items are being sequenced or, or they're recommended items or potential candidates are sequenced together.

**[18:32](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1112s)** Mm-hmm.

**[18:32](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1112s)** But we also wanted to avoid them to attend to each other.

**[18:36](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1116s)** Mm.

**[18:37](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1117s)** So we leverage basically what we call it like a, a f- for the attention mask. Uh, and we, we develop a, a special kernel and actually in the SGLang, uh, and vLLM too, to be able to do that.

**[18:48](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1128s)** And now when you have, uh, up to five hundred, uh, items in, in your query segment-

**[18:53](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1133s)** Mm-hmm

**[18:53](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1133s)** ... uh, those items don't attend to each other. They only attend to the historical user and, and, and user profile information.

**[19:00](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1140s)** Okay. Thank you.

**[19:03](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1143s)** Hey, great talk. Uh, so a user history means many things, right? So like there is all of the jobs that they've applied to or, and the job postings. There are so many entities and so on.

**[19:13](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1153s)** Uh, the, the context of the model can get quite large. Uh, how did you manage that? Did you compress it or, uh, were there parts that you focused on?

**[19:22](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1162s)** Yeah. So we, we actually, uh, experimented a lot of things. Uh, we experimented with, with RAG system, so that basically when we have a query, we try to figure out what are the most closest items in the your history to bring it up.

**[19:34](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1174s)** Uh, we also, uh, experimented with chronological orders-

**[19:37](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1177s)** Mm-hmm

**[19:38](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1178s)** ... and some sort of weight decay on the chronological orders.

**[19:41](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1181s)** Mm-hmm.

**[19:41](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1181s)** It turns out that for majority of application that we have, actually chronological order-

**[19:45](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1185s)** Mm-hmm

**[19:45](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1185s)** ... is good enough, and that kind of makes sense because recommendation systems are very biased to the freshness.

**[19:50](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1190s)** Yeah.

**[19:51](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1191s)** So the, the more recent user activity helps.

**[19:54](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1194s)** Mm-hmm.

**[19:54](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1194s)** One of the biggest challenge is actually the... This is more, now become more like a traditional ML problem. How do you balance the distribution of your positive and negative within the context?

**[20:04](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1204s)** Mm-hmm.

**[20:04](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1204s)** And I think that's become something that more like a ML engineering e-effort to figure out, "Okay, do I want more positive, more negative? Like, how much, how much information I need to put in the context?"

**[20:14](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1214s)** Got it.

**[20:15](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1215s)** Yeah.

**[20:15](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1215s)** So j-just one-

**[20:16](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1216s)** I can add one more thing to this.

**[20:18](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1218s)** Sure.

**[20:18](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1218s)** This, there's also another complication. When you go to the serving of these models, you don't want to break the KV caching or something that you're using in the serving.

**[20:25](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1225s)** So it's going to be a little bit more complicated, more cumbersome to do something that's, uh, smarter than just putting the chronological order. So that's something that needs to be designed.

**[20:33](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1233s)** So it's not something that's very obvious.

**[20:35](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1235s)** Absolutely. Uh, one more question. Uh, you guys did so many experiments, tried out so many things. Uh, how's your entire system set up? Because I'm assuming that you, you say quantization, but you must have tried different forms of quantization and whatnot.

**[20:47](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1247s)** H-How do you set up the system in such a way that you can try out multiple experiments and see what works best? Can you talk a bit about that?

**[20:55](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1255s)** Uh, yes. So Maziar touched a bit on that one. I think the, the, the, the one thing that we, we, we hold a very high bar for the one was automation.

**[21:02](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1262s)** Mm-hmm.

**[21:02](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1262s)** So our system is very automated, uh, to the extent that when you are running experimentation, actually the result of the experiment is, is being pushed automatically into the Excel sheet.

**[21:12](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1272s)** And now when you have a such automated system, now basically the developers are very efficient in terms of like, "I just want to figure out different quantization." So you just change the quantization parameters, and everything else just by clicking a button happens end to end.

**[21:24](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1284s)** Uh, so I think, uh, automation is the key if you want to basically really, uh, optimize for these models.

**[21:30](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1290s)** S-So did you build all of that automation in-house, or did you-

**[21:33](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1293s)** Yes, most of them. Well, we leveraged, for example, Lightning, vLLM, SGLang.

**[21:37](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1297s)** Mm-hmm.

**[21:37](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1297s)** Uh, we leveraged basically a lot of open source tools, but we make sure that they are, they are integrated very well with each other and, uh, and optimize basically the entire flow.

**[21:47](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1307s)** Cool. Thank you.

**[21:48](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1308s)** Thank you for, uh, thank you again, Hamed, Maziar. [clapping]

**[21:52](https://www.youtube.com/watch?v=U0S6CfzAY5c&t=1312s)** Thank you. [upbeat music]
