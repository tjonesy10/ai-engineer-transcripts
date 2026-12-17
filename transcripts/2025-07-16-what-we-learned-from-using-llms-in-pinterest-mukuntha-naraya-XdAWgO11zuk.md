---
title: "What We Learned from Using LLMs in Pinterest — Mukuntha Narayanan, Han Wang, Pinterest"
video_id: "XdAWgO11zuk"
url: "https://www.youtube.com/watch?v=XdAWgO11zuk"
upload_date: "2025-07-16"
date_precision: "exact"
duration: "18:13"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2577
---

# What We Learned from Using LLMs in Pinterest — Mukuntha Narayanan, Han Wang, Pinterest

[Watch on YouTube](https://www.youtube.com/watch?v=XdAWgO11zuk) · uploaded 2025-07-16 · 18:13 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/XdAWgO11zuk-what-we-learned-from-using-llms))

## Transcript

**[00:00](https://www.youtube.com/watch?v=XdAWgO11zuk&t=0s)** [on-hold electronic music] Yeah, hi, everyone.

**[00:15](https://www.youtube.com/watch?v=XdAWgO11zuk&t=15s)** Um, thanks for joining the talk today. Um, we are super excited to be here and to share some of the learnings we, um, we have from integrating the LLM into Pinterest Search.

**[00:27](https://www.youtube.com/watch?v=XdAWgO11zuk&t=27s)** My name's Han, and today I'll be presenting with Mukuntha, and we are both machine learning engineers from Search Relevance team at Pinterest.

**[00:36](https://www.youtube.com/watch?v=XdAWgO11zuk&t=36s)** So start with a brief introduction to Pinterest. Um, Pinterest is a visual discovery platform where Pinners can come to find inspiration to create a life they love. And there are three main discovery surfaces on Pinterest, the home feed, the related pins, and search.

**[00:54](https://www.youtube.com/watch?v=XdAWgO11zuk&t=54s)** In today's talk, we'll be focusing on search and, um, where the user can type in their queries and, um, find useful, inspiring content based on their information need. And we'll share, um, how we leverage LLM to improve the search relevance.

**[01:13](https://www.youtube.com/watch?v=XdAWgO11zuk&t=73s)** Um, here are some key statistics for Pinterest Search. Every month, we handle over six billion searches with billions of pins to search from, covering topics from recipe, home decor, travel, fashion, and beyond.

**[01:29](https://www.youtube.com/watch?v=XdAWgO11zuk&t=89s)** And at Pinterest, search is remarkably global and multilingual. We support over forty-five languages and are reaching Pinners in more than one hundred countries. These numbers highlight the importance of search at Pinterest and why we are investing, um, in search relevance to improving the search experience.

**[01:52](https://www.youtube.com/watch?v=XdAWgO11zuk&t=112s)** So, um, this is an overview of how Pinterest Search work at the back end. So it's similar to, um, many recommendation system at industry. It has query understanding, retrieval, reranking, and the blending stage, and finally produce, um, relevant and engagement search feeds.

**[02:12](https://www.youtube.com/watch?v=XdAWgO11zuk&t=132s)** And, um, in today's go- talk, we'll be focusing on the semantic relevance modeling that happen at the reranking stage and share about how we use LLM to improve, um, the search relevance on the search.

**[02:29](https://www.youtube.com/watch?v=XdAWgO11zuk&t=149s)** Okay, so, um, here's our search relevance model, which, um, is essentially a classification model. Given a search query and a pin, the model will predict how much the pin is relevant to the search query.

**[02:44](https://www.youtube.com/watch?v=XdAWgO11zuk&t=164s)** And to measure this, we use a five-point scale, um, ranging from the most relevant to most irrelevant.

**[02:53](https://www.youtube.com/watch?v=XdAWgO11zuk&t=173s)** All right. Um, now we are gonna share some key learnings we have from using the LLM to improve search, Pinterest search relevance. And here are four main takeaways that we would like to, um, go into more details.

**[03:11](https://www.youtube.com/watch?v=XdAWgO11zuk&t=191s)** Lesson one, LLMs are good at relevance prediction.

**[03:17](https://www.youtube.com/watch?v=XdAWgO11zuk&t=197s)** Um, so before I present, um, the result, let me first give a quick overview of the model architecture that we are using. Um, we concatenate the query and the pin text together and pass them into a LLM to get a, um, embedding.

**[03:35](https://www.youtube.com/watch?v=XdAWgO11zuk&t=215s)** So this is called, um, Cross-encoder structure, we- we-- where we can better capture the interaction between the query and the pin. And then we feed the, um, embedding from LLM into MLP layer to produce a five-dimensional vector which correspond to the, um, five relevance levels.

**[03:55](https://www.youtube.com/watch?v=XdAWgO11zuk&t=235s)** And during training, we fine-tune some open source LLM using Pinterest internal data and to better adapt the model to our Pinterest content.

**[04:07](https://www.youtube.com/watch?v=XdAWgO11zuk&t=247s)** And here, um, I'd like to share some results, um, to demonstrate that the usefulness of LLM. And as a baseline, we use SearchSage, which is a Pinterest in-house content and the query embedding.

**[04:24](https://www.youtube.com/watch?v=XdAWgO11zuk&t=264s)** And, um, so if you look at the table, you can see that the LLM has substantially, um, improved the performance of the relevance prediction. And as we use more advanced LLMs and increase the model size, the performance keeps improving.

**[04:42](https://www.youtube.com/watch?v=XdAWgO11zuk&t=282s)** And for example, um, the eight billion Llama three model gives, um, twelve percent of improvement over the multilingual BERT base model and twenty percent of improvement over the SearchSage embedding model.

**[04:55](https://www.youtube.com/watch?v=XdAWgO11zuk&t=295s)** So, um, the lesson here is that, um, LLMs, they are quite good at relevance prediction.

**[05:04](https://www.youtube.com/watch?v=XdAWgO11zuk&t=304s)** Um, lesson two, the vision language model generated captions and the user actions can be quite useful for content annotations.

**[05:16](https://www.youtube.com/watch?v=XdAWgO11zuk&t=316s)** So to use LLM for search, uh, for relevance prediction, we need to build a text representation of each pin. And here I listed several features that we used in our model.

**[05:30](https://www.youtube.com/watch?v=XdAWgO11zuk&t=330s)** Besides the, um, the title and description of the pin, we also include, um, the VLM-generated synthetic image caption to directly extract information from the image itself. And besides that, we add some, um, user engagement-based feature like the board titles, um, for the user-curated board that the pin has been saved to,

**[05:55](https://www.youtube.com/watch?v=XdAWgO11zuk&t=355s)** or, um, the queries that led to the highest engagement with this pin on search surface So these two user action-based features, um, serves as additional annotation for the content.

**[06:09](https://www.youtube.com/watch?v=XdAWgO11zuk&t=369s)** And, um, here the five source of feature together helps to build a more, um, robust and comprehensive text representation for each pin.

**[06:22](https://www.youtube.com/watch?v=XdAWgO11zuk&t=382s)** Uh, we... To understand the, um, importance of t-each raw text feature, we also did some ablation studies. We used the, um, VLM generated image caption as a baseline. And, um, as you can see, itself already pro-um, provide a very solid baseline.

**[06:42](https://www.youtube.com/watch?v=XdAWgO11zuk&t=402s)** And as we sequentially add more raw text feature, we keep seeing performance improvement. And this indicate that enriching the raw text feature is quite useful for relevance prediction. And notably, um, the last two rows of the table shows the performance gain we have by adding these user action-based features.

**[07:04](https://www.youtube.com/watch?v=XdAWgO11zuk&t=424s)** So these features turned out to be quite useful content annotation that help model better understand the content.

**[07:14](https://www.youtube.com/watch?v=XdAWgO11zuk&t=434s)** All right. Um, next, I will hand over to Mukuntha to talk about how we used knowledge distillation to productionize this model.

**[07:22](https://www.youtube.com/watch?v=XdAWgO11zuk&t=442s)** Right. Yeah. Uh, so now we have a good relevance model, which is good at predicting search relevance. Uh, but how do we actually scale this up without bankrupting Pinterest?

**[07:33](https://www.youtube.com/watch?v=XdAWgO11zuk&t=453s)** Uh, usually the answer is knowledge distillation into smaller models. Um, and this is the production served relevance student model that we distilled from the teacher model using semi-supervised learning.

**[07:45](https://www.youtube.com/watch?v=XdAWgO11zuk&t=465s)** Uh, the student model is trained to predict five-scale relevance scores too. Uh, it trains using the five, uh, scale soft scores pro-produced by the teacher model. Um, and we produce data for this using a semi-supervised learning setup that, uh, I'll show in the next slide.

**[08:03](https://www.youtube.com/watch?v=XdAWgO11zuk&t=483s)** So the LLM teacher model is trained on a small set of human labeled data that we get from human annotators who are trained in very specific segments. Uh, we fine-tune, and this is a multilingual language model which uses pretty generic features which scale across a lot of different domains, et cetera.

**[08:22](https://www.youtube.com/watch?v=XdAWgO11zuk&t=502s)** Um, and the way we get training data for the student, uh, is through, uh, sampling from daily search logs, which is, um, all the searches, uh, people make on Pinterest.

**[08:34](https://www.youtube.com/watch?v=XdAWgO11zuk&t=514s)** Uh, and since we sample daily, uh, this includes any trending queries, all the latest, freshest pins on Pinterest. And this is also remarkably go-global, like we mentioned, and only a small subset of this comes from the US, where most of our human labeled data comes from.

**[08:52](https://www.youtube.com/watch?v=XdAWgO11zuk&t=532s)** Um, we sample from this, and we label using the teacher, and we scale it up pretty much 100X, uh, across different domains, languages, countries where, uh, the LLM teacher model produces pretty good labels.

**[09:05](https://www.youtube.com/watch?v=XdAWgO11zuk&t=545s)** We train the student model, and this is the model that actually gets served online. Um,

**[09:12](https://www.youtube.com/watch?v=XdAWgO11zuk&t=552s)** and, uh, zooming into the student model, uh, also-- this also has language models in it. Uh, but unlike the teacher model, it's not a cross-encoder. It, uh, is a bi-encoder, uh, which essentially means we don't have cross interactions between the pin and the query, uh, representations.

**[09:30](https://www.youtube.com/watch?v=XdAWgO11zuk&t=570s)** Um, the pin gets embedded separately, query gets embedded separately, and it also uses a lot of other features like, um, SearchSage that we previously mentioned for both embedding the query and the pin.

**[09:41](https://www.youtube.com/watch?v=XdAWgO11zuk&t=581s)** Uh, we have GraphSAGE embeddings, which Pinterest has published papers on, um, and OmniSage and a lot of other embedding features for query and pin. But we also use, uh, a lot of pin query text match statistics like BM25, which we've seen historically perform really well for predicting search relevance.

**[09:59](https://www.youtube.com/watch?v=XdAWgO11zuk&t=599s)** Um, and the reason this scales well is the bi-encoder. Uh, bi-encoder large language models can scale really well, uh, when we, uh, use offline inference and caching. Uh, the pin embedding here is entirely offline inferred on billions of pins.

**[10:17](https://www.youtube.com/watch?v=XdAWgO11zuk&t=617s)** Uh, it uses predominantly the same text features that we mentioned on the teacher, uh, which helps distill efficiently. Um, and, uh, we only, uh, re-infer, uh, these embeddings every time that these inputs meaningfully change, uh, meaning that, uh, every time that we, uh, need new embeddings, um, it's only going to run on a few set of new

**[10:40](https://www.youtube.com/watch?v=XdAWgO11zuk&t=640s)** pins. Um, and, uh, this is offline inferred, so none of this is happening online when a user issues a search query. Uh, and the query embedding is pretty much, uh, real-time inferred online.

**[10:52](https://www.youtube.com/watch?v=XdAWgO11zuk&t=652s)** Uh, and search queries are pretty short. Um, they don't occupy too many tokens, which means, uh, we can keep the latencies for the query embedding up to like a few milliseconds.

**[11:02](https://www.youtube.com/watch?v=XdAWgO11zuk&t=662s)** Um, and we also cache this, uh, because search queries get repeated a lot, and we get around an eighty-five percent cache hit rate. Um, and yeah, this scales really well, uh, to actually serve Pinterest traffic.

**[11:17](https://www.youtube.com/watch?v=XdAWgO11zuk&t=677s)** Um, the online results here, uh, the first four numbers are relevance, uh, measurements, nDCG, uh, precision at eight, uh, measured on the US, Germany, France, uh, specific segments that we zoomed into.

**[11:31](https://www.youtube.com/watch?v=XdAWgO11zuk&t=691s)** Uh, we can actually see that we get relevance gains international, uh, internationally even though we started with a very limited set of US data for this particular experiment. Um, and, uh, we also see that search fulfillment, which measures engagement on search, um, fulfilling actions, um, also goes up, um, also on non-US even though our, uh, starting data

**[11:56](https://www.youtube.com/watch?v=XdAWgO11zuk&t=716s)** was predominantly US. And, uh, yeah, uh, large language models are very good at, uh, expanding across many different domains, countries, uh, even though, uh, they have-- weren't explicitly trained for this.

**[12:10](https://www.youtube.com/watch?v=XdAWgO11zuk&t=730s)** Um, and, uh, this is a bonus. Uh, we also found that relevance-tuned large language models produce really good rich, uh, semantic representations, which are very good general purpose. Uh, this is the same production relevance student model that I shared on the previous slide.

**[12:27](https://www.youtube.com/watch?v=XdAWgO11zuk&t=747s)** Uh, and, uh, the Pin embedding and the query embedding, uh, are basically free representations that we get from these models, uh, which can be used across Pinterest for representing Pins and search queries.

**[12:41](https://www.youtube.com/watch?v=XdAWgO11zuk&t=761s)** Um, we, we also use this to represent boards using the titles, et cetera. Um, and we found that using these embeddings, especially since they've been distilled from a large language model teacher and also have large, uh, language models in them, uh, they are very good at semantic content representations.

**[13:01](https://www.youtube.com/watch?v=XdAWgO11zuk&t=781s)** Uh, and yeah, they perform pretty well across, uh, related Pins, home feed, and a lot of other surfaces where we've seen, uh, representations improve by adding these things. Um, so let me go over the key takeaways again.

**[13:18](https://www.youtube.com/watch?v=XdAWgO11zuk&t=798s)** Um, I think lesson one, we found that LLMs are really good at relevance prediction. Uh, lesson two, we found that visual language model captions are good, uh, ex- good ways to imbue them with, uh, image representations, and, uh, user actions are very good content annotations.

**[13:36](https://www.youtube.com/watch?v=XdAWgO11zuk&t=816s)** Um, three, uh, we found that knowledge distillation is a very good way to scale, uh, and efficiently serve models, uh, online. And, uh, lesson four, uh, relevance tuning produces pretty rich representations, uh, that embed semantic representations for content fairly well.

**[13:56](https://www.youtube.com/watch?v=XdAWgO11zuk&t=836s)** Thank you. Um, I wonder if there are any questions from the audience. Please come up to the mics.

**[14:03](https://www.youtube.com/watch?v=XdAWgO11zuk&t=843s)** How did you decide which open source LLMs to fine-tune?

**[14:09](https://www.youtube.com/watch?v=XdAWgO11zuk&t=849s)** Yeah, that's a... Yeah, that's a very good question. So we did a lot of experiment trying different language models. And, um, in the previous slide, we also share some, um, performance for different language model.

**[14:22](https://www.youtube.com/watch?v=XdAWgO11zuk&t=862s)** Yeah. So we did a lot of experiment and find the one that gives us the best performance. Yeah.

**[14:29](https://www.youtube.com/watch?v=XdAWgO11zuk&t=869s)** Uh, if you could just walk us through somebody typing a search prompt. The confusion that I have is you have, like, LLMs, uh, building some sort of matching. Is it just being used for the label to be distilled, or how did you shim that into the bi-encoder?

**[14:46](https://www.youtube.com/watch?v=XdAWgO11zuk&t=886s)** It wasn't really clear on the two-tower, uh, offline and online and how the LLM search kind of influenced that.

**[14:55](https://www.youtube.com/watch?v=XdAWgO11zuk&t=895s)** We use LLMs to distill into a student model which predicts search relevance specifically and produces five scale relevance scores. Um, and it's served at the end of the search pipeline.

**[15:06](https://www.youtube.com/watch?v=XdAWgO11zuk&t=906s)** It's, uh, the re-ranking stage. Um, like every recommendation system, we have a lot of, uh, CGs, which are candidate generators. We have early stage ranking, and this is one of the things that sits further down the pipeline, which actually predicts search relevance scores and, uh, is used

**[15:24](https://www.youtube.com/watch?v=XdAWgO11zuk&t=924s)** right before blending to actually produce a feed. So I think it's very similar to most recommender systems.

**[15:34](https://www.youtube.com/watch?v=XdAWgO11zuk&t=934s)** So, uh, I have a... Excuse me. Uh, I have a question on how you evolved into this architecture. Like, I'm sure Pinterest has pre-LLM era search as well. Like, what limitations did you see in those systems that this new architecture solved for?

**[15:56](https://www.youtube.com/watch?v=XdAWgO11zuk&t=956s)** So, um, if I'm understanding correctly your question is about what's the difference between the new system with the-

**[16:02](https://www.youtube.com/watch?v=XdAWgO11zuk&t=962s)** Yeah

**[16:02](https://www.youtube.com/watch?v=XdAWgO11zuk&t=962s)** ... from the-

**[16:03](https://www.youtube.com/watch?v=XdAWgO11zuk&t=963s)** What, what was the, what was the driver to adapt, adapting LLMs, uh, for, for in, in your search pipeline? Did the type... Did it support new features, or is it...

**[16:13](https://www.youtube.com/watch?v=XdAWgO11zuk&t=973s)** Does it improve on the existing features where you had limitations?

**[16:19](https://www.youtube.com/watch?v=XdAWgO11zuk&t=979s)** I think they definitely improve, uh, especially with visual language model captions. I think we were es- very effectively able to expand beyond limited markets for actually measuring relevance data and getting relevance data.

**[16:34](https://www.youtube.com/watch?v=XdAWgO11zuk&t=994s)** And yeah, these multilingual models are very good at, uh, getting s- synthetic data for different markets for, uh, relevancy.

**[16:47](https://www.youtube.com/watch?v=XdAWgO11zuk&t=1007s)** Hey. Um, g-great, great talk. Um, I was wondering why, uh, or if, if the embedding model is inherently multimodal, um, because you have text, which is, uh, the, the query, and then you're matching against, um, either text links or images.

**[17:03](https://www.youtube.com/watch?v=XdAWgO11zuk&t=1023s)** And so how do you think about mo- multimodality?

**[17:07](https://www.youtube.com/watch?v=XdAWgO11zuk&t=1027s)** It's definitely something we're exploring, but then, uh, on a lot of applications, I think we found, uh, visual captions are very good at ca- uh, capturing what the image has.

**[17:17](https://www.youtube.com/watch?v=XdAWgO11zuk&t=1037s)** Um, and we have some very good captioning models in-house, which, uh, yeah, help us.

**[17:24](https://www.youtube.com/watch?v=XdAWgO11zuk&t=1044s)** Great. Thanks.

**[17:27](https://www.youtube.com/watch?v=XdAWgO11zuk&t=1047s)** What was the improvement-

**[17:28](https://www.youtube.com/watch?v=XdAWgO11zuk&t=1048s)** Great talk. Uh, yeah, just a quick question. You mentioned that you saw improvements in other language as well. Did you start with the common baseline model for all languages, or did you have to sort of...

**[17:40](https://www.youtube.com/watch?v=XdAWgO11zuk&t=1060s)** And just change the features for each language, or did you actually also start with separate l- models for individual languages?

**[17:49](https://www.youtube.com/watch?v=XdAWgO11zuk&t=1069s)** Yeah, that's a-

**[17:49](https://www.youtube.com/watch?v=XdAWgO11zuk&t=1069s)** Just curious how you actually saw the improvements manifest everywhere.

**[17:54](https://www.youtube.com/watch?v=XdAWgO11zuk&t=1074s)** Yeah. Um, so we s- we used the, um, same model for all languages, and we... Because we u- we are using the multilingual mo- um, LM, so we believe it can have transfer to other languages. [outro music]
