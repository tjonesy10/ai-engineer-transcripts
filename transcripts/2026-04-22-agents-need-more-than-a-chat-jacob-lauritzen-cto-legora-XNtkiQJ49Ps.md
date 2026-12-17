---
title: "Agents need more than a chat - Jacob Lauritzen, CTO Legora"
video_id: "XNtkiQJ49Ps"
url: "https://www.youtube.com/watch?v=XNtkiQJ49Ps"
upload_date: "2026-04-22"
date_precision: "exact"
duration: "14:21"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2639
---

# Agents need more than a chat - Jacob Lauritzen, CTO Legora

[Watch on YouTube](https://www.youtube.com/watch?v=XNtkiQJ49Ps) · uploaded 2026-04-22 · 14:21 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/XNtkiQJ49Ps-agents-need-more-than-chat))

## Transcript

**[00:00](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=0s)** [upbeat music] How is everyone doing?

**[00:17](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=17s)** Still good? Woo. Great. It's, uh, 5:00 PM on a Friday. There's just me and two more people between you and Friday beer, so I'll try to be a little bit quick here.

**[00:27](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=27s)** I'm here to talk to you guys today about vertical AI and, and complex agents, and why I think they need more than just the chat. If you've ever worked with a long-running complex agent, you've probably tried something like this.

**[00:41](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=41s)** Sorry that it's all white. I can see the flashback in your guys' face. [laughing] Um, you tell it to research something, draft a contract, make no mistakes, and, um, it starts thinking, it starts reading, launches a bunch of sub-agents, does web search, writes files, launches more sub-agents, does more reading, writes more files.

**[01:00](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=60s)** Keeps going, takes forever. After thirty minutes, it gives you your contract. You take a look. Clause three doesn't look right. What-- Did you make a mistake here? Could you, you know, look at another document?

**[01:15](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=75s)** You're absolutely right. [laughing] Then you see this, compaction. That's when you know you can give up. It's gonna forget everything. It's in the, the, the context rot state. Anyway, it continues, it keeps on going, and, uh, you get a new contract.

**[01:31](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=91s)** Does it look-- Was it only clause three that was changed? Probably not. And so you end up in this state.

**[01:38](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=98s)** Not the greatest experience. My name's Jacob. I'm the CTO of Legora. We are a collaborative AI workspace for law firms, so we're a vertical AI company. We have more than a thousand customers, more than fifty markets.

**[01:51](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=111s)** We've raised a bunch of money. Uh, we're growing extremely fast. Um, I'm being told maybe the fastest in history. Um, we are also hiring engineers in London, so in case anyone's interested and wants to be on this growth journey, please talk to me after my talk.

**[02:08](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=128s)** Um, our goal and the goal of most vertical AI companies is to make agents complete more and more complex work end-to-end.

**[02:18](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=138s)** That's-- Sort of doing that has changed a lot in the past six to twelve months because there are new economics of production. So it used to be if you wanted to complete end-to-end work, that you would be focused on doing the work, right?

**[02:33](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=153s)** That would be sort of the main thing is actually just getting it done. But today, things look a little bit different, 'cause right now, planning work and reviewing work is the new bottleneck.

**[02:46](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=166s)** So doing the actual work is extremely cheap. It's very easy to do. But now you have to spend time planning, you have to get the non-functional requirements, you have to get the specs, and you have to spend a lot of time reviewing the work.

**[02:58](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=178s)** And if anyone's reviewed big PRs on GitHub, it really sucks. It's extremely painful. Um, maybe if you're super AI-pilled, you just get your AI agents to review their own work, no humans involved.

**[03:10](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=190s)** Maybe it works, maybe it doesn't. And when we think about completing complex work, both the planning stage, the doing stage, and the reviewing stage, the verifier's rule is a good way to think about work.

**[03:24](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=204s)** So verifier's rule is, uh, a term that was coined by Jason, which states that if it's-- a task is solvable and it's easy to verify, then it's gonna get solved by AI.

**[03:35](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=215s)** He was primarily talking about foundational models, so sort of if you can make something very easy to verify, then you can do RL environments, you can post-train, it's gonna solve it.

**[03:45](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=225s)** I think it also goes for agents. You know, if you can make a task verifiable, you can just run an agent in a loop and tell it, "Hey, you did this wrong.

**[03:52](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=232s)** Please fix it," and it'll eventually get there.

**[03:56](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=236s)** Different industries are in different places in this spectrum. Um, it's a little bit more complex than just this because verticals have tasks that are at different places on the spectrum.

**[04:07](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=247s)** So if you take legal, we can check definitions in a contract. Super easy to verify, super easy to get done. Writing a contract is very easy to solve, but actually extremely difficult to verify.

**[04:18](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=258s)** 'Cause if you think about it, when you write a contract, the only time you can actually verify if, you know, the language you use works is if it goes to court and a judge basically verifies it, tells you if it's good or not.

**[04:28](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=268s)** So that's actually quite complex. Litigation strategy is also basically impossible to verify. If you don't know what litigation is, it's when you sue someone or someone sues you. I know we're in Europe now, but the Americans really love doing this all the time.

**[04:43](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=283s)** Um, but essentially, if you ask five lawyers what should be the right strategy for this litigation case, they're gonna give you different answers. And so there's no objective truth, which means it's basically impossible to verify, and it's really difficult for AI to solve.

**[04:58](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=298s)** Similarly on coding, some parts are really easy. Building a successful consumer app, very difficult to verify.

**[05:05](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=305s)** So when we think about this, um, we think about how to involve humans where it really matters and let agents do the work that we can let them do.

**[05:14](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=314s)** There's two things that are important, um, to think about with agent-human collaboration. Control is the first one. Control is how effectively can a human instill their knowledge into the work that the agent is doing?

**[05:27](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=327s)** So how effectively can I steer it? Control is a matter of how much do I need to review. So if I have very low control, I'm gonna look at every single agent trace and see exactly what it did.

**[05:37](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=337s)** If I have very-- uh, sorry, low trust. If I have very high trust, I won't look at it at all.

**[05:45](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=345s)** Depending on where the task falls in sort of the, the chart, different things are important.

**[05:51](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=351s)** How to increase trust. So if you wanna increase trust, there's a few different things you can do. Firstly, you can bring a task down in the spectrum. So here's an example from coding.

**[06:01](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=361s)** If you wanna implement a feature, well, you can give it browser access, you can do test-driven development, and then suddenly it's actually a verifiable task, and it's gonna do much better.

**[06:10](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=370s)** There are similar things you can do in finance, and in legal, um, you can do something similar as well. We don't have-- Let's take the contract example in legal.

**[06:19](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=379s)** You can't really verify it, but you can look for a proxy for verification. So for contracts, what you can do is you can take a look at previous contracts.

**[06:26](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=386s)** These are our golden contracts. We know they work well. Let's set up a test. Is it the new contract? Is it similar to the old one? That's sort of a proxy for verification that's gonna allow your agent to do a much better job.

**[06:38](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=398s)** You can also decompose tasks. So here's the example with writing a contract. I can turn that from one task into a bunch of other tasks, and I can leave picking risk profile, picking the precedent documents, the negotiation stance, I can leave that to the human, but I can try to get other stuff down where it's easy to

**[06:55](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=415s)** verify. So apply formatting, make it look like all my other contracts. Apply checking definition, which is essentially linting. Are all definitions used? Are all the definitions that are used defined?

**[07:06](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=426s)** This kind of stuff you can build, and then the agent can basically rip much better.

**[07:13](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=433s)** You can also add guardrails. And guardrails is essentially the way to gain trust by limiting what the agent can do. So instead of being able to do all of this, you're just gonna say, "You can only do these.

**[07:22](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=442s)** You can only edit these three files. You can only read these from this directory. You can only search these websites." By limiting what it can do, you basically get more trust 'cause you know that it won't do all these weird things.

**[07:35](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=455s)** An example of this, you probably all know this one, Claude Code. If there's very low trust, it's gonna basically tell you every single time it wants to do anything, which makes it extremely useless.

**[07:44](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=464s)** Uh, and on the high trust end of the spectrum, you just YOLO mode it, let it rip, and hope that it doesn't delete your prod database.

**[07:53](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=473s)** Then there's control. So how do we increase control? Well, if you think about complex agent work, you can kind of think about it as a tree of work, as a DAG, essentially.

**[08:05](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=485s)** So here's an example where I wanted to write a report on a, a bunch of employment contracts. So the agent's gonna say, "Okay, let me research the organization first.

**[08:14](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=494s)** Then I want to review the contracts, and I'm gonna review for a few different things for each of the contracts. And then I'm gonna draft a report at the end."

**[08:23](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=503s)** This is extremely low control because essentially, I can only impose my judgment at the root level. So it's gonna do all of this work, and then it's gonna get back to me, and then I can try to talk to it again, and this was basically the example I gave at the beginning.

**[08:36](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=516s)** So very low control. Then there's planning. Planning essentially allows you to steer the agent up front and align on the approach. And so with planning here, it might say, "Okay, you should absolutely take these steps.

**[08:49](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=529s)** These are correct. These are the clauses you should be looking for. This is what you want to review." So this is a good step. It gives you a bit more control.

**[08:56](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=536s)** It's easier to impose what you want it to do.

**[08:58](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=538s)** The problem is planning, you basically have to do all the work to just know what to do. I'm sure people have tried this in Claude Code. You basically have to go through the entire thing.

**[09:07](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=547s)** It's really inefficient. It takes a long time and asks you a bunch of questions. And in the end, it's basically impossible for it to really know if y- it has all the information it needs.

**[09:15](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=555s)** Let's say for one of these contracts, there's a special clause. It wouldn't know that in the planning step. You can't really tell it what to do when it sees that because it hasn't done all the work.

**[09:27](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=567s)** Essentially, you could compare planning to working with a coworker that, uh, comes up to you, tells you about the approach, you align with them, and then you never ever hear from them again until they deliver the final document.

**[09:39](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=579s)** It's not a super nice way to collaborate. This is a good thing we have right now, but, um, I don't think planning is gonna stay around.

**[09:49](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=589s)** Then we have skills. Skills are really, really, really good. They are really good because skills allow you to encode human judgment into essentially the nodes of work that happen here.

**[10:00](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=600s)** So I can say, "Whenever you review confidentiality, you should do it in this way." And the really good thing about this is it allows for contingencies. So here at one of the termination, reviewing termination clauses, there's a special EU law, but I have that in the skill, so that means whatever happens when it actually does the work,

**[10:18](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=618s)** it knows how to handle that special case. You can't really do this with planning.

**[10:23](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=623s)** There's also progressive discovery, which again, is really awesome. Whatever happens, it, it knows it'll pick it up. The problem is, um, you don't have skills for everything.

**[10:34](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=634s)** The next step is then, uh, to use elicitation, which means ask the user, ask the, the human. So you might have skills as well, but then instead of you giving it all the info, it's gonna come to you.

**[10:46](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=646s)** It's gonna say, "Hey, here's the thing I don't know how to handle. What do you want me to do?"

**[10:53](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=653s)** This, uh, makes a lot of sense, first of all. Um, what you don't want is you don't want the agent to be blocked. So ideally, if you implement this, what you do is you tell the agent, "If you're unsure about something, make a decision, unblock yourself, but write this to a decision log."

**[11:08](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=668s)** So then the human can review the decision log afterwards and reverse decisions if it needs to.

**[11:14](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=674s)** Now, the right UX for this, if you imagine this work, this tree being ten times bigger, a hundred times bigger, um, you don't want this in a chat. You don't wanna open up a chat, and then it's infinitely long.

**[11:24](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=684s)** You have to answer fifty questions. You wouldn't know what to answer. You wouldn't really be able to do it because you don't have the right context. So not chat.

**[11:32](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=692s)** Chat is one-dimensional. It's a very low bandwidth interface, and it tries to collapse this work tree into a single sort of linear thing. So what's a better interface? Well,

**[11:43](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=703s)** I think humans and agents should collaborate in high bandwidth artifacts. I think they need to work in things that are maybe typically persistent, um, and they will look different industry to industry, vertical to vertical, depending on what task you're solving.

**[11:57](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=717s)** So an example from us is, um, a document. That's like a durable interface where it makes sense to collaborate. That's how you'd collaborate with your coworkers. You can highlight clause three, and it will only change clause three.

**[12:10](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=730s)** You can add comments. You can tag your agents. You can tag your collaborators. You can hand off parts of the document to special agents. Another example is our tabular review, which is essentially I ask it to do, um, the contract review that I talked about, and it's gonna say, "Okay, let me spin up a tabular review," which

**[12:28](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=748s)** is like a known prince- primitive that our users know. And it looks like this, and then it's gonna say, "I'm gonna review all the contracts, and I'm gonna just flag a few items for you that I want your take on."

**[12:39](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=759s)** And then I can go in there, and I can see very quickly where the problems are. So it's high control. I-- it's very effective for me to instill judgment, and I can also very quickly get an idea for what the agent has actually done.

**[12:49](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=769s)** So reviewing is easy, and then once I've done that, I can just kick off the rest of the agent.

**[12:57](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=777s)** Right now, what we're seeing a lot is the convergence of UI. Basically, um, this is PostHog and Linear, uh, within the last two weeks, shipping this new UI.

**[13:07](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=787s)** Um, to be clear, chat boxes as input is great. I think it allow-- it's extremely flexible. It allows you to do a lot of stuff, but you don't want chat to be your main mode of collaboration with a complex agent.

**[13:21](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=801s)** The good thing about this is language is essentially the universal interface. It's what people use to communicate. You can do everything with voice. Um, but agents aren't humans. [coughs]

**[13:37](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=817s)** Just a few minutes ago, I was, um, talking to a potential, uh, candidate for Legora, and I was describing our org chart. And, um, I was limited because [chuckles] I can only use language.

**[13:49](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=829s)** I wish that I could just draw up an org chart, and they could interact with it, and they could use it. But I can't because I'm a human. Uh, I am limited by language, but agents are not humans, and so we should not constrain them to human language.

**[14:02](https://www.youtube.com/watch?v=XNtkiQJ49Ps&t=842s)** Thank you. [applause] [outro jingle]
