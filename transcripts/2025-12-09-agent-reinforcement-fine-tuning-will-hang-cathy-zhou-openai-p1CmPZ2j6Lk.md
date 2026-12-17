---
title: "Agent Reinforcement Fine Tuning – Will Hang & Cathy Zhou, OpenAI"
video_id: "p1CmPZ2j6Lk"
url: "https://www.youtube.com/watch?v=p1CmPZ2j6Lk"
upload_date: "2025-12-09"
date_precision: "exact"
duration: "16:55"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2880
---

# Agent Reinforcement Fine Tuning – Will Hang & Cathy Zhou, OpenAI

[Watch on YouTube](https://www.youtube.com/watch?v=p1CmPZ2j6Lk) · uploaded 2025-12-09 · 16:55 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/p1CmPZ2j6Lk-agent-reinforcement-fine-tuning))

## Transcript

**[00:00](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=0s)** [on-hold music]

**[00:21](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=21s)** Hey, everyone, I'm Will.

**[00:22](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=22s)** And I'm Cathy, and we're on the fine-tuning team at OpenAI.

**[00:26](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=26s)** And we're super excited to talk to you today about Agent RFT, the most powerful way to enhance the performance of your agents. So you're probably joining us today because you're building an agent for your business and you'd like to improve its performance.

**[00:39](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=39s)** So let's first start by talking about what an agent actually is. What makes an agent different from a regular model is its ability to interact with the outside world to complete a task, to get things done on its own without having to go through you all the time.

**[00:52](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=52s)** So this agent needs to have access to tools. For example, if you're building a coding agent, it's gotta have access to a terminal, a code interpreter, or maybe even an entire code base.

**[01:01](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=61s)** But these agents aren't just blindly calling tools. They're reasoning at the same time. The way that we think about these agents is that their interactions with the outside world, such as tool calls, are interleaved with their reasoning traces in the same context window.

**[01:16](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=76s)** So an example of an agent that we've built in-house using this paradigm is Codex. Codex is our flagship coding agent. It has access to a wide range of tools to complete coding tasks end to end, like writing unit tests or submitting large diffs to your code base that are hopefully correct.

**[01:33](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=93s)** Um, some tools are exposed as terminal commands, and other tools are custom functions the model can call to invoke, say, a planning workflow. So now how do we make our agents better?

**[01:44](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=104s)** We're all probably pretty familiar with, uh, frontline techniques to improve the performance of agents. For example, for starters, prompt engineering or prompt optimization. Prompting, you can steer model or agent behavior to align more with your preferences.

**[01:58](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=118s)** But let's say you still wanna squeeze more juice out of your task, well, you can then turn to task optimization. You can simplify the task. You can add better guardrails around the task.

**[02:08](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=128s)** You can add and subtract tools, or you can change tool behavior to work better for the agent. But let's say you still wanna squeeze even more juice out of that task.

**[02:18](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=138s)** You've tried all these approaches, and you still want better performance. So that's where you would turn to fine-tuning. Fine-tuning is a way to train the a- agent end to end on your task to achieve even better performance by changing the weights of the model.

**[02:33](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=153s)** And Agent Reinforcement Fine-Tuning, or Agent RFT, is the way to do this, or it's the way that we would like you all to do this. Um, Agent RFT changes the weights of the model according to a learning signal that you specify to teach the model what good behavior and what bad behavior looks like.

**[02:47](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=167s)** And during training, the agent will explore many different ways of calling your tools to solve your task. So we've introduced several major new additions to the RFT product. Um, first off, the model can now call your tools via your endpoints that are hosted in the public internet, um, and after each rollout will also invoke your custom reward

**[03:07](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=187s)** signal that's hosted via an endpoint. So these two additions actually mark the first time that we, we at OpenAI have allowed models to interact with the outside world during the training process.

**[03:18](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=198s)** So I think this is pretty cool. To summarize the benefits of Agent RFT, it helps you improve the performance of your reasoning models, but more specifically, the reasoning models that have to call tools and interact with the outside world to get things done in a multi-step fashion.

**[03:35](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=215s)** Agent RFT is also quite sample efficient. We've seen people get success from literally only using, like, ten examples, which is pretty amazing. We'll go over specific examples of this when we deep dive into some of our customer spotlights.

**[03:46](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=226s)** And it results in a model that has lower latency and just works better for your tasks. So now let's dive a little bit deeper into how all this works.

**[03:54](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=234s)** Uh, one of the challenges with making agents work with your specific business context is that your environment, your world, might just be different from how we train our models in-house.

**[04:05](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=245s)** So this phenomenon in ML is called domain shift, and it can result in an agent that doesn't quite call your tools that, that well. Might call a tool too many times, or it might just straight up shove wrong inputs into your tools.

**[04:18](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=258s)** Agent RFT can readapt the model to your domain through this weight changing training process that results in an agent that actually understands your environment, and this has some really nice properties, obviously, better ML performance.

**[04:32](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=272s)** It trains the model to use tools better, and it trains the model to reason over the outputs of those tools better. All this is learned organically by the model while it explores the search space, all the possible ways of interacting with your environment and hill climbing on your reward.

**[04:48](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=288s)** Another really nice property that results from this is the ability to achieve much lower latencies by making sure that the model stays within a given tool call budget and doesn't go over that limit.

**[04:58](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=298s)** So we can actually impose this penalty that, you know, penalizes the model for going over that budget. What actually happens is the model learns to stay within that budget while preserving or exceeding the original ML performance.

**[05:11](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=311s)** So to dive a little bit deeper into what happens at a systems level, uh, for each agent rollout, we'll produce this unique identifier that specifies that that's that particular rollout, and we will associate all the tool calls that we make into your system with that UUID.

**[05:27](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=327s)** And so we do this for every tool call so that you can keep track of a trajectory as it evolves, so that when we emit that final answer at the very end, you can then associate that final answer with all the context that you've maintained so far, and you can just pass this whole thing as a holistic

**[05:42](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=342s)** grading context into your grader. Now, we don't recommend everyone or anyone just use Agent RFT right off the bat. Uh, there's a process that we'd like you all to follow.

**[05:52](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=352s)** You first wanna make sure that your training data set and your eval data set closely match your production traffic. You do not want any drift whatsoever. Then you want to ground yourself in a baseline.

**[06:02](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=362s)** You wanna run your base model against these data sets so that you kind of understand what to expect performance-wise, so that you can then hill climb From there. And then you want to optimize performance using some of the techniques that we talked about prior, like prompt or task optimization, and only then, when you still feel like you've

**[06:21](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=381s)** squeezed all the juice out of the task, but you still want more, more juice, you would turn to Agent RFT to push the frontier for your task. So now I'm gonna turn it over to Cathy to talk about how some of our partners have really pushed that frontier.

**[06:36](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=396s)** Yeah, so now that we learned how Agent RFT works and how, when you should use it, I'll show you some coding-related examples of how our customers were able to use Agent RFT to make their agents better, and also highlight some key takeaways that you can apply when optimizing your own agents.

**[06:52](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=412s)** So a few months ago, we partnered with Cognition, who use Agent RFT on their code-edit planning phase. This is the part where Devin inspects a repo and run sh- runs shell tools like grep and file reads to decide which exact files to edit.

**[07:08](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=428s)** To train this behavior, they built a data set of user queries paired with actual files that s- that users has modified, and they used the F1 score of the selected files as the reward.

**[07:18](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=438s)** This F1 score is really great because it balances between the pr- precision and the recall. So this ensures that the agent doesn't return too many inaccurate files or misses the critical ones.

**[07:31](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=451s)** They also build extremely robust in- r- infrastructure to support this training. So in this case, for each individual trajectory, they spun up a, a VM to manage the code base, to execute the tool calls, and grade the final answer.

**[07:45](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=465s)** These VMs make sure that the environment is isolated so that the shell tools will not affect each other in different rollouts. We saw two important takeaways from Cognition's use case.

**[07:57](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=477s)** First, data quality and the volume really matters. So at first, they fine-tuned on a data set of around 100 examples and were able to get a five-point improvement. But when they scaled to 1,000 examples, the improvement jumped to 10 points.

**[08:12](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=492s)** So the number of high-quality examples you provide can very directly translate to a better agent behavior. Second, we also learned that RFT is really good for learning to call tools in parallel.

**[08:26](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=506s)** So in this case, the model would i- initially take eight to 10 steps, alternating between generating tokens in its reasoning to actually calling the tools. After RFT, the agent launches many tool calls in parallel at the very first step, so this was able to reduce that number down to four.

**[08:46](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=526s)** And in this use case, the speed-up was especially important because they wanted Devin to start producing edits quickly.

**[08:55](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=535s)** And now I wanna highlight a different use case. Qodo is building a code review agent, and a key piece of that is a deep research agent that answers developer questions on large code bases.

**[09:07](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=547s)** To improve this deep research agent, they trained GPT-5 to answer coding questions by calling tools like search and retrieve over the repository. They assembled around 1,000 authentic question and answer pairs from eight different, uh, repositories and rewarded the model using the recall of how many relevant facts the agent were able to retrieve.

**[09:33](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=573s)** With RFT, the agent improved by 6%, and it was using fewer tool calls and output tokens. And what we found most interesting is this graph, where it shows how RFT shifted the distribution of the number of tool calls.

**[09:49](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=589s)** So with base GPT-5, the agent will occasionally fall into these bad runs, where there were more than 15 tool calls in a single sample. This is very slow and also can lead to some inconsistent behaviors.

**[10:02](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=602s)** So after RFT, these tool calls that are very long tail, um, disappeared, and the, the sh- the distribution centered to just around two to four tool calls. In this setup, RFT didn't just improve, uh, accuracy, it also stabilized the agent's behavior in elimi- eliminating these P95 long-tail cases, and this is very important for production use cases where

**[10:26](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=626s)** your latency will matter. Next, I wanna share how Cosine build coding agents for large and complex enterprise co- uh, enterprise cod- code bases with Agent RFT. To make this work, they trained the agent on a very comprehensive set of 30 tools, such as file read, keyword search, session terminal, browser sessions, et cetera.

**[10:51](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=651s)** And they've also built a very strict grader. So they observed that the model, um, originally, when they were providing mo- the model with partial credits and ch- uh, points for just trying out things, um, it didn't get really good results because the model would start to optimize things on coding style and tone.

**[11:10](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=670s)** Um, so at first, they want to really make sure the agent ships working code. And so based on that, they give the model the reward only when the final code passes the test.

**[11:22](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=682s)** And because the grader is very strict, it can sometimes give sparse rewards. In that case, um, GPT-5 is also, like, is actually very great because it can give us some samples that work.

**[11:34](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=694s)** So, um, Cosine also boosted the batch size, and they increased the amount of compute so that there is even more samples that can give us positive rewards. So it's not like every single sample in the batch would give us zero reward.

**[11:48](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=708s)** Once the code is correct, um, they also have a custom LLM that would judge by the style and tone, so it will penalize verbosity, emojis, or anything that feels unprofessional.

**[11:59](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=719s)** Finally, the grader will reward the agents that validate their own work, so this means running tests, inspecting terminal outputs, and also checking linting before calling out a success.

**[12:12](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=732s)** And after training with this very thoughtful set of tools and graders, Cosine was able to reach the state of the art on a lot of different benchmarks over here, and they also got a much much faster agent.

**[12:27](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=747s)** So like in earlier examples, RFT shifted this, this distribution of tool calls, and the agent stopped taking these extremely long trajectories. In this case, there was sometimes more than 100 messages in a single trajectory, and it converged to a much tighter and more efficient sequence of steps.

**[12:46](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=766s)** Lastly, Maco is a very interesting use case. They're building agents that write high- highly performant GPU kernels, which is traditionally very hard for LLMs because in normal use cases there's a lot more examples, but in this case, there's not a lot of example for kernels, especially if you're using new hardware platforms like NVIDIA B200s.

**[13:09](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=789s)** With Agent RFT, Maco trained GPT-5 to write fast kernels using only about 100 PyTorch prompts, and this was a major unlock. So we don't actually need that many samples and kernel data set in order to train a good model that produces kernels, and we just have to specify a good reward function.

**[13:31](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=811s)** In this case, specifying a good reward function is also very hard. Early in training, they observed that the model was reward hacking. So what they did was that they inspected the rollouts, and they found seven different cases where the model was hacking, and this include things like just, uh, returning the reference code or returning no-op kernels or

**[13:53](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=833s)** identity kernels. And they built a, a judge LLM to catch all of these seven cases and reward them with a zero. They also added a static analysis tool with a ab- abstract syntax tree to verify that the generated kernels actually exist, and they're actually being launched.

**[14:12](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=852s)** So after the-- they made sure that there was no reward hacking, they also scored on correctness and real speed-up compared to the PyTorch baseline.

**[14:22](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=862s)** Once all of these protections were in place, the agent got significantly better than GPT-5. And c- uh, Maco also used a really smart technique here to improve the performance even more.

**[14:33](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=873s)** They ran three different samples, and they took the best one out of the three. This allowed them to beat the state of the art by 72%. And yeah, I'll hand it back to Will.

**[14:45](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=885s)** Thanks a lot, Cathy. So, uh, now we want all of you, all of you in this room and beyond, to be as successful as the partners that Cathy just mentioned with Agent RFT.

**[14:54](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=894s)** So here are four key principles to ensure your success. First of all, you wanna make sure that your task is well-defined, well-constrained. There should be a clear, unambiguous definition of success.

**[15:05](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=905s)** You should have removed all subjectivity out of your task. Taste should not be a requirement to grade your task properly. Next, you do not want the model to feel surprised in production.

**[15:15](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=915s)** You wanna make sure that your train and eval data sets mirror your production traffic. So no, none of that domain shift that we talked about. You do not wanna introduce that domain shift on your own.

**[15:24](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=924s)** Um, next, and this is a really important part, you wanna make sure that through exploration, the model actually achieves better performance on a given data point if it samples more, so that it can learn from itself.

**[15:37](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=937s)** So what this means is if you take the maximum performance on a given data set, that should improve as you sample more from the model. So because of this, you should be able to see the, these variances from a given data point, so the model can learn from itself, learn what the difference between a good and a

**[15:52](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=952s)** bad rollout is for a given data point. And, uh, lastly, you wanna make sure that your reward function is not hackable. Hopefully, you've plugged up all the corner cases, all the edge cases, um, but also, hopefully, you've framed your task so that the reward is more continuous than binary.

**[16:09](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=969s)** The continuous reward actually allows the model to kind of inch up closer and closer to optimal performance, sort of like giving, giving a student partial credit, um, rather than, you know, slapping them all in the face or giving it a cookie, uh, if it gets stuff wrong or gets stuff right.

**[16:24](https://www.youtube.com/watch?v=p1CmPZ2j6Lk&t=984s)** So now in order to get started with Agent RFT, please contact your friendly neighborhood account director, and we're really excited to see what you all build with us. Thank you so much. [audience applauding] [upbeat music]
