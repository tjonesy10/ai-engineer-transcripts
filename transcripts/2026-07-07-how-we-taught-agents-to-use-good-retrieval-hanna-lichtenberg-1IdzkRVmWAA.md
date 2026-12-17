---
title: "How we taught agents to use good retrieval - Hanna Lichtenberg, Mixedbread AI"
video_id: "1IdzkRVmWAA"
url: "https://www.youtube.com/watch?v=1IdzkRVmWAA"
upload_date: "2026-07-07"
date_precision: "exact"
duration: "14:28"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2052
---

# How we taught agents to use good retrieval - Hanna Lichtenberg, Mixedbread AI

[Watch on YouTube](https://www.youtube.com/watch?v=1IdzkRVmWAA) · uploaded 2026-07-07 · 14:28 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/1IdzkRVmWAA-we-taught-agents-use-good-retrieval))

## Transcript

**[00:00](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=0s)** Hey. Today we're gonna talk about how we taught agents to use good retrieval or how we call it internally, closing the oracle gap with knowledge agents.

**[00:10](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=10s)** I'm Hanna. I'm an AI engineer at Mixedbread, and I'm leading the agentic search at Mixedbread.

**[00:17](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=17s)** Yeah, I'm Aamir. I'm the co-founder of Mixedbread, and let's jump into it. So we have seen over the past years with the LLMs just getting better and better, that the reasoning capabilities of the models is growing exponential.

**[00:31](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=31s)** So just think back how good GPT-3.5 was and how good GPT-5.5 is, right? It's like a clearly exponential curve. But if you look at search over the last 20 years, basically, we see that it's improving, but it's improving very, very slowly.

**[00:49](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=49s)** So there's a huge gap between how basically LLMs and the reasoning is evolving and how retrieval is evolving. But these retrieval tools are the main access pattern for this reasoning layer to get the right knowledge and to be truly useful beyond code, like in legal work, in finance work, and so on and so forth.

**[01:13](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=73s)** Internally, we call this gap happening right now between reasoning and search the knowledge gap. And it's not just one obscure theory of ours. We see it actually with real benchmarks and real tasks that this gap exists in real world as well.

**[01:28](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=88s)** Let's take two benchmarks here, BrowseComp+ and OfficeQA Pro. BrowseComp+ is like a browsing benchmark where we have pretty complex queries and a corpus of one hundred thousand documents, and we just try to answer these questions.

**[01:44](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=104s)** It's like real world deep search task, basically. And OfficeQA Pro, which has the treasuries of the U.S. Treasury of the past, um, hundred years, basically, and we ask really complex question over this.

**[02:01](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=121s)** OfficeQA Pro was created by Databricks, and BrowseComp was created by OpenAI, and BrowseComp+ is a version of it with a fixed size corpus, while BrowseComp was always an open web.

**[02:11](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=131s)** And we see here's a oracle performance in dotted lines. And oracle means what is the maximum theoretical performance of the models if you would put in the right documents with the question, with the question.

**[02:26](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=146s)** We see for Office, uh, for BrowseComp, it's ninety-three percent, and for OfficeQA Pro it's sixty-four percent. And now we take something like Codex with its default tools and want to see, hey, what is the performance these tools get right now?

**[02:42](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=162s)** And you see there's a sharp drop in the quality of the answers Codex produces. For BrowseComp it's nine points, and for OfficeQA Pro it's eight points. So we see that the models are extremely capable if they would get the right documents.

**[02:58](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=178s)** But if we put them into the noisy corpus, the performance drops sharply. Meaning that actually the bottleneck here is not the reasoning, it's actually the access to the right knowledge it needs to answer this question.

**[03:16](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=196s)** So we see this knowledge gap in real world.

**[03:21](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=201s)** And if you would just drop in way better search using Mixedbread, which is a search tool using late interaction, we can recover most of the performance. So for BrowseComp, the difference between the Oracle and the, uh, GPT-5 with Mixedbread is just three point.

**[03:38](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=218s)** And for OfficeQA Pro, we even almost completely close the gap. With giving the model better search tool, we can recover most of the knowledge gap. But looking at the queries the model asks or writes right now to the search system, it gets super, super interesting.

**[03:55](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=235s)** So here's an example query we found, uh, during some benchmarking, which is, "Senator woman questions billionaires, not a company. Then okay, thank you staff. Will check hearing." It's basically gibberish, right?

**[04:08](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=248s)** If you have a search system which, uh, wants to have natural questions or semantic question and just gets these keywords over keywords, it gets confused. And the reason why the models write this type of queries is they're mostly trained for coding tasks, like for coding agents, which are then optimized for codebase exploration using tools like grep.

**[04:31](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=271s)** And grep just tries to find regular expressions, right? So the model tries to just write as many expression it thinks i- in the document to find the right thing.

**[04:42](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=282s)** The second thing is the models are trained to use the web pretty efficiently. And to use the web tools properly, which are highly optimized for humans, they try to mimic human-like query patterns.

**[04:55](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=295s)** So just keyword on keyword on keyword. And number three, obviously, is the benchmark bias. Most benchmarks we have right now like BEIR, NanoBEIR use caveman-style queries, which are entity-based queries that structurally favor heavily BM25.

**[05:11](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=311s)** So right now, the agent guesses the keywords to actually increase the overlap between the query and documents and can't really use powerful search tools properly.

**[05:23](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=323s)** This motivated us to make our own search agent to teach it to use powerful search properly, especially to use the right search tools for different use cases, um, and to work beyond code search for knowledge work.

**[05:40](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=340s)** And most importantly, the agent should be precise, fast, and cheap. The first step for building this agent was to define a very powerful harness. Um, our harness is fully built on the Mixedbread platform.

**[05:54](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=354s)** Our agent has four main search tools, which are the overview search. This is used as a very wide semantic search where the agent receives up to 50 retrieved chunks, um, and it sees only summaries of the chunk contents to really have just like an overview of the corpus, so we, uh, what exists and to not fill up

**[06:18](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=378s)** the context too much. Then there is the main semantic search tool where the agent gets the full payload of the top 10 retrieved chunks. Um, it has a filter chunks tool where it can sort by-- sort and find chunks based on metadata facets.

**[06:36](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=396s)** And of course, we also have a grep tool for the keyword match searches. Our, um, agent loop, the harness itself is very simple and short because the agent should be fast, but we still wanted it to, uh, have a lot of exploration possibilities.

**[06:54](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=414s)** That's why we decided to, um, define that it has at maximum four search rounds, but within each search rounds, it can have parallel searches. So it can start several search at...

**[07:09](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=429s)** searches at once. Um, initially, our agent sees the user query, but also already, um, results from an initial semantic search on the user query, plus, um, hints on which metadata facets are available.

**[07:25](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=445s)** Um, so that based on this preview of the corpus, the agent can start its search planning. It splits its search intent into a maximum four queries,

**[07:37](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=457s)** um, which cover separate aspects. And then for each query and each search intent, it will se- uh, pick the best tool.

**[07:49](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=469s)** Um, as you can see like an example here on the right.

**[07:53](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=473s)** Then when, um, the results of the tools are returned to the agent, we are de-duplicating chunks so that it's never seeing several chunks, um, several times to not fill up the context.

**[08:07](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=487s)** Um, and yeah, the next search run can start, and as soon as the agent has enough evidence to answer the user query, it submits its ranking. Um, yeah, where it just outputs all the chunks that are relevant to the query in a plausible ranking.

**[08:25](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=505s)** So why does this harness encourages better semantic s- queries and like better use of search tools? Um, there are five more main points for this, which is first the goal framing.

**[08:38](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=518s)** The agent has to articulate, articulate what evidence it needs before writing the query. Um, then the different tools are very important, so it can really use semantic search only if it needs aspects, and also only uses grep when it needs exact keyword matching.

**[08:58](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=538s)** Um, then the way in which we frame the task of query, uh, writing is an important point. We kind of trick the, um, model into not thinking it has to write the typical BM25 based query by just instructing it to write one concise sentence describing what it wants to find instead of directly instructing write a search

**[09:23](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=563s)** query. So it cannot fall into this old pattern. Um, then we pro- also provide examples in the prompt just to show the... a few good queries and also how to divide an input query into different aspects to explore, um, the corpus.

**[09:43](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=583s)** Yeah. What also helps is that we provide the origination-- original query semantic search results so it can see what the corpus is about and really define, um, see the language, define where to dig deeper in which aspect.

**[10:01](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=601s)** The second important step into building our s- own search agent was, of course, the training itself.

**[10:08](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=608s)** So, you know, for training, we just decided to have a very small LLM to make the agent even faster. So we are training the small agent, uh, to optimize the search strategy itself, to have better tool choice, um, higher quality of semantic queries, more exploration ranking, and to be more efficient.

**[10:31](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=631s)** So the first step in training is, um, supervised fine-tuning with a larger teacher LLM. And then we, uh, did On-policy reinforcement learning with an own search reward. Our search reward is, um, a combination of both, of a retrieval reward and a trajectory reward.

**[10:54](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=654s)** The retrieval reward, um, is the based on like the metric result, typical retrieval metric results like recall and nDCG that the agent's final ranked list achieves. Plus also, um, an LLM retrieval judging, where it got like, uh, several rubrics where it decides, um, if the rubrics is hit or

**[11:19](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=679s)** not. The rubric is hit or not, which, uh, if the agent was that relevant for this query, are all chunks relevant, and is the ranking itself plausible. For the trajectory reward, we are also using an LLM judge, and here, um, is the point to like really improve the tool choice, make it more efficient, and to, um, improve

**[11:43](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=703s)** the quality of the queries. Of course, like we have rubrics that are where the judge is deciding if the query is really a natural sentence or so if the amount of exploration is sufficient, is it too much or too less.

**[11:59](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=719s)** Here you can see an example trajectory. You see that in the beginning we have the initial search and the initial metadata hints. Um, then the agent did four parallel searches in the first round and then a second round, just a simple grep tool.

**[12:17](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=737s)** And here's an extract of, um, a trajectory. Where we see the agent queries. Um, the u-- input query is on the left. This is a very long query, typical rambling style query from the Oblique Congress benchmark.

**[12:36](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=756s)** And yeah, we see the agent queries here for the first semantic search tool. It's really a sentence describing what it wants to find and not a weird keyword-y added behind each other formulation.

**[12:52](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=772s)** The grep tools, of course, are like typical keyword patterns, which is exactly as intended. Our trained agent is not released yet, unfortunately. However, we have some intermediate results. Here on the left side for the Oblique Congress benchmark, we see that we achieved an nDCG of 10-- at 10 of 0.4, which is a huge jump, um, towards

**[13:17](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=797s)** the model that performed best on the paper of this benchmark, which is the GPT multi-hop agent, and which achieves 0.18.

**[13:28](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=808s)** On the right side, you can see the result of our beta version of the search agent, which we have, uh, right now in production. It's the Mixedbread agentic search.

**[13:39](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=819s)** And this agent is top one on the Snowflake's MetQA benchmark, achieving an accuracy of ninety-three point four when we, um, give the Gemini three point five Flash model our agentic search as search tool.

**[13:55](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=835s)** And this, uh, this performance was also achieved while having way less effort than comparable LLMs with other search agents. You can check out the MetQA leaderboard. These results show that there's still a lot of room for improvement when it comes to huge language models and their search tools.

**[14:18](https://www.youtube.com/watch?v=1IdzkRVmWAA&t=858s)** And if you want to be part of pushing the boundaries of retrieval even further, um, we are happy awaiting your application.
