---
title: "LLM Scientific Reasoning: How to Make AI Capable of Nobel Prize Discoveries: Hubert Misztela"
video_id: "gbM7k3NauNI"
url: "https://www.youtube.com/watch?v=gbM7k3NauNI"
upload_date: "2024-09-23"
date_precision: "exact"
duration: "20:00"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3381
---

# LLM Scientific Reasoning: How to Make AI Capable of Nobel Prize Discoveries: Hubert Misztela

[Watch on YouTube](https://www.youtube.com/watch?v=gbM7k3NauNI) · uploaded 2024-09-23 · 20:00 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/gbM7k3NauNI-llm-scientific-reasoning-make-ai-capable-nobel))

## Transcript

**[00:00](https://www.youtube.com/watch?v=gbM7k3NauNI&t=0s)** [upbeat music] Hello, everyone. Um, there's a lot of interesting talks, so, so thank you for being here.

**[00:18](https://www.youtube.com/watch?v=gbM7k3NauNI&t=18s)** Um, my name is Hubert. Uh, I work for pharma, uh, Novartis. On a daily basis, I work on, uh, designing of small molecules with generative AI, so designing, designing small graphs which would try to fit our d- uh, fix our diseases, cure.

**[00:34](https://www.youtube.com/watch?v=gbM7k3NauNI&t=34s)** Um, but today I would like to talk about, um, scientific reasoning, scientific discoveries, um, specifically how to use LLMs for that. And this is a joint work with my colleague Derek Lowe, who's a medicinal chemist.

**[00:47](https://www.youtube.com/watch?v=gbM7k3NauNI&t=47s)** You might know it-- know him if you are, uh, interested in drug design.

**[00:52](https://www.youtube.com/watch?v=gbM7k3NauNI&t=52s)** So today, I'm gonna talk about a few things, right? Probably I'm gonna leave you with more questions than responses and more problems than solutions, but I think it's worthwhile.

**[01:01](https://www.youtube.com/watch?v=gbM7k3NauNI&t=61s)** Um, so first I'm, I'm gonna show you an interesting paradox in biology which led to a Nobel Prize discovery. Then I'm gonna be talking about, uh, reasoning with RAGs.

**[01:12](https://www.youtube.com/watch?v=gbM7k3NauNI&t=72s)** And you've seen many different themes of RAGs and agentic, uh, RAGs during this conference, so I think it's, it's fitting really nicely to all of the, um, the other dov- topics.

**[01:23](https://www.youtube.com/watch?v=gbM7k3NauNI&t=83s)** Um, scientific discovery framework, which is how we can really build something, how we can build a, the system, or RAG specifically, which would help us in those scientific discoveries.

**[01:33](https://www.youtube.com/watch?v=gbM7k3NauNI&t=93s)** And in the end, I will show you a few, a few, um, uh, examples of the experiments. Okay. I think this is doesn't working. Yeah. So back in 1990s, early '90s, um, scientists were trying to improve, uh, color of the flowers, petunia flowers.

**[01:51](https://www.youtube.com/watch?v=gbM7k3NauNI&t=111s)** You know, this is what you do when you're a scientist. So they were trying to, um, overexpress the specific gene. So they wanted to get a color stronger. But what they get, they get the color flipped, which was really surprising.

**[02:05](https://www.youtube.com/watch?v=gbM7k3NauNI&t=125s)** Nobody really knew what was happening and why, why would th- was this happening, right? And this kind of, um, results they were getting, biologists were getting from different subdomains of biology.

**[02:14](https://www.youtube.com/watch?v=gbM7k3NauNI&t=134s)** I'm not gonna get into the details. I'm not a biologist. I'm a computer scientist, so I'm gonna save you all of that. But the interesting thing here is that there were three different, uh, set of results, set of experiments from different subdomains, even with different names.

**[02:30](https://www.youtube.com/watch?v=gbM7k3NauNI&t=150s)** Everybody knew it was related to some-something was messing with, with genes, but nobody knew why, right? So these three things, only after eight years, more or less, um, has been resolved, these three phenomena.

**[02:44](https://www.youtube.com/watch?v=gbM7k3NauNI&t=164s)** And this, this is what led to, to a Nobel Prize, uh, in biology, right? Uh, in medicine. And, um, so the question is:

**[02:55](https://www.youtube.com/watch?v=gbM7k3NauNI&t=175s)** Can we really use LLMs to speed this up, right? It took eight years. There might be something in the literature which could maybe give a hint of how we can go faster, right?

**[03:05](https://www.youtube.com/watch?v=gbM7k3NauNI&t=185s)** And the question is: What are the underlying causes, or what might be the underlying causes of these three phenomena, right? And now you're all thinking, "Okay, let's run the RAG.

**[03:14](https://www.youtube.com/watch?v=gbM7k3NauNI&t=194s)** Let's ask, ask the question. Probably it's gonna, it's gonna get it quite quickly," right?

**[03:19](https://www.youtube.com/watch?v=gbM7k3NauNI&t=199s)** Let's pause for a second and try to think how we can set this up and try to ex-experiment. But before it, um... Okay. We all know what, what RAG is, naive RAG is.

**[03:30](https://www.youtube.com/watch?v=gbM7k3NauNI&t=210s)** We have a question. We process the question. We process previously before, uh, the data. We represent both of them in a given latent space. We, we do some kind of retrieval over the embeddings, and you get the response.

**[03:43](https://www.youtube.com/watch?v=gbM7k3NauNI&t=223s)** And there is a lot of, a lot of different tricks. I, I wanted to show you just a b-bunch of them because these tricks, like HyDE, for example, or, or ranking, um, or document indexing, are things relating to different pieces of RAG pipeline, and they are all for different purposes, slightly different purposes, right?

**[04:03](https://www.youtube.com/watch?v=gbM7k3NauNI&t=243s)** They might m- try to, try to fix the problem of matching between the question and answer. They might try to, uh, fix the problem of the, the right retrieval of the top documents or top chunks, and so on.

**[04:16](https://www.youtube.com/watch?v=gbM7k3NauNI&t=256s)** But the problem is, if LLMs, and this is really interesting paper, if LLMs, and we know that, cannot respond a little bit, little bit more, more catchy questions, right?

**[04:29](https://www.youtube.com/watch?v=gbM7k3NauNI&t=269s)** A little bit more, more convoluted questions, how we can expect that LLMs would s- understand the question and then on top of that, uh, give us the right, uh, right response with the RAG, right?

**[04:41](https://www.youtube.com/watch?v=gbM7k3NauNI&t=281s)** So we are, we are trying to run before we crawl.

**[04:46](https://www.youtube.com/watch?v=gbM7k3NauNI&t=286s)** So I was thinking about it and, and, um, when you look at the literature, the papers, and at the solutions during this conference, you're gonna realize there is, there are themes kind of repeatedly referring to something which is happening before the retrieval.

**[05:04](https://www.youtube.com/watch?v=gbM7k3NauNI&t=304s)** And one example of, of reasoning before the retrieval

**[05:10](https://www.youtube.com/watch?v=gbM7k3NauNI&t=310s)** is, uh, is, is routing. Routing, which we have in agentic flows, is really the idea of doing something with the question because we cannot throw it at, at, at, at the embeddings and just get the response, right?

**[05:22](https://www.youtube.com/watch?v=gbM7k3NauNI&t=322s)** So you... I-I'm re- I'm, I'm, I'm naming it r-reasoning for, for a purpose, and you're gonna, you're gonna understand it in, in a few slides, right? So you need to understand a little bit more, we need to understand a little bit more what's the question about, right?

**[05:37](https://www.youtube.com/watch?v=gbM7k3NauNI&t=337s)** And on the other hand, not only with the question because we also try to, um, do something with the data, right? So GraphRAG or a GraphReader, very interesting papers.

**[05:52](https://www.youtube.com/watch?v=gbM7k3NauNI&t=352s)** If you look at them, you're gonna, you're gonna see that they are trying to represent the knowledge from the, from these documents in a little bit different way, specifically about the, uh, with graphs.

**[06:01](https://www.youtube.com/watch?v=gbM7k3NauNI&t=361s)** You might use different representations in many different ways, but the point is

**[06:06](https://www.youtube.com/watch?v=gbM7k3NauNI&t=366s)** We are doing something before the retrieval, which really is a reasoning to deal with the more semantically complex question.

**[06:15](https://www.youtube.com/watch?v=gbM7k3NauNI&t=375s)** The reasoning after the retrieval usually hap- usually is done by, by, uh, delegated to LLM, right? Because this is all about LLMs, but it, that doesn't have to be the case.

**[06:27](https://www.youtube.com/watch?v=gbM7k3NauNI&t=387s)** Um, so the point here really is that, uh, between more convoluted the semantics of the question, um,

**[06:37](https://www.youtube.com/watch?v=gbM7k3NauNI&t=397s)** the mo- the harder it's gonna be for your standard RAG without those reasoning steps. So you probably wanna, want, you wanna try to add these reasoning steps before it, and I'm gonna show you some experiments with that.

**[06:47](https://www.youtube.com/watch?v=gbM7k3NauNI&t=407s)** Um, and small by the way is that, um, as I was saying, I work on a little bit different, um, flavor of, of, of AI, right? Which is generative, but for graphs.

**[07:00](https://www.youtube.com/watch?v=gbM7k3NauNI&t=420s)** So kind of old style, encoder-decoder, variational autoencoder, you have a latent space, and you navigate that.

**[07:06](https://www.youtube.com/watch?v=gbM7k3NauNI&t=426s)** So when I saw this thing which I draw, which is reasoning, embedding,

**[07:12](https://www.youtube.com/watch?v=gbM7k3NauNI&t=432s)** uh, retrieval, and then again reasoning, I realized that this is very similar to what we do in... It, it's very well known, uh, pipeline in chemistry, where you take a dataset, which in that case are molecules.

**[07:27](https://www.youtube.com/watch?v=gbM7k3NauNI&t=447s)** You represent them in the latent space, which are embeddings effectively, and then you navigate the embeddings to optimize for that. So for gi- for a given purpose. So you have the latent space, and you wanna extract the, the points which are the most interesting for your purpose, right?

**[07:42](https://www.youtube.com/watch?v=gbM7k3NauNI&t=462s)** So in our case, we are trying to extract the embeddings which are the most similar to the question, right? So we do simple similarity. But in other domains, like chemistry, we run optimization over that latent space, and this is type of a, type o- type of reasoning really, right?

**[07:57](https://www.youtube.com/watch?v=gbM7k3NauNI&t=477s)** So I was like, "Aha, okay." So kind of common theme is appearing here.

**[08:05](https://www.youtube.com/watch?v=gbM7k3NauNI&t=485s)** Now the question is, do you really know, do you really need it? How do I know if my question is complex or not? So, um, we all know needle-in-a-haystack, right?

**[08:17](https://www.youtube.com/watch?v=gbM7k3NauNI&t=497s)** Um, test or experiment or benchmark. So I'm not, I'm, I'm not gonna be focusing on that too much, so let me go quite quickly. We know, like, find the perfect ingredient, uh, uh, the, the ingredient to build the perfect pizza, right?

**[08:33](https://www.youtube.com/watch?v=gbM7k3NauNI&t=513s)** And a little bit extended version of that is multi, uh, multi-needle-in-haystack, uh, discussed yesterday on one of the tracks as well, right? So

**[08:44](https://www.youtube.com/watch?v=gbM7k3NauNI&t=524s)** when you think about it, this is not only about the response which you're gonna get, but this is also about the question, and really relationship between the question and the response.

**[08:54](https://www.youtube.com/watch?v=gbM7k3NauNI&t=534s)** And as I was saying, between more convoluted semantically the question is, the harder it's gonna be. So how we can generalize it? And I was thinking about databases, right?

**[09:03](https://www.youtube.com/watch?v=gbM7k3NauNI&t=543s)** I'm an engineer, so one needle, one response, or one, one, one, one, uh, concept, one piece of information is like one-to-one relationship, like in databases. Then you have one to n, and then appeared to my head that, okay, if I have a few concepts put together in one question, this is the multi,

**[09:27](https://www.youtube.com/watch?v=gbM7k3NauNI&t=567s)** uh, th- this is a multi, multi thing versus finding one, one needle. And then you can extend it still to a few concepts hidden in a few chunks of the document.

**[09:35](https://www.youtube.com/watch?v=gbM7k3NauNI&t=575s)** So really, you, you need to do a little bit more. You already see that, okay, you need to pass somehow the, the, the complexity of the question so that you can get the right embeddings extracted.

**[09:48](https://www.youtube.com/watch?v=gbM7k3NauNI&t=588s)** And this is what, what kind of, um, triggers your reasoning. If you have a few concepts in the question, you probably need the reasoning before the retrieval so that you know what to retrieve and how to do it. [clears throat]

**[10:02](https://www.youtube.com/watch?v=gbM7k3NauNI&t=602s)** Sorry. So I was, uh, I was mentioning reasoning, right? So what, what reasoning really is, and there are many, uh, views on that because, for example, we use chain of thought as a, as a type of reasoning, right?

**[10:15](https://www.youtube.com/watch?v=gbM7k3NauNI&t=615s)** But I'm thinking about reasoning as processing information in some logical way, right? So we all know how we can do the, uh, do the aggregation, how we can do simple arithmetic over, over the data.

**[10:27](https://www.youtube.com/watch?v=gbM7k3NauNI&t=627s)** You, you... We al- we also know what's logical reasoning, right? Um, so there's also causal reasoning. If you extract specific entities from the data and causal relationships between them, you might ask LLM, "Okay, what, what more you can hypothesize about this data, or more, what more y- maybe you can deduce?"

**[10:45](https://www.youtube.com/watch?v=gbM7k3NauNI&t=645s)** Right? And there are papers about it, and this, this kind of starts working. Then you have algorithmic reasoning, which I mentioned before. Um, you have also probabilistic reasoning, so we ex- we were trying to, to, to make LLMs reason in a probabilistic fashion, right, like a Bayesian inference.

**[11:02](https://www.youtube.com/watch?v=gbM7k3NauNI&t=662s)** There's also structured way of reasoning. This is a little bit different from causal because you might have a structure, and you can expect some kind of compositionality over, over that, that structure, right?

**[11:12](https://www.youtube.com/watch?v=gbM7k3NauNI&t=672s)** So, um, and there's also, of course, uh, ARC

**[11:17](https://www.youtube.com/watch?v=gbM7k3NauNI&t=677s)** Kaggle competition, uh, recently released with one million dollar prize for closer getting to, to AGI, right? This is reasoning over, over, over geometry. This is... Th- that's why it's so challenging because this is not typical type of reasoning, right?

**[11:32](https://www.youtube.com/watch?v=gbM7k3NauNI&t=692s)** So why am I saying this? Because usually what we do, we try to ex- we, we expect LLMs to perform all of these reasoning well, all of these reasonings well.

**[11:46](https://www.youtube.com/watch?v=gbM7k3NauNI&t=706s)** And do we really need LLM for that? Probably yes or maybe not, but you can also delegate these, these reasoning types to specific tools which are specialist in that.

**[11:57](https://www.youtube.com/watch?v=gbM7k3NauNI&t=717s)** So you can do causal inference with, with libraries for, for causal inference. You can do, uh, algorithmic reasoning with specific Python, right? That's why we have a REPL as a, as a tool, right, attached to, to your, to your agent so that you can generate the code, and this is, this is kind of algorithmic reasoning, right?

**[12:16](https://www.youtube.com/watch?v=gbM7k3NauNI&t=736s)** So let's, let's try to, um, come back to the problem and think how we, how we can solve it really, right? So we wanna find the cause of these three phenomenas, and we define the type of reasoning, the type of re-retrieval, which is the relation between question and, and, and an answer.

**[12:33](https://www.youtube.com/watch?v=gbM7k3NauNI&t=753s)** And the particularities in our case are also that

**[12:36](https://www.youtube.com/watch?v=gbM7k3NauNI&t=756s)** we are not pre... We don't wanna build a RAG to respond to many different questions over a specific data set, but we want to respond to only one question, right?

**[12:46](https://www.youtube.com/watch?v=gbM7k3NauNI&t=766s)** This... and this is the question. We want to respond this really one question, and we wanna process our data set as many times as we possibly can so that we extract all of the relevant themes in that.

**[12:57](https://www.youtube.com/watch?v=gbM7k3NauNI&t=777s)** So but the trick here is that LLMs during training have seen Wiki-Wikipedia, so they know about this problem in RNA interference because it happened in 1998. So we need the groundedness, right?

**[13:10](https://www.youtube.com/watch?v=gbM7k3NauNI&t=790s)** And this is another aspect of it. Um, so when you think about different methods and where you are in your specific use case in the computational efficiency versus ground-groundedness, uh, you'll...

**[13:22](https://www.youtube.com/watch?v=gbM7k3NauNI&t=802s)** you immediately see, okay, which approaches might be more suitable for, for my case. And as, as I'm gonna show you later on, um, uh, relevance classifier is one of the main things which we use because we can process all of, all of the data set.

**[13:36](https://www.youtube.com/watch?v=gbM7k3NauNI&t=816s)** Um, so overall, um, designing choices, uh, you can see here, and th-this depends usually upon your specific question you have, the reasoning you're, you, you, you need, the relationship between question and answering, and another aspect like, like groundedness versus efficiency.

**[13:56](https://www.youtube.com/watch?v=gbM7k3NauNI&t=836s)** Um, so when we have, when we have defined what type of question it is, so how we really wanna test whether our solution is capable of doing this kind of discovery, right?

**[14:08](https://www.youtube.com/watch?v=gbM7k3NauNI&t=848s)** So you state the question, you define the, the type of question, but then you need to do the knowledge cutoff, which is basically you need to remove from the LLM the knowledge about the discovery.

**[14:17](https://www.youtube.com/watch?v=gbM7k3NauNI&t=857s)** So what we do, we use RAG, and in that RAG we have only the, the, the, the scientific papers from before the discovery, right? So that it doesn't cheat.

**[14:27](https://www.youtube.com/watch?v=gbM7k3NauNI&t=867s)** So we, we present it in, in the state of the situation which was before the discovery, so that it can... we can simulate that situation, right? And this is kind of a training.

**[14:38](https://www.youtube.com/watch?v=gbM7k3NauNI&t=878s)** You can think about it as a agent training in that specific... in, on that specific scientific problem, on that specific data set, and the over-overarching goal is to, uh, have a system which would be able to make those discoveries on many different scientific problems and applying this, the same, the same scheme.

**[14:59](https://www.youtube.com/watch?v=gbM7k3NauNI&t=899s)** Um, now the question is, how, how do we define the, the, the success of, of, of, uh, this experiment? So the first level of success would be, okay, find some hypothesis or what we, what we really know from this data set, data set, right?

**[15:14](https://www.youtube.com/watch?v=gbM7k3NauNI&t=914s)** So it's not that we are asking specific question. We want RAG to extract, okay, what do you know about this specific... a-anything related really to that problem.

**[15:24](https://www.youtube.com/watch?v=gbM7k3NauNI&t=924s)** And, uh, don't read the text. Forgive me the amount of text on, on these slides. Um, but look at the graph, right? So we want RAG to find those relationships between different facts in our data set.

**[15:37](https://www.youtube.com/watch?v=gbM7k3NauNI&t=937s)** Then the next level would be to find, like, less obvious links because you remember there were three different subdomains of biology, right? So the, the, the, those, those linkages are not obvious.

**[15:48](https://www.youtube.com/watch?v=gbM7k3NauNI&t=948s)** So we wanted to get little bit, little bit further. Ideally, if it's exhaustive, so finding all of the facts from the data set, right? And the next level would be doing new hy- making new hypothesis, right?

**[16:02](https://www.youtube.com/watch?v=gbM7k3NauNI&t=962s)** Which would be, okay, if I see this, I can go maybe one step further and hypothe-hypothesize about a, a new, new relationship. And the i-ideal situation or, like, the, the, the high level of success, I'm not expecting to, to have this anytime soon, otherwise we're gonna meet in Sweden.

**[16:19](https://www.youtube.com/watch?v=gbM7k3NauNI&t=979s)** But, uh, this is really about finding not only what can be, uh, what, what is related between, between the, those different facts in the literature, but also explaining how that happens.

**[16:29](https://www.youtube.com/watch?v=gbM7k3NauNI&t=989s)** And the interesting thing is that when the discovery happened made by humans, we didn't know how it was happening. We know what was happening, but we didn't know how.

**[16:39](https://www.youtube.com/watch?v=gbM7k3NauNI&t=999s)** Okay, so the last part, I'm gonna go quite quickly because I have just, uh, less than two minutes. So the naive RAG we all know. Uh, I'm gonna show a very, very, very nice trick, which is not very prevalent actually, because when you have, uh, the, the, the, the, the, the distances, similarities between the question embedding and

**[16:58](https://www.youtube.com/watch?v=gbM7k3NauNI&t=1018s)** the, the embedding in your database, um, you might ask yourself, of course, how many embeddings are... how many chunks are, are enough, right, really? But you can do it...

**[17:06](https://www.youtube.com/watch?v=gbM7k3NauNI&t=1026s)** think about it mathematically, because if you, if you see those distances, you can calculate the variances within the different clusters of those, uh, embeddings and between them. So this is called, uh, Jenks natural breaks.

**[17:21](https://www.youtube.com/watch?v=gbM7k3NauNI&t=1041s)** Very simple thing to do, and you can extract the top, top cluster, which would be kind of representing, uh, the lowest variance between, between the chunks extracted. So they are kind of, uh, telling you the, the probably, the, the...

**[17:34](https://www.youtube.com/watch?v=gbM7k3NauNI&t=1054s)** giving you the most information, right? Um, uh, there is a snippet how you can do it. Um, I'm gonna go quite quickly. In this case, w- we got, uh, we didn't get the ground as well because it, it was, uh, using the knowledge from, from after the discovery, so we need to, uh, make the, the prompt stronger,

**[17:53](https://www.youtube.com/watch?v=gbM7k3NauNI&t=1073s)** right? So we call it strict prompting, and then it, and it, and it got m- uh, better, right? And then what we do, we did the relevance classifier, which is really passing all of the chunks in, in our data set through the LLM and asking whether this is relevant to our problem.

**[18:08](https://www.youtube.com/watch?v=gbM7k3NauNI&t=1088s)** Unfortunately, that wasn't very much, uh, informative because it was kind of redundant to distance of the, from the embeddings, right? There was a discussion yesterday about it. But when we, when we, uh, did the, um, the analysis of how relevant, um, each paper is in the context of, uh, hypothesis advancing, so we, we built a more sophisticated

**[18:30](https://www.youtube.com/watch?v=gbM7k3NauNI&t=1110s)** prompt and thinking about, little bit more about the scientist. This is when we got, uh, the hypothesis a little bit further, right? So it, it found us all of the hypothesis in the literature related to DNA, but one to the RNA, and this is the right one, right?

**[18:44](https://www.youtube.com/watch?v=gbM7k3NauNI&t=1124s)** So we see already that it's going in the right direction. I'm gonna skip it in the interest of time. You're gonna have access to it. So my point here is when we started doing this reasoning over the question and the database before the retrieval, we started getting, uh, closer to the results, which are ground truth results without

**[19:00](https://www.youtube.com/watch?v=gbM7k3NauNI&t=1140s)** cheating. Um, so the conclusion is scientific discovery requires, uh, solving harder, uh, than simple Q&A problems. Knowing your problem can help define more efficient RAG architecture. Needle-in-a-haystack might be generalized.

**[19:13](https://www.youtube.com/watch?v=gbM7k3NauNI&t=1153s)** I'm not saying that this is, like, the best way of doing it, but this is already you see something new and interesting. And harder problems might need, uh, reasoning, right?

**[19:21](https://www.youtube.com/watch?v=gbM7k3NauNI&t=1161s)** And of course, you cannot forget about the brut-brute force because if you have the use case where you can do it,

**[19:29](https://www.youtube.com/watch?v=gbM7k3NauNI&t=1169s)** check your, check your LLM. Maybe it's gonna, it's gonna do better than the distance embeddings.

**[19:35](https://www.youtube.com/watch?v=gbM7k3NauNI&t=1175s)** Um, so thank you very much. Uh, forgive me rushing. [audience applauding]

**[19:40](https://www.youtube.com/watch?v=gbM7k3NauNI&t=1180s)** I hope this was helpful. [upbeat music]
