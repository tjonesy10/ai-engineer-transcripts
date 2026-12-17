---
title: "Effective AI Agents Need Data Flywheels, Not The Next Biggest LLM –  Sylendran Arunagiri, NVIDIA"
video_id: "6lTxD_oUjXQ"
url: "https://www.youtube.com/watch?v=6lTxD_oUjXQ"
upload_date: "2025-06-03"
date_precision: "exact"
duration: "16:41"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2418
---

# Effective AI Agents Need Data Flywheels, Not The Next Biggest LLM –  Sylendran Arunagiri, NVIDIA

[Watch on YouTube](https://www.youtube.com/watch?v=6lTxD_oUjXQ) · uploaded 2025-06-03 · 16:41 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/6lTxD_oUjXQ-effective-ai-agents-need-data-flywheels-not))

## Transcript

**[00:00](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=0s)** Hi there. My name is Sylendran. I work with NVIDIA on the Generative AI Platforms team. In this video, we'll look at what it takes to build effective AI agents that always stay relevant and helpful over time.

**[00:15](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=15s)** And it's not about powering them up with the next biggest LLM in the market. All they need is simple data flywheels. In this video, we'll look at what data flywheels are and how we applied them to an internal agent at NVIDIA.

**[00:29](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=29s)** I'll also share with you the lessons that we learned along the way, and most importantly, I'll leave you with tools and techniques and a framework to think about how you could build your own data flywheels for your own agentic AI use case.

**[00:44](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=44s)** Let's get started. So AI agents are generating a lot of buzz recently, and it's rightfully so. They're already starting to make their way into your workforce as new digital employees.

**[00:57](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=57s)** They come in different forms and sizes depending on the use case that you apply it to. They exist as customer service agent, software security agents, research agents, and et cetera, et cetera.

**[01:09](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=69s)** But what really are agents? If you look at the definition of agents, you will see agents are systems that are able to perceive, reason, and act on the underlying task.

**[01:20](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=80s)** That means they're able to look at data, they're able to reason and come up with a reasonable plan to act on the specific user query, and they make use of tools and functions and external systems to achieve the underlying task.

**[01:35](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=95s)** But in my opinion, what completes that cycle is if AI agents are able to capture and learn from user feedback along the way, and thus learning from that user preferences and data and constantly refining themselves to be more accurate and useful for the underlying task.

**[01:54](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=114s)** Right. But we all know building agents can be very painful, and scaling them can be increasingly challenging for sure. For one, the data changes rapidly. If you are an enterprise customer and you're using an agentic system for a use case, you constantly see a new data business intelligence flowing into your system.

**[02:15](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=135s)** And augmenting that is changing user preferences and customer needs, right? And if you're looking to deploy large language models, bigger chunkier models to support the underlying use case, you also see that your inference cost is going to go high.

**[02:31](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=151s)** So increased, increased usage drives increased cost. That's exactly where data flywheels can help. At its core, it starts with the enterprise data. Data flywheel is a continuous loop or cycle of data processing and curation, model customization, evaluation, and guardrailing them for safer interactions, building

**[02:55](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=175s)** state-of-the-art RAG pipelines alongside enterprise data, uh, to provide relevant, accurate responses. So as AI agents run in production environments, this data flywheel cycle triggers a continuous cycle of data curation, of ground truth using inference data, business intelligence, user feedback

**[03:21](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=201s)** to continuously experiment and evaluate existing and newer models to surface efficient, smaller models that provide at par accuracy expectations as that of larger language models, but which offer lower latency, faster inference, and effectively lower cost to, uh, ownership, total cost of ownership or inference cost.

**[03:46](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=226s)** Before we go into how do you build your data flywheel, uh, here's something exciting that we announced a few weeks back at NVIDIA. We announced NeMo Microservices. It's an end-to-end platform to build powerful agentic and generative AI systems, um, and also powerful data flywheels around them.

**[04:05](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=245s)** It, it's a model microservice that has various components for each stage of this data flywheel loop. There's NeMo Curator that helps with curating high-quality training dataset, including multimodal data.

**[04:21](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=261s)** NeMo Customizer helps with fine-tuning and customizing underlying models using state-of-the-art, um, customization techniques like LoRA, P-tuning, full SFT, and we're continuously adding more fine-tuning capabilities.

**[04:36](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=276s)** NeMo Evaluator to evaluate, um, benchmark on academic benchmarks, institutional benchmarks, uh, as well as using LLM-as-a-Judge. NeMo Guardrails for providing guardrail interactions for privacy, security, and safety, and NeMo Retriever to build state-of-the-art RAG pipelines.

**[04:56](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=296s)** And the best part about these NeMo microservices is the ease of use. They're exposed as simple-to-use API endpoints, and with just a single or a few API calls, you're able to customize large language models, evaluate them, guardrail them for the underlying use case.

**[05:13](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=313s)** And you also have the flexibility to run these microservices anywhere: on-prem, on cloud, on data center, even on the edge. And with NVIDIA support, you get the enterprise-grade stability and support as well.

**[05:27](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=327s)** Now, here is a sample data flywheel architecture leveraging NeMo microservices. The-- I like to think of it as Lego, uh, pieces where I can just put together these NeMo microservices components to build this entire data flywheel setup.

**[05:42](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=342s)** So in this sample architecture, you can look at the end user who's interacting with the front end of an agent. Think of it maybe, say, a customer service agent.

**[05:52](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=352s)** It's guardrailed for safer interactions behind the scenes, and, uh, on the back end, there is a model that is served as an NVIDIA NIM for optimized inference. So to figure out what's the right model to power this use case without compromising on accuracy, you can set up a data flywheel loop to constantly curate the data, store it

**[06:14](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=374s)** in NeMo Data Store, uh, and use NeMo Customizer and Evaluator to trigger a continuous cycle of retraining and evaluating. And once you see a certain model meet the target accuracy, you can use your, your IT admin or your-- an AI engineer can promote this model, uh, to power, uh, the agentic use case as the NVIDIA NIM underlying

**[06:37](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=397s)** this. So that's a sample architecture. Let's take a look at a real-world case study on how we adopted and built this data flywheel for our NVinfo agent, for an internal employee support agent that helps NVIDIA employees with access to enterprise knowledge across multiple domains.

**[06:58](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=418s)** It's a customer service or an employee support chatbot agent. It can help answer queries across a variety of domains, from HR benefits, financial earnings, IT help, product documentation, or anything, everything that an internal employee needs access to.

**[07:17](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=437s)** So here's a quick look at the underlying data flywheel architecture that we built for this particular agent.

**[07:26](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=446s)** Just like we saw, a user, in this case an employee, when they submit a query to this particular agent, uh, it's guardrailed for safety and, uh, secure interaction. And underneath, uh, this most important router agent, which is run by an LLM, um, is orchestrated by multiple expert agents underneath.

**[07:48](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=468s)** So each of these agents do a great job in their individual specific domain, and they're augmented with, you know, a rec-- a RAG pipeline to fetch the relevant information to answer the user query effectively.

**[08:01](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=481s)** So in order to decide what models to use and power each of these green models that you see, we have a data flywheel loop set up, uh, which constantly builds on top of the user feedback and production data inference log that come in when this router is in action.

**[08:21](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=501s)** So using a subject matter expert and human-in-the-loop feedback, a ground truth is continuously curated. NeMo Customizer and Evaluator are used to constantly evaluate multiple models to promote the most effective model as a NIM to power this router agent.

**[08:38](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=518s)** And the... If you're curious to know what these red ones are, since this is a multi-model agentic system, the red ones are essentially everything that could go wrong, uh, with, with this multi-model agentic system.

**[08:51](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=531s)** But, um, for the sake of this exercise and understanding a concept in detail, let's look at one of these in, in, in, uh, further detail. Let's look at the router agent since we've been spending some time talking about it.

**[09:04](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=544s)** So it's, it's basically orchestrated by a mixture of agent architecture underneath. So the router agent, depending on the user query, understands the intent and context and guides or routes the query to one of these expert agents, which further uses the RAG pipeline underneath to fetch the relevant information.

**[09:27](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=567s)** So the problem statement is: Given a user query, which of the agents, the expert agents should the router route the query to? Uh, and the goal here is to ensure that our agent, the routing agents, uh, accurately routes it to the correct expert agent, uh, but also using faster and cost-effective LLM to achieve this task.

**[09:53](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=593s)** So to start off, we compared and contrasted a variety of models to power this router agent. When we used a 3.1 70B or 3.3 70B variants, we noticed a ninety-six percent baseline accuracy that is just deploying the foundational pre-trained model as is without any, uh, fine-tuning or any actions on that.

**[10:15](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=615s)** And we noticed that the baseline accuracy was ninety-six percent in terms of routing the query to the right expert agent. But if you see the smaller variants, the accuracy is subpar, with the 8B variant is at below fourteen percent, and that's not ideal for our use case.

**[10:33](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=633s)** And that's exactly where most of the enterprise evaluations get it wrong. So they see a bigger model, uh, deliver state-of-the-art amazing accuracy of ninety-six percent, and there's a smaller model that gives you low accuracy, and they figure that out, "Hey, we need to go with, uh, a 70B variant because we're seeing a ninety-six to a fourteen percent

**[10:54](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=654s)** comparison. I don't think even with fine-tuning we would be able to get there." But that's exactly where data flywheels kind of help you. So what we did was we ran the 70B, um, uh, Llama variant, and, uh, we used and circulated a feedback form among NVIDIA employees, and we asked them to submit few-- we asked the employees

**[11:15](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=675s)** to submit a few queries and capture, uh, the feedback in terms of whether the, the response was useful to them or not. Uh, based on that, we were able to curate around thousand two twenty-four data points.

**[11:28](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=688s)** Seven twenty-nine of them were incorrect... Sorry, satisfactory responses, and four ninety-five of them were unsatisfactory responses. There was something wrong that our employees were not happy with.

**[11:42](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=702s)** So here's what we did. We used NeMo Evaluator and used an LLM as a judge to investigate these four ninety-five unsatisfactory responses. We figured out that one forty of them, uh, were due to incorrect routing.

**[11:58](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=718s)** And using a subject matter expert and further manual analysis, we found out thirty-two of them were truly due to this incorrect routing. So we figured out and set up a ground truth data point-- data set of eight...

**[12:12](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=732s)** six eighty-five data points. And we split them into 60/40 to train or fine-tune smaller models and 40 to test and evaluate, uh, the accuracy. So you will be surprised to know just with six eighty-five data points, the results that we achieved were outstanding, and this was possible only because of the data flywheel setup.

**[12:36](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=756s)** So the 70B variant, like we saw, provided us or gave us an accuracy of ninety-six percent, uh, for accurately routing it to the right, uh, expert agent. But it came with an, uh, latency of point two six seconds,

**[12:51](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=771s)** uh, to, to generate the first token response. Whereas the 8B variant gave us an accuracy of fourteen percent, but the latency was almost seventy x-- uh, seventy percent, uh, lower.

**[13:05](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=785s)** So on further fine-tuning various variants like the 8B and 3B models, we observed that the 8B with a bit of fine-tuning was able to match the accuracy of a 70B variant.

**[13:17](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=797s)** And, uh, depending on how critical-- the mission-critical your use case is, uh, you can even look at the 1B variant. It's got a ninety-four percent accuracy. That's not bad.

**[13:28](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=808s)** Uh, it's just two percent below 70B, so like I said, you can take, uh, a trade-off between how accurate you want your agent to be versus the cost that you wanna manage and the resource that you want-- resource that you wanna manage under it.

**[13:41](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=821s)** So by deploying, let's say, a 1B model, you're looking at a ninety-eight percent savings in terms of lower inference cost, and also 10x-- 70x model size reduction with 70x lower latency.

**[13:58](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=838s)** So that's the magic of data flywheel. And imagine building an automated loop or a cycle of continuous and periodic evaluation and fine-tuning as newer models are published into market and, uh, effectively surfacing smaller models that can run your agentic workflow to replace larger models that you already had in production.

**[14:20](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=860s)** Continuously learning from, uh, the ongoing production log and knowledge, uh, and using that to train smaller models is, is the power of data flywheel. So as next steps, I hope you will explore NeMo microservices and NVIDIA NIM to build your next agentic use case and also the data flywheel.

**[14:41](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=881s)** But here's a good framework to think about how do you build effective data flywheels.

**[14:48](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=888s)** So the first step starts with monitoring user feedback. Start thinking about intuitive ways to collect user feedback signals, uh, intuitive user experience, privacy compliance, implicit signals, and even explicit signals to understand whether the models that are powering your agentic system is going through model drift or, uh, any inaccuracies.

**[15:13](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=913s)** And spend time analyzing and attributing the errors or model drift that you see as to why the agent is behaving a certain way. Classify those errors, attribute those failures, create that ground truth data set that can be further used for the third and fourth step of plan and execute.

**[15:34](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=934s)** The planning is where you identify different models, generating synthetic data sets, experimenting with them, fine-tuning them, and understanding and optimizing your resource and cost, and, uh, putting them into action by executing it.

**[15:49](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=949s)** Execution does not just mean triggering a data flywheel cycle,

**[15:54](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=954s)** but also setting up a regular cadence or a mechanism to track your accuracy, latency, um [clears throat], monitoring, uh, performance and production logs, and, and truly managing your end-to-end GenAI Ops pipeline.

**[16:12](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=972s)** So that's a good framework to think about building data flywheels, and hope, um, this was super helpful for you to get started with building your own data flywheels for your agentic use case.

**[16:24](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=984s)** So that's all I have for you in this video. Hope this was informative, and you start thinking about building not just agentic use cases, but also data flywheels around them, and hopefully with NVIDIA tools and frameworks.

**[16:37](https://www.youtube.com/watch?v=6lTxD_oUjXQ&t=997s)** Thank you. Have a wonderful day.
