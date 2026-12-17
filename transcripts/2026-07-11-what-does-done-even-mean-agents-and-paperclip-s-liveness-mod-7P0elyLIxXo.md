---
title: "What Does Done Even Mean? Agents and Paperclip's Liveness Model - Dotta, Paperclip"
video_id: "7P0elyLIxXo"
url: "https://www.youtube.com/watch?v=7P0elyLIxXo"
upload_date: "2026-07-11"
date_precision: "exact"
duration: "7:14"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1319
---

# What Does Done Even Mean? Agents and Paperclip's Liveness Model - Dotta, Paperclip

[Watch on YouTube](https://www.youtube.com/watch?v=7P0elyLIxXo) · uploaded 2026-07-11 · 7:14 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/7P0elyLIxXo-what-does-done-even-mean-agents-paperclips))

## Transcript

**[00:00](https://www.youtube.com/watch?v=7P0elyLIxXo&t=0s)** An agent opens a pull request. It passes the tests. It updates the documentation. It closes the issue and comments, "Looks done to me." But is it actually done? Is it done enough to merge?

**[00:11](https://www.youtube.com/watch?v=7P0elyLIxXo&t=11s)** Is it done enough to deploy? Is it done enough to announce to your customers? These are fundamentally different operational claims, and most agent systems just flatten it to a single green check mark.

**[00:21](https://www.youtube.com/watch?v=7P0elyLIxXo&t=21s)** I'm Dotta, I'm the creator of Paperclip, and I'm gonna give you some hard-earned lessons that we've learned in creating Paperclip's liveness model. What does done even mean? Here's the thing, programming is solved, and agents can now produce more code and documentation faster than any human can ever verify.

**[00:39](https://www.youtube.com/watch?v=7P0elyLIxXo&t=39s)** And this actually gives us a new failure mode, is that agents can actually create more work than humans have time to verify. And so we need a way to verify that our agents are done more than just letting them check a checkbox.

**[00:50](https://www.youtube.com/watch?v=7P0elyLIxXo&t=50s)** Done doesn't mean that an agent just changed the status of a task being done. Saying that something is done is actually a bundle of claims. You're saying that an artifact was produced, that you have evidence that the c- task is actually complete, and you have a rubric in which you can verify against.

**[01:07](https://www.youtube.com/watch?v=7P0elyLIxXo&t=67s)** You know e- exactly who the owner is for the next step, and you know exactly what the next step is.

**[01:14](https://www.youtube.com/watch?v=7P0elyLIxXo&t=74s)** There's different levels to how done something is. The producer might claim something is complete, but you need to have a reviewer, another party that looks at it and finds no obvious issues.

**[01:23](https://www.youtube.com/watch?v=7P0elyLIxXo&t=83s)** You wanna verify and make sure that the evidence actually meets a specified standard. You wanna make sure that a person who is authorized to approve it actually approves that the work is done.

**[01:34](https://www.youtube.com/watch?v=7P0elyLIxXo&t=94s)** And you wanna make sure that there's somebody who actually stands behind the decision, and ideally what you want is that the outcome has actually survived real world conditions. Because exhaustive human verification fails at high volume.

**[01:49](https://www.youtube.com/watch?v=7P0elyLIxXo&t=109s)** You might be able to verify a few tasks per day, but essentially if you have humans verifying all the tasks and they have to sign off on it, you...

**[02:00](https://www.youtube.com/watch?v=7P0elyLIxXo&t=120s)** eventually what you just get is a form of verification theater. What you need is a protocol for defining how tasks actually progress through a system. You wanna make sure that tasks are always kept moving, but they don't get stuck into invalid states.

**[02:16](https://www.youtube.com/watch?v=7P0elyLIxXo&t=136s)** You need a control plane that actually has the execution of the tasks being tied to specific contracts and constraints about what the system will do and what agents it will hand off your next task to.

**[02:30](https://www.youtube.com/watch?v=7P0elyLIxXo&t=150s)** Because really what you're trying to play against is this idea around keeping work moving, but also having it verified. When a task has been reviewed by a human, you get the assurance that it's correct, but having a human verify it means that the task is dead in its tracks.

**[02:46](https://www.youtube.com/watch?v=7P0elyLIxXo&t=166s)** You also wanna keep liveness. Liveness means that the work is continuing with no blockers. And you're always trying to keep these two things in balance. If you have tasks that are completely alive with no approvals, then what you get is this classic AI slop, because you're producing a lot of things with kind of no quality control, and

**[03:05](https://www.youtube.com/watch?v=7P0elyLIxXo&t=185s)** it's worse than creating nothing after a long period of time. But if you have pure review, um, then you have this enormous review queue where humans can't actually review it by hand anyway.

**[03:17](https://www.youtube.com/watch?v=7P0elyLIxXo&t=197s)** These agents will be creating far more than you can ever actually review, and so we have to find a way to tease apart the bundle of claims that are involved in saying a task is done.

**[03:27](https://www.youtube.com/watch?v=7P0elyLIxXo&t=207s)** With Paperclip, we have a number of mechanisms to keep this going. You might think that you can easily just write a for loop over your task manager and have your agents work, but quickly you'll find that falls apart.

**[03:39](https://www.youtube.com/watch?v=7P0elyLIxXo&t=219s)** As soon as you start integrating task dependency trees, blockers, multiple agents, idempotent checkouts, like l- locks on checkouts, you find that this tension between liveness and verification actually gets quite complicated.

**[03:55](https://www.youtube.com/watch?v=7P0elyLIxXo&t=235s)** There's really three invariants that are extremely important when you're thinking about what you want out of a control plane for your agentic work. You wanna ensure that productive work continues, you wanna make sure that only real blockers stop work, and you wanna make sure that infinite loops are bounded.

**[04:11](https://www.youtube.com/watch?v=7P0elyLIxXo&t=251s)** In Paperclip, we have built a number of mechanisms to deal with this problem. So for example, every time you have a task, there's clear transitions to what the next state could be.

**[04:23](https://www.youtube.com/watch?v=7P0elyLIxXo&t=263s)** We have first class blockers between tasks, and the control plane enforces those blockers. We have moments of interactive human approval where human choices leave an audit trail. You can set reviewers and approvers on tasks explicitly, meaning when this task completes, another agent can review it.

**[04:41](https://www.youtube.com/watch?v=7P0elyLIxXo&t=281s)** We also have the idea of watchdogs, which is this maximizer mode, which says, um, "Try as hard as you can to make sure that this happens." When you have a watchdog, it's another agent, um, who is given a goal, and it enforces that all of your agents continue to work until that goal has been achieved.

**[04:58](https://www.youtube.com/watch?v=7P0elyLIxXo&t=298s)** The important thing here is that the watchdog within Paperclip is harness agnostic. You can use it with Pi, OpenClaw, Hermes, Claude Code, Codex. Whatever you're using, you have one consistent interface for ensuring that goal is complete.

**[05:15](https://www.youtube.com/watch?v=7P0elyLIxXo&t=315s)** So one of the best pieces of advice we have is that you stop treating done as a Boolean and treat it more like an object. This isn't specific to Paperclip, it's just advice on how you think about what is done.

**[05:27](https://www.youtube.com/watch?v=7P0elyLIxXo&t=327s)** Humans automatically paper over these details, but when we're building agentic systems, it's important that your agents can distinguish between the different pieces of what they're claiming when they say something is done, the artifact that they're saying is complete, the scope, the rubric or the standard, the evidence that it's done, who verified the work, who has the authority

**[05:45](https://www.youtube.com/watch?v=7P0elyLIxXo&t=345s)** to sign off on the work, and what risk might be left, and really, what's the next action going to be? So you wanna make sure that when you define done, it's not just a checkbox.

**[05:56](https://www.youtube.com/watch?v=7P0elyLIxXo&t=356s)** So if you wanna get a hundred times more work done, you should steal this checklist. You need to define exactly what does done mean for this task. You definitely wanna separate the verifier from the author.

**[06:08](https://www.youtube.com/watch?v=7P0elyLIxXo&t=368s)** Often this means you're using a different model. So if you're coding using Claude, have Codex verify. You wanna ask your agents to provide evidence. Don't just ask them to say, "Is this done?"

**[06:19](https://www.youtube.com/watch?v=7P0elyLIxXo&t=379s)** But give them the tools they need to verify that the work is done. Write the code to have the custom browser harness. Write the code to take the screenshots.

**[06:27](https://www.youtube.com/watch?v=7P0elyLIxXo&t=387s)** Make sure they have access to a browser. Make sure that they have custom agent hooks or custom agent tooling to actually run through and click the buttons and try it out themselves and verify that the work is truly done.

**[06:40](https://www.youtube.com/watch?v=7P0elyLIxXo&t=400s)** Make sure you have a clear chain of custody, that every agent knows that as soon as they're done, who they're supposed to give the work to next. It can be easy to just fire off a single line instruction and vibe with whatever comes back, but if you have serious work that you're accountable for, it's very important that

**[06:58](https://www.youtube.com/watch?v=7P0elyLIxXo&t=418s)** you define what done really means in as much detail as possible, and that you have a structure for your agents so that way they can verify that all of the claims that are involved with something being done are actually met.

**[07:11](https://www.youtube.com/watch?v=7P0elyLIxXo&t=431s)** Thank you.
