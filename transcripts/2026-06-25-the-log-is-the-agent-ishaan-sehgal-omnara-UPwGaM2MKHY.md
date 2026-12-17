---
title: "The Log Is The Agent - Ishaan Sehgal, Omnara"
video_id: "UPwGaM2MKHY"
url: "https://www.youtube.com/watch?v=UPwGaM2MKHY"
upload_date: "2026-06-25"
date_precision: "exact"
duration: "15:11"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2536
---

# The Log Is The Agent - Ishaan Sehgal, Omnara

[Watch on YouTube](https://www.youtube.com/watch?v=UPwGaM2MKHY) · uploaded 2026-06-25 · 15:11 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/UPwGaM2MKHY-log-is-agent))

## Transcript

**[00:00](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=0s)** Hey, everyone. I'm Ishaan, the CEO of Omnara, and today I'm gonna be talking about the log is the agent. The basic idea of the talk is simple, and that is most people think of an agent as the model or the execution environment that it's running in, and I think that that's the wrong abstraction.

**[00:17](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=17s)** I think that the thing that actually gives an agent its identity is its log, and that's what I'm gonna be arguing today. So think about a character you've spent 100 hours playing in your favorite video game, in this case, Skyrim.

**[00:32](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=32s)** What exactly is your character? Is it the game engine? Is it the PlayStation? Is it the controller? No, it's not. Those things matter, and those things are what we'll interact with, and they'll run the character, but none of those things are your character.

**[00:48](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=48s)** Your character is data. It's the save file. And this is important because if your PlayStation bursts into flames, your character isn't gone. You can buy another PlayStation, you can download your save file from the cloud, and you can resume exactly where they were.

**[01:06](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=66s)** And that's because the agent and its identity and history and its state is all captured in its data. The character lives in the data. And this is the framing that I want to bring to agents.

**[01:19](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=79s)** Today, when people talk about agents, they usually point at the wrong thing. They'll say that the agent is the model, or they'll say that it's the runtime. And again, as I mentioned earlier, those things matter, but they're not the agent.

**[01:32](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=92s)** The agent is its data. It's specifically the log. So what actually is the log? At the simplest level, the log is the append-only event history of the agent. It's every user input, every model output, every tool call, tool result, permission, failure.

**[01:52](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=112s)** And the idea is that every state transition that the agent takes is written to the log. This is important because it means that the identity of the agent isn't tied to the runtime or the model or the tools.

**[02:06](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=126s)** Those things are all just interpreting and appending to the log. They're reading the log, acting on it, and writing the next event back. And that's important because then just using the log on its own is enough to resume the agent.

**[02:22](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=142s)** Once you define the agent as the log, the rest of the system becomes a whole lot easier to reason about because every operation is either reading from or appending to the log.

**[02:33](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=153s)** The model is reading from the log and then determining the next action. The tool runner is then executing that action, and then it's appending that result. And this is all operating in a loop.

**[02:46](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=166s)** Everything coordinates itself around the log. In practice, a simplified loop can look something like this. You can reconstruct the state from the log. You can pass that state to the model.

**[02:56](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=176s)** The model can propose the next step and then append that response to the log. If the response asks for a tool, you can run that tool and also append that response to the log, and then you can repeat.

**[03:06](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=186s)** The important insight is not that this loop is complicated. The important insight is that the loop is disposable. A worker can claim the session, read the log, advance the agent one step, write the result, and then just completely disappear.

**[03:20](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=200s)** And then that means that any other worker can pick it up later. This pattern should feel familiar. Databases had to learn this first. For years, databases looked like these non-transparent systems that were hard to reason about with tables and indexes and materialized views, but underneath every serious database is a log, and that log is the durable

**[03:45](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=225s)** sequence of changes. Everything else is a view. I think agents need the same inversion. Today, agents are treated as, again, these complicated systems that are opaque, and they're filled with models and prompts and tool calls.

**[04:00](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=240s)** But for the durable session, the log should be primary. The context that gets fed into the model is a projection of that log. The UI that gets rendered on top is a projection of that log.

**[04:12](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=252s)** Debugging and traceability is a projection. Auditing is a projection. Compaction is also a projection, which we'll talk about. But the log itself is not a projection. The log is the durable history that all of these projections can come from.

**[04:27](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=267s)** Now, there are two objections to the log as the agent that are worth discussing, so I'm gonna talk about them now. Now let's start with compaction. A log can grow indefinitely, but a model's view of it can't.

**[04:39](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=279s)** Context windows are finite, so eventually you do need to compact the log into a smaller representation that the model can reason about. But the important point is that this compaction is not magic, and it doesn't break the claim that the log is the agent.

**[04:55](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=295s)** Compaction is lossy. A compacted summary is not gonna perfectly reproduce the state of the agent in a smaller form. It's actually gonna throw information away. The point is the full log is the record, and a compaction is just one projection of it, just like how a materialized view is not the database or a summary of a conversation

**[05:15](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=315s)** is not the conversation. If you keep the raw log, you can always generate new projections from it. But if you throw away the raw log y- and keep only the compaction, you've effectively lost part of the agent.

**[05:28](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=328s)** So it's cleanest to treat compaction as a best effort lossy fork, one that you can resume as a new log. The second objection is what about tools that change state outside of the log?

**[05:41](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=341s)** And that's true. An agent can edit a file, it can create a GitHub issue, it can send an email, so clearly there is state outside of the log. But the point is, is that the log is not supposed to contain the whole world.

**[05:54](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=354s)** The log is just the agent's view of the world. It's just like how in the video game i- in Skyrim, the Skyrim save file doesn't contain the entire game engine or every asset in the map.

**[06:04](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=364s)** It just contains the player's specific state, which is needed to drop you back into that world, and the same is true for the log and agents. The log can only faithfully resume or store that agent's identity and its view of the world, but it cannot make that world deterministic.

**[06:21](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=381s)** If the agent sent an email, forking back won't unsend it. If some file got changed underneath, the agent won't know about it. But the log's job is to record what the agent did, what it saw, what changed, and what it needs to continue.

**[06:37](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=397s)** It stores that identity, and that's its purpose, and much like that Skyrim character save file, it's not meant to store the entire world. It's just meant to store its view of it.

**[06:49](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=409s)** So once you start treating the log as a primitive, a whole bunch of system properties will fall out naturally. So the first property is reliability. Consider what happens today with Claude Code.

**[07:00](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=420s)** If you're using Claude Code and your agent reaches a permission prompt and the process dies for whatever reason, and then you resume it, the permission prompt will be gone, and the agent will be paused, and that is unacceptable in production.

**[07:17](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=437s)** The permission prompt should stay there. So this is just a sign of when you architect your agent in a way where the log isn't the agent. When the log is the agent, the executor is allowed to be fallible.

**[07:31](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=451s)** A new worker will pick up the session, it'll reconstruct the state, and it'll see that the permission prompt is there right where it was. So even though the process died, the agent didn't along with it.

**[07:44](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=464s)** The second property is scalability. Most harnesses will run one process per agent, which means that the agent is tied to the machine running it. When the log is the state, you flip that model.

**[07:55](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=475s)** One process can now advance thousands of agents. Each of them can reconstruct their state from the log on each turn, and they don't need to be tied to any single machine or worker.

**[08:06](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=486s)** This makes failover trivial, and it also makes scaling just a matter of adding more workers. There's no sticky sessions, there's no state migration, and there's no coordination overhead. Forking becomes a whole lot more natural too.

**[08:20](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=500s)** Instead of having to force, like, one linear path, you can easily branch the log. One branch can run on Claude, another branch can run on GPT, another can run on your favorite open source model.

**[08:32](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=512s)** Each of the branches can store some of the history up until the fork point, and then they can explore different strategies. Multiplayer is another property. Sharing an agent with someone should not mean having to copy some transcript and paste it into Slack.

**[08:47](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=527s)** If the log is the agent, sharing means you simply grant access to that history so that somebody else can view it and edit it. A teammate can open the session, they can see what happened, a manager can observe without taking over, and even another agent could consume the same session as context.

**[09:09](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=549s)** This is really important because it means that the value is not just what the agent produced, it's also the log which indicates how it got there. Migration follows the same pattern.

**[09:22](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=562s)** If an agent's identity is trapped in provider-specific threads and memories and formats and runtime assumptions, moving providers becomes really painful. But if the log is the agent, migration is just a adapter problem.

**[09:38](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=578s)** Different models may want different projections of the log, and different runtimes may need different schemas, uh, but those all become just engineering problems. They're not identity problems. The agent should then be able to start on Claude, continue on GPT, and finish on Qwen without losing itself.

**[09:58](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=598s)** The log serves as a source of continuity. Here's the problem with a lot of current agent infrastructure. Most agent harnesses today will treat the log as an afterthought. So Claude Code and Codex will write these messy JSONL files to local disk, and even in Claude SDK mode, those writes are fire and forget, which means that i- if

**[10:21](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=621s)** for whatever reason the write fails, the data is gone. OpenCode's another example. They store state in a SQLite file, and there's a lot of GitHub issues around how there's corrupt state and data loss.

**[10:32](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=632s)** Durable Objects often end up holding different shards. That makes reconstructing history difficult. It makes querying across sessions difficult. And in all of these scenarios, the log is just a side effect.

**[10:44](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=644s)** It's not the system. And that's a problem, because when you treat the log as a first-class citizen, it makes all of these properties become structural. You don't have to bolt them on, which is what it feels like is being done today.

**[10:58](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=658s)** They all just fall out. The next point is incredibly important. This brings us to ownership. The strongest form, now that we've established that the log is the agent, the strongest form of lock-in isn't model lock-in.

**[11:15](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=675s)** Models can be swapped. It's not API or tool lock-in either. Those can be wrapped, and those can be adapted. The deepest form of lock-in is actually log lock-in. If a provider owns your log, then the provider effectively owns your agent.

**[11:33](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=693s)** And long term, the log is the valuable part because the model is replaceable, the runtime's replaceable, the machine's replaceable. The log is the thing that persists.

**[11:43](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=703s)** I have another slide for this because I think it's really worth taking seriously right now. Anthropic has Claude Managed Agents. Google has Gemini Managed Agents. Every managed provider is gonna own more of the stack.

**[11:55](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=715s)** They're going to want to. They're gonna wanna have the hosted agent loop and managed memory and sandboxes and compaction and background agents. They're gonna want to own your agents, and agents are arguably the most intimate piece of technology you'll ever run.

**[12:11](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=731s)** For an agent to be useful, it needs to have your personal data, your company's data, your workflows, your decisions. The log is the record of all of that, and if it lives on someone else's infrastructure under their policies and queryable by their systems, they don't just host your agent, they own it.

**[12:32](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=752s)** This is the architecture we have been building towards at Omnara. We think of agent execution as this set of components that are coordinated around the log. The worker advances the loop, but the worker is not the agent, it's just the executor, and it will call out to the model provider.

**[12:51](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=771s)** It'll get its results. It'll write it back to the log. And then if the model provider requires tools, it will go ahead and dispatch those tools to the right execution environment to finish somewhere else.

**[13:03](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=783s)** The tools will complete, and then those results will get appended back to the log, and then a worker, most likely a different one, will then reconstruct the state, and it'll continue.

**[13:12](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=792s)** And this is very important because this is how real agent systems will have to survive real-world failure, because workers will crash, machines will restart, sandboxes disappear, tool calls will time out, providers will fail, users disconnect.

**[13:27](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=807s)** There's so many different things that can go wrong, and if an agent is a running process, that's extremely terrifying. But if the agent is the log, it's simply an execution detail.

**[13:38](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=818s)** And this is important because it's the core of what we're building. It's the core of the open source managed agents platform that we're debuting. Everything will be built around the session log, which we will make sure that you can fully own, fully inspect.

**[13:55](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=835s)** It's fully controlled by you, and that's something we believe in strongly. If you're interested, check it out at omnara.com/managed. It may be released by the time this recording comes out, or there may still be a waitlist there.

**[14:13](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=853s)** So in closing, the main thing I want to leave you with is this: An agent is not just a model call. It's not just a prompt or a loop or a sandbox.

**[14:23](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=863s)** It's not any of those things. The agent is the durable history of the work being done, and that history is the log. Once you start to see it this way, a whole lot of things fall into place: reliability, compaction, forking, migration, multiplayer, ownership, scalability, so many things, because you're gonna stop treating the log as this exhaust from

**[14:45](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=885s)** the system, and you're gonna treat it as the system itself. And that's super important. So if this was useful, stay tuned to what we're building at Omnara. We're getting ready to open source, as I mentioned, our managed agents platform, and you can join here.

**[14:59](https://www.youtube.com/watch?v=UPwGaM2MKHY&t=899s)** The log as the agent is just one of several pieces that we think are gonna be making agents a whole lot more powerful in the future. So thanks for tuning in.
