---
title: "The 100-Tool Agent Is a Trap - Sohail Shaikh & Ankush Rastogi, Prosodica"
video_id: "vh2VGuQ3zhY"
url: "https://www.youtube.com/watch?v=vh2VGuQ3zhY"
upload_date: "2026-06-28"
date_precision: "exact"
duration: "28:27"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3520
---

# The 100-Tool Agent Is a Trap - Sohail Shaikh & Ankush Rastogi, Prosodica

[Watch on YouTube](https://www.youtube.com/watch?v=vh2VGuQ3zhY) · uploaded 2026-06-28 · 28:27 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/vh2VGuQ3zhY-100-tool-agent-is-trap-scaling-semantic))

## Transcript

**[00:01](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1s)** Hi, everyone. Thanks for being here. Uh, I am Sohail here, and along with me is Ankush. So, today we'll be talking about a mistake that looks harmless at first, giving-- which is basically giving an AI agent every tool access it might ever need all at once.

**[00:20](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=20s)** So, basically that approach works well in a demo. It might even work with, uh, a small number of tools, like, like say for example, ten tools. But once the catalog grows, uh, the agent gets slower, uh, it might become more expensive and less accurate as well.

**[00:40](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=40s)** That is why we are calling it "the hundred tool agent trap". In the next half an hour or so, we'll show h-why it breaks, what the numbers look like, and how semantic routing with just-in-time context can help us fix this problem.

**[00:57](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=57s)** So, a quick introduction about myself. I am Sohail Shaikh. Um, I'm currently working as a data scientist with Prosodica. My background spans across AI, NLP, marketing, analytics, and even engineering.

**[01:13](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=73s)** My current focus is on applied AI, NLP, and conversational intelligence, along with RAG systems. I'm especially interested in making AI systems more reliable, measurable, and even scalable beyond the demos in production.

**[01:31](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=91s)** And I'm Ankush Rastogi. I work as a senior data solutions engineer at Prosodica. I have spent more than a decade in AI, data engineering, and production systems. My focus is the engineering side, so it's not about what's gonna work in notebook, but whether it's going to survive in with real load,

**[01:56](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=116s)** real user, and real failures. So that is the angle we are taking today.

**[02:04](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=124s)** Sohail will focus more on the model and routing behavior, and I will focus more on system design, implementation, and production trade-offs.

**[02:15](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=135s)** Awesome. Thank you, Ankush. Um, so let's get into it.

**[02:20](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=140s)** So let's imagine a common design. Um, you tend to build a system, and it can do many things. Say, for example, querying a database, sending an email, um, even checking a calendar or looking up an order, calling an API, and so on and so forth.

**[02:39](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=159s)** The simplest approach over here would be to give a model every tool definition on every request. Every function name, um, every description, and even every JSON schema will go into the prompt, whether the user might need it or not.

**[02:55](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=175s)** So that, we are calling that as a fat agent. At small scale, it feels fine. With ten tools as well, uh, the model might usually pick the right one.

**[03:05](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=185s)** The demo looks good. Then the product grows. Um, ten tools might become thirty, or it will keep on increasing, and eventually the model starts calling the wrong function, con-starts confusing similar tools, may invent tool names, and even take longer to respond. [clears throat]

**[03:28](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=208s)** The important point is basically the design does not fail because one tool is badly written. It fails because every request is forced to carry the entire catalog. So, let's look here.

**[03:42](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=222s)** There are, say for example, uh, seven hundred and forty-one tools in your, uh, in your entire schema, but-- and it will lo-basically take up to hundred and twenty-seven thousand tokens just to have all those tool descriptions in it.

**[04:00](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=240s)** And this is even before the user-user's actual question is even considered. So, basically this will lead to context overload, and, uh, we need to manage that properly.

**[04:15](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=255s)** So, on this slide, we see why it is failing and why the accuracy collapses beyond a point. So, when you look at the accuracy curve, with the ten tools, fat agent will get the tools right almost seventy-eight percent of the times.

**[04:32](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=272s)** That is not perfect, but it's usable. At almost a hundred tools, the accuracy drops to around forty percent. Less than half of the tools that are called are the correct tools.

**[04:45](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=285s)** And if it grows beyond that, like say for example, in, uh, over here, at seven hundred and forty-one tools, the accuracy will be m-a mere thirteen point six percent.

**[04:55](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=295s)** So, in short, it's roughly one correct tool out of eight tools. So, when we compare it with the semantic router, semantic router behaves very differently. It stays above eighty-three percent across the same catalog sizes.

**[05:11](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=311s)** That is because the model is not choosing from hundreds of tools. It's choosing from a small and relevant set. One reason the fat agent fails is because it's lost in the middle problem.

**[05:24](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=324s)** Model pays stronger attention to the beginning and end of the long context. When hundreds of tool schemas are packed into the middle, the model does not reliably use them.

**[05:35](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=335s)** So we end up pay, uh, paying for a huge prompt, and that prompt makes the decisions even harder.

**[05:45](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=345s)** So, two more reasons over here. [clears throat] First is the latency, and the second is the cost. So we saw, uh, in the earlier slide that accuracy was a big problem.

**[05:56](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=356s)** Another issue is with latency and cost over here, as we can see. So, like say for example, if we have seven hundred and forty-one tools, we saw that it requires almost hundred and twenty-seven thousand tokens.

**[06:11](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=371s)** Uh, that will include the tool description and the schema text. So that cost is basically being paid on every request. At 100,000 requests a day, if you push this into production, uh, you are sending in billions of tokens just to describe those tools.

**[06:30](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=390s)** And with just-in-time routing, the prompt may include only three to five relevant schemas, closer to about 1,000 tokens. That is roughly a 99% reduction in tool context tokens. Another issue is latency. [clears throat]

**[06:46](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=406s)** With fat agent approach, time to first token grows as the tool catalog grows, because the model has to process a larger prompt before it can answer the user question.

**[06:57](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=417s)** So, say for example, if you have 500 tools in your agent, the fat agent path can push first token latency past five seconds. So this is specifically important if your product is real-time, because this will take a longer time to respond, so, which will make the design feel slow and unpredictable.

**[07:22](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=442s)** So, and with, uh, semantic routing, it might feel more responsive, and it will be more real-time in a way.

**[07:33](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=453s)** Here is the clean comparison. So on the left side, we have a fat agent design, and on the right side, we have a semantic router design. So

**[07:45](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=465s)** in the fat agent design, every schema is loaded for every request, no matter what the user asked.

**[07:54](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=474s)** And because of that, the catalog will grow, the prompt will grow,

**[08:00](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=480s)** due to which the latency will rise and accuracy will drop.

**[08:04](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=484s)** The agent also becomes one large monolithic, which makes it hard to test, risky to update, and even painful to debug. But in the case of semantic routing design, the agent does not start with every tool.

**[08:24](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=504s)** So in this case, the router first look at the user's query. It retrieves the three to five most relevant tool, and then it injects only those into the model call.

**[08:39](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=519s)** So the context stays small, latency stays stable, and the accuracy holds because the model is choosing from a focused list instead of giant catalog. This is-- Okay, so there is, uh, one important caveat here.

**[08:56](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=536s)** If you have fewer than 20 tools, a router may be unnecessary. Just load the tools directly. But once you passed 50 tools in the production system, then just defining router-based, uh, schema make more sense.

**[09:19](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=559s)** Thanks, Ankush. So let's now look into how semantic routing works. If you have built a RAG system previously, this will feel pretty similar to that. The difference is that we will retrieve tools instead of the documents.

**[09:36](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=576s)** So at the first stage, say for example over here, each tool will have a clear description. For example, a search flights tool, uh, a check calendar availability tool, or retrieve customer order status, say for example.

**[09:51](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=591s)** The second step would be those descriptions needs to get embedded and stored in a vector index. This is usually done offline when the tool catalog is created or updated.

**[10:06](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=606s)** At the runtime, the user will ask a question. We embed the user query with the same embedding model. Then we search that vector index for the tools with the description that are closest to the query.

**[10:23](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=623s)** So the router will then return the top K tools. Often K would be three or five tools that matches the user query, and only those selected schemas will get injected into the model call.

**[10:38](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=638s)** So this is the whole pattern. The-- At the first step, you need to index tool descriptions offline,

**[10:45](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=645s)** then retrieve relevant tools at runtime, and keep the model's context focused. So in short, the idea is pretty simple. Semantic routing is basically a RAG for tools. Um, if you already have an embedding model and vector database in your stack, most of the infrastructure is already familiar to you.

**[11:10](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=670s)** Thank you, Sohail. Now we will deep dive into just-in-time context injection. So semantic routing is the retrieval layer,

**[11:22](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=682s)** and just-in-time context injection is the context m-management strategy. So in the case of fat agent approach, it loads everything before the query is understood, due to which the model receives a huge list of tools first, and then it tries to reason through it.

**[11:45](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=705s)** Just-in-time context does the reverse. It will wait until the query is known, then it will inject only the context needed for that request.

**[11:58](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=718s)** I mean, this is not a new software idea. We have used lazy loading, just-in-time compilation, and on-demand resource loading from years. We are just applying the simple and same principle to the LLM context.

**[12:16](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=736s)** Anthropic has written about this pattern with on-demand tool loading through MCP. Their report token usage went from one fifty K tokens down to two thousand, which is ninety-eight point seven percent token reduction.

**[12:36](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=756s)** That is the signal. Large tool catalog should not be dumped into the, into every prompt. They should be retrieved when needed.

**[12:47](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=767s)** So moving to the next slide, let's talk about how to evaluate this fairly.

**[12:56](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=776s)** We measure four things here: tool-selection accuracy, time to first token, input tokens per request, and the estimated cost per thousand call.

**[13:09](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=789s)** So here, for datasets, we used Berkeley Function Calling Leaderboard, SkillsBench-style scenarios, and synthetic tool pools that allow us to scale the number of tools, so we can test at ten, fifty, hundred, two hundred, or even seven forty-one tools.

**[13:31](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=811s)** So we ran the same queries in two modes, the fat agent one and the semantic routing. Same model, same answer key, same tool catalog. The only difference was whether the model saw every tool or only the routed tool.

**[13:49](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=829s)** We also swept K at three, five, ten to understand the trade-off. So the smaller K is the faster and cheaper. Larger K can be re-

**[14:02](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=842s)** can recover more edge cases. In practice, K equals five is a strong default starting point. So if you are--

**[14:11](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=851s)** want to try this, you can default it to five. Here, K means the number of tools the semantic router retrieves and gives to the LLM for each user queries.

**[14:26](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=866s)** Here are the benchmark result that we got. So here is the re-result. On the left side,

**[14:35](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=875s)** we see the fat agent accuracy line drop sharply as the tool count grows. It started around seventy-eight percent at ten tool, and then falls to around thirteen percent at seven forty-one tools.

**[14:51](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=891s)** But in the case of router, the router line stays above eighty-three percent because the model stays stable. From the model points of view,

**[15:04](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=904s)** it always choosing the handful of tool, even if the real catalog contains hundred.

**[15:13](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=913s)** On the right side, time to first token shows the same story. The fat agent path gets slower as more tool schemas are added. At large catalog sizes, the model spend noticeable time just processing the prompt.

**[15:34](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=934s)** But in case of router, it stays almost flat because of the prompt size is under control.

**[15:43](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=943s)** This is the core lesson from the benchmark. The catalog can grow, but the model's working set should stay small.

**[15:54](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=954s)** Now, in the next slide, we'll be discussing about the implementation pattern.

**[16:00](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=960s)** There are three steps in it. Step one is offline. So build a catalog of tool. For each tool, store the name, description, schema, then embed the description and store

**[16:18](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=978s)** it into a vector database. You can use ChromaDB, you can use Pinecone, you can use Qdrant, whichever vector database you are using. Then step two will happen on every request.

**[16:33](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=993s)** Embed the user's query, then run the nearest neighbor search and return the top K tools.

**[16:42](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1002s)** In the step three, it will also happen on every request.

**[16:48](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1008s)** Fetch the schema for those selected tools, and then pass only those schemas into the model call and log which tool was selected.

**[16:59](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1019s)** So here, logging really matters. So let's say if you miss something, and if you want to improve the description or you wanna tune the K, you need l- a good logging system that you can use it.

**[17:16](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1036s)** So the runtime overhead is small, one embedding call and one vector search.

**[17:24](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1044s)** The payoff is much smaller prompt and more stable tool-selection problem.

**[17:33](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1053s)** Awesome. So now that you have learned about, uh, the implementation pattern, I'll take you through the code version of it, which is s- pretty straightforward. So initially, you need to loop through the tool catalog, and for each tool, as Ankush mentioned, embed the description, store that in the vector database with the tool name and other details.

**[17:57](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1077s)** At runtime, embed that user query, compare that query vector against the stored tool vectors using cosine similarity or vector search, and then retrieve the top re- most relevant tools, and then call the model only with those schemas in the function or tool parameter.

**[18:19](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1099s)** That final line is the most important part Because the model does not receive all the tools, it only receives the routed tools. This works with any embedding model and at-- and with any vector database.

**[18:31](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1111s)** You can start, as Ankush mentioned, you can start with, uh, Qdrant or any other mo-- uh, database, vector database locally, and then move to a ma-more managed vector store later if needed.

**[18:44](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1124s)** If you already have an existing RAG infrastructure, this is not a new infrastructure, as we mentioned earlier. It is the same retrieval pattern applied to the tool selection.

**[18:56](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1136s)** Thank you, Sohail. Uh, now we will discuss semantic routing in action. So imagine you have a two hundred tool agent.

**[19:07](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1147s)** A user asks, "Find me a flight to New York next Wednesday." The router embeds that query, returns tool like search flights, book flight, calendar check. The model sees only those relevant schema, so it is much more likely to call the correct tool.

**[19:29](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1169s)** But if we load all two hundred tools, hotels tool, weather tool, emails tool, SQL tool, or any unrelated workflow tool,

**[19:40](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1180s)** it would all be competing for attention. That is when model starts choosing the wrong function.

**[19:49](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1189s)** Now, let's take a second query. "What is the weather in Paris right now?" The router returns get weather and get forecast.

**[20:00](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1200s)** Flights tools are not injected. Hotels tools are not injected. They are simply not available at this request.

**[20:10](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1210s)** This is an underrated benefit, but the router does not only add the right tool, it also removes the wrong tool from the model's choice set.

**[20:22](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1222s)** Now, in the next slide, we will discuss implementation checklist. So here is the production checklist if somebody wants to, uh, follow this along. So first, catalog the tool in one place.

**[20:39](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1239s)** So add name, description, schema, owner, and the version.

**[20:45](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1245s)** Second is to build the index. Embed each description and store the vectors. The third one is write the router. So in this, embed the query, then search the index and take top K and fetch schema.

**[21:06](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1266s)** The next one is the fourth one, in which

**[21:10](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1270s)** a user need to wire it up into the agent loop. So the model tool list should come from the router, not from a hard-coded full catalog.

**[21:22](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1282s)** Fifth is to evaluate. Run your test set at K equals to three, five, and ten, and then pick the smallest K that meets your accuracy target.

**[21:36](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1296s)** Sixth is to monitor production. Log selected tools, final tool calls, failure,

**[21:45](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1305s)** and fallback usage. Then re-embed tools when descriptions or schema change. This is not the six-month platform rewrite. For most team, it is a focused sprint.

**[22:00](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1320s)** So, in the next slide, we will discuss what community already has confirmed.

**[22:09](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1329s)** This is not just observation. So Anthropic has published on-demand tool loading with MCP and reported a drop of one fifty K tokens to two K, which is a huge reduction in tokens.

**[22:25](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1345s)** Developers have raised similar issues in mainstream agent and SDK projects, pointing out that sending all tools definition on every request can increase latency, token usage, and tool confusion.

**[22:44](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1364s)** Open proj-- uh, open source projects like MCP-Zero have also explored routing at very large scale, including thousands of tool across many servers.

**[22:59](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1379s)** And you can find form-- forums post from builder who hit tool confusion with only few tools, long before they reach hundred. So if you, if your agent start failing as tool are added, it doesn't automatically means your prompts are bad.

**[23:20](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1400s)** It may means the architecture is asking the model to solve the wrong problem.

**[23:30](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1410s)** So here we are just trying to say about the op-- we are going to talk about the open source projects that we came across. So one of them is, uh, from Aurelio Labs.

**[23:43](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1423s)** They have an open source semantic router project that you can easily use to test locally, uh, for benchmarking. ToolBench and the Berkeley Function Calling Loadup-- Leaderboard are also useful starting points.

**[23:57](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1437s)** And, uh, for practical guidance, you could read the Anthropic MCP writeup. It explains why on-demand tool loading matters and gives a strong real-world signal for this architecture. The point is that you don't need to invent the ecosystem from scratch.

**[24:14](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1454s)** Those pieces already exist. Next slide.

**[24:24](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1464s)** Sorry, here it is.

**[24:27](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1467s)** Thank you. So there are a few trade-offs with this. The first risk could be a router miss. So if the rou- so the router may fail to retrieve the tool the models need and handle that with-- you could handle that with a feed fallback.

**[24:45](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1485s)** If the model cannot complete the task, you could widen K, uh, run a second retrieval pass or even route it to a broader tool group. The second risk would be weak tool descriptions.

**[24:59](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1499s)** If your descriptions are vague, embeddings will end up being weak. Write descriptions in the words users actually use and include intent, action, and key entities along with it. The third risk would, over here, would be rare tools.

**[25:17](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1517s)** So some tools may never score high unless their descriptions include the right language. So you need to monitor misses and rewrite those descriptions accordingly. And, uh, finally, just to conclude, do not over-engineer small systems.

**[25:33](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1533s)** If you have ten or fifteen tools, static loading may still be fine. Routing generally pays off when the catalog is large enough that the prompt size, latency, or tool confusion becomes a real production problem.

**[25:51](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1551s)** So a few takeaways. First thing is, as we discussed, tool overload hurts accuracy. Loading every schema into every prompt makes the model's decision harder as the catalog grows on.

**[26:07](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1567s)** The second one would be to... about tokens. It's like tokens are both cost and latency. Larger tool catalogs can, uh, add tens of thousands of tokens before the user's actual request is handled.

**[26:24](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1584s)** Semantic routing can help fix that problem. The, when the catalog can be, is large, the model only sees the tools relevant to the current query. Um, this is basically a RAG for tools.

**[26:40](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1600s)** Index those descriptions properly, retrieve at runtime, and inject only what is needed. And finally, start simple. Use K as five as a starting point, log every decision, and evaluate against a real test set, and improve the tools' descriptions over time in case you get

**[27:04](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1624s)** incorrect tools being, uh, picked up. And the goal is not to make these agents more complicated. It's, it is basically to stop forcing the model to reas-reason over irrelevant tools.

**[27:20](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1640s)** So there are some references on this slide. So if you're building something, you can use these references,

**[27:29](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1649s)** like semantic routing libraries, ToolBench, Berkeley Function Calling Leaderboard, Anthropic MCP write-up, and vector stores like Pinecone, Qdrant.

**[27:43](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1663s)** Thank you so much for watching this. If this was useful, please share it with someone building agents. They have either already hit this wall or they're about to.

**[27:55](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1675s)** You can scan our LinkedIn QR codes on this slide to connect with us. We are happy to continue the conversation, share resources, or hear how others are approaching this problem in their own system.

**[28:11](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1691s)** Thank you so much for watching this. I'm Ankush.

**[28:16](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1696s)** This is Sohail here. Thank you so much.

**[28:18](https://www.youtube.com/watch?v=vh2VGuQ3zhY&t=1698s)** Yeah. Thanks, everyone.
