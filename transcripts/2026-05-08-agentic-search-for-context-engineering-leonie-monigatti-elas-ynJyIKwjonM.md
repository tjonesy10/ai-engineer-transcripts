---
title: "Agentic Search for Context Engineering — Leonie Monigatti, Elastic"
video_id: "ynJyIKwjonM"
url: "https://www.youtube.com/watch?v=ynJyIKwjonM"
upload_date: "2026-05-08"
date_precision: "exact"
duration: "1:03:13"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 8482
---

# Agentic Search for Context Engineering — Leonie Monigatti, Elastic

[Watch on YouTube](https://www.youtube.com/watch?v=ynJyIKwjonM) · uploaded 2026-05-08 · 1:03:13 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/ynJyIKwjonM-agentic-search-context-engineering))

## Transcript

**[00:00](https://www.youtube.com/watch?v=ynJyIKwjonM&t=0s)** [upbeat music] Everyone ready?

**[00:16](https://www.youtube.com/watch?v=ynJyIKwjonM&t=16s)** Yes.

**[00:17](https://www.youtube.com/watch?v=ynJyIKwjonM&t=17s)** Yes.

**[00:17](https://www.youtube.com/watch?v=ynJyIKwjonM&t=17s)** Awesome. Welcome to AI Engineer. Thanks for joining my session.

**[00:23](https://www.youtube.com/watch?v=ynJyIKwjonM&t=23s)** We are going to be talking about agentic search for context engineering today. My name is Leonie. I work at Elastic, the company behind Elasticsearch,

**[00:35](https://www.youtube.com/watch?v=ynJyIKwjonM&t=35s)** and usually I like to talk about retrieval on Twitter. Today, I'm super excited to be doing this in person. Uh, a little bit of housekeeping. If you want to access the slides and the code we will be looking at, you can scan the QR code.

**[00:51](https://www.youtube.com/watch?v=ynJyIKwjonM&t=51s)** So, let's start with why I'm excited about search and retrieval and hopefully why you are excited about it by the end of this workshop as well.

**[01:02](https://www.youtube.com/watch?v=ynJyIKwjonM&t=62s)** Who here has built an agent or some form of it before?

**[01:07](https://www.youtube.com/watch?v=ynJyIKwjonM&t=67s)** Awesome. Then you've probably... Then you're probably not intimidated by this, uh, image. You've probably seen some, some alternative to this one before. This is essentially what context engineering looks like.

**[01:21](https://www.youtube.com/watch?v=ynJyIKwjonM&t=81s)** So context engineering, when you talk about it, is the art or engineering techniques about how, from all of the possible context sources we have, how do we actually decide what goes into the context window so our LLMs can, uh, generate the best responses.

**[01:40](https://www.youtube.com/watch?v=ynJyIKwjonM&t=100s)** Often when we talk about this, we talk about context curation, and we mean this little, this little arrow from context sources to context window. But we're not giving this little arrow right there enough, uh,

**[01:55](https://www.youtube.com/watch?v=ynJyIKwjonM&t=115s)** credit, in my opinion, because what's powering this is the search tool or search tools that actually decide what goes from context sources to the context window. And today, we're going to be looking at the different search tools we have.

**[02:10](https://www.youtube.com/watch?v=ynJyIKwjonM&t=130s)** So this is my personal hot take. I like to th- say that context engineering is about eighty percent agentic search because it's this little box right here.

**[02:21](https://www.youtube.com/watch?v=ynJyIKwjonM&t=141s)** All right. Let's start with a little bit of history, and when I say history, I mean the last three years.

**[02:28](https://www.youtube.com/watch?v=ynJyIKwjonM&t=148s)** RAG. Um, when we started with RAG, the original idea was that we had a fixed retrieval pipeline, so the user message would usually mo-more or less word verbatim be used as a search query to be used usually as a vector search query to pull some data or chunks, uh, from a database.

**[02:53](https://www.youtube.com/watch?v=ynJyIKwjonM&t=173s)** And together with the retrieved context, it would-- the user message would go into the context window, and then it would be fed to the LLM.

**[03:02](https://www.youtube.com/watch?v=ynJyIKwjonM&t=182s)** Nice. This has clearly many limitations. So since this is a fixed pipeline, whether or not you actually need any context, you're still retrieving additional information, and in the worst case, that can actually confuse your LLM, right?

**[03:20](https://www.youtube.com/watch?v=ynJyIKwjonM&t=200s)** On the other hand, if you're only retrieving once, let's say you need some multi-hop retrieval. You're asking your LLM something more complex. Then if you're re-- only retrieving once, maybe the retrieved chunks, um, reveal some information about another search query you need.

**[03:38](https://www.youtube.com/watch?v=ynJyIKwjonM&t=218s)** Then you would actually might want to have a second round of search, right? So that's why we then moved on to agentic RAG.

**[03:48](https://www.youtube.com/watch?v=ynJyIKwjonM&t=228s)** So we replaced the fixed pipeline with now a search tool. So

**[03:54](https://www.youtube.com/watch?v=ynJyIKwjonM&t=234s)** now the agent can decide by himself, by itself, uh, whether or not to call the search tool and retrieve some information. So we don't have the problem anymore of do I actually need any information, and when I actually retrieve information, is this even relevant?

**[04:12](https://www.youtube.com/watch?v=ynJyIKwjonM&t=252s)** Do I need to retrieve more? Um, do I actually have to retrieve something, rewrite the search query? Um, yeah.

**[04:25](https://www.youtube.com/watch?v=ynJyIKwjonM&t=265s)** So we still only have one context source in this case, one database. Now, when we look at context engineering, the context lies in many different places, right? So we have context sources in local files.

**[04:41](https://www.youtube.com/watch?v=ynJyIKwjonM&t=281s)** So wh- when you think about your coding agent, you probably have your, um, coding project in or code files lying around in your local file system. Maybe you're using, um, some kind of working memory like a scratch pad.

**[04:55](https://www.youtube.com/watch?v=ynJyIKwjonM&t=295s)** So you're planning with your, um, agent what you want to do. Then you probably have something like a plan.md file.

**[05:04](https://www.youtube.com/watch?v=ynJyIKwjonM&t=304s)** When you have agent skills, you also have them usually in a local folder somewhere. We still have databases because many enterprises have their data stored in databases. Um, we have the web as another context source, and I know this is a super controversial, uh, image here because I did not commit to having the long-term memory in the

**[05:27](https://www.youtube.com/watch?v=ynJyIKwjonM&t=327s)** local file system or the database. This is, I think, currently a very big discussion. We can get into this in the Q&A if you like. But we also have long-term memory as another context source, right?

**[05:41](https://www.youtube.com/watch?v=ynJyIKwjonM&t=341s)** So how do we actually retrieve context from these? Usually, we have a set of, um, let's say, context source native search tools. So for the local files, you usually have something like, um, a search files, um, tool.

**[05:59](https://www.youtube.com/watch?v=ynJyIKwjonM&t=359s)** For skills, you usually have a skill loading tool. When you think about databases- We have a little bit more custom tools, so, um, something like a semantic search tool.

**[06:12](https://www.youtube.com/watch?v=ynJyIKwjonM&t=372s)** Maybe you also have something more, um, general purpose, like a tool that lets you execute entire search queries against a database like SQL, for example. For web, you have web search tools, and for memory, you have something like a dedicated memory tool.

**[06:30](https://www.youtube.com/watch?v=ynJyIKwjonM&t=390s)** If that's not overwhelming enough, we now also have something called a shell tool. Um, LangChain calls it shell tool. Anthropic calls it the bash tool. If you've experienced, uh, if you've played around with OpenClaw, it's called the exec tool.

**[06:47](https://www.youtube.com/watch?v=ynJyIKwjonM&t=407s)** But what all of these tools do is they let your agent run commands in the terminal, and that actually makes them super, uh, versatile because now you can let your agent, um, use CLIs to br- navigate your, um, and explore your local files.

**[07:04](https://www.youtube.com/watch?v=ynJyIKwjonM&t=424s)** So you can just run ls and grep to find, uh, data in your local file system.

**[07:12](https://www.youtube.com/watch?v=ynJyIKwjonM&t=432s)** If your database has a custom CLI, you can actually let the agent also use the shell tool, um, and interact with the database.

**[07:23](https://www.youtube.com/watch?v=ynJyIKwjonM&t=443s)** You could also let your agent write an entire ser-- uh, entire script from scratch, like connect to your database, run a search query.

**[07:32](https://www.youtube.com/watch?v=ynJyIKwjonM&t=452s)** Um, if your database is exposed via HTTPS, you can just run a curl command, interact with the database through the shell tool.

**[07:41](https://www.youtube.com/watch?v=ynJyIKwjonM&t=461s)** Speaking of curl commands, you can also, um, do web searches if you like. So this shell tool is super versatile, right? So the question and the topic of today is: what search tool do we actually need?

**[07:58](https://www.youtube.com/watch?v=ynJyIKwjonM&t=478s)** Do we only need a ser-- a shell tool? Do I need all of these?

**[08:04](https://www.youtube.com/watch?v=ynJyIKwjonM&t=484s)** And if you take home only one thing from today is that doing good search is incredibly difficult, and that's why we have many different techniques to do search, right?

**[08:16](https://www.youtube.com/watch?v=ynJyIKwjonM&t=496s)** We have vector search. We have keyword search. Even in vector search, we have dense embeddings, sparse embeddings, multi-vector embeddings. Then we have many different indexing techniques. So

**[08:29](https://www.youtube.com/watch?v=ynJyIKwjonM&t=509s)** depending on what kind of search requirements and latency requirements you have,

**[08:36](https://www.youtube.com/watch?v=ynJyIKwjonM&t=516s)** you will need to curate your own stack of search tools, right?

**[08:42](https://www.youtube.com/watch?v=ynJyIKwjonM&t=522s)** So today we're gonna be looking at a few of these. Unfortunately, we only have one hour, so I [laughs] cannot show you all of them. Um,

**[08:50](https://www.youtube.com/watch?v=ynJyIKwjonM&t=530s)** before we get into some code, I want to, um, give you a few fundamentals, um, of bui- building good search tools because

**[09:02](https://www.youtube.com/watch?v=ynJyIKwjonM&t=542s)** agentic search at the surface level seems very straightforward. The user makes a request. The agent calls the right tool with the right parameters. I see someone laughing. Um, the retrieval tool gives you the tool response, and then your agent, uh, responds to you with the correct answer.

**[09:25](https://www.youtube.com/watch?v=ynJyIKwjonM&t=565s)** At Elastic, we help a lot of internal and external teams build, uh, agents based to interact with Elasticsearch data, and the reality is that this can break in many different ways.

**[09:38](https://www.youtube.com/watch?v=ynJyIKwjonM&t=578s)** I'm just going to show you three, um, today. So the first is the agent doesn't call any tool. So this means the agent decides, "I actually can answer this question based on my parametric knowledge.

**[09:52](https://www.youtube.com/watch?v=ynJyIKwjonM&t=592s)** I don't need to u- use any, um, context retrieval tool." And the other, uh, problem is that the agent calls the wrong tool. I was recently talking to a colleague of mine.

**[10:03](https://www.youtube.com/watch?v=ynJyIKwjonM&t=603s)** I was asking him, "What was your, the most challenging aspect of your project?" And he was like, "You won't believe it, but it was really difficult to get the agent to actually not call the web search tool but call the database search tool."

**[10:18](https://www.youtube.com/watch?v=ynJyIKwjonM&t=618s)** Right. And then depending on how complex your parameters are for your search tools, it can also be quite challenging to get your agent to generate the right, um, search parameters, right?

**[10:34](https://www.youtube.com/watch?v=ynJyIKwjonM&t=634s)** There's many more failure cases, but we're [laughs] gonna limit this to, to th- these three today. So

**[10:41](https://www.youtube.com/watch?v=ynJyIKwjonM&t=641s)** I personally hate this slide because I feel like everyone in this room probably knows, um, that the tool description is the most important aspect. But anytime I see a tool description, it's like the least effort, one sentence, and then you're wondering why your agent isn't calling the right tool.

**[11:00](https://www.youtube.com/watch?v=ynJyIKwjonM&t=660s)** So arguably, this is a very long tool description. I'm not saying you have to write it like this. I'm just saying if you-- Just start with a core purpose.

**[11:10](https://www.youtube.com/watch?v=ynJyIKwjonM&t=670s)** If it works fine, great. But if you add more parameters or more tools and your agent is starting to struggle with calling the right, uh, tool, then maybe add some trigger condition.

**[11:26](https://www.youtube.com/watch?v=ynJyIKwjonM&t=686s)** When should this tool be used? When should this tool not be used? Especially if you have multiple tools, um, adding something like relationships is super important. Like, first call this agent skill before you actually call this tool or get some confirmation before you call this tool.

**[11:46](https://www.youtube.com/watch?v=ynJyIKwjonM&t=706s)** If you have the perfect tool description and your agent still doesn't call the right tool, then reinforce it in the agent system prompt. That should actually, um, help out in most cases.

**[11:58](https://www.youtube.com/watch?v=ynJyIKwjonM&t=718s)** Then I want to quickly touch on some, on, on the parameter complexity.

**[12:06](https://www.youtube.com/watch?v=ynJyIKwjonM&t=726s)** If you have a search tool that's just very simple in, in the sense that something like get customer by ID- It should be fairly straightforward for the agent to generate an ID parameter, given that it's a valid ID.

**[12:20](https://www.youtube.com/watch?v=ynJyIKwjonM&t=740s)** Um, same for if you're doing a semantic search, right? Gen-generating some valid string should be-- shouldn't cause any, any issues. But let's say if you want to have a semantic search tool, and instead of just giving, um, a topic, you now also want to give it some filter conditions.

**[12:41](https://www.youtube.com/watch?v=ynJyIKwjonM&t=761s)** Maybe you want to define the top K, then you start to have more parameters, right? This isn't re-- very complex here, but the longer the list of parameters you have, uh, the more difficult, um, it's going to get for the agent to generate the right ones.

**[12:57](https://www.youtube.com/watch?v=ynJyIKwjonM&t=777s)** And I think a very complex one for an agent is to-- when you have something that's more general purpose, like letting the agent, um, execute, um, entire search queries against a database.

**[13:10](https://www.youtube.com/watch?v=ynJyIKwjonM&t=790s)** So here I have ES|QL, which is the Elasticsearch Query Language. Could be a se-- Uh, could be SQL as well. So letting the agent write an entire SQL query from scratch can be quite challenging.

**[13:21](https://www.youtube.com/watch?v=ynJyIKwjonM&t=801s)** Most are pretty good, but, um, some aren't. So just keep in mind, um,

**[13:29](https://www.youtube.com/watch?v=ynJyIKwjonM&t=809s)** let's say the, the complexity of the parameter also is kind of a failure mode, and you can, uh, you, you might need to help the agent out with, um, a few of these if they, they are more complex.

**[13:44](https://www.youtube.com/watch?v=ynJyIKwjonM&t=824s)** Good. Let's look at some code. Okay. So

**[14:03](https://www.youtube.com/watch?v=ynJyIKwjonM&t=843s)** quick show of hands, who here has built some sort of agentic RAG, agentic search before?

**[14:09](https://www.youtube.com/watch?v=ynJyIKwjonM&t=849s)** Okay, about half. That's good. Um, so we're going to be looking at three things. Uh, I'm going to give you a quick recap or intro to the very vanilla agentic search demo.

**[14:23](https://www.youtube.com/watch?v=ynJyIKwjonM&t=863s)** And then I'm going to show you how easy it is to break this usual demo, and then we're replacing the semantic search tool with something more general purpose. So we're letting the agent write an entire search query from scratch.

**[14:39](https://www.youtube.com/watch?v=ynJyIKwjonM&t=879s)** And for these two examples, we will be using, um, a local Elasticsearch cluster as a context source. And then for the third part, I'm switching gears, and I'm going to be showing you how search over a local file system works, um, with the bash tool.

**[14:57](https://www.youtube.com/watch?v=ynJyIKwjonM&t=897s)** And then I'm also going to show... Or the shell tool. And then I'm also going to show you, um, some limitations of the shell tool and how you can expand it with custom CLIs.

**[15:10](https://www.youtube.com/watch?v=ynJyIKwjonM&t=910s)** All right. The example that we'll be doing today is I have the conference session data of this conference here. And let me sh-- let me start, show you this one.

**[15:24](https://www.youtube.com/watch?v=ynJyIKwjonM&t=924s)** So just a quick recap. We have an Elasticsearch database, and we're gonna be writing a semantic search, um, search tool. And for-- In the database, I have the conference session, um, already chunked.

**[15:45](https://www.youtube.com/watch?v=ynJyIKwjonM&t=945s)** You probably already know how to chunk and store data in a database, so we're skipping this part. This is not the important aspect.

**[15:55](https://www.youtube.com/watch?v=ynJyIKwjonM&t=955s)** So what do we need for an agent? An LLM? Oh, sorry.

**[16:01](https://www.youtube.com/watch?v=ynJyIKwjonM&t=961s)** We're gonna be using LangChain for this, um, session just because it wraps a lot of the complexity and, uh, I don't-- Like, it lets us concentrate on the high level concepts.

**[16:15](https://www.youtube.com/watch?v=ynJyIKwjonM&t=975s)** Also, it has some nice built-in features like, uh, the shell tool is built in, and it has some, uh, code samples for skill loading tools which we will be looking at later.

**[16:27](https://www.youtube.com/watch?v=ynJyIKwjonM&t=987s)** Okay. Switching back. I'm using GPT-5.4 nano for this demo.

**[16:34](https://www.youtube.com/watch?v=ynJyIKwjonM&t=994s)** Then we're defining a very simple system prompt. So the usual, "You are a search agent tasked with answering questions.

**[16:44](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1004s)** Um, you have access to different context retrieval tools and before answering a question," oops, "decide whether or not you need to retrieve additional context." To help the agent a little bit, I have some information about how the data is, um, structured in Elasticsearch.

**[17:01](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1021s)** So here we have a text field. It's comprised of the title of each session and the description of each se-session, and the text field is, uh, what actually gets embedded, um, as the vector embeddings for semantic search.

**[17:16](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1036s)** And then I also have some metadata fields. So for example, the day, the time, the room, um, the speaker's name. So since the metadata is not embedded, I can only run, um, filters over them, but not any semantic search, just for your information.

**[17:35](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1055s)** Okay. Now the interesting part. Let's build a semantic search tool. So how that works in LangChain is I have to first define an embedding model. In this case, I'm using the new Jina Embeddings V5 model.

**[17:53](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1073s)** Um, this is used to embed the search queries at query time. And the embedding model I'm putting in with-- putting it into my, um, Elasticsearch store together with the Elastic data to create a vector store.

**[18:12](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1092s)** And then- I can create a search tool. So in this case, I have-- all I have to do is I call the similarity search method. It takes in a search query, and in this case, I'm setting the limit or the top K to three.

**[18:32](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1112s)** This is a little bit of foreshadowing because I'm limiting the capabilities of this tool to just returning three search results, right?

**[18:43](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1123s)** What's nice in LangChain as well is that when you use the tool decorator up here, it lets you convert any Python function into a search tool-- Uh, sorry, into an agent tool.

**[18:56](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1136s)** So by default, it takes the, um, function's, uh, Python function's name as the tool name, and the docstring down here is going to, uh, convert-- g-going to get converted into the tool description.

**[19:12](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1152s)** You can see I'm breaking my own rule by having a very short tool description here. Why this works is because I only have one search tool here, right? So you will see I'm adding a few things later on, but it's not going to get, uh, very descriptive in this demo here.

**[19:32](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1172s)** So now we can, um, run a test and test it for a search query of regulatory constraints. And you can see it finds a talk by my friend Bilge on engineering AI systems under sovereignty constraints, and it also finds some more talks, one by Tejas and one by Pedro.

**[19:55](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1195s)** All right, let's plug it in. So we're plugging in the LLM, the system prompt, and the search tool. I'm leaving out memory. Obviously, this would be another core component of an agent.

**[20:08](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1208s)** In this case, I'm leaving it out to keep it kind of concise.

**[20:14](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1214s)** Now I can, uh, run a simple question like which sessions discuss regulatory constraints in AI systems? And you can see the agent first, uh, calls my semantic search tool.

**[20:31](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1231s)** It wrote a quite extensive search query, in my opinion, but it works. Um, it finds the right talk by Bilge.

**[20:41](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1241s)** Then it decided that that apparently wasn't enough, so it rewrote the search query, uh, but decided-- but got the s-very similar search results back. So after that, it decided that...

**[20:57](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1257s)** Sorry. It decided that it's now able to, um, respond with the right talks.

**[21:06](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1266s)** This is where most agentic search demos fail, but this is very brittle. Does anyone have an idea how we can break this?

**[21:19](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1279s)** Ask for something that's not in the database.

**[21:22](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1282s)** Yes, that's a good idea. Anything else? Asking it something that's not in the database would be something great. What about asking it, um, something where semantic search actually falls short?

**[21:41](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1301s)** Maybe something where we want to look for a keyword, a specific keyword.

**[21:47](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1307s)** Um, also doing something like filtering because we're-- in this search tool, we don't have any filters implemented, right?

**[21:56](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1316s)** So my, my choice of search query is which sessions should I visit to learn more about GEPA?

**[22:08](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1328s)** I'm not even sure... Like, I've heard people talk about GEPA. I'm not even sure if I'm pronouncing it correctly. Sorry. That's why I need to definitely attend this session. [chuckles]

**[22:20](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1340s)** So what you can see is the agent now calls the search-- semantic search tool, and this time it's looking for GEPA. So far, so good.

**[22:32](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1352s)** But now you can see it's actually returning a talk for, um, DeepMind's Gemma models. I guess from token-- from a tokenization perspective, it could be similar to GEPA or GEPA.

**[22:48](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1368s)** I don't know. Then it returns something on harness engineering. Not sure if that's necessarily related. And then a third one. I-- Clearly, none of these are related to GEPA.

**[23:04](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1384s)** Spoiler alert, I know there's a talk about GEPA or GEPA. Again, I think it's, like, right after this one. So we can see, uh, the search tool we just created, it's not very useful, or at least useful only for a very narrow scope of use cases, right?

**[23:26](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1406s)** What if we let the agent now write an entire search query from scratch? Let me show you how we can do this. So

**[23:35](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1415s)** we're now replacing the database tool w- that we had with an execute query tool. So we're letting the agent not only take in a, like, a, a ser-- like, a topic, but this time we're giving it an entire, uh, the search tool, an entire search query.

**[23:53](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1433s)** And I'm going to show you... Because this is quite difficult for an agent, uh, we're also combining it with a skill loading tool.

**[24:04](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1444s)** So doing the same thing. I'm setting up my LLM. You've probably noticed I'm switching to a little bit more powerful model here. So I'm switching from the GPT-5.4 nano to, um, the mini.

**[24:20](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1460s)** Because I am now anticipating that writing search queries is a little bit more difficult, so the nano is probably not powerful enough.

**[24:30](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1470s)** I'm using the exact same system prompt as before.

**[24:35](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1475s)** And now I'm creating a general purpose database query tool. Since I'm using Elasticsearch, I'm gonna be using the Elasticsearch query language, which is a piped query language for filtering, transforming, and analyzing data.

**[24:53](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1493s)** It looks something like this. Maybe it reminds you of SQL. It's a little bit different. It has different capabilities. Not important for this [chuckles] session. Um, but you can see when I connect to my client and then I use this query method from the ES|QL class and run this query.

**[25:13](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1513s)** You can actually see that there is a session by Samuel which talks a lot about GEPA. You can see here is a match. Here is another match.

**[25:26](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1526s)** So let's wrap this into a search tool.

**[25:34](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1534s)** You can see, um, this time I just used the, the query method again here, and the agent takes in the ES|QL query, um, as a parameter.

**[25:47](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1547s)** And I exchanged the tool description with something that said-- that's called execute an ES|QL query against the conference schedule indexed in Elasticsearch.

**[25:59](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1559s)** Notice anything different about how I wrote this search tool versus the other one?

**[26:13](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1573s)** This time I added a try/except block here for error handling. Generally speaking, you should have error handling, but since I'm anticipating that writing a good ES|QL query or a valid one is gonna cause more problems for the, the tool, um, I don't want the agent to just fail and then the whole system to crash.

**[26:37](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1597s)** So instead of-- Instead, I return the error response to the agent so it can kind of self-correct, rewrite the query.

**[26:47](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1607s)** Generally speaking, super important to have this, right, so the agent can self-correct. So

**[26:53](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1613s)** when we-- we can test this here. This is not important. Uh, then I'm plugging in the LLM, the system prompt, and my no-new search tool into the agent again.

**[27:03](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1623s)** And when I now, um, ask it the exact same question as before, "Which session should I visit to learn more about GEPA?"

**[27:13](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1633s)** You can see it calls the execute ES|QL query tool, and it generates something that looks like valid ES|QL.

**[27:23](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1643s)** I'm not expecting anyone to be very familiar with ES|QL. What's wrong with this is that

**[27:30](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1650s)** ES|QL doesn't use the percentage sign as a wildcard character. In ES|QL, you would use the asterisk. So in this case, it's actually looking for percentage sign GEPA percentage sign in the data as an exact match.

**[27:47](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1667s)** So that's why it's actually returning zero search results. And this is when you're working with, uh, search tools, also super important to think about. Is returning zero search results actually a valid response, or is it a failure mode, right?

**[28:07](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1687s)** Okay. How could I overcome this? I could probably write, um, a more descriptive tool description, give it a little bit more help on how to write better, um, parameters.

**[28:22](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1702s)** I could refo- uh, reinforce it in the system prompt, give it more instructions there. Or I could use an agent skill because ES|QL ha- uh, you need more documentation than just like a one-liner, right?

**[28:37](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1717s)** So now I'm going to show you how to add an agent skill.

**[28:44](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1724s)** So in this case, I'm going to be writing my own very short custom, uh, agent skill. Quick question. Who has u-used and played with agent skills before?

**[28:57](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1737s)** Okay. Good amount. So I'm gonna be writing a very short one here. Um,

**[29:08](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1748s)** there is official Elasticsearch agent skills available if you want to play around with it. In this case, I'm just, uh, using my own custom ones. So how that works is you have the, um,

**[29:22](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1762s)** the skill name and then also skill description, which gets injected into the system prompt. So only the, uh, if, if you write it in, in Markdown with the, I think, the front matter, right, that gets injected into, to the system prompt.

**[29:37](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1777s)** And then when you need it, um, more information on the agent skill is loaded into the context window, right? So it's called something like progressive disclosure, where you kind of add more information about the skill as you, as needed.

**[29:54](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1794s)** So in this case, I have some minimal instructions like, "Here's the basic, um, structure of an ES|QL query.

**[30:05](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1805s)** Um, ES|QL uses double quotes for string literals." Just some very basic syntax rules. And I also added some more information about the wildcard pattern, so it's not making this mistake again.

**[30:21](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1821s)** And then as I mentioned, LangChain has some boilerplate code you can just copy and reuse for, um, using agent skills. So I'm skipping over this. All you have to know is we have a tool...

**[30:35](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1835s)** a, um, skill loading tool, and it's get- it's getting inject, um... Sorry. It gets combined with a s- something called a skill middleware.

**[30:45](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1845s)** Skipping over this because this is not relevant for our session.

**[30:50](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1850s)** And now all I have to do is, um, edit, edit the tool description of my general purpose search tool. So

**[31:03](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1863s)** this is the exact same tool that I had before, except this time I'm now adding some relationship to... I'm saying always use Elastic, the Elasticsearch ES|QL skill to generate the ES|QL query before using this tool, because otherwise if the agent then still uses this tool first without, with- without,

**[31:28](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1888s)** um, using the agent skill, then that would be a shame, right?

**[31:34](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1894s)** I'm doing the exact same. So I'm reinforcing this now in the system prompt. I'm saying the same thing to use the, um, Elasticsearch a- agent skill first before calling the general purpose search tool.

**[31:47](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1907s)** And now I'm plugging it into the agent again. So this time LLM system prompt. For the skill loading tool, I have the skill middleware and then my general purpose ES|QL query tool.

**[32:01](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1921s)** And now when I let the, um, ask... When I ask the agent which session should I visit to learn more about GEPA, you can see it first, first loads the skill.

**[32:12](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1932s)** So it actually loads everything that's kind of in the body part of the skill into my context window.

**[32:23](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1943s)** And then it generates, this time, a very valid ES|QL with the asterisks as my percentage, uh, as my wildcard characters. And you can see it actually finds the right session.

**[32:39](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1959s)** And now it tells me that at ten forty, so after this session, I should be going to this session to learn more about GEPA and learn how to pronounce it correctly.

**[32:52](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1972s)** Okay. What's also cool about this is now the agent can techn- do a lot of things, right? It can also do aggregations.

**[33:05](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1985s)** So if I ask it something like how many sessions are on April 8th, you can see again it loads the, um, Elasticsearch ES|QL tool.

**[33:17](https://www.youtube.com/watch?v=ynJyIKwjonM&t=1997s)** Um, and then it writes an ES|QL query. Whoops.

**[33:23](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2003s)** It writes an ES|QL query that's using a filter, so it's filtering for April 8th. And then it also does an aggregation, some, some counting, and tells me today there are twenty-seven sessions.

**[33:40](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2020s)** This is nice because if I just do a search, let's say I ask it to tell me which sessions are on April 8th, and it only runs a filtered search, right?

**[33:51](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2031s)** So just imagine it would give me a list of all twenty-seven sessions that are today, and we let the agent count how many sessions there are.

**[34:03](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2043s)** That would probably not be so good because we all know agents or LLMs are notoriously bad at counting things. Um, and also it would, um, fill up your context window, right?

**[34:14](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2054s)** So by letting the agent do its own calculation, so letting... Like outsourcing the calculation part into the search tool is actually quite an efficient way to do this, right?

**[34:30](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2070s)** Any questions so far? Okay. Let's switch gears. Um, this is a very prominent topic at the moment.

**[34:49](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2089s)** Maybe you've heard the discussion about all an agent needs is a shell tool and a file system. So I work at Elastic, but I don't discriminate. Let's look at file systems and how to do this, 'cause I think it's a very interesting, um, topic in general.

**[35:07](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2107s)** So what I did here, um, I prepared the data this time in a local file system. So I have a folder called session data, and in here I have, uh, for each type of session, like, uh, keynotes and workshops, I have another folder.

**[35:26](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2126s)** And in there there's, uh, per session one file. Looks something like this, so with a title, some metadata and a description.

**[35:38](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2138s)** And now, um, I'm going to show you how you can use the shell tool with this.

**[35:48](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2148s)** So I'm switching back to the GPT-5.4 nano because LLMs are just generally good at, um, navigating file systems, writing, uh, shell commands. So GPT-5.4 nano is sufficient in this case.

**[36:05](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2165s)** I define another system prompt. So the first part of the system prompt is, uh, exactly the same as the one we had before.

**[36:18](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2178s)** And what I'm replacing this time is instead of explaining how the data is structured in Elasticsearch, I'm explaining how the data is structured in my local file system. Um-

**[36:31](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2191s)** Okay. So let's use the shell tool. I have to give you a disclaimer. Using the shell tool can be risky since giving your agent access to a terminal

**[36:47](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2207s)** can make it delete files or do other things you don't want it to do. So always recommended to, uh, use it in a sandbox environment. Also, in LangChain it doesn't have any safeguards by default, so please be careful when using this.

**[37:05](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2225s)** But other than that, it's very easy to use. So you can just use, uh, import the shell tool and instantiate it here. And here you can see how you would use it.

**[37:16](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2236s)** So it takes in the commands parameter. So when I say echo hello world, you can see down here it actually prints hello world into my terminal.

**[37:28](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2248s)** And then all you have to do, again, plug in the LLM, the system prompt, and the shell tool. And now you can ask it this exact same thing we had earlier.

**[37:40](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2260s)** So are there any sessions about GEPA? And you can say, as you can see here, it's called the terminal here, but it's the, it's ca-- it, the agent calls the, uh, shell tool, and it actually writes a few commands.

**[37:55](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2275s)** So first it's looking at the folder structure, and then it runs, um, some grep commands. So it's looking for GEPA in the session data, and I think it's looking for the first fifty entries.

**[38:10](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2290s)** And so you can see it saw the, um, the folder structure, and then it also found the one session we were talking about earlier. But since I was only looking at the, the first fifty and only fou-found one session, it decided that it should probably look at the entire session data.

**[38:31](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2311s)** So it finds the exact same session again. So this time it decides, okay, then I should probably look at the contents of this session.

**[38:40](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2320s)** So now it reads the entire file content,

**[38:45](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2325s)** and here you can see the, the session information, um, as a tool response. And then at the end, the agent tells me which session I should visit.

**[39:01](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2341s)** Okay. grep works based on exact matches, right? And, um, regex. And I just want to show you this because I think it's funny how, like, surprisingly good agents are with Bash because they kind of can cheat at semantic search.

**[39:23](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2363s)** I, I... Let me show you this. So when I ask it which sessions discuss handling regulatory constraints, this was our semantic search query from the beginning.

**[39:39](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2379s)** You can see it again looks at the folder structure, and then it, the first command it, or the first search it does, it's looking for regulat-- It's fair. It's looking for regulation, for regulatory.

**[39:55](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2395s)** I guess that's, that's a fair start. But then it goes ahead, and now it just chains a bunch of synonyms together. So it's looking for compliance. It's looking for constraints.

**[40:06](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2406s)** It's looking for GDPR. It's looking for governance. Yeah, I guess that's fair.

**[40:13](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2413s)** Um, I think it actually finds the, finds a bunch of sessions. So it's like, okay, let me try a bunch of other synonyms. So now it's looking again for, uh, regulate, compliance, GDPR, sovereignty.

**[40:29](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2429s)** Um, I think, yeah, the list goes on. It's just looking at a bunch of different synonyms. And it actually is successful with this, and it finds the session by Bilge and returns the session information and then, um, is able to respond correctly.

**[40:51](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2451s)** I guess it works. Is that the most efficient way to do this?

**[40:56](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2456s)** Probably not. I mean, just as an example. So let's say you, you want to search for something like movies with animal superheroes or something. Do you really want to do-- your agent to search for a list of all the animals possible when you find all the superhero movies with animal superheroes?

**[41:18](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2478s)** Probably not. So it works. Is it the best? I let you decide.

**[41:27](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2487s)** So at the moment, there's many different semantic search alternatives to grep. Um,

**[41:36](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2496s)** I think there's one by LlamaIndex called Semtools. There's a really cool one by Lighton which is called Colgrep, based on multi-vector embeddings.

**[41:47](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2507s)** Al- also, there's one by our own Jina that's called JinaGrep. So today I'm going to show you how easy it is to actually, um, use this together with your agent.

**[41:59](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2519s)** So all you have to do is go ahead and install the JinaGrep CLI.

**[42:06](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2526s)** And then all, all you have to do is tell your agent that it now has access to this tool, or to this CLI. So this is the exact same system prompt as I had earlier.

**[42:20](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2540s)** Now with the difference that I'm explaining to it, um, that it has JinaGrep and how JinaGrep works, how it should use it.

**[42:32](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2552s)** Here are some examples of how you would use JinaGrep.

**[42:37](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2557s)** Just a disclaimer, JinaGrep has many different modes. You can use it for, um, classification, you can use it for re-ranking. Today, I'm just showing you how to use it for semantic search.

**[42:49](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2569s)** And at the end, I'm also explaining to the agent when it should use grep and when it should use JinaGrep, just so it knows for exact matches, you probably still want to use grep, and for, um, more semantic search or fuzzy queries, use, um, JinaGrep.

**[43:07](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2587s)** And then plugging this in to my agent again.

**[43:13](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2593s)** And when I now run the exact same semantic search query we had earlier, so which... Oops.

**[43:21](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2601s)** Which sessions discuss handling regulatory constraints? You can see the same behavior. So it calls the terminal tool. It first explores the, uh, folder structure, and then it actually, on the first try, is able to correctly use JinaGrep.

**[43:37](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2617s)** So it's looking for regulatory constraints, and boom, it actually finds, um, the session by Bilge on the first, first try.

**[43:48](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2628s)** Ba, ba, ba. Finds a few others because it's looking for 10. Um, it says returned top k- top k of 10.

**[43:56](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2636s)** And then it's able to answer me correctly. Nice.

**[44:02](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2642s)** All right. Any questions so far? Good. Then I'm switching back. [sniffs] [coughs]

**[44:23](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2663s)** So we were looking at a bunch of different tools today. We saw how big the tool landscape is. Um, I showed you a few of the, um, search tools we have.

**[44:34](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2674s)** Now, some practical recommendations on when should you actually use what. [sniffs]

**[44:42](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2682s)** So maybe let's start with this. If you're looking for just one silver bullet tool, that's probably not the right way to go.

**[44:52](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2692s)** Again, if you're-- if you think about it, doing good search is incredibly difficult. So ideally, you want to have or curate the right set of search tools for your agent's search behaviors.

**[45:09](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2709s)** And you want to have a combination of specialized tools and a combination, uh, and, uh, general purpose tools. So specialized tools are something that the agent can use out of the box, something with a very simple c- uh, parameter.

**[45:26](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2726s)** Something where you're not h- where you don't need a very powerful LLM. You know the agent isn't going to make a lot of mistakes. The agent can just use this tool out of the box.

**[45:36](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2736s)** So at Elastic, we like to think about this, about of having a low floor. So this is a concept from user experience where the agent can just

**[45:47](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2747s)** u- use a tool, doesn't make many mistakes. It's also efficient, so it doesn't have to run your tool multiple times. You can think about this as the semantic search tool we had earlier.

**[45:59](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2759s)** Maybe you need to look up customers by ID a lot of the time, then having a specialized tool for that exact operation would be helpful.

**[46:10](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2770s)** But then you also want to give the agent a high ceiling. That means

**[46:16](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2776s)** for unexpected queries, for complex questions, you want the agent to still be able to handle these questions, right? And not be-- have, like, these limited, uh, specialized tools and be like, "I c- I cannot solve this."

**[46:33](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2793s)** So for this case, something like a shell tool or the very, um, general purpose one we had earlier of, um, q- a query execution tool would be very helpful.

**[46:45](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2805s)** But the problem with the query execution tool or the shell tool you saw ear- earlier is, since it's so general purpose, the agent sometimes might need more iteration to, iterations to actually get to the right answer, right?

**[47:02](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2822s)** So this is my, my practical recommendation of having a balanced set of search tools, um, of a low floor and high ceiling.

**[47:14](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2834s)** This is all nice when you already know your agent's behavior.

**[47:18](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2838s)** But if you don't know your agent's query behavior yet, then I would recommend to start with a general purpose tool.

**[47:28](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2848s)** Then log your agent's behavior. Generally speaking, logging your agent's behavior [chuckles] I recommend it. Um, but if you notice maybe your agent is taking four or five tool calls per question, that's too many tool calls.

**[47:47](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2867s)** Then you probably-- that's probably an indicator that the tool your agent has is too difficult for it to use. Then definitely look at what the agent's actually trying to solve.

**[47:58](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2878s)** Maybe scope out something more specialized in that case. Right. [sniffs]

**[48:06](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2886s)** Also, if you notice specific, um, query behaviors. This is what I personally did with my, [chuckles] with my test OpenClaw. I was-- Uh, it has the exec tool, and I, um, started logging its behavior, and obviously, I was playing around with databases.

**[48:23](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2903s)** So after three days, I was asking it, "What kind of interesting patterns do you see?" And it was recommending me actually to, um, implement some specific, uh, search tools, uh, to interact with the database because it was out of the box only using the, the exec tool.

**[48:40](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2920s)** All right. Start with general purpose tools if you don't know your user's behavior yet, log what breaks, and add purpose-built interfaces.

**[48:49](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2929s)** Yeah, that's [chuckles] was a lot to take in. Um,

**[48:54](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2934s)** I'm sure you have lots of questions, so I'm opening it up for Q&A. And otherwise, on your way out, don't forget to grab yourself some stickers, and then thank you for joining my session. [audience applauding]

**[49:16](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2956s)** Yes, I think there's a mic coming.

**[49:20](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2960s)** Thank you. Um, so would you say the tool stack you need is also mostly dependent on the model you're willing to use? So if you're using a very good model, it might be fine using the shell tool or search tool, but a very small model, a light agent might need more specialized tools, or?

**[49:37](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2977s)** Yeah. Actually, uh, we-- I think in our internal testing, we noticed that a more powerful model actually reduces the error rate of, um, for the parameters by a f- I don't know the numbers exactly, but it was a very big amount where it reduced the error rate.

**[49:54](https://www.youtube.com/watch?v=ynJyIKwjonM&t=2994s)** So having a stronger model definitely helps, um, for the general purpose tools. But I think you cannot expect, uh, just because you have a very strong model that there's gonna be no, no errors, if that makes sense.

**[50:08](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3008s)** It does.

**[50:09](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3009s)** Yeah.

**[50:19](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3019s)** Thanks for the nice talk. Um, I have one question. Maybe it's slightly off topic, but, um, so now we are talking about agentic RAG, but it comes with the drawback of having higher latency against typical RAG.

**[50:33](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3033s)** So would you recommend of having, like, a second pathway for simple RAG for fast answers? And how would you, like,

**[50:43](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3043s)** uh, guide the agent to actually choose the right one? Because I think it's hard to say which question should be answered by agentic RAG or by simple RAG.

**[50:54](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3054s)** That's a good question. I, I don't think I have a, have a good answer on, like, on the top of my head right now. I'm thinking-- I was-- Maybe something related I was asked recently, if you have a RAG system, should you replace it with agentic RAG?

**[51:13](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3073s)** And I guess this is kind of going in the same direction of when do you actually need agentic RAG, right? Um,

**[51:25](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3085s)** probably for a lot of use cases. I know RAG has been killed many times, but I think the reality is that RAG is still very effective for many use cases.

**[51:38](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3098s)** Um, how would you actually switch between RAG and agentic RAG? I'm not sure because I assume it's, again, it needs some kind of almost agentic logic of switching between them.

**[51:52](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3112s)** So I'm not sure. I'm sorry.

**[52:08](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3128s)** In such cases, uh, like, um, when you have, uh, the wildcard in the GEPA, uh, example, uh, why can't we just, um, perform a hybrid tool that maybe search and replaces, uh, common wrong, uh, wildcard symbols coming from

**[52:33](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3153s)** SQL with the correct ones, for instance?

**[52:38](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3158s)** Mm, I'm not sure if I understood your question correctly.

**[52:42](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3162s)** I mean, um, there are cases in which, uh, the agent does- doesn't know the how to write the, uh, correct query because maybe he thinks, uh, the placeholders, uh, coming from SQL, um, apply it to ES|QL.

**[53:04](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3184s)** But, uh, so why don't we perform a hybrid tool that, um, deterministically, um, uh, search and replaces the wrong, um, placeholder, the, the percentage symbol with the asterisk?

**[53:23](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3203s)** Yeah. Actually, so the, the example I showed you of using the agent skill wasn't necessarily the, the ne- necessary solution for it. You can also, um, add just some very simple instructions on, for ES|QL, don't use, um, the percentage sign as a wildcard character.

**[53:44](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3224s)** It actually works. I tried it when I was building the, the demo. Um, but then when the agent now runs in the next issue, then you start adding the next piece of documentation, then you can kind of start writing the entire ES|QL document- mentation from scratch into your system prompt.

**[54:03](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3243s)** And yes, for the demo purposes, it, it would have worked, but it's probably not how you would do it necessarily when you're building something more robust, right? Because if you just a- add like little, like, band-aids every time, uh, you run into an error, then

**[54:21](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3261s)** what happens when you run into the next edge case? Does that make sense? Yeah.

**[54:33](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3273s)** Hi. Thank you for a really wonderful, um, presentation. I have a question. Uh, in the demo, we have Walk through the agentic search with DB query tool and also another one with shell tool.

**[54:45](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3285s)** Would you recommend in the practical use we can also kind of, uh, use-- combine both tool and then we validate the result from each of tool, and then we kind of add the confidence of the result from the LM?

**[54:59](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3299s)** Would you like recommend doing this in a practical use?

**[55:02](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3302s)** Yes. Yes. That, that's a great question. Also, again, I'm kind of cheating in this demo, right? Because I'm only showing you one tool per demo. In reality, you would have something more like a bunch of different tools where you then have to, um, decide which-- or the agent has to decide which tool to use.

**[55:21](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3321s)** I think there was a very interesting blog post by Vercel, I believe, and they did an experiment. I think it's called... If you want to look it up, I think it's called Testing is-- If Bash Is All You Need is the title, I think, of the blog post.

**[55:36](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3336s)** And they actually kind of benchmark or tested an agent with a Bash tool, an agent with a f-- just file search tools, I believe, and an agent with database tools.

**[55:50](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3350s)** And in the end, they also had one agent with a Bash tool and the database tool, and they noticed that was super interesting. Uh, for a specific set of queries, um,

**[56:04](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3364s)** where you have analytical queries, this is a specific use case. Actually, the database tool was more effective, but on the other hand, the file search tool was very effective, as you saw, for just quickly finding things.

**[56:19](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3379s)** But the very interesting aspect was the hybrid agent with the Bash tool and the, um, database tool was actually achieving the highest, um, like, highest accuracy because at first, I believe it was first using the database tool and then verifying the results with the shell, with the shell tool, and that led the agent to actually achieve better

**[56:44](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3404s)** accuracy. So I think that was a very interesting way, um, and behavior to see in, in agents.

**[56:51](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3411s)** Thanks for sharing.

**[57:04](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3424s)** Um, one second question. Um, so if we use the semantic search tool, I think in practice you probably would use some kind of threshold to cut the results to not get something if there's no answer.

**[57:20](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3440s)** But in the agen-agentic regime, would you then say, "Okay, let's put a conservative threshold such that we don't confuse our agent," or would you say the agent is smart enough, even if we retrieve results that are not really relevant, it will good enough to, to, to notice that?

**[57:40](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3460s)** Yeah. That's a great question, actually. Um, so in the examples, you probably saw some where the agent was returning-- I think in the last JinaGrep example, you see it's actually returning the top K results, where only the first one is the actual relevant one.

**[57:57](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3477s)** And I think, um, because the agent does a little bit of reasoning over whether the search results are relevant to the search query, I think it's much better or they're much better today at kind of weeding out what's not relevant.

**[58:11](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3491s)** But then you kind of run into the risk if you have longer running conversations that kind of these search results sit in your context window long term could have the problem of confusing your agent long term.

**[58:24](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3504s)** So I think it kind of-- it depends on h- your use case of how,

**[58:33](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3513s)** um, your-- like, how your agent can handle, like, irrelevant search results. But generally speaking, based on search results, it can filter out what's irrelevant.

**[58:46](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3526s)** Thanks.

**[58:57](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3537s)** Uh, thank you for the talk. Amazing. Um, are you utilizing sub-agents for these search queries? Because, yeah, if we let them decide to, is it relevant to use a question like, yeah, it's done in Ragas framework, for example, for evaluation.

**[59:13](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3553s)** I mean, sub-agents would help a lot. Do you have any experience with them?

**[59:17](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3557s)** Unfortunately not. I have not played around with sub-agents yet. I can only tell you that I know, for example, I believe in Claude Code, they're using sub-agents for doing specific search tasks.

**[59:29](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3569s)** I think there was a blog post on how they're actually using a sub-agent to, um, answer specific questions about Claude Code because it's kind of like a niche question a user would ask.

**[59:42](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3582s)** So in this case, they kind of outsourced, um, the expertise to a sub-agent. So having a sub-agent for specific niche questions I think would be interesting, but I don't have too much ex-- like, experience on it.

**[59:58](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3598s)** Okay, thanks. Uh, can I ask another question?

**[1:00:01](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3601s)** Sure.

**[1:00:02](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3602s)** Um, damn, I forget. Sorry. [laughs]

**[1:00:07](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3607s)** No worries.

**[1:00:07](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3607s)** I try to catch up later. [laughs] [laughs]

**[1:00:26](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3626s)** Um, yeah. Uh, kindly, yeah, off topic, but, um, you talked about skills, and the big benefit of skills is just have the description in the, uh, system prompt, and whenever needed, we need to load this full skill.

**[1:00:42](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3642s)** Um, do you have any recommendation when and how to clear the system prompt again? So because we want to keep the context window small and maybe for a long, um, session we might have up to ten skills, full skills in the context.

**[1:00:59](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3659s)** Mm.

**[1:00:59](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3659s)** And yeah.

**[1:01:00](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3660s)** I'm not sure. Joe, do you have a better answer, like have an idea?

**[1:01:04](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3664s)** So what we're doing behind the scenes is that we load the skills, like the definitions within the prompt, but then we use the file store to like offload like things within the context.

**[1:01:15](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3675s)** So that when the context is building up, when you're loading ten or eleven or twelve skills, we basically refer to, we replace the context and the messages with the referral where, where it is in the file store, and yeah.

**[1:01:27](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3687s)** So we keep the context very small. Sorry. I, I've finished that bit, yeah. [laughs]

**[1:01:36](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3696s)** Um, but yeah, so like the way that we are doing it behind the scenes is that we're, we're, we're providing like that kind of progressive disclosure of skills. So we're providing those, um, the skill names and descriptions, the location within the file store, and then from the file store we're loading into the context window when we need

**[1:01:57](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3717s)** that skill, and then we offload it once it's, once it's the prog- you know, the context window progresses ahead of time around that. So we have this kind of more on-demand, uh, one around that.

**[1:02:09](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3729s)** And that's the same with our like compaction, like com- of context, and that's what I would advise you to do. Like for some of the questions too, try and use the file store as much as you can and have those tools as well, like being able to grep the file store for when you wanna see previous tool

**[1:02:25](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3745s)** results and then, and then, uh, use it from there.

**[1:02:33](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3753s)** Thanks. That's my colleague Joe from Elastic as well. [laughs]

**[1:02:40](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3760s)** Awesome. If there are no more question, I will let you guys go into the coffee break. Again, don't forget to grab yourself some stickers, and happy to catch up in the halls if anyone's interested.

**[1:02:54](https://www.youtube.com/watch?v=ynJyIKwjonM&t=3774s)** Thanks so much. [clapping] [outro jingle]
