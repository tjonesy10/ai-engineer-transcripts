---
title: "How to Build Planning Agents without losing control - Yogendra Miraje, Factset"
video_id: "sl3icG-IjHo"
url: "https://www.youtube.com/watch?v=sl3icG-IjHo"
upload_date: "2025-07-23"
date_precision: "exact"
duration: "15:58"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2177
---

# How to Build Planning Agents without losing control - Yogendra Miraje, Factset

[Watch on YouTube](https://www.youtube.com/watch?v=sl3icG-IjHo) · uploaded 2025-07-23 · 15:58 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/sl3icG-IjHo-build-planning-agents-without-losing-control))

## Transcript

**[00:00](https://www.youtube.com/watch?v=sl3icG-IjHo&t=0s)** [upbeat music] Hi everyone, I'm Yogi.

**[00:17](https://www.youtube.com/watch?v=sl3icG-IjHo&t=17s)** I work at FactSet, a financial data and software company. And today I'll be sharing some of my experience while building agent.

**[00:27](https://www.youtube.com/watch?v=sl3icG-IjHo&t=27s)** In last few years, we have seen tremendous growth in AI, and especially in last couple of years, we are on exponential curve of intelligence growth.

**[00:38](https://www.youtube.com/watch?v=sl3icG-IjHo&t=38s)** And yet, it feels like when we are develop AI applications, driving a monster truck through a crowded mall with the tiny joysticks. So AI applications have not seen its ChatGPT moment yet.

**[00:53](https://www.youtube.com/watch?v=sl3icG-IjHo&t=53s)** There are many reasons why agents don't behave, but probably one reason that strikes out is it misses the right context.

**[01:04](https://www.youtube.com/watch?v=sl3icG-IjHo&t=64s)** And in case of enterprises, often it means that it does not have knowledge of enterprise-specific workflows.

**[01:13](https://www.youtube.com/watch?v=sl3icG-IjHo&t=73s)** But before that, we will see some common context, and just like agents, human also need a common context. So let's start with some key definitions.

**[01:24](https://www.youtube.com/watch?v=sl3icG-IjHo&t=84s)** So as you know, LLMs are limited by the knowledge at the time of training, so we enhance their functionality by

**[01:34](https://www.youtube.com/watch?v=sl3icG-IjHo&t=94s)** increase it by tool. And when you combine this LLM with tool and memory, we call it augmented LLM. When you place this augmented LLM on a static and predefined path, we call it a workflow.

**[01:48](https://www.youtube.com/watch?v=sl3icG-IjHo&t=108s)** And if these augmented LLMs have high autonomy and feedback loop, we call it as an agent.

**[01:56](https://www.youtube.com/watch?v=sl3icG-IjHo&t=116s)** Now, workflows are controllable and reliable, while agents have flexibility and they are highly autonomous. So the question is: Can we get best of both worlds? So the answer is yes.

**[02:09](https://www.youtube.com/watch?v=sl3icG-IjHo&t=129s)** With agentic workflows, we can plan and execute the workflows based on the goal, context, and feedback.

**[02:19](https://www.youtube.com/watch?v=sl3icG-IjHo&t=139s)** I see these terms being used very loosely and at times interchangeably, so I would like to make a key distinction between workflow agent and agentic workflow.

**[02:32](https://www.youtube.com/watch?v=sl3icG-IjHo&t=152s)** Workflow agent is a predefined workflow run by agent,

**[02:37](https://www.youtube.com/watch?v=sl3icG-IjHo&t=157s)** while agentic workflow is a workflow planned and run by an agent.

**[02:44](https://www.youtube.com/watch?v=sl3icG-IjHo&t=164s)** I know these terms are, like, quite confusing and in AI we are very bad at naming things, so if you are confused, don't worry. In case of workflow agent, just remember that workflow is in control and workflow is static.

**[02:58](https://www.youtube.com/watch?v=sl3icG-IjHo&t=178s)** In case of agentic workflow, agent is always in control and the workflow is dynamic.

**[03:07](https://www.youtube.com/watch?v=sl3icG-IjHo&t=187s)** It is also important to view these systems, uh, as agentic system, as Andrew Ng pointed out correctly. On agentic spectrum, agentic workflows have more agenticness than workflow agents, generally speaking.

**[03:25](https://www.youtube.com/watch?v=sl3icG-IjHo&t=205s)** So why all of this matter? Apart from control, reliability, predictability for enterprises, agentic workflows provide a way to automate the workflows at scale. And perhaps most important thing is

**[03:45](https://www.youtube.com/watch?v=sl3icG-IjHo&t=225s)** enterprises can use their existing enterprises, uh, microservices to build on top of it. And in some cases,

**[03:55](https://www.youtube.com/watch?v=sl3icG-IjHo&t=235s)** these enterprises have invested years, not, uh, if not decades.

**[04:02](https://www.youtube.com/watch?v=sl3icG-IjHo&t=242s)** So before diving deep, I would like to say that even though I'm speaking in terms of enterprise context here, the concepts are generally applicable.

**[04:11](https://www.youtube.com/watch?v=sl3icG-IjHo&t=251s)** So where do we begin? In last few years, the focus really has been on the ReAct-based agent. And in building agentic workflow, we need to move on from ReAct-based agent to proactive agents.

**[04:25](https://www.youtube.com/watch?v=sl3icG-IjHo&t=265s)** By the way, great philosophy for life as well.

**[04:30](https://www.youtube.com/watch?v=sl3icG-IjHo&t=270s)** So for building agentic workflows, you need tools, memory, and reflection. But more importantly, you will need a design pattern called planning by sub-goal divi-- sub-goal division,

**[04:46](https://www.youtube.com/watch?v=sl3icG-IjHo&t=286s)** sometimes also referred as a task decomposition. And it is just a fancy way of saying that take your goal and break it down into simpler steps.

**[04:57](https://www.youtube.com/watch?v=sl3icG-IjHo&t=297s)** Here are some specific agentic architecture and research papers that you will find useful, and each of that has, like, its own pro and cons. And LangChain has done fantastic job of, uh, creating a blog from this and, uh, also gi-given the code.

**[05:14](https://www.youtube.com/watch?v=sl3icG-IjHo&t=314s)** So I highly recommend checking it out. So how does it look in practice? So what-- In, uh, in FactSet what we have done is we are taking this LLMCompiler architecture and trying to adapt for our problems.

**[05:29](https://www.youtube.com/watch?v=sl3icG-IjHo&t=329s)** And you can see some components here, uh, that you also find that in your organization, uh, microservices, and you build tools around those microservices. And when a user question ask, it goes to blueprint generator, and I will get to that in a bit.

**[05:45](https://www.youtube.com/watch?v=sl3icG-IjHo&t=345s)** But consider it as a, like a high level plan.

**[05:49](https://www.youtube.com/watch?v=sl3icG-IjHo&t=349s)** What we call it is a blueprint that gets fed to planner. Planner is your low-level task planner. It gives the plan to the executor, and executor is supposed to execute it.

**[06:03](https://www.youtube.com/watch?v=sl3icG-IjHo&t=363s)** And joiner combines the outputs from different tasks.

**[06:09](https://www.youtube.com/watch?v=sl3icG-IjHo&t=369s)** Based on your replanning logic, either you do replanning again or you just, like, terminate and give the response back to the user.

**[06:18](https://www.youtube.com/watch?v=sl3icG-IjHo&t=378s)** Sometimes you also set some recursion limits so that your agent just, like, doesn't go into loop.

**[06:24](https://www.youtube.com/watch?v=sl3icG-IjHo&t=384s)** On LangGraph, we are using each of these component as a nodes. So blueprint generator, planner, executor, and joiner are all nodes on the LangGraph.

**[06:37](https://www.youtube.com/watch?v=sl3icG-IjHo&t=397s)** When building these, uh, tools in, in your enterprises a-around microservices, probably this is where you will spend most of your time.

**[06:47](https://www.youtube.com/watch?v=sl3icG-IjHo&t=407s)** And it's important to consider how this relation between tools and microservices goes. And here, the relationship is definitely not one-to-one or n-to-n, it's m-to-n. It's up to you how you want to design your tools according to your microservices so that your agent knows how to use this tool.

**[07:07](https://www.youtube.com/watch?v=sl3icG-IjHo&t=427s)** Perhaps this is, like, the most key point here that you need to make, really put yourself into agent's shoes so that agent really understand what tool to use, and it has that knowledge of your microservices.

**[07:22](https://www.youtube.com/watch?v=sl3icG-IjHo&t=442s)** Always follow standard. I know MCP is everyone's favorite, so build a MCP tool server for your tools. And for providing the tool details, just think from agent's point of view that you need to provide a tool purpose, description, and input/output contracts.

**[07:40](https://www.youtube.com/watch?v=sl3icG-IjHo&t=460s)** So tool purpose will help you what tools to be selected, tool detail description will tell you when these tools need to be invoked, and input/output contracts will tell you how to use this tool.

**[07:53](https://www.youtube.com/watch?v=sl3icG-IjHo&t=473s)** And lastly, add some validation checks which acts as a brake for your agent.

**[08:00](https://www.youtube.com/watch?v=sl3icG-IjHo&t=480s)** Now, I would like to a little bit zoom in into this blueprint, uh, because this is, like, one of the key architecture change that we made. A blueprint is just a series of steps for workflow as per tool capabilities in natural language.

**[08:15](https://www.youtube.com/watch?v=sl3icG-IjHo&t=495s)** And it gets fed to planner, but why we are doing it? So what we realized was,

**[08:23](https://www.youtube.com/watch?v=sl3icG-IjHo&t=503s)** planner really gets cognitively, uh, loaded, uh, when you try to just put too much onto it. So introducing a blueprint, which is just a natural language of breaking down of a task, is very helpful.

**[08:38](https://www.youtube.com/watch?v=sl3icG-IjHo&t=518s)** But we also notice that it brings a lot of other benefits as well. For example, it achieves the finer control over task planning. It limits the in-context tool for the planner.

**[08:50](https://www.youtube.com/watch?v=sl3icG-IjHo&t=530s)** So when blueprint, you can select what tools to be... need to be given to the planner, and sometimes this, uh, planners has lot of tool description, and you run all sort of problems as context window limit and planner gain, uh, getting very much overloaded.

**[09:09](https://www.youtube.com/watch?v=sl3icG-IjHo&t=549s)** So using blueprint, you can limit what tools really goes to the, uh, planner, and thus, uh, it really helps in, in the planning.

**[09:21](https://www.youtube.com/watch?v=sl3icG-IjHo&t=561s)** It also helps interpreting the agentic behavior. And lastly, when you need to collaborate with non-technical, uh, people, it's, like, really helpful because natural language is less intimidating.

**[09:34](https://www.youtube.com/watch?v=sl3icG-IjHo&t=574s)** Let's see a concrete example. So in financial research, preparing for an, uh, company's earnings call is a common workflow. So this is a very, very simplified version of a workflow of preparing for a company's earnings call.

**[09:50](https://www.youtube.com/watch?v=sl3icG-IjHo&t=590s)** And for example, we are showing you preparing for NVIDIA's earnings call.

**[09:55](https://www.youtube.com/watch?v=sl3icG-IjHo&t=595s)** Now, you can see in the blueprint, there is a tool and there is task, and in the plan, there is tool and the function call.

**[10:03](https://www.youtube.com/watch?v=sl3icG-IjHo&t=603s)** So how does it look in, in the blueprint is you have two tools, and then your first step is summarizing the NVIDIA's previous earnings call. And the next step is retrieval, gathering some of the financial data from, uh, for NVIDIA.

**[10:17](https://www.youtube.com/watch?v=sl3icG-IjHo&t=617s)** And then your reasoning, suggesting some questions for the earnings call. And finally, reporting, uh, generate a comprehensive report from the all the information.

**[10:26](https://www.youtube.com/watch?v=sl3icG-IjHo&t=626s)** And there are corresponding function calls, and as you can see, context is being fed from a task.

**[10:34](https://www.youtube.com/watch?v=sl3icG-IjHo&t=634s)** A, a concrete, uh, example of the response is before you implement agentic workflow, the response is very much vanilla. But after this, it can easily capture your workflow and give a very structured response.

**[10:49](https://www.youtube.com/watch?v=sl3icG-IjHo&t=649s)** So whatever we talked about, none of this would really work without writing a proper evals. So always make sure to invest and build and maintain your eval framework. You should have at least component and end-to-end evals.

**[11:04](https://www.youtube.com/watch?v=sl3icG-IjHo&t=664s)** You should really use the correct techniques like code-based, LLM-as-a-judge, human-in-the-loop. And more importantly, write evals for metrics that you really care for.

**[11:15](https://www.youtube.com/watch?v=sl3icG-IjHo&t=675s)** Aspect-based eval is something like we should really, uh, think about. And for example, for blueprint, uh, you can check an aspect like how many, uh, blueprint, whether it resembles a golden blueprint or not, and you can use LLM-as-a-judge.

**[11:31](https://www.youtube.com/watch?v=sl3icG-IjHo&t=691s)** If you want to see whether tools are selected correct or not, you should leverage code-based evals.

**[11:37](https://www.youtube.com/watch?v=sl3icG-IjHo&t=697s)** If you want to check whether plan is in line with the blueprint or not, LLM-as-a-judge probably the right technique. And for some cases, leveraging human-in-the-loop is good because report formatting, uh, that's the best approach to deal with report formatting.

**[11:55](https://www.youtube.com/watch?v=sl3icG-IjHo&t=715s)** So when not to use agentic workflows. So in some cases, definitely agentic workflow doesn't make sense. In case of fixed and repeated task, just probably go for ETL pipelines.

**[12:06](https://www.youtube.com/watch?v=sl3icG-IjHo&t=726s)** If your workflow cannot be really captured, uh, you cannot really capture use case in workflows, agentic workflows are probably not worth. And if deterministic outcome is paramount in cases of strict compliance and a safety-critical context, uh, you should probably n- should not go with agentic workflow.

**[12:24](https://www.youtube.com/watch?v=sl3icG-IjHo&t=744s)** And in case of la- low latency and cost-constrained environment also, uh, you should probably try to avoid agentic workflow.

**[12:32](https://www.youtube.com/watch?v=sl3icG-IjHo&t=752s)** So wrapping up, some learnings. Um, start with simple blueprints. Work wir- work, uh, work your way up, uh, building a complex RAG system for the blueprints. Use blueprint to reduce the in-context, uh, tools and provide the high level plan to the planner.

**[12:52](https://www.youtube.com/watch?v=sl3icG-IjHo&t=772s)** Design tools from agent point of view. Um, always aim for the tool usage simplicity. Implement safety guardrails and evals observability and all the good software engineering, uh, that should, uh, help you a lot.

**[13:11](https://www.youtube.com/watch?v=sl3icG-IjHo&t=791s)** And from the whole, uh, presentation, the key takeaways are agentic workflow is planned and run by agent. Agentic workflows bring the reliability

**[13:21](https://www.youtube.com/watch?v=sl3icG-IjHo&t=801s)** at scale, and planning by sub-goal division is a key design pattern. Plan-and-execute is a key agentic architecture.

**[13:30](https://www.youtube.com/watch?v=sl3icG-IjHo&t=810s)** And build your tools to complement your microservices. Always try to leverage your microservices in the tools, and modify your architecture to solve the problems. Don't really shy away from changing, taking research paper and experimenting on it.

**[13:49](https://www.youtube.com/watch?v=sl3icG-IjHo&t=829s)** And finally, treat your evals like first-class citizen.

**[13:54](https://www.youtube.com/watch?v=sl3icG-IjHo&t=834s)** And with that, thank you very much for your time. [audience applauding]

**[14:02](https://www.youtube.com/watch?v=sl3icG-IjHo&t=842s)** All right. Uh, thank you. Any questions? We have a little bit of time to spare.

**[14:09](https://www.youtube.com/watch?v=sl3icG-IjHo&t=849s)** I have a question.

**[14:09](https://www.youtube.com/watch?v=sl3icG-IjHo&t=849s)** Sure.

**[14:10](https://www.youtube.com/watch?v=sl3icG-IjHo&t=850s)** Um, do you, um, have, uh, in top of your mind any like, uh, GitHub project or reference that we can follow?

**[14:19](https://www.youtube.com/watch?v=sl3icG-IjHo&t=859s)** Sure, sure. So if you just go back here, um, I kind of, uh, shared some of the

**[14:28](https://www.youtube.com/watch?v=sl3icG-IjHo&t=868s)** links, um, for the LangChain. It ha- it should have all the code for this research paper, and that's probably the most, you know, best place to start with this plan-and-execute kind of agents.

**[14:42](https://www.youtube.com/watch?v=sl3icG-IjHo&t=882s)** Thank you.

**[14:43](https://www.youtube.com/watch?v=sl3icG-IjHo&t=883s)** Yeah.

**[14:46](https://www.youtube.com/watch?v=sl3icG-IjHo&t=886s)** Any other questions? Uh, all right. Um-

**[14:52](https://www.youtube.com/watch?v=sl3icG-IjHo&t=892s)** Yeah.

**[14:52](https://www.youtube.com/watch?v=sl3icG-IjHo&t=892s)** I guess one question I would have for you-

**[14:53](https://www.youtube.com/watch?v=sl3icG-IjHo&t=893s)** Sure

**[14:54](https://www.youtube.com/watch?v=sl3icG-IjHo&t=894s)** ... is the... When you talk about MCP and other forms of orchestration, what do you foresee being the, the primary method of orchestration going forward? Is it gonna be LangGraph or some other...

**[15:07](https://www.youtube.com/watch?v=sl3icG-IjHo&t=907s)** Yeah, I think the answer is probably, like, everything. MCP, you use it so that you provide a standard across the org, and MCP will really help for organization to, you know, build once, use it everywhere.

**[15:21](https://www.youtube.com/watch?v=sl3icG-IjHo&t=921s)** Uh, you can have... Oftentimes in organizations we see that, uh, people just like trying to just use this functionality in different AI apps. But if you can build an MCP around it, you can keep using it.

**[15:33](https://www.youtube.com/watch?v=sl3icG-IjHo&t=933s)** And obviously for orchestration, LangGraph is great, and whatever the other tools that you find to solve your problem, that will be also. Um, so the answer is probably there will be like multiple things that is useful.

**[15:45](https://www.youtube.com/watch?v=sl3icG-IjHo&t=945s)** It depends on your use case, what is the, uh, most optimal framework that you want to use.

**[15:50](https://www.youtube.com/watch?v=sl3icG-IjHo&t=950s)** Amazing. Thank you so much, Yogi. [outro music]
