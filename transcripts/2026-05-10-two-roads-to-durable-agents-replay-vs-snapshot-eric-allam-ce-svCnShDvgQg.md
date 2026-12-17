---
title: "Two Roads to Durable Agents: Replay vs. Snapshot — Eric Allam, CEO, Trigger.dev"
video_id: "svCnShDvgQg"
url: "https://www.youtube.com/watch?v=svCnShDvgQg"
upload_date: "2026-05-10"
date_precision: "exact"
duration: "16:36"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3011
---

# Two Roads to Durable Agents: Replay vs. Snapshot — Eric Allam, CEO, Trigger.dev

[Watch on YouTube](https://www.youtube.com/watch?v=svCnShDvgQg) · uploaded 2026-05-10 · 16:36 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/svCnShDvgQg-two-roads-durable-agents-replay-vs-snapshot))

## Transcript

**[00:00](https://www.youtube.com/watch?v=svCnShDvgQg&t=0s)** [upbeat music] How's everyone doing?

**[00:17](https://www.youtube.com/watch?v=svCnShDvgQg&t=17s)** Good. [chuckles]

**[00:18](https://www.youtube.com/watch?v=svCnShDvgQg&t=18s)** It's a full room. Look at this thing. [laughs]

**[00:21](https://www.youtube.com/watch?v=svCnShDvgQg&t=21s)** Um, okay, let's get started. Um, okay. So, here is our, you know, agent. You know, it's got the turn loop, it's got the LLM loop. Now, this, uh, little example sort of works well enough running on your own machine, but what if we want to sort of deploy these to production backends and, you know, run them on

**[00:39](https://www.youtube.com/watch?v=svCnShDvgQg&t=39s)** our servers? So what do we want them to do, right, when they run on our servers? We want them to do, you know, long-running, meaningful work. Uh, should be durable across turns and, and versions of our code, and it should be able to, you know, recover from errors.

**[00:56](https://www.youtube.com/watch?v=svCnShDvgQg&t=56s)** So I'm Eric, I'm one of the founders of Trigger.dev, and we've been sort of trying to make it easy to deploy these types of agents to production for the last few years.

**[01:05](https://www.youtube.com/watch?v=svCnShDvgQg&t=65s)** Um, what I like about this, uh, [chuckles] little meme here is which one is the agent and which one is the human? I have to think. [laughs]

**[01:12](https://www.youtube.com/watch?v=svCnShDvgQg&t=72s)** Um, uh, yeah. So, uh, this talk is sort of about, like, the fundamental shift that agents are, like, posing to backend infrastructure, and some of the ideas for sort of how to achieve these durable agents.

**[01:25](https://www.youtube.com/watch?v=svCnShDvgQg&t=85s)** So before we go into that, I wanna do a little history lesson here. Um, let's take a step back and see sort of how we got here. So the very first dynamic web backend was CGI back in 1993.

**[01:36](https://www.youtube.com/watch?v=svCnShDvgQg&t=96s)** Anyone here ever done CGI stuff? [laughs] Cool. Thanks.

**[01:42](https://www.youtube.com/watch?v=svCnShDvgQg&t=102s)** Uh, so the model was really simple. Uh, a HTTP, HTTP request comes in, the server forks a whole new process, request data goes in, the process does some stuff, and then it writes the response to standard out, and then the process goes away.

**[01:55](https://www.youtube.com/watch?v=svCnShDvgQg&t=115s)** So it's completely stateless. Um, shortly after that, uh, PHP came out, which sort of turned into the LAMP stack. Um, and... Oops. Um, so sort of, uh, the LAMP stack sort of reused the PHP process, right?

**[02:12](https://www.youtube.com/watch?v=svCnShDvgQg&t=132s)** Um, but it kept sort of the principle that, like, all you needed to do to create a response was the request, some state from the database, um, and then it would do the request.

**[02:21](https://www.youtube.com/watch?v=svCnShDvgQg&t=141s)** So the second request would come in, and it would do all the same work again, and it would produce the response. So this is sort of request plus DB equals the response.

**[02:30](https://www.youtube.com/watch?v=svCnShDvgQg&t=150s)** This sort of became known as the shared nothing architecture, right?

**[02:35](https://www.youtube.com/watch?v=svCnShDvgQg&t=155s)** So looking at another way, shared nothing sort of means that the compute layer is stateless, right? There's nothing, uh, there's no s- meaningful state, like, in the compute. The state is in the, in the database, right?

**[02:46](https://www.youtube.com/watch?v=svCnShDvgQg&t=166s)** So this became the dominant backend infrastructure for the last thirty years, right? Everything that followed from this, like, uh, Ruby on Rails, Node.js, serverless, it all follows the same paradigm.

**[02:58](https://www.youtube.com/watch?v=svCnShDvgQg&t=178s)** Um, as web applications became more, uh, you know, complicated and sophisticated, they started performing these, like, sort of side effects outside of the request and DB life cycle. Um, these side effects are async tasks.

**[03:11](https://www.youtube.com/watch?v=svCnShDvgQg&t=191s)** So they s- you know, started out simple. Uh, send an email, charge a credit card, you know, resize an image. But soon, they became sort of these, like, multi-step side effects, right?

**[03:20](https://www.youtube.com/watch?v=svCnShDvgQg&t=200s)** That, like, this process order example here, um, where you sort of do things in sequence, right?

**[03:27](https://www.youtube.com/watch?v=svCnShDvgQg&t=207s)** Uh, you'd quickly run into a problem, how to handle failures in something like this, right? So if send receipt fails, uh, you can't just retry the whole process order thing again, um, without charging the credit card again twice.

**[03:40](https://www.youtube.com/watch?v=svCnShDvgQg&t=220s)** That's just bad. So about ten to fifteen years ago, workflow and durable execution engines were sort of adopted to solve this problem, right? So you'd write your code like this now, where you sort of, uh, wrap every single side effect in, like, a step that becomes cached as it's, uh, executed.

**[03:56](https://www.youtube.com/watch?v=svCnShDvgQg&t=236s)** So now it, you know, solves the problem nicely. When you call process order for the second time, uh, you skip the things you've already done, and then you do the thing that you want to do originally, right?

**[04:06](https://www.youtube.com/watch?v=svCnShDvgQg&t=246s)** And you don't charge the credit card twice. So this is, uh, I call this model sort of the replay model. Um, so it builds durable execution on top of existing, like, stateless compute architecture, which is, I covered was the, you know, that's how everything works, right?

**[04:19](https://www.youtube.com/watch?v=svCnShDvgQg&t=259s)** So, you know, you get this nice side effect of you get this, uh, execution history, this audit trail of everything that happened. Um, and also by being able to sort of resume to a specific point in time, you can, yeah, you can re- recover from a failure for that, but you can also, like, wait for something else

**[04:33](https://www.youtube.com/watch?v=svCnShDvgQg&t=273s)** to happen, right? Um, so you can wait for, like, a human to do something, and then you can resume execution.

**[04:40](https://www.youtube.com/watch?v=svCnShDvgQg&t=280s)** Um, some of the downsides of this replay system is, like, because now you sort of have to wrap everything in, in these steps, and e- everything outside of steps is de- has to be deterministic.

**[04:49](https://www.youtube.com/watch?v=svCnShDvgQg&t=289s)** You kinda get this, like, uh, rigid structure. You have to write your code in a certain way or things break. Um, and also, like, replay journaling, uh, re- the replay journal versioning is, is kinda tricky if you deploy a new version.

**[05:02](https://www.youtube.com/watch?v=svCnShDvgQg&t=302s)** So this is sort of the very simple and truncated history of, like, sort of the state of the world in twenty twenty-three when LLMs came out. Um,

**[05:11](https://www.youtube.com/watch?v=svCnShDvgQg&t=311s)** at first, they really fit neatly into this paradigm, right? They would just become another step in a workflow, right? Um, they would, uh, they would classify some text or something.

**[05:19](https://www.youtube.com/watch?v=svCnShDvgQg&t=319s)** But it was still in this old workflow era, right? Uh, not long after that, we sort of got tool calling and tool calling got good, and we were sort of introduced to the agent loop, right?

**[05:30](https://www.youtube.com/watch?v=svCnShDvgQg&t=330s)** The big difference there is code is sort of no longer orchestrating the LLM. LLM sort of orchestrates the code, right?

**[05:37](https://www.youtube.com/watch?v=svCnShDvgQg&t=337s)** So we're back at our agent loop, right? And, like, what happens if we, uh... Yeah, you can see that. Um, if you can, if basically we wanna, you know, make this agent loop durable, and c- can we do it with this replay model, right?

**[05:49](https://www.youtube.com/watch?v=svCnShDvgQg&t=349s)** What does that look like? Um, so what does that look like? Every LLM call, right, becomes a, a step in, in the replay, uh, journal. Uh, every tool call becomes a step.

**[06:01](https://www.youtube.com/watch?v=svCnShDvgQg&t=361s)** Uh, on resume, you know, the function re-executes from the top and sort of replays all that stuff, right? Um, so after a single turn of the LLM not doing too much, you know, this is sort of what the, uh, the replay log looks like, right?

**[06:16](https://www.youtube.com/watch?v=svCnShDvgQg&t=376s)** And as you sort of keep interacting with the agent, the log grows and grows and grows. At a certain point, you might hit into some sort of like fundamental limit of your replay system.

**[06:26](https://www.youtube.com/watch?v=svCnShDvgQg&t=386s)** Um, that could be there are like too many actual entries, or it could be like the entries get, grow too large. Um, but yeah, th- this sort of, kind of falls over once you hit that limit.

**[06:37](https://www.youtube.com/watch?v=svCnShDvgQg&t=397s)** And sort of, uh, there's this measure of like how long agents, uh, can actually do meaningful work, and apparently it's doubling every four to seven months. So right now we're on about like a few hours, but like not too long from now we'll be on like multiple days of length as these agents build to actually do meaningful

**[06:56](https://www.youtube.com/watch?v=svCnShDvgQg&t=416s)** work. So, you know, replay gave us these like sort of durable transactions. But, you know, an agent isn't like a transaction. It's like a session, right? And it lasts like as long as the user wants it to last.

**[07:08](https://www.youtube.com/watch?v=svCnShDvgQg&t=428s)** Uh, multi-step workflows are sort of start and end, and sessions keep going for as long as possible.

**[07:15](https://www.youtube.com/watch?v=svCnShDvgQg&t=435s)** So if we sort of take a step back and think about what an agent needs to be durable like from first principles, um, I think of it as like an agent sort of has these two halves, right?

**[07:27](https://www.youtube.com/watch?v=svCnShDvgQg&t=447s)** Um, the first half is the context. So this is all, all your system messages, user messages, tool calls, tool results, assistant responses, right? So this is all like the actual context, everything that went in and out of the LLM.

**[07:39](https://www.youtube.com/watch?v=svCnShDvgQg&t=459s)** Um, so this is extremely valuable. Obviously, you wanna make that durable, right?

**[07:45](https://www.youtube.com/watch?v=svCnShDvgQg&t=465s)** Um, but you also have this sort of execution layer, and as agents are, like, more complicated, doing more things, they kinda want a machine, right? They wanna be able to do stuff like they could do on your laptop, right?

**[07:55](https://www.youtube.com/watch?v=svCnShDvgQg&t=475s)** They wanna be able to write files, use memory, like create sub-processes. And so I, I, w- I think of both of these, um, as super valuable pieces of state, but they can be treated separately.

**[08:07](https://www.youtube.com/watch?v=svCnShDvgQg&t=487s)** So the context is first and the most important. It's, it's just an append-only log of sort of everything that happened, right, like I said.

**[08:14](https://www.youtube.com/watch?v=svCnShDvgQg&t=494s)** Um, and you can make this log durable using any sort of like primitive that already exists, like a database, object storage, like distributed file system. You know, there's a ton of like technologies that are coming out that, that are specialized in making this sort of thing durable, right?

**[08:31](https://www.youtube.com/watch?v=svCnShDvgQg&t=511s)** And when that is durable, you've, y- when that context log is saved somewhere, now you can have durability across versions of your code, right? So you upgrade your harness, and you can still use that same context, right?

**[08:42](https://www.youtube.com/watch?v=svCnShDvgQg&t=522s)** Um, maybe the machine crashes, and you can still-- that is saved somewhere, so you can pick up where you left off, right? Um, and append-only logs scale really well.

**[08:54](https://www.youtube.com/watch?v=svCnShDvgQg&t=534s)** Uh, but what about making this sort of execution side durable, right? Uh, for these, you know, I was saying the types of agents right now that are doing meaningful work, we-- there's a lot of state that happens in the compute layer that we might wanna save.

**[09:06](https://www.youtube.com/watch?v=svCnShDvgQg&t=546s)** Maybe you've cloned a GitHub repo, you know, you've installed some packages, you've got some datasets in memory, you're running a dev server, right? You sandbox in a subprocess, whatever it is, right?

**[09:15](https://www.youtube.com/watch?v=svCnShDvgQg&t=555s)** You can't really make that, uh, durable using a log.

**[09:19](https://www.youtube.com/watch?v=svCnShDvgQg&t=559s)** And how do we get this to work, right? So you, you have to wait for some amount of time for the next user message, right? And we can't just keep the machine running.

**[09:29](https://www.youtube.com/watch?v=svCnShDvgQg&t=569s)** It'd be nice, but we can't. It'd be too expensive.

**[09:33](https://www.youtube.com/watch?v=svCnShDvgQg&t=573s)** So instead of recreating the execution state from a log, we should use snapshot and restore. So this allows us to snapshot the machine, shut it down, save it to disk, and then when the user message comes in, we just restore it, right?

**[09:47](https://www.youtube.com/watch?v=svCnShDvgQg&t=587s)** So this gives us durability across turns. So when the user goes to lunch, right, we don't have to run the machine the whole time. Uh, it allows us to preserve everything that the agent was doing.

**[09:59](https://www.youtube.com/watch?v=svCnShDvgQg&t=599s)** Uh, and you know, effectively, compared to running the machine, um, live, it's pretty cheap.

**[10:06](https://www.youtube.com/watch?v=svCnShDvgQg&t=606s)** So I think if you combine these two things, then you sort of get a durable agent, right? Um, you've got the context, so you're sort of, uh, yeah, you-- context durability and execution durability, right?

**[10:20](https://www.youtube.com/watch?v=svCnShDvgQg&t=620s)** Um, and this also allows you to cov- recover from errors. So one of the whole, whole points of having these, like, durability guarantees is to recover, right? And so it depends on what happened, what went wrong, and you can cov- recover in different ways.

**[10:32](https://www.youtube.com/watch?v=svCnShDvgQg&t=632s)** So say the LLM isn't working for some reason. That never happens, but you never know. It could happen. Um, and it takes a long time to like retry. Maybe it says like, "Wait, uh, wait, you know, fifteen minutes so you retry your next message."

**[10:44](https://www.youtube.com/watch?v=svCnShDvgQg&t=644s)** Well, you don't wanna wait in memory, so you snapshot, and then you restore when you can retry. But if there's something wrong with the machine, uh, maybe you've like shipped a bug, or maybe there's just an issue with the machine, right?

**[10:56](https://www.youtube.com/watch?v=svCnShDvgQg&t=656s)** But it crashes. You have the context log, and you can recover that.

**[11:02](https://www.youtube.com/watch?v=svCnShDvgQg&t=662s)** So I think, you know, for thirty years, we sort of had this, uh, stateless compute as the sort of core of backend infrastructure, and I think agents are sort of forcing this, uh, move to become stateful compute.

**[11:16](https://www.youtube.com/watch?v=svCnShDvgQg&t=676s)** So, and sort of at the heart of that, I think, is, is gonna have to be this snapshot and restore, uh, capability. Um, but sort of, you know, this isn't actually new.

**[11:27](https://www.youtube.com/watch?v=svCnShDvgQg&t=687s)** Um, this is an IBM mainframe from nineteen sixty-six, and it actually has checkpoint and, and restore. Um, 'cause they would run these super expensive jobs for hours and, you know, if something ha- went wrong and they c- they couldn't afford to run it all again, so they would add these like checkpoints into their code, right?

**[11:51](https://www.youtube.com/watch?v=svCnShDvgQg&t=711s)** Fast-forward to twenty eleven, a thing called CRIU was, um, developed. It was a way to like suspend and restore s- uh, a process like from user space. So it would basically like inject a process with this like a parasite basically, and then they would force the process to like dump everything to memory, and then it would remove

**[12:09](https://www.youtube.com/watch?v=svCnShDvgQg&t=729s)** all the traces of the parasite, and it actually worked. Um, in twenty twenty-four, we actually shipped this, um- And we've done millions of, uh, snapshot restores since. You know, it's transparent for the process, so the process doesn't have to, like, participate in it, and it's compatible with container runtimes, which is good.

**[12:27](https://www.youtube.com/watch?v=svCnShDvgQg&t=747s)** So the downsides are you sort of can only checkpoint, like, a process. So if you're doing stuff with, like, FFmpeg or, like, you've got a Chrome instance running or anything else, right, it sort of doesn't work.

**[12:38](https://www.youtube.com/watch?v=svCnShDvgQg&t=758s)** Uh, it only captures open files, so if you're working with the file system, it has to be open at the time of snapshot or you won't get a snapshot.

**[12:45](https://www.youtube.com/watch?v=svCnShDvgQg&t=765s)** And then also if you [laughs] ... It, it, yeah, it's nice that it's compatible with containers, but once you are compatible with containers, you have to work with registries and push and pull, and it gets very slow.

**[12:56](https://www.youtube.com/watch?v=svCnShDvgQg&t=776s)** Uh, so last year we moved to, um, Firecracker microVMs, and this allows us to sort of snapshot, like, the entire machine, right? So everything that's just on a machine, on a VM, we can snapshot it, and then we can restore it, and it pick up right where it left off, no matter what was happening in the machine,

**[13:12](https://www.youtube.com/watch?v=svCnShDvgQg&t=792s)** right? But if you do that sort of, uh, in a naive way, uh, it can be quite expensive. So say you have a def- a default machine size of 512 megabytes, you know.

**[13:25](https://www.youtube.com/watch?v=svCnShDvgQg&t=805s)** Uh, if you do a snapshot, it's 512 megabytes on disk, so that's, that's not great. Um, so obviously you've got, like, networ- network transfer costs, you've got storage costs, and there's a lot of memory there that's not actually being used.

**[13:38](https://www.youtube.com/watch?v=svCnShDvgQg&t=818s)** Uh, so we actually solved this with, uh, compressing it. Uh, we actually use a, a seekable compression. Um, so when we restore, we actually on- don't restore all the memory pages at once.

**[13:51](https://www.youtube.com/watch?v=svCnShDvgQg&t=831s)** We actually, like, capture when it needs to be restored and just, like, com- decompress, like, that little bit that needs to be, um, restored at time. We also have a couple other techniques for layering the snapshot, and we can get the, the, um, snapshot down to, like, 14 megabytes compressed, and that's sort of like a knob you

**[14:08](https://www.youtube.com/watch?v=svCnShDvgQg&t=848s)** can tweak and, um, depending on how perform... what kind of performance you want, um, you can compress more or less.

**[14:16](https://www.youtube.com/watch?v=svCnShDvgQg&t=856s)** Um, so that's pretty much all we had to do other than all that. [laughs]

**[14:22](https://www.youtube.com/watch?v=svCnShDvgQg&t=862s)** Um, and once we did that, uh, we, we got super fast snapshot and restore times. So this is a sort of a stupid graph, uh, comparing [laughs] CRIU and Firecracker, but it's basically the, the moral of the story is that snapshots are, like, slightly under a second and restores are a couple hundred milliseconds.

**[14:40](https://www.youtube.com/watch?v=svCnShDvgQg&t=880s)** Um, we've actually bundled all of this into a tool that's gonna be open source here soon. Uh, it's called FCRun or F-Run, depending on who you ask. Um, so this allows you...

**[14:52](https://www.youtube.com/watch?v=svCnShDvgQg&t=892s)** It's like a Docker-like CLI, so you can drop in replacement for, like, the Docker command, um, for running containers in, in Firecracker VMs and snapshotting and restoring them.

**[15:01](https://www.youtube.com/watch?v=svCnShDvgQg&t=901s)** So for example, um, you can run Alpine and it's super fast, and you can snapshot a running VM and it's super fast. You can, like, fork a VM, also very fast.

**[15:15](https://www.youtube.com/watch?v=svCnShDvgQg&t=915s)** Um, this is a little benchmark for TTI, so basically how long it takes the VM to become, uh, interactable with the internet. So this is, uh, we're doing, like, 15,000 VM starts per minute.

**[15:29](https://www.youtube.com/watch?v=svCnShDvgQg&t=929s)** Um, you can almost render, uh, like, a video. The F- the FPS would be about 30 FPS. Um, so it's, it's extremely, extremely fast. Um, so this is gonna be powering sort of our future, like, compute layer, but it's open source.

**[15:45](https://www.youtube.com/watch?v=svCnShDvgQg&t=945s)** Um, not yet, but very soon. Um, so kind of back to where we started with our little agent loop here,

**[15:55](https://www.youtube.com/watch?v=svCnShDvgQg&t=955s)** and, um, we've sort of made it durable now by doing two different things: context log and execution snapshots. So we get durability across versions, durability across turns, across failures, and, uh, so this will lead to a future of, you know, stateful compute.

**[16:12](https://www.youtube.com/watch?v=svCnShDvgQg&t=972s)** So that's it. Yeah. [audience applauds] [upbeat music]
