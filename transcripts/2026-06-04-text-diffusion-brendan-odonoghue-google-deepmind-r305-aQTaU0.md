---
title: "Text Diffusion — Brendan O’Donoghue, Google DeepMind"
video_id: "r305-aQTaU0"
url: "https://www.youtube.com/watch?v=r305-aQTaU0"
upload_date: "2026-06-04"
date_precision: "exact"
duration: "28:03"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 5584
---

# Text Diffusion — Brendan O’Donoghue, Google DeepMind

[Watch on YouTube](https://www.youtube.com/watch?v=r305-aQTaU0) · uploaded 2026-06-04 · 28:03 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/r305-aQTaU0-text-diffusion))

## Transcript

**[00:15](https://www.youtube.com/watch?v=r305-aQTaU0&t=15s)** Some people are still filtering into the room. But, uh, it's mostly intro stuff for the first couple of slides, so they won't miss anything. Uh, okay. Welcome everybody. My name's Brendan.

**[00:23](https://www.youtube.com/watch?v=r305-aQTaU0&t=23s)** I'm, I'm, uh, a research scientist at DeepMind. I'm talking today about text diffusion, which is kind of a more forward-looking research area, uh, at, at DeepMind. So you're probably familiar with image and video diffusion, which is kind of state-of-the-art for these modalities right now, where you, you know, you take ground truth, say image, you add noise to

**[00:42](https://www.youtube.com/watch?v=r305-aQTaU0&t=42s)** it in training, and then you train a neural network to remove that noise gradually. And then at inference time, you just initialize the, the picture with pure noise, and then you iteratively refine out the noise to recover back to, you know, whatever image or video or audio or whatever you're looking for.

**[01:00](https://www.youtube.com/watch?v=r305-aQTaU0&t=60s)** And the principle is essentially the same for text, for text diffusion, where you start with a clean, uh, sequence of tokens, like so a clean sentence or something like that, and then you gradually add noise.

**[01:12](https://www.youtube.com/watch?v=r305-aQTaU0&t=72s)** You corrupt it somehow. There- there's lots of different ways to do that. You can do it in a continuous or discrete way, but let's just say discrete for now, which would in this case just mean adding random tokens or replacing tokens with other random tokens.

**[01:23](https://www.youtube.com/watch?v=r305-aQTaU0&t=83s)** And you do that for a bunch of different noise levels, and you train the neural network to try to fill in, to try to correct the mistakes basically in the text.

**[01:32](https://www.youtube.com/watch?v=r305-aQTaU0&t=92s)** And then at inference time, you initialize the sequence of tokens to just pure noise, like pure random discrete tokens from the vocabulary, and then you iteratively refine through that to fill in the information in the order that the neural network wants to do to recover back to, say, a clean sentence.

**[01:49](https://www.youtube.com/watch?v=r305-aQTaU0&t=109s)** Uh, and then in practice, so we, you know, I saw- we sh- I showed you some GIFs here of what it looks like for images. You get very similar looking outputs for text where it kind of, uh, you know, starts off all noisy and then gradually like fills in the text and you- and you get clean, relatively

**[02:03](https://www.youtube.com/watch?v=r305-aQTaU0&t=123s)** clean outputs at the end. Okay. So y- the, the team I'm on, we, uh, we had a, a research demo release o- one year ago now, uh, called Gemini Diffusion, which was a variant of a Gemini model which did text diffusion instead of autoregressive next token generation.

**[02:19](https://www.youtube.com/watch?v=r305-aQTaU0&t=139s)** And that was like a research preview that was open to about 100K people. Uh, uh, and, you know, we're still, you know, keep, keep posted for new, new developments in that direction, uh, upcoming soon.

**[02:32](https://www.youtube.com/watch?v=r305-aQTaU0&t=152s)** Um, and we did have some good numbers at the time, but again, it's a year ago, which is like, you know, prehistoric times in this field. Uh, our kind of main comparator model was Gemini 2.0 Flash-Lite at the time 'cause that was the architecture we were branching from, the text diffusion model, and we basically had very similar

**[02:48](https://www.youtube.com/watch?v=r305-aQTaU0&t=168s)** quality across the board there. Um, mostly, you know, a l- a little bit of advantage in code, a little bit of disadvantage in some other areas, but kind of relatively similar performance at much better latencies.

**[03:00](https://www.youtube.com/watch?v=r305-aQTaU0&t=180s)** Um, but again, yeah, this is a year ago, so I wouldn't fixate too much on these numbers. Okay. So what's the difference between autoregressive generation and diffusion? So in, in the standard vanilla Gemini, Gemma, you know, GPT, whatever, um, generation of text, you do this, you know, you have some context that comes in and you wanna generate

**[03:17](https://www.youtube.com/watch?v=r305-aQTaU0&t=197s)** some response to that, and the model does it one token at a time. So it generates the first token and then condition on that generates the next token and so on.

**[03:24](https://www.youtube.com/watch?v=r305-aQTaU0&t=204s)** Whereas in diffusion, you have the, you know, a context will come in, whatever that is, and it'll initialize like un- like I mentioned, like a long sequence of tokens, could be hundreds, could be thousands, could be shorter, depends on the model, uh, to be random noise, and then it iteratively refines that canvas to remove the noise over

**[03:41](https://www.youtube.com/watch?v=r305-aQTaU0&t=221s)** the course of a few denoising steps. So rather than one token at a time, it does the entire block together but over a couple of iterations. So it's not just one pass, it does multiple passes, but it gets to attend to the future tokens and so on.

**[03:55](https://www.youtube.com/watch?v=r305-aQTaU0&t=235s)** So it's a kind of a different way of generating text. Uh, um, so that obviously has some pros and cons. So the main pro that people really like and probably is the biggest advantage that text diffusion models have is that it's, it's just faster inference.

**[04:09](https://www.youtube.com/watch?v=r305-aQTaU0&t=249s)** It just generates faster tokens per second 'cause it makes much better use of the hardware, the TPU and the GPU. And I have some slides on that to explain why.

**[04:17](https://www.youtube.com/watch?v=r305-aQTaU0&t=257s)** Um, but some other advantages are it can do bidirectional attention within the, within this canvas of tokens. So, you know, uh, autoregressive models can only attend to the past.

**[04:26](https://www.youtube.com/watch?v=r305-aQTaU0&t=266s)** They have causal attention within their, you know, their transformer. Whereas the, a text diffusion model is not restricted by that. It can attend to the future. And that has some i-interesting properties, like it can do self-corrected generation based on future tokens.

**[04:39](https://www.youtube.com/watch?v=r305-aQTaU0&t=279s)** So it could like, you know, do some reasoning, see that it got the answer incorrect, and then go back and fix the reasoning and do it again. I have, I have a demo of that.

**[04:47](https://www.youtube.com/watch?v=r305-aQTaU0&t=287s)** Um, because this, this process is, is iterative, it does a number of steps to, to, to respond. It- that means a model can actually do adaptive computation. It, it, it turns out that you can train the model to spend more time on harder problems and less time on easier problems.

**[05:02](https://www.youtube.com/watch?v=r305-aQTaU0&t=302s)** And like, like diffusion models in general, you can do things like in-place editing where you say like, "Fix the last tokens and give me the prefix that corresponds to those tokens," and stuff.

**[05:11](https://www.youtube.com/watch?v=r305-aQTaU0&t=311s)** Um, but the main disadvantage it has and the reason why it's not kind of used everywhere right now is lower throughput for large batches. So autoregressive models are slow, but you can have a big batch of queries together and then if you push that through the neural network to, uh, on the GPU, each individual user is slow

**[05:31](https://www.youtube.com/watch?v=r305-aQTaU0&t=331s)** but the- you make good use of the TPU by doing that and so you can serve a lot of queries and so you keep your costs down. You can serve a lot.

**[05:38](https://www.youtube.com/watch?v=r305-aQTaU0&t=338s)** Whereas since text diffusion does m-multiple forward passes on the same data, it, you know, hits a compute threshold basically earlier and it, it's even though it's lower latency for any one user, it tends to be, you know, lower throughput overall, so higher cost to serve.

**[05:53](https://www.youtube.com/watch?v=r305-aQTaU0&t=353s)** And right now, you know, if you have, if you've played with Claude recently, uh, you'll know that they have some throughput concerns so, uh-

**[06:02](https://www.youtube.com/watch?v=r305-aQTaU0&t=362s)** People really care about throughput right now, and so no one's landing text diffusion into any of these big models primarily because of that disadvantage. It's just too expensive to serve, even if it is much lower latency.

**[06:13](https://www.youtube.com/watch?v=r305-aQTaU0&t=373s)** Okay. So just leading into why does it have lower latency, unless you-- in case you're not familiar with kind of the architecture of how GPUs and TPUs run today.

**[06:20](https://www.youtube.com/watch?v=r305-aQTaU0&t=380s)** So in a, in a GPU, there's like a, a tensor core which does these like big matrix multiplies. It's very efficient, has a lot of FLOPs or ops or, you know, whatever.

**[06:29](https://www.youtube.com/watch?v=r305-aQTaU0&t=389s)** Uh, and then the memory that sits on the TPU, GPU, this, this, uh, HBM, that's where the weights and the activations and everything are stored, and it has to transfer over from the memory all the weights and the activations in the KV cache into the tensor core in order to do the computation.

**[06:46](https://www.youtube.com/watch?v=r305-aQTaU0&t=406s)** And so it has to flow through this bandwidth channel, and that bandwidth channel is very tight. It turns out that the, that both GPUs and TPUs have a lot of FLOPs and not that much bandwidth.

**[06:56](https://www.youtube.com/watch?v=r305-aQTaU0&t=416s)** It's quite hard to... It's expensive to put bandwidth onto these chips, and it's easy to put FLOPs. So because of that ratio, you can, uh, you, you know, you can...

**[07:04](https://www.youtube.com/watch?v=r305-aQTaU0&t=424s)** If you do the more FLOPs you do for each streaming amount of data you put through, the better, right? So,

**[07:12](https://www.youtube.com/watch?v=r305-aQTaU0&t=432s)** so ba- uh, when we're serving, uh, an autoregressive model, we- these, these, these chips are memory bound. They're basically bottlenecked by this bandwidth. Um, so when you do autoregressive next token generation, for each token, you're doing one token at a time, let's say batch size one.

**[07:27](https://www.youtube.com/watch?v=r305-aQTaU0&t=447s)** You have to stream over the entire neural network and all the KV cache and everything to get one token, and then you do it again for the next token, and so on.

**[07:35](https://www.youtube.com/watch?v=r305-aQTaU0&t=455s)** Whereas for text diffusion, you're generating, say, two fifty-six tokens. You still stream over everything. But if you can do that less times than the number of tokens, this iterative refinement process, then you'll get a speed up.

**[07:49](https://www.youtube.com/watch?v=r305-aQTaU0&t=469s)** So if you can do, say, twenty-four passes to generate two fifty-six tokens, you'll be doing ten times fewer memory transfers than an autoregressive model. And if you are truly memory bound, then you'll be ten times faster, something like that.

**[08:02](https://www.youtube.com/watch?v=r305-aQTaU0&t=482s)** So that's, that's the real reason. That's the hardware reason why, uh, text diffusion models are much lower latency than autoregressive models. Okay. So, you know, we had this Gemini Diffusion demo.

**[08:13](https://www.youtube.com/watch?v=r305-aQTaU0&t=493s)** M- maybe some of you got access to it, uh, last year. And, you know, that was able to hit, you know, something like two thousand tokens a second, um, pretty consistently, depending on the length of the query.

**[08:22](https://www.youtube.com/watch?v=r305-aQTaU0&t=502s)** Obviously, it depends. The longer sequence it's generating, the less it's prefill dominated, and so you can really lean into these very long sequences of very fast tokens. But if you're only generating one token, for instance, you'll be just dominated by the cost of the prefill.

**[08:35](https://www.youtube.com/watch?v=r305-aQTaU0&t=515s)** And the tokens per second number that was reported on this webpage was incorporated prefill and everything like that. So this was two thousand tokens a second. That's genuine raw tokens that you would receive in your web browser.

**[08:46](https://www.youtube.com/watch?v=r305-aQTaU0&t=526s)** Okay. So that was the kind of a whirlwind tour of text diffusion and its main advantage, which is latency. But I wanna dig in a little bit into some of the other advantages that text diffusion has, which are kind of a little bit less talked about in the literature, um, but I think are pretty cool, and this

**[09:00](https://www.youtube.com/watch?v=r305-aQTaU0&t=540s)** is why I'm excited about it. So at, at, at the, at I/O last year, Google I/O last year, they showed this demo for the text diffusion model, which is, you know, it's this really easy prompt.

**[09:10](https://www.youtube.com/watch?v=r305-aQTaU0&t=550s)** But, uh, you know, lots of models actually make mistakes on it. So the prompt is, could you go to next slide? What is the square root of eighty-one times two-thirds squared plus, you know, blah, blah, blah?

**[09:20](https://www.youtube.com/watch?v=r305-aQTaU0&t=560s)** And I think the answer is thirty-nine to this problem.

**[09:23](https://www.youtube.com/watch?v=r305-aQTaU0&t=563s)** And so, you know, you pass that into the model, and you ask the, you ask the Gemini Diffusion to respond to that. And after one forward pass, these are the tokens it's generated.

**[09:33](https://www.youtube.com/watch?v=r305-aQTaU0&t=573s)** So one forward pass through the model, it's starting to respond. Now, it's doing this iterative refinement process, so one forward pass is, is not all it's going to do.

**[09:41](https://www.youtube.com/watch?v=r305-aQTaU0&t=581s)** But after one forward pass, it has this. So it has answer equals, and then it says sixty. It's not correct, but that's what it's guessing for now. And then it starts to do the reasoning.

**[09:50](https://www.youtube.com/watch?v=r305-aQTaU0&t=590s)** So it has solution, calculate the square root of eight- of eighty-one, and so on. After two forward passes, it's changed sixty to forty-nine, and it's gotten a little bit further into the reasoning.

**[10:00](https://www.youtube.com/watch?v=r305-aQTaU0&t=600s)** So it's gotten like, you know, five steps into the reasoning. Two squared equals four. And some of the blue tokens are kinda still gonna change. And then after three forward passes, it's actually gotten all the way through the reasoning.

**[10:12](https://www.youtube.com/watch?v=r305-aQTaU0&t=612s)** So it gets, it gets, and it gets the answer correct at the end. Th- thirty-six plus three is equal to thirty-nine. And it's gone back and fixed the original response to say thirty-nine.

**[10:20](https://www.youtube.com/watch?v=r305-aQTaU0&t=620s)** So it's, uh, it had a mistake twice, sixty and a forty-nine. But once it finished the reasoning, it was able to return back and fix the mistake that it made at the start.

**[10:30](https://www.youtube.com/watch?v=r305-aQTaU0&t=630s)** Now, it's gonna do a couple more forward passes in order to fix, you know, some of these tokens that aren't quite right in the text. But overall, that's basically the structure of the output that it'll return.

**[10:38](https://www.youtube.com/watch?v=r305-aQTaU0&t=638s)** And this is, you know, this is a, a property that text diffusion models have, this ability to do bidirectional reasoning. So to, to not only see the past but also see the future that it's going to utter, it's gonna respond, and also to use that information to do self-correction.

**[10:52](https://www.youtube.com/watch?v=r305-aQTaU0&t=652s)** So it made a mistake, but it was able to, you know, had another forward pass. It was able to go through and fix that mistake. At the time, you know, much, much bigger models than the one we were serving made a mistake for this problem.

**[11:04](https://www.youtube.com/watch?v=r305-aQTaU0&t=664s)** So both Cha- ChatGPT 4o, which was new at the time, and Gemini 2.5 Flash, which was brand new at the time, both made an error on this p- on this exact problem.

**[11:12](https://www.youtube.com/watch?v=r305-aQTaU0&t=672s)** So you give them the exact same prompt, and then they would say, you know, remember the answer is thirty-nine. The GPT-4o said forty 'cause that's the best guess it can do at that one token.

**[11:21](https://www.youtube.com/watch?v=r305-aQTaU0&t=681s)** It went through the reasoning, and then it said thirty... It did manage to figure out it was thirty-nine. It said, "I made a m- Sorry, I made a mistake.

**[11:26](https://www.youtube.com/watch?v=r305-aQTaU0&t=686s)** It's thirty-nine, not forty." Uh, Gemini 2.5 Flash also made a mistake, said forty-two, and then it, it actually just stuck to its guns and never changed it and said, "Thirty-six plus three is forty-two."

**[11:35](https://www.youtube.com/watch?v=r305-aQTaU0&t=695s)** So it like inc- incorporated the error into its reasoning later. Uh, and these are way bigger models than the Gemini Diffusion model. So it's, it really is a property, a flaw of autoregressive models that the text diffusion models don't have.

**[11:47](https://www.youtube.com/watch?v=r305-aQTaU0&t=707s)** Um, and you know, you can fix this with modern reasoning thinking models, uh, but you know, then you're just kind of punting the, the problem into something else. But Anyway, okay.

**[11:56](https://www.youtube.com/watch?v=r305-aQTaU0&t=716s)** So that's, that's, that's one advantage, which is bidirectional reasoning, self-correction. Another one is what I, I hinted at before, which is dynamic computation. So you can, you can give the model more time at inference, more forward passes.

**[12:07](https://www.youtube.com/watch?v=r305-aQTaU0&t=727s)** You give it a bigger budget, and it can just do better. It's not exactly monotonic, but it is roughly monotonic that the quality across every eval basically just continues to go up because it can...

**[12:17](https://www.youtube.com/watch?v=r305-aQTaU0&t=737s)** It gets... E-even if the, even if the solution is almost entirely clean and correct, it gets to look at it and see that it made a mistake and then fix it.

**[12:25](https://www.youtube.com/watch?v=r305-aQTaU0&t=745s)** So you get this, you get this nice kind of curve where you always see as the number of denoising steps, which is the forward passes go- increases, you get, you go- overall the, the, uh, quality gets higher.

**[12:35](https://www.youtube.com/watch?v=r305-aQTaU0&t=755s)** And these are just six coding evals that we monitor internally.

**[12:39](https://www.youtube.com/watch?v=r305-aQTaU0&t=759s)** On top of that, a slightly different concept is it, is the model can do adaptive computation, which is that you can allow the model, you train it in a way to determine itself when it is finished, and then for easy responses, it can use a little bit of compute, and for harder responses, it can take longer.

**[12:56](https://www.youtube.com/watch?v=r305-aQTaU0&t=776s)** So here's just three examples from, from the Gemini Diffusion model, which is what are the first one hundred digits of pi? This is actually a hundred tokens. It looks like a short response.

**[13:04](https://www.youtube.com/watch?v=r305-aQTaU0&t=784s)** It's actually a hundred tokens. And it only takes four steps to do that because the model i- it's an easy promp- it's an easy response 'cause you've just memorized the hundred digits of pi.

**[13:12](https://www.youtube.com/watch?v=r305-aQTaU0&t=792s)** You can just output it. Whereas, uh, you know, four, uh, an autoregressive model in f- the same time would have only done four tokens.

**[13:19](https://www.youtube.com/watch?v=r305-aQTaU0&t=799s)** Um, so that's a very easy one. Slightly more challenging is to write a little bit of code. So that takes, you know, 18 forward passes, uh, to generate FizzBuzz.

**[13:27](https://www.youtube.com/watch?v=r305-aQTaU0&t=807s)** And then some- something more complicated is explain quantum mechanics in a single paragraph, and that took 31 denoising steps. It just took its time, just for whatever reason, decided to spend longer on those ones.

**[13:36](https://www.youtube.com/watch?v=r305-aQTaU0&t=816s)** And so the model naturally gets to decide, I guess, to determine when it's going to finish and return the response. And, and typically, we see that harder evals take more time.

**[13:47](https://www.youtube.com/watch?v=r305-aQTaU0&t=827s)** So th-this was, this is a year ago now, so the evals are kind of old school. But, um, the, you know, on the higher- on the harder end is GPQA Diamond, which for th-the model size we were targeting was quite a hard eval, and that took a long time for it to respond to those ones.

**[14:03](https://www.youtube.com/watch?v=r305-aQTaU0&t=843s)** Whereas on the other end are like MBPP, which is mostly basic Python programs. It was very, it was very easy to re- you know, took a very little time for it to respond to these things.

**[14:11](https://www.youtube.com/watch?v=r305-aQTaU0&t=851s)** And this was entirely determined by the model itself. Just easier problems, easier prompts it could respond to quickly, and harder ones it decided itself to spend more time reasoning.

**[14:20](https://www.youtube.com/watch?v=r305-aQTaU0&t=860s)** Okay. So that's, that's another property, which is the dynamic and adaptive computation. Lastly is the kind of i- fast in-place editing. So diffusion models in general have this very nice property where you can so take an image, like in this example, you know, cut something out of it or whatever, or give it a little prompt, and it'll

**[14:41](https://www.youtube.com/watch?v=r305-aQTaU0&t=881s)** fill it in, and you can use the context, uh, uh, that, that you haven't cut out to fill in the, the piece you've cut out correctly. And so you, you can use that for like clever image editing, things like that.

**[14:54](https://www.youtube.com/watch?v=r305-aQTaU0&t=894s)** Um, and the becau- the reason it can do that is because, uh, you know, it's not autoregressive. There are autoregressive image generators, right, which go left to right, top to bottom, like raster order, generating pixels.

**[15:03](https://www.youtube.com/watch?v=r305-aQTaU0&t=903s)** You know, but diffusion doesn't work like that. It'll just see the entire image and then start to denoise it. And because of that, because it gets to see every pix- every pixel gets to see every pixel, it can fill in the missing information and, and do it in a way that's kinda consistent whatever prompt you're giving.

**[15:20](https://www.youtube.com/watch?v=r305-aQTaU0&t=920s)** Uh, so we can do something similar. So I have a couple of demos here. Uh, can you see that? Yeah. So this is just some code, and you say, "There's a bug in this code.

**[15:28](https://www.youtube.com/watch?v=r305-aQTaU0&t=928s)** Can you fix it?" And it just, it'll just make the edit in the correct place. Like, it won't... You, you can barely see that, but it's just did a little fix here of the indices.

**[15:35](https://www.youtube.com/watch?v=r305-aQTaU0&t=935s)** Uh, and you can say, uh, things like, "Can you add documentation?" It'll go in. It's not re- it's not just one by one generating all the tokens. It's doing a clever editing procedure to, to actually fill in the, uh, the correct edits here.

**[15:47](https://www.youtube.com/watch?v=r305-aQTaU0&t=947s)** You can do that with, you know, more general text. Like, you can take a story and then say, "Add a middle paragraph." And because it can see the, the first and the, and this third paragraph, it can fill in the paragraph in a way that's consistent with the, the rest of the story, for instance.

**[16:02](https://www.youtube.com/watch?v=r305-aQTaU0&t=962s)** And this is just in-place editing, basically. Um, okay. So that's, uh... Those are some of the advantages. Uh, don't have a lot of time. Uh, m- the biggest advantage, like I mentioned, is this low latency, and, you know, we, we really lean into that.

**[16:17](https://www.youtube.com/watch?v=r305-aQTaU0&t=977s)** And, uh, I just wanna show you a couple of demos of some of the things that people internally have built to kind of show what the advantage of low latency can give you.

**[16:25](https://www.youtube.com/watch?v=r305-aQTaU0&t=985s)** So it's not just the same thing faster. It can really unlock some new, some really new a-applications. So in your own work, you're all AI engineers, uh, it'd be interesting to see when, when the next diffusion model comes out from our team, what the low latency could unlock, uh, and kinda what new applications can be built.

**[16:43](https://www.youtube.com/watch?v=r305-aQTaU0&t=1003s)** So here are just some demos. So this is Wikipedia. Let me just pause it, actually. This is Wikipedia where everything is generated on the fly, even the HTML. So e- this, this is actually being...

**[16:53](https://www.youtube.com/watch?v=r305-aQTaU0&t=1013s)** Oops. This is actually being generated by the, by the model on the fly. So the- it's a webpage with the HTML and the text and everything being generated on the fly.

**[17:02](https://www.youtube.com/watch?v=r305-aQTaU0&t=1022s)** So it looks like regular Wikipedia, and when you click on it, it's, it's... The, the latency is low enough that it can just fill in the page as if it was a real Wikipedia page.

**[17:10](https://www.youtube.com/watch?v=r305-aQTaU0&t=1030s)** Um, so that's kind of, uh, Wikipedia generated on the fly by a, just a very low latency model. We have a similar thing where we did it for Reddit.

**[17:18](https://www.youtube.com/watch?v=r305-aQTaU0&t=1038s)** So now all the responses to your posts will be by bots, if they weren't already. Um, [chuckles] and it's generating fake comments. Not the... So, uh, the Gemini Diffusion model was not an image-generating model.

**[17:31](https://www.youtube.com/watch?v=r305-aQTaU0&t=1051s)** So this demo links in the... which was our state-of-the-art image generator model at the time, which I think was Juno. Was it? It was before Nano Banana. So it's the two of these models working together to fill in the webpage.

**[17:43](https://www.youtube.com/watch?v=r305-aQTaU0&t=1063s)** So it's the image generation model is a little slower, um, but you can see that it's like, you know, you can, you can invent any Reddit you want, sharks in this case, and it'll generate the page with the text.

**[17:55](https://www.youtube.com/watch?v=r305-aQTaU0&t=1075s)** The images follow a minute, a minute later, and then you can interact with this website as if it was a real website with, you know, real users and so on.

**[18:02](https://www.youtube.com/watch?v=r305-aQTaU0&t=1082s)** Just being, uh, the entire... All the comments, all the images, all the HTML, everything is being generated entirely on the fly here. This is being generated by the model.

**[18:10](https://www.youtube.com/watch?v=r305-aQTaU0&t=1090s)** Um, I love this one. This is my favorite one. This is an operating system also being entirely generated on the fly. So every click here is generating the next page of the operating system.

**[18:22](https://www.youtube.com/watch?v=r305-aQTaU0&t=1102s)** So it looks like a real operating system, but it's all being generated by the model on the fly, responding to every click. So every time you enter like the README, it generates the text, but it also generates, you know, the, the web pages you can do.

**[18:32](https://www.youtube.com/watch?v=r305-aQTaU0&t=1112s)** C- you know, go back to, to desktop and, and so on. I think this...

**[18:37](https://www.youtube.com/watch?v=r305-aQTaU0&t=1117s)** Yeah. Okay. Um, and then this is a, this is a demo from someone on Twitter who used the,

**[18:44](https://www.youtube.com/watch?v=r305-aQTaU0&t=1124s)** who used the Gemini Diffusion API, uh, or sorry, not the API, the web page, to do some v- vibe coding with his voice. So I, I really like this one.

**[18:55](https://www.youtube.com/watch?v=r305-aQTaU0&t=1135s)** Create a to-do app. Add 10 random to-dos.

**[19:05](https://www.youtube.com/watch?v=r305-aQTaU0&t=1145s)** Allow to-dos to have a completed state. Mark four random to-dos as completed.

**[19:14](https://www.youtube.com/watch?v=r305-aQTaU0&t=1154s)** Allow me to sort to-dos by name and by state.

**[19:23](https://www.youtube.com/watch?v=r305-aQTaU0&t=1163s)** All right, let's see if this works. Sort by name, sort by state. Testing. Enter. Was added to the bottom. We'll try deleting a few. Let's add one. Everything's working.

**[19:31](https://www.youtube.com/watch?v=r305-aQTaU0&t=1171s)** Please convert this to dark mode. And this was literally 15 seconds of work.

**[19:40](https://www.youtube.com/watch?v=r305-aQTaU0&t=1180s)** Okay. So that was, uh, yeah, it was someone outside of our team, so he, he could say that. Uh, yeah, the vibe coding by voice. But, but just in general, we think that, you know, low latency models can really unlock some new experiences, uh, for users and new products, and so we're excited to see what people will

**[19:54](https://www.youtube.com/watch?v=r305-aQTaU0&t=1194s)** do when the next generation comes out. Okay. And on that note, thank you very much. [audience applauding]

**[20:05](https://www.youtube.com/watch?v=r305-aQTaU0&t=1205s)** Questions? Yeah.

**[20:06](https://www.youtube.com/watch?v=r305-aQTaU0&t=1206s)** Yeah. Uh, did, did you use the same corpuses of text to pre-train, uh, diffusion models as for the autoregressive models? Also, how, how does it work for, uh, reinforcement learning with human feedback?

**[20:19](https://www.youtube.com/watch?v=r305-aQTaU0&t=1219s)** So you use the same data too?

**[20:22](https://www.youtube.com/watch?v=r305-aQTaU0&t=1222s)** Yeah. Yeah. So yeah, we use all the same data. Yeah. I mean, the algorithms have to change a bit, but we use all the same data. Yeah.

**[20:28](https://www.youtube.com/watch?v=r305-aQTaU0&t=1228s)** And also maybe, uh, can you distill these models? Are there any techniques for doing that?

**[20:33](https://www.youtube.com/watch?v=r305-aQTaU0&t=1233s)** You can distill them. Yeah. Yeah. There... I'm not sure if there are any published ones.

**[20:37](https://www.youtube.com/watch?v=r305-aQTaU0&t=1237s)** Can you share more about it? [laughs]

**[20:38](https://www.youtube.com/watch?v=r305-aQTaU0&t=1238s)** I don't, I don't think so. Maybe there's some externally, but...

**[20:41](https://www.youtube.com/watch?v=r305-aQTaU0&t=1241s)** W- w- will we have in the near future like general availability of this?

**[20:45](https://www.youtube.com/watch?v=r305-aQTaU0&t=1245s)** There's a, the, uh... Yeah. So we're gonna release something soon. Yeah.

**[20:51](https://www.youtube.com/watch?v=r305-aQTaU0&t=1251s)** Cool.

**[20:52](https://www.youtube.com/watch?v=r305-aQTaU0&t=1252s)** Yeah. Yeah.

**[20:53](https://www.youtube.com/watch?v=r305-aQTaU0&t=1253s)** Yeah. So as you scale the model like more parameters, more data, do you find like the adaptive computation increases like number of steps increases with like bigger models for even like easy prompts or?

**[21:04](https://www.youtube.com/watch?v=r305-aQTaU0&t=1264s)** Uh, yeah. So there's a... The bigger models tend to require less steps for the same output. So they kind of, you know, even if the model get, is getting bigger and the FLOPs per forward pass are getting bigger, they tend to reduce the, the forward passes they need.

**[21:22](https://www.youtube.com/watch?v=r305-aQTaU0&t=1282s)** So it's kind of a, it... You kind of have some sort of a diminishing cost of serving even the biggest models. Yeah.

**[21:29](https://www.youtube.com/watch?v=r305-aQTaU0&t=1289s)** So the next question, do you... How do you price the, uh, price? Does tokens, does it matter for the diffusion model?

**[21:38](https://www.youtube.com/watch?v=r305-aQTaU0&t=1298s)** Uh, I don't know. We haven't got to that yet. I'm a research scientist. [audience laughing] Uh,

**[21:43](https://www.youtube.com/watch?v=r305-aQTaU0&t=1303s)** yeah.

**[21:45](https://www.youtube.com/watch?v=r305-aQTaU0&t=1305s)** How do you define the size of the answer? Because for-

**[21:48](https://www.youtube.com/watch?v=r305-aQTaU0&t=1308s)** Yeah

**[21:48](https://www.youtube.com/watch?v=r305-aQTaU0&t=1308s)** ... images, you expect that I have this image and I have the output and-

**[21:53](https://www.youtube.com/watch?v=r305-aQTaU0&t=1313s)** Yeah

**[21:53](https://www.youtube.com/watch?v=r305-aQTaU0&t=1313s)** ... frame. How do you do that in-

**[21:55](https://www.youtube.com/watch?v=r305-aQTaU0&t=1315s)** Mm

**[21:56](https://www.youtube.com/watch?v=r305-aQTaU0&t=1316s)** ... coding or text?

**[21:57](https://www.youtube.com/watch?v=r305-aQTaU0&t=1317s)** So, so there's a few different ways. The easiest way is to just fix some, some window length and then just iterate on that. So it's like autoregressive, blockwise autoregressive.

**[22:07](https://www.youtube.com/watch?v=r305-aQTaU0&t=1327s)** It's kind of the standard way to do it. But you can have like a, a head that'll predict the length of the response and stuff like that if you wanted.

**[22:13](https://www.youtube.com/watch?v=r305-aQTaU0&t=1333s)** Yeah.

**[22:13](https://www.youtube.com/watch?v=r305-aQTaU0&t=1333s)** Yeah. But, but you have to fix the outcome in order to produce a length model to, to work.

**[22:19](https://www.youtube.com/watch?v=r305-aQTaU0&t=1339s)** No, it still can generate unlimited text, uh, text, but it's just if you fix a window length, then it just does that window length autoregressively if it needs to generate, uh, many, many windows of text.

**[22:31](https://www.youtube.com/watch?v=r305-aQTaU0&t=1351s)** Yeah.

**[22:32](https://www.youtube.com/watch?v=r305-aQTaU0&t=1352s)** You might have already mentioned this, but when you gave that example of the denoising steps being different ranges for different, you know, uh, kinds of problems-

**[22:39](https://www.youtube.com/watch?v=r305-aQTaU0&t=1359s)** Yeah

**[22:40](https://www.youtube.com/watch?v=r305-aQTaU0&t=1360s)** ... could you ahead of time set like a, a limit on the denoising-

**[22:44](https://www.youtube.com/watch?v=r305-aQTaU0&t=1364s)** Yeah

**[22:44](https://www.youtube.com/watch?v=r305-aQTaU0&t=1364s)** ... steps that you, that you require for a problem so you can-

**[22:46](https://www.youtube.com/watch?v=r305-aQTaU0&t=1366s)** Yeah

**[22:47](https://www.youtube.com/watch?v=r305-aQTaU0&t=1367s)** ... almost just understand what your latency is gonna be ahead of time?

**[22:50](https://www.youtube.com/watch?v=r305-aQTaU0&t=1370s)** Mm-hmm. Yeah, yeah. These are all with a limit, but it just finishes with earlier than the limit.

**[22:55](https://www.youtube.com/watch?v=r305-aQTaU0&t=1375s)** All right. Okay.

**[22:55](https://www.youtube.com/watch?v=r305-aQTaU0&t=1375s)** Yeah.

**[22:56](https://www.youtube.com/watch?v=r305-aQTaU0&t=1376s)** If you, uh, if you had multiple windows, like you just said, going through, can, can they then go back and attempt to improve this window?

**[23:03](https://www.youtube.com/watch?v=r305-aQTaU0&t=1383s)** Yeah.

**[23:03](https://www.youtube.com/watch?v=r305-aQTaU0&t=1383s)** Or is that kind of as the window goes, it's-

**[23:05](https://www.youtube.com/watch?v=r305-aQTaU0&t=1385s)** It's, uh-

**[23:06](https://www.youtube.com/watch?v=r305-aQTaU0&t=1386s)** ... set in stone

**[23:06](https://www.youtube.com/watch?v=r305-aQTaU0&t=1386s)** ... yes. It's, it's... I mean, uh, you could potentially, but for, for us, we just set it in stone and-

**[23:10](https://www.youtube.com/watch?v=r305-aQTaU0&t=1390s)** Right

**[23:10](https://www.youtube.com/watch?v=r305-aQTaU0&t=1390s)** ... continue.

**[23:11](https://www.youtube.com/watch?v=r305-aQTaU0&t=1391s)** And it just moves on.

**[23:11](https://www.youtube.com/watch?v=r305-aQTaU0&t=1391s)** Yeah. Yeah. Lots of questions here.

**[23:15](https://www.youtube.com/watch?v=r305-aQTaU0&t=1395s)** You mentioned it's, it can be slow on large, larger batches. Would it make sense to have like a hybrid between autoregressive diffusion where it's autoregressive of like a token at a time or like a chunk at a time?

**[23:24](https://www.youtube.com/watch?v=r305-aQTaU0&t=1404s)** Yeah, yeah. That's how it works. Yeah.

**[23:26](https://www.youtube.com/watch?v=r305-aQTaU0&t=1406s)** Oh, it sort of works.

**[23:26](https://www.youtube.com/watch?v=r305-aQTaU0&t=1406s)** Yeah.

**[23:27](https://www.youtube.com/watch?v=r305-aQTaU0&t=1407s)** Okay. Thanks.

**[23:28](https://www.youtube.com/watch?v=r305-aQTaU0&t=1408s)** So it starts to prefill with autoregr- uh, autoregressive style, and then it goes into diffusion mode or?

**[23:35](https://www.youtube.com/watch?v=r305-aQTaU0&t=1415s)** Oh, uh, no. So it's... Prefill is the, the same. It's just so you've got some context and you pre- you prefill. Uh, and then after that, the generation step is typically in blocks of some fixed size, like 512 or 1,000 or 32 or whatever you want.

**[23:49](https://www.youtube.com/watch?v=r305-aQTaU0&t=1429s)** And then that's autoregressive. Yeah.

**[23:53](https://www.youtube.com/watch?v=r305-aQTaU0&t=1433s)** I, I get that you're doing the denoising inside like a bi-directional embedding space. But how do you... What is the process of getting back the token IDs? Is it like, uh, Latent diffusion instead of-

**[24:06](https://www.youtube.com/watch?v=r305-aQTaU0&t=1446s)** So you can do that. Um, the easiest way to do it is to just have like, uh, logits at the top, just vanilla prediction head at the top.

**[24:16](https://www.youtube.com/watch?v=r305-aQTaU0&t=1456s)** Well, so th- this is like, this is all like discrete diffusion, right? So it's always tokens in, tokens out. Like if I show you the-

**[24:24](https://www.youtube.com/watch?v=r305-aQTaU0&t=1464s)** For every step.

**[24:24](https://www.youtube.com/watch?v=r305-aQTaU0&t=1464s)** For every step, yeah. So if I go back here. It's always like a discrete corruption process, and then you fill in a discrete token back in. So it's always...

**[24:33](https://www.youtube.com/watch?v=r305-aQTaU0&t=1473s)** So you're always in a discrete space. But you can do it in latent spaces, but-- and people have done that. But most of the, most of the text diffusion models and literature is discrete diffusion today.

**[24:45](https://www.youtube.com/watch?v=r305-aQTaU0&t=1485s)** Yeah.

**[24:46](https://www.youtube.com/watch?v=r305-aQTaU0&t=1486s)** Is there only a Gemini Diffusion?

**[24:48](https://www.youtube.com/watch?v=r305-aQTaU0&t=1488s)** There might be one day. [laughs] Yeah.

**[24:52](https://www.youtube.com/watch?v=r305-aQTaU0&t=1492s)** Yeah, maybe what, what's your outlook like? Do you think one of the architectures will win in the future or will they have different use cases or?

**[25:02](https://www.youtube.com/watch?v=r305-aQTaU0&t=1502s)** I think for now they have different use cases. So l- you know, if you think about what a low latency model provides that's like, that's worse throughput. So what's that trade-off?

**[25:12](https://www.youtube.com/watch?v=r305-aQTaU0&t=1512s)** Is on-device applications. So we, we are in a couple of on-device applications already, um, in within like the Alphabet ecosystem. So robotics, things like that, where you wanna run a, a model on the device itself.

**[25:25](https://www.youtube.com/watch?v=r305-aQTaU0&t=1525s)** So your phone or a robot or whatever. And then you... But you want it to be low latency and you're not batching with thousands of other queries like Gemini being served in the server side.

**[25:33](https://www.youtube.com/watch?v=r305-aQTaU0&t=1533s)** So you want the lowest latency model. Quality isn't really any-- They're the same quality basically. So then you may as well pick the low latency one 'cause you don't have the throughput concerns.

**[25:43](https://www.youtube.com/watch?v=r305-aQTaU0&t=1543s)** What do you mean like in the, in the future like can we get quality up to the par with, with the current like frontier models?

**[25:51](https://www.youtube.com/watch?v=r305-aQTaU0&t=1551s)** I-- Quality isn't the concern. It's the throughput, uh, for serving in a big batch setting.

**[25:55](https://www.youtube.com/watch?v=r305-aQTaU0&t=1555s)** Okay. Got it.

**[25:57](https://www.youtube.com/watch?v=r305-aQTaU0&t=1557s)** Yeah. Yeah. Yeah.

**[25:58](https://www.youtube.com/watch?v=r305-aQTaU0&t=1558s)** So currently you are getting more or less the same quality of frontier models in your research?

**[26:02](https://www.youtube.com/watch?v=r305-aQTaU0&t=1562s)** Yeah. Yeah.

**[26:03](https://www.youtube.com/watch?v=r305-aQTaU0&t=1563s)** Okay. So what about reasoning tasks? Is it possible to differently verify what we want in some way?

**[26:09](https://www.youtube.com/watch?v=r305-aQTaU0&t=1569s)** Sorry?

**[26:10](https://www.youtube.com/watch?v=r305-aQTaU0&t=1570s)** What, what about reasoning tasks? Is it possible to differently verify-

**[26:14](https://www.youtube.com/watch?v=r305-aQTaU0&t=1574s)** Yeah. Yeah. Yeah. You can do RL. Yeah. You just need to change the algorithm. Yeah, but you can still do it. Yeah.

**[26:22](https://www.youtube.com/watch?v=r305-aQTaU0&t=1582s)** Yeah.

**[26:23](https://www.youtube.com/watch?v=r305-aQTaU0&t=1583s)** Is there much scope for combining diffusion and autoregressive text models?

**[26:28](https://www.youtube.com/watch?v=r305-aQTaU0&t=1588s)** Yeah, you can do that. Yeah.

**[26:31](https://www.youtube.com/watch?v=r305-aQTaU0&t=1591s)** Has your team done that? [laughs] [laughs]

**[26:34](https://www.youtube.com/watch?v=r305-aQTaU0&t=1594s)** Yeah. [laughs] [laughs] Yeah.

**[26:38](https://www.youtube.com/watch?v=r305-aQTaU0&t=1598s)** Can you like initialize with a smaller model so you don't have to start from noise, so you can have to do less forward passes?

**[26:43](https://www.youtube.com/watch?v=r305-aQTaU0&t=1603s)** Um, the, the problem with that is if you train it with noise, it expects noise. You'd have to train it with the small model as you like the output and that just adds complexity.

**[26:55](https://www.youtube.com/watch?v=r305-aQTaU0&t=1615s)** So we don't usually do that. Yeah.

**[26:59](https://www.youtube.com/watch?v=r305-aQTaU0&t=1619s)** Is there a paper like several versions back that you can actually go and implement and learn more about it?

**[27:05](https://www.youtube.com/watch?v=r305-aQTaU0&t=1625s)** Um, well, not from, not from our team, but yeah, there are-- there's a bunch of literature out there, yeah.

**[27:09](https://www.youtube.com/watch?v=r305-aQTaU0&t=1629s)** Okay.

**[27:10](https://www.youtube.com/watch?v=r305-aQTaU0&t=1630s)** Yeah.

**[27:11](https://www.youtube.com/watch?v=r305-aQTaU0&t=1631s)** Which are respectively composed.

**[27:13](https://www.youtube.com/watch?v=r305-aQTaU0&t=1633s)** Yeah. You get the idea, I think.

**[27:16](https://www.youtube.com/watch?v=r305-aQTaU0&t=1636s)** Yeah.

**[27:17](https://www.youtube.com/watch?v=r305-aQTaU0&t=1637s)** Yeah. Any other questions? There was a lot of questions there. Gotten through them all. That's good. Oh, one more. Okay.

**[27:25](https://www.youtube.com/watch?v=r305-aQTaU0&t=1645s)** All right. This is a random one. What happens if you ask it to generate noise?

**[27:29](https://www.youtube.com/watch?v=r305-aQTaU0&t=1649s)** Um, I don't know. [laughs] I don't think we've tried to do that. [laughs] [laughs]

**[27:37](https://www.youtube.com/watch?v=r305-aQTaU0&t=1657s)** Probably would work. It would probably do something.

**[27:39](https://www.youtube.com/watch?v=r305-aQTaU0&t=1659s)** Yeah.

**[27:41](https://www.youtube.com/watch?v=r305-aQTaU0&t=1661s)** Yeah.

**[27:43](https://www.youtube.com/watch?v=r305-aQTaU0&t=1663s)** Probably.

**[27:43](https://www.youtube.com/watch?v=r305-aQTaU0&t=1663s)** Cool. Okay. Thanks, everybody. [clapping] [outro jingle]
