---
title: "Recsys Keynote: Improving Recommendation Systems & Search in the Age of LLMs - Eugene Yan, Amazon"
video_id: "2vlCqD6igVA"
url: "https://www.youtube.com/watch?v=2vlCqD6igVA"
upload_date: "2025-07-16"
date_precision: "exact"
duration: "20:54"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3946
---

# Recsys Keynote: Improving Recommendation Systems & Search in the Age of LLMs - Eugene Yan, Amazon

[Watch on YouTube](https://www.youtube.com/watch?v=2vlCqD6igVA) · uploaded 2025-07-16 · 20:54 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/2vlCqD6igVA-recsys-keynote-improving-recommendation-systems))

## Transcript

**[00:00](https://www.youtube.com/watch?v=2vlCqD6igVA&t=0s)** [upbeat music] Hi, everyone.

**[00:15](https://www.youtube.com/watch?v=2vlCqD6igVA&t=15s)** Um, thank you for joining us in today's RecSys-- the inaugural RecSys track at the AI Engineer World's Fair. So today, what I want to share about is what the future might look like when we use-- when we try to merge recommendation, recommendation systems and language models.

**[00:31](https://www.youtube.com/watch?v=2vlCqD6igVA&t=31s)** So my wife looked at my slides, and she's like, "They're so plain." So therefore, I'll be giving the talk together with Latte and Mochi. You might have seen Mochi wandering the halls around somewhere, but there'll be a lot of doggos throughout the slides.

**[00:42](https://www.youtube.com/watch?v=2vlCqD6igVA&t=42s)** I hope you enjoy. First, language modeling techniques are not new in recommendation systems. I mean, it started with Word2vec in twenty thirteen. We started learning item embeddings across, um, ac-- from co-occurrences in user interaction sequences.

**[00:58](https://www.youtube.com/watch?v=2vlCqD6igVA&t=58s)** And then after that, we started using GRU4Rec. I don't know who here remembers recurrent neural networks, gated recurrent units. Yeah. So th-those were very short-term, and we predict the next item from a short set of sequences.

**[01:10](https://www.youtube.com/watch?v=2vlCqD6igVA&t=70s)** Then of course, um, transformers and attention came about, and we, we, we became better on attention on long-range dependencies. So that's where we started, "Hey, you know, can we just process on everything in the user sequence hundreds, two thousand item IDs long, and try to learn from that?"

**[01:26](https://www.youtube.com/watch?v=2vlCqD6igVA&t=86s)** And of course, now, today in this track, I wanted to share with you about three ideas that I think are worth thinking about: semantic IDs, data augmentation, and unified models.

**[01:36](https://www.youtube.com/watch?v=2vlCqD6igVA&t=96s)** So the first challenge we have is hash-based item IDs. Who here works on recommendation systems? So you, you, you probably know that hash-based item IDs actually don't encode the content of the item itself.

**[01:50](https://www.youtube.com/watch?v=2vlCqD6igVA&t=110s)** And then the problem is that every time you have a new item, you suffer from the cold start problem, which is that all-- you have to relearn about this item all over again.

**[01:59](https://www.youtube.com/watch?v=2vlCqD6igVA&t=119s)** And, and therefore-- And there's also sparsity, right? Whereby you have a long set of tail items that have maybe one or two interactions or even up to ten, but it's just not enough to learn.

**[02:07](https://www.youtube.com/watch?v=2vlCqD6igVA&t=127s)** So recommendation systems have this issue of being very popularity biased, and they just struggle with cold start and sparsity. So the solution is semantic IDs that may even involve multimodal content.

**[02:19](https://www.youtube.com/watch?v=2vlCqD6igVA&t=139s)** So here's an example of trainable multimodal semantic IDs from Kuaishou. So Kuaishou is kind of like TikTok or Xiaohongshu. It's a short video platform in China. I think it's the number two short video platform.

**[02:31](https://www.youtube.com/watch?v=2vlCqD6igVA&t=151s)** You might have used their text-to-video model, Kling, which they released sometime last year. So the problem they had, you know, being a short video platform, users upload hundreds of millions of short videos every day, and it's really hard to learn from these short videos.

**[02:44](https://www.youtube.com/watch?v=2vlCqD6igVA&t=164s)** So how can we combine static content embeddings with dynamic user behavior?

**[02:51](https://www.youtube.com/watch?v=2vlCqD6igVA&t=171s)** Here's how they did it, with trainable multimodal semantic IDs. So I'm gonna go through each step here. So this is the Kuaishou model. It's a standard two-tower network. Um, on the left, this is the embedding layer for the user, which is a s-standard sequence, uh, sequence of IDs and the user ID.

**[03:10](https://www.youtube.com/watch?v=2vlCqD6igVA&t=190s)** And on the right is the embedding layer for the item IDs. So these are fairly standard. What, what's new here is that they now take in content input. So all of these slides will be available online.

**[03:21](https://www.youtube.com/watch?v=2vlCqD6igVA&t=201s)** Um, don't, don't worry about it. Uh, I'll make it available right immediately after this. Um, and to encode visual, they use ResNet. To encode video descriptions, they use BERT.

**[03:31](https://www.youtube.com/watch?v=2vlCqD6igVA&t=211s)** And to encode audio, they use VGGish. Now, the thing about-- the, the trick is this: when you have these encoder models, it's very hard to back propagate and try to update these encoder model embeddings.

**[03:43](https://www.youtube.com/watch?v=2vlCqD6igVA&t=223s)** So what did they do? Well, firstly, they took all these content embeddings, and then they just concatenated them together. I know it sounds crazy, right? But just concat, concat them together.

**[03:53](https://www.youtube.com/watch?v=2vlCqD6igVA&t=233s)** Then they learn cluster IDs. So I think they shared in the paper they had, like, a hundred million short videos, and they learned just be-- via k-means clustering, a thousand cluster IDs.

**[04:04](https://www.youtube.com/watch?v=2vlCqD6igVA&t=244s)** So that's what you see over there in the model encoder, which is in the boxes at the, at the bottom, which is the cluster IDs. So be-- above the cluster IDs, you have the non-trainable embeddings.

**[04:14](https://www.youtube.com/watch?v=2vlCqD6igVA&t=254s)** Below that, you have the trainable cluster IDs, which are then all mapped to their own embedding table.

**[04:20](https://www.youtube.com/watch?v=2vlCqD6igVA&t=260s)** So the trick here is this. The model encoder, as you train the model, the model encoder learns to map the content space via the cluster IDs, which are mapped to the embedding table to the behavioral space.

**[04:33](https://www.youtube.com/watch?v=2vlCqD6igVA&t=273s)** So the output is this. Um, these semantic IDs not only outperform regular hash-based IDs on clicks and likes, right? Like, that's pretty standard. But what they were able to do was they were able to increase cold start coverage, which is the-- of a hundred videos that you share, how many of them are new, they were able to

**[04:51](https://www.youtube.com/watch?v=2vlCqD6igVA&t=291s)** increase it by three point six percent, and also increase cold start velocity, which is, okay, how many new videos were able to hit some threshold of, uh, views. And this, they did not, they did not share what the threshold was, but being able to increase cold start and cold start velocity by these numbers are pretty outstanding.

**[05:09](https://www.youtube.com/watch?v=2vlCqD6igVA&t=309s)** So the long story short, the benefits of semantic IDs, you can address cold start with the semantic ID itself, and now your recommendations understand content. So later in the talk, we're gonna see some amazing, uh, sharing from Pinterest and YouTube.

**[05:23](https://www.youtube.com/watch?v=2vlCqD6igVA&t=323s)** And in the YouTube one, you see how they actually blend language models with semantic IDs, whereby it can actually explain why you might like the semantic ID because it understands the semantic ID and is able to give human-readable explanations and vice versa.

**[05:39](https://www.youtube.com/watch?v=2vlCqD6igVA&t=339s)** Now, next question, and I'm sure all of this-- everyone here has this challenge. The lifeblood of machine learning is data, good quality data at scale, and this is very essential for search and, of course, recommendation systems.

**[05:54](https://www.youtube.com/watch?v=2vlCqD6igVA&t=354s)** But search is actually far more important. You, you need a lot of metadata. You need a lot of, uh, query expansion, synonyms. Uh, you need spell checking. You need, um, you-

**[06:04](https://www.youtube.com/watch?v=2vlCqD6igVA&t=364s)** Uh, all, all sorts of metadata to attach to your search index, but this is very costly and hard for to get. In the past, we used to do it with human annotations, or maybe you can try to do it automatically, but LLMs have been outstanding at this.

**[06:16](https://www.youtube.com/watch?v=2vlCqD6igVA&t=376s)** And I'm sure everyone here is sort of doing this to some extent, using LLMs for synthetic data and labels. But I want to share with you two examples, uh, from Spotify and Indeed.

**[06:28](https://www.youtube.com/watch?v=2vlCqD6igVA&t=388s)** Now, the Indeed paper, it's quite out- uh, I really like it a lot. So the problem that they were trying to face is that they were sending job recommendations to users via email.

**[06:38](https://www.youtube.com/watch?v=2vlCqD6igVA&t=398s)** But some of these job recommendations were bad. They, they were just not a good fit for the user, right? So they had poor user experience, and then users lost trust in the job recommendations.

**[06:47](https://www.youtube.com/watch?v=2vlCqD6igVA&t=407s)** Imagine... And how, how they would indicate that they lost trust was that, "These job recommendations are not gonna a good fit for me. I'm just gonna unsubscribe." Now, the moment a user unsubscribes from your feed or for your newsletter, it's very, very, very hard to get them back.

**[07:00](https://www.youtube.com/watch?v=2vlCqD6igVA&t=420s)** Almost impossible. So while they had explicit negative feedback, thumbs up and thumbs down, this was very sparse. How often would you actually give thumbs down feedback? Very sparse. And implicit feedback is often imprecise.

**[07:11](https://www.youtube.com/watch?v=2vlCqD6igVA&t=431s)** What do I mean? If you s- if you get some recommendations, but you actually don't act on it, is it because you didn't like it? Or is it because it's not the right time?

**[07:18](https://www.youtube.com/watch?v=2vlCqD6igVA&t=438s)** Or maybe your sib- your, your wife works there, and you don't want to [chuckles] work in the same company as your wife. So the solution they had was a lightweight classifier to filter bad recs.

**[07:28](https://www.youtube.com/watch?v=2vlCqD6igVA&t=448s)** And I'll tell you why I really like this paper from Indeed, in the sense that they didn't just share their successes, but they shared the entire process and how they get-- how they got there.

**[07:37](https://www.youtube.com/watch?v=2vlCqD6igVA&t=457s)** And it was fraught with challenges. Well, of course, the first thing that makes me really like it a lot was that they started with evals. So they had their experts label, um, job recommendations and, uh, user pairs.

**[07:50](https://www.youtube.com/watch?v=2vlCqD6igVA&t=470s)** And from the user, you have their resume data, you have their activity data, and they try to see, "Hey, you know, is this recommendation a good fit?"

**[07:58](https://www.youtube.com/watch?v=2vlCqD6igVA&t=478s)** Then they prompted open LLMs, uh, Mistral and Llama 2. Unfortunately, their performance was very poor. These, these models couldn't really pay attention to what was in the resume and what was in the job description, even though they had sufficient context length, and then the output was just very generic.

**[08:15](https://www.youtube.com/watch?v=2vlCqD6igVA&t=495s)** So to get it to work, they prompted GPT-4, and GPT-4 worked really well. Um, specifically, like GPT-4 had like ninety percent precision and recall. However, it's very costly. Um, they didn't share the actual cost, but it's too slow.

**[08:28](https://www.youtube.com/watch?v=2vlCqD6igVA&t=508s)** It's thirty-two seconds. Okay, if GPT-4 is too slow, what can we do? Let's try GPT-3.5. Unfortunately, GP- GPT-3.5 had very poor precision. What does this mean? In the sense that of the recommendations that it said were bad, only sixty-three percent of them were actually bad.

**[08:48](https://www.youtube.com/watch?v=2vlCqD6igVA&t=528s)** What this means is that they were throwing out thirty-seven percent of recommendations, which is one-third. And for a company that thrives on recommendations and people, uh, recru- recruiting through your recommendations, throwing out one-third of them that are actually good is, is, is quite a, it's quite a guardrail for them.

**[09:03](https://www.youtube.com/watch?v=2vlCqD6igVA&t=543s)** This was their key metric here. And also GPT-- So what they did then is they fine-tuned GPT-3.5. So you can see the, the entire journey, right? Open models, GPT-4, GPT-3, now fine-tuning GPT-3.5.

**[09:15](https://www.youtube.com/watch?v=2vlCqD6igVA&t=555s)** Um, GPT-3.5 got the precision they wanted, zero point three precision. And, you know, it's one quarter of GPT-4's cost and latency, right? But unfortunately, it was too, still too slow.

**[09:24](https://www.youtube.com/watch?v=2vlCqD6igVA&t=564s)** It was about six point seven seconds, and this would not work in an online filtering system. So therefore, what they did was they distilled a lightweight classifier on the fine-tuned GPT-3.5 labels.

**[09:34](https://www.youtube.com/watch?v=2vlCqD6igVA&t=574s)** And this lightweight classifier was able to achieve very high performance. Uh,

**[09:40](https://www.youtube.com/watch?v=2vlCqD6igVA&t=580s)** specifically zero point eight six AUC ROC. I mean, the numbers may not make sense to you, but suffice to say that in an industrial setting, this is pretty good.

**[09:48](https://www.youtube.com/watch?v=2vlCqD6igVA&t=588s)** And of course, they didn't mention the latency, but it was good enough for real-time filtering. I think less than two hundred milliseconds or something.

**[09:55](https://www.youtube.com/watch?v=2vlCqD6igVA&t=595s)** So the outcome of this was that they were able to reduce bad recommendations. They, they were able to cut out bad recommendations by about twenty percent. So initially, they had hypothesized that by cutting down recommendations, even though they were bad, you will get fewer subscriptions.

**[10:10](https://www.youtube.com/watch?v=2vlCqD6igVA&t=610s)** It's just like sending out links, right? You ha- might have links that are clickbait. Even though they are bad, people just click on it. And they thought that even if, if we cut down recommendations, even if they were bad, we would get lower application rate.

**[10:19](https://www.youtube.com/watch?v=2vlCqD6igVA&t=619s)** But this was not the case. In fact, because the recommendations were now better, application rate actually went up by four percent, and unsubscribe rate went down by five percent.

**[10:29](https://www.youtube.com/watch?v=2vlCqD6igVA&t=629s)** That, that's, that's quite a lot. So essentially, what this means is that in recommendations, quantity is not everything. Quality makes a big difference, and quality here moved the needle quite a bit by five percent.

**[10:40](https://www.youtube.com/watch?v=2vlCqD6igVA&t=640s)** The next example I want to share with you is Spotify. So who here knows that Spotify has podcasts and audiobooks?

**[10:47](https://www.youtube.com/watch?v=2vlCqD6igVA&t=647s)** Oh, okay. I guess you, you guys are not the target, target, uh, audience in th- in this use case. So Spotify is really known for song and artists, and a lot of their users just search for songs and artists, and they are very good at that.

**[10:58](https://www.youtube.com/watch?v=2vlCqD6igVA&t=658s)** But when they started introducing podcasts and audiobooks, how would you help your users know that, you know, these new items are available? And of course, there's a huge-ass cold start problem.

**[11:09](https://www.youtube.com/watch?v=2vlCqD6igVA&t=669s)** Now, it's not only cold start on item, it's now cold start on category. How do you start growing a new category within your service?

**[11:18](https://www.youtube.com/watch?v=2vlCqD6igVA&t=678s)** And of course, exploratory search was essential to the business, right? For going-- for expanding beyond music. Spotify doesn't want to do, just do music songs. They just now want-- now they're doing audio.

**[11:28](https://www.youtube.com/watch?v=2vlCqD6igVA&t=688s)** So the solution to that is a query recommendation system.

**[11:32](https://www.youtube.com/watch?v=2vlCqD6igVA&t=692s)** So how did they recommend-- How-- First, how did they generate new queries? Well, um, they have a bunch of, uh, ideas, which is, you know, extracted from catalog titles, playlist titles.

**[11:43](https://www.youtube.com/watch?v=2vlCqD6igVA&t=703s)** You mine it from the search logs. You just take the me-- uh, you just take the artist, and then you just add cover to it. And this is what they use from existing data.

**[11:51](https://www.youtube.com/watch?v=2vlCqD6igVA&t=711s)** Now, you might be un- wondering like, "Where is the LLM in this?" Well, the LLM is used to generate natural language queries. So this might not be sexy, but this works really well, right?

**[12:02](https://www.youtube.com/watch?v=2vlCqD6igVA&t=722s)** Take whatever you have with conventional techniques that work really well and use the LLM to augment it when you need it. Don't use the LLM for everything at the start.

**[12:11](https://www.youtube.com/watch?v=2vlCqD6igVA&t=731s)** So now they have these exploratory queries. When you search for something, you still get the im- you still get the immediate results hit, right? So you take all this, you add the immediate results, and then you rank these new queries.

**[12:27](https://www.youtube.com/watch?v=2vlCqD6igVA&t=747s)** So this is why when you do a search, this is the UX that you're probably gonna get right now. I got this from a paper. It may have changed recently.

**[12:33](https://www.youtube.com/watch?v=2vlCqD6igVA&t=753s)** So you still see the item queries at the bottom. But at the top, with the query recommendations, this is how Spotify informs users without having a banner. Now we have audiobooks, now we have podcasts, right?

**[12:44](https://www.youtube.com/watch?v=2vlCqD6igVA&t=764s)** You search for something, it actually informs you that we have these new categories. The benefit here is plus nine percent exploratory queries. Essentially, one-tenth of their users were now exploring their new products.

**[12:58](https://www.youtube.com/watch?v=2vlCqD6igVA&t=778s)** So imagine that one-tenth every day exploring their new products. How quickly would you be able to grow your, your new product category, right? It's actually one point one to the power of n.

**[13:08](https://www.youtube.com/watch?v=2vlCqD6igVA&t=788s)** You'll grow pretty fast. Long story short, I don't have to tell you about the benefits of LLM-augmented synthetic data, richer high-quality data at scale on the tail queries, right?

**[13:20](https://www.youtube.com/watch?v=2vlCqD6igVA&t=800s)** Even on the tail queries and the tail items, and it's far lower cost and effort than is even possible with human annotation. So later, we also have a talk from Instacart who will tell us about how they use, uh, LLMs to improve their search and recommenda-- uh, their search system.

**[13:37](https://www.youtube.com/watch?v=2vlCqD6igVA&t=817s)** Now, the last thing I want to share is this challenge, whereby right now,

**[13:44](https://www.youtube.com/watch?v=2vlCqD6igVA&t=824s)** in a regular company, the system for ads, for recommendations, for search, they're all separate systems. And even for recommendations, the, the model for homepage recommendations, the model for item recommendations, the model for cart, uh, add to cart recommendations, the model for the thank you page recommendations, they may all be different models, right?

**[14:03](https://www.youtube.com/watch?v=2vlCqD6igVA&t=843s)** So you can imagine this, you're gonna have many, many models, but you gonna have-- well, leadership expects you to keep the same amount of headcount. So then how do you try to get around this, right?

**[14:13](https://www.youtube.com/watch?v=2vlCqD6igVA&t=853s)** You have duplicative engineering pipelines. There's a lot of maintenance costs. And improving one model doesn't naturally transfer to the improvement in another model.

**[14:22](https://www.youtube.com/watch?v=2vlCqD6igVA&t=862s)** So the solution for this is unified models, right? I mean, it works for vision. It works for language. So why not recommendation systems? And we've been doing this for a while.

**[14:30](https://www.youtube.com/watch?v=2vlCqD6igVA&t=870s)** This is not new. And aside, maybe the text is too small, but this is a tweet from Stripe whereby they built a transformer-based payments fraud model, right? Even for payments, the sequence of payments, you can build a foundation model, which is transformer-based.

**[14:49](https://www.youtube.com/watch?v=2vlCqD6igVA&t=889s)** So I wanna share an example of the unified ranker for search and RecSys at Netflix, right? The problem I mentioned, they have teams, they are building bespoke models for search, similar item rec-- similar video recommendations, and pre-query recommendations, like on the search page before you even enter a search query.

**[15:03](https://www.youtube.com/watch?v=2vlCqD6igVA&t=903s)** High operational costs, um, you know, missed opportunities from learning throughout. So their solution is a unified ranker, and they call it a unified contextual ranker, which is UniCoRn. So you can see over here, uh, at the bottom, that's the user foundation model.

**[15:18](https://www.youtube.com/watch?v=2vlCqD6igVA&t=918s)** And in it, you put in a user watch history. And then you also have the context and relevance model where, where, where you put in the context of the videos and what they've watched.

**[15:27](https://www.youtube.com/watch?v=2vlCqD6igVA&t=927s)** Now, the thing about this unified model is that it takes in unified input, right? So now if you are able to find a data schema where all your use cases and all your features can use the same input, you can adopt an approach like this, which is multi-- similar to multitask learning.

**[15:44](https://www.youtube.com/watch?v=2vlCqD6igVA&t=944s)** So the, the user in-- the input will be the user ID, the item ID, you know, the video or the drama or the series, the search query, if a search query exists, the country, and the task.

**[15:55](https://www.youtube.com/watch?v=2vlCqD6igVA&t=955s)** So of course, they have many different tasks. In this example, in the paper, they have three different tasks, uh, search, pre-query, and more like this. Now, what they did then was very smart imputation of missing items.

**[16:08](https://www.youtube.com/watch?v=2vlCqD6igVA&t=968s)** So for example, if you are doing an item-to-item recommendation, you're just done watching this video, you wanna recommend the next video, you will have no search query. How would you impute it?

**[16:17](https://www.youtube.com/watch?v=2vlCqD6igVA&t=977s)** Well, you just simply use the title of the current item and try to find similar items.

**[16:23](https://www.youtube.com/watch?v=2vlCqD6igVA&t=983s)** The outcome of this is that this unified model was able to match or exceed the metrics of their specialized models on multiple tasks.

**[16:31](https://www.youtube.com/watch?v=2vlCqD6igVA&t=991s)** Y-think about it. I mean, it, it doesn't seem very impressive, right? It may not seem very impressive. Match or exceed. It might seem we did all this work just to match.

**[16:39](https://www.youtube.com/watch?v=2vlCqD6igVA&t=999s)** But imagine unifying all of it, like removing the tech debt and building a better foundation for your future iterations. It's gonna make you iterate faster.

**[16:49](https://www.youtube.com/watch?v=2vlCqD6igVA&t=1009s)** The last example I wanna share with you is unified embeddings at Etsy. So you might think that embeddings are not very sexy, but this paper from E-Etsy is, is really, uh, outstanding in what they share in terms of model architecture as well as their system.

**[17:00](https://www.youtube.com/watch?v=2vlCqD6igVA&t=1020s)** So the problem they had was, how can you help users get better results from very specific queries or very broad queries? And if you know that Etsy inventory is constantly changing, uh, they, they, they don't have the, the same products all, all throughout, right?

**[17:14](https://www.youtube.com/watch?v=2vlCqD6igVA&t=1034s)** It's very home-homegrown. So now you might be querying for something like Mother's Day gift that would almost match very few items. I think very few items would have Mother's Day gift in their description or in their title, right?

**[17:26](https://www.youtube.com/watch?v=2vlCqD6igVA&t=1046s)** And you know, lexical embedding, the other problem is that knowledge-based embeddings, like lexical embedding retrieval, don't account for user preferences. So how do you try to address this?

**[17:37](https://www.youtube.com/watch?v=2vlCqD6igVA&t=1057s)** The problem-- the-- how they address this is with unified embedding and retrieval. So if you remember, at the start of my presentation, I talked about the Kuaishou two-tower model, right?

**[17:48](https://www.youtube.com/watch?v=2vlCqD6igVA&t=1068s)** There's the user tower, and then there's the item tower. We will see the same pattern again. Over here, you see the product tower, right? This is the product encoder.

**[17:56](https://www.youtube.com/watch?v=2vlCqD6igVA&t=1076s)** So how they encode the product is that they use T5 models for text embeddings, right? Text item descriptions, as well as a qur-query product log for s-- query embeddings.

**[18:06](https://www.youtube.com/watch?v=2vlCqD6igVA&t=1086s)** What was the query that was made, and what was the product that was eventually clicked or purchased?

**[18:11](https://www.youtube.com/watch?v=2vlCqD6igVA&t=1091s)** Then over here on the, on the left, you see the query encoder, which is the search query encoder. And they both share- Encoders for the tokens, which is actually a text tokens, the product category, which is a token of, a token of itself, and the user location.

**[18:27](https://www.youtube.com/watch?v=2vlCqD6igVA&t=1107s)** So what this means is that your, now your embedding is able to match user to the location of the product itself.

**[18:33](https://www.youtube.com/watch?v=2vlCqD6igVA&t=1113s)** And then of course, to personalize this, they encode the user preferences via the query user scalar fac- features at the bottom. Essentially, what were the queries that the user searched for?

**[18:42](https://www.youtube.com/watch?v=2vlCqD6igVA&t=1122s)** What, what did they buy previously? All their preferences. Now, this is... They also shared their system architecture. And over here, this is the product encoder from the previous slide and the query encoder from the previous slide.

**[18:53](https://www.youtube.com/watch?v=2vlCqD6igVA&t=1133s)** But what's very interesting here is that they added a quality vector because they wanted to ensure that whatever was searched and retrieved was actually of good quality in terms of ratings, uh, freshness, and conversion rate.

**[19:07](https://www.youtube.com/watch?v=2vlCqD6igVA&t=1147s)** And you know, what they did is they just simply concatenated this quality vector to the product embedding vector.

**[19:13](https://www.youtube.com/watch?v=2vlCqD6igVA&t=1153s)** But when you do that for the query vector, you have to, you have to expand the product vector by the same dimension so that you can do a dot product or cosine similarity.

**[19:21](https://www.youtube.com/watch?v=2vlCqD6igVA&t=1161s)** So essentially, they just slapped on a constant vector, uh, for the query embedding, and it just worked.

**[19:27](https://www.youtube.com/watch?v=2vlCqD6igVA&t=1167s)** The result, two point six percent increase in conversion across the entire site. That's quite crazy. Um, and more than five percent increase in search purchases. If you search for something, the purchase rate increases by five percent.

**[19:39](https://www.youtube.com/watch?v=2vlCqD6igVA&t=1179s)** Um, this is very, very... These are very, very, very good results for e-commerce. Um, so the benefits of, uh, unified models, you simplify the system. Uh, you-- Whatever you build to improve one side of the tower, uh, im-improve your model, your new unified model, also improves other use cases that use these unified models.

**[20:00](https://www.youtube.com/watch?v=2vlCqD6igVA&t=1200s)** That said, there may also be the alignment tax. You, you, you may find that when you try to build this, try to compress all 12 use cases into a single unified model, you may need to split it up into maybe two or three separate unified models because that's just the alignment tax.

**[20:12](https://www.youtube.com/watch?v=2vlCqD6igVA&t=1212s)** Where trying to get better at one task, actually makes the other task worse.

**[20:16](https://www.youtube.com/watch?v=2vlCqD6igVA&t=1216s)** We have a talk from, uh, LinkedIn in the, in this afternoon's, in this afternoon block, the last talk of the block. And then we also have a talk from Netflix, uh, which will be sharing about their unified model at the start of the next block.

**[20:29](https://www.youtube.com/watch?v=2vlCqD6igVA&t=1229s)** All right. The three takeaways I have for you,

**[20:32](https://www.youtube.com/watch?v=2vlCqD6igVA&t=1232s)** think about it, consider it, semantic IDs, data augmentation, and unified models. Um, and of course, do stay, stay tuned for the rest of the track, uh, for the rest of the talks in this track.

**[20:44](https://www.youtube.com/watch?v=2vlCqD6igVA&t=1244s)** Okay, that's it. Thank you. [audience applauding] [upbeat music]
