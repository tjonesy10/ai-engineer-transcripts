---
title: "Building Applications with AI Agents — Michael Albada, Microsoft"
video_id: "R30col3UPUg"
url: "https://www.youtube.com/watch?v=R30col3UPUg"
upload_date: "2025-07-24"
date_precision: "exact"
duration: "15:50"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3225
---

# Building Applications with AI Agents — Michael Albada, Microsoft

[Watch on YouTube](https://www.youtube.com/watch?v=R30col3UPUg) · uploaded 2025-07-24 · 15:50 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/R30col3UPUg-building-applications-ai-agents))

## Transcript

**[00:00](https://www.youtube.com/watch?v=R30col3UPUg&t=0s)** [upbeat music] It's a pleasure to be with you today.

**[00:16](https://www.youtube.com/watch?v=R30col3UPUg&t=16s)** My name is Michael Albada, and I'm a principal applied scientist at Microsoft. And today I'm gonna be presenting on Building Applications with AI Agents. So just as a brief bio, I've been at Microsoft for about two years, where I've been one of the key contributors to Security Copilot and the recently announced Security Copilot agents, specifically working in

**[00:33](https://www.youtube.com/watch?v=R30col3UPUg&t=33s)** the cybersecurity division. Before that, I spent four years working on machine learning at Uber, lots of big geospatial problems, and I was in startups before that. And this talk is really a distillation of a three-hundred-page book that I have coming out with O'Reilly.

**[00:46](https://www.youtube.com/watch?v=R30col3UPUg&t=46s)** Uh, the first seven chapters are already up on early release on the platform, and it is going to print next month. And while I'll be focusing mostly on slides, I won't get too deep into code for this particular talk.

**[00:58](https://www.youtube.com/watch?v=R30col3UPUg&t=58s)** I just wanna say that there is full code examples backing everything I'm describing here. So if you wanna dive in a little bit deeper, take a look of what this looks like in actual code.

**[01:06](https://www.youtube.com/watch?v=R30col3UPUg&t=66s)** Um, this is to give you a brief-- a, uh, introduction to that. So to give a brief overview of what I'll be covering, I'll be talking a little bit about the promise and obstacles that we're seeing so far in agentic development.

**[01:18](https://www.youtube.com/watch?v=R30col3UPUg&t=78s)** I'll go through some of the core components that are required to build really effective AI systems that we get to production, and then I'll talk through some of the common pitfalls and lessons.

**[01:28](https://www.youtube.com/watch?v=R30col3UPUg&t=88s)** So there's a tremendous amount of excitement that's happening here. To just take one data point, if we look at the companies that have been accepted to Y Combinator just over the last three years, we've seen a two hundred and fifty-four percent increase in companies that are describing themselves as agentic or as if they are building agents.

**[01:42](https://www.youtube.com/watch?v=R30col3UPUg&t=102s)** Uh, certainly we're seeing a lot of increased investment. There's a lot of excitement here. Um, but I think we're also seeing that these are really hard problems that we're going after.

**[01:50](https://www.youtube.com/watch?v=R30col3UPUg&t=110s)** And so if we're looking at some of the leading agentic benchmarks from academia, we're seeing these are hard tasks that require a sequence of multiple tool calls, multiple executions, and really operating in complex environments.

**[02:03](https://www.youtube.com/watch?v=R30col3UPUg&t=123s)** If we were to go back five or ten years, we'd be in the single digits on some of these tasks. So the fact that we're getting up to in the fifties, sixties, and seventies on some of this is really impressive.

**[02:12](https://www.youtube.com/watch?v=R30col3UPUg&t=132s)** And I think just as Clay described, we wanna move to where, uh, the puck is moving, and it's actually accelerating in that direction. But if you're going and trying to build your own agentic system, do not expect per-- uh, perfection by any measure.

**[02:25](https://www.youtube.com/watch?v=R30col3UPUg&t=145s)** And it-- we're seeing it's quite easy to get to those initial prototype stages that might get you to seventy percent accuracy, but it's increasingly challenging to go after, uh, that long tail of increasingly complex scenarios.

**[02:37](https://www.youtube.com/watch?v=R30col3UPUg&t=157s)** So just to give a brief, uh, definition to start, I'm sure you've heard a few of these at the conference so far, but I'm defining it as an entity that can reason, act, communicate, and adapt to solve tasks.

**[02:47](https://www.youtube.com/watch?v=R30col3UPUg&t=167s)** And so we treat the foundation model as a foundation, and then we can add these additional components to increase the performance and effectiveness in different scenarios. There's been a lot of discussion about what constitutes an agentic, uh, system, and I think, uh, Andrew Ng helped clarify this, that it's not a binary distinction, but it really is a

**[03:05](https://www.youtube.com/watch?v=R30col3UPUg&t=185s)** continuum. It really is a spectrum. And what I would add on to that is there's a second axis that we should consider, which is the effectiveness of the system.

**[03:14](https://www.youtube.com/watch?v=R30col3UPUg&t=194s)** And so I wouldn't think about agency or the agentic-ness of your system as a goal or an end in and of itself. It is a tool to help you solve problems.

**[03:23](https://www.youtube.com/watch?v=R30col3UPUg&t=203s)** And so I just think as a classic example of something that has a very low degree of agency, but a really high degree of efficacy, it's robotic process automation.

**[03:32](https://www.youtube.com/watch?v=R30col3UPUg&t=212s)** This is a previous generation of automation that's been incredibly helpful and incredibly useful and is used by many companies and delivers a lot of economic value. The problem is those types of automations are fixed.

**[03:44](https://www.youtube.com/watch?v=R30col3UPUg&t=224s)** They're brittle. Small changes to the input can allow the entire thing to break. So it requires a lot of manual intervention to continue maintaining and updating these. And so I think part of the promise as we move to these more agentic systems is they're flexible, they're adaptable, and they unlock this additional capability of adapting to and responding

**[04:02](https://www.youtube.com/watch?v=R30col3UPUg&t=242s)** to those changing inputs. But we wanna make sure that any time we're adding agency to our system, when we're moving along to the right, we're staying at that very high level of effectiveness.

**[04:11](https://www.youtube.com/watch?v=R30col3UPUg&t=251s)** We wanna make sure that any incremental addition towards agency maintains that high level of performance. What we don't wanna do is end up compromising the degree of effectiveness, and I think there's no shortage of bad chatbots that we've seen shipped by many companies that are relatively low on efficacy and relatively low on agency.

**[04:30](https://www.youtube.com/watch?v=R30col3UPUg&t=270s)** But we also want to avoid our going out over our skis, building agentic systems that are low in efficacy. That's what I would call the future news stories that all of us want to avoid so that as we're designing things, we're delivering things that are delivering value.

**[04:44](https://www.youtube.com/watch?v=R30col3UPUg&t=284s)** So I'll start with, uh, tool use. And I just wanna say, this is a really-- it's such a powerful idea, and it's really simple in principle. We're working with foundation models.

**[04:52](https://www.youtube.com/watch?v=R30col3UPUg&t=292s)** These are autoregressive generative models that are predicting one token at a time. Typically, those are predicting natural language, but they can also output function calls. And so if you are exposing tools and functionality to this language model in the attribute that we are calling an entity, all of a sudden, that agent can now invoke functions, and we're

**[05:12](https://www.youtube.com/watch?v=R30col3UPUg&t=312s)** now exposing the full range of tools that we can expose over APIs. So just think about the incredible functionality that you can expose to this, but also the risk and challenge that comes along with it.

**[05:22](https://www.youtube.com/watch?v=R30col3UPUg&t=322s)** And so it requires a great de-degree of, uh, discernment and responsibility to think about which of those functionalities we're going to expose and in what way so that we can deliver values to our customers.

**[05:32](https://www.youtube.com/watch?v=R30col3UPUg&t=332s)** And of course, this also operates in a loop. So we apply that parser to the outputted text, we invoke the tool, and we get some response back, some observation.

**[05:41](https://www.youtube.com/watch?v=R30col3UPUg&t=341s)** That's a way of providing more information to the agent that it can use to solve problems. We then continue this in a loop until we take our final output, and we generate that for the customer.

**[05:52](https://www.youtube.com/watch?v=R30col3UPUg&t=352s)** As you're thinking about designing and building tools, one really common fallacy I see is to think that there's a one-to-one mapping between your APIs and your tools. If you're working in an organization that has three hundred APIs, please do not register three hundred tools with your agent.

**[06:06](https://www.youtube.com/watch?v=R30col3UPUg&t=366s)** It will get really confused. And something we've seen empirically is that the more tools that you expose to your-- to an individual prompt, to an individual completion call, the less accuracy you see overall.

**[06:18](https://www.youtube.com/watch?v=R30col3UPUg&t=378s)** There's more semantic collision between those different tools. So if at all possible, reduce the number of tools that you're exposing at a single time and really try and group them together in logical ways.

**[06:28](https://www.youtube.com/watch?v=R30col3UPUg&t=388s)** You want to keep that scope really specific, really clear, specific names and descriptions, and those tools should really feel like a single human-facing action. So now that you've exposed this rich functionality and tools to your agent, you need to think about how you're going to invoke it and what the orchestration pattern is going to look like.

**[06:45](https://www.youtube.com/watch?v=R30col3UPUg&t=405s)** I would recommend that you keep it simple, and in particular, just a huge amount of, of great work can be done with these standard workflow patterns. And it's applying it-- So if it can fall into a single chain, please do that.

**[06:58](https://www.youtube.com/watch?v=R30col3UPUg&t=418s)** It will make it easier to measure, it will keep your cost down, it'll keep your reliability up, and it'll allow you to deliver value for customers more easily. And you can also apply different types of branching logic.

**[07:08](https://www.youtube.com/watch?v=R30col3UPUg&t=428s)** You can rely on the LLM to choose which path through the tree that you might want to go through. I work in cybersecurity, and applying these types of patterns works really nicely for deciding what the severity of an incident is, what additional information we need to enrich in performing and going through that multi-hop enrichment and reasoning.

**[07:24](https://www.youtube.com/watch?v=R30col3UPUg&t=444s)** It's incredibly valuable. Moving to-- through to a full agentic pattern is putting more power into the hands of the model. You're relying on it to choose which actions to invoke and do that repeatedly in order to solve some work.

**[07:38](https://www.youtube.com/watch?v=R30col3UPUg&t=458s)** And it's just harder to measure, and it's harder to get full performance out of that. But remember the bitter lesson. If you are getting to a point where your chains and the trees that you're building out are becoming so complex and so convoluted, and they're difficult to maintain, that's probably a sign that you want to move to

**[07:53](https://www.youtube.com/watch?v=R30col3UPUg&t=473s)** a more agentic pattern that will make it easier to maintain long term, and it might be something that you might want to start considering, uh, doing some additional fine-tuning on your model for that.

**[08:03](https://www.youtube.com/watch?v=R30col3UPUg&t=483s)** The other pattern that we found to be incredibly useful, and I think we'll see, uh, scale, um, in the future, is too many teams are relying on the large language model to apply the logic that they want to have applied.

**[08:15](https://www.youtube.com/watch?v=R30col3UPUg&t=495s)** So if you have some fixed business logic, if you on-only want to take an action if A, B, and C are correct, what you can do is expose tools to your agent to update each of those states, and you can apply sanitation-- sanitization and validation on each of those.

**[08:29](https://www.youtube.com/watch?v=R30col3UPUg&t=509s)** You keep your logic in determinau-deterministic fixed business logic that you can maintain over time, and you allow-- you maintain the state external to the model. And so that way, you can ensure that the correct actions are only taken when those conditions are met.

**[08:44](https://www.youtube.com/watch?v=R30col3UPUg&t=524s)** There's also been a real interest in moving from single-agent to multi-agent systems. I think the best reason that I know to break down a single-agent system to a multi-agent system is exactly that problem I was describing earlier with tool calls.

**[08:57](https://www.youtube.com/watch?v=R30col3UPUg&t=537s)** If you just start dumping too many tools into a single prompt, it'll get overwhelmed. But if you can break down those larger groups of tools into semantically similar groups, register it with a individual agent, and then rely on this coordinator to route to the appropriate agent to handle that task is a great way to continue to scale

**[09:15](https://www.youtube.com/watch?v=R30col3UPUg&t=555s)** as your number of tools grows, so you can handle a wider variety of, of scenarios. There's also been a lot of talk about the Agent2Agent Protocol. It's a really exciting future direction.

**[09:25](https://www.youtube.com/watch?v=R30col3UPUg&t=565s)** Most of the successful multi-agent systems that I've seen have been built by an individual team that is able to coordinate that. I think what Agent2Agent Protocol is really reaching towards and aiming towards is a future where different teams building different agents are able to discover and coordinate and work together.

**[09:40](https://www.youtube.com/watch?v=R30col3UPUg&t=580s)** I think we will see more of that, but it's really early days, and there's plenty of additional technical and security questions to work through for that.

**[09:47](https://www.youtube.com/watch?v=R30col3UPUg&t=587s)** This brings us to evaluation. My general recommendation, both, both for my team and I think for just about everyone, is invest more in evaluation. It's gotten so easy to build, and it is very easy to get to your seventy percent or eighty percent accuracy.

**[10:02](https://www.youtube.com/watch?v=R30col3UPUg&t=602s)** But there are so many hyperparameters to choose. How many agents? How many tools do you expose? Which model do you use? What type of memory do I want to use?

**[10:10](https://www.youtube.com/watch?v=R30col3UPUg&t=610s)** All of those pr-- questions are almost impossible to answer without a high-quality, rigorous evaluation set. So I really encourage everyone to focus more time on this than you think, and really, it's moving us towards a type of test-driven development with agents.

**[10:24](https://www.youtube.com/watch?v=R30col3UPUg&t=624s)** Your agent then becomes defined in terms of the inputs and the outputs that you're expecting, and there's a whole range of tools that you can use to then automatically improve relative to that.

**[10:33](https://www.youtube.com/watch?v=R30col3UPUg&t=633s)** So labeling, I think, is a bit of a bad word from all of our time in machine learning. That is the thing that we outsourced to Mechanical Turk. I think that is no longer something that we can do and that really the AI architects and the AI, AI engineers are-- who are building agents, you really need to

**[10:48](https://www.youtube.com/watch?v=R30col3UPUg&t=648s)** take more ownership and responsibility of exactly what you want, you want your agent to do. And so spending time defining those inputs and outputs can really help accelerate your team in making all of those hard questions as you move forward, and the ground is changing under us in terms of models and frameworks.

**[11:03](https://www.youtube.com/watch?v=R30col3UPUg&t=663s)** And so you take those user inputs, you run it through your agent, and you get your outputs. There needs to be some amount of human review, and then you take those new additions, you add them to your evaluation set.

**[11:13](https://www.youtube.com/watch?v=R30col3UPUg&t=673s)** Once you have this evaluation set, you can now run it through your agent and go through our evaluation loop. You can analyze your failures. You probably want to do some type of clustering and summarization on those outputs, and you can suggest improvements.

**[11:25](https://www.youtube.com/watch?v=R30col3UPUg&t=685s)** And if this looks like a lot of work, fortunately, there are fantastic tools to help you with this, and it's not as hard as it looks. So a couple incredible open source libraries I recommend, IntellAgent, which is great at generating additional synthetic inputs.

**[11:37](https://www.youtube.com/watch?v=R30col3UPUg&t=697s)** Let's say you don't necessarily have access to your raw user data, uh, for, uh, security or privacy concerns, or let's say you're building something that hasn't shipped yet. Synthetic data can get you a long way.

**[11:49](https://www.youtube.com/watch?v=R30col3UPUg&t=709s)** Uh, Microsoft has also open-sourced PyRIT, which is great for red teaming agents, a fantastic idea to run and launch before you ship your agents that will try jailbreak, red team, and try and otherwise compromise, uh, your agent.

**[12:00](https://www.youtube.com/watch?v=R30col3UPUg&t=720s)** Great strategy to take. Label Studio is a great framework to help you build up these evaluation sets. And then there's this whole rich set of tools. So besides automatic prompt optimization, automatic prompt engineering, we also have Trace, TextGrad, DSPy.

**[12:15](https://www.youtube.com/watch?v=R30col3UPUg&t=735s)** All of these allow you to set hyperparameters and calculate gradients using a foundation model as a judge, so it can look at your failures and automatically suggest changes back through your flows to automatically improve your system.

**[12:28](https://www.youtube.com/watch?v=R30col3UPUg&t=748s)** So instead of you manually looking at examples and having to say, "Well, maybe this thing will work, and I'll run it through," there's a lot of development by anecdote happening right now.

**[12:36](https://www.youtube.com/watch?v=R30col3UPUg&t=756s)** And I just encourage all of us that as we build up these evaluation sets and run in batch and start analyzing at the aggregate level, it allows us to make more intelligent steps to take the parallel over to, uh, optimizing a neural network model.

**[12:49](https://www.youtube.com/watch?v=R30col3UPUg&t=769s)** Slightly larger batches will help us take more accurate steps towards the, the global minimum.

**[12:56](https://www.youtube.com/watch?v=R30col3UPUg&t=776s)** This brings us to observability. I think the iceberg is a fantastic metaphor here. We're working with generative models. They're very good at generating content. That's a very good thing, but it also is a real challenge for us as we're thinking about evaluating these systems at scale.

**[13:11](https://www.youtube.com/watch?v=R30col3UPUg&t=791s)** And as soon as you deploy these and get this out into the hands of customers, it becomes really hard to understand what's actually happening out there and really understanding the full range of failures and use cases.

**[13:21](https://www.youtube.com/watch?v=R30col3UPUg&t=801s)** So I encourage you to use tools like OpenLLMetry and OpenTelemetry integrations. You really want to have detailed logs and tracing, and probably some way of doing additional clustering and automated summarization to understand those main categories of failure modes, so that you can optimize and improve your system more easily.

**[13:39](https://www.youtube.com/watch?v=R30col3UPUg&t=819s)** And now this brings us to just a few of the, the common pitfalls that we've, uh, we've seen, both internally and also speaking with folks outside of Microsoft. Just insufficient evals is far and away the, the biggest limitation and challenge that I see.

**[13:50](https://www.youtube.com/watch?v=R30col3UPUg&t=830s)** But also on the tool side, maybe you haven't built enough tools. Maybe the, the descriptions are not sufficiently accurate or clear. Uh, maybe there's too high a degree of semantic overlap between your tools, and so individual completion calls are getting confused between those tools and, and leading to worse outcomes than you suspect.

**[14:08](https://www.youtube.com/watch?v=R30col3UPUg&t=848s)** And then excessive complexity. There's so many bells and whistles these days. It's very easy to go chasing these other things. I just encourage us all, stay really focused on the principles, really focused on what we're trying to achieve, and only add additional complexity if we've actually tested and make sure that it's actually providing for a better experience

**[14:25](https://www.youtube.com/watch?v=R30col3UPUg&t=865s)** for our users and customers. And then this lack of learning. So tightening up the learning loop is really challenging. All of this content makes it hard to sift through.

**[14:34](https://www.youtube.com/watch?v=R30col3UPUg&t=874s)** And so really focusing on, uh, getting down to those root causes and suggesting improvements that will result in a better system.

**[14:42](https://www.youtube.com/watch?v=R30col3UPUg&t=882s)** And then the final thing I'll add is, coming from the cybersecurity division, this is such an exciting time for this technology. I think it's going to help us in so many ways.

**[14:49](https://www.youtube.com/watch?v=R30col3UPUg&t=889s)** But agentic systems are a new class of potential vulnerability, and so I just encourage all of us to really design for safety at every layer. Uh, PyRIT can definitely help on many layers of this, but just good software engineering and good principle, uh, principles are really critical for this.

**[15:03](https://www.youtube.com/watch?v=R30col3UPUg&t=903s)** And make sure that you're building tripwires and detectors at different stages of your agentic stack so that you can eject out and fall back, uh, to human review in all of the critical cases.

**[15:13](https://www.youtube.com/watch?v=R30col3UPUg&t=913s)** Uh, so this brings me to the end of my talk, and I think I'll just close with a, a quote that I love from Paul Krugman, that, "Productivity isn't everything, but in the long run it is almost everything.

**[15:23](https://www.youtube.com/watch?v=R30col3UPUg&t=923s)** A country's ability to improve its standard of living over time depends almost entirely on its ability to raise its output per worker." I really think we're at the beginning of an upshift in the amount of work that every single one of us can accomplish, and I think this new, uh, design pattern for agents is gonna help each

**[15:39](https://www.youtube.com/watch?v=R30col3UPUg&t=939s)** of us accomplish more, and I'm really excited about what we're gonna be able to do together. Thank you so much. [upbeat music]
