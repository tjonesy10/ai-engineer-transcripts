---
title: "Your agent architecture has a half-life of 6 months — Dan Farrelly, CTO, Inngest"
video_id: "X1kp-ABIIxQ"
url: "https://www.youtube.com/watch?v=X1kp-ABIIxQ"
upload_date: "2026-07-20"
date_precision: "exact"
duration: "19:20"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2916
---

# Your agent architecture has a half-life of 6 months — Dan Farrelly, CTO, Inngest

[Watch on YouTube](https://www.youtube.com/watch?v=X1kp-ABIIxQ) · uploaded 2026-07-20 · 19:20 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/X1kp-ABIIxQ-your-agent-architecture-has-half-life-6))

## Transcript

**[00:00](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=0s)** [upbeat music] Going good? Oh, all right. There we go.

**[00:16](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=16s)** All right. Hello, everyone. All right, just checking voice. All right, good. All right, well, uh, my name's Dan, and I'm here to talk to you about how your agent architecture has a half-life of six months.

**[00:33](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=33s)** But first, who am I? I'm Dan. I'm the CTO and co-founder at Inngest. And why should you listen to me? Well, first, I lead an amazing team over at Inngest.

**[00:45](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=45s)** We, we build a system that reliably executes anything from, uh, agents to workflows to context pipelines, whatever you want.

**[00:56](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=56s)** I'm deep building AI infra every day, and on top of that, I'm also building agents. I'm not just pontificating up here in theory about how you should build them.

**[01:07](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=67s)** So speaking of building agents, if you've been building agents for more than six months, you've likely rewritten something, maybe more than once. A new model, a new framework or framework version, a new tool calling standard, a new pattern.

**[01:25](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=85s)** Suddenly, your architecture doesn't fit. It's not a complaint. It's just the reality, right? Things move faster than ever. You can see if you've been to any of the, the sessions or keynotes.

**[01:39](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=99s)** So I want you to think about what you shipped six months ago and how much of it still runs the way that you originally wrote it. Some parts of your code likely survived, but did they survive by accident, or did you design it that way?

**[01:59](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=119s)** Did they survive by design? How did you actually architect your agent? Did you architect it at all? It's okay. Uh, did you use a framework? Did you custom roll something?

**[02:14](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=134s)** Was the architecture an intentional design that you really thought through or just kind of evolved into what you have now? These are all various ways of where people are these days.

**[02:26](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=146s)** So a lot of folks have talked about harness architecture, building harnesses. But mostly, I think a lot of people draw diagrams, and they talk about specific components, draw just nice lines.

**[02:40](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=160s)** It looks very similar, uh, like, you know, kind of simple. But I wanna talk about the conceptual layers when you're building a system like this. This is maybe the mental model, not specific components.

**[02:54](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=174s)** So in my opinion, there are three discrete layers. First, the execution layer. I think of this as the brain. It's where flow, state, durability, retries happen.

**[03:09](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=189s)** Then there's the context layer. This is the knowledge. Right? This is models, prompts, tools, memory. This is the layer that changes the most.

**[03:22](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=202s)** And then there's compute. There are, um-- This is the hands, right? This is sandboxes, runtimes, browsers that you're automating.

**[03:32](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=212s)** And I think these layers are important to consider for the following reason. It's your half-life. And what is half-life, right? It's a scientific term, and it's a scientific term for the time that it takes for your-- for something to decay by half.

**[03:51](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=231s)** And I think that your architecture has a half-life also.

**[03:55](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=235s)** So prompts last weeks, if you're lucky, maybe, maybe a single week. Uh, the models that you use, months, again, if you're lucky.

**[04:04](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=244s)** Uh, but I think that execution can last years if you do it right. So the problem is that I think that most teams couple everything together. And what happens then is that one layer's half-life kinda leaks and drags the other components down.

**[04:21](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=261s)** You're building-- It's technical debt by another name.

**[04:26](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=266s)** So my thesis is think in layers. Decouple them.

**[04:33](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=273s)** So let's talk about what I mean. Teams run into a lot of issues with the approaches that they choose.

**[04:40](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=280s)** You might choose a framework. It might feel super magical to get going. You might grab a pre-built harness from one of the frontier labs or wherever, and-- or you might custom roll the entire system yourself, and it might take months or weeks or whatever.

**[04:55](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=295s)** But I think in a lot of these situations, the abstractions either are not there at all, or they're too high level, or the layers merge. You know, like orchestration is buried deep inside the chain or inside the framework, and you don't know what the heck's happening.

**[05:11](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=311s)** Uh, state might be kept in a sandbox. Uh, retries get tangled with prompts, the prompt logic. And what's hard is you can't re-- you can't, like, swap any of these things out without rewriting almost everything.

**[05:26](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=326s)** So I think you need to embrace the change, know that things are going to change, know that things are moving fast. But I think also with that is I wanna focus on a layer that I think is the stable layer here, where you can invest and think about, get your abstractions right, so you don't need to rewrite

**[05:45](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=345s)** a large component every six months. So I'm talking about the execution layer. I don't think enough people talk about this, and I define it as, uh, the execution layer as being the system responsible for running your code reliably.

**[06:02](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=362s)** Managing how, when, or whether each piece of work completes. And that's independent of the infrastructure that it's on.

**[06:11](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=371s)** So what does this look like in an agent architecture?

**[06:15](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=375s)** So the execution layer manages the full life cycle. You know, plan, call a model, run code, invoke a sub-agent, loop, retry, coordinate. You can swap the model, swap the context, swap the sandbox, and the execution layer should be able to remain the same.

**[06:35](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=395s)** It's just the, the fundamentals. And that's how you, I think, decouple and you build the system that it can e-evolve for change. So let's talk about what the execution layer has to do.

**[06:47](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=407s)** First, resumability. Your execution layer must enable your system to pick up after failures without restarting from the beginning. You know, agents are handling longer running tasks than ever before, so they must be able to resume when an LLM call fails, a tool call fails, everything flakes out.

**[07:09](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=429s)** We all know. So if you have a failed request step thirty-eight,

**[07:16](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=436s)** you should be able to retry and wait, continue onwards instead of having to go from the beginning and you're gonna lose tokens, costs, time, work that your agent might have completed.

**[07:28](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=448s)** So for this, this to work, a three-hour run cannot hold state in memory or in disk. The state must live outside of the worker. So this means that the state must be durable and external.

**[07:43](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=463s)** So without it, you might cobble together maybe some manual checkpointing. You might come up with a system that has, like, a log-based approach where you're gonna be, like, hydrating the state back if you have to pick up where you left off.

**[07:57](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=477s)** But I think a lot of those abstractions start leaking into the other layers of your harness, right? It gets harder to change.

**[08:04](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=484s)** So next, a key aspect of the execution layer is that it must enable you to convinal-- combine a lot of invocation patterns. You're gonna need crons. You're gonna need to trigger things with events.

**[08:17](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=497s)** You're gonna need APIs, human-in-the-loop. Sub-agents or dy- or dynamic workflows also must be possible. And you're gonna need to be able to invoke these things synchronously, asynchronously, delaying invocation.

**[08:33](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=513s)** And I think the key here is that flexible execution and orchestration primitives will enable you to build the pattern or the system, the architecture that you actually need. So if not, I think, again, your harness logic starts absorbing other concepts like queues, workers, polling, back-off, scheduling, and now you end up kind of a mess,

**[08:59](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=539s)** bad abstractions. So lastly, execution needs to provide observability across your entire session, not just the LLM calls and the tool calls, but database errors, permissions issues, um, triggers, performance.

**[09:19](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=559s)** So the full session trace across your entire run is essential. So if you can't see the entirety of a trace from the trigger through the whole stack, it's really hard to debug it, let alone improve your agent and keep evolving it.

**[09:37](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=577s)** So what about sandboxes? Sandboxes are s-so hot. So agents need sandboxes. We've kind of, like, settled upon that at this point in time. They need to execute code. They need to browse.

**[09:51](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=591s)** They need to manipulate files. They might work on disk. But a sandbox is ephemeral and stateless by design. So using it for durability with snapshots or something in state, I think is an anti-pattern.

**[10:05](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=605s)** I think it's a, a difficult thing where the state gets lost, and you're kind of trying to peel-- pull the pieces back together.

**[10:13](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=613s)** So I think when you have the execution layer separate, the execution layer is what gives the sandbox its context, its sequence, its durability. So I think of the sandbox as the hands and execution as the brain.

**[10:29](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=629s)** So, so what's next? Right? What are the next six months of architectures that you're gonna need to handle?

**[10:38](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=638s)** So if you're paying attention, you're joining a lot of these sessions, you'll see what architectures are emerging and what each approach brings new engineering requirements. You know, you have background agents,

**[10:52](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=652s)** dynamic workflows, autonomous loops, agent factories, whatever you wanna call it, all these emerging trends that we're seeing the last couple days, they're all long-running. They're asynchronous. They're delegated.

**[11:09](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=669s)** That means that you need to be able to observe them all, uh, down to the core. Right? They need to be inspectable by human and by an agent. So the patterns, as you see, they-- as these things emerge, they must be mixed and combined together.

**[11:26](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=686s)** So what does this all have in common? I think that execution is fundamental to building any of these systems. So let's just take one example here, background agents, right?

**[11:38](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=698s)** They're not request response. There's no person just waiting there for, for the, the, the chatbot to respond. So it ca-- might run for minutes or hours. It's going to have maybe hundreds of calls, uh, tool...

**[11:50](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=710s)** You know, maybe two hundred tool calls. You're gonna probably guarantee to have at least one failure in that. So you can't even debug your background agent that's running asynchronously without the right infrastructure, without the observability, without everything that's going on in that process or multiple processes.

**[12:12](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=732s)** And another example that we have is, is loop architectures, right? And I think we're talking about /loop commands and whatnot and coding agents, but I think where we're taking this is how are you building, um, actual systems in your products that employ these, these, these approaches?

**[12:30](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=750s)** So, like, what is a loop? Right? A loop is a system that basically just runs continuously or on a schedule, and it's assessing the state of the system against the, the goals that you set or the criteria that you set, and determines what to do next.

**[12:45](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=765s)** So you're gonna need crons, sub-agent, delegation. History needs to be inspectable, and of course, it needs to be reliable because you don't know when things are running or how the system is continuous to-- continuing to evolve.

**[13:00](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=780s)** So the frameworks of three months ago were not designed to handle this, right? Like, you're going to need to design these systems yourself, so I think you're gonna need a proper execution layer.

**[13:12](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=792s)** So let's look at just some examples of code. It's small on here, but in general, let's just look at how you might put it together.

**[13:20](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=800s)** In your loop, you're gonna need some sort of cron. Maybe that cron here is some sort of health check system, runs every thirty minutes, pulls down some key high-level system metrics, and it looks...

**[13:32](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=812s)** You pass to an LLM, you say, "Is this healthy? Is this looking okay? Should we do more?" And is it, is healthy or not? What should we do? And if it isn't healthy, maybe you just invoke a, a triage agent that goes and looks at that individual service and goes and digs more.

**[13:47](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=827s)** This is pretty simple looking, right? Now you have this triage agent itself. You've just triggered it. This should maybe pull some more context, pull some detailed metrics. It's just context.

**[14:00](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=840s)** And then you're passing to the LLM to start that investigation. Putting it in a loop, you're calling some tools, trying to get to the root cause. This may run for a minute.

**[14:09](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=849s)** This ra-- may run for multiple minutes. It needs to spin up a sandbox, uh, maybe clone code, maybe analyze commits. It's gonna be doing a lot of work here, and you don't know when this is gonna run.

**[14:20](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=860s)** It might run, it might not. How do you know? How do you observe that system later?

**[14:24](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=864s)** And then to complete the loop, there-- you may have a reviewer function, right? Like, are we-- Is the system actually performing as expected, right? Like, it's gonna run every week and look at the history of what just happened and evaluate how the triage system is working.

**[14:43](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=883s)** Do we need to adjust the prompts? Do we need to do better metrics? Does this have the data that it needs? Is it doing anything at all? Is it overreacting?

**[14:51](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=891s)** So it needs to be execution aware, and I think it needs to be execution aware or orchestration aware because it needs to be able to pull the logs of the system and understand, all right, what was executed?

**[15:00](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=900s)** What did this agent choose to execute? What sub-agents did it fan out? What, uh, workflows did it call upon? And then it needs to be able to analyze that and understand what happened and come back to you, either make the change itself or tell you, "This is where we performed or underperformed.

**[15:18](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=918s)** This is what we can do, how we can improve the system overall." So this completes this improving loop. It's three functions. It's pretty simple by design, and it's flexible to iterate on.

**[15:29](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=929s)** I know things get always a lot more complex in production, but I think about-- when, when I think you think about the layers this way, it makes things a little bit, little bit easier to think about building such a complex system that feels like it's, you know, something that you might not be able to reach right yet.

**[15:45](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=945s)** So in the spirit of the reviewing functions, what do you think about measuring your agent, how your agent is performing? You know, I think what's interesting is this execution layer sits between what your user's input is and what's happening throughout the system.

**[16:02](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=962s)** So user feedback, actions, um, and the results of the sessions all flow through this execution layer. And I think this makes it, uh, an ideal place because it becomes the hub for observability, and it allows you to be able to score and understand what your agent is doing.

**[16:22](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=982s)** So to iterate on your application, you kinda need all this data connected, and it needs to be aware of how your code is actually executing, right? So I think the, the linking of this is, is extremely important.

**[16:33](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=993s)** So this is what we built Inngest for. We're Durable execution for AI agents. We're the execution layer.

**[16:42](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=1002s)** You can plug in any context layer, bring a model, framework, tool, any compute layer, bring whatever sandbox you want, bring whatever browser you want, get durable steps, small primitives, right?

**[16:55](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=1015s)** Uh, event triggers, scheduling, agent-to-agent coordination, full session traces, no infra to manage.

**[17:06](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=1026s)** And I think, like I just mentioned with scores, we also think that, that, that the middle of the execution layer when your agent is running is a key place to instrument and score your agents.

**[17:18](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=1038s)** When you have access to the data that you need that's all flowing through there, or you've just executed something, it's a perfect place to run something after and defer some scoring for, uh, with the whole trace information, maybe the inputs and the outputs.

**[17:33](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=1053s)** So again, that's just execution, orchestration, delayed tasks, defers. Um, and since there's also data flowing through, you can also wait for additional events and attach them to the sessions that you're building and un-un-understand did this u- did this actually works, right?

**[17:53](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=1073s)** If you're, if you're running this triage, um, was this triage successful? Did it result in an action by the engineering team? Then that means it probably was a positive result.

**[18:02](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=1082s)** Instead of a thumbs up, thumbs down, it's like, did we open the PR, right? If it's a research agent, was this research saved? Was it a good report? That is these, these things that are events that you should be able to attach, and when you have a system that can connect all these pieces, I think it's really

**[18:18](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=1098s)** makes doing a lot of those things, um, like creating outcome-based scores a lot easier.

**[18:25](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=1105s)** So to wrap up, build your harness. I want you to understand the layers of the architecture. We have to embrace the fast pace, pace of change. And I think if you can get your execution layer right and think about the right primitives, everything else can quickly evolve around it.

**[18:44](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=1124s)** And the next six months, the next three months will all be a lot easier for you, especially as everything continues to change. You all are here. So thanks for listening.

**[18:54](https://www.youtube.com/watch?v=X1kp-ABIIxQ&t=1134s)** I'm Dan. Um, come and find me at the Inngest booth. We're right on the other side of this wall. We're very bright and orange. So thanks everyone. Appreciate it. [upbeat music]
