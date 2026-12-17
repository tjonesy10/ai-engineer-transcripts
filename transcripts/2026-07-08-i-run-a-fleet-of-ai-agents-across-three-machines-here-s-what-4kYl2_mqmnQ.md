---
title: "I Run a Fleet of AI Agents Across Three Machines. Here's What Broke. - Kyle Jaejun Lee, KRAFTON"
video_id: "4kYl2_mqmnQ"
url: "https://www.youtube.com/watch?v=4kYl2_mqmnQ"
upload_date: "2026-07-08"
date_precision: "exact"
duration: "9:11"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1649
---

# I Run a Fleet of AI Agents Across Three Machines. Here's What Broke. - Kyle Jaejun Lee, KRAFTON

[Watch on YouTube](https://www.youtube.com/watch?v=4kYl2_mqmnQ) · uploaded 2026-07-08 · 9:11 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/4kYl2_mqmnQ-i-run-fleet-ai-agents-across-three))

## Transcript

**[00:00](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=0s)** Hello, I'm Kyle. I run a fleet of AI coding agents across three machines every day, and this is the story of what broke, starting with me. This is my fleet.

**[00:09](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=9s)** Three machines I run every single day. The MacBook is where I do my heavy coding and my personal projects, and it sleeps because, well, it's a laptop. Then two Linux boxes, both headless and always on.

**[00:22](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=22s)** Linux A takes the long-running coding tasks. Linux B runs my short-lived personal side projects. Two operating systems, one control plane tying it all together. And to be clear, this isn't a demo I spun up for the talk.

**[00:35](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=35s)** This is what I actually use all day, every day. And here it is live, the whole thing running on one screen. Real agents, real work. This is a normal Tuesday for me.

**[00:45](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=45s)** So let's go back to the beginning because before any machine broke, I broke. When I started, it was just me and a terminal. A few tmux panes, a few agents, then a few more, and really fast, I'm sitting in front of four, five, six live contexts at the same time.

**[01:02](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=62s)** And here's what nobody warns you about. At that point, I'm not running agents anymore. I've become the scheduler, deciding who does what. I'm the memory, holding what every one of them is doing, and I'm the reviewer, checking all of it.

**[01:14](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=74s)** One human, three roles, six contexts. It does not scale. This. This is the mess that broke me. I just couldn't hold what six agents were doing at once. My own attention was the bottleneck.

**[01:28](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=88s)** So I asked myself kind of a strange question: how does a handful of executives run a company of thousands of people? They don't hold all of it in their heads.

**[01:36](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=96s)** They separate context. Each person only ever sees their own slice. And that was the unlock. What if my agents weren't a flat pile? What if they were an organization?

**[01:46](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=106s)** So that's what I built, a hierarchy: CEO, VP, manager, worker. And please hear me on this. These are real entity types in the system. It is not a cute metaphor.

**[01:55](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=115s)** Each one is its own agent with its own scoped context and its own approval boundary. Context flows down. Each layer only gets the slice it needs. Results flow back up, and I only review what reaches the very top.

**[02:08](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=128s)** So instead of holding six contexts in my head, I hold exactly one. Next problem, where does an agent's state actually live? Normally, it lives inside the model's context window, and that window fills up.

**[02:20](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=140s)** So I moved it out. Every entity gets its own workspace on disk. Shared context that everyone has to honor lives in shared. Machine-bound state lives under machines. And inside each workspace, the mission, the current status, and a handoff folder, the actual work product that gets passed along.

**[02:38](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=158s)** The state lives in files. It is not trapped inside one model. And this is the single most practical thing I learned all year. When that window fills up, the built-in move is to compact, summarize the history, make room.

**[02:52](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=172s)** I stopped doing it. It's slow, I can't choose what survives, and whatever it throws away is just gone. So instead, I don't compact, I reset. And by reset, I mean right inside Claude, I clear the context completely, and then it just reads back the handoff and the history files it wrote for itself and picks up exactly where

**[03:12](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=192s)** it left off. The context can get wiped, the machine can even crash, and the work still survives because it was never only in the model. But there was still one problem: alignment.

**[03:23](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=203s)** Plans flow down the hierarchy, but they drift, and I'd only catch it by walking into each pane by hand. So I built a review gateway. Any layer that wants to act submits its plan, and then it blocks.

**[03:35](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=215s)** It waits. Nothing runs until I approve. And the second I approve, a hook fires the work off automatically. One web inbox, one control point. I never walk into the work windows anymore.

**[03:45](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=225s)** Here's one full cycle. A plan comes in, I approve, the work resumes. That's the whole loop. And honestly, I didn't build this gateway by hand. An infra team inside the fleet built it.

**[03:57](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=237s)** Agents building the tools that run the agents. I think that's kind of the whole point. So on one machine, all of this works beautifully. And then it didn't. Then one machine wasn't enough.

**[04:08](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=248s)** Five things broke. Failure one, my agents kept doing the work themselves instead of dispatching it down to a worker. The orchestrator is supposed to delegate. Instead, it just rolls up its sleeves and does the task itself.

**[04:21](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=261s)** Wrong. So I forced its hand, a CLI harness with skills that call those CLIs, so dispatching becomes the only path it can take. Failure two, and this one's almost funny.

**[04:33](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=273s)** As I kept throwing more tasks at my managers, they kept spinning up more and more worker panes inside a single window until it was so crowded the panes were too small to read.

**[04:44](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=284s)** Even tmux capture-pane, the thing I use to read a pane programmatically, couldn't pull anything meaningful out of them anymore. I'd literally run out of room to see what my own fleet was doing.

**[04:55](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=295s)** Failure three, out of memory. Look at this. That's my Activity Monitor completely buried under Claude Code and MCP processes. Swap almost full. Basically, no free memory left. The sessions just stacked up until the machine couldn't breathe.

**[05:09](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=309s)** Failure four, Git credentials. The expectation is clean. Credential A to workspace A, credential B to workspace B, one to one. The reality, they collided, crossed over, bound to the wrong workspaces.

**[05:23](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=323s)** The fix was a clean, fully separated environment for each workspace. And failure five, the one that really hurt. The MacBook is a laptop, so the moment it loses power or drops off the network, every in-progress job dies with it.

**[05:38](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=338s)** And one time, I'd pushed so many workers onto it that the whole machine just gave out. I came back later, opened the lid, and it had already restarted itself.

**[05:48](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=348s)** Everything in flight, just gone. So the very first thing I did was build a boot command, one overlord boot, and the whole fleet comes straight back up because all the state was sitting in files.

**[05:59](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=359s)** But a machine that can just vanish on you like that, that's when I knew one machine wasn't going to cut it. Every single one of these pointed at the same answer.

**[06:07](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=367s)** So I added machines. Here's the split. The MacBook was carrying everything, heavy coding and my personal projects. So I offloaded it. Long-running coding tasks went to Linux A, short-lived personal projects went to Linux B, both always on.

**[06:21](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=381s)** More resources, the long-running work finally off the laptop, and still one control plane over all of it. But now I've got context on one machine that I need on another.

**[06:31](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=391s)** How do I move it? Git. I commit the context files and push. Then I poke the other machine with tmux send-keys over SSH and tell it to pull. It pulls, the agent there reads the files, and picks up exactly where the first one left off.

**[06:44](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=404s)** Of course, it wasn't that clean. When two machines point at the same directory and both change it, you get conflicts. The same context quietly diverged. So I separated it.

**[06:53](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=413s)** Per machine directories for machine-specific state, and the shared stuff only changes through a pull request. It's boring, but boring is what stops the two machines from silently disagreeing. Then the gateway came back to bite me.

**[07:07](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=427s)** I now had one on every machine, so I was checking multiple inboxes again, so I collapsed them. Every machine sends its review requests over SSH into one main gateway, and that main one lives on an always-on Linux box.

**[07:21](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=441s)** Because remember, the Mac sleeps. Your one point of control can't be a thing that falls asleep. And then my absolute favorite failure of the whole project. I was developing across all of these, bouncing back and forth, and at one point, I went looking for a feature I'd built, and I genuinely could not remember which machine I'd built

**[07:39](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=459s)** it on. And that's when it clicked. I need one place to route from. So Discord became my single router. One bot per machine, Mac, Linux A, Linux B. My phone is now the remote control for the entire fleet.

**[07:53](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=473s)** So where am I now? Honestly, with a pile of things I've not solved. Four of them, consistency across machines, abstracting away the local only tools that are still stuck on my Mac, the MCP servers, the browser, secure credential handoff between instances, and resource management.

**[08:09](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=489s)** I really want to stop being the one who decides what runs where. And when I lined those four up, I realized these aren't new questions at all. An agent should just declare what it needs, not where it runs.

**[08:20](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=500s)** Above it sits the orchestrator, the review gate, the logical hierarchy. Below it, compute, secrets, tools. A scheduler places it, and the machines just disappear underneath. These are the exact questions Kubernetes already answers.

**[08:35](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=515s)** So that's where I'm headed. I'm not going to reinvent compute, secrets, and tools. Kubernetes already nailed those. I'm stacking them underneath and building my orchestration manager on top, task orchestration, review flow, context management.

**[08:49](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=529s)** Reuse what exists, build the new part on top. And that's the honest state of it. One machine, I solved. Across machines, still rough, still building. If you're running agents at any kind of scale, I'd genuinely love to compare notes because this is the part nobody has figured out yet.

**[09:05](https://www.youtube.com/watch?v=4kYl2_mqmnQ&t=545s)** I'm on LinkedIn and on X. Links are in the description. Thank you so much.
