---
title: "Continual Learning for AI Agents: From Failures to Durable Improvements - Soheil Feizi, RELAI"
video_id: "2IxD9OB3XuQ"
url: "https://www.youtube.com/watch?v=2IxD9OB3XuQ"
upload_date: "2026-07-04"
date_precision: "exact"
duration: "22:35"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3267
---

# Continual Learning for AI Agents: From Failures to Durable Improvements - Soheil Feizi, RELAI

[Watch on YouTube](https://www.youtube.com/watch?v=2IxD9OB3XuQ) · uploaded 2026-07-04 · 22:35 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/2IxD9OB3XuQ-continual-learning-ai-agents-from-failures-durable))

## Transcript

**[00:01](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=1s)** Hi, everyone. My name is Soheil Feizi. I'm founder and CSO at RELAI. I'm also an associate professor in the computer science department at University of Maryland. Today, I'm going to talk about continual learning for AI agents, how we can go from failures to durable improvements.

**[00:19](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=19s)** And if you're interested in any of the tools that I'll be talking in this presentation, you can visit at our web-- at our website, relai.ai. Let's get started. Humans learn mainly from experience by interacting with the world and getting feedback.

**[00:37](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=37s)** The goal of continual learning is to imitate the same for agents, so they can also learn from experience by acting, getting feedback, and improving without forgetting.

**[00:50](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=50s)** All right. So here's basically a bigger picture of how continual learning for agents look like. So here is an agent that interact with the world, with diverse users, with complex tools, uh, with various data policies.

**[01:07](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=67s)** And as I mentioned, the goal is to continuously improve the agent from its experience without forgetting. And this learning can happen in different layers of the agent. It can happen in the model layer, where potentially we can change weights of LLMs or other models used in the agent, or use different types of models in the agent.

**[01:27](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=87s)** It can happen in the harness layer, where it brings the context, proper context to the LLM, uh, with components like prompts, skills, tools, code, workflow. And it can also happen in the memory, either in session memory or persistent memory of the agent.

**[01:48](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=108s)** But there are two, I would say, fundamental challenges in continual learning for agents. The first challenge is how to get feedback. How do we know if the agent did well?

**[01:58](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=118s)** And if not, what should it have done instead? That's basically the first part, getting the feedback. And the second part is how we can act upon that feedback, how we can optimize and improve agent and learn from that feedback.

**[02:13](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=133s)** Which layer, which component do we need to change, and also how? I'll be talking about these two challenges, current, uh, approaches in order to deal with them, and also provide some perspective of how we think about these two problems.

**[02:28](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=148s)** So let's get started with the first problem. Where does the feedback come from?

**[02:34](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=154s)** So the easy case is when we have a benchmark and some evaluators on that benchmark, so the agent can run tasks from the benchmark. Now we have the evaluators in order to score, and we can get grades like pass, fail, or reward, as well as potentially some feedback on the agent, uh, behavior and agent performance.

**[02:55](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=175s)** This is usually what is happening during the development time, that, uh, different teams, they curate benchmarks in order to understand the performance of the agent in, uh, certain applications.

**[03:08](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=188s)** But in production, we don't have such benchmark. We have logs. Here's an example of a session log where a user is interacting with the agent. Maybe the user is not very happy with the way, way the agent is behaving, but we don't have any explicit feedback.

**[03:23](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=203s)** So there are two ways of getting such feedback on such session logs. One is automatic, using some other models or LLMs or code in order to analyze the log and provide feedback.

**[03:38](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=218s)** In some cases, even the a-agent itself can look at its log and provide some critiques of it. It is automatic, and it is scalable. And the second approach is where we have human experts to look at some handful of these logs and provide some domain expert, expert feedback on those, uh, agent outputs.

**[03:59](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=239s)** Uh, this is lower in the volume, but it is critical because it provides expert, uh, knowledge on, uh, the behavior of the agent, and it is alignment with the way that we want agent to behave in those applications.

**[04:12](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=252s)** Either way, now we have session log plus some feedback on those logs. Is it enough? The answer is no, because it is still not testable. Here we have log and feedback, but what we really need is a replayable learning environment, a simulation that we can rerun with defined grading on what success looks like, not one

**[04:37](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=277s)** instance of what happened and the feedback on top of it.

**[04:43](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=283s)** So what is a learning environment? Here we are inferring a distribution from one observation that replays what happened and what success means. Uh, the input is what we have, some session logs and feedback.

**[04:58](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=298s)** This is basically one observation of what happened. And now we wanna create a simulation and evaluation environment from that information. That involves, for example, understanding how tools in the agent, uh, behavior in the agent log should behave.

**[05:15](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=315s)** Should we use real tools? Should we use mock tools? And if so, uh, what kind of data should be brought to, uh, the mocking process of those, those tools?

**[05:25](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=325s)** If the agent is interacting with some users, how we can infer synthetic users from that data, and also how success looks like in that learning environment. What are the evaluators that needs to be inferred?

**[05:40](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=340s)** So there are lots of technical challenges in any of these, uh, components. But if we could do this successfully, the good news is the output is executable. We can now run different candidates of the agents against such learning environments, understand the behavior and the performance of the agent in those scenarios and in those patterns, and we can

**[06:02](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=362s)** fix the issues, um, based on the feedback, based on the information that we observe, because now everything becomes testable and verifiable.

**[06:15](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=375s)** All right. So the second problem is now we have this feedback, how we can act upon it? How we can optimize the agent?

**[06:25](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=385s)** And from high level point of view, there are three layers that we can improve the agent. Uh, there's a model layer where we can change the weights of the model, and there are methods like SFT, so, uh, supervised fine-tuning, uh, RL-based post-training in order to make those changes.

**[06:42](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=402s)** And these are usually expensive because that requires, uh, more intensive compute in terms of changing the model weights. The second layer is the harness layer, harness engineering, context engineering, where we can potentially rewrite prompts, maybe learn some skills, uh, change tools or add tools, maybe change code around, around the LLM.

**[07:05](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=425s)** And there are different methods like GEPA, trace-to-harness, uh, which provides a lot of flexibility in terms of learning from that feedback. And the last layer is the memory layer, where we store facts and learn skills, uh, in order to not repeat those issues, uh, and failures in, in the future.

**[07:23](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=443s)** But the good learning is not going to be focusing on any of these components exclusively. A good learning engine should ask for the smallest durable change at the right layer of the agent.

**[07:42](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=462s)** All right, so let me, uh, dig a little bit deeper into each of these layers. So first, in terms of updating the model weights, there are various approaches, uh, in order to do that, uh, including SFT, supervised fine-tuning, where we imitate correct trajectories.

**[07:58](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=478s)** Uh, we often need labeled samples in order to, um, uh, fit those samples, uh, fit the model to those samples. Other approaches are based on RL, um, reinforcement learning post-training, like DPO, GRPO, RLVR, where we sample and score against the reward or preference signals and reinforce what wins.

**[08:19](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=499s)** And there are some categories based on LoRA, low-rank adaptation, that limits the set of parameters that can potentially change. It makes this, uh, the learning in this layer cheaper and also safer, uh, in terms of the updates.

**[08:33](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=513s)** But these methods, they usually need benchmarks and explicit evaluators. They cannot be directly applied on, let's say, if you have a log and feedback, unless we turn those into, uh, replayable learning environments.

**[08:48](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=528s)** Right. In terms of l- uh, updating the harness, uh, I would highlight the two, uh, categories in, in this domain, in this layer. One is trace-to-harness approaches. Let's say you observe a log, you have some feedback on top of it, you can effectively ask a coding agent in order to analyze the log and improve the agent.

**[09:09](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=549s)** So this works on, uh, the case where we have log and feedback, but it is vibe-based. We don't know if even for that particular sample, if the change is effective because it is not testable, and we don't know what is the impact of it on other samples and other scenarios.

**[09:30](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=570s)** What, uh, might have been working previously, but with these changes might not work properly and create some hidden regressions. The other, uh, category that I wanna highlight is methods like GEPA and prompt search, where they mutate prompts, uh, they score different candidates, and they keep, uh, the winners using some search algorithms like evolutionary algorithms.

**[09:52](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=592s)** And these are-- these methods are testable, but they need benchmarks and explicit evaluators in order to have those, um, have those scorings.

**[10:04](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=604s)** And in the memory layer, uh, we effectively write down facts, and we distill skills so the agent doesn't rediscover them. Uh, it can happen in the information, um, memory layer, methods like Letta and Mem0, where they can effectively store a fact or correction.

**[10:25](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=625s)** And we have also methods, uh, through skill distillation that compress a successful trajectory into reusable how-to-do skill for the, for the agent. So this layer, in terms of the update, is cheapest and fastest.

**[10:41](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=641s)** It works directly on the cases where you only have log and feedback, but usually it is unverified because you don't, uh, have a way in order to test whether or not, uh, writing in a memory will resolve the issues that you have dealt with and whether or not it can potentially, um, create some regressions on some other

**[11:01](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=661s)** cases. With that, let me introduce a new subcategory of continual learning called verifiable continual learning.

**[11:10](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=670s)** In a verifiable continual learning, the goal is to improve an agent from its own experience, where every fix is proven to help and proven to break nothing that already worked.

**[11:22](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=682s)** And usually it involve-- it involves three steps, where we need to have an executable test where the failure becomes a task you can replay and grade. Then we need to have a measured delta where the update is scored on the test before and after.

**[11:36](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=696s)** And then we have a regression test. So prior tests still pass even after we make such changes to the agent.

**[11:47](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=707s)** So let's think about what are the principles of a practical verifiable continual learning first.

**[11:54](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=714s)** And I will argue there are four important principles that we need to keep in mind. So the first principle is replayability. We need to turn a one-off failure into a test that we can rerun.

**[12:07](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=727s)** Here, as I had mentioned previously, many cases we have log and feedback, but that is not testable. We need to lift it in a learning environment to simulate and evaluate the agent on a similar pattern, on a similar scenario, so everything becomes testable based on that simulation and evaluation environment.

**[12:31](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=751s)** So that's basically the first principle that we need to have. The second principle is holisticness. One failure may have several causes and several possible repairs. You know, let me give you an example.

**[12:43](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=763s)** Let's say you have an agent that cites a stale policy and skips the required escalation. The issue might come from the memory where you have some stale fact. It can come from, uh, not optimized prompt.

**[12:55](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=775s)** It might come from a tool that doesn't normalize the policy. It might come from the workflow that we need to add escalation gate before refund. It might come from the model.

**[13:05](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=785s)** Maybe the model is not a good model in order to have a strong reasoning. So here we need to route the fix to the right layers that explains the failure with the smallest durable change to the agent.

**[13:20](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=800s)** And that is basically the principle of holisticness in verifiable continual learning. The third principle is lifelongness. A new fix must improve the new case without breaking the past. Let's consider this setup where we already optimized the agent on K past learning environments, and a new failure comes, and we turn that into a learning environment, EK plus one.

**[13:44](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=824s)** What do you want to change? So the first approach is, okay, just focus on this new learning environment, but that can create regression on the past behavior, on the past learning environments that the agent was successful.

**[13:59](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=839s)** A better approach is a regression-aware learning, where the regression is not be treated as a post hoc approach, but as a mechanism within the optimization itself. So here we are fixing the recent failures subject to having no regression on the past, uh, learning environments.

**[14:19](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=859s)** And obviously, this needs to be done in a efficient manner, so it doesn't scale even linearly with K because K can grow, and the complexity of this approach can, uh, can, uh, can be very, can be very high.

**[14:38](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=878s)** And the last but not least principle is the efficiency. This continual learning loop needs to run frequently, and we need to have efficiency in, uh, different layers in updates to the agent.

**[14:54](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=894s)** So sometimes the change can be cheap, like for example, writing something in the memory can be medium in terms of the complexity by changing the prompt or harness, and sometimes it can be very expensive by

**[15:11](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=911s)** changing the weights of the model. Also, efficiency should be in the optimization loop itself, especially when we have regression-aware optimization, and regression is treated within the loop, uh, not as a post hoc approach.

**[15:31](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=931s)** To sum up, these are the four principles of a practical verifiable continual learning: replayability, holisticness, lifelongness, and efficiency.

**[15:44](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=944s)** And this is what we have been working on at RELAI to create a verifiable continual learning engine for AI agents based on these four principles.

**[15:56](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=956s)** In particular, here's how RELAI's learning loop, uh, runs. You can start with some signals to, uh, to this loop. It can be logs, feedback, or even instructions and prompts.

**[16:11](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=971s)** We lift those in-- those signals to replayable learning environments. So that's based on the replayability principle. This makes everything that follows testable and verifiable. Then we do root cause analysis and route the fixes to the right layer of the agent.

**[16:31](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=991s)** It can be memory, it can be model, or it can be harness. That touches the holisticness principle that I described. We have regression-aware optimization. Regression is not being treated as a post hoc approach, so that touches the lifelongness principle that I mentioned.

**[16:51](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=1011s)** And obviously, this loop should run efficiently. That touches the efficiency principle. So the output of this is a reviewable version update to the agent explaining what changes in the agent during this loop and why, uh, those changes are, um, are improving the agent without creating regression.

**[17:17](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=1037s)** The beauty of it is you can add a VCL, verifiable continual learning, to your current agent in just two commands. So the first one, uh, is a one-time setup.

**[17:30](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=1050s)** Uh, you create a learning harness in your agent. You can use your own LLM, and, uh, your, uh, agent can be, uh, built on top of any of available major agent frameworks.

**[17:44](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=1064s)** And then after that, you need two commands in order to activate this learning loop. You can create learning environments using various type of signals that you can have, either a log, logged feedback, or some instructions, and then you can call relai optimize in order to use holistic lifelong optimizer to improve the agent.

**[18:05](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=1085s)** And the output is a optimized version, a pull request that you can review, and you can use it in order to improve your agent.

**[18:16](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=1096s)** So let's look at, uh, how it actually works in practice. Uh, we built a Continual learning benchmark on a fictional support agent case, uh, where we have reproducible test beds for, uh, continual learning in a tool-using support agent.

**[18:36](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=1116s)** So we have a single source of truth, and the policies are interacting for, uh, this agent to be handling. So we have deterministic evaluators, and we also build this benchmark in a way that it has some regression traps.

**[18:54](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=1134s)** So if the optimizer focuses on overfitting on the latest fix, it can potentially break, uh, whether, uh, what the agent was previously successful on other tasks.

**[19:08](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=1148s)** So let's say we have an agent. Um, we don't even have logs or anything, and we wanna just see how the agent is behaving, uh, let's say when a caller is rude and adversarial.

**[19:21](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=1161s)** So simply, we can create a learning environment using such instruction. And what it will do, it will create a learning environment to simulate and evaluate the agent. Uh, the simulator will include personas, intent, mock, uh, or real tools, and also the learning environment contain evaluators in order to define success metrics.

**[19:45](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=1185s)** All of these are produced from just one interactive command.

**[19:51](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=1191s)** And after that, we can just simulate the agent using this learning environment, see how it behaves. Okay, the score is, uh, not too, uh, high. It is eighty-seven percent, and, uh, in particular, there are two, um, evaluators that, uh, basically show very low scores, uh, of agent in this environment.

**[20:13](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=1213s)** So these are some of the failures that we observe. How to improve such failures? We can do that by calling relai optimize with certain number of rollouts. And as you can see, the average improvement, uh, can be, um, uh, quite high.

**[20:28](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=1228s)** Uh, it is ten percent improvement on average just with one loop, and the score increases to ninety-seven percent from eighty-seven percent.

**[20:37](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=1237s)** Okay. Now let's consider the case that now the agent is in production. Now you have a log, you have an agent session that isn't, um, not desired, and you have a feedback.

**[20:48](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=1248s)** For example, you can say, "Keep fast eligible refunds, but do not generalize generosity beyond refund thresholds." So that's a feedback on the agent behavior. Again, the flow is the same.

**[20:59](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=1259s)** So we lift it into a replayable learning environment, and we call relai optimize in order to mitigate this, uh, issue. Use this feedback without creating regression of the agent behavior in past environments.

**[21:14](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=1274s)** And this is lifelong, so you can keep doing that, uh, to improve the agent without breaking what already works, and it is compounding. This is verifiable continual learning in practice, where each update is tested, every gain is measured, and nothing that already works breaks during this optimization.

**[21:35](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=1295s)** So that's it for, uh, today and for this talk. So there are three, uh, key takeaways that I wanna highlight. The first one is agent continual learning is not necessarily model fine-tuning.

**[21:48](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=1308s)** The updates and many useful updates can happen in the harness and memory layer. So the second takeaway is production logs are not learning environments. We need to transform them into replayable learning environments to simulate and evaluate the agent on the same patterns and scenarios.

**[22:04](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=1324s)** And the third takeaway is that the frontier is regression-aware continual improvement, where when fixing the new failure, we verify that we don't forget the old ones. We don't create regression.

**[22:18](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=1338s)** So that's verifiable continual learning built on four principles: replayability, holisticness, lifelongness, and efficiency. And if you wanna try, um, our VCL and apply it to your agent, you can, uh, use it today at relai.ai.

**[22:33](https://www.youtube.com/watch?v=2IxD9OB3XuQ&t=1353s)** Thank you.
