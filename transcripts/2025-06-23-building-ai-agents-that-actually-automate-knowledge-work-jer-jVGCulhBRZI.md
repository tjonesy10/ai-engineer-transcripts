---
title: "Building AI Agents that actually automate Knowledge Work - Jerry Liu, LlamaIndex"
video_id: "jVGCulhBRZI"
url: "https://www.youtube.com/watch?v=jVGCulhBRZI"
upload_date: "2025-06-23"
date_precision: "exact"
duration: "17:57"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3181
---

# Building AI Agents that actually automate Knowledge Work - Jerry Liu, LlamaIndex

[Watch on YouTube](https://www.youtube.com/watch?v=jVGCulhBRZI) · uploaded 2025-06-23 · 17:57 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/jVGCulhBRZI-building-ai-agents-that-actually-automate))

## Transcript

**[00:00](https://www.youtube.com/watch?v=jVGCulhBRZI&t=0s)** [upbeat music] Okay.

**[00:15](https://www.youtube.com/watch?v=jVGCulhBRZI&t=15s)** Hey, everyone. Uh, I'm Jerry, co-founder, CEO of LlamaIndex. It's great to be here. Um, and today my topic, uh, the talk ti-title is Building AI Agents that Actually Automate Knowledge Work.

**[00:26](https://www.youtube.com/watch?v=jVGCulhBRZI&t=26s)** So, basically, a big promise of AI agents these days is making knowledge workers more efficient. Um, I'm, I'm sure you've heard the, like, high-level business speak of this, um, and I copy and pasted a bunch of B2B SaaS vendors on the, on the right in terms of screenshots.

**[00:41](https://www.youtube.com/watch?v=jVGCulhBRZI&t=41s)** You know, increase operational efficiency, better decision-making through more data. But what does this actually mean, right? Does knowledge work automation actually just mean building RAG chatbots? And if not, what is the stack and what are the use cases that AI agents can actually do, um, in terms of automating knowledge work?

**[00:59](https://www.youtube.com/watch?v=jVGCulhBRZI&t=59s)** So, for us, a lot of our use cases and a lot of our core focus areas is basically automating knowledge work over unstructured data. Um, 90% of enterprise data lives within the form of documents, whether it is PDFs, PowerPoints, um, Word, and, uh, you know, as you'll soon see, Excel.

**[01:17](https://www.youtube.com/watch?v=jVGCulhBRZI&t=77s)** But humans, uh, have historically needed to basically read and write these types of docs, right? You have, you know, investment banker or someone, you know, kind of on the customer support side reviewing a lot of just unstructured data and using that documentation to basically make decisions and take actions.

**[01:35](https://www.youtube.com/watch?v=jVGCulhBRZI&t=95s)** For the first time, AI agents can actually reason and act over massive amounts of unstructured context tokens and, you know, do analysis, do research, syn-synthesize these insights, and actually take actions end to end.

**[01:50](https://www.youtube.com/watch?v=jVGCulhBRZI&t=110s)** And so for us, when we think about the use cases and the types of agents for automating knowledge work, they really fall into two main categories. There's what we call assistive agents, um, so those that are kind of more like a standard chat interface.

**[02:03](https://www.youtube.com/watch?v=jVGCulhBRZI&t=123s)** They help humans get more information faster. And then there's automation-type agents, agents that automate routine tasks, uh, can run in the background, maybe require a little bit less human-in-the-loop, and can take actions, um, that automate the routine operational stuff.

**[02:20](https://www.youtube.com/watch?v=jVGCulhBRZI&t=140s)** When we think about the stack that's required to actually build either the assistive or automation-type agents, there's two main components. There's really, really nice tools, um, and then there's a really nice agent architecture.

**[02:32](https://www.youtube.com/watch?v=jVGCulhBRZI&t=152s)** Uh, with MCP A2A these days, a lot of people are thinking about, "How do I build really nice tools that allow agents to interface with the external world to basically surface relevant context and let the agent take, uh, external actions?"

**[02:45](https://www.youtube.com/watch?v=jVGCulhBRZI&t=165s)** And a lot of the agent architecture, you know, there's very general reasoning loops as well, uh, as well as more constrained loops. It's basically, how do I encode the business logic, um, through an agentic workflow to help achieve the task?

**[02:59](https://www.youtube.com/watch?v=jVGCulhBRZI&t=179s)** So, for the purposes of this talk, we'll talk about three main things. Um, a lot of stuff to cover, so I'll probably, uh, pick up my clock speed a little bit.

**[03:06](https://www.youtube.com/watch?v=jVGCulhBRZI&t=186s)** But basically, there's building a document toolbox, um, which is how do I build really nice tools that allow, uh, you know, AI agents to interact with massive amounts of unstructured documents?

**[03:15](https://www.youtube.com/watch?v=jVGCulhBRZI&t=195s)** Um, two is agent design patterns. Um, so thinking about just at a high level the two categories of agents from assistance to automation. And three is bringing it together in terms of document agent use cases.

**[03:27](https://www.youtube.com/watch?v=jVGCulhBRZI&t=207s)** So first step is on building a document toolbox.

**[03:31](https://www.youtube.com/watch?v=jVGCulhBRZI&t=211s)** Basically, if you think about agents interacting with tools, um, and as LLMs get better, you're gonna have these very general front-end interfaces like Claude or ChatGPT. Um, agents need access to the right tools to basically interface with the external world.

**[03:46](https://www.youtube.com/watch?v=jVGCulhBRZI&t=226s)** And for the purposes of, you know, massive amounts of unstructured enterprise data, um, they basically need, uh, the right toolbox to interact with this data. It's basically a generalization beyond, uh, naive RAG, right?

**[03:57](https://www.youtube.com/watch?v=jVGCulhBRZI&t=237s)** RAG is just, uh, retrieval. I know this is a RAG workshop, um, but NAG-- RAG is just like retrieval and then one-shot synthesis. Um, a lot of what agents can do over your documents includes retrieval, but also includes other operations like file-based search, uh, manipulation, and more.

**[04:14](https://www.youtube.com/watch?v=jVGCulhBRZI&t=254s)** And one of the points I'm trying to make is that to basically create these tool interfaces in the first place, you need a really nice pre-processing layer. Um, so you need, you know, actual data connectors to your data sources, um, that basically sync data from your data source into a format that your agents can access.

**[04:30](https://www.youtube.com/watch?v=jVGCulhBRZI&t=270s)** Um, you know, could be SharePoint, Google Drive, S3, Confluence. It needs to sync permissions too, and the right metadata. You need the right document parsing and extraction piece. More on this in just a bit.

**[04:41](https://www.youtube.com/watch?v=jVGCulhBRZI&t=281s)** But you basically need actual, actually good understanding over your documents, over tables, charts, and more. And of course, you know, if you have a large collection of docs, you need it to index it in some way.

**[04:52](https://www.youtube.com/watch?v=jVGCulhBRZI&t=292s)** Um, it could be vector indexing into, you know, vector search. It could also be, uh, indexing into a SQL table. Uh, it could be GraphDBs. Uh, it could be anything.

**[05:01](https://www.youtube.com/watch?v=jVGCulhBRZI&t=301s)** So basically, uh, to ensure the data is high quality, you need this layer to actually process and stru-structure your documents and expose the right tool interfaces. In terms of the right tool interfaces, this is what I want to kind of, uh, define a term.

**[05:14](https://www.youtube.com/watch?v=jVGCulhBRZI&t=314s)** It's basically called like a Document MCP server. Um, again, it's like a generalization of this idea of RAG, right? If RAG is just one-shot vector retrieval, you kind of need like a set of tools, um, to basically equip an AI agent with, uh, to basically, uh, understand and manipulate different types of documents.

**[05:33](https://www.youtube.com/watch?v=jVGCulhBRZI&t=333s)** It could be, you know, doing semantic search to fuzzy find the relevant source of data. It could be file lookup to basically look up the right file metadata. Um, it could be manipulation to actually do operations on top of the files, and it could be structured querying, right?

**[05:47](https://www.youtube.com/watch?v=jVGCulhBRZI&t=347s)** Querying a, a more structured database to get aggregate insights over the types of data, um, that, that you've extracted out.

**[05:56](https://www.youtube.com/watch?v=jVGCulhBRZI&t=356s)** One, you know, top consideration, uh, when actually building this type of toolbox is, uh, complex documents. Uh, for those of you who follow our socials, we talk a lot about this type of issue where a lot of human knowledge is in the form of like really complicated PDFs, uh, and other formats too.

**[06:12](https://www.youtube.com/watch?v=jVGCulhBRZI&t=372s)** Embedded tables, charts, images, irregular layouts, headers, footers. This is typically stuff that's designed for human consumption and not machine consumption. And so, you know, if the documents are not processed correctly, no matter how good your LLM is, um, it will fail.

**[06:26](https://www.youtube.com/watch?v=jVGCulhBRZI&t=386s)** So we were probably one of the first people to actually realize that LLMs and LVMs could be used for document understanding. Um, if, uh, in contrast to more traditional techniques where you use kind of like hand-tuned and task-specific ML models to achieve, uh, kind of like document parsing over a specific class of documents, LLMs actually have a

**[06:46](https://www.youtube.com/watch?v=jVGCulhBRZI&t=406s)** much general layer of accuracy, um, that you can use to your advantage in just like understanding and inhaling any type of document with compli- uh, any type of complexity.

**[06:56](https://www.youtube.com/watch?v=jVGCulhBRZI&t=416s)** Um, ob-obviously, the baseline these days is you can just screenshot a PDF, feed it into ChatGPT or Claude. Um, it doesn't actually give you amazing accuracy, but it's a good start.

**[07:06](https://www.youtube.com/watch?v=jVGCulhBRZI&t=426s)** And so one of the kind of secret sauce like, uh, magic tricks we found was figuring out how to interleave LLMs and LVMs with more traditional parsing techniques and adding kind of test time tokens in terms of agentic validation and reasoning to really get a higher level of accuracy.

**[07:23](https://www.youtube.com/watch?v=jVGCulhBRZI&t=443s)** Um, and so, you know, we have a cloud service that does document parsing and is a core step of this document toolbox. Uh, we basically benchmarked, uh, our modes where we adapt, uh, you know, Sonnet 3.5, 4.0, uh, Gemini 2.5 Pro, 4.1 from OpenAI, and it basically outperforms all existing parsing benchmarks, um, and, and tools out there

**[07:43](https://www.youtube.com/watch?v=jVGCulhBRZI&t=463s)** in terms of open source to proprietary. Um, yeah.

**[07:48](https://www.youtube.com/watch?v=jVGCulhBRZI&t=468s)** So some of you might know us as a RAG framework. That's basically how we started. Um, you know, for those of you who don't know, we have this, uh, managed platform that is basically this gen AI native document toolbox.

**[08:00](https://www.youtube.com/watch?v=jVGCulhBRZI&t=480s)** Um, contains a lot of operations that you need to do on top of your docs. It could be document parsing, document extraction, uh, uses some of those, you know, kind of capabilities I just mentioned, and allows you to parse, extract, index data for all the set of tools I just mentioned.

**[08:15](https://www.youtube.com/watch?v=jVGCulhBRZI&t=495s)** One of the special releases that I actually wanna highlight today, um, and we just announced this in a blog post a few hours ago, is Excel capabilities to help complement this document toolbox.

**[08:25](https://www.youtube.com/watch?v=jVGCulhBRZI&t=505s)** A lot of knowledge work happens in Microsoft Excel and also Google Sheets and, you know, Numbers, and basically it's, uh, spreadsheets, right? But it's been unsolved by LLMs. Um, if you look at the document to the right, uh, neither RAG nor text to CSV techniques will actually work over this because it's not really a structured 2D

**[08:44](https://www.youtube.com/watch?v=jVGCulhBRZI&t=524s)** table. There's a bunch of gaps in the rows and gaps in the columns.

**[08:49](https://www.youtube.com/watch?v=jVGCulhBRZI&t=529s)** So we basically built an Excel agent, um, that's capable of taking unnormalized Excel spreadsheets and transforming them, um, into a normalized 2D format, and also allows you to do agentic QA, um, over, uh, both the unnormalized and normalized versions of the Excel spreadsheet.

**[09:08](https://www.youtube.com/watch?v=jVGCulhBRZI&t=548s)** Um, it's a pretty cool capability. I'll describe, uh, how it kinda works in just a bit. Um, but it's gonna complement our toolbox, right, in terms of, uh, more traditional document parsing, extraction, indexing, and it's available in, uh, early preview.

**[09:23](https://www.youtube.com/watch?v=jVGCulhBRZI&t=563s)** So if you just, uh, take a look at the video, it's also on our blog post. We basically uploaded that example synthetic dataset, transformed it into a 2D table, and you can also ask questions over it to basically get insights.

**[09:35](https://www.youtube.com/watch?v=jVGCulhBRZI&t=575s)** And it's really doing the heavy lifting of deeply understanding the semantic structure of the Excel spreadsheet, um, and then using that and plugging that in as specialized tools to an AI agent.

**[09:47](https://www.youtube.com/watch?v=jVGCulhBRZI&t=587s)** Um, the best baseline is not really RAG or text to CSV. Um, those both suck. Um, it's really just an LLM being able to write code. Um, so, uh, LLM with a code interpreter tool is a reasonable baseline, gets you to seventy, seventy-five percent accuracy.

**[10:03](https://www.youtube.com/watch?v=jVGCulhBRZI&t=603s)** Um, over like a private dataset of synthetic Excel sheets, uh, we basically were able to get this up to ninety-five percent. Um, it actually surpasses human baselines of ninety percent of a human trying to go and do the data transformation by hand.

**[10:17](https://www.youtube.com/watch?v=jVGCulhBRZI&t=617s)** Um, a brief note on how it works. Uh, it's a little bit technical, um, but, you know, more details are in the blog post. Um, first, we do some sort of structure understanding of the Excel spreadsheet.

**[10:28](https://www.youtube.com/watch?v=jVGCulhBRZI&t=628s)** So we do a little bit of RL, reinforcement learning. Um, you know, uh, we actually kind of adapt dynamically to the specific format of the document, um, and learn a semantic map of the sheet.

**[10:41](https://www.youtube.com/watch?v=jVGCulhBRZI&t=641s)** By learning a semantic map, uh, we can then translate this into, um, kind of a set of specialized tools that you provide to an agent. And so from an abstract perspective, you can kind of think about it as an agent could just write code from scratch.

**[10:55](https://www.youtube.com/watch?v=jVGCulhBRZI&t=655s)** Um, as LLMs get better, that will certainly become, um, an eas- like a, a kind of higher performing baseline. But in the meantime, we're helping it out by really providing, uh, a set of specialized tools over this semantic map, so it can reason over an Excel spreadsheet.

**[11:10](https://www.youtube.com/watch?v=jVGCulhBRZI&t=670s)** Great. Um, the next piece here is-- So we talked about a document toolbox. Uh, we talked about a lot of operations basically make this, uh, document toolbox really good and comprehensive.

**[11:20](https://www.youtube.com/watch?v=jVGCulhBRZI&t=680s)** So now that you plugged it into an agent, what are the different agent architectures and what are the use cases that are implied by them? Um, as many of you probably know from building agents yourselves, agent orchestration ranges from more constrained architectures to unconstrained architectures.

**[11:36](https://www.youtube.com/watch?v=jVGCulhBRZI&t=696s)** Um, constrained is basically you kind of more explicitly define the control flow. Unconstrained is like a ReAct loop, function calling, CodeAct, uh, whatever. You basically give it a set of tools and let it run.

**[11:44](https://www.youtube.com/watch?v=jVGCulhBRZI&t=704s)** Um, deep research is kind of the same thing.

**[11:47](https://www.youtube.com/watch?v=jVGCulhBRZI&t=707s)** Um, for us, we basically noticed there's two main categories of UXs. Um, there's more assistant-based UXs that can basically surface information and, um, help a human surface information or produce some unit of knowledge work through usually a chat-based interface.

**[12:03](https://www.youtube.com/watch?v=jVGCulhBRZI&t=723s)** It's usually chat-oriented, the input's natural language. Um, the architecture is a little bit more unconstrained. You know, it's basically a ReAct loop over some set of tools. Um, and it's inherently both unconstrained, but also with a higher degree of human-in-the-loop.

**[12:18](https://www.youtube.com/watch?v=jVGCulhBRZI&t=738s)** So the goal is, or the expectation is that the human is supposed to kind of guide and coax the agent, uh, along the steps of the process to basically achieve the task at hand.

**[12:30](https://www.youtube.com/watch?v=jVGCulhBRZI&t=750s)** There's a-- I mean, there's-- I'm sure many of you have built these types of use cases, and so this is just a very small subset. Um, but it's basically just, you know, your, uh, generalization of a, of a RAG chatbot.

**[12:41](https://www.youtube.com/watch?v=jVGCulhBRZI&t=761s)** There's a second category of use cases that I think is interesting, and I think a lot of folks are actually starting to build more into this space, which is, um, this automation interface.

**[12:51](https://www.youtube.com/watch?v=jVGCulhBRZI&t=771s)** So being able to actually, instead of, uh, providing some assistant or copilot to help a human get more information, um, processing routine tasks in a multi-step end-to-end manner. And usually, the architecture is a little bit different.

**[13:05](https://www.youtube.com/watch?v=jVGCulhBRZI&t=785s)** Um, it takes in some batch of inputs. Uh, it can run in the background, or it could be triggered ad hoc by the human. Um, the architecture is a little bit more constrained, which kinda makes sense, right?

**[13:15](https://www.youtube.com/watch?v=jVGCulhBRZI&t=795s)** If you want this thing to run more end-to-end, um, you need it to not just go off the rails. Um, and there's usually a little bit less human-in-the-loop at every step of the process, and usually some sort of like batch review in the end.

**[13:27](https://www.youtube.com/watch?v=jVGCulhBRZI&t=807s)** And the output is like structured results, integration with APIs, uh, decision-making. After approval, it'll just go route to the downstream systems.

**[13:36](https://www.youtube.com/watch?v=jVGCulhBRZI&t=816s)** Some of the use cases here include, you know, financial data normalization, datasheet extraction, invoice reconciliation, contract review, and more.

**[13:47](https://www.youtube.com/watch?v=jVGCulhBRZI&t=827s)** Um, I'll skip this video, but you know, there's some fun example of some community-based open source repos we built in this area, like the invoice reconciler by Laurie Voss.

**[14:01](https://www.youtube.com/watch?v=jVGCulhBRZI&t=841s)** A kind of general idea that we've em-em-emer-- that has emerged, and we've noticed as a pattern is, you know, oftentimes the automation agents can serve as a back end because it runs in the background, you know, can do the data ETL transformation.

**[14:15](https://www.youtube.com/watch?v=jVGCulhBRZI&t=855s)** There's still human-in-the-loop, but it's kind of the doing the thing where it needs to process and structure a lot of data, um, and do decisions in the background. And then assistant agents are kind of more front-end facing, right?

**[14:27](https://www.youtube.com/watch?v=jVGCulhBRZI&t=867s)** And so automation agents can structure, process your data, and provide the right tool interfaces, um, for assistant agents. Not every tool depends on agentic reasoning, but for a lot of these use cases, like for a very generalized data pipeline, um, where you're processing a lot of unstructured context, you might have automation agents go in and process your

**[14:47](https://www.youtube.com/watch?v=jVGCulhBRZI&t=887s)** data, provide the right tools for some sort of more, uh, research user-facing interface.

**[14:56](https://www.youtube.com/watch?v=jVGCulhBRZI&t=896s)** So we talked about building a document toolbox. We talked about, you know, the, the, the different categories of agentic architectures. And putting it together, um, here are some real-world use cases of document agents, and these are basically examples of agents that actually help automate different types of knowledge work.

**[15:13](https://www.youtube.com/watch?v=jVGCulhBRZI&t=913s)** So one of our favorite examples is a combination of both automation and assistant UXs for financial due diligence. Um, Carlyle is one of our, uh, favorite customers and, and partners.

**[15:24](https://www.youtube.com/watch?v=jVGCulhBRZI&t=924s)** Um, you know, they basically used, uh, some of the core capabilities that we have to build an end-to-end leveraged buyout agent. Um, you know, uh, it requires an automation interface to inhale massive amounts of unstructured public and private financial data, um, Excel sheets, PDFs, PowerPoints, go through some bespoke extraction algorithms with human-in-the-loop review.

**[15:47](https://www.youtube.com/watch?v=jVGCulhBRZI&t=947s)** And then once that data is actually structured in the right format, providing a copilot interface, uh, for the analyst teams to actually both get insights and generate reports over that data.

**[15:59](https://www.youtube.com/watch?v=jVGCulhBRZI&t=959s)** If you look at any enterprise search use case, that typically falls within the assistant UX. Um, Semux is one of our favorite, uh, customers in this space, where, you know, just being able to define a lot of different collections to different sources of data and providing more task-specific, specialized agentic RAG chatbots over your data, right?

**[16:18](https://www.youtube.com/watch?v=jVGCulhBRZI&t=978s)** Um, you know, it's basically a RAG, but you add like an agentic reasoning layer on top so that you can basically break down user queries, do research, and answer the question at hand.

**[16:30](https://www.youtube.com/watch?v=jVGCulhBRZI&t=990s)** And on the pure automation UX side, uh, we notice a lot of kind of use cases popping up around automa-automation and efficiency. And so one example is actually technical datasheet ingestion.

**[16:42](https://www.youtube.com/watch?v=jVGCulhBRZI&t=1002s)** Um, you know, we're working with a global electronics company. They have a lot of data sheets, uh, that need to be automatically processed and reviewed, and historically, it's taken a lot of human effort to actually do this.

**[16:54](https://www.youtube.com/watch?v=jVGCulhBRZI&t=1014s)** Um, so by creating the right end-to-end automation agent, you can basically encode the business-specific logic for parsing these types of documents, extracting out the right pieces of information, matching it against specific rules, and outputting the structured data into SQL.

**[17:11](https://www.youtube.com/watch?v=jVGCulhBRZI&t=1031s)** There's human-in-the-loop review, um, but if we're actually able to do this end-to-end, it transforms weeks of just like, you know, technical writer work, um, into an automated extraction interface.

**[17:24](https://www.youtube.com/watch?v=jVGCulhBRZI&t=1044s)** So that's basically it. Um, you know, for those of you who are less familiar, LlamaIndex is, uh, the most accurate, customizable platform for automating your document workflows with agentic AI.

**[17:34](https://www.youtube.com/watch?v=jVGCulhBRZI&t=1054s)** Um, our mission statement's evolved a little bit since the past few years. We're, uh, we're a very broad horizontal, uh, framework, oftentimes focused on RAG. Um, but if you're interested in some of the capabilities, uh, come talk to us, and then please come check us out at booth G11.

**[17:48](https://www.youtube.com/watch?v=jVGCulhBRZI&t=1068s)** Thank you. [audience applauding] [upbeat music]
