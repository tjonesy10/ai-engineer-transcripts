---
title: "\"Data readiness\" is a Myth: Reliable AI with an Agentic Semantic Layer — Anushrut Gupta, PromptQL"
video_id: "1nOTQsfe1RU"
url: "https://www.youtube.com/watch?v=1nOTQsfe1RU"
upload_date: "2025-06-27"
date_precision: "exact"
duration: "17:02"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3178
---

# "Data readiness" is a Myth: Reliable AI with an Agentic Semantic Layer — Anushrut Gupta, PromptQL

[Watch on YouTube](https://www.youtube.com/watch?v=1nOTQsfe1RU) · uploaded 2025-06-27 · 17:02 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/1nOTQsfe1RU-data-readiness-is-myth-reliable-ai-agentic))

## Transcript

**[00:00](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=0s)** [on hold music] Hey, folks.

**[00:16](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=16s)** I am Anushrut. I lead the applied research team here at PromptQL. Uh, PromptQL, you might have seen is the sponsor for the reliability track here, uh, at the AI Engineer World's Fair.

**[00:29](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=29s)** Uh, so today I'll talk about, um, that data readiness is a myth. How many of you are trying to deploy some kind of AI system on some kind of data in a production environment?

**[00:43](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=43s)** Okay, awesome. Who would-- Who is trying to work with, uh, more than like documents and vector databases? Okay. Is-- Whose data is perfect? Clean, annotated, perfect column names, table names.

**[00:58](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=58s)** Anyone? See no hands. Okay. So, and how much time does everyone like-- Okay, I'm not gonna ask make this a question. You all spend a lot of time, uh, making your data ready, right?

**[01:09](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=69s)** So that the AI can understand it, so that the AI understands the meanings and the relationships in your data. But it's just a pipe dream that we are all chasing, right?

**[01:19](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=79s)** We are all chasing this perfect data dream so that our AI can finally work reliably on it, and that's never gonna happen. So how do we still make AI re-reliable on no matter how messy data we have?

**[01:30](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=90s)** Okay. So tell me if this is a fact. Is this what your data looks like? Your, uh, that's how you name your tables. That's what how you name your columns.

**[01:40](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=100s)** Sometimes they have null values. Sometimes they have odd values, odd column names. Sometimes you have shorthand, CST_NM. Is that customer name? Is it custom nomenclature? I don't know what that is.

**[01:52](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=112s)** Uh, rev_amount_USD, that's how you name your revenue. Is active. Now, is this, uh, binary? Is it Boolean field? Is it zero, one, true, false, null, not null? I don't know what it is, right?

**[02:05](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=125s)** Then you have other system. That's just one system, one table in one system. You have other system which have similar things, right? It has organization name, it has total revenue.

**[02:13](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=133s)** How does that map to your other systems, right? Is the revenue in cents? Is it in dollars? Decimal value? Floating points? What is it, right? You have no idea.

**[02:22](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=142s)** Okay. So in 2019, everyone was saying, "Let's standardize everything. Move everything in Snowflake. Let's move everything in Databricks, and finally our problems will be fixed." Forty percent complete. Uh, MDM will fix this.

**[02:35](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=155s)** Master data management team will fix this. That's their responsibility. They're still implementing their solution. So in 2023, with the rise of AI, rise of agents, we'll, we'll create semantic layers that understand our, uh, data domain.

**[02:48](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=168s)** I mean, it breaks every quarter. Your data domain changes every quarter, right? You change your tables, you change your schemas, you change your, uh, uh, workflows. So in 2025, we are saying AI needs perfect data to work, and it's still waiting, and it's never gonna happen, right?

**[03:03](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=183s)** And McKinsey, uh, said that on an average, a Fortune Five Hundred company loses two hundred and fifty million dollars because of poor data quality.

**[03:11](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=191s)** So how do we fix this? Uh, who has tried playing with semantic layers? Mem0, Atlan, Semantic Kernel, you have tried playing with it, right? How has your experience been?

**[03:23](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=203s)** We actually use Django- Okay. -to create a kind of flexible model. Okay. Gotcha. Um, yeah, it needs a lot of

**[03:31](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=211s)** pruning. A lot of pruning. Okay. And I'm assuming you're manually adding information to it, maintaining it, and stuff like that, right? We do it automatically, but- Sure. Yeah. Uh, okay.

**[03:41](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=221s)** So let's say you've added a definition, like customer acquisition cost means marketing spend divided by new customers. Okay? Now, this is some information your AI needs to answer your questions.

**[03:53](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=233s)** But that's not enough, right? Like what-- Which marketing spend? Coming from the brand team? From the performance team? What does a new customer even mean, right? First purchaser, uh, purchase, uh, customer, reactivated customer.

**[04:04](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=244s)** For what time period are we talking about? Does it include failed trials or not? Uh, does it-- Is it accounting for seasonality? There's so many things that you need to do, and you can never capture all of that in a semantic layer just by...

**[04:16](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=256s)** If you think you can manually add everything, you can't, right? So you can't predefine, uh, every edge case. Knowledge graphs. Who's played with knowledge graphs? GraphRAG? Heard of it at least?

**[04:28](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=268s)** Okay. A bunch of people. Okay, awesome. So, uh, let's take a very simple example. Assume a customer's, uh, uh, assume a sales data set, uh, where you have defined this graph that deals map to stage, a date, and an owner.

**[04:43](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=283s)** Okay? And a very simple question I ask, show me deals at risk, right? Very simple questions. The graph knows that deals map to stages, stages map to close dates.

**[04:52](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=292s)** But what does at risk mean? Is it mean that the champion has just left? Is it mean it has been stuck in that stage for two months? Like what does at risk mean to my business, right?

**[05:03](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=303s)** How do you capture that in a graph database, right? How do you capture a billion rows of Snowflake da-table in a, uh, graph database? You can't. So graph is also not the solution.

**[05:15](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=315s)** Knowledge graph is also not the solution. So the real problem here is not that we need we, we need a better semantic layer solution, we need a better GraphRAG solution, we need a, like, better, uh, named database systems.

**[05:28](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=328s)** No. The problem is that the AI does not speak your business la- business' language. Like a GM in a finance domain can mean gross margin, but in a HR domain might mean general manager, right?

**[05:41](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=341s)** What does conversion mean to you? What does quarter mean to you? What is the definition of your quarter? I'll show you an example, uh, here with an AI system not working with that.

**[05:48](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=348s)** And, uh, what is, what is, what is an active customer? Every team has their own definition, right? So how does an AI speak this tribal knowledge, this tacit knowledge that you have developed while being in your company for so many years, right?

**[06:00](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=360s)** Your AI does not know that. Your vanilla LLMs don't know that. They're super smart, incredible at doing so many g- cool stuff, uh, so much cool stuff, but they don't understand your business, your domain, right?

**[06:11](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=371s)** So traditionally, we had these analysts, these engineers, right? Whenever a, a business user or a customer had a problem, had a task, they had a question, um, they would go to this analyst or an engineer who knew about the business, who had this tribal knowledge in their head.

**[06:26](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=386s)** They knew how to write code, SQL, whatever. They can talk to your underlying data systems. SQL, NoSQL, doesn't matter, any kind of data source, right? And they have this tribal knowledge which they use to answer your question with a hundred percent reliability.

**[06:40](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=400s)** They explain what they are doing, right? And that's how you have all built trust in your colleagues, in your, uh, peers, right? That's what is missing with AI, right?

**[06:49](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=409s)** This, this tribal knowledge piece that doesn't exist today with AI, and that's the problem. So the solution. The same semantic layer, let's make it agentic. What that means is, let's not try to improve it.

**[07:02](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=422s)** Let's not try to, uh, manually add context to there continuously. No. How about we make an AI system that behaves like the analyst you just hired today, day one, day zero.

**[07:15](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=435s)** The analyst comes to your company, super smart, can do a bunch of things, doesn't know a lot about your business yet. They start working with you. They mess up somewhere, you tell them, "No, no, that's not what you should have done.

**[07:24](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=444s)** This is what I mean when I say this." It learns, learns, learns, learns. Now, this analyst, ten years later, is an experienced analyst in your company. They know everything about your business, right?

**[07:33](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=453s)** Let's make an AI like that. An AI that keeps improving, keeps learning as you use it more and more, as you course-correct it, as you steer it. But assumption is your AI needs to be correctable, explainable, steerable, already accurate in what it knows, right?

**[07:49](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=469s)** So let's see how you build such an AI, right? So we are trying to replace this human part of the AI, right?

**[07:56](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=476s)** So that's what we have been trying to do with PromptQL. It's like a day zero smart analyst, right? So we take a foundational LLM, and that's the-- whatever LLM you bring.

**[08:06](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=486s)** We make it create PromptQL plans. PromptQL is basically a domain-specific language which can do three tasks: data retrieval, data compute aggregation, and semantics. And this is a deterministic domain language.

**[08:23](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=503s)** And vanilla LLMs are incredible at generating. We, um, don't have to fine-tune them, right? Now, within this DSL, I can ask the LLM to create this DSL whenever I ask-- user asks a question.

**[08:34](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=514s)** Now, I can execute this DSL in a deterministic runtime. I do not involve the LLM in actual execution, actual generation of an answer, because if I let the LLM generate the answer, it's by default hallucinating, and I'm just hoping the hallucination is correct.

**[08:48](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=528s)** That's how LLMs work, right? So I'm saying decouple it. Let the LLM generate the plan, and we will execute this plan in a deterministic runtime, and let it work on a distributed query engine, which will, uh, talk to the different data sources, pull out data, do whatever composition is required inside that DSL, show the answer directly to

**[09:06](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=546s)** the user. Don't give it back to the LLM. Let's not do RAG, right? Let's not give the LLM, uh, data back to the LLM and l-- make it generate the answer, right?

**[09:13](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=553s)** That's what, uh, the PromptQL design is. Let me show you PromptQL working in action. Uh, I have five minutes, so let's make this quick. Simple question, uh, who are my top five customers by revenue?

**[09:25](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=565s)** You'll be like, "Any AI system can answer that question, dude." It's a simple text-to-SQL question. Okay. So, uh, PromptQL is like, first of all, it understands what revenue means.

**[09:35](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=575s)** Revenue means your invoice items. Okay, cool. Uh, I'll do, uh, do the math, execute the math, and here are your top five customers. Oops, nope. And you notice we did not get any results, right?

**[09:47](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=587s)** That's what a smart analyst does. In their first attempt, they realize they messed up somewhere. Okay, I see the issue now. We're looking for succeeded status, but the actual statuses are paid and pending.

**[09:56](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=596s)** See, your data is messy. It did not know what was happening, right? It figured that out, and now these are your top five based on the actual data, uh, that's under the hood.

**[10:04](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=604s)** So that's possible. Let's run this query now. Okay. Find the unique customers we serve. The cust-- org ID data is messed up, so don't use that. Find unique orgs based on the email domains of the individual users.

**[10:15](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=615s)** Then find the org with the third highest revenue. I'll, I'll let it run because, uh, it'll take time. Uh, find the unique orgs based on the email domains of the individual users.

**[10:23](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=623s)** Then for the org with the third highest revenue, take a look at the latest thirty support tickets. So, um, multiple database, then your Zendesk support, uh, system, uh, including the comments on those tickets, then summarize each ticket.

**[10:36](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=636s)** Then use those summaries and extract their feelings towards our product. Create five categories from bad to great, and then tell me what is going well, what, what can be improved.

**[10:44](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=644s)** And then issue up to five thousand dollars to this org pre-- uh, org's project as like credits with the highest usage. Uh, which means five thousand if their feeling is bad towards us and one thousand if it's great towards us.

**[10:57](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=657s)** Now, do you think an AI can do this? Spread across your databases, your, uh, SaaS application like Zendesk, your, uh, API, uh, like Stripe to issue the credit, stuff like that.

**[11:08](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=668s)** Say, "Oh, cool. First I'll get all the users, extract their email domains." See, this is an analyst explaining their thought process. You see that tiny, uh, pencil icon? I can edit their brain.

**[11:18](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=678s)** I can tell them, "No, this is not, uh, what I wanted you to do. Don't do step three. Instead of that, do these three steps instead." Right? I can, I can be in charge of my AI, but still every single time if I have to nudge my AI, the AI is going to learn.

**[11:32](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=692s)** The AI will understand, "Okay, that's what you wanted me to do. Makes sense. That's how you do your business. I didn't know that, sorry. I'll learn now." Right? So okay, cool.

**[11:42](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=702s)** I should have said, "Can you just show me in, uh, intermediate results step by step?" But anyway, um, it says I'm about to issue three thousand dollars refund, probably got a neutral sentiment from it.

**[11:52](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=712s)** Um, and see, it's exactly what's happening. It's saying, "I got the top five domains by revenue. Uh, this is the sentiment. I summarized a bunch of tickets. I classified, extracted the sentiment out of that," and then finally, um, uh, figuring out what is happening there.

**[12:05](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=725s)** Um, okay. So prepare to show details. Perfect. Based on analysis, uh, Peters thompson.business third highest revenue customer with this much in revenue, sentiment analysis, recent support tickets, blah, blah, blah.

**[12:17](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=737s)** See, this AI just worked as an analyst, as an analyst with such a complicated prompt. So now let's look back at the learning, right? Uh, just because we are at two and a half minutes.

**[12:28](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=748s)** Okay, so that's day zero. Day zero, it had to figure stuff out, figure it out, did, did well. Day X, once it's become a veteran analyst, right? It has learned a bunch.

**[12:38](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=758s)** Let me make this bigger for you. Uh, learned a bunch, right? So as it's using-- uh, as you're working with it, right, it learns from it. There's a PromptQL learning layer, which basically improves the semantic graph and starts creating your company's business language.

**[12:52](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=772s)** This AcmeQL, Acme, assume it's a name of a company, right? And now suddenly PromptQL becomes AcmeQL. Be-becomes GoogleQL, MicrosoftQL, AppleQL, CiscoQL, whatever company you come from, right? And I'll show you that learning process in action.

**[13:06](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=786s)** Okay? So this is an example, uh, where I have purposefully named my tables extremely bad, right? And I ask the question, which employees are working in departments with more than US, uh, dollars, ten thousand dollars budget, okay?

**[13:18](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=798s)** It says, "I have no idea what you're talking about. Your data says there are three tables called morg, plug, and zorp. I have no idea what that means. I can't answer your question."

**[13:26](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=806s)** I'm like, "No worries. Can you sample a few rows from each table and figure out what table con-contains the, the employees?" Like, cool. That's what I tell man. Let's go figure it out, right?

**[13:36](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=816s)** It's like, okay, now I see zorp contain the employee information, plug contains, uh, department information, and morg is like a junction table that you have. Okay? So now this is your answer that you were as-asking for.

**[13:46](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=826s)** And I'm like, "Okay, but the data is in cents, not in dollars. The budget is in cents. So can you divide by hundred, please, and give me the right answer now?"

**[13:54](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=834s)** There shouldn't be five, uh, employees. It says, "Cool, there are two employees." Like, perfect. Now, this is, um, uh, this is manual, but this also runs agentically in the background, where all I have to do is suggest metadata improvements based on the recent trends, right?

**[14:10](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=850s)** Look at what have we spoken about, how much I had to guide you, whatever, uh, hints I had to give you. Learn from it and improve your semantic layer, right?

**[14:19](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=859s)** It's like, cool. So based on the, uh, interaction that we have, now I have this, um, improved semantic layer where it's like, okay, zorp and plug are two tables.

**[14:29](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=869s)** I need to add a lot more context to it in my own, uh, semantic layer, right? And the department budget is in cents. Like, cool. Apply the suggestion. Every single instance of your semantic layer is version controlled, so a new build is created.

**[14:42](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=882s)** You can always fall back to a previous build. And now the next time as generated by AutoGraph, that's what you call the feature, and the next time I ask the same question, which employees are working in departments with more than US ten thousand dollars in budget?

**[14:53](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=893s)** It creates the right plan, and I get the right answer,

**[14:57](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=897s)** right? So same, if I had to say something like this, uh, find accounts, um, with the maximum suspicious anti-money laundering, um, out-outgoing amounts for the first quarter. For each, uh, print the account ID and name, right?

**[15:12](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=912s)** If I let my AI do this... Okay, the internet is a little bad. But, um, I have this thread preloaded here. Okay. So it gives me the answer, and then I'm like, "No, the acc-- uh, my quarter starts in February, not in January.

**[15:26](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=926s)** So you should know that," right? So I just tell it this time. Next time, the semantic layer learns from it exactly the same way as it'll infer the meanings of these tables.

**[15:34](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=934s)** It'll find the relationships across your tables, right? And finally, with all of this, what you have is

**[15:45](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=945s)** day zero. Your AI does not know what an en-enterprise customer means. It does not know how to match customer IDs across systems. It does not know what your financial quar-- when your financial quarter starts.

**[15:55](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=955s)** Day thirty, it has figured out forty-seven business terms. It has mapped relationships across the six systems. It has discovered twelve calculation variants and hundred percent accurate on your complex tasks.

**[16:05](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=965s)** That's what an agentic semantic layer allows you to do. So it reduces, uh, months of work into immediate start. Like, just deploy your AI today. Let your AI start working on your data.

**[16:16](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=976s)** Let it improve itself. No wait time, no lag time with your AI deployments, right? It's self-improving and gets to a hundred percent accuracy. Uh, that's what we've been hearing from our customers.

**[16:26](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=986s)** It's a Fortune Five Hundred food chain company. They evaluate a hundred ven-- uh, vendors. They realize, no, none of them work. Finally, they saw PromptQL, and it worked a hundred percent reliable AI.

**[16:36](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=996s)** Same with a high, high growth fintech company. The-on their hardest questions, we were able to demonstrate a hundred percent accuracy. So try it. Pr-- um, reach out to us if you have these big problems that you want to solve and you want a hundred percent accurate AI on top of that.

**[16:51](https://www.youtube.com/watch?v=1nOTQsfe1RU&t=1011s)** Uh, we are there for you. Thank you. [upbeat music]
