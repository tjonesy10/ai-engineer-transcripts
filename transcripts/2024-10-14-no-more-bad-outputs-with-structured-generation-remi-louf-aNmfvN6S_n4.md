---
title: "No more bad outputs with structured generation: Remi Louf"
video_id: "aNmfvN6S_n4"
url: "https://www.youtube.com/watch?v=aNmfvN6S_n4"
upload_date: "2024-10-14"
date_precision: "exact"
duration: "15:32"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2734
---

# No more bad outputs with structured generation: Remi Louf

[Watch on YouTube](https://www.youtube.com/watch?v=aNmfvN6S_n4) · uploaded 2024-10-14 · 15:32 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/aNmfvN6S_n4-no-more-bad-outputs-structured-generation))

## Transcript

**[00:00](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=0s)** [on hold music] So yeah, my name's Rémi. I'm the co-author and co-maintainer of the open source library Outlines, uh, which some of you might know, and I'm also the CEO and co-founder of .txt or .text,

**[00:25](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=25s)** uh, whichever you prefer. Uh, we're more traditional machine learning people, and the motivation for work is the very simple observation that large language models are fundamentally flawed. I'll give you a very simple example.

**[00:39](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=39s)** Um, you're trying to extract flight information from a bunch of emails. Uh, of course, you want them to be, you know, a J-JSON object, um, you know, with origin, destination, et cetera.

**[00:51](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=51s)** So you go to OpenAI, you prompt the model to death, you threaten it, uh, you use function calling, and what you get sometimes as an answer is JSON decode error.

**[01:01](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=61s)** Um, I gave you very simple examples, but this has, like, very fundamental implications because computing rests on interfaces. We're able to build modular infrastructures and very complex infrastructure because we can trust the API over the pieces of code.

**[01:17](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=77s)** And here with LLM, and what you've probably witnessed, uh, you can't actually trust large language model to return consistent outputs. And, you know, in short is that the technology for agents is currently not there.

**[01:30](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=90s)** Um, so the good news is that structured generation, which is the ability of guiding the model to return to the specific structure, actually solves-- We'll see is that it allows you to beat GPT-4 sort of a byproduct.

**[01:47](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=107s)** The goals for today are first to introduce the open source library Outlines for those of you who don't know about it, then very briefly explain how it works, I won't get into the technical details, and then try to convince you that you should use it today, uh, for, you know, most of the workflows, uh, that you have

**[02:04](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=124s)** to deal with and sort of a very short glimpse into the near future. So Outlines is a Python library, emphasis on library. Uh, you can actually include Outlines in your workflow, and it's unlike frameworks where you have to make your workflow, you know, fit inside a framework.

**[02:21](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=141s)** Um, I think as a result, uh, it's been adopted by vLLM and TGI, uh, in the serving frameworks. And if you use function calling in either of these libraries, you're actually using Outlines under the hood-- uh, Outlines under the hood.

**[02:36](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=156s)** So I'm co-author, uh, but Outlines would be nothing without its contributors. Today, it's eighty-[REDACTED:generic_id]. Uh, I think it might be eighty-eight. I think I merged a PR this morning, I don't remember.

**[02:45](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=165s)** And so Outlines would be nothing with all-- without all these people, and I thank them-- uh, thank them a lot. Um, people thought we were crazy about a year ago when we were talking about structured generation.

**[02:57](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=177s)** Uh, but since then, uh, pretty happy because it looks like people are sort of caught up with the topic and realized that you can actually, you know, you can actually, uh, do structured output.

**[03:09](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=189s)** Um, so just now, just to run through-- quick run through Outlines. Um, so usually generating text happens in three stages. Uh, the first stage is that you need to choose the model and instantiate it.

**[03:19](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=199s)** So Outlines is purely focused on open source models. Uh, we have integration with six different model providers, uh, Transformers, llama.cpp, and also, uh, recently we added MLX, uh, MLX-LM.

**[03:31](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=211s)** Um, we have an integration with OpenAI, but that's mostly for us to compare the results that we get with open models with the results that are given by OpenAI.

**[03:41](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=221s)** The second step is to, I mean, generate text. What you do is that you instantiate a generator using generate.text. Here we just wanna, you know, return a single sentence.

**[03:51](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=231s)** So we're telling the generator, "Stop whenever you encounter a period." And question is described, then you call the generator, uh, with your prompt. Here is, "Describe the benefits of structured generation in one sentence."

**[04:03](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=243s)** And you'll have to wait for ten more minutes, uh, hopefully less. Okay, now we get into structured generation. So with Outlines-- without Outlines, if you ask what is the IP address of the public Google DNS servers, and you just generate text, you just let the LLM do its thing, then generally it will yap for a long time,

**[04:24](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=264s)** uh, you know, hundred tokens, five hundred tokens, and the answer will be somewhere in there. And the way you extract the answer is using regular expressions generally. Here, what you can do with Outlines is actually taking that regular expression that you use-- you would use to extract the answer and use it to guide the model, to tell

**[04:42](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=282s)** the model, "This is the structure that the output should follow." And as you see, you kind of remove the yapping, you print the-- you just call generate.regex, call the generator, and what you get is just the result, and it's actually the correct answer.

**[04:55](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=295s)** Uh, that was with Mistral, uh, [REDACTED:generic_id] BV [REDACTED:generic_id].

**[04:59](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=299s)** Regular expressions are not the only way to define structure. Uh, something that people need a lot in practice is a JSON. And Outlines allow you to generate, um, to generate text that,

**[05:12](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=312s)** you know, is a JSON object with a given structure. The way you specify the structure is using JSON Schema, or you can pass Pydantic models as well. Um, now you might notice on the flight information, so here we're-- you know, it's the example that I used at the beginning.

**[05:27](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=327s)** You're extracting flight information from an email. I could have used string as a type for origin and destination, but I did not. I used actually a custom type that we implemented in Outlines, and the reason is that origin and destination have way more structure than just text.

**[05:41](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=341s)** It's actually, you know, it's, it's an airport code that has three letters that's capitalized, and you can actually specify more and more structure, ev-- all the structure that you have in your problem, basically.

**[05:52](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=352s)** Uh, you can use this with vision models. Uh, that's something that we merged recently. So here we took, um, I think it's a picture from Wikipedia, uh, of a dish.

**[06:02](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=362s)** Uh, we

**[06:03](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=363s)** Tell the model what is the JSON that we expect as a, as an, as an output, and then we instantiate the generator and then pass the image and the prompt to the generator, and we get valid JSON.

**[06:16](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=376s)** Um, if you want to install Outlines, uh, and you think you could benefit from structured generation, then it's very simple. Just pip install outlines. Now, I'm gonna try to very quickly explain how it works.

**[06:28](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=388s)** Um, so models themselves, uh, what Mistral and Cohere, this one, are doing, uh, is actually training model weights. Uh, what a model does is, uh,

**[06:38](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=398s)** you input a prompt, you send a prompt, it's like token IDs, and what you get as an output is not text. It's logits. It's a probability distribution over the next token.

**[06:46](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=406s)** Now, what happens after that, when you want to generate text, the first step is that you have a logit processor that biases the logits. You probably use this every day actually without noticing it.

**[06:56](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=416s)** When you use temperature or when you use top-k, top-p sampling, you're actually biasing the logits. And once you have your biased logits, you use a sampling algorithm, then you get a token.

**[07:04](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=424s)** And once you have your token, you add it to the prompt and then feed it back to the LLM.

**[07:09](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=429s)** And where we fit is here. We actually wire the model...

**[07:15](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=435s)** Whenever the model generates logits, we look at every token and we say, "If I add this token to the current generation, is it gonna violate the structure?" If the answer is yes, we, we, like, we mask it so that it doesn't get generated.

**[07:30](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=450s)** Now, that story is very simple. What is really hard is doing that efficiently, and that's what we figured out at .txt, and that's what makes us different from the other libraries like Guidance or LMQL that, um, do structured generation.

**[07:43](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=463s)** And now I'm going to convince you, uh, that there's absolutely no reason to not use... sorry for the double negation here, to not use structured generation. Uh, the first reason is that most text is structured.

**[07:58](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=478s)** Um, I talked to you about JSON earlier. We talked about regular expressions. But here I just took the GSM8K dataset. Um, if you look at a-- If you're not me and don't see structure everywhere, um, what I see immediately, if you look at the right, uh, you can actually see that it's highly structured.

**[08:15](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=495s)** It's always Q, uh, period, text until a question mark, then et cetera, so on and so forth. Arithmetic operation, which is defined by a context-free grammar, and you could actually express this in Outlines and just get the answer at the end, which is, you know, thirty-six.

**[08:30](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=510s)** So there's a lot of structured text out there, not just, uh... [phone ringing]

**[08:35](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=515s)** Thank you. [laughing] I'll, I'll be, I'll be quick. Um, [laughs] of course, the second benefit is that, uh, you get valid structure. I mean, that's an obvious one. That's what we're doing it.

**[08:46](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=526s)** Uh, I like this meme, uh, at the bottom. This is what people are currently doing. Uh, it's just crazy stuff to get valid JSON as an output, and it's not even guaranteed.

**[08:54](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=534s)** And here with Outlines, you just sample what you want. It's as simple as this. And as an experiment, it's actually an experiment that Prettybase did. Uh, they took Mistral [REDACTED:generic_id].

**[09:04](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=544s)** They used a version of CoNNL that they modified so that it gives structured output JSON. What they found is Mistral [REDACTED:generic_id] only gets valid JSON, uh, s- seventeen percent of the time.

**[09:14](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=554s)** When you add structured generation on top of it, you get ninety-nine point nine percent, and that's without optimizing the prompt. So you can actually get, you know, you can actually get better than this.

**[09:26](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=566s)** The nice thing is that it also adds negligible overhead. So you actually have... You know, you don't have to fear for that affecting inference time, uh, which is the highly, you know, highly nontrivial thing.

**[09:36](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=576s)** Uh, here we compared, uh, the overhead introduced by Guidance when they do structured generation, uh, you know, as a function of the number of generated token. And at the bottom, it's Outlines.

**[09:47](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=587s)** Uh, Outlines stays approximately zero until the end. Uh, there's a trade-off. There's a compilation time. But during inference, it doesn't slow down inference. Now we're at a point where we could integrate this in Groq, and you wouldn't see the difference between structured and unstructured.

**[10:00](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=600s)** Um, so no overhead. But even more than no overhead, it is faster to generate text with structured generation. Um, the first is that when you take JSON, you don't need to generate the tokens that correspond to the bracket and to the field names.

**[10:15](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=615s)** I know that in advance. I don't need to ask the model to return, uh, those tokens. So here on this very simple example, only five out of ten tokens need to be generated, so only one half.

**[10:26](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=626s)** But there's an even more subtle, um, way in which it accelerates inference, and this is the, uh, example that we took at the beginning. So here I, I asked ChatGPT, like a good model, I asked ChatGPT the same question.

**[10:40](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=640s)** What is the, uh, public addre-- like the addre-- the... of Google's public DNS servers? And ChatGPT took fifty tokens. You know, it yapped it, yapped it, yapped and gave it up to fifty tokens.

**[10:52](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=652s)** It's not as bad. It could get a lot worse, uh, with lesser models. Uh, but when you use structured generation, you just generate eight tokens. So that's a subtle way in which it accelerates inference by a lot.

**[11:03](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=663s)** Um, then it improves efficiency, and that's probably the most, uh, actually mind-blowing result, uh, that we've had. So here what you're looking at is the accuracy on GSM8K, uh, with, again, Mistral [REDACTED:generic_id], structured and unstructured.

**[11:21](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=681s)** And here we look at the accuracy as a function of the number of shots, so the number of examples that you give to the model, uh, before asking the question.

**[11:30](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=690s)** And what we found is that, yeah, for unstructured, normal, one shot is worse than eight shots. Uh, that's completely expected. Uh, but what we found with structured is that you actually, and that's really surprised us, is that you actually get in the same ballpark in terms of accuracy with one shot as you do with eight shots, which

**[11:46](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=706s)** is surprising for a machine learning system. Like, you would think that examples are there to teach the model about the task, but it looks like it's actually there to teach the model about the structure of the problem.

**[11:57](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=717s)** There are more investigations to do in this line, but that was very mind-blowing. And the last one, which probably, you know, after faster, a lot of people care about here, is that it does improve the performance of open source models.

**[12:10](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=730s)** Um Here, um, what you're looking at is the Berkeley function calling leaderboard, uh, simple function benchmark, and we look at the accuracy. So first thing we did is that we took Microsoft Phi-3 Medium model, uh, which is a small model, uh, but we looked at its accuracy without structured generation.

**[12:30](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=750s)** It's eighty-six percent, which is pretty good for an open model. Uh, Phi-3 is actually a pretty good model. When you add structured generation, you get ninety-six point five percent.

**[12:41](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=761s)** And as a comparison, GPT-4, the best G- version of GPT-4 on this task get ninety-three point five percent, uh, on this benchmark. And now there are two things to note, is that ninety-six point five percent gets dangerously clo-- useful.

**[12:56](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=776s)** And the second thing is that we have open models that are available today that can beat, you know, larger models, um, without fine-tuning. So it's pretty huge win for, uh, open models, and that's why I'm really bullish on open models.

**[13:12](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=792s)** I think, you know, as a community, we can actually extract a lot more out of these models. Um,

**[13:19](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=799s)** and this is just a glimpse. Um, the work that I just showed you is what we did at .txt about a year ago. Since then, we've generalized from regular expression to what you call context-free grammars.

**[13:32](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=812s)** Context-free grammars are used to define code. They're used to define protein structure. I mean, and to define as well what I showed you earlier on the GSM8K example. So we can do the same thing, gener-- structured generation with no overhead with, um, with context-free grammar.

**[13:47](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=827s)** We also started working on, um, semantics, like adding some semantic constraints to the generation. And one very popular example of this is text-to-SQL. Uh, text-to-SQL most models get SQL syntax.

**[14:01](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=841s)** Usually what they get wrong is they hallucinate table or column names. At-- A,

**[14:06](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=846s)** internally, we're able to get perfect text-to-SQL, so I can't guarantee you that the query will be correct and give you the answer that you expect, but I can guarantee you that it will run.

**[14:16](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=856s)** So that's a pretty huge advance in text-to-SQL. And what else? Oh yeah, and we're also starting to, uh, to bubble up computations into the, uh, structured generation into the model architecture.

**[14:28](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=868s)** Because when you think about it, we're biasing logits. When you're biasing logits, the model is actually doing computation for nothing. And so you can gain even more in efficiency by preventing the model from doing these computations in the first place.

**[14:40](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=880s)** And that's all work that we'll actually publish in a blog post, I think, in the next couple of weeks. Uh,

**[14:45](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=885s)** so all that to say that if you're doing-- if you're not doing a chatbot, there's a really good chance that you will be using structured generation. You know, it's just a matter of time until you adopt it, I think.

**[14:58](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=898s)** Uh, our users are pretty, pretty, pretty happy. So

**[15:02](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=902s)** yeah. Thank you for your attention. And, uh, [audience applauding]

**[15:06](https://www.youtube.com/watch?v=aNmfvN6S_n4&t=906s)** all the, all the crazy claims that I made, you can go... The QR code, there's a link to all the blog posts. [laughs] [upbeat music]
