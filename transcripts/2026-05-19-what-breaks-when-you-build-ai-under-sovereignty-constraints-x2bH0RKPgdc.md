---
title: "What Breaks When You Build AI Under Sovereignty Constraints - Bilge Yücel, deepset GmbH"
video_id: "x2bH0RKPgdc"
url: "https://www.youtube.com/watch?v=x2bH0RKPgdc"
upload_date: "2026-05-19"
date_precision: "exact"
duration: "19:09"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3065
---

# What Breaks When You Build AI Under Sovereignty Constraints - Bilge Yücel, deepset GmbH

[Watch on YouTube](https://www.youtube.com/watch?v=x2bH0RKPgdc) · uploaded 2026-05-19 · 19:09 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/x2bH0RKPgdc-what-breaks-when-you-build-ai-under))

## Transcript

**[00:00](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=0s)** [upbeat music] Hello, everyone.

**[00:15](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=15s)** Can you all hear me well? Yes. All right. Amazing. Uh, thank you for joining this session. In this one, we're gonna talk about sovereignty. Uh, my name is Bilge.

**[00:24](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=24s)** I work as a senior developer relations engineer at deepset. But I want to start with a question. So how many of you are familiar with the term of sovereignty?

**[00:34](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=34s)** Wow. Okay, amazing. Maybe I don't need to do a lots of introduction for this one. And, um, just a little bit of context here about deepset. Uh, deepset is the company behind the open source orchestration framework called Haystack.

**[00:48](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=48s)** We also have our enterprise platform, and with those products, we are solving custom AI challenges for big organizations like Airbus, Bosch, Siemens, but also public sector, uh, organizations like European Commission, Federal Ministry of Research and Technology, uh, and Space in Germany and other ministries as well.

**[01:08](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=68s)** So you can imagine sovereignty is a very big and important topic for us.

**[01:16](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=76s)** So here is a, like a policy definition you can say what sovereign, sovereign AI is. Sovereign AI is the ability of an organization to design, deploy, and operate AI systems on its own terms.

**[01:30](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=90s)** But we are all engineers here. We are not policymakers. We are not lawyers. So if you, if you turn that into a technical, uh, definition, it's basically having explicit control over data flow, model choice, infrastructure, observability and operations.

**[01:50](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=110s)** And, um, for us to understand it better, I want to split that into four pillars. So the first one is data sovereignty. So it's about where you store your data.

**[02:00](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=120s)** Where does it get processed? The second one is model sovereignty, who controls the running models, the origin of the training data. The third one is infrastructure sovereignty. So where does compute happen?

**[02:11](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=131s)** And the last one is operational sovereignty. So is your, uh, application, is your system traceable? Who can update it? Who owns the incident response?

**[02:22](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=142s)** So let's go into the depths of these for a minute. Um, data sovereignty. Data is the most important asset, asset that we have in, in an enterprise. And for us to have data sovereignty, data should be processed and stored within trusted jurisdictions to meet compliance requirements.

**[02:42](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=162s)** What does it mean? So basically, GDPR says that your-- the European citizen data should stay within Europe. But if you send that data to an embedding model, to an embedding API hosted in Virginia in the US, then you are already losing the control of your data.

**[02:59](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=179s)** So that's against data sovereignty. And the other aspect is access permissions. So that's not exactly about how the data is stored and processed, but if there are users in your organization, within your organization that are-- that has access to data that are not-- that they are not supposed to see, that is also a breach of data sovereignty.

**[03:20](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=200s)** The other one is infrastructure sovereignty. So where does compute happen? It means, like, we, we have the AI application layer. So we have our RAG pipeline ingestion, we have agents, it is to-- the tools for the agents, and they all run somewhere.

**[03:36](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=216s)** And where this application layer runs defines the infrastructure sovereignty of your system. Um, and this-- and there's this whole spectrum from max control to max convenience. Maybe you run everything in an air-gapped environment.

**[03:49](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=229s)** It gives you the EU AI Act safe. Maybe you run on a, a private VPC. This gives you GDPR safety. There is also sovereign cloud. This kinda depends on the provider that you're going with.

**[04:02](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=242s)** And there's also, at the very end, there's SaaS. So with SaaS, you kind of face the CLOUD Act risk, meaning that if you are, for example, using a US-headquartered company, although you store, you run all your data, uh, all your application within Europe, uh, they have ability to get access to your running data.

**[04:23](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=263s)** So that's against the sovereignty that you have over your system.

**[04:29](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=269s)** The other pillar is model sovereignty. So who controls the model and the origin of the training data? Um, so the-- You should have the freedom to choose and switch models.

**[04:40](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=280s)** But what it means that if your system can only work with one specific model, you are tightly coupled with that model provider. If they are-- If the API is down, then you lose the access.

**[04:52](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=292s)** If they increases the price, then you also have a cost issue. Um, this is ki- completely against the model sovereignty idea. And the other one is swappability without inf-- architectural changes.

**[05:03](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=303s)** So maybe you're not coup-- tightly coupled with that model provider. Maybe you can use other models as well. But if your system, if your, uh, code doesn't allow that immediately, then you are, although technically you are not tied to that provider, but you cannot just change the whole code base within one day.

**[05:26](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=326s)** And the last one is training data origin. So this is a bit controversial because we don't have a way to know, like, where the model was trained, which data was used to train this model.

**[05:37](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=337s)** Uh, but, uh, if a model provider is a European company, then they have a better advantage than other companies based in the US.

**[05:50](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=350s)** The, the last pillar is operational sovereignty. So like building the whole AI system is one aspect, but monitoring, so basic- basically maintaining this whole system by monitoring, evaluating, managing is also another.

**[06:05](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=365s)** Uh, operational sovereignty is about monitoring how these systems behave in production, including model inputs and outputs. And in high-stake environments like HR or finance, it requires human in the loop and managing versioning updates to models and the application layer, uh, in a controlled, auditable way also goes under this operational sovereignty.

**[06:30](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=390s)** But the good news is sovereignty is a spectrum, so not everyone needs, like, needs to be sovereign in all of these pillars. Of course, like, uh, if you're in finance, in healthcare, in hi- high-stake environment, in high-stake domains, you might need a fully air-gapped solution.

**[06:46](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=406s)** But if you are an enterprise or a startup working in a different domain, then maybe you don't need everything at all. You're, you don't need to comply with every sovereignty pillar that I showed you.

**[06:58](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=418s)** The important thing here is you need to know the level of control, so the, the level of vendor lock-in you have with your system.

**[07:09](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=429s)** So you are here in the conference this week, but next week on Monday, you're gonna go back to work and maybe your manager or CIO comes and says like, "Okay, now we need to make, like, we have this working system, but now we need to make it sovereign."

**[07:22](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=442s)** Uh, and in this slide, I want to show you what you do first usually and what you break in this existing system. So probably intuitively, the first thing that you do is the model, and you replace the frontier API that you have with a self-hosted model.

**[07:37](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=457s)** And what happens? Then you need to translate this whole API logic to this new model architecture. Maybe you need to update the prompts. Basically, you need to evaluate the performance of this system from scratch, and you need to write a lot of code.

**[07:52](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=472s)** The other one is you move private data into the required jurisdiction because you notice that, okay, we have some information hosted in, in the US, now we need to take them somewhere in Europe.

**[08:04](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=484s)** And you do that, but you find yourself managing multiple databases and instances. Then search becomes a problem. So how do you handle search? Do you do classification, like query classification first, or do you send the request to both of those databases and get information from those?

**[08:21](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=501s)** That's just one challenge that comes with this change. And the other one is you replace managed infra with on-prem, and you immediately notice how much you had vendor lock-in in this area.

**[08:34](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=514s)** You-- Because now you also start thinking about, okay, Kubernetes cluster management. How do I, like, deal with all these, um, all these things that all these model pro- all these cloud providers were handling for you?

**[08:47](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=527s)** And there are also hardware limitations because now you need to think about, okay, I have this application layer running in GP-- CPU, but now I have my model run, now running GPU.

**[08:58](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=538s)** So I need to connect them in a way, and this connection management, network management also becomes a problem. And the last one is you incorporate observability and tracing. I mean, if you, if you didn't have observability until this point in your system, that's an important issue already.

**[09:16](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=556s)** But if you, uh, now you n- when you need to incorporate it, you notice that you have this fully black box thing. So you don't know actually what's happening in this AI application layer.

**[09:28](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=568s)** So you need to understand now because you need to log it somewhere so that your system is auditable. And there's also version control aspect. How do you do version control for your application layer, for this whole system that you are managing?

**[09:44](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=584s)** And I want to here shamelessly plug Haystack because a good orchestration framework, I think, solves some of these problems. I mean, good orchestration cannot solve your GPU limitation, but can help you with so many different stuff.

**[09:58](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=598s)** Uh, the, the first thing is, uh, Haystack is, has this consistent interface. So basically, it, when you want to, uh, transition your system from cloud to a self-hosted, uh, application, you can easily do so just changing couple lines of code and just focus on the hardware that you have and this hardware connection.

**[10:20](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=620s)** The second one is explicit data flow. So every input and output in a Haystack application is typed and declared. So you can read the pipeline definition or, or the, this whole ap- application, um, in a, in a, in a DAG way and know exactly what data moves where.

**[10:39](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=639s)** And even in less deterministic architectures like agents and, uh, like agents, the whole data, these tools, tool calls, and tool outputs are traceable. The third one is YAML. So the Haystack applications are serializable to YAML, making them very easy to version.

**[10:57](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=657s)** So you can just, after creating your application with Haystack, you can turn that into YAML, put it into your version control, and then when you need to go back to the history, you just need to go back to the, the commit, and you, you can see the hash.

**[11:15](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=675s)** And the last part is it's truly open source. So there's no black box, no hidden assumptions. And when you need to customize some code or extend one of the components, you can easily do so because you actually understand what's happening under the hood.

**[11:32](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=692s)** And here is one of-- here's a sovereign architecture that I want to show you, um, today just as, like, a high-level overview. Uh, imagine you are building this agent, but it needs to be some sort of sovereign.

**[11:44](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=704s)** So first thing that you do, probably you add some guardrails before. And then because this guardrail needs to check if there's, like, a prompt injection coming from the user input, it-- coming through the user input, and it needs to also check some spec-specific regulatory checks maybe because, uh, this is like a very specific agent that needs to

**[12:04](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=724s)** be used in a certain way, and you wanna check if user has this intention. And if it's unsafe, it just leaves the application layer immediately. Uh, and if it's a safe, uh, request, safe input, then it goes to the agent.

**[12:18](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=738s)** And agent here is basically an LLM with a system prompt and lots of different tools, and these tools can be API calls. Maybe they are connected to your knowledge base, that you are, you are doing some sort of search.

**[12:31](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=751s)** Maybe you are using other agents if you are dealing with, uh, um, multi-agentic systems, and there are also MCP servers, of course, that are connected to your agent. And agent creates an input, so does the, uh, does the work for you.

**[12:43](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=763s)** And there is the last guardrail doing a compliance checks because you also don't wanna leak sensitive information to your user. And then there becomes an output.

**[12:56](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=776s)** And, uh, but of course, like, how you design a system as a sovereign system is a challenge. And the, the duty of Haystack here is to make sure that everything is swappable, traceable, and without vendor lock-in, um, so you know you can work with the right level of sovereignty, uh, that you need.

**[13:16](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=796s)** And here are some of the, uh, the tools that I picked from, uh, that I picked that you can work with Haystack. Um, so maybe you, uh, you decide you need, like, different models based on the task.

**[13:29](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=809s)** Maybe you decide that for public data you can still use some proprietary models from those providers, so you don't worry about those. But for some of the tasks, for guardrails, maybe for your knowledge base, for, uh, for your LLM, you think that you need local models running on, on, like, self-hosted ro-ro, local models from other, uh, different providers

**[13:50](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=830s)** like, uh, Mistral, Google, NVIDIA, uh, and Jina.

**[13:55](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=835s)** And then of course, uh, there's traceability aspect. And, uh, as I said, in Haystack, everything, like every input coming to a component and every output, but as well as the traces in the agent, is easily visible.

**[14:09](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=849s)** So you can just connect those spans to your LLM observability tool, and you can, uh, since there is OpenTelemetry integration, you can also implement your own observability. And as the last part, there's the storage.

**[14:21](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=861s)** I wanted to pick some of the providers who can give you cloud and also the open source version of them, so you can easily host these ones, uh, locally, uh, on your prem.

**[14:36](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=876s)** And here is the, um, here is the guardrail, um, code. So, uh, basically how you connect a guardrail or how you define a guardrail is quite simple with Haystack.

**[14:48](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=888s)** You just start with a model provider. For example, in this one it's an NvidiaChatGenerator. You give the name of the model that you wanna use, and by connecting it to your LLMMessagesRouter, it helps you do the classification.

**[15:01](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=901s)** So it checks the input. If it's safe, it goes to the safe route, and if it's unsafe, it goes to the unsafe route.

**[15:10](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=910s)** And then you add-- you start adding tools. So you connect your MCP server that you host locally with, uh, with MCPToolset, and you give the names of the tools that you wanna pick from that MCP server.

**[15:22](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=922s)** Because probably you have lots of tools running on that, on that MCP server. You don't want to get all of them. Uh, you don't wanna have access to all of them with just one agent.

**[15:33](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=933s)** And you pick, for example, knowledge base search and generating PDF report one. And, but of course, like, you can add different tools. You can add just, like, you can start defining tools from a Python function, or you can connect other components in Haystack, like agent component, uh, into a tool.

**[15:49](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=949s)** Or maybe there's some functionality that you define, like data ingestion or RAG pipeline, and you can also convert those workflows into tools as well. And by after this defining all these tools, you put them in a SearchableToolset.

**[16:05](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=965s)** Uh, so this gives you a dynamic tool search with, with BM25 because you probably now have more than hundreds of tools to, for your agent, but you don't wanna fill in the whole context with just tool definitions.

**[16:19](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=979s)** Then there's this agent component. So bas-basically, you define a system prompt. You say, like, you're a sovereign agent with access to multiple tools, and you define the intention of this agent.

**[16:29](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=989s)** And then you put a brain to this agent, basically a chat generator. If you are, uh, running this model locally on-prem, maybe you create your own custom component saying that, "Oh, this is my on-prem chat generator connected to this internal company, uh, URL," and getting the model inference from that.

**[16:49](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=1009s)** But of course, if you have an OpenAI API compatible endpoint, you can already use an existing component in Haystack. And then you give the tools, and then you define confirmation strategies.

**[17:00](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=1020s)** So basically you incorporate human in the loop saying that, so if the user wants to submit a request, the agent should always ask for human approval. But if the agent wants to use the list payment request tool, maybe ask for permission first from the human, and then you can use this tool as much as possible, uh, as

**[17:21](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=1041s)** much as you want, uh, in this whole cycle.

**[17:24](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=1044s)** Then you bring it all together. So you start defining your pipeline. You first add the component as a tracer that connects to your, uh, LLM observability. Then you put the input guardrail.

**[17:37](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=1057s)** You connect your agent, the output guardrail, and you ju- you can just run this agent saying that, "Pull the outstanding payment request for Q3 and generate a PDF for me."

**[17:48](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=1068s)** And by using the tools that this agent has, it creates the PDF for you and saves it under this, uh, directory under this name.

**[17:59](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=1079s)** Um, so with that, um, I want to give you just, like, when we are coming to the end of the presentation, I want to show you a checklist. So if you want to check if your, uh, system is sovereign, you can, you can take a look at these questions.

**[18:13](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=1093s)** So you can think about it. Can you swap models without changing the application logic? Do you have reproducible run logs stored in a compliant way? And can your team respond to an incident without calling a vendor, uh, like one of those hyperscalers?

**[18:31](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=1111s)** Um, thank you for joining this session, and you can get the presentations and ask the questions to me by filling in the, uh, the form. And you can also find me on social media if you want to connect there.

**[18:43](https://www.youtube.com/watch?v=x2bH0RKPgdc&t=1123s)** I'm happy to talk to you about, um, agents, Haystack, and especially in a sovereign setting. Thank you. [audience applauding] [outro jingle]
