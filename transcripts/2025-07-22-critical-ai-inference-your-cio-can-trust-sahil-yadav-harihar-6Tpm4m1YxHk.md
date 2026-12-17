---
title: "Critical AI Inference your CIO can Trust — Sahil Yadav, Hariharan Ganesan, Telemetrak"
video_id: "6Tpm4m1YxHk"
url: "https://www.youtube.com/watch?v=6Tpm4m1YxHk"
upload_date: "2025-07-22"
date_precision: "exact"
duration: "19:04"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2982
---

# Critical AI Inference your CIO can Trust — Sahil Yadav, Hariharan Ganesan, Telemetrak

[Watch on YouTube](https://www.youtube.com/watch?v=6Tpm4m1YxHk) · uploaded 2025-07-22 · 19:04 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/6Tpm4m1YxHk-critical-ai-inference-your-cio-trust))

## Transcript

**[00:00](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=0s)** [on-hold music] Hey, guys.

**[00:15](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=15s)** Thanks for being here. I'm Sahil. Uh, I am here with Hari. We're, we're presenting on AI. Um, obviously we're talking about trust, but let me give you a little background about us.

**[00:28](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=28s)** Um, over the past ten years, we have deployed AI in various industries from, from health, um, monitoring to industrial IoT to, uh, network automation in telecom networks. And, uh, there's been one question that has been asked all along all this time:

**[00:46](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=46s)** Can we trust AI? Some of these systems are used in mission-critical applications, but the question really is: Can we trust the inferences of the, these AI systems because they're impacting businesses, they're impacting business decisions and the bottom line at the end of the day.

**[01:05](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=65s)** So we're gonna explore that topic today. With that, let me get us started.

**[01:12](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=72s)** Uh, all right. So, you know, just like any presentation, we'll start with some stats. Um, so McKinsey is saying seventy-eight percent of the companies are adopting AI. There's another research from EY says ninety-five percent, uh, investing in AI.

**[01:29](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=89s)** But here's the problem, only eleven percent of the companies are focused on AI's governance, ensuring safe practices with AI. So that sixty-seven percent gap is gonna be a huge problem because it's, it's not just about, uh, implementing the AI in the right way.

**[01:47](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=107s)** It's also about understanding the impact of that AI in the long run. And let me quantify that with some examples. So you see a couple of examples here. Telecom disruption.

**[01:59](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=119s)** Um, what really happened here was AI made a-- ma-made some decision. Based on that, there was a network disruption. Now, if you look at AT&Ts and Verizons of the world, they're spending millions of dollars each minute the network is, um, not working.

**[02:15](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=135s)** Another example here is, uh, a gas sensor misinterpreted data. That put human lives at risk. Third company lost millions of dollars because a supply chain, uh, company, uh, AI screwed up the SKUs and, you know, ended up in losses.

**[02:34](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=154s)** So what, what we're, what we're trying to say here is that these are silent failures. You cannot quantify the impact of these failures ahead of time. You cannot see them coming ahead of time.

**[02:44](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=164s)** But they are, they, they are worth millions and billions of dollars over time. So this is extremely, extremely impactful as, as AI is getting adopted.

**[02:57](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=177s)** So taking a view of what trustworthy AI looks like, there are three main pillars. You talk about explainability.

**[03:06](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=186s)** When you're talking about explainability, I think the most important thing is, um, having a view of what's really under the hood. Um, otherwise you're just flying blind. You have to understand why those inferences are being made, on, on what basis.

**[03:20](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=200s)** The other thing is traceability. Um, it's like a flight recorder. It's capturing all the audit trails. It's ensuring that you can retrace the steps and based on that, you can understand, uh, the particular situation, recreate the situation, and being able to solve it again.

**[03:38](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=218s)** Guardrails, extremely important. They're to ensure that you don't end up in millions of dollars of losses. Uh, there, there, there is some threshold where, where it stops. The AI's gotta stop.

**[03:49](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=229s)** So together, all of these build trust in a real system. More importantly, when you ta-talk about real-world scenarios where you're implementing this, you're talking about scalability.

**[04:01](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=241s)** These are the pillars to think about when you're scaling them in the real world.

**[04:07](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=247s)** I'll have Hari talk about the pillars of trust.

**[04:09](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=249s)** Hey, thanks, Sahil. So every mission-critical system that we rely on today, be it aircrafts, be it energy grids, or be it even the simple banking financial systems, are built on principles of safety and understanding, right?

**[04:23](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=263s)** Our AI systems should be no different. So looking at the first pillar, right?

**[04:29](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=269s)** First, AI has to show its work. Every important decision shouldn't be a mystery. It should come with a simple English explanation so that a end user, a decision maker, somebody who is auditing the system, is able to act on the information and not look for a data scientist to explain or translate what the system actually means.

**[04:51](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=291s)** That's the first pillar. The second pillar, adaptive control. What do we mean by that? It's about building smart guardrails. If the AI system starts to veer off, makes a wrong decision, the system should be able to slow down, change its course, or at least call a human for help.

**[05:07](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=307s)** Think of it as a lane assist for your AI. The third pillar is always have human in the loop. What do I mean by that? This is basically setting up the rules and the playbooks so that the right experts get pinged in the right time with the right information without causing an overhead for both the system as

**[05:27](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=327s)** well as the person, right? But all of these things are built on the bedrock foundation of traceability.

**[05:34](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=334s)** Every data, every change is digitally signed and is trackable. Think of the concept of it like software bill of materials or even simple. Think of it like a FedEx package.

**[05:45](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=345s)** From the time it leaves the warehouse till it reaches your doorstep, you can track every single step of it. So this was our-- these is the three pillars of a trustworthy AI.

**[05:55](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=355s)** But with these pillars in place, the larger question is: How do we actually weave them into the AI systems we are building and running today, right? Let's look into the journey.

**[06:10](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=370s)** So like I said, how do we make these pillars reality in day-to-day AI operations? [clears throat]

**[06:18](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=378s)** This is where, um, we move beyond the standard MLOps and what we call it as XTOps. Think of it as an MLOps, but with built-in conscience and a direct line of human oversight.

**[06:32](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=392s)** This diagram isn't just a flowchart. It's the blueprint for the entire life cycle of AI. Let's begin with the verifiable traceability. Right from the data stage, know where your data comes from, understand what are all the changes and how it is changing.

**[06:49](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=409s)** No more guess works. When we train the models, we just don't train them for accuracy, right? We are embedding actionable intelligibility. What does it means is the model also learn to explain itself so that we can spot when its reason starts to drift.

**[07:06](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=426s)** When we deploy, right, we put those adaptive cruise controls that we talk about. This is where the guardrails kicks in, automatically adjusting to new situation, new data, and pausing to look at things if they drift.

**[07:22](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=442s)** And when we deploy the model, this is where the human AI teaming comes in, right? This is where the actual real-world feedback kicks in so that we could quickly improve the system and humans can step in when needed.

**[07:37](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=457s)** XTOps is not about creating a sy-- is about creating a system where every AI decision has a clear why, a when, and a who, and attached to it. It is about moving from just launching an AI system to launching an AI which we can truly trust.

**[07:56](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=476s)** So let's pause here. Right? Now, you all might be thinking, "Hey, we do MLOps day in and day out. Most of these modules that we spoke about is already there."

**[08:06](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=486s)** So what is unique, right? What is the big difference in doing this? The challenge is adopting an XTOps is like a journey. It's not a flip of a switch.

**[08:16](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=496s)** XTOps is also taking all those foundational pieces that we have and giving them a serious integrated upgrade, especially for trust. I'm not going to go through all of this, but let me touch upon a couple of things.

**[08:30](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=510s)** Let's think guardrails and policies. We have IAM policies. We have security policies, MLOps providers, everything, right? But XTOps gives you dynamic AI-aware guardrails that you can actually understand the context and block a risky AI decision.

**[08:45](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=525s)** Let's talk about monitoring and metrics. We do have standard MLOps metrics, right? But XTOps gives you dedicated trust-specific dashboards that both your leadership and the boards can understand. Human in the feedback.

**[08:59](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=539s)** We do have human in the loop, but it is mostly ad hoc when it comes to MLOps. XTOps, think of it it is creating a fast lane. You click to fix workflows where human can look at some of these quick changes and go back and fix it, right?

**[09:14](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=554s)** The larger context is XTOps is not reinventing the wheel, right? It's about adding advanced safety and transpar-- transparency features needed for the high-stakes enterprise of AI.

**[09:27](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=567s)** And what is in for us? We spend less time firefighting unpredictable AI behaviors and spend more time actually building more innovative products.

**[09:43](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=583s)** So if you are serious about managing AI trust, we also need to measure what matters, right? So we talk about two metrics here, MTTRE and trust-adjusted risk in dollars.

**[09:55](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=595s)** The MTTRE stands for mean time to resolve explainable errors. Fancy name, but very simple idea. It's basically the time that takes for us to fix something unexpected when it happens to how quickly can we understand the why and respond with a fix.

**[10:13](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=613s)** The faster your MTTRE is, the team is more agile, less defects in the product, and quicker to solve the problems. Second, trust-adjusted risk in dollars.

**[10:25](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=625s)** This idea is basically to put a price tag on what happens when the trust breaks, right? What is actually the business cost? Is it fines? Is it lost customers?

**[10:36](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=636s)** Is it damaged reputation? Right? Or-- And if your AI system keeps failing or remains a black box, this metric makes value of the trust.

**[10:48](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=648s)** Well, uh, I think we... Yeah. So let me again pause here. We spoke about metrics. So why obsess about all these metrics, right? This is-- We have enough of metrics in MLOps.

**[11:02](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=662s)** We have enough of metrics, but why obsess? The challenge is this. Look at the first table, right? On an average, an MTTRE takes several months in some of these cases to even find a resolution.

**[11:14](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=674s)** Right? Now, imagine this. Imagine your AI is making a biased decision for months. The damage escalates quickly, and sometimes it also es-escalates exponentially. Now, look at the second table.

**[11:28](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=688s)** It actually shows the fallout, right? It is not just one parameter.

**[11:33](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=693s)** It starts with your direct fines. It starts with your engineering effort, regulatory scrutiny, and above all, the loss of trust and brand value of the products that we stand day in and day out for, right?

**[11:44](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=704s)** These aren't small figures. A serious incident like a privacy bug or a bias in a credit card system could quickly escalate up to seven hundred millions of dollars, right?

**[11:53](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=713s)** So this is why these metrics are not just about defense. These are about building resilient, reliable, and ultimately AI-powered products that the end users can trust. All said,

**[12:07](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=727s)** and we are not talking out of thin air. So

**[12:11](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=731s)** Sahil, uh, is gonna present a case study on a real incident and how we went about building this whole framework.

**[12:18](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=738s)** All right, perfect. So that's the right stage for-- Let's bring it all together. Uh, I'm gonna talk about a company called Guardhat. Uh, this is a company that I used to work for.

**[12:28](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=748s)** It's, uh, focused on, uh, worker safety. So more specifically, uh, it has an AI-driven platform that is geared towards, uh, solving worker safety problems in hazardous environments. So what we're doing here is we built, uh, we built IoT devices, wearable devices that would be worn by the workers.

**[12:50](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=770s)** And at some point in time, uh, uh, these devices would get deployed, activated, and they will, they will collect data. They'll collect health data as well as, um, as well as environmental data.

**[13:04](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=784s)** And then that data is sent to the back-end system where the AI analyzes this in real time. And based on that, it is able to identify when an incident-- predict when an incident is about to happen and, and, you know, you can pr-prevent that incident from happening.

**[13:19](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=799s)** So very mission-critical application. Um, it was great because, uh, while we were saving lives in a way, um, there was, there were enormous challenges. One of the inputs to the, uh, to the AI platform was the GPS.

**[13:36](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=816s)** And as a result, uh, seventy percent of the cases were false positives. And, um, it's easier to say this now because it's after the fact, but back then we didn't know that.

**[13:49](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=829s)** And so w- the behavior of the user was that at that point in time, uh, the user stopped, uh, reacting to the alerts. They started ignoring the alerts, and that caused a huge safety risk, not just for the people, of course, their, their, their lines at st-- uh, lives at stake, but even for the company from the

**[14:10](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=850s)** liability point of view that, uh, workers were not, uh, reacting to alerts. So we went back to the drawing board. Um, we started identifying the issues. Um, and, you know, if we were to do this without the XTOps framework,

**[14:27](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=867s)** uh, we would probably do an MTTR, mean time to resolution. If you look at it, um, you know, seventy percent of the time is spent in identifying the problem.

**[14:35](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=875s)** Another twenty is spent in, um, finding a solution, and then you deploy it. But I think the most critical part is that there is no system to identify the GPS drift.

**[14:46](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=886s)** We wouldn't know about it. And then because it's such a complicated model and code that it's really hard to identify what's causing that problem.

**[14:55](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=895s)** So if you were to apply this model, um, day zero, uh, you get an alert that was ignored, um, during an incident. Day two, there is an attribution telemetry that will flag the anomaly.

**[15:10](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=910s)** And day seven, you have a solution deployed which, uh, which fixes the GPS drift, uh, or at least finds a reroute to the GPS drift. Sorry.

**[15:20](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=920s)** Now, having said that, um, to be real, this problem did not get solved in seven days. It took eight months for us. But it-- this was a model problem that actually helped us to build this framework.

**[15:34](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=934s)** And once we were able to build this framework, these kind of problems can be solved in seven days. We, we tested it across our enterprise and eventually became an enterprise standard.

**[15:44](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=944s)** So all this is great. Um, you have the impact, you have, uh, y- you, you can see the value in this. But here's the big question:

**[15:55](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=955s)** What do... How do you convince the CIOs? Uh, how do they look at all of this and find value in this? What is the language that they talk? The answer is...

**[16:07](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=967s)** What? [laughs]

**[16:09](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=969s)** So you gotta convince the CIOs that this is saving money. And if you were to look at the left side of the slide, uh, you'd see that the risk exposure that we're looking at is approximately two point five million dollars per site per, per year.

**[16:23](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=983s)** Now, some direct impact with this is that we were able to solve the, uh, with this, with this product, we were a-- or this structure, we were able to solve the fines, and we saved five hundred K in fines every year per site.

**[16:38](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=998s)** Beyond this, some of the indirect, uh, benefit was that this system in, if it w-were to be working correctly, was supposed to prevent incidents, all of them, but it was preventing X percentage of incidences because it wasn't working correctly.

**[16:53](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=1013s)** But with this structure, it did work correctly, and then after that it wa-- you got the, uh, rel-- um, the, the remaining value as well.

**[17:03](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=1023s)** So I just want to wrap it up real quick. Um, I think the outcome, you can see a lot of value there in terms of, you know, false alerts came down, uh, trust score went up.

**[17:14](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=1034s)** That means, uh, people started using those alerts. Uh, sh- they were able to see value in those alerts. I think more important things were related to the telemetry itself, um, understanding why a particular inference was made, uh, having the control where you can, if there's a GPS drift, you, you're able to switch.

**[17:34](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=1054s)** And the most important thing, human in the loop. So if these things happen, someone is notified. We created a dashboard where someone is notified and someone is able to take action and retrain the, the, the, the model.

**[17:48](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=1068s)** So with that, um, I mean, this slide is just, uh, a high-level overview of what we presented to you today. Um, thank you for being here.

**[18:00](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=1080s)** Uh, we'll just leave it at that.

**[18:05](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=1085s)** Thank you so much for the fantastic talk on the trust gap. Um, I actually had a question for you because we have a minute or so. Um, so the phrasing that you had around like the trust ad-- trust-adjusted risk cost premium, how do you advise people to think about like reputational damage?

**[18:21](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=1101s)** Like is this something that you have thought about measuring or investigating at all?

**[18:25](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=1105s)** Uh, do you want to take it? Sure. So it's, uh, like I was saying in the beginning, these are silent failures. You cannot... It's really hard to quantify the impact, and reputational damage is, is again, right on top of that list.

**[18:39](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=1119s)** So, um, it's really hard to measure that, to be honest. But all you can do in, in this kind of a case is, you know, really you can, you can find, you know, people are creative.

**[18:50](https://www.youtube.com/watch?v=6Tpm4m1YxHk&t=1130s)** You can find ways to quantify some dollars to it. But, you know, it, it's really hard to predict. Let me-- There's no short answer to it, [laughs] let me just say that. [upbeat music]
