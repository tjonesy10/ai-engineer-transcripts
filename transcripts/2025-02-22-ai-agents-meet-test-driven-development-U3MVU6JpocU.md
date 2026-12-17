---
title: "AI Agents, Meet Test Driven Development"
video_id: "U3MVU6JpocU"
url: "https://www.youtube.com/watch?v=U3MVU6JpocU"
upload_date: "2025-02-22"
date_precision: "exact"
duration: "29:10"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 5046
---

# AI Agents, Meet Test Driven Development

[Watch on YouTube](https://www.youtube.com/watch?v=U3MVU6JpocU) · uploaded 2025-02-22 · 29:10 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/U3MVU6JpocU-ai-agents-meet-test-driven-development))

## Transcript

**[00:00](https://www.youtube.com/watch?v=U3MVU6JpocU&t=0s)** Hi, everybody. My name is Anita, and I'm currently leading GenAI Growth and Education here at Vellum. And over the last few years, we've worked with hundreds of companies who have successfully deployed reliable AI solutions in production.

**[00:13](https://www.youtube.com/watch?v=U3MVU6JpocU&t=13s)** From simple to more advanced agentic workflows, one thing became very clear: those companies who have adopted a test-driven development approach were able to build reliable and stronger systems for production.

**[00:26](https://www.youtube.com/watch?v=U3MVU6JpocU&t=26s)** Today, I'm excited to share how you can apply that same approach to build your own effective agentic workflow that actually works. But before we jump in, let's take a step back and truly understand how we got here in the first place.

**[00:40](https://www.youtube.com/watch?v=U3MVU6JpocU&t=40s)** I'm so excited to get started. Let's do it. So let's go back to 2023. Everyone was building AI wrappers, and most people argued that there is no defensibility strategy around them.

**[00:52](https://www.youtube.com/watch?v=U3MVU6JpocU&t=52s)** And fast-forward to today, we have Cursor AI, which is the most popular and widely used AI-powered IDE that just hit one hundred million ARR in just 12 months. This is the fastest-growing SaaS in the history of SaaS.

**[01:08](https://www.youtube.com/watch?v=U3MVU6JpocU&t=68s)** So why and how did this happen? Because models got better at coding? Sure. Because AI adoption skyrocketed? That's absolutely correct. Because coding was an obvious first target that was supposed to be disrupted by these AI models?

**[01:24](https://www.youtube.com/watch?v=U3MVU6JpocU&t=84s)** There is no doubt about that. But more importantly, we built new techniques and patterns on how we can orchestrate these models to work better, sync better with our data, and then work effectively in production.

**[01:37](https://www.youtube.com/watch?v=U3MVU6JpocU&t=97s)** We rely on these techniques because there are clear limits to model performance. Hallucinations is still a thing, overfitting is still a problem, and developers needed more structured outputs. And while model providers started to ship better tooling to solve for all of this, we didn't see another leap similar to the leap between GPT-3.5 and GPT-4.

**[01:58](https://www.youtube.com/watch?v=U3MVU6JpocU&t=118s)** These big jumps started to slow down. And for years, making models bigger and feeding them more data kept making them smarter. But then we hit a wall. No matter how much more data we added, these improvements started to slow down, and models started to reach their limits on existing tasks.

**[02:18](https://www.youtube.com/watch?v=U3MVU6JpocU&t=138s)** But is this true? Did we really hit that wall? Seems like there were some other avenues and new training methods that we still haven't explored. And so let's see what happened next.

**[02:31](https://www.youtube.com/watch?v=U3MVU6JpocU&t=151s)** So I don't really think that there is an issue here because since then, and this happened in the last two to three months, we've seen some new training methods that push the field forward.

**[02:41](https://www.youtube.com/watch?v=U3MVU6JpocU&t=161s)** For example, we got the DeepSeek-R1 model, which is the first model that was trained without using any labeled data. We call this method real reinforcement learning, and this means that this model was able to learn on its own.

**[02:57](https://www.youtube.com/watch?v=U3MVU6JpocU&t=177s)** Reportedly, this is what OpenAI used to train their reasoning models like o1 and o3. And all these reasoning models today, they use chain-of-thought thinking at inference time or at response time to generate their answers.

**[03:12](https://www.youtube.com/watch?v=U3MVU6JpocU&t=192s)** In turn, allowing these models to think before they give an answer to our questions, it enables them to really solve more complex reasoning problems. On top of this, we're seeing all of these model providers to provide more capabilities to their models, like use of tools, more capabilities for research, um, near perfect OCR accuracy when it comes to

**[03:36](https://www.youtube.com/watch?v=U3MVU6JpocU&t=216s)** the Gemini 2.0 Flash, and really expand the field forward. However, traditional benchmarks are so saturated, so people are starting to introduce new ones that will really capture the performance of these new reasoning models.

**[03:50](https://www.youtube.com/watch?v=U3MVU6JpocU&t=230s)** For example, the benchmark that you're currently seeing on the slide here, the Humanity's Last Exam, it measures performance on truly difficult tasks. So if you check the table on the slide, you can clearly see that even the latest very smart models struggle with these challenges.

**[04:07](https://www.youtube.com/watch?v=U3MVU6JpocU&t=247s)** So yeah, models are getting better. The field is moving forward. But for an AI product that actually works in production, success isn't just about the models anymore. It's about how you build around it, and that's exactly what's been evolving in parallel to model training.

**[04:24](https://www.youtube.com/watch?v=U3MVU6JpocU&t=264s)** So we were learning how to prompt all of these models better, and we developed more advanced techniques like chain of thought. Then we thought that we should be able to ground all of these models' responses using our own data, so RAG became an important part of our workflows.

**[04:41](https://www.youtube.com/watch?v=U3MVU6JpocU&t=281s)** Then we learned that for multi-threaded conversations, memory is gonna be the most important thing that we've had. Long context from the latest models enabled new use cases. Then we started to think about hierarchy of our responses, so we started to experiment with GraphRAG.

**[04:58](https://www.youtube.com/watch?v=U3MVU6JpocU&t=298s)** And then just lately, we're thinking about using all these reasoning models that, in fact, will take a lot more time to think in real time. However, it also develops new areas and use cases that we can develop.

**[05:11](https://www.youtube.com/watch?v=U3MVU6JpocU&t=311s)** And lately, we're thinking about Agentic RAG, making our workflows even more powerful so that all this can work on its own. And the field is still evolving. But even using these techniques isn't enough.

**[05:24](https://www.youtube.com/watch?v=U3MVU6JpocU&t=324s)** You need to understand your problem deeply and take a test-driven development approach to find the right mix of techniques, models, and logic that will actually work for your use case.

**[05:36](https://www.youtube.com/watch?v=U3MVU6JpocU&t=336s)** And this actually brings me to the main first topic of this presentation: test-driven development for building reliable AI products. Because the best AI teams that I've seen follow this structured approach.

**[05:52](https://www.youtube.com/watch?v=U3MVU6JpocU&t=352s)** They start to experiment, then they evaluate at scale, then finally, when they deploy in production, they never stop working on their workflow. They capture all of those responses to then continuously monitor, observe, and improve their product for their customers.

**[06:08](https://www.youtube.com/watch?v=U3MVU6JpocU&t=368s)** Let's look at what you can do at every stage of this process. Before you build anything production grade, you need to experiment a lot. You need to prove whether these AI models can actually solve for your use case.

**[06:22](https://www.youtube.com/watch?v=U3MVU6JpocU&t=382s)** So you should try different prompting techniques, for example, few-shot or chain of thought. Some of these will work great for simple tasks, and other will help with a bit more complex reasoning.

**[06:32](https://www.youtube.com/watch?v=U3MVU6JpocU&t=392s)** You should test various techniques. Prompt chaining is usually very, uh, well-received because it's gonna work better if you split your instructions in multiple prompts, or you can a- adopt a more agentic workflows like ReAct that will have a stage to plan and then reason and refine before it actually gives you an answer.

**[06:51](https://www.youtube.com/watch?v=U3MVU6JpocU&t=411s)** What is really an important part in this stage is that you need to involve your domain experts, um, because engineers shouldn't be the ones who are tweaking prompts. B- uh, and bringing all these experts will actually save a lot of your engineering time because once you do this phase right, then you will actually have a proof that

**[07:09](https://www.youtube.com/watch?v=U3MVU6JpocU&t=429s)** this works and that engineering time needs to be involved. At this stage, you should also stay model agnostic. Uh, you should incorporate and test different models, and especially when it comes to your use case, you need to think about which models can do the job better.

**[07:23](https://www.youtube.com/watch?v=U3MVU6JpocU&t=443s)** So in such case, you can, um, maybe use some, uh, different, uh, models like Gemini 2.0 Flash, which is actually really well at OCR, uh, and something that we've seen work really well lately.

**[07:35](https://www.youtube.com/watch?v=U3MVU6JpocU&t=455s)** So let's say that at this stage you know that, um, these AI models can actually work. You have a few examples that these models have, like, really good performance on.

**[07:44](https://www.youtube.com/watch?v=U3MVU6JpocU&t=464s)** But how can you test whether this will actually work in production when you will potentially have hundreds, if not thousands or millions of requests per minute? And so this is where evaluation comes in.

**[07:56](https://www.youtube.com/watch?v=U3MVU6JpocU&t=476s)** In this stage, you actually create a data set of hundreds of examples that you're gonna test your models and workflows against. And so at this stage you need to, uh, try to balance quality and cost and latency and privacy, and you're definitely gonna make a lot of trade-offs because no AI system is gonna get all of this

**[08:14](https://www.youtube.com/watch?v=U3MVU6JpocU&t=494s)** perfectly. But for example, if you need high quality, maybe you can sacrifice speed. If cost is critical, you might need some lighter and cheaper model. And this is the stage where you, where you need to define your priorities because it's always better if you define your priorities earlier in the process.

**[08:32](https://www.youtube.com/watch?v=U3MVU6JpocU&t=512s)** You should use ground truth data where possible. If you want to evaluate all these workflows, having your subject matter experts design these datasets and test these models and workflows against is gonna be very, very useful.

**[08:46](https://www.youtube.com/watch?v=U3MVU6JpocU&t=526s)** Synthetic benchmarks help, however, they will not really evaluate these models for your own use case. So it's usually very, very powerful if you can use your ground truth data.

**[08:57](https://www.youtube.com/watch?v=U3MVU6JpocU&t=537s)** But don't worry, even if you do not have ground truth data, you can use an LLM to evaluate another model's response. This is actually a very standard and reliable way when it comes to evaluating your models.

**[09:12](https://www.youtube.com/watch?v=U3MVU6JpocU&t=552s)** Very importantly at this stage, you should make sure that you're using a flexible testing framework. No matter if you're building this in-house or if you're using any external service, your AI isn't static, so your workflow should also be dynamic.

**[09:27](https://www.youtube.com/watch?v=U3MVU6JpocU&t=567s)** It should be able to capture all of these different non-deterministic responses. You need to be able to define custom metrics. You need to be able to write those metrics, metrics using Python or TypeScript.

**[09:39](https://www.youtube.com/watch?v=U3MVU6JpocU&t=579s)** So you shouldn't be looking at a very strict framework. Customizability is a very big thing here. And then finally, you should run evaluations at every stage. You should have guardrails that will check internal nodes and whether these models are actually producing responses at every step in your, uh, workflow, actually producing responses that are correct at every step

**[10:02](https://www.youtube.com/watch?v=U3MVU6JpocU&t=602s)** in your workflow. And then you should also test while you're prototyping, but then you should also utilize this evaluation phase to come back once you have some real, uh, data.

**[10:13](https://www.youtube.com/watch?v=U3MVU6JpocU&t=613s)** But how are you gonna get some real data? So let's say that you evaluate your workflows extensively with your subject matter experts, with your data that they've created, and let's say that you're now satisfied with the product that you have, so you're ready to deploy it in production.

**[10:28](https://www.youtube.com/watch?v=U3MVU6JpocU&t=628s)** So once that happens, what do you need to do? Is your job done here? When it comes to AI development, you need to monitor more things than deterministic outputs.

**[10:39](https://www.youtube.com/watch?v=U3MVU6JpocU&t=639s)** You need to log all LLM calls. You need to track all of those inputs and outputs and the latency because AI models, they really-- they're really, really unpredictable. So you need to be able to debug issues and understand how your AI behaves at every step of the way.

**[10:56](https://www.youtube.com/watch?v=U3MVU6JpocU&t=656s)** And this is becoming extremely more important with agentic workflows because agentic workflows are more complex workflows that can take different paths in your workflow and make decisions on their own.

**[11:09](https://www.youtube.com/watch?v=U3MVU6JpocU&t=669s)** You should also handle API reliability. You need to maintain, uh, stability in your API calls. You need to have retries. You need to have fallback logic to prevent outages.

**[11:19](https://www.youtube.com/watch?v=U3MVU6JpocU&t=679s)** For example, two months ago, OpenAI had four hours of downtime. So if you had a fallback logic in your productionized solution, then your, um, AI will know to go back to another model and use another model instead.

**[11:34](https://www.youtube.com/watch?v=U3MVU6JpocU&t=694s)** You should definitely have version control and staging, and you should always deploy in control environments before you roll out to the wider, uh, public. Uh, because with A- when it comes to AI, you need to be care- careful that once you update a prompt, you're not introducing a regression to another prompt or part of your workflow.

**[11:54](https://www.youtube.com/watch?v=U3MVU6JpocU&t=714s)** So you need to ensure that all these new updates, they won't break whatever you have in production. And the most important part here is that make sure to decouple your deployments from your scheduled app deployment schedule because the chances are That, um, you will need to update your AI features more frequently than you will need to update

**[12:16](https://www.youtube.com/watch?v=U3MVU6JpocU&t=736s)** your app as a whole. So make sure to do that. And so let's say that now you have deployed, you're starting to capture all of your responses from your users and create a feedback loop to identify edge cases that you capture in production to then continuously improve and make your workflow better.

**[12:37](https://www.youtube.com/watch?v=U3MVU6JpocU&t=757s)** You can capture all of these, then run evaluations again and test whether, uh, new prompts that you develop will solve for these new cases. You should also think about building a caching layer because if your system is handling some repeat queries, caching can drastically reduce costs and improve latency.

**[12:55](https://www.youtube.com/watch?v=U3MVU6JpocU&t=775s)** So for example, instead of calling an expensive LLM for the same request multiple times, you can store and serve frequent responses instantly. And this is something that is a standard these days when it comes to building with AI.

**[13:08](https://www.youtube.com/watch?v=U3MVU6JpocU&t=788s)** And finally, let's say that your product has been running reliably in production for, uh, a longer period of time, a time that you feel comfortable to then go back to that data and use it to fine-tune a custom model that will, um, basically, uh, create better responses for your specific use case, uh, can reduce reliance on API

**[13:28](https://www.youtube.com/watch?v=U3MVU6JpocU&t=808s)** calls, and in fact can work with lower costs. And so this process is becoming even more important than ever when it comes with agentic workflows because these workflows are gonna use a wide range of tools.

**[13:43](https://www.youtube.com/watch?v=U3MVU6JpocU&t=823s)** They will, um, call different APIs. They will have multi-agent structures that will execute a lot of things in parallel. So when it comes to evaluation with agentic workflows and with this test-driven approach, it's not just about measuring performance at every step in your workflow because you also need to assess the behavior of these agents to...

**[14:06](https://www.youtube.com/watch?v=U3MVU6JpocU&t=846s)** so that you can make sure that they're making the right decisions and following the intended logic. And this year, more than ever, everyone is talking about agentic workflows. But what does that actually mean?

**[14:19](https://www.youtube.com/watch?v=U3MVU6JpocU&t=859s)** Uh, I would love to talk more about how you can build all these agentic workflows, but I'm not here to give you the perfect definition of what an AI agent is, and instead, I'm gonna try to define different agentic behaviors and some different levels on how, um, they can be built.

**[14:36](https://www.youtube.com/watch?v=U3MVU6JpocU&t=876s)** So if you think about it, every AI workflow has some level of an agentic behavior in it. It's just a question of how much control, reasoning, and autonomy it has.

**[14:48](https://www.youtube.com/watch?v=U3MVU6JpocU&t=888s)** So we've looked at the past, the present, and where we're headed, and from that, we put together this framework where we define four or five different levels of agentic behavior.

**[15:00](https://www.youtube.com/watch?v=U3MVU6JpocU&t=900s)** I'll go into more details on each level, but keep in mind that this is not a final framework. It's not set in stone. As models evolve, this can expand, uh, things can blur, and, um, a lot of things can shift.

**[15:13](https://www.youtube.com/watch?v=U3MVU6JpocU&t=913s)** But for now, this will give us a way to define where we are today and what we expect to see next. At this stage, you have an LLM call, you retrieve some data from your vector database, and then you might have some inline evals, and finally you're gonna, uh, get some response from this workflow.

**[15:30](https://www.youtube.com/watch?v=U3MVU6JpocU&t=930s)** So you can notice that in this workflow, there's no reasoning, planning, or decision-making beyond what's baked into the prompt and the model behavior. So the model is doing all the reasoning here within the prompt itself, and so there is no external agent organizing, uh, the decisions or planning some actions.

**[15:48](https://www.youtube.com/watch?v=U3MVU6JpocU&t=948s)** However, there is some reasoning and some agentic behavior at the model's level. And so if we move from L0 to L1, we can see that in this stage, our workflows can now use a lot of tools.

**[16:01](https://www.youtube.com/watch?v=U3MVU6JpocU&t=961s)** And so this AI system is no longer just calling APIs, it kn- now knows when to call them and when to make those actions. And so this is where we start to see more agentic behavior because the model can decide whether, uh, it will call a specific tool or whether it will call our, uh, vector database to

**[16:20](https://www.youtube.com/watch?v=U3MVU6JpocU&t=980s)** retrieve more data before it actually, uh, generates an output. Memory here starts to play a key role because we're gonna have multi-threaded, uh, conversations and then, uh, all of this will potentially happen in parallel, so we need to capture all context throughout the whole workflow.

**[16:37](https://www.youtube.com/watch?v=U3MVU6JpocU&t=997s)** Evaluation is also needed at every sta- uh, step of the way here because we need to ensure that these models are making the right decisions, using the right tools, and returning, uh, accurate responses.

**[16:49](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1009s)** But these workflows can be as simple as on the slide right here, or even more complicated where you're gonna have more different branching happen, uh, happens at every stage in this workflow where you can have 10 different tools and the agent needs to reason whether it's gonna call the first five or the, or the last two.

**[17:08](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1028s)** And so this is, uh, where again, we see a lot more agentic behavior, but L2 is where we actually see that, um, these workflows now move from simple tool use, which is not, in many cases, it's not a simple tool use, like the previous workflows can be very complex, but now we see some structured reasoning.

**[17:28](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1048s)** This workflow will notice triggers, it can plan actions, and it can execute tasks in a structured sequence. So this means that it can break down a task into multiple steps, it can retrieve some information, it can decide to call another tool, it can evaluate its usefulness if it thinks that it needs to be refined at that stage.

**[17:48](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1068s)** And once it does this in a continuous loop, it can generate the final output. But, um, you can notice that agentic behavior here starts to look more intentional Because the system isn't just calling the tools that are, uh, listed, uh, for their use, it's also actively deciding what needs to be done and spending more time to think

**[18:08](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1088s)** what needs to be done instead of just deciding whether a tool should be called. And so at this stage, um, o- one part is that the process is still finite, so once this workflow completes the steps, um, as it plans to complete them, it will terminate rather than it will run continuously.

**[18:27](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1107s)** But it's a leap forward, um, from just calling, uh, tools. And so, um, L3 however, is where we see more autonomy, where we see more, uh, decision-making that are not, um, defined by us as the creators of this workflow.

**[18:44](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1124s)** So the L3 system can proactively take actions without waiting for direct input. So instead of responsing, responding to a single request and then terminating, this one will stay alive and will continuously monitor its environment and it will react as needed.

**[19:01](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1141s)** So for example, um, this means that it can, uh, look at your email, Slack, Google Drive, or any other tool, uh, external services actually, that you can give access to, and it can plan its next moves, whether it will execute actions in real time or asks, uh, the human for more input.

**[19:18](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1158s)** And so this is where, uh, our AI workflows become less of a tool and more of an independent system that we can use to truly make our work easier.

**[19:28](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1168s)** So for example, this one can be like a marketer that will prepare this video or a presentation that you can just take and use whenever you want. However, the final stage is where we're gonna have a fully creative workflow.

**[19:41](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1181s)** And so at L4, the AI moves betw- uh, beyond automation and reasoning, and it becomes an inventor. So instead of just executing predefined tasks or just like reasoning within some bounds, um, it can create its own new workflows.

**[19:58](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1198s)** So it can create its own utilities, whether it's agents, prompts, function calls, tools that, uh, it needs to be designed. Uh, it will pro- it will solve problems in novel way.

**[20:09](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1209s)** So while true L4 right now is definitely out of reach because there are some constraints with models like overfitting, because models, they really love their training data, and there is some issues with, uh, inductive bias where models will make assumptions, again, based on their training data.

**[20:26](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1226s)** This makes to be like a very hard task, uh, today, but that's the goal. AI that doesn't just follow instructions, but will invent, it will improve, and it will solve problems in ways we didn't even think of before.

**[20:40](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1240s)** So I would say that L1 is where we're seeing a lot of production-grade solutions. So at Vellum, we've worked with companies like Redfin, Drata, and Headspace, all of which have deployed production-grade AI solutions that fall within the L1 segment.

**[20:54](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1254s)** And again, like just using tools, it can be very simple or it can be very complex workflow. Uh, the focus is though on orchestrations. How do we train our models to interact with our system better?

**[21:07](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1267s)** How do we make our models to work with our data better? How do we make sure that whatever we retrieve from our vector databases is the right and correct context for the, uh, question that the user is asking?

**[21:20](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1280s)** And so like we're experimenting with different modalities and all of those techniques that we mentioned before, and test-driven development truly makes its case here because like you need to have different tools and models, and you need to be able to continuously improve on them to build not only a more efficient system, but a system that will work

**[21:37](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1297s)** continuously better and better. Um, however, L2 is where I think we're gonna see most innovation, uh, happen this year, and this is where we're gonna have a lot of AI agents that are being developed to plan and reason using models like o1 or o3 or DeepSeek.

**[21:54](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1314s)** Uh, we might see a bunch of different use cases. We might see a lot of innovations when it comes to the UI and the UX part of the system where we will definitely create some new experiement-- uh, experiences for our users and, um, essentially this will be, uh, a way for us to make true reasoners that will,

**[22:14](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1334s)** uh, handle complex tasks. So you're gonna have bunch of these agents just working for you doing, uh, different things. However, L3 and L4, they're still both limited by the models today, as well as the surrounding logic.

**[22:28](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1348s)** However, that doesn't mean that, um, there's not a lot of innovation happening within those two as well. So if you want to learn more about how to build your own, uh, AI agent, I've included everything that I've shared in this presentation and more.

**[22:41](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1361s)** For example, uh, architectures that you can build, what are the stages that you can test, and, uh, similar things like that. We also feature top researchers and professionals who have shared all of their learnings on how to build these for production.

**[22:54](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1374s)** So feel free to scan this QR code on the screen to download this resource. So now I think it's time to get more practical. I want to show you how I built my own SEO agent.

**[23:06](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1386s)** This specific agent automates my whole SEO process, from keyword research to content analysis, and finally for content creation. It decides whether to use tools and has an embedded evaluator that works as an editor to tell the agent if it's doing a good job.

**[23:20](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1400s)** Let's see a quick sketch of how this agent works. So in a minute, I'm gonna show you a real demo on how this agent actually works. However, I wanted to give you a high-level overview on what are the steps that this workflow will take.

**[23:34](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1414s)** And so when you look at the sketch on the screen right now, you're gonna notice that this workflow lies between L1 and L2 type of ag- agentic workflow. You have the SEO analyst and the researcher who will take a keyword and it will call Google search, and it will analyze the top performing articles for that keyword.

**[23:52](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1432s)** One, it will identify some of the good parts, uh, within these articles that we also need to amplify in our own article, but it will also identify some missing segments or areas of improvement that we should definitely write about to make sure that our Article is actually performing better than the ones that we're competing against.

**[24:12](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1452s)** And then after the research and planning is done, the writer has everything it needs to start writing the first draft. But then the first draft is passed to the editor, which is an LLM-based judge that will evaluate whether the first draft is good enough based on predefined rules that we've set in its prompt.

**[24:30](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1470s)** Then that feedback is passed back to the writer, and this will loop, uh, continuously until some, uh, criteria is met. Uh, within this loop, we also have a memory component that will capture all previous conversations between the writer and the editor.

**[24:47](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1487s)** And finally, we're gonna get a final article that's actually a very useful, um, piece of content that it's not AI-generated and not useful, but truly using all of this context in a smart way, enabling me to have a pretty impressive first draft to work with.

**[25:04](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1504s)** So now let's see the demo. For the sake of time, I'm gonna start running this workflow as I explain what this a- agent does at every step in the workflow.

**[25:13](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1513s)** So we ran this workflow with the keyword chain-of-thought prompting. And so the SEO analyst currently is taking that keyword, is taking some other parameters like my writing style, like the audience that we're trying to cater to, and it analyzes the top articles that Google is ranking for that specific keywords.

**[25:31](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1531s)** It tries to identify some good components from those articles that we need to reinforce in our article, but it also identifies some missing opportunities where the researcher is gonna utilize those to then make another search and capture more data to make our article be better than the articles that we just analyzed.

**[25:51](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1551s)** So now that the SEO analyst, uh, is done with its job, the researcher tries to capture more information about the things that, um, were previously identified as missing pieces to the puzzle.

**[26:03](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1563s)** And then the writer will take a lot of this information in its input, and it will try to create a great first draft using that data as context. So the content here that will be generated by the writer, it's not gonna be like a slop type of article.

**[26:18](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1578s)** It's not gonna be something that it's really not useful. It's gonna actually use all the context that we're sending from different articles that we just analyzed. You can also connect your RAG here that w- it will look into your database of articles and learnings, and it can really create something that's extremely useful.

**[26:36](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1596s)** Now, the editor says, "Okay, this is a good enough article, but here's some feedback." And so it passes the feedback through the memory component here, which is a chat history between these two, and then, um, this node that, uh, basically structures that input.

**[26:50](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1610s)** For the sake of this demo, the conditional here for the loop is that this loop will break if the evaluator actually tells us that this is an excellent post, which actually rarely happens.

**[27:02](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1622s)** So, um, we also said that if the loop runs for at least one time, this loop will break. And so it already ran for one time. We got still more feedback from the editor.

**[27:14](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1634s)** But in this case, for this demo, let's look at the output that we got. So mastering chain-of-thought prompting in AI, a comprehensive guide for developers. I think it's pretty okay, pretty nice.

**[27:25](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1645s)** I might change the title, but I know that the components in this article are the actual components that other articles are writing about. And so, uh, this was great.

**[27:35](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1655s)** The latency was around 118. This usually takes around 300 seconds to run when we have more evaluation loops, but it's pretty great. It gives me some foundations on how I can continue to build on this content, and it saves me a lot of my time.

**[27:49](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1669s)** So the product that I just used is called Vellum Workflows, and it was designed to bridge the gap between the product and engineering teams so they can speed up AI development while still following this test-driven approach that we talked so much about in this presentation.

**[28:04](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1684s)** However, one thing became clear. Developers want more code, developers want more control and flexibility, and they want to own their definitions in their code base. So today, I'm excited to introduce our Workflows SDK.

**[28:16](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1696s)** It provides all the building blocks you need. It's infinitely customizable, and it has a self-documenting syntax where you can actually spot how this agent is working right in your code.

**[28:27](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1707s)** It's also expressive enough so that you can understand what's happening at every stage in your code. The best part is that the UI and the code stay in sync, so whether you're defining, debugging, or improving your workflows, everyone on your team can stay aligned.

**[28:42](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1722s)** I hope that you like it. It's open source and free, and you can check it out on GitHub. Feel free to run, uh, to scan this QR code, uh, to check out the repo.

**[28:52](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1732s)** And that's a wrap. Thank you so much for listening, and I hope that today you learned something new. If you want to talk more about AI, feel free to scan this QR code on the screen to connect on LinkedIn, or if you have any questions, feel free to, um, send me a text message on my email or

**[29:07](https://www.youtube.com/watch?v=U3MVU6JpocU&t=1747s)** on Twitter. I'm gonna follow up for sure.
