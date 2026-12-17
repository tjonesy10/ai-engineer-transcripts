---
title: "Domain adaptation and fine-tuning for domain-specific LLMs: Abi Aryan"
video_id: "cXPYtkosXG4"
url: "https://www.youtube.com/watch?v=cXPYtkosXG4"
upload_date: "2023-11-14"
date_precision: "exact"
duration: "25:09"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4036
---

# Domain adaptation and fine-tuning for domain-specific LLMs: Abi Aryan

[Watch on YouTube](https://www.youtube.com/watch?v=cXPYtkosXG4) · uploaded 2023-11-14 · 25:09 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/cXPYtkosXG4-domain-adaptation-fine-tuning-domain-specific-llms))

## Transcript

**[00:00](https://www.youtube.com/watch?v=cXPYtkosXG4&t=0s)** [on-hold electronic music] Hi, everyone.

**[00:16](https://www.youtube.com/watch?v=cXPYtkosXG4&t=16s)** Welcome to my presentation. So I don't know what's the best way to start about it. I would probably say something along the lines of, well, you've heard a lot of really good presentation that have focused on one very specific thing.

**[00:32](https://www.youtube.com/watch?v=cXPYtkosXG4&t=32s)** In this session itself, we'll more so focus on an overview of domain adaptation and fine-tuning for large language models. Because there's so much information out there which is like, "Oh, take this, use that."

**[00:47](https://www.youtube.com/watch?v=cXPYtkosXG4&t=47s)** So my goal is to sum up all the literature for you to be able to make an informed decision on how to be able to do domain adaptation for your particular enterprise use case or for your hobby use case, however you're using it for.

**[01:02](https://www.youtube.com/watch?v=cXPYtkosXG4&t=62s)** So about me, uh, this has already [chuckles] been spoken, so let's, let's skip this. Um, why do we care? I think, I think the answer to this is pretty obvious, which is, I mean, there are-- ChatGPT as a model, or even if you're looking at open source large language models, they're not trained for every single use case out

**[01:23](https://www.youtube.com/watch?v=cXPYtkosXG4&t=83s)** there. There are some domains that are underrepresented. There are some domains for which there is not enough data because of compliance or for whatever reasons. And for that, we need to be able to have some sort of method to be able to fine-tune the models or use some other strategy and alternative of fine-tuning, whether that's knowledge bases,

**[01:44](https://www.youtube.com/watch?v=cXPYtkosXG4&t=104s)** whether that's RAGs, or whether that's prompting. The second is basically you don't want to collect new data for every single domain. One of the best things that has happened with large language models, I would say, is the ability of these models to be able to transition to a new domain.

**[02:02](https://www.youtube.com/watch?v=cXPYtkosXG4&t=122s)** So there's one paper that I would reference. Uh, so one quick example I would say is before, let's say, transformer models, uh, or even while we were having transformer models, um, to be able to train a model to learn a new language, we needed to collect the data for that particular language, and then

**[02:25](https://www.youtube.com/watch?v=cXPYtkosXG4&t=145s)** to be able to, um, do whatever task that we want to do in that language. One of the best things that has happened is now, because the models are learning via embeddings, they're able to learn on a new language that they've previously not seen as well, because they're essentially learning the structure of the languages instead of like

**[02:46](https://www.youtube.com/watch?v=cXPYtkosXG4&t=166s)** what is the taxonomy of the language. Which means there are some languages which are semantically similar. So for example, English is very semantically similar to Latin. I'm not entirely sure there are a couple of languages that do fall into like that one domain, which is, oh, these languages are similar.

**[03:05](https://www.youtube.com/watch?v=cXPYtkosXG4&t=185s)** They have semantic similarities. There are other set of languages that have semantic similarities. So it's very easy to be able to transition between those languages without ever having seen any data or any examples in those languages.

**[03:18](https://www.youtube.com/watch?v=cXPYtkosXG4&t=198s)** The third is basically you want the models to be able to be accessible to a wide range of users. And what I mean by that is more so like all the work that was happening along in personalization.

**[03:32](https://www.youtube.com/watch?v=cXPYtkosXG4&t=212s)** So simple reasons. This is something alr- almost everybody is aware of. What is fine-tuning? Fine-tuning is almost a way of us,

**[03:43](https://www.youtube.com/watch?v=cXPYtkosXG4&t=223s)** um, teaching the model to be able to learn something for which it hasn't already been trained before, so improving the performance of a pre-trained model. Um, one of the ways we're doing that is by updating the parameters, right?

**[04:02](https://www.youtube.com/watch?v=cXPYtkosXG4&t=242s)** You take some input, you have a hidden layer, um, in which you're calculating the weights, you're calculating the biases, and then you have an output layer. That all stuff I think is obvious to almost everybody.

**[04:14](https://www.youtube.com/watch?v=cXPYtkosXG4&t=254s)** You've seen what a transformer model. For people who don't know what the structure of transformer model is, there's an encoder, there's a decoder. The reason I'm referencing this is we'll go a little bit more into details of these while we are talking about different fine-tuning methods itself.

**[04:30](https://www.youtube.com/watch?v=cXPYtkosXG4&t=270s)** So there's an encoder, there's a decoder. It has, uh, s- a feed forward network. It has an attention network. Same for the decoder one. Now, this is, this is how we were looking at transformer models they are-- the way they are, and this is storing the weights and the biases right now.

**[04:51](https://www.youtube.com/watch?v=cXPYtkosXG4&t=291s)** But now let's talk about making these models better. So there are a couple of ways that we can fine-tune our methods. We can update all the model weights, or we can update some of the weights.

**[05:05](https://www.youtube.com/watch?v=cXPYtkosXG4&t=305s)** If we update all the model weights, that falls into the category of some of the models that you've seen earlier, which is the all the research work that was between two thousand and eighteen, two thousand sixteen, all those, all those years, which is more around transfer learning cross distillation models in which you have a teacher model and

**[05:23](https://www.youtube.com/watch?v=cXPYtkosXG4&t=323s)** a student model. The student model is learning from the teacher model, and that's, that's the way you're sort of updating all the weights. But it is very expensive to do that, and it is computationally--

**[05:36](https://www.youtube.com/watch?v=cXPYtkosXG4&t=336s)** It takes more storage as well. The second option that we've-- we're now looking at, the reason we are having this discussion today is f- how can we update our models?

**[05:48](https://www.youtube.com/watch?v=cXPYtkosXG4&t=348s)** Because the parameters have gone s- so big, we cannot keep updating [chuckles] all the weights. So how about we update just some of the weights without making sure, uh, while making sure that we're able to get equivalent performance and-

**[06:05](https://www.youtube.com/watch?v=cXPYtkosXG4&t=365s)** I would, I would put an asterisk on, you know, like equivalent performance because we may not be able to get the ChatGPT performance, and that is something we'll talk about eventually.

**[06:16](https://www.youtube.com/watch?v=cXPYtkosXG4&t=376s)** So in terms of if we update some of the weights, you can break it down into three categories. To be honest, more like five categories, but there are three main ones, which is adapter tuning, uh, there's prefix tuning, and there's parameter-efficient tuning.

**[06:30](https://www.youtube.com/watch?v=cXPYtkosXG4&t=390s)** There's instruction tuning, which is basically giving a couple of examples. Um, this is something you've seen a lot at couple of-- so many examples throughout this conference, and the one that was prior to my talk as well, uh, where we were doing instruction tuning.

**[06:45](https://www.youtube.com/watch?v=cXPYtkosXG4&t=405s)** RLHF, obviously not super relevant to most of us, which is we would-- it's too expensive to have real human beings to be able to fine-tune your parameters for you, um, or to be able to provide your examples and say, "This is wrong.

**[07:01](https://www.youtube.com/watch?v=cXPYtkosXG4&t=421s)** This is right." So we are only left with three techniques, which is adapter tuning, prefix tuning, and fine-- uh, parameter-efficient fine-tuning. We'll go a little bit more into detail of what these are, why are we using these ones,

**[07:17](https://www.youtube.com/watch?v=cXPYtkosXG4&t=437s)** and when do they do well. So the first one, this is basically adapter-based tuning. The, the thing that really happens in adapter-based tuning is it's really good. Uh, what it does is it adds a small number of parameters to the existing model.

**[07:34](https://www.youtube.com/watch?v=cXPYtkosXG4&t=454s)** Uh, those parameters are basically stored in the adapter components that you're seeing over there. This is the entire model of the transformer remains the same, but we are adding two new components to it that contains the extra weights.

**[07:49](https://www.youtube.com/watch?v=cXPYtkosXG4&t=469s)** So what this does is this exposes the model to the new information, and according to, according to the original paper that came out, you know, it is able to improve the performance of the model.

**[08:02](https://www.youtube.com/watch?v=cXPYtkosXG4&t=482s)** Or you could say it matches the performance of the model with only zero point fifteen percent of the parameters. Where is it good? Where-- In which cases would we use something like this?

**[08:14](https://www.youtube.com/watch?v=cXPYtkosXG4&t=494s)** So adapter fine-tuning or adaptive fine-tuning, both are the same things. Um, ideally, you use it when you're trying to learn a new domain itself, which is if you're trying to fine-tune your model for like a very different domain, let's say biochemical engineering, that's, that's more so where you would use, uh, adapter-based fine-tuning.

**[08:36](https://www.youtube.com/watch?v=cXPYtkosXG4&t=516s)** The second is prefix-based fine-tuning. So prefix-based fine-tuning, what it does is it introduces some prefixes where we are storing the model weights, and what they're able to do is they're able to mimic the behavior of the prefix that we are giving it, which is the couple of weights that we are adding in front of that attention model.

**[08:58](https://www.youtube.com/watch?v=cXPYtkosXG4&t=538s)** Um, so in a very simple-- in very simple words, what it does, it, it, um, it adds an embedding layer at the front of the attention layer, uh, to mimic that behavior.

**[09:11](https://www.youtube.com/watch?v=cXPYtkosXG4&t=551s)** One very simple example to understand this a little bit better is, you know, all of the water that we get comes out of a tank, right? But the way we are able to access it is using a tap, and water takes the form of a tap, which is it comes out in, in this quantity.

**[09:30](https://www.youtube.com/watch?v=cXPYtkosXG4&t=570s)** So that's, that's very much like how prefix tuning works, which is it's not changing the behavior of the model, but it's just mimicking or adding a masking layer on top of, uh, the existing weights or on top of the existing model that there is.

**[09:46](https://www.youtube.com/watch?v=cXPYtkosXG4&t=586s)** The third and the final one, which is the prefix ba-- uh, which is the parameter-efficient fine-tuning method. So this one, the one example that you're seeing is basically the LoRA one.

**[09:57](https://www.youtube.com/watch?v=cXPYtkosXG4&t=597s)** There are two commonly known parameter-efficient fine-tuning methods that are out there, LoRA and QLoRA. The way LoRA really works, uh, what it really is, is basically Low-Rank Adaptation method.

**[10:11](https://www.youtube.com/watch?v=cXPYtkosXG4&t=611s)** Where you use it, any sort of parameter-efficient fine-tuning method is sort of used where you want to compress the model sizes, or you want to run it on low-resource devices.

**[10:22](https://www.youtube.com/watch?v=cXPYtkosXG4&t=622s)** So very ideal for large language models. Biggest reason is because we have massive parameters that we are trying to run on very small devices, which could be our laptops and even smaller devices, which is basically the HTML devices, the Arduino, and all of that stuff.

**[10:39](https://www.youtube.com/watch?v=cXPYtkosXG4&t=639s)** So that's one reason the entire community has been talking more so about LoRA and QLoRA because, again, we are looking for efficiency. The way it works under the hood is, um, all of the weights are usually stored as what is basically a matrix, right?

**[10:56](https://www.youtube.com/watch?v=cXPYtkosXG4&t=656s)** So most of these weights, um, there, there are a lot of layers in these weights that aren't, uh, unique. And what I would-- what LoRA usually does is it identifies the linearly independent layers, um, in, in terms of the weight, uh, matrix itself.

**[11:18](https://www.youtube.com/watch?v=cXPYtkosXG4&t=678s)** So in the matrix, you're looking at all the linearly independent lines or the columns, and you're picking and choosing only those ones. So what it does is if two things are very similar or two things are almost like you could transform one easily through a mathematical function as like a multiplier of the other one, then storing that

**[11:40](https://www.youtube.com/watch?v=cXPYtkosXG4&t=700s)** one extra layer, which is a copy of the original one, doesn't really make sense, right? So that's, that's how LoRA works under the hood, which is we are reducing the size of the matrix, which is the size of the weight matrix, essentially.

**[11:54](https://www.youtube.com/watch?v=cXPYtkosXG4&t=714s)** Practical benefits, obviously, um, you know, you're, you're able to decrease the size of the model, and you're also-- you can also, um- You can also-- You're, you're also using less memory right now.

**[12:11](https://www.youtube.com/watch?v=cXPYtkosXG4&t=731s)** Um, the second method that we are looking at is basically called QLoRA, which is quantized, uh, LoRA method. The way it works is it changes the model weights to four-bit precision.

**[12:25](https://www.youtube.com/watch?v=cXPYtkosXG4&t=745s)** Um, the way it usually works is you start with the pre-trained models. Uh, you collect a dataset with labeled, um, with labeled data, and you train adaptation matrix, uh, and multiply it with the main weight matrix.

**[12:42](https://www.youtube.com/watch?v=cXPYtkosXG4&t=762s)** And what you're essentially trying to do is you're trying to decrease the distance between the predicted outputs of the source domain and the target domain. That's, that's what's essentially going on in QLoRA.

**[12:56](https://www.youtube.com/watch?v=cXPYtkosXG4&t=776s)** One quick comparison, uh, obviously, I mean, w- w- in, in terms of like the people who are saying, "Okay, QLoRA is great. Should we use LoRA, QLoRA?" Um,

**[13:08](https://www.youtube.com/watch?v=cXPYtkosXG4&t=788s)** one quick thing I'll say on that one is while QLoRA works really good on the original dataset that it was trained on, but to be able to get it to perform really well requires a library, bitsandbytes libraries, and some other things which are not available on all the devices.

**[13:26](https://www.youtube.com/watch?v=cXPYtkosXG4&t=806s)** Not a lot of testing has really happened for QLoRA's efficiency on all of the models. So I would probably say maybe still sticking with LoRA and being able to optimize the performance with the LoRA model is ideally like the better way to go, at least at, uh, this current point in time.

**[13:43](https://www.youtube.com/watch?v=cXPYtkosXG4&t=823s)** So to, to very quickly summarize, um, which is, again, we have three different methods to be able to do d- domain adaptation. We have prompting, we have RAGs, we have fine-tuning.

**[13:57](https://www.youtube.com/watch?v=cXPYtkosXG4&t=837s)** For prompting, you can sort of prompt your models, again, with no examples, with one example, with a couple of examples. When it comes to a couple of examples, I think a good answer would be about ten, which is what ChatGPT says, where obviously the performance is better the more examples you're able to give it.

**[14:15](https://www.youtube.com/watch?v=cXPYtkosXG4&t=855s)** Where it works is, um, in, in the domains that you're looking for more generalizable models, but usually that's just demos, not real-world examples. Requires less training data. It's cheaper obviously, but is not as performant as fine-tuning.

**[14:30](https://www.youtube.com/watch?v=cXPYtkosXG4&t=870s)** On fine-tuning, you're looking at three different methods, which is like adaptive fine-tuning, you're looking at behavioral fine-tuning, and parameter-efficient fine-tuning. Um, on each of these ones, um, you don't need to pick one of these three techniques.

**[14:46](https://www.youtube.com/watch?v=cXPYtkosXG4&t=886s)** You can also combine them with prompt engineering. You can combine them with RAGs as well, or you can do both of those things, which is you can do adaptive as well as behavioral fine-tuning.

**[14:56](https://www.youtube.com/watch?v=cXPYtkosXG4&t=896s)** The key difference between all those three methods is adaptive fine-tuning really works well on when you have a target domain that you're trying to optimize for. So for example, like if you have multiple tasks within a single domain, let's say you are, um, you have a legal company, and you're trying to build a model that works really

**[15:16](https://www.youtube.com/watch?v=cXPYtkosXG4&t=916s)** well on five different or ten different tasks within just the legal domain itself, adaptive fine-tuning works great. Behavioral fine-tuning is basically where you're trying to optimize the model performance on a target task only.

**[15:29](https://www.youtube.com/watch?v=cXPYtkosXG4&t=929s)** So you're not really optimizing for the entire domain, you're optimizing for just one particular task. The way it really works is you're optimizing for the label space and the prior probability distribution.

**[15:43](https://www.youtube.com/watch?v=cXPYtkosXG4&t=943s)** So very helpful when you're trying to, um, get to, uh, show some sort of like inference and reasoning capabilities. You could also-- A good analogy on behavioral fine-tuning is it's very similar to LangChain functions, um, if, if you've used LangChain functions.

**[16:02](https://www.youtube.com/watch?v=cXPYtkosXG4&t=962s)** And parameter-efficient fine-tuning is like the standard fine-tuning where we are freezing some of the parameters, and we're only updating a very small amount of parameters using the techniques LoRA, QLoRA, and so on.

**[16:17](https://www.youtube.com/watch?v=cXPYtkosXG4&t=977s)** But coming to, you know, are these techniques going to really work? Sure, we have all of this available. It would only work depending on how good your data is, which is how-- It depends on how you're collecting your data, how you're tokenizing your data, how you're cleaning and normalizing your data.

**[16:37](https://www.youtube.com/watch?v=cXPYtkosXG4&t=997s)** Are you removing the noise and sort of sanitizing your models? Are you doing data deduplication as well to be able to, um, remove the duplicate entries? So there was another research that was published, which was basically like the memorization which happens in models is mainly because of data duplication.

**[16:56](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1016s)** Um, if, if we're removing the duplicate entries, that, that reduces the probability of a model to be able to memorize certain tasks, because again, it's seen those, uh, datasets over and over again in some form or the other.

**[17:09](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1029s)** So it's, it's naturally collecting-- creating sort of bias towards those things, and it's naturally outputting those very quickly. And the last one being data augmentation.

**[17:21](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1041s)** Now, let's say you've done all of this. Let's say you've picked the right model. Let's say you've done your data collection thing perfectly. You've got the best data out there.

**[17:30](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1050s)** What are still the things that you can think of while optimizing the performance of your model? So the first thing is do not try to compare with a GPT-4 or GPT-5.

**[17:40](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1060s)** It's not going to work comparatively, especially for more complex tasks. It's not a generalized model. Um, while it may be able to capture the nuances of your actual data, but it may not be able to capture the nuances of the new data that it hasn't seen or in newer domains that it hasn't seen before.

**[18:01](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1081s)** Um, so that's, that's one thing which I've seen a lot of companies are trying to-- are sort of in a dilemma with, uh, which is, "Oh, we've fine-tuned our model, but it's not working as good as a GPT-4."

**[18:14](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1094s)** The second one is basically using- In-context learning with dynamic examples. And one of the big reasons for that is, um, the, the big problem that we see with the drift in the model-- with the data drift in the models.

**[18:30](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1110s)** So using in-context learning with dynamic example loading allows you to be able to deal with that par-particular problem while also making sure that you are able to do, uh, cost management as well.

**[18:46](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1126s)** Um, the third thing that also one needs to think of is breaking down this task into smaller tasks. So for example, like if we are working with any sort of language, then instead of trying to train the model for like the entire language, can we break it down into like very specific tasks?

**[19:02](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1142s)** Um, so that's, that's another thing which people need to think of. Um, the final thing I would say is, uh, implementing some sort of gradient checkpointing. So what gradient checkpointing essentially does, it, um, it reduces the memory usage.

**[19:19](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1159s)** Um, what it, what it essentially does is it retrains the model, uh, and recomputes the weights during the backward pass. While it may look like, you know, it's, it's not the, it's not the smartest choice to make, um, but, you know, while the computation is higher, which is, yes, the, the weights will need to be

**[19:44](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1184s)** recomputed, um, but the downsides are easily outweighed by the memory consumption. So the memory consumption is very, very less if we are implementing some sort of gradient checkpointing. So another cost effect, uh, cost management thing.

**[20:00](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1200s)** Um, now few more considerations and limitations, which is let's talk about the hyperparameters now. Choosing a batch size. Ideally, we go with a batch size of thirty-two or sixty-four.

**[20:12](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1212s)** Uh, choosing the number of training epochs. Again, one of the questions I often get is what's the right number of epochs that we should be training with? Um, if you're, if you're doing a simple test, which is if you're running something in a Google Colab, uh, for fun thing, maybe having epoch one is nice.

**[20:33](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1233s)** Uh, but if you're, if you are working with a good model and if you're trying to optimize for like a particular domain, then choosing to go with hundred epochs as like the starting point is, is probably like the ideal choice.

**[20:47](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1247s)** Choosing an optimizer. There are different optimizers that are out there. Uh, Adam optimizer is the standard choice because it's general purpose, and it works really well with different domains as well.

**[20:59](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1259s)** Um, implementing some sort of regularization, early stopping. Again, uh, one of the things is basically like in, in terms of if, if you're looking at the models that have been trained till now, they're, they're not a lot of-- there's not a lot of implementation on optimizing those performances.

**[21:17](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1277s)** While there are bigger models that we are seeing every single day with more and more parameters, it-- they're not essentially squeezing all the performance out of those models. So one of the easy ways to be able to do that is using some sort of early stopping, which is making sure that you're only working with the data that

**[21:37](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1297s)** is most efficient. If the model performance is declining, then you need to reconsider your batch and look into that batch, consider your embeddings.

**[21:48](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1308s)** Now, let's say if you fine-train, uh, fine-tune the model, the next part, which is the hardest part of the process, is, um, you know, how do we evaluate our models?

**[21:57](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1317s)** There are so many, um, benchmarks out there. There are so many libraries out there. Um, so there's Aviary by Ray, there's, um, libraries j-- by NVIDIA. Um, but what you're essentially looking for mostly is the loss accuracy and perplexity, but that doesn't really paint the full picture.

**[22:17](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1337s)** So while I say, you know, it is the hardest part, which is there needs to be some sort of adaptation for every single business and every single use case, which is we need to be looking at evaluation from four different perspectives or four different components.

**[22:33](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1353s)** The first is doing some sort of metric-based evaluation, which is something like BLEU score, ROUGE score that we were considering before. Doing some sort of tool-based evaluation. So I think Weights & Biases does have a library for doing that particularly, which is their auto evaluate-- the debugger one.

**[22:50](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1370s)** And then there's another one, Auto Evaluator. Um, so that is able to catch the compilation errors very quickly. The, the third one is using some sort of model-based evaluation, which is using a smaller model to be able, able to evaluate the other model.

**[23:05](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1385s)** So while this is something which is, um, I've, I've not seen a lot of performance with this one because, again, it's hard to do, but it has a lot of potential, which is it does standardize the process eventually, and it automates the process.

**[23:22](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1402s)** And the final one is basically human-in-the-loop, which is something I feel like, you know, this is something that we are-- everybody is doing, um, but not the most efficient.

**[23:31](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1411s)** So let's, let's just ignore human-in-the-loop. Maybe let's let OpenAI talk about this. Um,

**[23:40](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1420s)** the final thing that I wanted to say on this one, uh, for this particular presentation is, um, while fine-tuning is great, yes, you-- but you also need to think about the entire pipeline, which is how you're thinking about the data collection, how you're thinking about the storage management, how you're choosing a base model.

**[23:59](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1439s)** So optimizing the performance of your model doesn't really depend on just one feature. While it may work perfectly for like a single one-off demo, but to be able to put a robust application that does sustain the test of time, and obviously, I, I'm, I'm not saying, you know, what would be an ideal time that you should be

**[24:20](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1460s)** testing on. Um, but in, in the case, the goal is to be able to get the optimal performance of the model and to be able to deal with all the data drift and the prompt drift and all of those things, while also making sure that we're catching a few things early and we're not exposing the enterprise to

**[24:37](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1477s)** like reputational risk, compliance risk, and all of those things. The entire thing has to be thought of. Um, so it is a big picture decision that I would say, um, that needs to be taken.

**[24:48](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1488s)** So that's, that's all my presentation for today. Um, I, I hope everybody learned something new. If there is, uh, something you would like to go with me in detail, then we can do that after the presentation.

**[24:59](https://www.youtube.com/watch?v=cXPYtkosXG4&t=1499s)** But thank you so much. [audience applauding] [upbeat music]
