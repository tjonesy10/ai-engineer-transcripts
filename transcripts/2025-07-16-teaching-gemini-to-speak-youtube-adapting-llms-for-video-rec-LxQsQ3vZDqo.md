---
title: "Teaching Gemini to Speak YouTube: Adapting LLMs for Video Recommendations to 2B+DAU - Devansh Tandon"
video_id: "LxQsQ3vZDqo"
url: "https://www.youtube.com/watch?v=LxQsQ3vZDqo"
upload_date: "2025-07-16"
date_precision: "exact"
duration: "22:51"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3719
---

# Teaching Gemini to Speak YouTube: Adapting LLMs for Video Recommendations to 2B+DAU - Devansh Tandon

[Watch on YouTube](https://www.youtube.com/watch?v=LxQsQ3vZDqo) · uploaded 2025-07-16 · 22:51 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/LxQsQ3vZDqo-teaching-gemini-speak-youtube-adapting-llms-video))

## Transcript

**[00:00](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=0s)** [on-hold electronic music] There's a lot of attention in terms of how LLMs are gonna transform search.

**[00:19](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=19s)** Uh, Google Search is having a revolution. ChatGPT has a big chat interface. Perplexity is a product that a lot of people use. Um, but I think recommendations is, uh, probably a bigger problem that is under-hyped because it's kind of transparent to the user.

**[00:37](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=37s)** Um, and I think the application of LLMs to recommendations is gonna be a bigger consumer application than search.

**[00:44](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=44s)** Um, so in terms of my talk, I just wanna introduce the problem of YouTube recommendations and then talk about how we've built large recommender models. We're adapting Gemini for YouTube, how we build semantic ID, and how we're using that, and then end with this recipe of how you might use an LLM to make a recommendation system.

**[01:03](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=63s)** Um, to start, why this is important, um, who here watches YouTube every day?

**[01:10](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=70s)** It's one of the biggest consumer apps in the world, um, and a large majority of the watch time on YouTube is driven by the recommendation system. Uh, and we serve recommendations across Home, Watch Next, we have a big Shorts product, and even a lot of our search results are personalized in some way.

**[01:29](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=89s)** Uh, and so if you think about consumer applications of LLMs, I think in terms of consumer engagement and impact, recommendations is gonna be a much bigger, uh, application than, than search is, and this is true of any consumer app with a billion DAU.

**[01:48](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=108s)** Um, the way I think about the recommendation problem is you're trying to learn this function of you get a user and their context as input, and you're trying to give them a bunch of recommendations.

**[02:01](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=121s)** Um, at YouTube, we have a bunch of user information like their demographics, their age, their gender, where they're located. We have a lot of context about them, what are the last hundred videos they watched?

**[02:13](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=133s)** How deeply did they engage with them? What did they comment on? Who are they subscribed to? And we use all of that to make, uh, video recommendations.

**[02:22](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=142s)** We've tried a lot of different modeling techniques here, multi-headed rankers, embedding models, sequence-to-sequence, transformers. There's a, there's a long history. Um, and about two years ago, we started thinking, how can we rethink this recommendation system on top of Gemini, which has been making incredible progress in modeling?

**[02:43](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=163s)** How can we adapt that for YouTube? And so we've built this system, which we call LRM, Large Recommender Model, uh, where we adapt Gemini for recommendations. So we start with this base Gemini checkpoint, um, and then we are adapting it for YouTube recommendations, teaching it a lot of information about YouTube to get this kind of

**[03:08](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=188s)** unified YouTube-specific checkpoint of Gemini, which we call LRM.

**[03:14](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=194s)** Then we can align it for different recommendation-related tasks like retrieval and ranking, um, and basically make a small custom version of this model for all of the major recommendation surfaces.

**[03:27](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=207s)** Um, and so this is a model that we have launched in production at YouTube for a while in terms of the retrieval system, and we're experimenting a lot on the ranking side.

**[03:36](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=216s)** So I wanna start with just kind of explaining how we built this YouTube and Gemini model, and then we'll talk about how we use it for retrieval.

**[03:44](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=224s)** The first step of this kind of a model is you have to develop a way to tokenize videos. So when you, uh...

**[03:53](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=233s)** In, in terms of an LLM, when you give it an input, it to- it tokenizes that text and then is predicting the next text token. Uh, the ideal product we wanted to make was we wanna give this model an input of a number of video tokens and then just get video tokens out that would be good recommendations.

**[04:12](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=252s)** Um, we had to build this because even with a million tokens of context, when you wanna reason over many videos, you have to compress that video representation in some way.

**[04:22](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=262s)** Um, and before we kind of settled on this approach, we tried a bunch of other things like, uh, predicting search queries and retrieving videos through that or trying to just, uh, recommend videos directly, and those solutions were just not good enough.

**[04:34](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=274s)** And so we built Semantic ID, which we actually wrote a paper about last year, uh, and it was presented at RecSys. The way that this Semantic ID works is you take a video, um, you extract a number of features out of it, like the title, description, transcript, even the audio and video frame level data.

**[04:53](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=293s)** You put all of that into a multidimensional embedding, um, and then you quantize it using RQ-VAE to give every video, uh, a token. Um, we've written a pretty detailed paper about this if people are interested, but at a high level, the way I think about this is we're making the atomic units for a new language of YouTube

**[05:14](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=314s)** videos. Um, once we have these tokens, you can imagine the whole corpus of billions of videos on YouTube gets organized around these semantically meaningful tokens. And so you could imagine the first token representing topics like music, gaming, sports.

**[05:30](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=330s)** Within sports, you would have different, different sports, and then you can, uh, get to volleyball. And so these two volleyball videos would share some tokens in the prefix but also then have a unique identifier.

**[05:42](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=342s)** Um, and this, this I think in itself is, is an interesting milestone to move away from hash-based tokenization into a semantically meaningful one, um, and we use this in production at YouTube.

**[05:54](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=354s)** Uh, what we then tried to do is this process of what we call continued pre-training, where we're trying to take this model and have it understand both English and this new YouTube language.

**[06:06](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=366s)** And we do this in, in two big steps. One is around linking text and SID. Um, and then the second step is around having it understand sequences of watches and be able to reason across this video space.

**[06:19](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=379s)** And so some of the example training tasks that we're teaching this model, you have this video, it, it's a tennis highlights video which has some semantic ID, and you can prompt it and say, "Hey, this video has title XYZ," and the model starts to learn to output the title.

**[06:35](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=395s)** Um, you could imagine a very similar thing where you could say, Has creator or has topics, and so on. And so you're basically trying to connect text and this video token.

**[06:47](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=407s)** Then what we can try to do is we have a corpus of all the YouTube engagement data, all the paths that users took through YouTube when they watch videos together.

**[06:57](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=417s)** Um, and you can prompt the model with things like, a user has watched the following videos A, B, C, D, and you mask some of those videos. And the model starts to learn to predict those masks, and now it's starting to understand what are videos that are watched together and make relationships between videos on the basis of

**[07:14](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=434s)** user engagement, right? Um, after a, a bunch of pre-training tasks like this, we get this really interesting model that can reason across English and YouTube videos. And so this is an example from a user's watch history, um, and we find that this model can now reason across these videos.

**[07:35](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=455s)** So you could prompt it with things like, "Hey, video one is interesting to tennis fans because it's about Wimbledon. Video two is interesting for F1 because it's about the Spanish Grand Prix.

**[07:45](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=465s)** Video three is interesting to math fans because it's about pi." And then you prompt video four is gonna be interesting to, and the model starts to be able to understand that it's interesting technology fans because it's about AI.

**[07:56](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=476s)** And this is just based on the semantic ID, uh, definition of a video. It doesn't really have a lot of other information, uh, to go off of. So I think this in itself is a very interesting checkpoint that is starting to reason across English and YouTube.

**[08:16](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=496s)** Once we have this model, we think about how we can use this for different video recommendation tasks at YouTube. And the first one that we focused on is generative retrieval.

**[08:27](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=507s)** And so here you could just construct a prompt for every user and see what this model recommends. And so in this example, you have a user, they would be a [REDACTED:age] [REDACTED:gender] in the US on Android.

**[08:40](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=520s)** They're watching this highlight video from the Olympics, um, and they have some watch history of, you know, fifty videos they've watched in the past, how they engaged with it.

**[08:51](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=531s)** And you can just construct a prompt like we have on the right with this user demographic information, the context video, and have the model decode some video recommendations as SIDs.

**[09:04](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=544s)** We find that this gives really interesting, unique recommendations, especially for our hardest recommendation tasks. So in this example, when you're watching, uh, this highlight from the Olympics, the production system before LRM would give you other men's track races.

**[09:24](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=564s)** Um, now with this new model, it's able to find this unique connection between the user demographic and their past watch history and find related women's, uh, rec- races that we weren't able to recommend in the past.

**[09:39](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=579s)** And so we find that especially for users where we don't know as much about them, we get very interesting and unique recommendations out of this strategy.

**[09:49](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=589s)** Um, and so we've experimented with this and launched it in a few places at YouTube. The big findings from this is that LRM is a very powerful model, but it's really expensive to serve.

**[10:02](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=602s)** It, it learns very quickly, it's very training data efficient, um, and it handles our toughest recs tasks. But the biggest limitation was that the serving costs are too high, especially for the scale that YouTube operates at with billions of users.

**[10:16](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=616s)** And so after we got our first experiments working, we spent a lot of time just reducing the TPU serving cost and, you know, we got ninety-five percent plus cost savings to be able to actually launch this in production.

**[10:29](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=629s)** Um, one other strategy that we used, which I think is kind of interesting, is we tried to turn this into an offline problem, where it's the same prompt and the same model, we just removed the personal-- personalized aspects of this prompt.

**[10:45](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=645s)** And we wanted to build just an offline recommendations table where if you're watching video A, what are the candidate videos that would be good to watch next? Um, and normally these unpersonalized recommendation models just don't hold a candle to a personalized recommender.

**[11:03](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=663s)** But because this LRM is trained from a really big checkpoint, it actually gives us some differentiated recommendations. Um, and so in the YouTube context, like we can take our corpus of billions of videos, look at the head, which represent a lot of the watch time, do offline inference, um, make this offline recs table, and then we can

**[11:24](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=684s)** just do a simple lookup to serve some recommendations. Um, and so this was kind of a, a complete way around our serving problems.

**[11:33](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=693s)** Um, I wanna talk a bit about the challenges for YouTube, and I think in some ways, making an LLM-based recommendation system is harder than training an LLM. Um, one of the big differences is the vocabulary and size of the corpus, right?

**[11:49](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=709s)** So for Gemini, if you're training an English LLM, your vocabulary is about a hundred thousand words in the Oxford Dictionary, and they add about a thousand words every year.

**[11:59](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=719s)** Um, at YouTube, if you imagine the library of YouTube, it has billions of videos. We have twenty billion videos on YouTube, um, with millions added every day. Um,

**[12:12](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=732s)** and the freshness of videos is really important, much more so than LLMs. So if you think about a new word that's added to the English dictionary, word of 2023 was rizz.

**[12:22](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=742s)** If your model Gemini doesn't know about rizz, it can still answer 99% of questions that people would have. Maybe it misses some jokes, maybe it misses some pop culture references.

**[12:33](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=753s)** But in the world of YouTube, if Taylor Swift drops a new music video, you have to be able to recommend it within the next minutes or hours, otherwise a lot of users are gonna be upset.

**[12:44](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=764s)** So even within this large corpus, you have to very quickly understand what are the videos that are important and start recommending them to the right user. Um, and so what we do with this LRM recommender is we have to continuously pre-train it on the order of days and hours, which is very different than classical LLM pre-training like

**[13:06](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=786s)** Gemini, which happens maybe, like, once in three to six months. Um, and so in that way, it's a much harder problem. Uh, and then the last part is scale.

**[13:16](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=796s)** Um, we have great models in Gemini. Gemini Pro is incredible, but there's no way that you can serve that to billions of daily active users. Um, and so for YouTube, we had to focus on the smaller, more efficient models like Flash and, and even smaller checkpoints than that, um, just to be able to hit the latency and

**[13:35](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=815s)** scale requirements that we have. Um, so I wa- kinda wanna summarize the journey that we've been on YouTube in this, what I think of as a LLM and RecSys recipe that you can maybe adapt to your own application, and there's three major steps to this, right?

**[13:50](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=830s)** The first is you wanna find a way to tokenize your content. Um, just like LLMs tokenize text, you wanna find-- you wanna make some essence of your content into an atomic token.

**[14:02](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=842s)** Uh, one way to do that, which we've done, is you find some rich representation, a bunch of features, build an embedding, and then find a way to tokenize or quantize it.

**[14:11](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=851s)** And the outcome of this is, like, you're making your own domain-specific language.

**[14:16](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=856s)** The second step is you then wanna adapt the LLM and basically make links between English and your domain language, uh, and find training tasks that help you reason across English and these new tokens you've built.

**[14:31](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=871s)** And so the outcome after this step, in my mind, is it's a bilingual LLM that can speak English and natural language, but it can also speak your domain-specific language.

**[14:40](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=880s)** Um, and then once you have this, you can do the third step of prompting it with user information, where you can just construct personalized prompts with user demographic, user activity, different actions, um, and then train task-specific or surface-specific models, and you have a generative recommendation system on top of an LLM.

**[15:01](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=901s)** And there-- this is, like, a tweet-sized summary of maybe two years of work. Um,

**[15:08](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=908s)** maybe the last thing that I wanna talk about is kind of where I see this going, um, and some possible future directions for LLM and RecSys. I think the stage that we're at right now is that LLMs are just augmenting recommendations.

**[15:22](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=922s)** They bring these magical recommendation experiences. They enhance the quality, but they're largely invisible to users. Like, your YouTube feed just got better, but you don't really know whether a Gemini inference happened or not.

**[15:36](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=936s)** Um, this is why I think the LLM application of RecSys is very under-hyped because users don't directly know what's happening. Um, I think we're close to a world, and we're experimenting with this, if you have, like we talked about, a bilingual LLM across English and recommendations, users can then talk to it in natural language.

**[15:56](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=956s)** And I think you're gonna start to see experiences where users can steer recommendations to their own goals. The recommender can explain why a candidate was recommended to a user, um, and users can start to align it towards their own goals expressed in natural language.

**[16:13](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=973s)** Um, and I think also the lines between search and recommendations start to blur in this world. Um, and then maybe a hint of the future is I think you're gonna see recommendation and generative content start to come together in the future, where we're gonna be recommending a personalized version of a piece of content.

**[16:34](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=994s)** And in the future, instead of recommending content, we may even start creating it, and you can get to really interesting N of one content that's generated for the user.

**[16:43](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1003s)** Um, I think we're a bit away from this, but it's gonna come sooner than you expect with all the advances happening in AI.

**[16:53](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1013s)** Um, so yeah. Thank you. [audience applauding] I'll take any questions.

**[17:01](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1021s)** Thank you, Devansh. Um, we have time for a few questions.

**[17:05](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1025s)** Hi, great talk. Um, uh, one question on generally how you balance the learning of the semantic ID embeddings within the model versus keeping the general language capability not damaged by learning through, for example, a tokenized user history, which is a very second language, very different from English.

**[17:27](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1047s)** Any, uh, high-level takeaway that you can share?

**[17:31](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1051s)** That's a super interesting question. Um, we've struggled with this a lot. Um, in terms of some of our early applications, we mostly cared just about recommendation quality, in which case we over-indexed on speaking the semantic ID language.

**[17:46](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1066s)** Mm-hmm.

**[17:46](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1066s)** And as you over-train on more and more of those examples, actually the model forgets to speak English. Maybe it's reasoning in some intermediate layers-

**[17:54](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1074s)** Mm-hmm

**[17:55](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1075s)** ... which finally end up in semantic ID language. Um, we are trying a bunch of things like, you know, with mixture of experts. Maybe we can have a few experts that retain the text capability-

**[18:06](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1086s)** Mm-hmm

**[18:07](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1087s)** ... while other experts focus on the semantic ID capability. And so-

**[18:14](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1094s)** It, it's, it's a balance, and I think we're gonna shift more towards text as we try to build these interactive experiences where, uh, text input from user is gonna become more important.

**[18:23](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1103s)** Thank you.

**[18:26](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1106s)** So during this process, did you learn any, uh, any good suggestions for cold-starting embeddings on these domain-specific, uh, tokens?

**[18:37](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1117s)** Yeah. So the semantic I- one thing is semantic ID training process is entirely unsupervised.

**[18:42](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1122s)** Okay.

**[18:42](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1122s)** We're not telling... Like, it's making its own quantization of the video corpus.

**[18:48](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1128s)** Mm.

**[18:48](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1128s)** When you sample to see what the model is doing, we find that it's learning concepts like sports versus movies and entertainment. But we didn't actually try to teach that explicitly-

**[18:59](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1139s)** Mm

**[18:59](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1139s)** ... which I think is very interesting. I think the second aspect is because of semantic ID, we can warm start into a semantically meaningful space.

**[19:07](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1147s)** Yeah.

**[19:07](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1147s)** And what we find is performance for videos that were uploaded in the last day-

**[19:12](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1152s)** Mm-hmm

**[19:12](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1152s)** ... or the last week, uh, gets much better because we're better understanding this fresh and tail content.

**[19:19](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1159s)** Got it. Thank you.

**[19:22](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1162s)** Hey. Quick question. So when you said you extract frames as part of making the semantic ID, are you just running a video at, let's say, three to 30 FPS, uh, making a grid of them, running SigLIP or SigLIP2 and inserting that?

**[19:38](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1178s)** We're just trying to sample video frames. Um,

**[19:43](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1183s)** we- we've tried a few different approaches where, like, maybe we try to sample from, like, key moments in the video. We actually have the engagement data. If you've seen in the YouTube player, uh, it can highlight what are the places where people had the most engagement, so we try to sample from there.

**[19:59](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1199s)** Um, you know, given the scale, we can't sample a lot of video frames, so we try to intelligently select it, but we do have video frames, and over time, I think we'll get more.

**[20:09](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1209s)** In this way of selecting it, are you able to highlight important things that are based on small objects in a video pretty well?

**[20:19](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1219s)** Let's say there's a person in the distance that's of attention of this video.

**[20:24](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1224s)** Hard to say 'cause, like, at the end, all of this video information gets compressed into eight tokens. So it's probably learning something, but it's hard to know exactly, you know, what it picked up from that video frame.

**[20:40](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1240s)** Uh, yeah, so it, it's unclear.

**[20:44](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1244s)** Thank you.

**[20:45](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1245s)** Yeah.

**[20:46](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1246s)** So, yeah, it was a pretty good talk. Uh, I have a question regarding pre-training. Okay. So, uh, did you also feed in a user query and what they watched also as a pre-training data?

**[21:00](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1260s)** If yes, then did you also use semantic ID for user as well in pre-training or, or just semantic ID is only for, for the videos? Yeah.

**[21:11](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1271s)** Yeah, so in this case, we have only tokenized videos. Um, and we focused more on sequences of watches rather than search query to what watch, uh, originated from that search query.

**[21:27](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1287s)** You could imagine some parallel work where you try to tokenize users and build some kind of user token that represents, like, the last 500 watches that they have had and so on.

**[21:38](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1298s)** Um, we've experimented with some stuff there. I think it's less far along. Um, but yeah, I think it's a very interesting, like, research direction to do.

**[21:46](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1306s)** So, so the pre-training was done on top of existing Gemini pre-trained model, right?

**[21:53](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1313s)** Yeah, we basically take a Gemini checkpoint and then adapt it for this YouTube purpose and get this, like, YouTube and Gemini LRM checkpoint.

**[22:03](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1323s)** Okay. Yeah, so last, it would be cool to see semantic ID of videos to Veo 3, you know? [laughs] That'll be...

**[22:10](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1330s)** Yeah.

**[22:11](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1331s)** Hey, uh, I'm kind of curious, how much, uh, improvement do we see compared to the non-LLM or more traditional recommendation system? And when should we use a more traditional one, and when should we use LLM-based recommendation system?

**[22:25](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1345s)** Yeah. I, I can't really share metrics. Like I, I was... I can share everything except code and metrics-

**[22:31](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1351s)** Uh-huh

**[22:31](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1351s)** ... you know? [laughs] Um, and so we've given you as much conceptual steps of what we did. Maybe what I'll say is, I think it's been the biggest improvement to recommendation quality we've seen-

**[22:41](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1361s)** Mm

**[22:41](https://www.youtube.com/watch?v=LxQsQ3vZDqo&t=1361s)** ... in the last few years, so I do think it's quite significant. [upbeat music]
