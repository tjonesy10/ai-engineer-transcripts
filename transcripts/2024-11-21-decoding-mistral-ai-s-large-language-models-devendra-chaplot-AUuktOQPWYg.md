---
title: "Decoding Mistral AI's Large Language Models: Devendra Chaplot"
video_id: "AUuktOQPWYg"
url: "https://www.youtube.com/watch?v=AUuktOQPWYg"
upload_date: "2024-11-21"
date_precision: "exact"
duration: "18:16"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2677
---

# Decoding Mistral AI's Large Language Models: Devendra Chaplot

[Watch on YouTube](https://www.youtube.com/watch?v=AUuktOQPWYg) · uploaded 2024-11-21 · 18:16 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/AUuktOQPWYg-decoding-mistral-ais-large-language-models))

## Transcript

**[00:00](https://www.youtube.com/watch?v=AUuktOQPWYg&t=0s)** [upbeat music] Uh, hi everyone. I'm, uh, very excited to be here.

**[00:16](https://www.youtube.com/watch?v=AUuktOQPWYg&t=16s)** Um, I am very, um, happy that there is an open models track. Um, so I'm gonna talk about the, um, open models of Mistral AI and, uh, go a little bit deeper into why we do open source and how we do open source.

**[00:35](https://www.youtube.com/watch?v=AUuktOQPWYg&t=35s)** So first of all, uh, Mistral AI, we, uh, started last June, uh, about one year ago. Uh, we released our first open model, Mistral 7B, in September '23. Um, and then after that, in December, we released our first mixture of experts open model, 8x7B.

**[00:53](https://www.youtube.com/watch?v=AUuktOQPWYg&t=53s)** Uh, and along with that, we released our platform with model APIs,

**[00:58](https://www.youtube.com/watch?v=AUuktOQPWYg&t=58s)** uh, and also commercial models, Mistral Medium and Mistral Embed.

**[01:03](https://www.youtube.com/watch?v=AUuktOQPWYg&t=63s)** And then, uh, earlier this year in February, we released Mistral Large, which is our flagship model,

**[01:09](https://www.youtube.com/watch?v=AUuktOQPWYg&t=69s)** uh, which has the best, uh, in class reasoning and, uh, math ability.

**[01:17](https://www.youtube.com/watch?v=AUuktOQPWYg&t=77s)** And also, uh, in April, we released a new open model, 8x22B.

**[01:23](https://www.youtube.com/watch?v=AUuktOQPWYg&t=83s)** And then, uh, very recently in June, we released a code-specific model called Codestral 22B,

**[01:30](https://www.youtube.com/watch?v=AUuktOQPWYg&t=90s)** and, uh, it's also available, uh, in the chat interface that we built, uh, along with Mistral Large and it's, uh, free to use.

**[01:42](https://www.youtube.com/watch?v=AUuktOQPWYg&t=102s)** Um, so our mission, um, is to bring frontier AI in everyone's hands, and we specifically focus on building cutting-edge AI for developers. And we have, uh, certain principles behind, uh, how we go about training models and releasing them.

**[02:03](https://www.youtube.com/watch?v=AUuktOQPWYg&t=123s)** So the first is openness. We want to train best-in-class open models and, uh, release it for, uh, the open source community. We want our mo- models to be portable.

**[02:16](https://www.youtube.com/watch?v=AUuktOQPWYg&t=136s)** Uh, all our models are available on Azure, AWS, GCP, virtual private cloud, and also they can be deploy- deployed on-prem, which means, uh, you can, uh, license the model weights and use, use it on your own servers, uh, with full control over security and privacy of your data.

**[02:36](https://www.youtube.com/watch?v=AUuktOQPWYg&t=156s)** Uh, we try to optimize for the performance to speed ratio. Uh, our models are particularly good at getting the best performance out of a particular size.

**[02:47](https://www.youtube.com/watch?v=AUuktOQPWYg&t=167s)** And, um, we want our models to be customizable. Uh, we are building our platform to... with all the libraries and tools to customize our models, uh, depending on your application.

**[03:00](https://www.youtube.com/watch?v=AUuktOQPWYg&t=180s)** Uh, we recently released the mistral-finetune open source library, which can be used to fine-tune any of our open source models. And also, uh, we have a fine-tuning API on our, uh, platform.

**[03:13](https://www.youtube.com/watch?v=AUuktOQPWYg&t=193s)** And before that, we also released mistral-inference, which is the inference library, uh, again, open source.

**[03:19](https://www.youtube.com/watch?v=AUuktOQPWYg&t=199s)** Uh, so I talked about these three models that we have open, um, sourced in the last one year.

**[03:27](https://www.youtube.com/watch?v=AUuktOQPWYg&t=207s)** The first model, uh, is a dense transformer model. Uh, it was the first model... first 7B model to a- achieve sixty on MMLU. And we saw that the sixty MMLU is like, uh, a bare minimum where the models become useful.

**[03:43](https://www.youtube.com/watch?v=AUuktOQPWYg&t=223s)** And this was the first 7B model to achieve this.

**[03:47](https://www.youtube.com/watch?v=AUuktOQPWYg&t=227s)** And people have, uh, u- people, people have been using this model for many, many different applications. And particularly, we have seen that this model can be deployed on laptops and phones, uh, and, uh, still get reasonable speed, uh, on, on-device.

**[04:03](https://www.youtube.com/watch?v=AUuktOQPWYg&t=243s)** Uh, we released the first, um... our first sparse mixture-of-experts model in December, 8x7B. It's based on the, uh, mixture of experts architecture, uh, which basically allows us to

**[04:18](https://www.youtube.com/watch?v=AUuktOQPWYg&t=258s)** push the performance of a model while keeping the inference budget in check. The idea here is we have higher number of total parameters in the model, which allows the model to, uh, still have the knowledge, uh, stored in the model weights.

**[04:31](https://www.youtube.com/watch?v=AUuktOQPWYg&t=271s)** But at the same time, we use only a small subset of the parameters, uh, for every token, which makes it really fast and cost efficient at inference time.

**[04:42](https://www.youtube.com/watch?v=AUuktOQPWYg&t=282s)** And then we released a bigger version of this sparse mixture-of-experts architecture, 8x22B, in April. Uh, it has even better performance, higher, uh, context window, and also it's multilingual. Uh, it supports English, French, Italian, German, Spanish, and also, uh, many other languages.

**[05:03](https://www.youtube.com/watch?v=AUuktOQPWYg&t=303s)** Um, so a lot of people ask me, "If you open source your models, how do you make money?" And, uh, I think this is a common misconception that people have that open source is somewhat, uh, competitive with profit.

**[05:20](https://www.youtube.com/watch?v=AUuktOQPWYg&t=320s)** That's actually not the case. We see open source as, uh,

**[05:26](https://www.youtube.com/watch?v=AUuktOQPWYg&t=326s)** uh, something that is... goes hand in hand with profit. It doesn't necessarily have to be competitive. It can be, uh, complementary. And, uh, we want to be in this quadrant where we can open source our models and still have long-term business value with the models.

**[05:44](https://www.youtube.com/watch?v=AUuktOQPWYg&t=344s)** Um, so why do we open source? So the first reason is it, uh, serves as a very good branding and marketing tool for us. Um, so we believe in open source and open science, and we want to contribute, uh, to the community, but it's not a, a one-way thing.

**[06:01](https://www.youtube.com/watch?v=AUuktOQPWYg&t=361s)** Uh, w-we are also benefiting from open source just as the community is be-benefiting from our models. So it helps us doing, doing, uh, a lot of branding and marketing.

**[06:11](https://www.youtube.com/watch?v=AUuktOQPWYg&t=371s)** Uh, lot of people like our models. They tell other people that our models are good. The model performance speaks for itself. We do not have a marketing team in-house, and, uh, just the open sourcing the models allows us to create awareness about our, uh, products.

**[06:28](https://www.youtube.com/watch?v=AUuktOQPWYg&t=388s)** It also helps us in customer acquisition. If people try out our open source models and they really like it, they come to us for an upgrade to proprietary models, and, uh, they pay for the upgrade.

**[06:41](https://www.youtube.com/watch?v=AUuktOQPWYg&t=401s)** And it also helps in customization and portability.

**[06:47](https://www.youtube.com/watch?v=AUuktOQPWYg&t=407s)** Uh, when-- whenever, uh, for example, the 7B model, people can try it, uh, to, to try to run it on laptops and phones. And this is the kind of stuff we benefit from because we don't necessarily have to do this out of the box, but the community works around our models, and we learn from the community how

**[07:06](https://www.youtube.com/watch?v=AUuktOQPWYg&t=426s)** our models can be customized or, uh, deployed in new settings.

**[07:11](https://www.youtube.com/watch?v=AUuktOQPWYg&t=431s)** So how are, um, these open source models trained? So I, I'll give you a very high, uh, level overview of the different stages of LLM training. And typically, LLMs are trained in three stages: pre-training, instruction tuning, and learning from human feedback.

**[07:29](https://www.youtube.com/watch?v=AUuktOQPWYg&t=449s)** So the idea behind pre-training is very simple. You take a piece of text,

**[07:34](https://www.youtube.com/watch?v=AUuktOQPWYg&t=454s)** and you pass, uh, word by word or token by token through the large language model and ask the model to predict the next token.

**[07:47](https://www.youtube.com/watch?v=AUuktOQPWYg&t=467s)** Um, so the idea itself is very simple. Each, uh, the task is the next token prediction. Each token is roughly point seven five word. The vocabulary size is roughly tens of thousands of tokens, or sometimes hundreds of thousands.

**[08:01](https://www.youtube.com/watch?v=AUuktOQPWYg&t=481s)** And each token is basically represented as an integer, and it has an embedding associated with it. And so the task of the model is to take in a sequence of embeddings or tokens and predict the next token.

**[08:14](https://www.youtube.com/watch?v=AUuktOQPWYg&t=494s)** Uh, although the concept is very simple, it-- in practice, it's, uh, actually very hard.

**[08:20](https://www.youtube.com/watch?v=AUuktOQPWYg&t=500s)** Uh, why is it hard? Because it requires a lot of effort in building the datasets. The datasets are huge. They are order of trillions of tokens, tens of trillions of tokens.

**[08:30](https://www.youtube.com/watch?v=AUuktOQPWYg&t=510s)** Uh, it requires pre-processing, cleaning, deduplication, curation. And there's, again, a common belief that more data leads to better performance, but that's not, not necessarily the case.

**[08:44](https://www.youtube.com/watch?v=AUuktOQPWYg&t=524s)** Uh, if you have noise in your data, that can actually hurt the model performance. It also requires a lot of investment. Uh, these models are huge. You know, it can go up to hundreds or even hundreds of billions or even trillions of parameters.

**[08:58](https://www.youtube.com/watch?v=AUuktOQPWYg&t=538s)** Uh, each model takes tens to hundreds of millions of dollars to train.

**[09:04](https://www.youtube.com/watch?v=AUuktOQPWYg&t=544s)** And the hardest part is you don't get multiple chances to train the model. Uh, the-- because it's so expensive, if something goes wrong in your training, uh, it's, uh, very difficult to get the investment to do another training run.

**[09:23](https://www.youtube.com/watch?v=AUuktOQPWYg&t=563s)** Uh, because, uh, typically for small companies, you don't get that kind of budget. If you do a, a model run and it's not successful, um, it becomes harder to get the funding for the next run.

**[09:35](https://www.youtube.com/watch?v=AUuktOQPWYg&t=575s)** Um, and this is hard because the best hyperparameters for a smaller mo-model might not be the best for a larger model.

**[09:46](https://www.youtube.com/watch?v=AUuktOQPWYg&t=586s)** Uh, here I'm showing you some hyperparameters for Llama 1 model family sizes. And you might ask,

**[09:55](https://www.youtube.com/watch?v=AUuktOQPWYg&t=595s)** um, why are the number of layers eighty and not eighty-two in Llama 65B? And the answer is we don't know. Uh, there's a lot of

**[10:09](https://www.youtube.com/watch?v=AUuktOQPWYg&t=609s)** things that have been, uh, decided by intuition, and it's not exact science. Uh, so you'd need a lot of experience and intuition working with these models to come up with things that are very likely to work.

**[10:23](https://www.youtube.com/watch?v=AUuktOQPWYg&t=623s)** But, uh, we don't, uh... We're still not very mature with the science of what is the best way to train the model or where-- what's, what's the best architecture, what's the best dataset mixture.

**[10:37](https://www.youtube.com/watch?v=AUuktOQPWYg&t=637s)** So, uh, can we use this pre-trained model? Um, so let's say if you want to use this pre-trained model and, uh, ask it to write a Python function to find whether the input number is prime or not, and the model might give you a response like this.

**[10:51](https://www.youtube.com/watch?v=AUuktOQPWYg&t=651s)** Uh, continues the text, gives an example, and like describes the approach, but it might not give you the code. And this is because the model is trained to do this.

**[11:01](https://www.youtube.com/watch?v=AUuktOQPWYg&t=661s)** It's trained to predict the next token, so it predicts the most likely token from the text data it's been trained on.

**[11:09](https://www.youtube.com/watch?v=AUuktOQPWYg&t=669s)** But there is a way to trick the model. If you

**[11:14](https://www.youtube.com/watch?v=AUuktOQPWYg&t=674s)** give this input, like as a Python function definition and a docstring, uh, to, to get the same function, the model actually produces the code.

**[11:24](https://www.youtube.com/watch?v=AUuktOQPWYg&t=684s)** And so this shows you that model actually knows the answer, but it is not aligned with human preferences. It's not trained to interact with humans in the way humans want to.

**[11:35](https://www.youtube.com/watch?v=AUuktOQPWYg&t=695s)** And this is why we need the next two stages.

**[11:38](https://www.youtube.com/watch?v=AUuktOQPWYg&t=698s)** Um, so in the instruction tuning stage, instead of just, uh, a string of text, we have prompt-response pairs. So here we are giving the prompt, but in the way humans want to interact with the model.

**[11:53](https://www.youtube.com/watch?v=AUuktOQPWYg&t=713s)** So for example, this prompt to, uh, write a Python function, and the response is directly the code because that's what humans want as the response.

**[12:01](https://www.youtube.com/watch?v=AUuktOQPWYg&t=721s)** And the- Technique is very simple. Again, we are doing next token prediction, but the only difference is we are going to mask the prompt itself. We are going to do prediction only for the response.

**[12:16](https://www.youtube.com/watch?v=AUuktOQPWYg&t=736s)** Um, so the dataset is paired prompt response pairs. We typically use hundred to hundreds of thousands of inter- instructions. Uh, the task is next word prediction, but just we mask the, the input instruction.

**[12:30](https://www.youtube.com/watch?v=AUuktOQPWYg&t=750s)** Uh, it requires way less compute. Order of hundred GPUs for a few hours or days is typically sufficient to do instruction fine-tuning.

**[12:41](https://www.youtube.com/watch?v=AUuktOQPWYg&t=761s)** And then the last steps is learning from human feedback. And here the idea is, um, that human preferences are cheaper or easier to obtain than full human annotation. If I give you a prompt like this and two responses, it's much easier for a human to decide which response is better than to write the whole response, uh, from

**[13:01](https://www.youtube.com/watch?v=AUuktOQPWYg&t=781s)** scratch. And so this allows us to scale, uh, data faster. There are two main techniques, uh, learning from... re- reinforcement learning from human feedback and direct preference optimization, uh, where we use this kind of preference data to fine-tune the model, uh, further.

**[13:21](https://www.youtube.com/watch?v=AUuktOQPWYg&t=801s)** So just to summarize, uh, these are the three stages. Um, they have different orders of dataset and compute requirement, and the task is, uh, slightly different. And all the open source models we have have been used-- uh, have been trained using these techniques.

**[13:39](https://www.youtube.com/watch?v=AUuktOQPWYg&t=819s)** And so I won't go into the details of, um, the model architecture itself, but I'll show you the-- this nice graph of performance to cost ratio,

**[13:52](https://www.youtube.com/watch?v=AUuktOQPWYg&t=832s)** uh, which kind of shows that, uh, we really try to optimize, um, this metric. Uh, we try, try to get the best performance out of our models of a particular size.

**[14:05](https://www.youtube.com/watch?v=AUuktOQPWYg&t=845s)** So here on the X-axis, we have the active parameters, which is directly proportional to the cost of running through the model. And on the Y-axis, we have a popular benchmark, MMLU.

**[14:14](https://www.youtube.com/watch?v=AUuktOQPWYg&t=854s)** So we try to be in the top left corner to get more performance with a lower cost.

**[14:22](https://www.youtube.com/watch?v=AUuktOQPWYg&t=862s)** Um, we recently released, uh, the Codestral model, Codestral 22B. It's a dense transformer model trained specifically for code. Um, and again, we are trying to optimize performance and speed.

**[14:34](https://www.youtube.com/watch?v=AUuktOQPWYg&t=874s)** It's fluent in eighty-plus programming languages, and it has both, uh, instruct and fill-in-the-middle mode, which means that you can use it for code completion, uh, in, uh, your code editor, uh, just like GitHub Copilot, but also you can use it to ask questions about the bugs or errors you are facing, just like you would put it in

**[14:53](https://www.youtube.com/watch?v=AUuktOQPWYg&t=893s)** ChatGPT. Um, so it outperforms Code Llama 70B, Deep, DeepSeek Coder 33B, Llama 3 70B, while being a significantly smaller model. So again, we are getting more performance out of a model of a particular size, and it also has a longer context window, uh, than the other open source code models.

**[15:16](https://www.youtube.com/watch?v=AUuktOQPWYg&t=916s)** It is multilingual. Uh, we trained it with more than eighty programming languages and, uh,

**[15:24](https://www.youtube.com/watch?v=AUuktOQPWYg&t=924s)** across all these different languages tends to perform better than the other models.

**[15:30](https://www.youtube.com/watch?v=AUuktOQPWYg&t=930s)** So it's, uh, free to use on our chat interface, chat.mistral.ai. Uh, we also have the API access available on La Plateforme, which is our, uh, uh, platform API endpoint.

**[15:43](https://www.youtube.com/watch?v=AUuktOQPWYg&t=943s)** And here, uh, it's also free to use till, I believe, uh, end of July.

**[15:50](https://www.youtube.com/watch?v=AUuktOQPWYg&t=950s)** We also have, uh, integration with VS Code and JetBrains, so you can download, uh, a plugin in VS Code or JetBrains and use it as a coding assistant for code completion.

**[16:03](https://www.youtube.com/watch?v=AUuktOQPWYg&t=963s)** So, um, in the end, I, I would just discuss some practical tips because these are some commonly asked questions about how to use open source models and when to use open source versus when, uh, when to use commercial models.

**[16:19](https://www.youtube.com/watch?v=AUuktOQPWYg&t=979s)** So, uh, if you have a particular application in mind and you want to try out commercial models, you could do things like prompt engineering, few-shot prompting, chain-of-thought, and you could also do retrieval-augmented generation.

**[16:32](https://www.youtube.com/watch?v=AUuktOQPWYg&t=992s)** Uh, because commercial models typically don't allow you to do fine-tuning. Uh, but for open models, you can do task-specific fine-tuning as well. You need a little bit of data and compute for this.

**[16:47](https://www.youtube.com/watch?v=AUuktOQPWYg&t=1007s)** Uh, but in the end, the choice is between how do you, how do you balance performance versus cost? Commercial models have a higher general purpose performance, so they are much easier to get started with if you are trying to build a new application.

**[17:01](https://www.youtube.com/watch?v=AUuktOQPWYg&t=1021s)** Uh, but if you-- once you get into production or once you have high volume, open models can beat commercial models on specific task with fine-tuning. And, um, uh, typically what we have seen is people pro- prototype with the highest-end models, and then once they figure out that this is the, the, the task they want to solve, they

**[17:24](https://www.youtube.com/watch?v=AUuktOQPWYg&t=1044s)** take a open source model like Mistral 7B or 8x7B and then fine-tuning for their task, and this optimizes the performance to cost ratio.

**[17:35](https://www.youtube.com/watch?v=AUuktOQPWYg&t=1055s)** Uh, we have offices in Paris, London, and in Bay Area. Uh, we are always looking for talented, uh, researchers, engineers, uh, business marketing people. Uh, so,

**[17:50](https://www.youtube.com/watch?v=AUuktOQPWYg&t=1070s)** uh, please, please do apply. And thank you. Uh, I don't know if you are taking questions, but are we? No. Okay. Thank you so much. [upbeat music]
