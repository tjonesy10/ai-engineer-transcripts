---
title: "Fixing bugs in Gemma, Llama, & Phi 3: Daniel Han"
video_id: "TKmfBnW0mQA"
url: "https://www.youtube.com/watch?v=TKmfBnW0mQA"
upload_date: "2024-07-31"
date_precision: "exact"
duration: "17:42"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3401
---

# Fixing bugs in Gemma, Llama, & Phi 3: Daniel Han

[Watch on YouTube](https://www.youtube.com/watch?v=TKmfBnW0mQA) · uploaded 2024-07-31 · 17:42 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/TKmfBnW0mQA-fixing-bugs-in-gemma-llama-phi-3))

## Transcript

**[00:00](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=0s)** [upbeat music] Hello, everyone. Um, so today I'm gonna talk about how to fix b- bugs in open source models.

**[00:18](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=18s)** Um, thanks for coming again. Um, we had a talk yesterday, the three-hour workshop, um, and thanks for coming again. Um, so we have slides. It's at tinyurl.com/unsloth2. Um, for the workshop slides, which we did yesterday, um, you can also access that now, um, tinyurl.com/unsloth as well.

**[00:38](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=38s)** So you might know me from, like, the Gemma bug fixes that we did. So Gemma was an open source model by Google, and there are, like, a few bugs in there, and we fixed a few of them.

**[00:47](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=47s)** Um, and we just did some tweets about this, and, you know, like, there's many bugs in there, like, you know, the activation function had to be exa- um, approximate GELU, not exact GELU, and there are some other issues that we talked about for Gemma.

**[01:02](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=62s)** We also have, like, some, a few stickers which you can, you know, get them from, like, when we're outside. Um, but this is... Yeah, we won't be handing them during the talk.

**[01:11](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=71s)** Um, but yeah, they're very cool and cute. Um, and also there's, like, tokenization problems as well in language models, which we also helped to fix.

**[01:19](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=79s)** Today, I'm just gonna be talking about Llama 3 bugs. So yesterday I talked about Gemma and Phi-3, and today we're just sh- sharing all the stuff that we found with Llama 3.

**[01:29](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=89s)** For Gemma, you can access, like, all the bug fixes that we did, um, in our blog post, and we have a Colab notebook for all of the Gemma bug fixes as well.

**[01:38](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=98s)** For Phi-3, for example, um, we talked about this yesterday, um, and I just pasted some slides again if you wanna, like, review this in your own time. Um, for example, like, the sliding window should be two thousand and forty-eight, not two thousand and forty-seven.

**[01:52](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=112s)** Um, you can also, like, you should unfuse all of the QKV matrices, otherwise LoRA fine-tuning will not work that well.

**[02:00](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=120s)** But we'll be talking mainly about Llama 3. Um, so there is actually eight bugs in Llama 3. We... Some of them are not announced yet. Um, we will be announcing these later.

**[02:09](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=129s)** Um, so this is, like, a prerelease. Um, and we'll be going through each of them separately.

**[02:15](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=135s)** The first one is you must not use double BOS tokens. Um, so this is actually a very common theme in fine-tuning Llama 3. Some people don't actually know that you're adding two beginning of sentence tokens to the fine-tune, and this will actually ruin your fine-tune, um, by making the accuracy of your inference time lower.

**[02:32](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=152s)** Um, so please, like, check before you fine-tune if you're using double BOS tokens. Um, in Unsloth, we do this, we check this automatically, and we'll remove the extra BOS token automatically for you.

**[02:42](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=162s)** So this will actually cause your model to lose accuracy, because if you trained on two BOS tokens and you do inference on one, then your model template will be incorrect.

**[02:51](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=171s)** Um, so please check this. It's not just a Llama 3 problem. Other models like Mistral and Gemma also have problems like this, so just be careful of this issue.

**[03:01](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=181s)** So a very easy way to check if you have double BOS tokens, if you use the apply_chat_template, um, uh, from Hugging Face, if you do the first one, your chat template must have a BOS token, otherwise it won't add it.

**[03:13](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=193s)** Um, Llama 3 does require a BOS token. If you do the second one, you're actually having two BOS tokens if you do this, so please do not add a BOS token to the chat template.

**[03:24](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=204s)** The second issue we found was you must not use the Llama 3 base model if you're using the Llama 3 template. Um, there are some untrained tokens in Llama 3 instruc-- um, in Llama 3 base.

**[03:35](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=215s)** The instruct version actually has these tokens trained. So please be careful when you wanna use the Llama 3 base model when you wanna do your fine-tuning, because some of these tokens will cause NaNs for your gradients.

**[03:46](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=226s)** These tokens include the reserved special tokens from zero to two hundred and fifty, the, um, end of, the end of turn token, the start header, and the end of header.

**[03:55](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=235s)** Um, and the graph I showed shows you the, uh, mean of the embeddings versus the other tokens, and some of them actually are zero. So the Llama 3 team made some of these to- tokens go to zero purposefully because these tokens are not actually used for the model.

**[04:09](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=249s)** Um, so just please don't use these, some of these tokens when you do fine-tuning as well. Um, if you wanna fix them, set them to the mean of the entire tokens.

**[04:19](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=259s)** Um, in Unsloth, we do this automatically as well for you. Um, so we showed some code where you can take the mean of the un-- um, trained tokens and set them for the untrained tokens.

**[04:29](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=269s)** Just be careful. Don't do this, like, incorrectly as well. If you wanna take the average of all the tokens, don't just take the average. You must remove the untrained tokens from the average.

**[04:38](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=278s)** If you do not do that, you might actually have an incorrect average, right? If there's, like, ten thousand tokens which are untrained, if you divide it by ten thousand plus the number of trained tokens, your average will be incorrect.

**[04:49](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=289s)** So, um, you have to do this more complicated method of masking out the untrained tokens and then take the average. Also, reminder, because of this issue, the Llama 3 chat template will not work for the base model.

**[05:02](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=302s)** I have known, like, many fine-tuning people have used the Llama 3 instruct, um, chat template for the base model, and your fine-tune will actually be incorrect. Um, you will get NaNs in your gradients, and your whole fine-tune will be broken.

**[05:14](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=314s)** So please do not use the Llama 3 instruct chat template for the Llama 3 base model. Only use this for the instruct model itself. Another way to fix this is to actually train the LLM head and the embed tokens, which will actually learn and remove the NaNs in your models.

**[05:31](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=331s)** Another interesting fact, and not just a Llama 3 problem for, but for other models, is the pad token and the EOS token, uh, must not be the same. If you do this the same, your model will have infinite generations.

**[05:44](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=344s)** Um, the reason is because the pad token gets masked out during the era, um, during the cross-entropy loss, and if you use the same t- pad token as the EOS token, then your EOS token, the end of sentence token, will be masked out.

**[05:55](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=355s)** So just be very, very careful when you do fine-tuning to check what is the pad token ID and the EOS token ID. For example, if you look at Phi-3-

**[06:04](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=364s)** They're the same. So technically, Phi-3, when you do fine-tuning, it will be infinite generations. So just be careful and look, you know, before you do have to fine-tune, check what is the EOS token and what is the pad token.

**[06:16](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=376s)** They must be different. For Unsloth, we also do this automatically. We fix this for you, um, and we essentially check if there is any unreserved to-- uh, if there is any unreserved tokens, and we just select one which is untrained.

**[06:30](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=390s)** If there is no untrained tokens, then we will add an extra pad token ourselves. Um, be careful. Do not add a pad token which has the same, like, vocabulary as your current vocabulary.

**[06:40](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=400s)** So what we do is we actually check the tokens inside the vocabulary and add, like, extra hashes to see, you know, to make a new pad token.

**[06:50](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=410s)** Another issue we found for fine-tuning, people, is, like, when you finish a fine-tune, you don't actually know how to export it to Ollama, and that is because the chat template for Ollama must be exactly the same as your fine-tune.

**[07:01](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=421s)** Um, and this was actually very complicated to do before, and now we can actually automatically generate the Modelfile for you during the fine-tune. So we have, like, two Colab notebooks for you to use for Ollama.

**[07:12](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=432s)** Um, one of them's the Alpaca dataset, and one of them's a-- You can upload a CSV file to make, um, Ollama work after you finish fine-tuning.

**[07:22](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=442s)** Now, there are some community contributions for Llama 3, uh, bugs. Um, there is like thr- uh, three of them. The first one is someone noticed that you can only use CPU conversion and not GPU conversion when you convert to GGUF or llama.cpp.

**[07:35](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=455s)** Um, so be, you know, be careful when you convert to llama.cpp that you must use the CPU version. Um, I think the main reason is because the precision is different in a GPU than a CPU.

**[07:45](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=465s)** The CPU, when you do float16, it's different from when the GPU does float16 conversion. So just be careful on that as well.

**[07:54](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=474s)** Another issue is, remember we talked about the double BOS tokens? Um, through a community contribution, the, um, llama.cpp now has a warning for you to tell you that you're using w-- BOS tokens.

**[08:05](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=485s)** So please, you know, take heed of the warning and do not add double BOS tokens to your chat template and when you do inference.

**[08:13](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=493s)** Another point someone found was adding a system prompt could make fine-tuning much better. Um, and so, like, sometimes when you in-- do inference on Llama 3 Instruct, if you add an actual system prompt, this could make your whole fine-tuning better.

**[08:27](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=507s)** Um, I think for some people, when they add the system prompt, you actually miss the system prompt, like you don't actually add one. And so maybe try your fine-tune with the system prompt, and you never know, this could work.

**[08:38](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=518s)** So we have like a GitHub package, um, which is open source, um, and you can click the button Start Free Fine-Tune to start your first free fine-tune using Unsloth.

**[08:46](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=526s)** We already pushed all the Llama 3 bug fixes to our GitHub repo, and so the Start Free Fine-Tune button will redirect you to a fixed Colab notebook for all of these issues.

**[08:56](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=536s)** Um, feel free to star us as well. We also, like, have a Discord channel, so if you have any questions, um, you can ask, you know, any question that you like about our, you know, how to do fine-tuning, talk about AI, and talk about our bugs as well.

**[09:10](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=550s)** We also have like a blog post, so blog posts about all our fixes, about Gemma, b-- um, Llama 3, Phi-3, and more. Um, for example, we talked about continued pre-training.

**[09:19](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=559s)** You can do continued pre-training using Unsloth now. We-- You can train on the LLM head and the embed tokens, and we show that instead of just training like that, you need to reduce the learning rate of the LLM head and the embed tokens by ten or, you know, maybe five to ten, and this will make your training

**[09:34](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=574s)** much better. We also support four times longer context using Unsloth, um, and this also does not increase the time c-- uh, the time of completion. So we make it, uh, one to two percent slower, but you get four times longer context using Unsloth.

**[09:49](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=589s)** Um, and this, uh, this was because, like, we use something called, um, offloading gradient checkpointing, where we offload the gradients to system RAM. There are some other systems which offload the gradients to the disk.

**[10:00](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=600s)** Please do not do that. If you offload to disk, then your sys-- your time of completion of your fine-tune will be extremely slow. Um, so try to offload to system RAM first, and then offload to disk.

**[10:10](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=610s)** Although if you don't... If you offload incorrectly, you might actually make this slower as well. So your offloading must be non-blocking calls, and do not do blocking calls to the system RAM.

**[10:21](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=621s)** Yeah, so I will show you, um... Okay, let's see if I can open up, um... Let me go to...

**[10:34](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=634s)** Does this work? Okay, I'm gonna open up a Colab notebook, um, for the Ollama one. Um, yes.

**[10:48](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=648s)** Okay. So for the Ollama Colab notebook, you can simply just install Unsloth over here. Um, this is already for free for everyone to use. Um, and essentially, you don't forget when you do the Colab notebook, you have to select a max sequence length.

**[11:02](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=662s)** Um, this de- this determines how long your model wants to do long context fine-tuning. Um, you can set this to any number that you like, but remember, your dataset must match the max sequence length.

**[11:12](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=672s)** So for example, if you have-- If you wanna set the max sequence length to be like ten million or one million, um, but your dataset is only like one million tokens or like less, try to like not set that max sequence length to be that large.

**[11:23](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=683s)** Otherwise, your model cannot do fine-tuning on long sequence. Um, load_in_4bit does four bit training, so this actually reduces memory usage by four times. Um, if you do, if you do it to false, your memory usage will explode, so please do not try false, um, especially on a free Colab Tesla T4.

**[11:40](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=700s)** Um, if you do false, your memory usage might skyrocket to sixteen GB, so do not do that. Um, you only should do this if you use more stronger GPUs.

**[11:50](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=710s)** We support, like Unsloth supports fine-tuning all models, including like Llama, Mistral, Gemma, Phi-3, and more. Um, so this area, like the model name over here, you can actually s-- try to select any model name that you like.

**[12:02](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=722s)** Um, I don't think that people know that Unsloth can support other models other than the ones we listed. So please try to put any model, like a Hugging Face model name, in there, um, and it should work.

**[12:15](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=735s)** So for the get_peft_model, this is where you add the PEFT LoRA adapters.

**[12:20](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=740s)** The r is the rank, so we set it to be 16, but you can select any number that you like for fine-tuning. Um, so we suggest you normally to use powers of two, but you can use any number like one, two, three, like any number that you like.

**[12:31](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=751s)** The larger the rank you select, you can make the model learn more about your data set. So... But if you add too large of a rank, you might actually overfit your data set, and also your memory usage might skyrocket again.

**[12:41](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=761s)** So we normally suggest people to select sixteen, thirty-two, sixty-four, or one hundred and twenty-eight. Try not to select too large ranks. Um, the maximum rank you should select is the size of the dimension of the, uh, model itself.

**[12:52](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=772s)** So if it's four thousand and ninety-six, set this to be four thousand and ninety-six.

**[12:57](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=777s)** For the target modules, be careful. Um, you must do fine-tuning on all linear layers, right? So QKVO down, up, and, uh, gate. Some people have done fine-tuning without doing some of these layers.

**[13:09](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=789s)** Please do not do that because this will cause your fine-tune to be not optimal. And the LoRA alpha, there is actually a trick for this. Um, normally speaking, select the alpha to be the same as the rank or larger.

**[13:20](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=800s)** We found that if you do sixteen times two, so the rank times two, this can, this can make your fine-tuning much better. You can also use use_rslora to be True to, to set the rank automatically for you, uh, to set the alpha automatically for you.

**[13:33](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=813s)** For the gradient checkpointing, Unsloth is the method which we showed that you can do long context fine-tuning. You can also set this to be True, um, but your memory usage will increase again.

**[13:44](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=824s)** We also show you how to do data preparation in a co- Ollama Colab notebook. So this one is, we upload a Titanic CSV. So the Titanic data set, the goal was, can you predict if someone died or survived, um, if you're on the Titanic?

**[13:56](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=836s)** And you get details about the person, for example, their age, their, like, fare, where did they embark from, and so on.

**[14:05](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=845s)** With our new Colab notebooks, you have to be very careful when you do, um, Ollama chat templates, um, because when you do fine-tuning, you can only have two columns, the instruction and the output.

**[14:14](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=854s)** But what happens if your CSV has more than one-- like more than two columns, the instruction and output? What we can do is you can merge the columns into one column, and with Unsloth now, you can actually do that.

**[14:23](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=863s)** You can merge the columns into one. And also, we show you that you can do customizable chat templates now. So previously, if you want to do an Alpaca-style fine-tune, you have to use instruction, input, and response for the Alpaca-style fine-tuning.

**[14:39](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=879s)** But remember, the problem is if you wanna output to Ollama or GGUF, you can only have two columns, the instruction and output, right? If you do ChatGPT, you c- you have to type something, and then the output comes along.

**[14:50](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=890s)** You can't have, like, three inputs, right? So, so what we do is you can actually customize your tap- chat template, and you must include the input and the output, and you must do this repetition twice.

**[15:01](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=901s)** Um, some people have asked me, like, "Why do you have to do, uh, two repetitions of this chat template?" It's because there is dangling new lines, um, and we found this-- we found a solution to this, is you have to specify two iterations of your ta- chat template.

**[15:16](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=916s)** We also show examples of how to do the Llama 3 chat template using our methodology. Um, so you can see there is two iterations of the chat template.

**[15:24](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=924s)** Reminder, if you don't use the two iterations, you actually-- it will error out.

**[15:29](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=929s)** And this is the training methodologies. We normally suggest people to use a batch size of two, gradient accumulation of four. Remember, the memory usage is only relevant to the batch size, so try not to set the batch size to be very large, otherwise your memory usage will explode.

**[15:42](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=942s)** Instead, set your gradient accumulation steps to be larger. Um, so the formula for the effective batch size is batch size times the gradient accumulation. So in this case, it's two times four, which is eight.

**[15:53](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=953s)** Set your learning rate to be two e minus four or smaller, maybe two e minus five.

**[16:00](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=960s)** And after that, you can also do inference on the model. Um, so now you have to use the apply_chat_template. Remember, be careful of double BOS tokens, but we in Unsloth fixed this.

**[16:11](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=971s)** And finally, you have to save this to Ollama, um, and, you know, you have to install Ollama first. Um, saving now, we now support saving multiple GGUF files, so you don't actually have to save it to one GGUF file.

**[16:22](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=982s)** You can save it to multiple, and we actually allow you to do this now. Um, before, if you want to save to multiple GGUF files, you have to wait ten minutes extra.

**[16:29](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=989s)** You can now do this automatically by, you know, specifying more than one format.

**[16:36](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=996s)** We also can show you the Modelfile which we created, so you can actually copy-paste the Modelfile and put this to custom, like a custom Ollama as well.

**[16:43](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=1003s)** Um, so the Modelfile was the complicated part when we had to automatically generate this. So we have, like, internal code to generate the Modelfile automatically.

**[16:52](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=1012s)** And finally, when you wanna do inference, you can do Lo- Ollama to do inference. Um, and you know, it works, um, in general. So try that out. Uh, the Ollama chat template notebook is in the slides, so tinyurl.com/unsloth2.

**[17:05](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=1025s)** Um, and remember the workshop slides which we did yesterday, um, is tinyurl.com/unsloth. Um, and don't forget to join our Discord channel. Um, if you have any questions, I'm outside.

**[17:15](https://www.youtube.com/watch?v=TKmfBnW0mQA&t=1035s)** You can ask questions and stuff like that. Um, and yes, like, thanks for the, uh, thanks for coming and much appreciated. Thanks a lot. [outro music]
