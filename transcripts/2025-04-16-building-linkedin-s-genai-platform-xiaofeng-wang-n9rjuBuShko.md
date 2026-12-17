---
title: "Building LinkedIn's GenAI Platform — Xiaofeng Wang"
video_id: "n9rjuBuShko"
url: "https://www.youtube.com/watch?v=n9rjuBuShko"
upload_date: "2025-04-16"
date_precision: "exact"
duration: "17:53"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2464
---

# Building LinkedIn's GenAI Platform — Xiaofeng Wang

[Watch on YouTube](https://www.youtube.com/watch?v=n9rjuBuShko) · uploaded 2025-04-16 · 17:53 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/n9rjuBuShko-lessons-from-building-linkedins-genai-platform))

## Transcript

**[00:00](https://www.youtube.com/watch?v=n9rjuBuShko&t=0s)** [on-hold music] Uh, it's my pleasure here to share our journey on building out LinkedIn's GenAI platform.

**[00:23](https://www.youtube.com/watch?v=n9rjuBuShko&t=23s)** Uh, my name is Xiaofeng Wang, a manager of GenAI Foundation.

**[00:29](https://www.youtube.com/watch?v=n9rjuBuShko&t=29s)** Uh, let me try it one more time. Cool. Uh, in today's talk, I'd like to first share our journey on building out this platform, especially on why we're building it, how we build it, and what we're building it.

**[00:44](https://www.youtube.com/watch?v=n9rjuBuShko&t=44s)** After that, we will talk about, uh, some thought process on why this platform is critical for today's agent world. Um, hopefully after that, you agree with me this is critical component in your component-- uh, uh, in your company, and you also want to build this team.

**[01:01](https://www.youtube.com/watch?v=n9rjuBuShko&t=61s)** I want to share some tips on how to build such a team, how to hire for such a team. Towards the end, we will share some key takeaways and lessons learned.

**[01:11](https://www.youtube.com/watch?v=n9rjuBuShko&t=71s)** Before we dive into this application, uh, platform journey, I think it's important to first talk about the GenAI product experience because that's essentially what our platform is supporting for.

**[01:26](https://www.youtube.com/watch?v=n9rjuBuShko&t=86s)** Back in twenty-twenty three, LinkedIn launched the first, uh, formal GenAI feature called Collaborative Articles. This is a kind straightforward, uh, GenAI feature if we are thinking in today's standard because it's a very simple prompt in, string out type of application.

**[01:46](https://www.youtube.com/watch?v=n9rjuBuShko&t=106s)** Uh, we leverage ChatGPT-- Uh, I mean, we leverage GPT-4 model, uh, to create the long content, uh, articles on the platform and then invite our members to comment on it.

**[01:59](https://www.youtube.com/watch?v=n9rjuBuShko&t=119s)** At this stage, our team helped to build some key component behind the scene, including the gateway to centralize the access to the model, uh, some Python notebook for the prompt engineering.

**[02:11](https://www.youtube.com/watch?v=n9rjuBuShko&t=131s)** Uh, but at this time, we actually have, uh, two different tech stacks, uh, to serve the, uh, experience. In the online phase, we use Java, and in the back end, we use Python.

**[02:23](https://www.youtube.com/watch?v=n9rjuBuShko&t=143s)** Uh, we wouldn't call this as a platform at this time.

**[02:28](https://www.youtube.com/watch?v=n9rjuBuShko&t=148s)** Very soon we realize, uh, there are some limitation for this simple approach, especially it lacks the capability to inject our rich data into the product experience. Then in the mid-2023, we started to develop the second generation of the GenAI product.

**[02:47](https://www.youtube.com/watch?v=n9rjuBuShko&t=167s)** Uh, internally, we call it Copilot or Coach. Here we're showing one popular such experience on LinkedIn right now. Uh, basically it looks at, uh, your profile and the job description and then, uh, use, uh, some RAG process to give you personalized recommendation on if you are a good fit to the job.

**[03:10](https://www.youtube.com/watch?v=n9rjuBuShko&t=190s)** At this time, we started to build, uh, some platform capability. Uh, specifically in the center of our platform, we build the, uh, Python SDK on top of the popular, uh, LangChain framework to orchestrate LLM calls.

**[03:27](https://www.youtube.com/watch?v=n9rjuBuShko&t=207s)** And it also provide the key value to integrate with our large-scale infrastructure, uh, in this SDK, so our developers can easily assemble an application. We started to unify the tech stack at this stage because we realized it's really costly to transfer the Python prompt into the Java world, not to mention the error during this process.

**[03:51](https://www.youtube.com/watch?v=n9rjuBuShko&t=231s)** We started to invest on the prompt management or prompt source of truth. This is a sub-module at this stage, uh, to help developers to version their prompt and to provide some structure around their meta prompt.

**[04:07](https://www.youtube.com/watch?v=n9rjuBuShko&t=247s)** Uh, the most important piece I'd like to call out here is conversational memory. Uh, this is, uh, infrastructure to help to keep track of the LLM interactions and retrieval content and then inject those content into the final product.

**[04:24](https://www.youtube.com/watch?v=n9rjuBuShko&t=264s)** It will help us to build this kind of conversational, uh, bot.

**[04:31](https://www.youtube.com/watch?v=n9rjuBuShko&t=271s)** Now, uh, zooming to this year, uh, actually in the last year, uh, we launched our first ever, uh, real multi-agent system called, uh, LinkedIn Hiring Assistant. Uh, this is, uh, multi-agent systems to help our recruiters to do their work, uh, efficiently, especially it automate several tedious task, uh, normally recruiter need to do manually, like,

**[04:55](https://www.youtube.com/watch?v=n9rjuBuShko&t=295s)** um, uh, post the job, um, and evaluate hundreds of candidates, then, uh, reach out to them.

**[05:06](https://www.youtube.com/watch?v=n9rjuBuShko&t=306s)** Our platform also start to evolve into the agent platform. Uh, from the framework side, we extend the support of the Python SDK into a more large-scaled, uh, distributed agent orchestration layer.

**[05:21](https://www.youtube.com/watch?v=n9rjuBuShko&t=321s)** It will handle the distributed agent execution and also handle the more complicated scenarios like retry logic and the traffic shift. Uh, for folks who build agent, uh, I think you probably know the skills or APIs are one key aspect of the agent because we expect, uh, this agent to perform some action.

**[05:45](https://www.youtube.com/watch?v=n9rjuBuShko&t=345s)** One investment we did at this, uh, time is around the skill registry. Basically, we have a set of tools, uh, to help our developers to publish their API into this centralized skill registry.

**[05:59](https://www.youtube.com/watch?v=n9rjuBuShko&t=359s)** This skill registry can handle the skill discovery problem-

**[06:03](https://www.youtube.com/watch?v=n9rjuBuShko&t=363s)** Skill invocation problem. So in your application, it's actually very easy to call the API to perform some task.

**[06:11](https://www.youtube.com/watch?v=n9rjuBuShko&t=371s)** Another key component, uh, we invest at this stage is on the memory. In addition to the conversational memory, we extend, uh, its capability into the experiential memory. Essentially, it's a memory storage to, uh, extract and analyze, and infer the contextual knowledge from the interaction between the agent and our user.

**[06:33](https://www.youtube.com/watch?v=n9rjuBuShko&t=393s)** We also organize this memory into different layers, including the, um, uh,

**[06:40](https://www.youtube.com/watch?v=n9rjuBuShko&t=400s)** working memory, long-term memory, collective memories. Uh, this can help our agent to be aware of the surrounding content. Uh, lastly, at this, uh, time, we also realize the observability is super important because agent, uh, one key aspect to define agent is autonomous, right?

**[06:59](https://www.youtube.com/watch?v=n9rjuBuShko&t=419s)** Uh, because agent can decide what API they can call, uh, what LL, uh, uh, LLM they need to call. So it's actually very hard to predict its behavior. So we started to invest on the observability.

**[07:13](https://www.youtube.com/watch?v=n9rjuBuShko&t=433s)** Uh, particularly, we build our in-house solution on top of the OTEL to keep track very low level granularity of the, uh, telemetry data. So we can use this data to replay the, uh, agent call.

**[07:27](https://www.youtube.com/watch?v=n9rjuBuShko&t=447s)** And we also add a actual layer of the analytics on top of it. So we can use that to guide the future optimization of our agent systems.

**[07:37](https://www.youtube.com/watch?v=n9rjuBuShko&t=457s)** Let's put together all the components we build for this platform. Uh, we can classify them into four layers, basically, including the orchestration, prompt engineering, tools and the skills invocation, content, and the memory, uh, management.

**[07:54](https://www.youtube.com/watch?v=n9rjuBuShko&t=474s)** Uh, of course, that's not everything in the LinkedIn GenAI ecosystem. Uh, in addition, we have our sister teams to build out the modeling layer, like fine-tune the open source models, responsible AI layers to make sure the agent is behave according to our policy and standard, and also the, uh, AI platform or machine learning infrastructure team to host

**[08:19](https://www.youtube.com/watch?v=n9rjuBuShko&t=499s)** those models. The key value proposition for this, uh, GenAI platform is actually to, uh, be the unified interface for this complex ecosystem.

**[08:34](https://www.youtube.com/watch?v=n9rjuBuShko&t=514s)** So our developers don't need to necessarily understand all those individual box when they build, uh, their application. Instead, they can leverage our platform to quickly access to this entire ecosystem.

**[08:47](https://www.youtube.com/watch?v=n9rjuBuShko&t=527s)** Uh, for example, uh, in our SDK, the developer can just switch one parameter in the one line of the code to switch from the OpenAI model to our on-prem model.

**[09:00](https://www.youtube.com/watch?v=n9rjuBuShko&t=540s)** Of course, they still need to do the prompt engineering, but that reduce a lot of the complexity on the infrastructure integration phase.

**[09:09](https://www.youtube.com/watch?v=n9rjuBuShko&t=549s)** Uh, last but the most important is because of this is a centralized platform, uh, it provide a place to enforce the best practice and governance. So we can make sure our developers are building the applications efficiently but also responsibly.

**[09:28](https://www.youtube.com/watch?v=n9rjuBuShko&t=568s)** As you can see from our journey, we actually started to build this, uh, platform piece by piece, and then this platform start to emerge. If we take one step back and think, oh, do we really need this platform at this time?

**[09:41](https://www.youtube.com/watch?v=n9rjuBuShko&t=581s)** Especially there are lots of, uh, uh, uh, vendor product, uh, on this space. Shall we buy it, build it? And why do we need to buy it or build it?

**[09:51](https://www.youtube.com/watch?v=n9rjuBuShko&t=591s)** Uh, here are some thoughts. Um, the short answer is yes. The reason behind it is, uh, we feel like, uh, GenAI is a totally different and new AI systems compared to the traditional AI systems.

**[10:04](https://www.youtube.com/watch?v=n9rjuBuShko&t=604s)** So in the traditional AI systems, there's a clear cutoff between the, uh, AI model optimization phase and the model serving phase. So AI engineers and the product engineers can operate in two different tech stack.

**[10:19](https://www.youtube.com/watch?v=n9rjuBuShko&t=619s)** Uh, they usually don't, uh, need to, uh, work on the same code base. But in the GenAI systems, what we're seeing is this line between the optimization phase and the serving phase disappear.

**[10:33](https://www.youtube.com/watch?v=n9rjuBuShko&t=633s)** Basically, everyone is AI engineer who can optimize the overall system performance. This actually create the new challenge of the tooling and the best practice in the company.

**[10:47](https://www.youtube.com/watch?v=n9rjuBuShko&t=647s)** Essentially, we think these GenAI systems or, uh, agent systems is a compound AI system. Here, we borrow the definition from Berkeley AI Research Lab. A compound AI system can be defined as a system which tackles AI tasks using multiple interacting components, including multiple calls to models, retrievers or external tools.

**[11:10](https://www.youtube.com/watch?v=n9rjuBuShko&t=670s)** As you can see, this is actually skill gap across AI engineer and product engineer. And I believe this, uh, GenAI platform is trying to bridge this gap.

**[11:23](https://www.youtube.com/watch?v=n9rjuBuShko&t=683s)** To summarize, uh, we believe this platform is critical for your success, mainly because it can bridge the skill gaps between those two group of engineers.

**[11:34](https://www.youtube.com/watch?v=n9rjuBuShko&t=694s)** Okay. Let's say if you want to build this, uh, platform in your company and how to hire it is a frequent question, uh, I heard. Um, I basically look into, uh, my great engineering team and, uh, extract all the key qualifiers from those top engineers.

**[11:54](https://www.youtube.com/watch?v=n9rjuBuShko&t=714s)** And, uh, I put all the qualifications here. Uh, the ideal candidate in this team is a strong software engineer, uh, who can build infrastructure integration. They have a good developer, uh, PM skills to design the interface.

**[12:12](https://www.youtube.com/watch?v=n9rjuBuShko&t=732s)** Uh, ideally, they have the AI and the data science background to understand the latest techniques. They are the people who can learn from the latest techniques, but at the same time, they are hands-on.

**[12:26](https://www.youtube.com/watch?v=n9rjuBuShko&t=746s)** Unfortunately, [chuckles] it's really hard to get those candidates. If you get them, uh, it's probably worth more than a unicorn. [laughs]

**[12:33](https://www.youtube.com/watch?v=n9rjuBuShko&t=753s)** Realistically, we are making multiple trade-offs in the hiring. Uh, here are some principle, uh, we follow, and it's actually working pretty well. Want to share here.

**[12:45](https://www.youtube.com/watch?v=n9rjuBuShko&t=765s)** In terms of the core skills, uh, we usually prioritize the stronger software engineer skills over the AI expertise. This might be controversial, but, uh, uh, uh, we can discuss if you are interested.

**[13:01](https://www.youtube.com/watch?v=n9rjuBuShko&t=781s)** Second is, instead of hiring for experience or degrees, we hire for the potential because this field is evolving so fast, most of the experience might be outdated.

**[13:14](https://www.youtube.com/watch?v=n9rjuBuShko&t=794s)** In case you won't be able to find a single engineer with all the qualifications we're showing here, uh, the way we are solving this problem is to hire or diversify the team.

**[13:26](https://www.youtube.com/watch?v=n9rjuBuShko&t=806s)** So, so for example, uh, in our team, we have some full stack software engineers. We have, uh, data scientists. We have AI engineers and, uh, data engineers. We also have, uh, fresh grads, uh, from the top research university and also, uh, some people from the startup background.

**[13:49](https://www.youtube.com/watch?v=n9rjuBuShko&t=829s)** And then we put them together, uh, into the project. What we're seeing is, based on those collaboration, those strong engineers start to pick up new skills in the project, and very soon, they started to grow into these ideal candidates.

**[14:04](https://www.youtube.com/watch?v=n9rjuBuShko&t=844s)** Uh, lastly is, uh, want to emphasize is, uh, the critical thinking. Uh, one constant topic, uh, in our team meeting is, uh, no matter what we're building right now, it will be outdated within a year or even less than six month.

**[14:20](https://www.youtube.com/watch?v=n9rjuBuShko&t=860s)** So we consistently evaluate the latest open source package, talking with vendors, and deprecate our solution more proactively.

**[14:30](https://www.youtube.com/watch?v=n9rjuBuShko&t=870s)** Cool. Let's talk about the sa-- uh, some, uh, key takeaways, uh, especially on the tech stack choice. If possible, we strongly recommend Python. We started with Java and Python.

**[14:43](https://www.youtube.com/watch?v=n9rjuBuShko&t=883s)** Uh, there are some back and forth of the debate internally, but finally, we picked Python, and I think that's the right choice, especially most research and open source, uh, are in this space.

**[14:55](https://www.youtube.com/watch?v=n9rjuBuShko&t=895s)** Based on our experience, it's also scalable. In terms of the, uh, key components you want to build in this platform, the first one is a prompt source of truth.

**[15:06](https://www.youtube.com/watch?v=n9rjuBuShko&t=906s)** Prompt in some way is like a traditional model parameters. You want to have a really robust systems to version control your prompt. This is really, really critical for the operational stability.

**[15:18](https://www.youtube.com/watch?v=n9rjuBuShko&t=918s)** You don't want accidentally edit your prompt in production and, uh, see some really side effect.

**[15:25](https://www.youtube.com/watch?v=n9rjuBuShko&t=925s)** Second key component is on the memory. I think in today's, uh, meeting, uh, I-I-I mean, today's talk, someone already talked about it. Memory is a really key component to inject your rich data into the agent experience.

**[15:40](https://www.youtube.com/watch?v=n9rjuBuShko&t=940s)** Lastly, in the agent era, uh, one key new component we are building is on the uplifting our APIs into skills which can be called from the agent easily. So you can, uh, build some surrounding tooling and infrastructure to support this need.

**[16:02](https://www.youtube.com/watch?v=n9rjuBuShko&t=962s)** All right. Let's talk about how to, uh, scale this solution and got-- get it adopted. Uh, from our experience, instead of trying to build this full-fledged platform at the beginning, try to solve immediate need.

**[16:16](https://www.youtube.com/watch?v=n9rjuBuShko&t=976s)** For example, we started with a simple Python library to support orchestration. Then we started to grow into all the components we're seeing here. Second is, uh, focus on the infrastructure and the scalable solution.

**[16:31](https://www.youtube.com/watch?v=n9rjuBuShko&t=991s)** At LinkedIn, we actually have a pretty good success story by leveraging our, uh, messaging infrastructure, uh, to be as a memory layer. Uh, it's both cost efficient and scalable.

**[16:44](https://www.youtube.com/watch?v=n9rjuBuShko&t=1004s)** Lastly is, uh, focus on the developer experience. By the end of the day, this platform is trying to help developer to be as productive as possible. Their adoption is a key for the success.

**[16:57](https://www.youtube.com/watch?v=n9rjuBuShko&t=1017s)** If you can design this platform, please focus on, uh, how to align your technology with their existing, uh, workflow, so it will ease adoption and, uh, be more successful.

**[17:11](https://www.youtube.com/watch?v=n9rjuBuShko&t=1031s)** Uh, we actually have lots of low-level details on the technical side. Uh, if you are interested, please check out our engineering blog post, uh, on LinkedIn, uh, by Karthik, Sandeep, and myself.

**[17:24](https://www.youtube.com/watch?v=n9rjuBuShko&t=1044s)** Uh, with that, uh, thank you for your attention, and, uh, if you are having more questions, happy to answer that after the talk. Thank you. [upbeat music]
