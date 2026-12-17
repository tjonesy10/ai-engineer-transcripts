---
title: "Netflix's Big Bet: One model to rule recommendations: Yesu Feng, Netflix"
video_id: "AbZ4IYGbfpQ"
url: "https://www.youtube.com/watch?v=AbZ4IYGbfpQ"
upload_date: "2025-07-16"
date_precision: "exact"
duration: "22:28"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3529
---

# Netflix's Big Bet: One model to rule recommendations: Yesu Feng, Netflix

[Watch on YouTube](https://www.youtube.com/watch?v=AbZ4IYGbfpQ) · uploaded 2025-07-16 · 22:28 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/AbZ4IYGbfpQ-one-model-rule-recommendations-netflixs-big-bet))

## Transcript

**[00:00](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=0s)** [on-hold music] Uh, good afternoon.

**[00:16](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=16s)** Uh, thank you, uh, Eugene, for the, uh, introduction. Uh, so today, uh, I'm going to share our big bet at Netflix, uh, on personalization, namely to use one foundation model to cover all the recommendation use cases.

**[00:32](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=32s)** Uh, at Netflix, we have diverse recommendation needs. Uh, this is an example homepage of, uh, one of profile on Netflix.

**[00:42](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=42s)** Uh, it's a 2D layout, rows and items. Diversity comes at, uh, at least the three levels. Uh, there is first level about row. We have diverse rows. We have genres, for example, rows on comedies, rows on action movies.

**[00:57](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=57s)** We have rows about, uh, new trending, uh, just the release titles. We also have rows about, for example, titles only available on Netflix. Um, so that's the first dimension.

**[01:09](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=69s)** Second dimension is, of course, the, the items or entities. Uh, in addition to traditionally movie and TV shows, now we have games, we have live streaming, and, uh, we are going to add more.

**[01:21](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=81s)** So our content space is ex-expanding to, uh, very heterogeneous content types.

**[01:29](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=89s)** The third level is page, right? So we have homepage, we have search page, we have a kids homepage, which is tailored very differently toward kids' interest. Uh, mobile feed is a linear page.

**[01:43](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=103s)** It's not a 2D layout, uh, so on and so forth. So page-- different pages are also very diverse. Uh, what happened traditionally was that these lead to naturally, um, many specialized models that got developed over the years.

**[02:00](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=120s)** Uh, some models rank videos, some rank rows, some focus on, for example, shows user have not watched yet. Some, uh, focus on shows what a user are already engaging.

**[02:13](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=133s)** Uh, and many of those models are-- were built independently over the years. They may have different objectives, uh, but have a lot of overlaps as well.

**[02:24](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=144s)** Uh, so naturally, this lead to duplications. Uh, uh, duplications in our label engineering as well as feature engineering. Take the, uh, feature engineering as example. Uh, we have this very commonly used factual data about user interaction history.

**[02:41](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=161s)** Uh, the, the factual data is the same, but over the years, many features are developed, uh, derived out of the same facts data like counts of different actions, counts of actions within various time window or other kind of, uh, slice and dice dimensions, similarity between the user's history titles against the target titles.

**[03:02](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=182s)** Unique-- Lastly, like, uh, just a sequence of, uh, unique show IDs, uh, to be used as a sequence feature into the model. So this list can go on and on.

**[03:13](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=193s)** And a lot of those features, uh, because they are developed independently into each model, they have slight variations, but become very-- but largely, uh, very similar, so become very hard to, uh, maintain.

**[03:27](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=207s)** So the challenging, uh, the challenge, uh, back then was, uh, is this scalable? Uh, obviously not. If we keep expanding our landscape of content type or business use cases, it's not manageable to spin up new models for each i, uh, individual use cases.

**[03:45](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=225s)** Uh, there's not much leverage. Uh, there are some shared components on building the feature label, but still, by and large, each model, uh, basically, uh, spinned up independently. And that also impact our, uh, innovation velocity in, in the terms that you don't reuse as much as you can.

**[04:04](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=244s)** Instead, you just spin up new models, uh, pretty much from scratch. So this was the situation about four years ago, uh, at the beginning or middle of the pandemic.

**[04:16](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=256s)** So the question we asked at that time was, uh, can we centralize the learning of user representation in one place?

**[04:25](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=265s)** So the answer is yes, and we had this key hypothesis that about foundation model based on transformer architecture. Uh, concretely, two hypothesis here. One hypothesis is that through scale up semi-supervised learning, personalization can be improved.

**[04:40](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=280s)** Uh, the scaling law also applies to recommendation system as it applies to LLM. Uh, second is that by integrating the foundation model into all systems, we can create high leverage.

**[04:51](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=291s)** We can simultaneously improve all the downstream canvas-facing, uh, models at the same time. So we'll see in the, uh, following slides how we validate those hypothesis.

**[05:03](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=303s)** Uh, I, I'll break up the, uh, overview into two subsections. First, about data, data and training, and then later, uh, second about application and serving.

**[05:14](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=314s)** So, um, about data and training. So starting from data, a very interesting aspect of building such foundation model, autoregressive transformer, is that there's a lot of analogy, uh, but also differences sometimes, uh, between this and the LLM.

**[05:29](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=329s)** So we can transfer a lot of learnings, inspirations from LLM, uh, uh, development. Uh, if we start from the very bottom layer, which is basically da-data cleaning and tokenization, uh, people work with LLM understand tokenization decisions have profound impact in your model quality.

**[05:49](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=349s)** So, uh, although it's the bottom layer, the decision you made there can percolate through all the downstream layers and manifest as either your model quality problem or model quality plus.

**[06:01](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=361s)** So, uh, this applies to recommendation, uh, foundation model as well. Uh, instead of... Uh, there are some differences very importantly. Instead of language tokens, which is just the one ID, here for, uh, if we want to translate the user interaction his- history or sequence, each of the token is a event, a interaction event from the user, right?

**[06:23](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=383s)** But that event has many facets or many fields, so it's not just the one ID you can represent. There are a lot of rich information about the event. So how you-- All of those fields can play a role in making the decision of tokenization.

**[06:36](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=396s)** Uh, I think that's what we need to consider very carefully. Um, what is the granularity of tokenization, and trade-off that versus the context window, for example. Um, and through many iterations, we reach the right, I think reach the right abstraction and interfaces that we can use to, uh, adjust our tokenization to different use cases.

**[06:57](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=417s)** For example, you can imagine we have a tokeni- one version of tokenization used for pre-training. For fine-tuning against a specific application, we apply slightly different tokenization.

**[07:08](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=428s)** Um, so moving up from the tokenization layer, uh, then becomes the model layers. Uh, at high level, uh, from bottom to top, we go through the, uh,

**[07:23](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=443s)** event representation, uh, embedding layer, transformer layer, and the objective layer.

**[07:29](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=449s)** So event representation, as we just briefly touched upon, uh, many information in the event. But at a high level, you can break it down by when, where, and what.

**[07:40](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=460s)** When that event happened, that's about time encoding. And where it happened, it's about physical location, your locale, country, so on and so forth, but also about device, about the, uh, canvas or whi- which row, which page this action happened.

**[07:55](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=475s)** Uh, and then, uh, what basically is about the target, uh, entity or the title, which title you interacted with, what is the interaction, how long, and, uh, any that kind of information associated with the action.

**[08:09](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=489s)** So, um, that's where the-- we need to decide what information we need to keep, what we should drop, so on and so forth. Uh, moving one layer above, uh, the embedding feature transformation layer, uh, one thing that needs to be pointed out is that for recommendation, we need to combine ID embedding learning with other semantic content information.

**[08:32](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=512s)** Um, if you only have ID embedding learned from scratch in the model, then you have problem with cold start, meaning the titles the model hasn't seen during training, it doesn't know how to deal with it at inference time.

**[08:44](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=524s)** So we need to have, uh, semantic content information to be, uh, uh, comp- complementary to those ID embeddings. Uh, this is not a problem for LLM, but very commonly encountered a cold start problem for rec- rec- recommendation system.

**[08:59](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=539s)** Uh, uh, transformer layer, I think there's no need to talk too much into this in terms of architecture choices, optimization, so on and so forth. The only thing that, uh, I want to point out is that, uh, we are using the hidden state output from this layer as our user representation, which is one of the primary goal

**[09:15](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=555s)** of the foundation model, is to learn a good long-term user representation. Then, uh, we need to put this into context, then co- things to consider are, for example, how stable is our user- user representation, given our user profile, user interaction history keep changing.

**[09:31](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=571s)** How do we guarantee or maintain the stability of that representation? And what kind of aggregation we should use. You can think of broadly aggregate across the time dimension in terms of sequence dimension or aggregate, uh, uh, across the layers.

**[09:47](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=587s)** You have multiple self-attention layer, how do you aggregate that?

**[09:50](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=590s)** Um, and then lastly, do we need to do explicit adaptation of the, uh, representation based on our downstream objective to fine-tune it?

**[10:00](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=600s)** Um, so then we move to last, uh, the very top layer, uh, objective loss function. This is also very interesting in the sense that it's much richer than LLM.

**[10:10](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=610s)** Because you can see first we use, uh, instead of one sequence, but multiple sequence to represent the output, because you can have a sequence of, uh, entity IDs. That's your, like, uh, next token prediction, s- softmax or sampled softmax.

**[10:24](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=624s)** But then we have ma- many other facets or field of each event that can be also used as a target, right? So it could be for things like, uh, action type, it could be some aspect of the entity's metadata like entity type, URL, language, so on and so forth, and also about your action like a prediction of

**[10:44](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=644s)** the duration or, uh, the device where the action happened, or the time when the next, uh, user play will happen. So those are all legitimate, uh, targets or labels.

**[10:56](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=656s)** Depends on your use case. You can use them to do the fine-tuning. Now, instead of-- Uh, so you can cast the problem as a multitask learning problem, uh, multi-head or hierarchical prediction, but you can also use them just as your weights, your rewards, or your mask on the loss function.

**[11:12](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=672s)** So in terms of to adapt the model to zooming into one subcategory of, uh, user behavior you want to, you want the model to learn. Okay. So that's about the model architecture that I want to talk about. [coughs]

**[11:26](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=686s)** Um, so does it scale? The first question, a part of the first hypothesis we want to answer is that does a sca- a scaling law apply? And I think the answer is yes.

**[11:36](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=696s)** So this is over the, uh, roughly two to, two to two and a half years we were scaling up, and then we constantly still see the gain, uh, from only on the order of ten million parameters or a few million parameters to now on the order of one billion, um, model parameters.

**[11:56](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=716s)** We scale up the data accordingly. Um, now we stop here because we can still keep going, but, uh, as you may- I realize that recommendation system usually have much stringent latency cost requirement.

**[12:12](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=732s)** So scaling up, scaling up more require us to also distill back. Yeah, but certainly, I think this is not the end of the scaling law.

**[12:21](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=741s)** Uh, before we wrapping up the data and training sys- uh, discussion, I would like to highlight some of the learnings I think quite interesting we borrow from LLM. This is not exhaustive list, but, uh, uh, I think, uh, very interesting to me, uh, the top three.

**[12:36](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=756s)** One is to- uh, multi-token prediction. You may have seen this in the DeepSeek paper, so on and so forth. So you can, uh, implementation-wise, you can use multi-head, multi-label, so on, uh, different implementation flavor.

**[12:47](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=767s)** But the goal is really to force the model to be less myopic, more robust to serving time shift because you have a time gap between your training and serving, and also force the model to target long-term user satisfaction and long-term user behavior instead of just focus on next action.

**[13:05](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=785s)** Um, I-- we have observed a very notable, uh, metrics improvement by doing that. Uh, the second is multi-layer representation, which, uh, I touched upon on the profile representation. So, this is also translated from LLM, uh, side of techniques of layer-wise supervision, self-distillation, or multi-layer output aggregation.

**[13:25](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=805s)** The goal here is really to make better and more stable user representation.

**[13:30](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=810s)** Um, lastly, uh, this is also should be no surprise, long context window handling from truncated sliding window to sparse attention to progressively training, uh, longer and longer sequences, uh, to eventually all of the parallel strategies.

**[13:46](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=826s)** So this is about more efficient training and maximize the learning.

**[13:51](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=831s)** Okay. So, uh, shift gear to talk about the serving and applications. Uh, before the foundation model FM, uh, this is, uh, roughly the algo stack we have for personalization.

**[14:03](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=843s)** Many data, many features, many models independently developed, each serving multiple or one canvases or applications we call.

**[14:12](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=852s)** Now, with the foundation model, we consolidate largely the data and the representation layer, especially the user representation as well as content representation in the personalization domain. Uh, model layer as well, because model now, each application model now are built on top of FM, so become a thinner layer instead of a very standalone, full-fledged model trained from scratch.

**[14:37](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=877s)** So how do the various models utilize the foundation model? Um, there are three main approaches, uh, or consumption patterns. Uh, the first is foundat- foundation model can be integrated as a subgraph within the downstream model.

**[14:51](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=891s)** Uh, additionally, the content embeddings learned from the foundation model can be integrated as the embedding lookup layers. So downstream model is a neural network, uh, it may already have initially some of the sequence Transformer, uh, tower or, uh, graph, and then using a pre-trained foundation model subgraph to directly replace that.

**[15:14](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=914s)** Uh, second is that, uh, we can push out embeddings. This is no surprise from both content side and entity embedding as well as member embeddings. Uh, the only, uh, the main concern here, of course, is how we want to ref- how frequently we want to refresh the member embeddings and how we make sure they are stable,

**[15:33](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=933s)** uh, and push them to the centralized embedding store. And this, of course, allow far more, uh, wider use cases than just the personalization because people, analytics, data scientists can also just, uh, fetch those embeddings directly to do the things that they want.

**[15:51](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=951s)** Finally, user can, uh, extract the models and fine-tune it for specific applications. Uh, either fine-tune or they need to do distillation to meet the, uh, online serving, uh, requirement, um, especially for those with a very strict latency requirement.

**[16:09](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=969s)** To wrap up, uh, I want to show at high level the wins we accumulated over the last one year and a half, uh, by incorporating FM into various places.

**[16:20](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=980s)** So, the blue bar represent how many, uh, applications have FM incorporated. The green bar represent the A/B test wins, because in any application, we may have multiple A/B tests going on there to have wins.

**[16:34](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=994s)** So we see-- we indeed see high leverage of FM to bring about both A/B test wins as well as infrastructure consolidation.

**[16:44](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1004s)** Uh, so I think the big bet, uh, big bets are validated. Uh, it is a scalable solution, uh, in terms of both, both in terms of a scalable, scaled up the model with improved quality, as well as making the whole infra consolidated and the scale, uh, to new applications to be much easier.

**[17:03](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1023s)** High leverage because it's a centralized learning. Innovation velocity also is faster because we allow, uh, a lot of newly, uh, launched applications to directly fine-tune the foundation model to, uh, launch the first experience. [lips smack]

**[17:19](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1039s)** Uh, so the current directions, um, one is that, um, we want to have universal representation for heterogeneous entities. This is, uh, as you can guess, the semantic ID and along those lines, because we want to cover that,

**[17:34](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1054s)** uh, as Netflix expand into very different, very heterogeneous content types. Uh, second is generative retrieval for collection recommendation, right? So instead of just recommending a single video, be generative at inference time and serving time.

**[17:47](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1067s)** Because you have a multi-step decoding, a lot of the consideration about busi- business rules or diversity, for example, can be naturally handled in the decoding process. Lastly, faster adaptation through prompt tuning.

**[18:00](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1080s)** Uh, so this is also borrowed from LLM. Can we just train some soft tokens so that at inference time, we can directly swapping in and out those soft tokens to prompt the FM to behave differently?

**[18:13](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1093s)** So that is also a very promising direction that we are getting into. All right, that concludes my talk. Thank you for your attention. Any questions? [clapping]

**[18:27](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1107s)** Thank you, Yesu. Um, if you have any questions, may I invite you to come to the mics in front, um, while we get our next speakers from Mastercard to get set up.

**[18:36](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1116s)** Oh, yeah. Uh, hi, thank you for the talk. Uh, since you get billions of users, so except the recommendation system, you-- maybe it can do much more, right? So what's your thought on that, since I can just ask it to p- to predict who's the next president in the United States?

**[18:55](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1135s)** Thank you.

**[18:56](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1136s)** Um, so I actually don't... Uh, could you explain a little bit what do you mean by beyond recommendation? Do you mean the other personalization or other things? Yeah.

**[19:06](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1146s)** Um, yeah.

**[19:08](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1148s)** Okay.

**[19:08](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1148s)** Since you get kind of billion users preference, so actually the, that, that preference is also been leaning into what things they're buying or who they will vote for the next president.

**[19:19](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1159s)** Mm.

**[19:19](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1159s)** So do you think your foundation model has that capability to, to expand not only recommendation, what videos they want to look or what others they like, or what's their o- opinions on any- anything else?

**[19:30](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1170s)** Thank you.

**[19:31](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1171s)** Yes. So I think we are expanding to different, uh, I think entity type and also capture,

**[19:38](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1178s)** uh, users' taste from both on and off our platform. I think that's the general trend that we're going to.

**[19:45](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1185s)** Yes.

**[19:45](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1185s)** Go for it.

**[19:46](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1186s)** Okay.

**[19:46](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1186s)** We're all done.

**[19:48](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1188s)** Great. Thank you. This was really helpful. Um, question on... And you might not be able to share it, um-

**[19:54](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1194s)** Yeah

**[19:54](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1194s)** ... for IP reasons, but whatever you can. Uh, thoughts on graph models? Didn't, uh, didn't hear a lot of that in your talks. Graphs and, uh, reinforcement learning. Any utilization there?

**[20:04](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1204s)** Mm.

**[20:05](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1205s)** Any benefits you saw? Any boost in, in performance and accuracy? [laughs]

**[20:08](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1208s)** Yeah, that's a very good question. I think we have actually, uh, a dedicated team, sub-team doing graph model, uh, especially around our knowledge graph to cover the content space, both on and o- off our platform, in the whole e- enter- entertainment ecosystem.

**[20:25](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1225s)** So we use actually a lot of, uh, embeddings, for example, from the graph model to cold start. That's where I see, I show those semantic embeddings. That's where it comes from.

**[20:36](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1236s)** In terms of reinforcement learning, yes, as well, especially where we consider sparse reward that we have on users, from users' action, uh, pretty much sparse. But we want to use them to guide how, for example, we generate the whole collection.

**[20:52](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1252s)** That's where we need to consider how to use those reward to guide those, uh, process. Yeah.

**[20:58](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1258s)** I think we can take one more question. I'm sorry.

**[21:00](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1260s)** Can I ask a two-part question?

**[21:02](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1262s)** Sure. I will be here, and so we can also follow up. Yeah.

**[21:05](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1265s)** One, one question.

**[21:06](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1266s)** So, uh, do you also use these unified representations as embedding features to downstream models?

**[21:13](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1273s)** Y- you had a slide how you use the unified model.

**[21:15](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1275s)** Yeah. So, uh, the-- We-- So for the embeddings learning within our model, we also expose to downstream to direct consume them. Uh, we also have a-- To train our unified re- uh, embedding, we also have some upstream, like just the, for example, the GNN embeddings-

**[21:35](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1295s)** Right

**[21:35](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1295s)** ... that those are also consumed too, to do that.

**[21:38](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1298s)** Questions. Last one. Is it fast? Yes. [laughs]

**[21:42](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1302s)** Hi. Hello.

**[21:44](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1304s)** Yeah.

**[21:44](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1304s)** Uh, in your embeddings-

**[21:45](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1305s)** Yeah

**[21:45](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1305s)** ... are you just using, when someone does an action or... Sorry. For the-- In these embeddings, are you just using metadata over the video to understand what they like?

**[21:55](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1315s)** Or are you actually using like frame by frame of the video or second clips?

**[22:00](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1320s)** Uh, not yet. We do have that, uh, f- from some other content group of our organization, but I think the trend will go there. So we are not yet, uh, into very granular sub, like clips level or view level.

**[22:15](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1335s)** We have those embeddings, but not quite yet to incorporate. Yeah.

**[22:18](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1338s)** Thank you.

**[22:19](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1339s)** No problem.

**[22:19](https://www.youtube.com/watch?v=AbZ4IYGbfpQ&t=1339s)** Thank you, Yesu. Uh, please another round of applause for Yesu. [upbeat music]
