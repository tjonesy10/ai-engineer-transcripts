---
title: "Agents are Robots Too: What Self-Driving Taught Me About Building Agents — Jesse Hu, Abundant"
video_id: "qqXdLf3wy1E"
url: "https://www.youtube.com/watch?v=qqXdLf3wy1E"
upload_date: "2025-11-24"
date_precision: "exact"
duration: "17:37"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3308
---

# Agents are Robots Too: What Self-Driving Taught Me About Building Agents — Jesse Hu, Abundant

[Watch on YouTube](https://www.youtube.com/watch?v=qqXdLf3wy1E) · uploaded 2025-11-24 · 17:37 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/qqXdLf3wy1E-agents-are-robots-too-what-self-driving))

## Transcript

**[00:01](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=1s)** All right. So this is my talk called Agents are Robots Too. I've given different variants of this talk in person for different events, but this is the first one that I've done for coding agents.

**[00:15](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=15s)** So to kick things off, um, just a little bit about me. I've been a lifelong ML engineer, and I've worked at places like YouTube and Google, where I worked on the two-tower embedding model, as well as some early work on BERT and Mixture of Experts.

**[00:31](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=31s)** I worked on ML and robotics at Waymo, where a lot of my focus was on the data side, as well as reward modeling and evaluation. And most recently, I've been working on a company called Abundant, where we work on a lot of the same concepts applied to datasets for foundation model labs and their training for agentic coding

**[00:52](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=52s)** models. Um, none of this will cover any inside information about Waymo, but will instead cover some general topics that are carried over from self-driving and robotics into digital agents.

**[01:11](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=71s)** So I'll kick things off in kind of like talking about what some of the parallels are. And I think one of the main things is that you sort of have this 1% versus 99% problem, where you think that the model is doing most of the work, but when you get into real world applications, the model is only

**[01:28](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=88s)** doing 1% of the work, and 99% of the work goes into other things. So in robotics, you have the hardware and sensors and actuators. You have integration deployment, and you have this whole offline stack that does simulation, training, um, and other things.

**[01:44](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=104s)** In agents, you also have this. So if we take a look at the two stacks, um, so in, in robotics you have hardware and you have actuators, you have the fleet.

**[01:53](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=113s)** And in agents you also have, um, sort of like a body, right? Whereas robotics is, you know, very obviously embodied because you go from a brain to a physical body.

**[02:04](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=124s)** In agents, you go from a model to sort of a body of a digital robot that includes tools. So now we have APIs and MCPs, as well as more advanced, uh, embodiment in terms of the terminal and the browser and the VM.

**[02:18](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=138s)** So you're starting to see like the robot's hands and arms and legs, to even more advanced things like the entire OS and persistent file systems and things like that.

**[02:30](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=150s)** Um, in addition, you have the offline stack to still transfer over. So we're not just finished when we have the model. We also have to continuously retrain. We have to monitor these things.

**[02:39](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=159s)** We also have human feedback loops and all this other stuff that we have to build as far as the tooling to even support development of the agent. And that's like sort of one of the first learnings that I, I wanna share, is that, um, oftentimes in self-driving, people would often talk about the winning team not just having

**[02:56](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=176s)** the best model and the best online stack, but having the best offline stack, because that enables developers to be much faster and ship more, much more reliably.

**[03:08](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=188s)** So moving on, there's this concept I wanna share in robotics of open-loop and closed-loop. This is very simply, uh, being able to take an action or to, uh, move an actuator or a motor, and then being able to get the feedback of how that actually, uh, happened in the real world, so that you can close the loop

**[03:27](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=207s)** on that actual action. So for example, if I turn the wheel left, I want to actually measure, uh, how much did my car actually turn, so that I can recalibrate and make sure that I'm turning exactly the amount I intended to because these things aren't perfect.

**[03:42](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=222s)** In the same way, we're starting to see where some open-loop things actually need to be closed. So for example, if I run a bash command and I run an open-ended process, well, sometimes I can't observe the outputs, at least not in real time.

**[03:55](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=235s)** I can't measure whether that bash command completed, and I can't exit early if I need to. So that, that's an example of where we need to make things more closed loop.

**[04:06](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=246s)** Another thing that's kind of nuanced is the fact that, um, we are implicitly discretizing in time. So what do I mean by that? There are explicit design choices that we need to make in robotics about the input space and then the action space.

**[04:22](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=262s)** And particularly in the input space, you have different modalities. So you have the option to use vision, lidar, radar, all of these different inputs, and then combine them in different ways to get a sense for the world.

**[04:35](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=275s)** You also have the ability to discretize the world in different ways. You can sample things every second. You can sample things only when they're pushed to you, or you can sample things in this example in like fifty hertz, so fifty times per second.

**[04:48](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=288s)** So that means I'll keep updating the state of the world, and I'll keep replanning, uh, and I'll react to the world very quickly. However, in agents, we've kind of done this implicitly.

**[04:58](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=298s)** So in agents, we often have a conversation, so we wait to take our turn. We execute a tool, wait for the entire response. Maybe we do that in, in sort of weird ways, but we don't do this thing that's natural in robotics, where we keep sampling from the world, and we keep interacting in real time.

**[05:16](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=316s)** So this is an implicit design decision that is made that has its pros and cons. The pros are, it's very easy to reason about when we have turns. It's very easy to reason about a conversation.

**[05:26](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=326s)** It's really easy to reason about an input and output of a turn. Um, but, uh, uh, in, in, uh... but the downside of that is that we don't get to do things in real time.

**[05:37](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=337s)** We can't immediately respond to a pop-up. We can't immediately interact with a long-running process. So these are the implications of the design decisions that we make.

**[05:50](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=350s)** So more on those, uh, inputs and action spaces. So in inputs, we actually have handcrafted a bunch of tools, a bunch of ways that we can stream from tools, we can stream from the user.

**[06:03](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=363s)** But there are other options out there. So one example I wanna highlight is the Terminus agent from Terminal-Bench. Um, so this is very, very awesome and unique in that they're actually using a tmux stream So you can actually do character by character, uh, input and output if you want to, where you can do things like Control

**[06:19](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=379s)** C, or you can do various window commands if you want to. Um, so that, that's a very unique and more flexible way of interacting with our action space that we don't traditionally think about when designing agents.

**[06:33](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=393s)** Other ways in which you could do action space in robotics, we could plan in purely XY, so you'd move up one block, and then move over by two. You can do that in coarse ways, you can do that in continuous space.

**[06:45](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=405s)** You can do things in 2D, you can do, do things in 3D, you can do things in acceleration instead of just position, you can do things in velocities. Um, in agents, we should also think about this, although it's less relevant.

**[06:56](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=416s)** You can... You don't have to think about just interacting with, uh, MCPs and tool calls. Like I mentioned with Terminus, you can interact with the computer at a character level.

**[07:05](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=425s)** You can even do things like the Dreamer paper, where you interact with a computer purely by interacting at 20 frames per second with the mouse clicks and keyboard. So the question is, what trade-offs are we making and what implicit or explicit design decisions have we made that either enable us to do more or is limiting what we

**[07:25](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=445s)** can do with our agent? The next thing I want to talk about is how we're going from stateless processes to stateful processes. If you think about driving, in a video game, you can spawn from nothing, and you don't have to worry about where I came from and where I go after I terminate the session.

**[07:43](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=463s)** You just have to worry about what I do during that session, but that's obviously not true in the real world. In the real world, you have a real car.

**[07:49](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=469s)** That car takes up mass, it takes up space, and so you do have to worry about where that car ends up, and you have to worry about how we got into the scene, right?

**[07:57](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=477s)** Everything is moving. There are implications to how fast you're moving and how fast everyone else is moving. Similarly, we're going from these stateless agents to more stateful agents, right?

**[08:07](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=487s)** Before, we just had to spin up a session, end the session, get an artifact out of it. That's great. Now we have VMs. VMs that are stateful, both in terms of what's running, but also the persistent file store.

**[08:19](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=499s)** And so now when we have agents and we spin them up, we have to consider, hey, what, what is the entire space that we're running into? What are all the Slack messages that are currently going on?

**[08:28](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=508s)** What is the state of the world? What are all of the things that I have to interact with? And not only how we do that, deal with that online, but how does that impact how we do evaluation and simulation?

**[08:38](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=518s)** So these are, this is one of the more interesting things that's happening in agent space right now.

**[08:43](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=523s)** One of the more nuanced things, more familiar to the people that are working on modeling and training, is a sort of like DAgger and out-of-distribution problem. So just like in robotics and agents, we have options of training our models with imitation, uh, imitation learning being similar to the SFT from human demonstrations, versus RL.

**[09:02](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=542s)** And RL can be in simulation or it could be in other ways as well. But one of the known issues with imitation is that as soon as you get a little bit out of distribution or off policy in relation to the human examples, you get really out of distribution.

**[09:17](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=557s)** And you can start to see this in agents such as browser agents when you see a pop-up that never happened in training because humans actually interact with pop-ups quite naturally that it gets confused, and it gets really confused.

**[09:27](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=567s)** So this is an issue of cascading issues that you can see has been studied for quite a while in robotics.

**[09:35](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=575s)** And the general theme around this is that actions have consequences. We're not just dealing with classification models. We're not just dealing with prediction models or sequences. We're dealing with a whole new paradigm in which you predict, you act, and then you deal with the consequences of that action, and then reevaluate everything you've done before, and that's really

**[09:55](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=595s)** tough because actions have consequences, and actions have consequences in a very messy real world.

**[10:03](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=603s)** And as a result of the complexity of the real world, that's where simulation comes into play, such that you can represent all of these complexities and all the messiness of the real world into your starting state, and you can play through, uh, the real world, not just in a single path, but all of the paths that you

**[10:20](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=620s)** could possibly take as your agent changes. So we call that playing out counterfactuals.

**[10:28](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=628s)** The other thing to be aware about, and this is sort of like classic reinforcement learning or robotics, is the concept of MDP. And so that's where there's an agent that takes into account a state and a reward, and then will take actions on an environment or a world, and this is just sort of a formalism about how

**[10:45](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=645s)** to conceptualize how you're running the agent loop. And these are just useful formalisms to have on hand, so that you can describe and you can communicate what's going on.

**[10:57](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=657s)** The reason this is important is because we're moving from just plain chat models to agent models that take action. For context, a lot of self-driving, uh, initially seemed really fast, but it was really slow in progress because of the sort of the same issues.

**[11:12](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=672s)** So everybody in the space from 2017 to 2020 was really focused on perception models and thinking that all you really needed to do was, uh, take the state of the world and make boxes, and then you can drive around the boxes really easily.

**[11:27](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=687s)** It turns out that assumption wasn't necessarily true, and there was a lot of hidden complexity in creating action models and not just predictive models. Similarly, in language models, we can see that we can understand basically everything about the world that comes in via text.

**[11:44](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=704s)** We can generate really long, sophisticated reasoning traces.

**[11:49](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=709s)** But when you take these really sophisticated plans, really sophisticated chains of tool calls, and you implement them in the real world, you can see things go wrong all the time.

**[11:58](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=718s)** You can see the tool calls fail, and the agent failed to progress. You can see the agent failed to correct from its own mistakes. This is sort of the loop that is deceptively tricky about when you get into actions from predictive models.

**[12:13](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=733s)** This is really where the bulk of the work had been and where a, a bulk of the work will continue to be in agents as well.

**[12:22](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=742s)** I also wanna point out, in both of these cases, in self-driving when it comes to robotics, and in code when it comes to digital agents, we're actually very lucky in both.

**[12:32](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=752s)** Like, why are we lucky? I mean, you can see self-driving working really well in production today in limited cases, whereas the rest of robotics is still limited to demos.

**[12:40](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=760s)** And this is because of how we have this machine that's predefined with human controls. It's been really well refined over the last few decades, and then it has electronic controls, and it has built-in telemetry, right?

**[12:55](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=775s)** So it's something that, you know, you already have a predefined interface to take actions with, and you have predefined interfaces to collect the data from.

**[13:05](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=785s)** So that makes it really convenient to operate through code, and it makes it really convenient to perform machine learning and learning in general on. We have this predefined interface with predefined actions and predefined telemetry, and that makes it much, much easier of a task than going into some of these other knowledge work tasks that require the full

**[13:26](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=806s)** desktop and things that are less easy to codify.

**[13:31](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=811s)** So when we explore new domains, these are some of the things we'd wanna consider. W-- Is there somewhere where we already get a predefined human interface that makes it easy to do those two things?

**[13:44](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=824s)** Finally, I wanna talk about one of the things that we face from day to day, and that's the hill climbing process. And if you're not familiar with hill climbing, it's basically this iterative process of building or iterating on a complex system, such as an LLM or an agent, when you don't always make forward progress.

**[14:02](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=842s)** So before, when we were working on a full stack web applications or working on more simple systems, you implement a feature, and you probably guarantee that feature will arrive into prod.

**[14:11](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=851s)** Nowadays, you have this sort of like nebulous metric that you're trying to hit, and the only way you can do that is by guessing and checking. So you have a metric, like a benchmark, then you make some guess, you run some experiment, and you hope you go up.

**[14:24](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=864s)** Sometimes you go down. But as long as you keep going up and up and up, then you can r- eventually reach your goal, and that's the concept of hill climbing.

**[14:31](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=871s)** But how we do it in the self-driving way is a little bit more sophisticated. We actually start by learning and then going through simulation. Simulation helps you deploy with confidence, and it also helps your learning.

**[14:41](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=881s)** But then once you deploy, you can actually get logs from the real world that feed back into your simulation engine. That's really important because you want to ground your simulation on something.

**[14:51](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=891s)** And so you start to get this full loop. The logs actually become a much more important part of the process than they are today. You can get a lot more insights than just your numbers, right?

**[15:01](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=901s)** So like a 70% at a benchmark will tell you a little bit. But if you start to break them down into different categories, different cities, different ways you can mess up, start to triage the individual failures, you can get a lot more insights about how to improve your system and on where to improve.

**[15:17](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=917s)** And that's a lot of what we've developed our tooling around and a lot of what we've developed our processes around that helps some of our customers with their hill climbing.

**[15:25](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=925s)** Finally, like, you know, we're only part of the way there. At least this is a metric from the remote labor benchmark. And, you know, I like to compare this to where self-driving was back in the beginning, and it's because we have really great demos, and we have really great predictive models, but we're not nearly there as far

**[15:41](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=941s)** as end-to-end work completion. A, a lot of the reasons are because of the things I brought up before with actions having consequences and the complexity of the real world.

**[15:50](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=950s)** To recap, we've covered the parallels between robotics and agents. Some of those are having to do closed loop systems, getting closed loop feedback, how we discretize systems, how we pick action and input spaces, how we can go from stateless to stateful, how we're going from predictive models to action models, how we utilize simulation in deployment and in

**[16:12](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=972s)** training, um, and how infrastructure is really important to the entire development process. If you've gotten this far, I'd like to say congrats, and you've become a master in this new topic that we're calling agentics.

**[16:24](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=984s)** Because why not? Because, you know, robotics sounds cool. Why not make this agent development stuff just as cool? Um, because I think it, it takes a lot of these core concepts and abstractions to really make this go from something that we hack on to something that has dedicated real science and really becomes a practice.

**[16:42](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=1002s)** And so if any of these concepts are useful for you, like a lot of these things are pretty easy to understand and read about. You can read about open-loop and closed-loop control, MDPs, fully versus partially observable environments.

**[16:55](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=1015s)** You can read about DAgger. Uh, offline RL is a really cool topic that is featured in more recent robotics work. And then just like the intro reinforcement learning book is all great.

**[17:04](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=1024s)** You probably will understand these things natively because the problems are really obvious and easier to understand in agent space. And finally, you can read up on a lot of the recent robotics literature as well since a lot of the field is converging, so you can just start from the papers.

**[17:20](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=1040s)** Just as a recap, you know, agents are robots too. They act in the real world. They make mistakes. They have to recover. And all of these little things really matter.

**[17:29](https://www.youtube.com/watch?v=qqXdLf3wy1E&t=1049s)** Thanks. You can feel free to get in touch. Here's my email, [REDACTED:email_address]. Feel free to send me any thoughts or feedback. Thanks.
