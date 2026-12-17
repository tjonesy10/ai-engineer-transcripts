---
title: "Navigating RAG Optimization with an Evaluation Driven Compass: Atita Arora and Deanna Emery"
video_id: "DId2KP8Ykz4"
url: "https://www.youtube.com/watch?v=DId2KP8Ykz4"
upload_date: "2024-11-12"
date_precision: "exact"
duration: "18:14"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2866
---

# Navigating RAG Optimization with an Evaluation Driven Compass: Atita Arora and Deanna Emery

[Watch on YouTube](https://www.youtube.com/watch?v=DId2KP8Ykz4) · uploaded 2024-11-12 · 18:14 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/DId2KP8Ykz4-navigating-rag-optimization-evaluation-driven))

## Transcript

**[00:00](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=0s)** [on-hold music] Hello, everyone. Welcome to our talk.

**[00:15](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=15s)** Uh, my name is Atita, and I work as a solution architect, uh, at Q- uh, Qdrant. And, um-

**[00:21](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=21s)** I am-

**[00:21](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=21s)** Together with me, I have, uh, Deanna.

**[00:23](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=23s)** I'm Deanna Emery, and I'm founding AI researcher at Quotient AI.

**[00:26](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=26s)** Cool. So we would be talking about navigating RAG optimization with an evaluation-driven compass. So I think the track is about RAG, so let's, uh, talk and extend what we already know and what we've already seen so far.

**[00:40](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=40s)** So in this talk today, we will be discussing some of the key essential topics for anyone interested in building or productionizing the most popular implementation of generative AI, that is RAG, Retrieval-Augmented Generation.

**[00:53](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=53s)** Uh, in simple terms, RAG combines the capabilities of, uh, searching and retrieving through the vast amount of information stored in knowledge source, um, usually a vector database. Um, and then we use this information to generate relevant and coherent responses, leveraging the capabilities of a large language model.

**[01:13](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=73s)** We will be talking through the known challenges of this approach, and, uh, how can you combat, uh, them by adopting an evaluation-based, uh, optimization techniques to get the desired results.

**[01:23](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=83s)** So without further ado, let's get started. So yeah, as, uh, simple as it's, uh, defined, RAG can be implemented in many different ways, as we can see on the slide.

**[01:34](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=94s)** Apologies for the busy slide, as I wanted to cover all the aspects of how, um, RAG can be implemented. And, uh, we will be starting with the simplest one, the naive RAG.

**[01:43](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=103s)** This, uh, involves three key steps. First, we split the documents, uh, using the specific chunking strategy. Next, we process the document embedding and store them into a vector database.

**[01:55](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=115s)** For each user query, we then retrieve the most relevant document chunks based on our retrieval strategy. Finally, we add these retrieved chunks to our prompt to generate an answer using a chosen LLM.

**[02:08](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=128s)** Advanced versions involve enhancement to user queries, such as, um, query expansion or rewriting, and, uh, post-retrieval treatments like, um, result re-ranking or fusion. The further advanced version of, uh, RAG includes, uh, query routing, um, to task-based, uh, agents and self-improvement modules like DSPy.

**[02:31](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=151s)** However, there's one tool that is common in all these implementations if you notice, no matter if you want to build a naive or agentic RAG, and that is a vector database.

**[02:40](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=160s)** One of the most common use cases for building RAG is for knowledge management. There are aspects like retrieval performance, scalability to support large data volume, and resource optimization are paramount.

**[02:54](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=174s)** Speaking of vector database, Qdrant is open source, uh, vector search database built on Rust and, uh, is purpose-built to support your generative AI applications built on large scale of data.

**[03:06](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=186s)** If you haven't already checked out, uh, please do check out.

**[03:10](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=190s)** So coming back to our topic, it is, uh, worth to understand and acknowledge, um, the challenges that come along with all the goodness of RAG. I'm repurposing our naive RAG, uh, architecture to highlight common possible issues on each level.

**[03:22](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=202s)** After all, the first step to solving any problem is to recognize there is one. To begin with, during the data processing stage, we could have, um, issues with, uh, information missing from our dataset or information that fails to get extracted from our source of information.

**[03:38](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=218s)** This would result in incorrect and incomplete responses. On data ingestion, there is a constant battle to determine the optimum chunking strategy, along with determining a suitable embedding model that basically understands the specificity and jargons, uh, used in your dataset.

**[03:55](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=235s)** Information retrieval itself is quite interesting and a very evol-- ever-evolving, uh, field. Having spent seventeen years in, uh, the space myself, I can probably say that, um, relevancy is an unsolved problem.

**[04:08](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=248s)** So the challenge with determining relevant documents, retrieval size or retrieval window, if you may call it, and the order of documents is unskippable. Response generation can face challenges such as incorrect and incomplete answers due to all the previously mentioned issues, and the issues of straying from the provided context.

**[04:29](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=269s)** To add, our query is also vulnerable to ambiguous or vague, uh, questions. There are certainly other challenges like generating coherent responses, maintaining user conversations, scaling a RAG for hundred or thousands of concurrent users, along with data security and compliance issues.

**[04:47](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=287s)** So looks like RAG isn't really a piece of cake after all. Fortunately, as for, like, the challenges, we have plenty of improvement techniques as well for the RAG. Let's look at them next.

**[04:58](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=298s)** So we saw challenges zooming into data quality, data that missed to get extracted. After all, the foundation of great responses is, uh, it lies in the richness and, uh, accuracy of its, uh, information or context in case of RAG, which can be controlled through adopting data cleaning and advanced data extraction methodologies.

**[05:17](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=317s)** It is not a bad idea to use a general purpose embedding model to begin with, but for added improvements, it would be a good idea to use an embedding model that comprehends the terminologies of your domain.

**[05:28](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=328s)** Metadata. It is a very versatile feature that can help you retrieve, um, um, uh, your, um, added, um, understanding of your documents and, uh, improving your retrieval. Plus, leveraging the metadata filtering during the retrieval, it can also help you out with filtering out the irrelevant documents.

**[05:45](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=345s)** So it is also probably a good idea to invest your, uh, time into determining and improving your chunking strategy, which we spoke about earlier. Sometimes just by reducing the chunk size or adding semantic chunking can work wonders.

**[05:57](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=357s)** We would be seeing that also when Deanna walks us through all the experimentation. So we have been aware of Lost in the Middle problem, and this is where it may be a good idea to determine an apt context size needed for your RAG to generate a helpful response.

**[06:12](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=372s)** Also, using suitable indexing algorithms like HNSW, BM25, or even graphs, they can do wonders.

**[06:20](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=380s)** Talking about suitable context size also prioritizes the document re-ranking as one of the key improvement parameters to ensure the most relevant documents, uh, that are provided in the context for LLM to generate a helpful response.

**[06:34](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=394s)** With LLMs in the picture, we cannot, um, overlook the difference a good prompt or thinking about questions as a chain of thought can make to the progress of-- process of, uh, response generation.

**[06:46](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=406s)** Semantic understanding is clearly desired. We know that, uh, text search alone doesn't works. But if the dataset has the requirement for the exact matches, it may be worth exploring dense as well as sparse vectors, and you can do that on one or many fields.

**[07:01](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=421s)** Similar to the embedding model, it may be worth switching and experimenting with different LLMs as well to ensure that, uh, the desired response is generated. And lastly, for better handling of task-driven, uh, user queries, such as fetching specific information or using custom data, it is beneficial to address these, uh, challenges using agents, which are well-suited for the

**[07:21](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=441s)** job. So with so many different levers to tweak in RAG pipeline, it's hard to know what's going wrong, what to change, where to start. This is why evaluation is very important.

**[07:33](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=453s)** Without an evaluation-based guided flow, it is difficult to accurately measure progress and ensure optimal performance. Evaluation also helps you to iteratively refine applications, making informed decisions, and ultimately achieve goals more effectively.

**[07:48](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=468s)** So on that topic, I would like to welcome Deanna, who's gonna basically walk us through how we did this, uh, experimentation.

**[07:55](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=475s)** Uh, thanks, Atita, for the perfect setup. [laughs] [audience applauding] Um, so this is where Quotient comes in, and I'm going to steal that from you. Thank you. Um, so because the quality of RAG is so dependent on the underlying documents, a thorough evaluation of a RAG system has to be customized to suit that specific domain and dataset.

**[08:19](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=499s)** Um, so Quotient's evaluation solution fills this need by enabling developers to measure the effectiveness of their LLM products accurately. Quotient's platform accelerates the experimentation process. With an evaluation dataset that contains realistic examples of inputs and expected outputs for your AI solution, you can quickly experiment and iterate to optimize

**[08:44](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=524s)** your RAG solutions. And if you don't have an evaluation dataset, don't worry. Uh, Quotient can help you get started by generating one for you, and you can hear more from us on this at the AI, SIISL, and Waves meetup on Friday.

**[09:00](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=540s)** So how does this work in practice? Once you have your Qdrant vector database set up, you can populate your evaluation dataset by submitting queries to return the contexts for the LLM.

**[09:12](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=552s)** You can then submit your evaluation dataset to Quotient, which handles the full orchestration, including the prompt formatting, execution of LLMs, and the metric computations.

**[09:23](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=563s)** So to see it in action, we've put together a demo walkthrough where we'll show you a workflow for making evaluation-informed changes to optimize your RAG system using Quotient and Qdrant.

**[09:36](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=576s)** For the sake of time, we've executed the notebook ahead of time, and we'll be walking you through the code outputs. And if you scare-- scan the QR code here, you can find the notebook on GitHub.

**[09:46](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=586s)** In this demo, we are building a RAG solution for question answering on Qdrant's documentation, and this will help enable Qdrant users to get help quickly.

**[09:59](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=599s)** So before we can begin evaluation, it's important to take a step back and consider what we're optimizing for. Given this use case, it's generally important to get helpful answers to the questions, but it's perhaps more important that the answers do not contain any inaccurate information that could misguide users.

**[10:17](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=617s)** And so in other words, we want to minimize hallucinations. And with that in mind, we will be looking at the following metrics shown here with a focus on faithfulness.

**[10:27](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=627s)** Uh, the first two metrics are both focused on measuring the quality of the retrieval side of RAG. Context relevance tells us whether the necessary information to answer the question is in the retrieved documents.

**[10:39](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=639s)** Chunk relevance tells us how much of the information retrieved is actually useful for answering the question versus just noise. Faithfulness is our hallucination metric. And, and then because be-- the focus of this talk is going to be optimizing the retrieval side of RAG, we're sticking to some of the more general text quality metrics here.

**[11:01](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=661s)** So when we're first getting started, we want to consider a simple naive RAG implementation to help us better optimize the data processing and vector database setup. So we start off by choosing a reasonable embedding model and chunking parameters, retrieval window, and the Mistral Instruct model.

**[11:21](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=681s)** And then to see if we require additional context to answer the questions, we set up a second experiment where we increase the chunk parameters.

**[11:31](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=691s)** And so here are the results of those first two experiments. You can see that by increasing the chunk size in experiment two, we had some minor improvements in our text quality metrics.

**[11:42](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=702s)** That said, we had a considerable drop in our faithfulness, which is the metric we're optimizing for. Of note, you can see that the context relevance increased, meaning that we retrieved more of the necessary information to answer the question.

**[11:57](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=717s)** But the chunk relevance dropped considerably, meaning that a smaller portion of the retrieved documents was actually relevant. And so what this implies is that if we simply retrieve more documents but use the smaller chunk size from before, we might get better results.

**[12:15](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=735s)** And so we try this out. As expected, the smaller chunk size, uh, with the larger w- retrieval window achieved the highest relevance scores and the best faithfulness score, uh, meaning that we have a lower occurrence of hallucinations.

**[12:31](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=751s)** In our next two iterations, we test out a new embedding model as well as a different LLM, switching to GPT-3.5. And while the embedding model experiment in the light gray didn't quite work out, for experiment five in the dark gray, we found that using the same RAG configuration but changing the LLM improved performance across all our

**[12:51](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=771s)** metrics. So here we're looking at the aggregated metrics for our top-performing RAG configuration, and the large variance in the context relevance, which is highlighted in red, implies that some of the questions are having a harder time retrieving the right documents.

**[13:07](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=787s)** So to better understand what's going on, we have to look into the data. And here we've shown the two worst-performing data points in terms of hallucination. This third column here shows us the retrieved documents, and it's a lot of text, so I'll just summarize.

**[13:23](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=803s)** Um, so it seems like we're returning a lot of unrelated documents that are likely over-indexing on specific words in the query like Qdrant, support, and search, and we're returning documents that repeat these terms many times.

**[13:39](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=819s)** So to address this issue, one possible solution could be expanding our retrieval window to capture more documents and thereby making it more likely we get the right information. But in doing so, we'd also be adding a lot of noise to our context.

**[13:53](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=833s)** So by now, we likely need to expand out of naive RAG and start to add in some more advanced techniques, and this is where re-ranking comes in. So we could try using a different embedding model to re-rank the retrieved documents and then return only the top few, thus weeding out some of the more unrelated ones.

**[14:11](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=851s)** So we try this out. We perform three different re-ranking experiments, trying re-rankers from mixedbread, Cohere, and Jina's ColBERT model, and we plot them here against our top naive RAG approach in blue.

**[14:23](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=863s)** And you can see that, in general, our context relevances, and with it our faithfulness, have improved with this strategy, with Cohere achieving the best relevance and faithfulness scores.

**[14:36](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=876s)** If we return to those same two worst-performing data points from experiment five now and look at how our re-ranking implementation did, you can see that in the second example, we're now retrieving documents that contain the desired answer, and with it, our context relevance and faithfulness are close to one.

**[14:53](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=893s)** That said, in the first example, we're still getting poor results, and this suggests that even after expanding our retrieval windows, we're still unable to identify the relevant documents. So if we think about the Qdrant documentation and the text within it, it contains a lot of special terminology, jargon, acronyms, and so it's unsurprising that these generally trained embedding

**[15:14](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=914s)** models are going to be limited in performance. So we could try fine-tuning or training our own model to address this issue, but this could be time-consuming and costly. Um, so another option to try is hybrid search, which combines sparse and dense vectors, and these sparse vectors help us capture documents that share similar terminology.

**[15:37](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=937s)** So we tried two implementations of this, one where we incorporate hybrid search with a re-ranker and one without. And you can see that, uh, using the Cohere re-ranker with hybrid search gives us the best performance across all metrics except for chunk relevance.

**[15:53](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=953s)** So looking at this, uh, hybrid search re-ranking experiment now on these same two data points, you can see that the context relevance and faithfulness scores are both close to one now, a significant improvement over our prior ones.

**[16:05](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=965s)** And we're also better to retrieve, better able to retrieve the information necessary to answer these questions. And so this suggests that domain-specific terminology has a big effect on our overall performance.

**[16:18](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=978s)** So to summarize, the table here shows what gains in performance we were able to make over just ten experiments. Starting from a faithfulness score of .76, we worked our way up to a score of just under .85, and notably, all of these gains were made without changing from a generic question answering prompt.

**[16:37](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=997s)** So there's certainly many more experiments to run, and we have plenty of room for improvement. But you can see how starting from scratch you can improve your RAG system by making incremental changes, evaluating using a combination of metrics that together can help you identify underlying issues, then observing patterns in your data, forming a hypothesis, and repeating the

**[16:57](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=1017s)** process.

**[17:00](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=1020s)** Thank you, Deanna. So to summarize, um, this talk and the experimentation, in this talk, we covered several key aspects of improving RAG. The baseline takeaway is that, uh, there is no substitute for evaluation-based or data-driven improvements.

**[17:17](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=1037s)** We emphasize leveraging domain understanding to achieve significant, uh, wins and, uh, outlined various techniques for enhancement in our experiments. To ensure continuous improvement, it is crucial to keep your evaluation dataset up to date.

**[17:31](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=1051s)** Lastly, avoid over-engineering your RAG application without considering a combination of carefully chosen metrics. If this talk piqued your interest and you are interested to get in touch with us, before that, some key references and the QR code.

**[17:48](https://www.youtube.com/watch?v=DId2KP8Ykz4&t=1068s)** Please feel free to scan them, get in touch with us. We're going to be around and looking forward to all your questions. [audience applauding] [upbeat music]
