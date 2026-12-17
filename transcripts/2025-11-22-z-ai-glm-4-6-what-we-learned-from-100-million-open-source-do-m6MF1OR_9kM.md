---
title: "Z.ai GLM 4.6: What We Learned From 100 Million Open Source Downloads — Yuxuan Zhang, Z.ai"
video_id: "m6MF1OR_9kM"
url: "https://www.youtube.com/watch?v=m6MF1OR_9kM"
upload_date: "2025-11-22"
date_precision: "exact"
duration: "19:39"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2658
---

# Z.ai GLM 4.6: What We Learned From 100 Million Open Source Downloads — Yuxuan Zhang, Z.ai

[Watch on YouTube](https://www.youtube.com/watch?v=m6MF1OR_9kM) · uploaded 2025-11-22 · 19:39 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/m6MF1OR_9kM-z-ai-glm-4-6-what))

## Transcript

**[00:01](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=1s)** Hello, everyone. I'm Zhang Yuxuan from Z.ai, and I'm very happy to here to talk about our latest model series, uh, GLM-4.6 series. And let's jump right in.

**[00:18](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=18s)** First, uh, I will introduce the GLM series model. GLM-4.6 is not our first open source model. Since 2022, starting from the very first GLM-130B, we have been quite serious about open source our work.

**[00:37](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=37s)** Over the years, we have released a whole family of models such as ChatGLM-6B for language model and the CogVLM for vision understanding, CogView for image generation, uh, the CogVideo for video generation, and very, uh, many more across the different domains.

**[00:55](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=55s)** And on this slide, you can see a map of our open source models so far, uh, includes the different color, such as white is for the language model, the serie-- uh, GLM series, and the pink for the multi-modal understanding, such as the CogVLM and now it's called GLM-V.

**[01:13](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=73s)** And the green one is for image generation, and the yellow is for video generation.

**[01:20](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=80s)** Uh, 2025 is our open source year of... In this year, we added even more models, including the GLM-4-0414 dense model, including like 9B and 32B, and the GLM-4.5, GLM-4.6 and MoE series model, which is actually our first MoE models family.

**[01:44](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=104s)** So up to now, we have released over 65 model in total, across platforms like Hugging Face, ModelScope, and others. We have already passed one hundred million downloads.

**[01:59](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=119s)** If you search for the GLM or CogVideo on GitHub, you will find 1,500 community projects built on top of them, and it's much a community-driven ecosystem now.

**[02:13](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=133s)** Let's move to, uh, GLM-4.6. Uh, I will introduce it now.

**[02:20](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=140s)** So GLM-4.6 is our latest flagship model. On many public benchmark, especially in math and coding, GLM-4.6 shows a clear gain over GLM-4.5. It also outperforms open source model released in the same period, like DeepSeek V3.2, and even beats commercial models such as the Claude Sonnet 4 on several

**[02:45](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=165s)** benchmarks. Mm, of course, if we compare to like Claude Sonnet 4.5, there's still a noticeable, uh, noticeable gap. So we are not claiming we've topped everything, but we're getting closer and closer.

**[02:58](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=178s)** So, uh, but what makes us especially happy is here is, um, LM Arena, uh, this benchmark.

**[03:07](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=187s)** Uh, it is, uh, which is closer to real user preference and on LM Arena, GLM-4.6 is tied for number one together with G-GPT-5 and the Claude, Claude Sonnet 4.5, and it's the only open source model here.

**[03:22](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=202s)** And so I'm very happy, appreciate, and also thanks all developer who try to-- who try our model and voice their voice. So let's move to the CC-Bench.

**[03:36](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=216s)** So beside the usual benchmark, we also build our own dataset called the CC-Bench here. We want to test agent-style coding in realistic workflow, not just isolate LeetCode problem. So we built a agent coding test platform based on the Claude Code.

**[03:54](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=234s)** And on top of that, we create CC-Bench V1.1. So compared with version one, version one, uh, the new version added 22 hard coding task, and we systematically evaluate Claude Code Sonnet 4, uh, Claude Sonnet 4 and GLM-4.5, like Kimi K2 and the DeepSeek V3.1 Terminus.

**[04:18](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=258s)** In total, CC-Bench have 74 tasks. It's covering the front-end development and internal tool development in the data analytics, and also algorithm implementation. So for every model, we record the full agent trajectory, the planning step, the tool calls, and code edits, and execution.

**[04:39](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=279s)** We fully open source this benchmark, so you can check all the link, uh, below in the Hugging Face. And GLM-4.6 made a clear jump over GLM-4.5, and over perf- uh, overall performance is close to Claude Sonnet 4 with about 68.6% win rate, while being significant better than other open source baseline.

**[05:01](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=301s)** So, uh, where does the performance come from? A lot, uh, is let's talk about GLM-4.6 training. And in this pre-- uh, we will start from the data and training design.

**[05:15](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=315s)** First part is the general pre-training. So we start with about 15 billion, uh, 15 trillion tokens of the general-purpose data, includes web page, books, uh, encyclopedia, and then multi, uh, multi, uh, multilingual content, and so on.

**[05:33](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=333s)** So this stage is all about building a strong all-rounder base model. The context length here is, uh, 4,000 tokens, and the next step is coding and reasoning continual pre-training.

**[05:46](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=346s)** So on top of that base with about seven trillion token of extra code and reasoning data. So it's part of this co-- uh, part of this con- comes from the high quality open source repos, and another part is math, science, and complex program with full step-by-step reasoning.

**[06:05](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=365s)** Then we come to the mid-training. So we move to repo-level codes, uh, include the multiple files, issues, and pull requests, and the diffs from the same project. And all of this packed into the one long context.

**[06:20](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=380s)** Then the goal is to teach the model the following across files and understand the change, and to also understand the pull request patch change, and read the real project structure end to end.

**[06:35](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=395s)** So at this stage, we extend the context to thirty-two thousand, and, and model can basically see the key file of a medium-sized repo on the one shot.

**[06:47](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=407s)** Then as a synthetic reasoning data, we added about five hundred billion token of synthetic reasoning data. So it covers the math, science, and algorithm with explicit thinking trace. So it means the lay of the groundwork of future agent behavior, like breaking down the task, reflect, uh, reflecting on the mistake, and doing long-chain reasoning.

**[07:10](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=430s)** Uh, the next step is the long context and agent data. Uh, finally, we use about one hundred billion token of a long context and agent data here. The sequence length is now pushed further to one hundred eighty, uh, twenty, uh, one hundred and twenty-eight thousand.

**[07:26](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=446s)** For GLM-4.6 is two hundred thousand. So the model can handle full documents, the whole data, uh, code base, and very long chats. At the same time, we feed lots of agent trajectory.

**[07:38](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=458s)** So include like multi-step tool calls, the search, and the code execution, uh, like et cetera. So, uh, in this slide, improve the model long-context capability and the agent capability.

**[07:51](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=471s)** Also, in this slide, we introduce slime. Um, it's our reinforcement learning framework based on SGLang in-inference stack. Uh, in practice, uh, we design an in-house RL training framework here, and we also open source it.

**[08:09](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=489s)** Uh, we found that the different RL tasks need very different system design.

**[08:14](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=494s)** Mm. For short reasoning tasks, like the math or the code completion, so the best setup is, uh, co-located, uh, serial architecture. So we training and inference set in the same GPU, so after one batch update weight, so the next batch immediately then perform the latest policy.

**[08:33](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=513s)** This squeeze the most of GPU memory and compute. Um, but for agent tasks, and for example, the real software engineering, uh,

**[08:43](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=523s)** usually have m-many steps. Like for example, open the browser and hit, uh, backend API and wait for the external response, um, et cetera. So if we force every worker to stay in the same pace, the whole system will get dragged down by the slowest few tasks and the GPUs sit, uh, idle.

**[09:03](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=543s)** For in slime, we decide a hybrid architecture to support both, uh, synchronous and asynchronous modes. If you look at the diagram, the blue part is Megatron batch training engine with read/write data buffer and updates weights.

**[09:21](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=561s)** And the green part is high-throughput SGLang inference cluster. So with the routing function of dispatch request, and in the middle, the data buffer act like the shared memory systems.

**[09:32](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=572s)** So one side connect training and the other side different agent environments. For regular reinforcement learning tasks, we keep training and inf, uh, inference on the same GPU pool using with the synchronous mode, and the dynamic sampling, instant update, and the maximum throughput.

**[09:49](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=589s)** Once we switch to complex agent tasks, we move to a decoupled and asynchronous mode. So the rollout side talks directly to real environments and just keep regenerate trajectory and write them into the buffer.

**[10:02](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=602s)** And then the training side consume the data at its own pace, update the me-- model, and, uh, periodically push new weight back to the rollout worker.

**[10:14](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=614s)** So the nice thing is, even if some tasks super slow, they don't block the whole training pipeline. So on top of that, we have done a bunch of efficiency optimization.

**[10:25](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=625s)** Mm. Like the main training still run BF16 for, uh, stability, but after each policy update, we do blockwise FP8 quantization on the latest weights, and send the FP8 version to the rollout worker.

**[10:42](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=642s)** So the most expensive part, the data generation and running FP8 with much higher throughput while training these still keep BF, BF16 precision. So in practice, we will get the benefit for accuracy and speed in this framework.

**[11:00](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=660s)** Now let's zoom in reasoning RL, and in this slide with some plots. So the first one is about the two-stage curriculum we use. We don't train on a fixed data set from start to finish.

**[11:12](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=672s)** Instead, we use a two-stage difficulty curriculum. In stage one, we use medium difficulty problem. In each batch, some answer are right and some are wrong. So the rewards have variance, and the gradient are meaningful.

**[11:26](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=686s)** When the model gets stronger, we switch to extremely hard problem in stage two. But with five hundred and twelve samples, we can still occasionally get a correct solution. So you can see on the plots, the blue curve is our method.

**[11:41](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=701s)** After switching to the hard problem, the curve is keep going up. However, use the, uh, medium difficulty the way, uh, is not on the red curve. The next picture is about a single, uh, stage reinforcement learning at sixty-four thousand tokens.

**[11:58](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=718s)** Mm. Some previous works suggest multi-stage reasoning, uh, reinforcement learning. For is that, uh, uh, for example, is theme there is 32, then 48, and finally six-- uh, 64. But we found that for model that has already been trained with 64,000 token, uh, SFT, those shorter RL chains actually make it forget its long-context

**[12:23](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=743s)** ability. So average output length, and the final, uh, 64K-token stage can't fully recover the loss. So the red curve here is our approach, which starts directly with 40, uh, 64,000, uh, token and train in one single stage to the end.

**[12:44](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=764s)** It's clearly outperformed in the blue middle, uh, multi-stage curve. Uh,

**[12:51](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=771s)** the, the picture below is for the code RL. So on the left bottom plot, we compare two ways of computing the loss for code RL. So the blue one is classic sequence mean loss.

**[13:04](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=784s)** Each sequence has one loss value, and the red one is our token-based mean loss, which average over token instead of sequence. The token-based version converge faster and more sta-steadily, and it reduce the tendency to generate very short template answer just to gain the reward.

**[13:24](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=804s)** In the right, you can see the data. Uh, we do get a science re, uh, reinforcement learning on GPQA dataset, and the message is almost the opposite of more data is better.

**[13:38](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=818s)** The red curve, red curve is trained only the small set of expert-verified, but high-quality multiple-choice questions, and the blue curve use mixed quality data. So this result that a small but clean data set gives much better performance.

**[13:58](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=838s)** So for scientific reasoning, data quality really matters more than raw size.

**[14:06](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=846s)** After talking about GLM-4.6 language model, we move to the multimodal model.

**[14:14](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=854s)** GLM-4.5V supports the both image and the video understanding. It is our latest visual understanding model, and go-- and on grounding and the image understanding benchmark, it shows strong performance and clear advantages over other open source model released around the same time.

**[14:35](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=875s)** So architecturally, we have the three main parts here.

**[14:41](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=881s)** The one is a vision transformer encoder backbone, and then, then it's like with MLP projector, and the final is GLM-4.5 base model as decoder. So we try hard to keep the visual input as original as possible.

**[14:58](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=898s)** So the model can see the image native resolution and aspect ratio instead of forcing everything into a fixed square. So this matches a lot of UI screenshots and also long vertical image and the PowerPoint slides.

**[15:12](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=912s)** So for the video, we in-- also insert a time index token after each frame. Basically tell the model this is the first scene, and this is the second scene, and that help it understand the temporal order and event, which is crucial for action understanding and step-by-step re, uh, procedures.

**[15:32](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=932s)** Uh, we also use a method, uh, as we researched before Co-- uh, in CogAgent. Now, the GUI agent capability is also supported on GLM-4.5V. So it can, like, uh, it can also help you to control a computer and also, like, a website to control, uh...

**[15:50](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=950s)** It can use the mouse or the keyboard touching and to communicate with, uh, uh, browser, also computer or mobile environments.

**[16:02](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=962s)** So how to use GLM-4.6 or GLM-4.5V model?

**[16:07](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=967s)** The first one is using open source weights. Uh, as we know, this, both these two model is open source, so you can use the SGLang or vLLM or other framework to inference it.

**[16:20](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=980s)** Uh, along with the weights, uh, on the release day, we already had SGLang and the vLLM integrate ready, and we also work with very sup-- popular open source frameworks like LLaMA-Factory or ms-swift.

**[16:33](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=993s)** So thank you to this community. There you have-- You can choose, uh, any framework you want and to try our model. But

**[16:42](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=1002s)** GLM, uh, GLM-4.6 model is a large model with, like, more than 305, uh, 355 billion parameter. So if you don't have that H100 or, like, other, uh, GPU, there's an easier way to, uh, use our model.

**[17:02](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=1022s)** So in this slide, we show the deploy, uh, commands of using SGLang or the vLLM here.

**[17:10](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=1030s)** The next slide, uh, we can use the GLM on the Z.ai, uh, Z.ai. This is a website, and you can try GLM, uh, directly, and you can use it writing code, you can use it to generate PowerPoint, and then also on.

**[17:28](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=1048s)** And in this, uh, demo is, uh, using

**[17:33](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=1053s)** one command to write the Google searching in our [REDACTED:url], uh, demo. So you can just, uh, communicate with it.

**[17:44](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=1064s)** And also, GLM is famous in coding capability. So it also provides the GLM coding plan, which connects GLM with tools and our plugins like Claude Code or other coding develop tool, uh, develop tools, and to provide a very strong coding assistant experience.

**[18:06](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=1086s)** We also have a short demo video that, uh, show how to replace, uh, a old model in a Claude Code lifestyle with GLM-4.6 here. And you can, uh, see the...

**[18:18](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=1098s)** You can watch this on YouTube. Then is the, uh, our community activity.

**[18:29](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=1109s)** Beyond today talk, we are regularly host events both online and offline. So whenever we release a new model, we usually run the several community session afterwards. Uh, as the first one, there is AMA in the Reddit, and we also have some, uh, we also have some, uh, offline, um, on-site, uh, techno- uh, technology sharing, so you can

**[18:52](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=1132s)** join us. The final, uh, slide is some important links you may to know, uh, is about website, uh, as I would, as I mentioned before, to try GLM model at Z.ai and also our API on here.

**[19:11](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=1151s)** Then we also provide GLM-4.6 technical bo-- uh, technical blog, uh, GLM-4.5 tech reports. Uh, you can check it, and if you want to join our community, here is the Discord link.

**[19:25](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=1165s)** And also the GitHub link is below with the open source model, including the, uh, README to how to u- deploy on the open source method. That's all of today.

**[19:36](https://www.youtube.com/watch?v=m6MF1OR_9kM&t=1176s)** Thank you very much.
