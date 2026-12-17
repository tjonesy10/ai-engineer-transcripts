---
title: "The Future of Qwen: A Generalist Agent Model — Junyang Lin, Alibaba Qwen"
video_id: "b0xlsQ_6wUQ"
url: "https://www.youtube.com/watch?v=b0xlsQ_6wUQ"
upload_date: "2025-06-02"
date_precision: "exact"
duration: "25:14"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3967
---

# The Future of Qwen: A Generalist Agent Model — Junyang Lin, Alibaba Qwen

[Watch on YouTube](https://www.youtube.com/watch?v=b0xlsQ_6wUQ) · uploaded 2025-06-02 · 25:14 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/b0xlsQ_6wUQ-future-qwen-generalist-agent-model))

## Transcript

**[00:03](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=3s)** Hey, everyone. I'm Junyang from Qwen team, Alibaba Group. Very happy to be here in AI Engineer World's Fair 2025, and I'm very excited to share some progress about Qwen to all of you.

**[00:14](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=14s)** I think you guys know about Qwen and, uh, maybe you are developers. I'm very happy to share some more things about Qwen to all of you. Qwen is a lar...

**[00:23](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=23s)** a series of large language models and large multi-modal models and, uh, we have a dream of building a generalist model and generalist agent. And before I start, I would like to share some important links to all of you.

**[00:35](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=35s)** Uh, maybe you know our product, our chat interface, Qwen Chat, uh, which is, uh, chat.qwen.ai. Uh, it is very easy to use. You can interact with our latest models.

**[00:45](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=45s)** You can use our multi-modal models, uh, by uploading images and videos, and you can also interact with our omni models using voice chat and video chat. And there are some important features like WebDev and, um, deep research.

**[00:59](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=59s)** Welcome to enjoy it. And, uh, if you'd like to know more about technical details, you can check our blog, which is qwenlm.github.io. In our blog, uh, once we release something new, we often, uh, release a blog, so you would...

**[01:13](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=73s)** can know more about technical details, uh, through our blogs. Uh, as we keep open sourcing, so, uh, we have our codes in GitHub, and, uh, we have our checkpoints in, in Hugging Face, so you can download our checkpoints and play with our models.

**[01:28](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=88s)** Yeah. Um, so feel free to, uh, check our websites and enjoy them. Yep.

**[01:35](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=95s)** Um, in this year, just before the Spring Festival, we have released a very good instruction-tuned models. I think, uh, it's a very good basis, uh, for large language models, which is Qwen2.5-Max.

**[01:49](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=109s)** It is a very large MoE models, and we find that, um, in multiple benchmarks, uh, it achieves very, very competitive performance to the state-of-the-art models at that time, including Claude 3.5, GPT-4o, and DeepSeek-V3.

**[02:04](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=124s)** Uh, but we, uh, we, uh, we believe that there are more potential for a large language model, not just becoming an instruction-tuned model, but it can, uh, be smarter and smarter with reinforcement learning.

**[02:19](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=139s)** So we have dived into, uh, doing the research in reinforcement learning, and we finally found that, well, it is really amazing to see that u-using RL can increase its performance, especially in reasoning tasks like math and coding, uh, in-increase the performance quite consistently, uh, just like for, for AIME twenty, uh, twenty-four.

**[02:41](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=161s)** For a thirty-two billion parameter model, you, you can find that its performance, uh, starting from like sixty-five and is in-increasing until it is eighty. So it is really amazing to build a reasoning model like Q, uh, QwQ.

**[02:56](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=176s)** And also in Treble Arena, you can find that its performance, uh, it's also very competitive with even larger models, and it is in, uh, top fi- uh, fifteen for, for a long time.

**[03:07](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=187s)** So we would like to combine all our, uh, efforts, uh, in our research, uh, and development to build a stronger next generation models. So very, very recently, we have released Qwen3.

**[03:21](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=201s)** Qwen3 is our latest large language models, and we have released multiple sizes of dense and MoE models and a large number of models. Uh, first of all, I would like to share the...

**[03:33](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=213s)** a flagship model to all of you, which is a, um, twenty, uh, two hundred and thirty-five billion parameter model with a total number, but only activates twenty-two billion parameter models.

**[03:46](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=226s)** Um, uh, it is an MoE models. So it is actually efficient, but it's very effective in comparison with, uh, very top-tier models like o3-mini, and it's just lagging a little bit behind, uh, Gemini 2.5 Pro.

**[04:03](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=243s)** And also for, for our largest dense model, it is also very competitive as, uh, as well. And we have a very, very fast MoE models. It is relatively small.

**[04:15](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=255s)** Although it has thirty billion total parameter models, on-only activate three billion parameter models. But if you compare the performance with QwQ-32B, the MoE models, which only activates three billion parameter models, even can outcompete QwQ-32B in some tasks.

**[04:35](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=275s)** And for a even smaller models, very small, it is only four billion parameter models. But this time we have a lot of techniques, uh, in distillation, distilling large, uh, the knowledge from large models to small models.

**[04:49](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=289s)** We finally built a very good small models, and with thinking capabilities, it even shows competitiveness to the flagship model in our last ver... uh, iteration, like Qwen2.5-72B.

**[05:07](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=307s)** Yeah. So it is a really good model, and it is r-really worth a try for you to play with our four billion parameter model. And the four billion parameter model, and you can even deploy it in mobile devices.

**[05:19](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=319s)** Yeah. So for Qwen3, we have some important features, and the most important features this time, it is hybrid thinking mode. So what is hybrid thinking mode? Hybrid thinking mode means that you can use thinking and non-thinking in a single model.

**[05:39](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=339s)** We combine the two behaviors into a model. What is thinking mode? Uh, thinking is like, uh, before you answer the question, uh, with an, uh, detailed answer, you just start thinking.

**[05:54](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=354s)** You just reflect on yourself, explore possibilities. Finally, you find that, well, you are ready to answer the question, so you provide the answer. So, uh, like o1 and DeepSeek-R1, they have the thinking behavior.

**[06:08](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=368s)** Yeah. And for non-thinking mode, it is just the traditional, uh, instruction-tuned model. It's just like a chatbot without thinking, without lagging. It is just provide the answer. It is near instant.

**[06:23](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=383s)** But this might be the first time in the open source community that we combine the two modes, uh, into a single model. So you can use prompts or hyperparameters to control its behavior just as you like.

**[06:36](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=396s)** And once we dive into the hybrid thinking modes, we find that we can create a feature of dynamic thinking budget. So what is dynamic thinking budgets? For thinking budgets, which means the maximum thinking tokens.

**[06:51](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=411s)** For example, if you have thirty-two thousand tokens for your thinking budget, so, uh, for a task which requires thinking... For example, if you finish the thinking with, like, eight thousand tokens, it is, um, below thirty-two thousand.

**[07:11](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=431s)** Okay, fine. You finish thinking, provide the answer. It is good. But if you only have a thinking budget of four thousand tokens,

**[07:21](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=441s)** so, um, uh, if, if your thinking requires more than four thousand tokens, like it requires eight thousand tokens to finish your thinking, but you only have a budget of four thousand tokens.

**[07:33](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=453s)** So you will stop at four thousand tokens, which means that your thinking process is truncated. So, uh, we can check the performance with, uh, larger and larger thinking budgets, and you'll find that, well, the performance increased quite well with the increase of thinking budgets.

**[07:50](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=470s)** And, uh, with a very small thinking budget, uh, for example, in AIME twenty-four, it only achieved just over forty. But if you have a large thinking budget, like thirty-two thousand tokens, you can even achieve more than eighty.

**[08:04](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=484s)** It is really, really amazing with the thinking capabilities. So, uh, I hope you enjoy the hybrid thinking mode. You, you only single model to achieve thinking and non, non-thinking, and you'll find something, uh, good for you.

**[08:20](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=500s)** For example, uh, in your task, you require only, like, ninety-five, uh, uh, percent accuracy, and you'll find that, well, uh, for example,

**[08:31](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=511s)** y-you use only eight thousand tokens for your thinking budget, you can achieve over ninety-five percent. So that is quite well. You don't need to waste more tokens on your thinking, so you don't...

**[08:41](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=521s)** can keep your thinking budget with eight thousand tokens. This is only an example. We would like to explore the usages. Yeah. The next important features is that Qwen3 supports over one hundred and n-nineteen languages and dialects.

**[08:58](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=538s)** In Qwen2.5, it only supports twenty-nine languages, but this time we support over one hundred and nineteen languages and dialects. We have, uh, detailed, uh, names of, uh, the languages and the dialects that we support.

**[09:14](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=554s)** You can check it. I think it will be really good for global applications, and there are a lot of people, uh, previously, especially if they are us-using open-weight model.

**[09:25](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=565s)** The open-weight models don't support many languages quite well, so there will be more people that are capable of using, uh, large language models in, in their domains and in their languages.

**[09:38](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=578s)** Yeah. And we have spec, uh, specifically increased the capabilities, uh, in, uh, agents and codings, and especially we enhanced the support, uh, for MCP, which is, uh, really pop, popular, uh, very recently.

**[09:52](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=592s)** And, and these are two examples to show that, uh, our models, how to use tools during thinkings. You will find that, uh, it can think while it, uh, it is using a function calls to use the tools, and it gets the feedback from the environment and it keeps thinking.

**[10:12](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=612s)** So that would be a feature that we really prefer, which is the model is capable of thinking, but it is also capable of interacting with the environment and it keeps thinking.

**[10:24](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=624s)** It is really good for, like, uh, inference time scaling. And this is another example for the model to organize the desktop. So, uh, if it has the access to the file system, it can do things like that.

**[10:37](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=637s)** It thinks, uh, which tools should they use, and then it use the tools and gets the feedback and continues thinking while, uh, it, well, finish the u-using the tools and it finish the task and tell you that, well, you...

**[10:50](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=650s)** we have organized the de-desktop quite well. And these are two very simple e-, uh, examples to show that, uh, we have provided better and better support for, uh, agent capabilities.

**[11:02](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=662s)** And we not only would like our models to be a simple chatbot, we would like it to be really productive in our working life, to become a really, really productive agent.

**[11:12](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=672s)** Yeah. And, uh, these are three features of, um,

**[11:18](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=678s)** Qwen3. Yeah. Uh, we have open-weighted, uh, a lot of sizes, um, including two MoE models. Uh, a small MoE model has a total number of, uh, thirty billion and only activates three billion, but, uh, another one is two hundred and thirty-five billion activates, uh, twenty, twenty bi-, uh, twenty-two billion parameter models.

**[11:41](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=701s)** Yeah. We also have six dense models, and for smaller models, you can use it for testing and you can support draft models. But for four billion parameter model, models, you can deploy it, uh, on mobile devices and for thirty-two billion parameter models that, uh, these are models that, uh, you really prefer, and especially thirty-two billion parameter model.

**[12:01](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=721s)** It is strong. Uh, it is, shows competitiveness, and you can use it for doing, doing RL. You can deploy it, uh, uh, in, in your lo-local environment as well.

**[12:12](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=732s)** So we also, uh, open-weighted, um, uh, dense models as well. But we believe that in this year, maybe in the next years, the f-, uh, future trend is belonging to the MoE models.

**[12:23](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=743s)** So later, we will release more MoE models for you to use, and there will be better support in the open source community, like third-party frameworks, uh, for the MoE models as well.

**[12:34](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=754s)** Yeah. Besides building large language models, we are also building multi-modal models. We have focused quite a lot on vision language models and, uh, I think, uh, many of you maybe are using Qwen2-VL and now using Qwen2.5-VL, uh, which was released, uh, this year in January.

**[12:54](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=774s)** Uh, it achieves a very competitive performance, uh, in, uh, vision language, uh, benchmarks, uh, like understanding benchmarks like MMMU and also math benchmark like MathVista and also general, uh, a lot of general VQA, VQA benchmarks.

**[13:09](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=789s)** So it achieved a very good performance in the, uh, benchmarks for, uh, vision language understanding. Um, we also explored the capabilities of thinking for vision language models, so we have, uh, built QVQ as well, and we find inference time scaling with larger, uh, maximum thinking length, which is equivalent, uh, to the thinking budget that, uh, I talked

**[13:32](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=812s)** before. So if you have a larger thinking budget, it will achieve better and better performance, uh, in reasoning tasks especially, uh, uh, like mathematics. Uh, even for vision language models, it shows, uh, similar features as well.

**[13:48](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=828s)** Um, but for multi-modal models, we... what we really would like to do is to build an omni model which accepts multi modalities, uh, for the input and also it is capable of generating multiple modalities, uh, like text, vision and audio.

**[14:04](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=844s)** But this time, um, this is not a, a per- perfect state, but I think it's good. It's a relatively a small model, but we are really proud of this attempt.

**[14:14](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=854s)** It's a s- a seven billion large language model, it's based on it, but it is capable of accepting three modalities, including text, vision. Vision includes, uh, images and videos, and also, uh, it can accept, uh, au- audio, and this time it can generate text and audio.

**[14:32](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=872s)** Maybe in the future, our models m- might be capable of generating images, high quality images and videos. That would be a truly omni models. Now, for this omni model, it is, uh, it can be used in, uh, voice chat and video chat and text chat as well.

**[14:48](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=888s)** Yeah. Um, it achieved state-of-the-art performance, uh, in audio tasks, uh, for, for, for the same size models, like seven billion, uh, parameter models. Uh, but what surprised us a little bit is that, uh, it can even achieve better performance in vision language understanding tasks in comparison with Qwen2.5-VL seven billion.

**[15:09](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=909s)** Which means that, um, we can achieve very good performance for an omni model in vision language tasks. But a, a little bit that we had not done well, but we believe we can done, uh, we, we can do well, is that, uh, we should recover the performance drop in language tasks, uh, especially for its intelligence, uh, especially

**[15:33](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=933s)** for its, uh, agent tasks. I, I think we can recover it, uh, uh, by improving our data quality, improving our training, training methods. But now, um, there is still some room for improving, uh, uh, the model capabilities in different domains and different tasks.

**[15:49](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=949s)** Uh, and this is the, uh, omni models. And no matter what models, we keep open sourcing. We love open sourcing because open sourcing really helps us quite a lot, um, by, uh, the developers can give us some feedbacks to help us, uh, improve our models.

**[16:07](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=967s)** The interaction with the cape, uh, open source community, uh, makes us happy and makes us, um, we have more... We are more encouraged to build more good models to, for, for all of you.

**[16:20](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=980s)** Yeah. We have a lot of titled models, uh, in the open, uh, source communities, including LLMs and also coders, and Qwen2.5-Coder, uh, is something that, uh, uh, many people are using for local development.

**[16:34](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=994s)** And something that I can tell you that we are now building Qwen3 coders. I think you guys know about it, yeah? Um, we have many model sizes because w- we, we just believe that for each size there might be a lot of users.

**[16:48](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1008s)** And actually, there are. There are a lot of users, no matter very, very small models like zero point six billion parameter models. And there are large models, previously seventy-two billion dense models and now two hundred and thirty-five billion, uh, MoE models.

**[17:02](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1022s)** There are a lot of users that are using it. And they need quantized models, so we just provide quantized models in different formats, including GGUF, GPTQ, AWQ, and MLX for Apple as well.

**[17:14](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1034s)** We try to use Apache 2.0 for most models, so you can just use it freely. You can change the models freely, uh, in your business. You don't need to worry about too many things.

**[17:26](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1046s)** You don't need to ask us, uh, for the permission. You just directly use it. We hope that large language models and large multi-modal models or foundation models can help you create good applications.

**[17:39](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1059s)** And this is what we like to do. And, uh, as we are becoming popular and popular during these two years, so for Qwen models, uh, it should be supported by a lot of, maybe most, uh, re- uh, relative third-party frameworks and API platforms as well.

**[17:57](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1077s)** Yeah. And we are also building products. You know, we are also building products for, for you to interact with our models. We are building agents as well. And in our Qwen Chat, just as I, uh, mentioned before, we have some, uh, very good features.

**[18:12](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1092s)** This is something that I really like, which is called WebDev. Um, by entering WebDev, you just need to insert or input a very simple prompt. Uh, things like create a Twitter website, and you'll find that, well, it, it just generates a code, uh, and then, uh, some effects like artifacts.

**[18:33](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1113s)** So you, you have a website, uh- To, to see how, how it is shown. And you can also deploy it as well. You can deploy it and get the URL, share it to your friends to show that how creative you are.

**[18:45](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1125s)** You can also create, uh, a website, uh, for your product. For example, this is, mm, a very simple prompt. Create a sunscreen product introduction website, and you will have a very good website.

**[18:58](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1138s)** You can even click on the buttons as well. And for making a card, uh, not, not just making a website, just by making a card, well, it, it generates a card.

**[19:10](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1150s)** I, I really like the card. We, we often use the card in our Twitter. So, uh, our prompt is also simple. We give it a link. So based on the link, you just create a nice-looking card, and we provide more information to you.

**[19:25](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1165s)** You just based on the information and build a card for, for us. Yeah. Um, this is something I really, really like. WebDev, uh, uh, makes me more creative and helps me quite a lot to show our things to all...

**[19:40](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1180s)** to, to people all over the world. Yeah. We also have things like deep research. Uh, by doing deep research, um, you just need to ask it something to write a report, uh, in what you are interested in.

**[19:53](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1193s)** Mm, yeah, m-maybe like healthcare industry, maybe like artificial intelligence. Just ask. Give it a prompt, and it will ask you what you are going to focus on. You can tell it, and you...

**[20:07](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1207s)** or, or you can just say, "As you like." And it will start doing research. By making a plan first, and then doing the search step-by-step, writing parts step-by-step. Yeah.

**[20:21](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1221s)** And keep searching, and finally gives a comprehensive report to all of you. You can download our report via a PDF. We are still improving, uh, its quality by, uh, doing reinforcement learning to build a fine-tuned model specifically for deep research.

**[20:41](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1241s)** And we believe that there's still much room, uh, in this field. It is really hard to do reinforcement learning, uh, for this type. But, um, once you have built a good model for, uh, for this product, it will be really productive for people, uh, in their working life.

**[20:57](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1257s)** Yeah. So in the future, we will do many things. Uh, there are still a lot of things for us to do to achieve AGI, to build a really good foundation model and foundation, you know, agent for all of you.

**[21:11](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1271s)** And the first thing is that, uh, something really different from what other people think. We still believe that there is still much room in pre-training. Um, I'm happy that you, uh, you have shown your preference, uh, in our, uh, pre-training models.

**[21:27](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1287s)** Uh, but we still find that there are still a lot of good data we did not put into it. Uh, there are still a lot of data we did not clean it quite well, and we find that we can use multi-modal data and to make the models more, uh, capable, uh, in doing different tasks in different domains.

**[21:46](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1306s)** And we also have synthetic datas, and maybe m-we will finally do something really, really different training methods for pre-training. Not just like next token prediction. Maybe later we use reinforcement learning in pre-training as well.

**[22:01](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1321s)** And so there is still much room, uh, in pre-training to build a very good basis for the, uh, chatbot or agents, and this is the first thing. And the second thing is that, uh, the scaling laws, uh, there are some changes in scaling law.

**[22:18](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1338s)** Previously, we are scaling, uh, in the model sizes, in the pre-training data, but now we need to scale the compute, uh, in reinforcement learning. And we have a focus on long-horizon reasoning, uh, with the environment feedback.

**[22:32](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1352s)** So, uh, if you train the model, which is capable of, of interacting with the environment, keeps thinking, this will be something really, really, uh, competitive. So it will get the feedback from the environment, keeps thinking, it will become smarter and smarter with inference time scaling.

**[22:49](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1369s)** Yeah. So you'll find that it, it will generate very long context.

**[22:55](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1375s)** And you have very long context for your input, uh, especially when you have memory. So you need to scale your context. Maybe finally we are m-moving towards infinite context.

**[23:07](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1387s)** But now we need to fix the problems of one million tokens, uh, quite well, and then we are marching to ten million tokens, and then infinite context. So we are scaling context.

**[23:18](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1398s)** Uh, we are going to scale the con- context at least one million tokens this year for most of our models. Yeah. We're also going to scale modalities. Um, may-maybe scaling your modalities doesn't increase your intelligence, but, uh, if you scale your modalities, you can make your models more capable and more productive, uh, especially with the vision language

**[23:40](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1420s)** understanding. You, you... if you have vision language understanding capability, you can make a, like, GUI agent. But before that, if you, uh, have no vision capability, you can... it is almost impossible for you to make a GUI agent and do things like, uh, com- uh, computer use.

**[23:57](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1437s)** And, um, maybe there is still much room, uh, in, uh, scaling the modalities in either inputs and outputs. Uh, we are going to unifying, uh, understanding and gener- generation.

**[24:10](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1450s)** Uh, for example, for, for the image understanding and image generation. At the same time, well, just like GPT-4o, they generate, uh, very interesting, uh, and high quality, uh, images.

**[24:21](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1461s)** That, that is something what we are going to do as well. Yeah. Uh, so based on the four things that I mentioned, so if you would like me to summarize what we are going to do in this year and next year, I think we are moving from the era of training models to training agents.

**[24:40](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1480s)** We are actually training the agents, uh, not only with scaling with pre-training, but also scaling with RL, especially with the environment. We are actually training the agents. So, uh, I think we can say that we are now staying in the, uh, era of agents.

**[24:58](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1498s)** Yeah, that's all. Uh, thank you very much, uh, for listening to my talk. And if you are interested, uh, in Qwen, uh, shoot me an email and talk to me in X.

**[25:10](https://www.youtube.com/watch?v=b0xlsQ_6wUQ&t=1510s)** Um, yeah. Thanks a lot. Yeah.
