---
title: "Enterprise Agents Have a Structure Problem - Ishita Daga, Tesla"
video_id: "B8l81jhvHbI"
url: "https://www.youtube.com/watch?v=B8l81jhvHbI"
upload_date: "2026-07-19"
date_precision: "exact"
duration: "12:08"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1761
---

# Enterprise Agents Have a Structure Problem - Ishita Daga, Tesla

[Watch on YouTube](https://www.youtube.com/watch?v=B8l81jhvHbI) · uploaded 2026-07-19 · 12:08 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/B8l81jhvHbI-enterprise-agents-have-structure-problem))

## Transcript

**[00:01](https://www.youtube.com/watch?v=B8l81jhvHbI&t=1s)** Hello everyone, and welcome to my talk, Enterprise Agents Have a Structural Problem. A quick introduction about myself. I'm Ishita Daga. I work as a machine learning engineer in Tesla, and I'm building enterprise agents for our organization.

**[00:19](https://www.youtube.com/watch?v=B8l81jhvHbI&t=19s)** Before we get into the framework and the solution space, I actually want to talk about why these agents fail in the first place. So when an agent gives a bad answer, the first re-reflex that we have is that we need a bigger model.

**[00:34](https://www.youtube.com/watch?v=B8l81jhvHbI&t=34s)** We need, um, the latest model. We want a model with a lot of context so that it can hold a lot of information, or we need to add a lot of knowledge base in terms of .MD files, documents, or MCP servers, plugins, et cetera.

**[00:52](https://www.youtube.com/watch?v=B8l81jhvHbI&t=52s)** But while all of these are fair solutions, they're not the answer to actually improving the data agent itself.

**[01:01](https://www.youtube.com/watch?v=B8l81jhvHbI&t=61s)** Model... The agent actually has these three main problems.

**[01:10](https://www.youtube.com/watch?v=B8l81jhvHbI&t=70s)** One is ambiguity. So it doesn't know what table is right, what column is right, which data source or which knowledge base to access when, which one holds the source of truth, or like the cleanest information, which one is just a bit more flexible.

**[01:26](https://www.youtube.com/watch?v=B8l81jhvHbI&t=86s)** So we have a, a lot of these knowledge bases, but it's not defined which one is the best, um, or which one to use when. So ambiguity, I feel, is one big problem.

**[01:41](https://www.youtube.com/watch?v=B8l81jhvHbI&t=101s)** Second is staleness. We all know context updates so quickly. Um, a lot of decisions change, a lot of definition, KPIs, they change so often. Processes, they get updated so often.

**[01:54](https://www.youtube.com/watch?v=B8l81jhvHbI&t=114s)** But to keep our data agents accurate, we need to update this context, this context lifecycle, and that's a second part of the problem. The last one is preference, which is more so capturing an individual or a team preference on what metric to use to answer a specific question,

**[02:19](https://www.youtube.com/watch?v=B8l81jhvHbI&t=139s)** how to use a query, or what filters to use in a query.

**[02:25](https://www.youtube.com/watch?v=B8l81jhvHbI&t=145s)** Although we have like a canonical query, let's say, each team has a different preference on what filters or what definitions to use. So this, I feel, is a very open-ended problem, still needs a lot of research.

**[02:39](https://www.youtube.com/watch?v=B8l81jhvHbI&t=159s)** A lot of, um, industries or the frontier labs are actually working on solving this one.

**[02:46](https://www.youtube.com/watch?v=B8l81jhvHbI&t=166s)** So let's start with the first one, ambiguity. The agent needs to understand what source of truth to use or what knowledge base to use. It can't weight all the knowledge bases equally.

**[02:59](https://www.youtube.com/watch?v=B8l81jhvHbI&t=179s)** There has to be a bit more structure to the one it chooses to answer a particular question.

**[03:06](https://www.youtube.com/watch?v=B8l81jhvHbI&t=186s)** In my opinion, the source of truth actually is a hierarchy which goes from the cleanest, least flexible source of truth to the messiest, uh, but most flexible, most dynamic source of truth.

**[03:19](https://www.youtube.com/watch?v=B8l81jhvHbI&t=199s)** And the way to answer any question is to start from the cleanest to the messiest or the most dynamic one. We have divided in-- the sources of truth in three different buckets, uh, for this framework.

**[03:32](https://www.youtube.com/watch?v=B8l81jhvHbI&t=212s)** The first one being the semantic layer, which is the best source of truth, a very curated list of all the different queries, KPI definitions, metric, uh, or how to calculate a metric, um, the business definitions, and everything combined into just one semantic layer, which the model can use to answer a query.

**[03:56](https://www.youtube.com/watch?v=B8l81jhvHbI&t=236s)** So the agent just looks into the semantic layer, finds the closest KPI, and references all of these different data points from that KPI to actually give you an answer.

**[04:08](https://www.youtube.com/watch?v=B8l81jhvHbI&t=248s)** The second part is canonical tables. These are more so the parametric tables or, um, queries, sorry,

**[04:16](https://www.youtube.com/watch?v=B8l81jhvHbI&t=256s)** where you give the agent all of a list of different parametric queries, and it sort of tries to understand which ones can it use to actually answer your question.

**[04:28](https://www.youtube.com/watch?v=B8l81jhvHbI&t=268s)** It gives it a bit more flexibility in choosing or writing its own query or its own filters, et cetera, and

**[04:37](https://www.youtube.com/watch?v=B8l81jhvHbI&t=277s)** can answer a bit more wider set of questions.

**[04:42](https://www.youtube.com/watch?v=B8l81jhvHbI&t=282s)** The last one is the database graph, which I feel is the most trickiest because it takes a lot of effort, but it gives you a lot of flexibility in the kind of questions that can be answered.

**[04:54](https://www.youtube.com/watch?v=B8l81jhvHbI&t=294s)** So the idea here is you connect each table to all the different columns, uh, each table to the metric that can be answered through this table and vice versa, and sort of create this,

**[05:09](https://www.youtube.com/watch?v=B8l81jhvHbI&t=309s)** uh, enormous database graph that can be served to the agent, and it can answer or query on top of it. While it is tricky, it is also very difficult to maintain or update.

**[05:25](https://www.youtube.com/watch?v=B8l81jhvHbI&t=325s)** So I feel if an enterprise is approaching or adding sources of truth, they should start adding the first and the second layer first. These are easy to set up, solve, I think, 80% of the problems, and then the 20% can be solved by the database graph.

**[05:43](https://www.youtube.com/watch?v=B8l81jhvHbI&t=343s)** Moving on to our second problem, which is staleness. I think the word speaks for itself. But the context gets rotten, or it gets deprecated, or processes change so often that it's hard to maintain .MD files or keep on updating your skills with the most latest context.

**[06:05](https://www.youtube.com/watch?v=B8l81jhvHbI&t=365s)** It's just not easy, and we need a better solution for that.

**[06:11](https://www.youtube.com/watch?v=B8l81jhvHbI&t=371s)** My answer to this problem is creating a context lifecycle, which basically has two different components. The first one being embedding live

**[06:21](https://www.youtube.com/watch?v=B8l81jhvHbI&t=381s)** data sources or knowledge sources. By live, I mean something th- or the data sources that are going to be always updated, would be reviewed and well-curated, and always provide the

**[06:36](https://www.youtube.com/watch?v=B8l81jhvHbI&t=396s)** newest or the most up-to-date data. This can include your GitHub, your, um, CRM tools, or your Tableau or dbt semantic layers. Whatever you want to include can be there, but it has to be a mandatory data source, like a, a data source that is updated most often.

**[06:57](https://www.youtube.com/watch?v=B8l81jhvHbI&t=417s)** The second part is a feedback loop, which is something that a lot of

**[07:03](https://www.youtube.com/watch?v=B8l81jhvHbI&t=423s)** enterprise or data agents actually miss. The idea here is you should be able to log each and every, uh, event. And by event, I mean whenever someone says that this database is incorrect, or this definition is, definition is incorrect or outdated, or there's a new way to calculate a metric, or the f- there is a new filter

**[07:24](https://www.youtube.com/watch?v=B8l81jhvHbI&t=444s)** that you need to use. All of these events need to be captured, logged, and

**[07:30](https://www.youtube.com/watch?v=B8l81jhvHbI&t=450s)** used to update your data agent context. Once you have captured these events, the second part is to actually evaluate your data agent, and you can do that by either curating an evaluation suite with, um, human-annotated questions or human, uh, evaluations.

**[07:53](https://www.youtube.com/watch?v=B8l81jhvHbI&t=473s)** Or you can create an automated evaluation where you see all the questions that have been asked in the last couple of days and the actual answers and how close the new answers are to the actually, the, the actual answers.

**[08:07](https://www.youtube.com/watch?v=B8l81jhvHbI&t=487s)** So I think there are a lot of ways you can do that, but a lot of teams do not focus on evaluation that much, and which is why the agents actually fail so often because you don't know how the agent is progressing or, or how is the performance.

**[08:22](https://www.youtube.com/watch?v=B8l81jhvHbI&t=502s)** You don't keep a track of that. So I feel creating this feedback loop or context loop where you log, evaluate, update the context every o- every so often is very important.

**[08:37](https://www.youtube.com/watch?v=B8l81jhvHbI&t=517s)** The last problem is preference, which is a very subjective problem because preferences, they change very often in terms of what kind of metric should be used, what's the right calculation.

**[08:51](https://www.youtube.com/watch?v=B8l81jhvHbI&t=531s)** Different teams will calculate the same metric differently or, um, use the same query but different filters. So there is a lot of subjectivity which needs to be captured, but it's very hard to do that on individual or team level.

**[09:07](https://www.youtube.com/watch?v=B8l81jhvHbI&t=547s)** To give an example, um, so let's say there is team A and team B, and they do-- both want to calculate the average time, uh, taken for a particular milestone.

**[09:21](https://www.youtube.com/watch?v=B8l81jhvHbI&t=561s)** Team A calculates it by looking at the previous milestone, so completion of the previous milestone to completion of the current milestone. While team B actually looks at the start of the current milestone to the start of the next milestone.

**[09:34](https://www.youtube.com/watch?v=B8l81jhvHbI&t=574s)** So while both of these are correct metrics or the correct way to calculate a metric, they both will give you very different answers, and it's just about preference. We just need to understand what an individual mean when they say:

**[09:51](https://www.youtube.com/watch?v=B8l81jhvHbI&t=591s)** What's the average milestone time? So while this is a great question, I feel the industry still does not have a correct answer or a correct way to solve the problem itself.

**[10:05](https://www.youtube.com/watch?v=B8l81jhvHbI&t=605s)** I feel like there are sort of two ways to solve it. One is a semantic layer, which is something that I'm trying, wherein you store all the different ways to calculate a metric as a semantic layer, and then the individual sort of can prompt the model which one do they want to use.

**[10:22](https://www.youtube.com/watch?v=B8l81jhvHbI&t=622s)** So it-- you can solve it, but still is not storing the preference of the user. And the second thing is you, again, bump into the first challenge, which is ambiguity.

**[10:33](https://www.youtube.com/watch?v=B8l81jhvHbI&t=633s)** The agent doesn't know which metric is the right one. You still have to prompt it. Second part is agent memory, which is your Mem0 or like storing a memory.md file, but it still is not the best way.

**[10:49](https://www.youtube.com/watch?v=B8l81jhvHbI&t=649s)** Uh, it stores your preference, but it can't understand the distinction between two different metrics, um, or which one to use when. So I, I feel there are ways to solve it, but none of the ways are actually solving the preference problem itself.

**[11:06](https://www.youtube.com/watch?v=B8l81jhvHbI&t=666s)** What we actually want is a way to route the agent to the right metric based on who

**[11:14](https://www.youtube.com/watch?v=B8l81jhvHbI&t=674s)** or what, what team or who, which individual is using that agent. So still an open-ended problem, but yeah, I think something we should work on or research on a bit more.

**[11:30](https://www.youtube.com/watch?v=B8l81jhvHbI&t=690s)** Which brings us to the end of this presentation. So just to conclude, I feel there are these three big problems: ambiguity, staleness, and preference. And what we really need to solve for is a better structure, a better way to manage the context and evaluate the context.

**[11:49](https://www.youtube.com/watch?v=B8l81jhvHbI&t=709s)** And then preference, which is such an open-ended problem. It requires not just understanding how the agent works, but also embedding an individual preference, like creating a hive mind for your data agent.

**[12:04](https://www.youtube.com/watch?v=B8l81jhvHbI&t=724s)** That's about it. Thank you so much.
