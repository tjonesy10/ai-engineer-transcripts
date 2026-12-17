---
title: "CI/CD Is Dead, Agents Need Continuous Compute and Computers — Hugo Santos and Madison Faulkner"
video_id: "VktrqzQgytY"
url: "https://www.youtube.com/watch?v=VktrqzQgytY"
upload_date: "2026-05-13"
date_precision: "exact"
duration: "18:37"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3092
---

# CI/CD Is Dead, Agents Need Continuous Compute and Computers — Hugo Santos and Madison Faulkner

[Watch on YouTube](https://www.youtube.com/watch?v=VktrqzQgytY) · uploaded 2026-05-13 · 18:37 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/VktrqzQgytY-ci-cd-is-dead-agents-need-continuous))

## Transcript

**[00:00](https://www.youtube.com/watch?v=VktrqzQgytY&t=0s)** [upbeat music] All right.

**[00:16](https://www.youtube.com/watch?v=VktrqzQgytY&t=16s)** Can you all hear me?

**[00:17](https://www.youtube.com/watch?v=VktrqzQgytY&t=17s)** Yes.

**[00:18](https://www.youtube.com/watch?v=VktrqzQgytY&t=18s)** Great. There we go. All right. Well, we're only thirty-five to forty minutes late, but thank you for sticking around. [chuckles] Um, we're gonna talk about why CI/CD is dead, and we're gonna propose that continuous compute is gonna be the next thing.

**[00:38](https://www.youtube.com/watch?v=VktrqzQgytY&t=38s)** Maybe. All right. So just quick introduction. We're gonna have two speakers. One's already-- one's getting mic'd up. Um, my name's Madison, and I'm a partner at NEA investing in technology.

**[00:52](https://www.youtube.com/watch?v=VktrqzQgytY&t=52s)** Uh, I do focus in infra and dev tools, and I formerly used to be a Meta AI researcher. Uh, so I used to lead data and AI teams. I got really frustrated by the state of infrastructure, and so I jumped into venture to do something about it from the top down.

**[01:07](https://www.youtube.com/watch?v=VktrqzQgytY&t=67s)** And then I'm also gonna, uh, introduce on behalf of my, uh, partner here, Hugo Santos. So he's the CEO of Namespace, which is building high-performance compute infrastructure, and at this point, what we believe is going to eclipse the new CI/CD wave.

**[01:22](https://www.youtube.com/watch?v=VktrqzQgytY&t=82s)** He also formerly led microservices at Google.

**[01:26](https://www.youtube.com/watch?v=VktrqzQgytY&t=86s)** Yeah. Uh, great to be here with you folks.

**[01:28](https://www.youtube.com/watch?v=VktrqzQgytY&t=88s)** So we're gonna talk about why agentic software is breaking traditional CI/CD.

**[01:34](https://www.youtube.com/watch?v=VktrqzQgytY&t=94s)** Obviously, we're not gonna get through this today, but [chuckles] the point is, on the left side, what started off in, in agentic software was really monolithic agents. Uh, we were really using the LLM as one engine.

**[01:48](https://www.youtube.com/watch?v=VktrqzQgytY&t=108s)** But now we're moving into the right side, which is microservices, uh, with agents, and that's how we really need to think about software development in an agentic world.

**[01:59](https://www.youtube.com/watch?v=VktrqzQgytY&t=119s)** So the life cycle, um, is very fragmented. This is quite a mess, right? We've, we've really kind of brought together all these traditional CI/CD systems, build, test, deploy, DevOps, um, but we also now have new IDEs, we have autonomous agentic engineering solutions, um, and then we have our traditional DevOps in the middle, which we believe is really

**[02:20](https://www.youtube.com/watch?v=VktrqzQgytY&t=140s)** going to innovate in the next year. So let's explain why we think it's dead. So first, how does CI/CD pipelines work today? Well, we all know, human developers are currently submitting one, maybe a, maybe a couple of diffs when they're just writing it themselves, and those PRs then take your colleagues a bunch of time to review.

**[02:41](https://www.youtube.com/watch?v=VktrqzQgytY&t=161s)** Then you have to go through GitHub Actions and run, build, test, and deploy steps. And then finally, you're addressing this failed test case, and maybe you're iterating on the diff.

**[02:49](https://www.youtube.com/watch?v=VktrqzQgytY&t=169s)** So in that, in that scenario, it was really, uh, just one or two a week. So now, how do we think of this at agent scale? You've got agents using the exact same systems, but they have, you know, N number of PRs, maybe N number of repos.

**[03:05](https://www.youtube.com/watch?v=VktrqzQgytY&t=185s)** Still takes a similar amount of time to verify, unless you're using review bots, which gets a little crazy. Um, and then we correct those failed cases just like we did in the p-past scenario.

**[03:16](https://www.youtube.com/watch?v=VktrqzQgytY&t=196s)** So what ends up happening? With a human, pretty predictable. Um, and you've got local caches, which are often warm. With an agent, this starts to get really complicated. You have thousands of short-lived branches.

**[03:29](https://www.youtube.com/watch?v=VktrqzQgytY&t=209s)** It's all trying to pull the same code base in a few different directions. You start to get to a point where merging all these different versions together is really impossible, and that is where we start to have a huge problem.

**[03:43](https://www.youtube.com/watch?v=VktrqzQgytY&t=223s)** So let's look at, in real time, GitHub activity has gotten absolutely crazy. The white line here is the actual number of commits in the last couple of months, and then the number of, uh, lines added versus deleted.

**[03:56](https://www.youtube.com/watch?v=VktrqzQgytY&t=236s)** I mean, this is just an unbelievable spike.

**[04:01](https://www.youtube.com/watch?v=VktrqzQgytY&t=241s)** So how do we start with replacing CI/CD? Well, the starting point should be at the acceleration. So obviously, right now, I know a lot of you are struggling with very slow build, test, and deploy times for your CI/CD solutions.

**[04:16](https://www.youtube.com/watch?v=VktrqzQgytY&t=256s)** This is a very common problem. Um, but where we're headed is being able to first speed that up by inserting over the existing GitHub Actions and other, um, underlying infrastructure for CI/CD.

**[04:30](https://www.youtube.com/watch?v=VktrqzQgytY&t=270s)** So that cache is really gonna become the orchestration layer in this scenario, and this is really critical to do through a hardware and software co-design.

**[04:41](https://www.youtube.com/watch?v=VktrqzQgytY&t=281s)** So what does this start to look like, and how does this start to e-eclipse previous CI/CD? So first, we have our intake, um, which requires ingress shaping and rate limiting.

**[04:54](https://www.youtube.com/watch?v=VktrqzQgytY&t=294s)** Then we move to our cache, and this is the next big step. Um, how do we think about orchestrating and making sure we're routing to the right infrastructure? Uh, from there we can even move into agentic identity for software and thinking about, uh, retries at scale.

**[05:13](https://www.youtube.com/watch?v=VktrqzQgytY&t=313s)** And then if you don't believe me, let's ask the experts. So Mitchell Hashimoto, one of, you know, the, the, uh, coolest DevRel at scale, he's also the former founder of HashiCorp, uh, wrote exactly what he would do to fix GitHub today.

**[05:29](https://www.youtube.com/watch?v=VktrqzQgytY&t=329s)** And a lot of this, uh, has to do with even shutting down Copilot, thinking about how do you actually just evolve GitHub to be first in the cloud era, but second, um, actually really enabling, um, inference at scale.

**[05:43](https://www.youtube.com/watch?v=VktrqzQgytY&t=343s)** And then we've got a number of other data points on the left-hand side, um, that we need to be able to serve AI and agentic users first, um, or we die. [chuckles]

**[05:54](https://www.youtube.com/watch?v=VktrqzQgytY&t=354s)** And thinking about friendly code storage, uh, solutions that may also help. So there, there's a lot of frustration around existing CI/CD, but this is really just the starting point.

**[06:04](https://www.youtube.com/watch?v=VktrqzQgytY&t=364s)** We've only just started to see agentic software take over. So now I'm gonna pass it to Hugo to talk more about what a real solution could look like.

**[06:11](https://www.youtube.com/watch?v=VktrqzQgytY&t=371s)** Yeah. So, um, I'm fortunate, and me and my team, we, we spend a lot of time with companies today that are going from how traditional CI/CD look like into how we think it's going to look at-- into the future.

**[06:25](https://www.youtube.com/watch?v=VktrqzQgytY&t=385s)** And, uh, giving a little bit of a hint, it's, it's agents all the way down.

**[06:30](https://www.youtube.com/watch?v=VktrqzQgytY&t=390s)** So we work with, with companies like fal and, uh, Zed and Ramp and many others that are really at the forefront of, uh, everything around development. And you, you probably recognize yourselves, uh, in between these two, um, bits where, uh, up to six months, humans were writing all the code very slowly, uh, and some of them actually

**[06:51](https://www.youtube.com/watch?v=VktrqzQgytY&t=411s)** fairly quickly, but in hindsight, fairly s- slowly. We package, uh, all these changes in PRs. We do validation as part of those PRs. And, uh, behind the scenes, um, the machines are a little bit slow, but all of that is hidden behind the human latency.

**[07:07](https://www.youtube.com/watch?v=VktrqzQgytY&t=427s)** And, uh, many of you might already be seeing a bit of what's happening today, where code generation is very cheap, work is much more continuous, and, and that kind of forces the validation to go into the inner loop.

**[07:19](https://www.youtube.com/watch?v=VktrqzQgytY&t=439s)** It's okay. Um, so what you might not realize is up to this point, uh, you as a human, you are the agent. Uh, you have a stop of mind, "Here's what I'm trying to accomplish, and then I'm going through all of these phases."

**[07:36](https://www.youtube.com/watch?v=VktrqzQgytY&t=456s)** Uh, okay, I start the pull request. Uh, the pull request within your team says, "Well, you didn't quite follow the right format, so go back to the beginning." You're in a loop.

**[07:47](https://www.youtube.com/watch?v=VktrqzQgytY&t=467s)** Uh, now your changes, uh, are in the PR. The tests are running, they fail. You need to go and change something in the code. You're back to the loop.

**[07:56](https://www.youtube.com/watch?v=VktrqzQgytY&t=476s)** Uh, a human reviewer comes back and says, "Well, you know, you didn't quite use the right API. Please go and change it." You're back in the loop. And then when you go and get your code, you're, you're finally done, and you go and merge it, uh, the merge queue says, "Well, you know, some- another colleague managed to

**[08:12](https://www.youtube.com/watch?v=VktrqzQgytY&t=492s)** get some code ahead of you," and you have to go back in the loop.

**[08:17](https://www.youtube.com/watch?v=VktrqzQgytY&t=497s)** And, uh, when you're at your human scale, this opportunity to merge, the time that you go from when you're working the code until the code goes into, into the repository, um, can be large, because there's only so many changes that you're doing at the same time.

**[08:32](https://www.youtube.com/watch?v=VktrqzQgytY&t=512s)** But as you accelerate, this opportunity to merge is really, really important because the rate of change increases dramatically.

**[08:43](https://www.youtube.com/watch?v=VktrqzQgytY&t=523s)** So, uh, we talked a, a little bit about this. Like, the, a PR, um, is, is kind of used as the unit of work, and, uh, that's what really designed for human review.

**[08:53](https://www.youtube.com/watch?v=VktrqzQgytY&t=533s)** It's, it's, it's, uh, it, it expects a bit of delayed feedback. It's, it's expected to, to go into kind of discrete handoffs, where you send it over to the reviewer, and then it comes back.

**[09:04](https://www.youtube.com/watch?v=VktrqzQgytY&t=544s)** Uh, CI matters because it's kind of validating the work that you're doing. Uh, it's doing things like, well, are you introducing a regression? Uh, are you compiling y- and building your code from a well-known source?

**[09:17](https://www.youtube.com/watch?v=VktrqzQgytY&t=557s)** Uh, are there other changes that are going on that would be conflicting with this change? Uh, is this change allowed? So all of that is kind of part of this validation process that is automated.

**[09:27](https://www.youtube.com/watch?v=VktrqzQgytY&t=567s)** Um, human reviewers are overwhelmed. Um, you've heard this many times. I don't have to repeat it. And the interesting thing is that this, the, the act of merging, um, is starting to look a lot like, um, high-performance, uh, uh, database problems, where you have serialization, and you have a single ledger where every single change needs to go

**[09:47](https://www.youtube.com/watch?v=VktrqzQgytY&t=587s)** in, and you need to lock the, the database in or- in order to be able to commit. And the time that you have to lock when there are humans is large, but when there's machines, it's short.

**[10:00](https://www.youtube.com/watch?v=VktrqzQgytY&t=600s)** So the time to merge really matters. We need a new architecture. Uh, this is already how our team is working today and how we see a lot of the companies working today already, uh, that are at the forefront.

**[10:13](https://www.youtube.com/watch?v=VktrqzQgytY&t=613s)** Uh, there are no PRs. Uh, we start with intent and plan. This is what we want to achieve, and we codify it. That's a spec. Someone writes it down.

**[10:25](https://www.youtube.com/watch?v=VktrqzQgytY&t=625s)** It might be in a Linear ticket. It might be on Slack. It's somewhere. Somewhere you have written down what is the goal, what are you trying to achieve. That goes into a loop, and this loop is a typical agent harness.

**[10:39](https://www.youtube.com/watch?v=VktrqzQgytY&t=639s)** So it might be your, might be your Claude Code, might be... We're, we're a big Amp fl- fan, so in our case, it's often Amp. Uh, it might be Cursor.

**[10:48](https://www.youtube.com/watch?v=VktrqzQgytY&t=648s)** It might be Factory. Uh, you, you go into a loop, and here, uh, the agent will check out your code, and we'll start kind of moving towards the im- and implementing your plan.

**[10:59](https://www.youtube.com/watch?v=VktrqzQgytY&t=659s)** Uh, very importantly, already makes use of some of these invariants. Well, it checks out a well-known commit, so it doesn't just start from, from anything, for example. Then intern- what is internal validation?

**[11:12](https://www.youtube.com/watch?v=VktrqzQgytY&t=672s)** Well, it goes and uses the assets that exist in the repository to actually validate that the change is correct. So it builds it. It test- tests it. Then it comes back and tells you as a human, uh, "Hey, I've just finished.

**[11:25](https://www.youtube.com/watch?v=VktrqzQgytY&t=685s)** Does it look good? Should I change something else?" And you say yes, or you say continue, like continue is probably the word that we use the most nowadays, and, and then it just goes back and continues through the plan.

**[11:37](https://www.youtube.com/watch?v=VktrqzQgytY&t=697s)** Eventually, you're done, and you go into the merge queue, and, and then it goes into the ledger. So your repository, your Git repository is, is kind of like a ledger.

**[11:47](https://www.youtube.com/watch?v=VktrqzQgytY&t=707s)** Uh, this is fast, but it's not fast enough because in this external validation, you still have a human in the loop.

**[11:59](https://www.youtube.com/watch?v=VktrqzQgytY&t=719s)** Uh, so where do we think we're kind of moving towards? And this is in the span of weeks to months, not years. W- It's, it's a world where

**[12:11](https://www.youtube.com/watch?v=VktrqzQgytY&t=731s)** generating code becomes much faster. It's already fast, but inference will only get faster. Uh, internal validation, so running your builds and tests need to be extremely fast as well, and that's where you cannot go and spend fifteen minutes running your tests or forty-five minutes or any sort of minutes because you are delaying the whole loop.

**[12:32](https://www.youtube.com/watch?v=VktrqzQgytY&t=752s)** And external validation no longer has humans. We have other agents that are evaluating the changes. So you may have, um, a security, uh, focused LLM. You may have an, um, uh, API conformance, uh, based LLM that is providing feedback within the loop to the changes that your main harness is then, uh, incorporating

**[12:57](https://www.youtube.com/watch?v=VktrqzQgytY&t=777s)** back into the code, and it's doing this very quickly.

**[13:03](https://www.youtube.com/watch?v=VktrqzQgytY&t=783s)** Um, when it's done... And in order to do it very quickly, it actually needs to be running in a stateful environment. Memory is important, state is important because if you're starting things from scratch all the time, you're just going to delay things even further.

**[13:17](https://www.youtube.com/watch?v=VktrqzQgytY&t=797s)** So the statefulness of it is really important within this loop. Um, you are getting world signals from time to time, things like, well, the plan changed, or someone else got a, a change in.

**[13:28](https://www.youtube.com/watch?v=VktrqzQgytY&t=808s)** So the harness is also adapting its intent and plan, which then creates a new loop. And then when you're done, because there are so many changes going on, uh, and you haven't yet really, as a human, the team hasn't accepted this change, you don't go directly into the repository.

**[13:47](https://www.youtube.com/watch?v=VktrqzQgytY&t=827s)** You go into a pre-queue, which we're starting to call a pre-merge, where there's a queue of changes that are done, that it would have been merged, uh, if w- if the process of merging was fast enough.

**[14:01](https://www.youtube.com/watch?v=VktrqzQgytY&t=841s)** But the reality is that you will have so many of these running in parallel and operating on the same parts of the code base that you need a process that reconciles them so that you can have serializ- serializability, so that you actually can guarantee that all the changes go back to back into the, into, into your ledger,

**[14:20](https://www.youtube.com/watch?v=VktrqzQgytY&t=860s)** into your repository. And that's the point where you get external approval. That's where the human comes in, where looks at not the code, but that the, this was the intent and this was the result.

**[14:34](https://www.youtube.com/watch?v=VktrqzQgytY&t=874s)** And the result might be, here's the video of the feature working. It might be, uh, here's the o- uh, the output of the security-focused LLM on, on this particular change.

**[14:47](https://www.youtube.com/watch?v=VktrqzQgytY&t=887s)** And it's not on one commit or one PR. It might actually be on multiple of them. So you may even have multiple agents, uh, independently working on features that go into this pre-merge queue and semantically get grouped into something that you as a human can manage because there's going to be way too many.

**[15:06](https://www.youtube.com/watch?v=VktrqzQgytY&t=906s)** We already see that today where within our team, where our, our volume of what we would call PRs from in, from the past is four times as big as before.

**[15:16](https://www.youtube.com/watch?v=VktrqzQgytY&t=916s)** It's impossible for a human reviewer to look at every single PR.

**[15:21](https://www.youtube.com/watch?v=VktrqzQgytY&t=921s)** Um, and if we think a little bit more into the future after this,

**[15:28](https://www.youtube.com/watch?v=VktrqzQgytY&t=928s)** if this process is extremely quick, one thing that may end up happening is that you may have to step into the multiverse where, uh, the starting point where the intent and plan gets applied is not the tip of the ledger.

**[15:46](https://www.youtube.com/watch?v=VktrqzQgytY&t=946s)** It's not the latest commit, uh, that... of your repository because that is moving. There's many candidates. So the agents may actually be working on multiple commits at the same time to address the same plan.

**[16:00](https://www.youtube.com/watch?v=VktrqzQgytY&t=960s)** And in order to get that, uh, to get there, this inner loop needs to be extremely quickly, uh, ex-extremely quick, and, um, it adds up in terms of capacity.

**[16:09](https://www.youtube.com/watch?v=VktrqzQgytY&t=969s)** So resource usage will also blow up because of all of the candidates that you're going to be exploring at the same time. This is the world that we think that we're moving towards.

**[16:19](https://www.youtube.com/watch?v=VktrqzQgytY&t=979s)** Uh, we're, uh, obsessed about performance and efficiency, so we're, uh, spending a lot of energy finding ways to maintain efficiency within this loop, and part of it is, uh, well, don't do work that is not necessary.

**[16:33](https://www.youtube.com/watch?v=VktrqzQgytY&t=993s)** Don't start things from scratch all the time. Uh, have agents work a lot more as we did as engineers that in our own work sessions that were much more incremental, and, and that's kind of the world that we're moving towards.

**[16:49](https://www.youtube.com/watch?v=VktrqzQgytY&t=1009s)** Uh, did CI go away? Well, CI still matters, but it's just shifted because the principles of, uh, well, for example, does, does the code actually work, no longer is a separate phase, but it's just part of this loop.

**[17:06](https://www.youtube.com/watch?v=VktrqzQgytY&t=1026s)** Every single iteration is going through validation now. It's still going through enforcing those invariants as well. Like you still ha- want to have, for example, for compliance reasons, you still want to have guarantees that you're starting from a well-known, uh, checkout, that you don't have someone in the, in the, in your company that came in and added

**[17:26](https://www.youtube.com/watch?v=VktrqzQgytY&t=1046s)** other code that was never vetted, and you're starting from there. So those invariants need to still be enforced, but they're enforced on a continuous basis. Coordination moves away from CI.

**[17:37](https://www.youtube.com/watch?v=VktrqzQgytY&t=1057s)** So CI no longer has to, uh, kind of guide different changes and making sure that different tests are passing in order for changes to be committed. That needs to be part of the overall loop.

**[17:48](https://www.youtube.com/watch?v=VktrqzQgytY&t=1068s)** And governance is still important, uh, but it also gets much more lifted into the harness and how the harness is, uh, uh, coercing the change towards following everything that your team has codified, um, within these processes.

**[18:03](https://www.youtube.com/watch?v=VktrqzQgytY&t=1083s)** And that's it. This is where we, we, we believe that the world is moving towards. Um, if you're interested about this topic, uh, us at Namespace, um, uh, spend a lot of time thinking about it.

**[18:12](https://www.youtube.com/watch?v=VktrqzQgytY&t=1092s)** Uh, there's other folks in the industry as well. Uh, it's a crazy world, and we need to be ready for it. Uh, thank you, and, uh, yeah, let's go for lunch. [audience applauding] [upbeat music]
