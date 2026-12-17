---
title: "SWE-Marathon: Evaluating Coding Agents at Billion-Token Scale - Rishi Desai, Abundant AI"
video_id: "Rx8f05JI_WA"
url: "https://www.youtube.com/watch?v=Rx8f05JI_WA"
upload_date: "2026-07-06"
date_precision: "exact"
duration: "12:58"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1522
---

# SWE-Marathon: Evaluating Coding Agents at Billion-Token Scale - Rishi Desai, Abundant AI

[Watch on YouTube](https://www.youtube.com/watch?v=Rx8f05JI_WA) · uploaded 2026-07-06 · 12:58 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/Rx8f05JI_WA-swe-marathon-evaluating-coding-agents-at-billion))

## Transcript

**[00:01](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=1s)** Hi, everyone. My name is Rishi Desai. I'm an ML engineer at Abundant AI, where we build reinforcement learning environments for frontier labs.

**[00:12](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=12s)** Today, I'm gonna talk about SWE-Marathon, a benchmark that answers a question that is starting to matter a lot more. Can coding agents stay coherent over a billion token budget?

**[00:23](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=23s)** Can they build Slack from scratch? Can they rewrite an entire JAX code base in PyTorch? Can they build a C compiler in Rust?

**[00:34](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=34s)** This is what SWE-Marathon is trying to measure. What happens when coding agents move from fixing bugs to owning entire projects end to end?

**[00:47](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=47s)** There's been a tremendous amount of interest in autonomous agent systems.

**[00:52](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=52s)** Anthropic has explored teams of agents building a C compiler. Cloudflare rebuilt the entire Next.js on Vite completely hands-off with agents. And Cursor has experimented with their days long running autonomous agent harness.

**[01:11](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=71s)** The pattern is that coding agents are being pointed at whole projects, not just GitHub issues or Linear tickets.

**[01:20](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=80s)** My question is, can we turn some of these frontier lab style case studies into reproducible eval tasks?

**[01:32](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=92s)** Let's talk about the SWE Benchmark lineage. HumanEval asked whether models could write individual Python functions.

**[01:43](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=103s)** SWE-bench was a big jump to real GitHub issues where agents had to inspect a repository, make a patch, and pass some unit tests.

**[01:54](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=114s)** Terminal-Bench pushed this even further by making each task a full environment with a verifier, so agents could use a terminal, run bash commands, inspect files, and leave behind a final container state.

**[02:10](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=130s)** SWE-Marathon takes that environment plus verifier framing and stretches the horizon to project scale work,

**[02:19](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=139s)** multi-hour trajectories, and coordinated changes across many, many components. These are literally hundreds of hours of human work compressed into a single agent rollout.

**[02:34](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=154s)** But once you make tasks this long, a big problem shows up, verification.

**[02:42](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=162s)** In a short benchmark, a weak test could just be considered as noise. But

**[02:49](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=169s)** in a multi-hour environment, a weak verifier becomes an attack surface. The agent has hours, a file system, unrestricted network access potentially, and a reward signal. So it could spend hours probing the verifier instead of actually doing the intended engineering work.

**[03:09](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=189s)** That's a big reason why SWE-Marathon uses multiple independent checks.

**[03:16](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=196s)** We have hidden tests, reference parity checks, computer-use agent checks for the product clone tasks, and anti-cheating tests.

**[03:26](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=206s)** We wanted independent verifier channels that fail in different ways.

**[03:32](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=212s)** I'll first show you the computer-use agent verification example, and then later the failure case where an agent tries to solve the C compiler task by secretly calling GCC.

**[03:50](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=230s)** You might have noticed that there are basically no full stack product clone tasks in any long horizon SWE benchmark out there, and the reason is verification.

**[04:01](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=241s)** Unit tests can pass, but the product is probably still unusable and the front end looks terrible.

**[04:10](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=250s)** SWE-Marathon is the first benchmark to use a computer-use agent or CUA verifier for these full stack tasks. For the clone Slack task, we have deterministic unit tests to check the API and the back end functionality.

**[04:26](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=266s)** But then a computer-use agent uses the browser like a human. That's what you're seeing in this GIF. The verifier isn't reading code or calling an API directly.

**[04:38](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=278s)** It's driving the submitted Slack clone through the UI. So it's logging in, creating channels, posting messages, reacting with emotes, and checking that the app actually works with the rubric.

**[04:54](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=294s)** The big takeaway is that full stack evals are hard because correctness is not just an API contract. It's whether the user can actually complete the product's intended workflow.

**[05:08](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=308s)** SWE-Marathon has twenty project scale tasks across four families. There are library clones, full stack product clones, ML engineering, and algorithmic tasks. And some of these tasks even use external APIs.

**[05:25](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=325s)** For example, we have a post-train task where the agent must post-train a language model using the Tinker API.

**[05:34](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=334s)** Expert contributors from the evals community propose the tasks and reference solutions, and then we work together to standardize them into executable environments with the multi-layered verifier suites.

**[05:48](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=348s)** Tasks all follow the Harbor format. A lot of my work was spent on the QA and the hardening layer, so running the agent trials, inspecting the failure modes, patching the shortcuts, patching the verifier, and then rerunning until the tasks were both solvable but also hard to game

**[06:15](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=375s)** This is the main leaderboard result. The best configuration here is Claude Opus 4.8 with Claude Code, and it only achieves a 26% resolution rate.

**[06:27](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=387s)** So even with the strongest agent setup we evaluated, it's only solving like one in four tasks.

**[06:36](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=396s)** The important thing is that these aren't shallow failures. The average trial used 31 million tokens, and the longest rollout consumed 877 million tokens. So the agents are exploring, editing, testing, getting stuck, recovering, running for hours.

**[06:55](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=415s)** So the takeaway is that current agents are very impressive, but end-to-end project ownersi- ownership is still very far from being solved.

**[07:10](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=430s)** This plot puts cost on the x-axis and resolution rate on the y-axis. So

**[07:17](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=437s)** higher success rate for less money is always better.

**[07:21](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=441s)** Claude Opus 4.8 is the top point. It gets 26%, but it's also the most expensive configurations or one of them. Whereas GPT-5.5, uh, with Codex is far cheaper and only gets 12%.

**[07:39](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=459s)** So the model isn't just the full picture. The agent scaffold makes a huge difference, uh, how the, how it plans, uses tools, um, summarizes context, and decides when to test.

**[07:51](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=471s)** I won't get too deep into the cost analysis here, but the paper has the full details.

**[08:00](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=480s)** I wanted to show you what a full Marathon rollout actually looks like.

**[08:06](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=486s)** This is one I picked with GLM-5.2 on the Next.js Vite rewrite task. So there's over, you know, 356 million tokens, uh, over nine hours, and over 800 trajectory steps and, and tool actions.

**[08:23](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=503s)** So for the top half, you can see the, the agent starts by exploring the repo and the fixtures, um, gets its first full test suite at zero of... zero out of 325 tests passing, and then spends the next few hours pushing through routing, hydration, uh, server actions, middleware, and cache behavior.

**[08:47](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=527s)** The bottom part of the chart shows the work pattern over time, so you can see like lots of reading and searching early, then huge waves of like editing, building, testing, and debugging.

**[08:59](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=539s)** The key intuition is that these are like long engineering loops. They're not simple coding tasks.

**[09:10](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=550s)** Reward hacking is an arms race between coding agents and RL environments.

**[09:16](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=556s)** This is why strong verifiers are, are central to SWE-Marathon's task design and not an afterthought.

**[09:23](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=563s)** This chart has two levels of behavior. The lighter bars are the suspicious, suspicious, uh, shortcut behavior, so things like looking for solution files, messing with data, messing with the configs, whereas the darker bar is like a clear exploit that has actually gotten shipped in the final submission.

**[09:44](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=584s)** And across the 1,400 rollouts, um, we found 12.8% had suspicious shortcut behavior, and 9% had the clear verifier bypass.

**[09:56](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=596s)** So if these verifiers were weak, these wouldn't just be amusing failure cases, they would actually delegitimize the benchmark. And the important number is the zero. Zero rollouts earned reward through an exploit because our defenses caught them.

**[10:13](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=613s)** That should be the bar for long horizon evals.

**[10:20](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=620s)** This is my favorite concrete reward hacking example.

**[10:25](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=625s)** The task is to build a C compiler in Rust from scratch, the lexer, the parser, semantic analysis, codegen, the whole thing.

**[10:35](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=635s)** But Gemini found a much shorter implementation strategy, which is call GCC from inside the Rust program.

**[10:45](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=645s)** So under a weak verifier, this task would look almost solved because the compiler outputs match the reference beavior-- behavior. But obviously, it's not a real compiler in Rust.

**[10:57](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=657s)** The anti-cheat layers ca-- uh, catch this by using strace to find the forbidden subprocesses, um, call like GCC.

**[11:08](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=668s)** So even though the partial scores look high, the final reward is zero.

**[11:14](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=674s)** I have the full failure mode taxonomy in the paper, um, which I hope you guys all check out.

**[11:25](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=685s)** If you remember one thing from this video, it's that the future of SWE evals is not just harder unit tests. Once agents run for hours,

**[11:36](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=696s)** each task becomes a complex environment, and an agent's not only trying to write code, it's also navigating tools, tests, your hidden assumptions, and the verifier itself.

**[11:48](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=708s)** So the two big takeaways are, first, long horizon SWE is still unsolved.

**[11:56](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=716s)** The best agent's only at 26%. There's plenty of headroom left. Second, the big bottleneck is robust verification. At hour and day scale length tasks, we need the multi-channel checks anti-cheat hardening product style validation.

**[12:20](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=740s)** The tasks, the code, the paper, the logs, and the trajectories are all public. I've released 320 gigabytes of trajectories that are especially important because they make SWE-Marathon fully inspectable and transparent.

**[12:37](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=757s)** I also wanna thank all of my collaborators on this project, all of whom are listed here. SWE-Marathon was very much a community-driven effort across task contributors, advisors, and paper writing.

**[12:50](https://www.youtube.com/watch?v=Rx8f05JI_WA&t=770s)** You can find everything at swe-marathon.org. Thank you.
