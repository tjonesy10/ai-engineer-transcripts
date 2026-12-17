---
title: "Hard Won Lessons from Building Effective AI Coding Agents – Nik Pash, Cline"
video_id: "I8fs4omN1no"
url: "https://www.youtube.com/watch?v=I8fs4omN1no"
upload_date: "2025-12-12"
date_precision: "exact"
duration: "14:18"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2234
---

# Hard Won Lessons from Building Effective AI Coding Agents – Nik Pash, Cline

[Watch on YouTube](https://www.youtube.com/watch?v=I8fs4omN1no) · uploaded 2025-12-12 · 14:18 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/I8fs4omN1no-hard-won-lessons-from-building-effective-ai))

## Transcript

**[00:00](https://www.youtube.com/watch?v=I8fs4omN1no&t=0s)** [upbeat music] Wow.

**[00:21](https://www.youtube.com/watch?v=I8fs4omN1no&t=21s)** It's wild to be on the same stage as so many people I've drawn inspiration from. Let's dive into it. My name's Nik. I'm the head of AI at Cline, and today I'm gonna share some lessons we learned along the way.

**[00:34](https://www.youtube.com/watch?v=I8fs4omN1no&t=34s)** So let's start with the bitter truth. For years, we compensated for weak models by building clever scaffolds around them. All kinds of clever ideas like RAG, indexing systems, search trees, tool calling scaffolds, all this was invented to cope with weaker models, and frontier models simply bulldoze those abstractions now.

**[00:57](https://www.youtube.com/watch?v=I8fs4omN1no&t=57s)** You don't really need your scaffolding anymore. Your sc- your scaffolding just gets in the way of these models. And the question really isn't how fancy is your agent stack.

**[01:07](https://www.youtube.com/watch?v=I8fs4omN1no&t=67s)** Increasingly, it's how strong is the model driving it.

**[01:11](https://www.youtube.com/watch?v=I8fs4omN1no&t=71s)** And the lesson here is relentless. Um, a perfect example of what I'm talking about is Gemini 3.0 released this week, and it immediately dominated Terminal-Bench leaderboards with no agentic harness supporting it at all.

**[01:26](https://www.youtube.com/watch?v=I8fs4omN1no&t=86s)** In this chart, you can see Gemini 3.0 on Terminus scored better than the vast majority of model agent combinations in the world, all out of the box. And what's remarkable is that Terminus is designed to be an unopinionated, generic, stripped-down harness, and it has no graph search, no RAG, no indexing, just, "Here's a terminal.

**[01:46](https://www.youtube.com/watch?v=I8fs4omN1no&t=106s)** Go figure it out," and it crushes. The whole point of Terminus is that it has no clever tool calling, no context engineering features. So the takeaway here is that capability beats scaffolding.

**[01:59](https://www.youtube.com/watch?v=I8fs4omN1no&t=119s)** If you get out of the model's way, it will perform just fine.

**[02:03](https://www.youtube.com/watch?v=I8fs4omN1no&t=123s)** So really what I'm driving at, and the key takeaway from this whole talk is, if you're building agents, just relax. Cool it with all your clever engineering tricks. Stop overthinking it.

**[02:16](https://www.youtube.com/watch?v=I8fs4omN1no&t=136s)** That's it. That's the lesson. And another point on this, kind of like an aside, is, I don't know about you guys, but we're all on Twitter. I'm on Twitter.

**[02:28](https://www.youtube.com/watch?v=I8fs4omN1no&t=148s)** And at this point, I just think talking about these, like, clever little context tricks and, and hacks is a little played out. Like, at this point, I'm straight up tired of seeing some of this stuff.

**[02:41](https://www.youtube.com/watch?v=I8fs4omN1no&t=161s)** And, like, I get it, it's free engagement, and we all, you know, indulge in it a little bit. But personally, I think there's not really much signal there. So if you want the full playbook for building an effective coding agent, like the playbook's right here.

**[02:57](https://www.youtube.com/watch?v=I8fs4omN1no&t=177s)** It's up on the screen. Um, there was really some novelty talking about it like months ago, but at this point, in my opinion, it's been done to death. And we've been in this...

**[03:06](https://www.youtube.com/watch?v=I8fs4omN1no&t=186s)** You know, we're model agnostic at Cline. We support all the models. Every two weeks, there's a new big model release going out, and we've basically come down to the same playbook of supporting each model as it comes out.

**[03:19](https://www.youtube.com/watch?v=I8fs4omN1no&t=199s)** So I'm sure everyone here knows how to tune an agent from Sonnet 4 to Sonnet 4.5, from Gemini 2.5 to Gemini 3, and GPT-5 to GP- GPT-5.1. I feel like this entire conversation is a little played out, so I'm not really even gonna cover this in depth because the tweaks here are trivial and the gains are marginal.

**[03:43](https://www.youtube.com/watch?v=I8fs4omN1no&t=223s)** So what I really wanna talk about is something that's not actually given a lot of attention, and it's the real bottleneck. And the real bottleneck is that you can build the cleanest agent in the world, but that doesn't improve model capability by even one percent.

**[03:59](https://www.youtube.com/watch?v=I8fs4omN1no&t=239s)** Models only get better when labs train on something hard. And benchmarks, not agent cleverness, not all your clever engineering techniques, not your clever RAG pipelines. It's benchmarks that determine what frontier models learn to do next.

**[04:16](https://www.youtube.com/watch?v=I8fs4omN1no&t=256s)** And models didn't magically get better at tool use.

**[04:21](https://www.youtube.com/watch?v=I8fs4omN1no&t=261s)** They got better because people built RL environments that forced them to practice certain actions, handling failure more, uh, handling failure modes, retrying, and for example, like agents improve only when the model learns inside the right environment.

**[04:36](https://www.youtube.com/watch?v=I8fs4omN1no&t=276s)** Every jump in reasoning we've seen came from a benchmark. Every jump in agent reliability came from an RL environment. So the real questions become: What is a benchmark? How do you turn real-world agentic coding data into an RL environment?

**[04:54](https://www.youtube.com/watch?v=I8fs4omN1no&t=294s)** And what makes a good verifier? How do you detect real difficulty? And how do you train these models to work on the problems that we actually care about as engineers?

**[05:03](https://www.youtube.com/watch?v=I8fs4omN1no&t=303s)** These are the questions that matter for the next frontier.

**[05:07](https://www.youtube.com/watch?v=I8fs4omN1no&t=307s)** So what is a benchmark? A benchmark, put simply, it's an environment. It's a s-- So in our case, it's like a Docker container where you let the agent run wild.

**[05:17](https://www.youtube.com/watch?v=I8fs4omN1no&t=317s)** It's a starting state, which is the snapshot of the code when you started working on a real-world coding task, as well as a starting prompt. And the last thing is a verifier at the end that checks whether an end state is correct or acceptable.

**[05:33](https://www.youtube.com/watch?v=I8fs4omN1no&t=333s)** So how are RL environments different? Well, here's the thing: They're not really different at all. And you might notice this chart is basically the same thing as the previous slide.

**[05:44](https://www.youtube.com/watch?v=I8fs4omN1no&t=344s)** The only real difference, the only distinction here, is how the reward is used. Benchmarks measure models. RL environments improve models. The score doesn't just stop in a leaderboard where you publish the results.

**[05:58](https://www.youtube.com/watch?v=I8fs4omN1no&t=358s)** The score is actually used to update the weights of the policy model.

**[06:03](https://www.youtube.com/watch?v=I8fs4omN1no&t=363s)** So how do you transform real-world coding data into useful RL environments for training?

**[06:12](https://www.youtube.com/watch?v=I8fs4omN1no&t=372s)** At Cline, we created this system called an RL Environments Factory. Looking for a better name there, but that's what we got so far. And the first phase in this pipeline is you get sub-agents, and you have them qualify tasks.

**[06:29](https://www.youtube.com/watch?v=I8fs4omN1no&t=389s)** And these sub-agents, they work in parallel to decide whether or not given tasks are suitable to be turned into RL environments for the purpose of training.

**[06:37](https://www.youtube.com/watch?v=I8fs4omN1no&t=397s)** And the qualification process goes as follows. So you have-- You start with origins, so you have to validate, does the repository actually exist? Is the starting commit accessible? Is it open source?

**[06:49](https://www.youtube.com/watch?v=I8fs4omN1no&t=409s)** The journey where you look at the starting prompts, the other follow-on prompts that the user might have followed up with with the agent, you have to try to understand what was the user actually trying to accomplish, what was the spirit of their task.

**[07:04](https://www.youtube.com/watch?v=I8fs4omN1no&t=424s)** And lastly, it's the outcome. So can we find the actual commits or PRs that fix the problem in real life? Like, did they actually commit the solution to their problem later on in the timeline?

**[07:18](https://www.youtube.com/watch?v=I8fs4omN1no&t=438s)** And we're actively looking for easy disqualifiers as part of this. So things like vibe-coded slop, we don't need another benchmark that tests for, you know, build the Next.js app, uh, from scratch.

**[07:29](https://www.youtube.com/watch?v=I8fs4omN1no&t=449s)** We're looking, we're looking to disqualify trivial tasks that are too easy and tasks that have no reliable start or end states.

**[07:38](https://www.youtube.com/watch?v=I8fs4omN1no&t=458s)** And lastly, what makes a good RL environment good? How do we actually make an RL environment, and what makes a good test or verifier?

**[07:47](https://www.youtube.com/watch?v=I8fs4omN1no&t=467s)** So phase two of this pipeline is building the actual RL environment. So you start out with archeology, where you actually reconstruct both states locally. You pull down the code, you see if you can implement it yourself, reconstruct it, build it, and verify that the bug that the user was referencing and the solution actually exist.

**[08:09](https://www.youtube.com/watch?v=I8fs4omN1no&t=489s)** You document every obstacle and dependency. You containerize it with Docker, removing Git obviously, so agents can't reward hack. And lastly, you define the verifier at the end. And this is where it gets into, like, a little bit of the art of building a good verifier.

**[08:24](https://www.youtube.com/watch?v=I8fs4omN1no&t=504s)** And I wanna talk about this because the analogy that I typically give is a tea kettle. So the-- let's say the user's goal is, "I wanna boil water."

**[08:36](https://www.youtube.com/watch?v=I8fs4omN1no&t=516s)** A really good example of a verifier to test whether or not the water is boiling is a little whistle attachment that goes inside your tea kettle, and the whistle is a pure outcome verification.

**[08:48](https://www.youtube.com/watch?v=I8fs4omN1no&t=528s)** It's an, an example of a pure outcome-driven verifier where the water either reached the boiling point or it didn't. Either it's whistling or it's not. The kettle doesn't care how you achieved it, whether you used a gas stove, an electric induction stove, or a campfire, it just signals the result.

**[09:06](https://www.youtube.com/watch?v=I8fs4omN1no&t=546s)** And in the process of doing this, all these weird, bad tests can emerge. So you might have noticed, like, that the sub-agent might have noticed, like, oh, in the ground truth solution, like, in a previous run, the burner was set to high, so maybe we should be checking for that.

**[09:21](https://www.youtube.com/watch?v=I8fs4omN1no&t=561s)** But we all know that water can boil at a low setting on the burner. Or was it on the front left burner? Has five minutes elapsed? Like, all kinds of weird bad tests.

**[09:30](https://www.youtube.com/watch?v=I8fs4omN1no&t=570s)** And the key point here is don't over-prescribe based on the ground truth. Test for the spirit of the task. Test for the outcome of the task. And the outcome at the end of all of this is a containerized benchmark RL environment for that task.

**[09:48](https://www.youtube.com/watch?v=I8fs4omN1no&t=588s)** Agent work is recorded, so you can see the traces, the trajectory that the agent took to complete the task, and you can reliably score it and verify it. And it's fully portable.

**[09:58](https://www.youtube.com/watch?v=I8fs4omN1no&t=598s)** You can run it on any device. So the path to automation that we've been undertaking as part of this is, can we fully automate the process of converting real-world coding data into RL environments for the purpose of training models?

**[10:16](https://www.youtube.com/watch?v=I8fs4omN1no&t=616s)** And this work largely started out manual, but in the first time, the RL environment was, like, about sixteen hours of my time. And what used to take sixteen hours now takes less than twenty minutes per task.

**[10:29](https://www.youtube.com/watch?v=I8fs4omN1no&t=629s)** And we're building towards a fully automated RL environment factory where the bottleneck shifts from engineering to collecting high-quality tasks. And an interesting kind of point here, the natural endpoint of all this is what if we actually built RL environments?

**[10:45](https://www.youtube.com/watch?v=I8fs4omN1no&t=645s)** And this is, like, a question for everyone in the audience is, what if we built RL environments to test how well agents can actually make RL environments, kinda like a meta benchmark?

**[10:55](https://www.youtube.com/watch?v=I8fs4omN1no&t=655s)** What would hill climbing on that look like? And you can kind of start imagining that as models get really, really good at making their own RL environments to train on based on real-world user data, you kinda complete that loop.

**[11:07](https://www.youtube.com/watch?v=I8fs4omN1no&t=667s)** Something to think about. So okay, um, this next part is the truth nuke, um, also known as Truke. Um,

**[11:19](https://www.youtube.com/watch?v=I8fs4omN1no&t=679s)** an unspoken fact is that we're not alone at Cline building this kind of system. Every major agent lab captures this data. They all do some version of this behind the scenes, but no one really talks about it.

**[11:34](https://www.youtube.com/watch?v=I8fs4omN1no&t=694s)** And I don't even need to name them. If you know, you know, and realistically, you all know. These same companies cite internal benchmarks to justify legacy systems that they spent months maintaining, but curiously, you'll never be able to study or inspect them because they don't publish them openly.

**[11:52](https://www.youtube.com/watch?v=I8fs4omN1no&t=712s)** And this data is so valuable, yet no one shares it. It's the only thing that actually moves the needle.

**[12:00](https://www.youtube.com/watch?v=I8fs4omN1no&t=720s)** And here's the heart of my argument, is by standing between real-world engineers working on real-world tasks and the models, agent labs have a unique role in history. We can build better prompts, we can build better tools, but none of that improves the underlying models.

**[12:16](https://www.youtube.com/watch?v=I8fs4omN1no&t=736s)** We possess the single richest dataset of real engineering work anywhere in the world. Models don't improve without this data, and keeping them closed is slowing down frontier research. So today we're announcing ClineBench.

**[12:32](https://www.youtube.com/watch?v=I8fs4omN1no&t=752s)** This is our attempt to finally create a benchmark that isn't cosplay engineering. It's not write me a server that generates Fibonacci sequences. This is real software development captured and packaged into standardized RL and eval- and eval environments.

**[12:47](https://www.youtube.com/watch?v=I8fs4omN1no&t=767s)** And this is the benchmark that we always wanted someone else to build. No one did, so we're doing it, and anyone can participate. So here's how it works.

**[12:57](https://www.youtube.com/watch?v=I8fs4omN1no&t=777s)** The whole thing is open source. There's no secret sauce, no locked away datasets. You can openly run it yourself and inspect it to see how it works. Anyone can use these environments for SFT, RL, evals, whatever.

**[13:11](https://www.youtube.com/watch?v=I8fs4omN1no&t=791s)** The point is, is to just give the entire ecosystem a real substrate to measure and improve models on, not just LeetCode puzzles. And this only works if the community contributes.

**[13:22](https://www.youtube.com/watch?v=I8fs4omN1no&t=802s)** And the good news is you don't actually need to do anything special. Just work on your open source project with the Cline provider turned on and opt into the ClineBench initiative.

**[13:31](https://www.youtube.com/watch?v=I8fs4omN1no&t=811s)** If a frontier model gets stuck and you step in to fix it, that's actually a ideal task for-- to be a candidate for a benchmark, and that's it. Just use the Cline provider, see where the model struggles, and we'll pick it up and introduce it into this open source benchmark.

**[13:51](https://www.youtube.com/watch?v=I8fs4omN1no&t=831s)** So ClineBench will always remain free, fully open source, and freely accessible. [upbeat music]

**[13:57](https://www.youtube.com/watch?v=I8fs4omN1no&t=837s)** Thank you, all. If you want to contribute- [audience applauding]

**[14:00](https://www.youtube.com/watch?v=I8fs4omN1no&t=840s)** Thank you. [upbeat music]
