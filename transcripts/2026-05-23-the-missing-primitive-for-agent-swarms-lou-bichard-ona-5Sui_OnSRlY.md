---
title: "The Missing Primitive for Agent Swarms — Lou Bichard, Ona"
video_id: "5Sui_OnSRlY"
url: "https://www.youtube.com/watch?v=5Sui_OnSRlY"
upload_date: "2026-05-23"
date_precision: "exact"
duration: "18:37"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3957
---

# The Missing Primitive for Agent Swarms — Lou Bichard, Ona

[Watch on YouTube](https://www.youtube.com/watch?v=5Sui_OnSRlY) · uploaded 2026-05-23 · 18:37 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/5Sui_OnSRlY-missing-primitive-agent-swarms))

## Transcript

**[00:00](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=0s)** [upbeat music] Cool. All right.

**[00:15](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=15s)** Hello, everyone. We're getting to the back end of the conference. I don't know if that's a good thing or not for you, uh, to start the weekend or maybe sad that the conference is over.

**[00:21](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=21s)** So gonna be talking about the, the missing primitive for agent swarms. So talking a bit about subagents and swarms within the context of, of coding agents and the infrastructure underneath them.

**[00:32](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=32s)** So just a quick introduction. So my name is Lou. I'm the field CTO at a company called Ona. Uh, previous life, I was principal engineer and sort of platform engineer, joined Ona doing product management, and now, um, I work a little bit more with our sort of customers on the field side.

**[00:48](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=48s)** So in my world at least, everyone is trying to build a form of a software factory. Uh, I've seen a few different talks at this conference of similar sort of ideas, trying to take coding agents and then apply them across the software development life cycle.

**[01:00](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=60s)** Uh, I'm, I'm wondering actually if this statement is entirely correct, 'cause I've definitely chatted to a lot of people, uh, over the course of this week that are not yet at this point of thinking about this.

**[01:08](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=68s)** Uh, but it's been very much, uh, occupying my head space for the last few months as well. So I added a definition in this slide as well, just to quickly define what I believe to be as a software factory, which is sort of the commitment to incrementally moving the human out of the loop, uh, within the SDLC,

**[01:23](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=83s)** uh, such that the human is not proactively, uh, interacting with a computer. I say that because I've seen a few talks and some people talking about software factory with these, like, parallel agents, like one individual IC running lots of coding agents at the same time.

**[01:35](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=95s)** It's not my personal definition. My personal definition is that you're slowly bringing the human out of it, and then work is flowing from sort of development into production, theoretically in an automated fashion.

**[01:45](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=105s)** But we're extremely early in terms of, uh, where we're at with software factories.

**[01:50](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=110s)** So obviously, there's a bunch of funky little visualizations that I've been showing, and a lot of these are actually taken from this website, backgroundagents.com, that I created, um, which seem to resonate quite a lot.

**[02:01](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=121s)** Um, so please do have a look at it. It encapsulates some of these ideas as well. But we have, like, different patterns really for running these agents at scale, uh, coding agents at scale.

**[02:10](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=130s)** So one of them really is sort of this swarm pattern, which, for my definition, is starting off with an, an individual intent, firing that out to a number of different agen-agents, and then funneling that back in, let's say, to an individual PR or task.

**[02:22](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=142s)** And that's almost like your typical kind of subagent process that we've, we've seen quite a few times. Uh, fleets is something... You, you can't see this very well in the room, unfortunately.

**[02:31](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=151s)** But on the top right, the sort of fleets is where you're fanning out agents across, let's say, a number of different repositories inside of an organization, uh, which is a capability we've had in Ona for quite some time now, and, uh, you see it a little bit popping up here or there, but not so much, but I

**[02:45](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=165s)** think it will be something that organizations will, will start to take advantage of, uh, a lot more in the future. And then at the bottom, you've kind of got events.

**[02:53](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=173s)** So if you think about how do we take the human out of the loop and build this sort of software factory, you need to know how and when are you going to trigger those agents?

**[03:00](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=180s)** When do they come online? And a lot of this already exists with existing sort of webhook infrastructure and things like that. PR is raised. Linear ticku-ticket is created, et cetera.

**[03:11](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=191s)** One thing that's been useful for us over the last couple of months is a lot of these large companies have also come forward and shared some of their implementations of this infrastructure.

**[03:19](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=199s)** So, uh, I'll, I'll mention a few notable ones. Uh, but Stripe has one. The, the- they're what they call Minions, which is built on top of their existing infrastructure where they've then plugged in these coding agents, and they're able to then drive thousands of pull requests inside of, inside of Stripe.

**[03:34](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=214s)** Another very noteworthy one, and Ramp has been so loud on social media these last couple of weeks, it's been quite insane. Uh, but they also built one that they internally call Inspect, which again is their sort of infrastructure for, for running these background agents.

**[03:49](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=229s)** And it's something that we've been doing now for quite some time. Um, so Ona as a platform has been infrastructure for development environments, uh, for about six years. But over the last year or two, obviously integrating further with the agent side of that as well.

**[04:02](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=242s)** What Ona effectively does is allow you to spin up a n- any number of different development environments, but one of the additional features that we have that I mentioned is this fleet feature.

**[04:10](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=250s)** So you can automate on schedules or triggers agents that spin up, uh, to resolve, uh, issues across a number of different repositories. Like, use cases for this is things like CVE remediation or bumping test coverage or enforcing something at scale.

**[04:25](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=265s)** As it stands today with current LLMs, that seems to be often tasks that are somehow simple, but the hard part is that you're doing this across a number of different teams, thousands of teams or thousands of repositories.

**[04:38](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=278s)** Which is the, what, what basically I'm showing you here. So it, it works kind of like a workflow kind of creation. You're adding prompts, scripts, and things like that, and then using that to, to drive this change across your organization.

**[04:49](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=289s)** I did want to give a notable shout-out also to the Harness Engineering blog that OpenAI and Ryan created, because this encapsulates much of this mindset of trying to then take and encode as much of your process into your repository, into your context files, your AGENTS.md, in order to build effectively that software factory.

**[05:07](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=307s)** Over the last couple of days, I had a few questions with people talking about harness engineering and what is it. Uh, for me, it's really another extension on context engineering whereby everything in your repository, from skills to AGENTS.md to unit tests, everything that you could possibly use to give feedback to your agent, uh, is for me harness

**[05:23](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=323s)** engineering. So I include this little visualization in the top corner 'cause as well for me, harness engineering is very much about doing things, letting the agent run through, figuring out where the agents gets lost, and then encoding that knowledge back into, uh, your repository or context, again, to try and get the agent flowing through the software factory

**[05:40](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=340s)** as much as it can. So if we take a step back and then think about from an infrastructure level what you need effectively to build this form of sort of software factory, the first piece of that puzzle is a runtime, or you need somewhere for the agent to run.

**[05:53](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=353s)** And I believe this mostly is, is pretty much a solved problem now. You then need a way to orchestrate these, so you need to run them at scale. So you need to, a way to run these agents, you know, scale up, scale down horizontally.

**[06:04](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=364s)** You need some way to trigger them, but for me, one of the biggest difficulties if you try and build this today is effectively agent coordination. So how do you get the agents to sort of interact with each other, pick up tasks from each other?

**[06:15](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=375s)** How do they collaborate? For runtimes, lots of, you know, different approaches here, but you can run agents as separate threads. You can isolate them more in worktrees. You can then go one step of abstraction further and put them in containers and VMs or microVMs, or what Ona does, basically, we really call these dev environments.

**[06:34](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=394s)** So, like, the sandbox conversation has made this very blurry, uh, but we at least believe that for running sort of proper development tasks, it has to be inside of a virtual machine.

**[06:43](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=403s)** The reason for that is, uh, for the isolation from a security standpoint, a container is not a bulletproof, um, isolation boundary. So if you have an agent running in there and you want to secure it, you're-- there's challenges for a container.

**[06:56](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=416s)** They're also bursty. If you run them on Kubernetes or in pods, you have noisy neighbor problems, you're gonna have compute contention across different containers. Uh, and only with having sort of the full isolation of a VM

**[07:09](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=429s)** will you be able to effectively do this properly. Let me run back through my presentation, sorry.

**[07:17](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=437s)** Cool. So let me actually just quickly... It's a good point, actually, at this point. I will show you a quick demo of how this actually looks inside of the Ona interface, because a lot of this is a little bit theoretical.

**[07:25](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=445s)** Um, I did a quick recording of this yesterday in my hotel room, just in case the Wi-Fi was terrible in here. But, um, let me just run you through this.

**[07:32](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=452s)** So in here, you see the Ona interface. On the left-hand side, you have all the different tasks that I have running. So I, I kicked off two different tasks here.

**[07:40](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=460s)** The first one I, I asked Ona to implement me Symphony. So Symphony has, uh, a spec in the repository that talks about how to implement Symphony. It's a very detailed spec, so I wanted to use it as an example.

**[07:52](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=472s)** I gave one of the agent and asked it to spin this up using process-based agents, uh, so subagents running within the environment itself. So take the VM, run the agent inside, and that agent will spin up subagents within that VM.

**[08:03](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=483s)** The other one I asked it to is effectively to run me a fleet with a number of different VMs. So the agent is actually then empowered to create other VMs inside of the platform, and it can spin up technically infinite of these.

**[08:14](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=494s)** So wherever you're running this, you're only really inhibited by as much as you're willing to pay and as much as your cloud provider can scale to. So if I run this through, what we see, and I might have to skip through here a little bit, is we see...

**[08:28](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=508s)** I jumped too fast. [laughs] Um, this bottom agent, the VM one, then it will spawn these three different subagents. So it spins up the different VMs, which we see coming in on the left-hand side.

**[08:40](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=520s)** The, the parent is the, the controlling agent, and the subagents obviously then are given small bits of context, individual tasks to complete, and then will do message passing back to that parent agent to control and govern the overall task itself.

**[08:54](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=534s)** One challenge for sure we have is the, how do we build the UX for this? Like, as you build more and more complicated tasks, how do you think about sort of managing and controlling these subagents, and how do you think about the UX on top of them?

**[09:05](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=545s)** So as this progresses, you'll see also on the left-hand side, eventually you start to see, um, as the agents come online, they start their environments, and they start to work through tasks.

**[09:14](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=554s)** Both of these have, for some reason, seven sort of sub items that they're working through, so you can see those. When that gets to the end, it's then obviously going to terminate those VMs.

**[09:21](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=561s)** That's all going to collapse down, and your task is, is complete.

**[09:26](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=566s)** The second form of UX for this that we have with the, the subagents is this one here with the process level, uh, which I'll pause so that it's not jumping around.

**[09:34](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=574s)** Um, when you launch a process-level subagent, it happens all within the single agent window. So you actually see at the bottom here a, a stack of a number of different subagents that are starting.

**[09:44](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=584s)** And then when you click on those, you can then open up a new chat window, which is almost your new context, and use that. So you've got this, like, two different forms of this, one entirely isolated VMs to scale out these swarms, and another one at the sort of process level where you can run it within the

**[09:59](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=599s)** individual VM itself. So lots of stuff going on there, but I wanted to show you conceptually, people say, "What does this swarm look like in, in, in reality? How does this actually look?"

**[10:09](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=609s)** And this is how it looks within, within Ona.

**[10:16](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=616s)** So give me one second to fly back through.

**[10:20](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=620s)** So coming back to the software factory idea. So how do I know, uh, about some of the challenges about software factories? And that is because I've also tried to build one.

**[10:27](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=627s)** Um, obviously, I implement many of these ideas in, in our own projects, but I also, similarly to what OpenAI did building out their sort of Symphony project and their harness engineering blog, is, okay, what-- can we build a project without touching any lines of code, and can we automate as much of this process as possible such that

**[10:43](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=643s)** the agent can actually then develop everything as autonomously and self-driven as possible? And it turns out, yes, the technology is there today, but there are some different challenges that you have.

**[10:53](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=653s)** What's missing? One thing that we-- you find out is that the SDLC is not this. It, you know, this is the conceptual SDLC that we present and talk about with each other, the very coarse-grained five steps of the SDLC.

**[11:07](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=667s)** Agents don't respect this, and they don't understand... I mean, these boxes contain a ton of complexity. So if we take something like plan or a plan stage, actually within that, our SDLC has a ton of different sort of micro-steps almost to it.

**[11:19](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=679s)** And if we're wanting them to train agents to then step through the SDLC, we need to find ways to actually break down the SDLC into these, some of these micro-steps.

**[11:27](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=687s)** And that happens all the way through the SDLC. So if you want to build some form of software factory, we then now need to start figuring out how to solve these sort of micro-steps.

**[11:35](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=695s)** How do we get agents to sufficiently follow those steps and do them in sort of deterministic ways as well?

**[11:43](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=703s)** And the hard part of this is context. Probably not a, you know, huge innovation to everyone in this room. Context windows are some of the hardest parts about working with LLMs because, as the last speaker said here as well, context rot.

**[11:55](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=715s)** Context, you know, once the context window becomes consumed, the, the agent starts to lose track of where it's going and things like that. It gets less effective. They also skip steps typically.

**[12:05](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=725s)** Um, you know, they want to please us. They're quite sycophantic, so they will might, you know, ask them to write some tests, and then they're going to skip some tests, um, in order to complete the task.

**[12:16](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=736s)** So a lot of the tools that we have today as well for coordinating these agents as you start to spin them up, once you've got this infrastructure, you have the runtimes, you have the orchestration.

**[12:24](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=744s)** The missing piece then you also need is coordination. So if you use something like GitHub, GitHub is not a coordination layer for agents. It gets incredibly overwhelming. You know, you can have your agents raise a pull request, you can review it, you can then solve the merge conflict, you can fix your CI build, et cetera.

**[12:40](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=760s)** But this gets incredibly noisy for you as a human to make sense of where you should step in to intervene with that agent itself. And GitHub is a, a poor solution for this.

**[12:50](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=770s)** Uh, Symphony is built on top of Linear, but suffers the same problem, that we're re- reusing existing sort of human tools in very weird ways for agents.

**[12:59](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=779s)** But I think we are now at the cusp of now effectively solving this, and I think it might be solved in a few different ways. One is, um, through sort of state machines, you know, by building out workflows and, uh, effectively state machines that we've had for a very long time, and then building these as our versions

**[13:13](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=793s)** of our SDLC. I do believe, to a degree, some of the ideas from Durable Executions comes into this as well. You know, lots of companies have pioneered this over time to be able to run a process in a, in a durable fashion.

**[13:24](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=804s)** Um, but we do need to solve also the gates and compliance, uh, section of this. And I do believe actually there is definitely a, a gap right now also for packaging this in some form of like CLI construct whereby you can run this locally in a sort of development environment, but also then remotely in, you know, in

**[13:39](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=819s)** a CI or some other fashion like this.

**[13:44](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=824s)** But that's effectively it. If anyone wants to, to chat and go a little bit deeper, I think we've got a couple of minutes. We can also take some, some questions if we need to.

**[13:51](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=831s)** Um, yes. Basically, my definition of software factory is moving this human on the loop so that they're not necessarily driving each of these d- individual changes. Context and context management is by far the hardest part of building this software factory.

**[14:06](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=846s)** Out of these primitives, I do believe we've effectively solved the runtime. There are many options for this now, sandboxes and, and containers and other solutions. The orchestration is effectively solved.

**[14:15](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=855s)** The triggers are solved. Um, but the thing that's missing for me is coordination. Uh, also, one of our folks here is here from, from our security team. Uh, and security is another piece of the, the puzzle that we really need to solve as well to, to drive more automation.

**[14:28](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=868s)** But it's this coordination layer that I think is, is largely what's missing.

**[14:33](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=873s)** Obviously, a lot of this is a little bit high level. On, on the 6th of May, we'll run a, a virtual summit to go into these topics, uh, about software, um, software factories and background agents.

**[14:41](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=881s)** So if anyone here would like to attend, uh, you can do. It's on backgroundagents.com, and there's... We have a CFP up for it as well. If anyone would like to speak, um, that would also be great.

**[14:50](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=890s)** There's not many people in the world doing this, so if you're at least experimenting with it, uh, it would be great to also to talk to you as well.

**[14:57](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=897s)** The other thing is a few people that I've been speaking to at the conference, especially about software factory, complain that obviously a lot of these talks are a little bit theoretical, which is true.

**[15:05](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=905s)** Uh, so some of you might want to be really getting into the weeds of this. So actually, next week, um, with Zach from Ona, we're actually just gonna build one of these in public, starting from scratch, build a software factory.

**[15:15](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=915s)** We'll, we'll do this over the course of two weeks in public just to show what that looks like with today's technology, um, just to really, like, show all the ins and outs of the workflows if anyone wants to see what that actually looks like as well.

**[15:27](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=927s)** But there you go. Thank you very much. Um, we do have two and a half minutes if anyone has questions, but if not, I'll also, um, be outside and downstairs.

**[15:34](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=934s)** Yes.

**[15:34](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=934s)** Thank you for the, the talk. Super helpful. Um, could you maybe, uh, go back to the slide where you were talking about the problems with the coordination layer?

**[15:42](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=942s)** Yep. Um-

**[15:44](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=944s)** With, um, memory, and then also if you could just elaborate a bit more on what you propose as a solution in more concrete, um, that would be pretty interesting to hear your thoughts.

**[15:53](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=953s)** Yeah, sure. So I have been... Uh, so I need to repeat the question actually for the, for the stream. So the question was, um, problems with the coordination layer and sort of more concreteness about the solution, what could that potentially look like?

**[16:04](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=964s)** So I have, um, we have a number of different sort of prototypes for this internally, and I've also been trying to think about how we... what we do with this.

**[16:12](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=972s)** So I think one form factor that, that works is the CLI. Um, so I've seen some other solutions, graph-based ones. There are some open source things right now where defining the workflow effectively as a, as a graph, um, you know, like kind of like what you drive sort of mermaid diagrams out of, like n8n type of, of

**[16:30](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=990s)** workflows, um, where you can define sort of these prompts in, in that form. Um, I think that ultimately needs to be packaged in some form of CLI, though. Um, what I mean by that is I think the...

**[16:39](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=999s)** If you have a local running agent, Claude Code, whatever, any local running CLI, I think that now needs to have something that integrates with its tools, so it can invoke this to say, "Hey, have I achieved this part of my SDLC, and can I now proceed to the next part of it as a, a CLI?"

**[16:53](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=1013s)** If you want as well, I can-- I have a full spec for this I can show you, um, after the talk as well. We can go a bit deeper into it.

**[16:59](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=1019s)** Um, but I'm seeing this solved in a number of different ways. People are solving this in, in a few different ways. There's the n8n sort of

**[17:07](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=1027s)** workflow type of diagram way. The CLI sort of gateway of- is the prototype that I have as well. Um, and then there's an, a range of different sort of hacky interim solutions.

**[17:17](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=1037s)** Uh, there's one even the OpenClaw folks have as well, which the name is eluding me, but I will... I think ACPX, which they've built on top of ACP, um, which builds out some of this workflow.

**[17:27](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=1047s)** There's a GitHub one, Fabro, some folks are playing around with, but it's very nascent right now. Um,

**[17:35](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=1055s)** yeah. Any other questions?

**[17:38](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=1058s)** Are you using, uh, are you using some protocol for the CLI? Because, you know, ACP, there's ACP, there's A2A, there's a bunch of, uh... Yeah, I, I don't know if people have agreed on the, on the standards. [laughs]

**[17:48](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=1068s)** Cu- currently not. So the inter- the implementation that I have, I'm trying to understand whether or not to release it as an implementation or as a standard, to be honest, because I largely kind of don't really care about the implementation.

**[17:57](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=1077s)** I almost care about the, the standard for it, so we can collaborate on the standard. Um, but it's not built on top of ACP, or at least not yet, but it might be.

**[18:05](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=1085s)** Um-

**[18:06](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=1086s)** And it's not A2A either?

**[18:07](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=1087s)** Not A2A either, no. It's solving, I feel, like a slightly different problem space, so...

**[18:16](https://www.youtube.com/watch?v=5Sui_OnSRlY&t=1096s)** Cool. All right. Thank you very much. Enjoy the conference, everyone. Thank you. [audience applauding] [upbeat music]
