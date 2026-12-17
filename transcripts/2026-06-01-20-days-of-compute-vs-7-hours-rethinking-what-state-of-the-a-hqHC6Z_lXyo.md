---
title: "20 days of compute vs 7 hours: rethinking what state-of-the-art means — Bertrand Charpentier, Pruna"
video_id: "hqHC6Z_lXyo"
url: "https://www.youtube.com/watch?v=hqHC6Z_lXyo"
upload_date: "2026-06-01"
date_precision: "exact"
duration: "19:36"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3509
---

# 20 days of compute vs 7 hours: rethinking what state-of-the-art means — Bertrand Charpentier, Pruna

[Watch on YouTube](https://www.youtube.com/watch?v=hqHC6Z_lXyo) · uploaded 2026-06-01 · 19:36 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/hqHC6Z_lXyo-20-days-compute-vs-7-hours-rethinking))

## Transcript

**[00:00](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=0s)** [upbeat music] Hello.

**[00:15](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=15s)** So, today we gonna try to ask, uh, to, to ask us the question: What AI model is state-of-the-art? And I guess this is a super important question for everyone because, of course, for our applications in research or when we deploy a product, we want al-always to have the m- the best performance out of our models.

**[00:32](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=32s)** But the problem is that state-of-the-art is a bit a confusing concept, and people maybe have different vision on this. So we'll just try to see a bit, like, first what, what...

**[00:42](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=42s)** how people approach this question and how they try to answer this question. And usually, there are two main methods that people try to, to use to know what m-model is state of the, uh, state-of-the-art.

**[00:52](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=52s)** The first one is simply, you know, they go on the, the Internet and check some public leaderboards, see, uh, what, what is the best model, uh, on, on the public leaderboard.

**[01:03](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=63s)** And another method is actually just perform some internal evaluation and again, see, based on their internal evaluation, like, what model is the best. The problem with these methods is, like, in most cases, if you apply them naively, you will always find, like, a kind of lazy solution, which is just to, to use a large foundation, uh, fo-foundation

**[01:24](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=84s)** model. So we're gonna just try to see a bit with these methods, like, what people try, uh, uh, tend to do, like, a bit, um, quick and can, uh, can, can be done better.

**[01:36](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=96s)** So the first method, again, is, like, just simply checking a public le-leaderboard. So for example, if you take the use case of, like, uh, image editing, let's try to find the best image editing model in this case.

**[01:47](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=107s)** So usually, the first step is just find some leaderboard. In this case, you can use, like, Design Arena, which is a very famous one. And then you just pick the top one, which is ChatGPT image, and then you feel that you are happy.

**[01:59](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=119s)** This is the best model for your use case. In general, it's, like, kind of a good solution. Like, you, you get, like, a first, um, reasonable, reasonable model at low effort.

**[02:09](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=129s)** But the problem is that, [lip smack] um, you don't know exactly a lot of things about how the users will interact with your model and so on, so you can actually make a much better choice.

**[02:20](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=140s)** So the first problem is that if you look at many leaderboards, but not a single one, you will see that each public leaderboard will have a different ranking. So here, maybe it's a bit small, but you can trust me, there are three leaderboards:

**[02:34](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=154s)** LM Arena, now called Arena, Design Arena, Artificial Analysis, and they try to rank image editing models. And if you try to draw a bit the difference between the, these leaderboards, you will see that it's not the same ranking.

**[02:47](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=167s)** Like, the top model is not the same. Also, like, relatively, if you compare model to be- between each other, they will be different. For example, there is one model, Hunyuan, um, that goes from rank ten on Artificial Analysis and is ranked five on, like, uh, uh, Arena.

**[03:05](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=185s)** So the idea is that each leaderboard add a different perspective, and sometimes there are also some models that have duplicate entries, so it's a bit noise, a bit what is the information you want to get out, uh, get out of it.

**[03:18](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=198s)** There are even some models that appear in the leaderboards and are not in some others. So it's hard to get the main information. And when you check actually in details like the Elo scores, so which is supposed, uh, to be the quality score you use to know what is the best model, we'll see that even these Elo

**[03:34](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=214s)** scores, they are very different. Meaning that for some, uh, area, uh, for some, um, leaderboards, it will be between one thousand one hundred to one thousand three hundreds, but for some, it will be a completely different range.

**[03:47](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=227s)** So relatively, models, we don't know how strong they are between each other.

**[03:52](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=232s)** And usually, the main solution for this is not to trust a single one, but you really to look at multiple one. And when you see that there is a lot of difference between, like, different rankings, it means that probably there are, like, some models which are approximately equivalent.

**[04:05](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=245s)** It's not because ChatGPT image is ranked to-top one on one, uh, on one leaderboard, one leaderboard, that it means that it's the best o-overall.

**[04:15](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=255s)** Another problem is, in most cases, you will have applica-- you, you will

**[04:20](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=260s)** release and use your model for specific application. What we've seen before is, like, some aggregated score over a lot of different task. I don't know, uh, for example, we'll, we can see, like, removing object, changing background, editing text.

**[04:36](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=276s)** But we can actually build some leaderboards for each of these specific use case. And this is also some leaderboards from, like, um, [lip smack] Design Arena, I guess. And

**[04:47](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=287s)** I think there is a problem with the... Okay, it, it comes back. Um, and you can see that actually, if you draw the difference for each specific use case, you will see that again, the ranking, they are completely different.

**[04:58](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=298s)** And ChatGPT image even i-is never to-top one i-i-in this, is th-- in this ranking. There are always some new model and some models which are super good at re- at removing objects, some models which are super good at doing some other things.

**[05:11](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=311s)** The idea is there is no model consistently o-outperforming the others, and, uh, there are very different models working well for d-- for different target use case. And this is normal because this is just due to, to the fact that, you know, s-some models, they have been, you know, for example, trained more on some specific task than others.

**[05:30](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=330s)** And the solution for this is when you check, like, public leaderboard, you should always try to target what your use case will, will do in the end. Like, if you focus on removing objects, look at this leaderboard and not the others.

**[05:44](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=344s)** Another problem is that usually leaderboards, they are not really statistically significant for your specific use case. So here, I try to show two d-- two different things. So, the first thing is on how many samples these leader-leaderboards are built.

**[05:58](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=358s)** And if you check on the left, for example, Artificial A-Analysis, this i-- all these, um, these rankings, they are built on, you know, few s-- um, thousand samples for each of them.

**[06:09](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=369s)** So it's not much if you compare to the, the load of inference you have for many applications. It's probably super low. Uh, for some of, of our, of our models that we have, we have millions of inference per day, so probably we'll get more information by just, like, just trying the model on our API rather than just,

**[06:26](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=386s)** uh, looking at this, um, uh, at this leaderboard. Another thing is Elo scores. Usually, you can also compute what is the win rate of each model. So when you build this c- the, the, these rankings, what you, uh, what you do is you actually make models battle against each other and ask people, "Okay, what is the best,

**[06:43](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=403s)** um, what is the best, uh, model between the, the two?" to, to a lot of users. And what you can see is actually the win rate, usually there are no models which are close to one hundred percent win rates.

**[06:54](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=414s)** It means that most of the models, they lose at least forty percent of their, of their battles. And if your use case is in this forty percent of the battles, it means that you will just-- if you take the best models, you will just, uh, take the wrong model.

**[07:10](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=430s)** So again, here it's important really to evaluate on more samples and always, like, have, like, uh, evaluation which is close to the final, uh, setup, um, the final, uh, use case conditions.

**[07:24](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=444s)** Now we can check also the second solution, uh, to, to, to try to know what is, uh, the state of the art for, uh, AI model. And the second solution is to do just internal benchmark.

**[07:36](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=456s)** One way to do it is what I see the most, uh, actually in image and video, uh, generation,

**[07:44](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=464s)** um, research and so on. People just do manual insp- inspection. They try a couple of prompts, a couple of models, and they, they get a feeling intuitively a bit what is the best model.

**[07:53](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=473s)** Another thing that sometimes people do is they just, like, run some benchmark, automated benchm- benchmark out there, and then try to see, okay, based on this benchmark, which is the one that w- that has the best performance.

**[08:05](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=485s)** So there, yes, basically then you, you just select the preferred model. So it can be, I don't know, for example, the third model or the one with the highest score.

**[08:14](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=494s)** The problem is that-- So there are a couple of problems with this, and we can start this with a little game. So here I'm just gonna show, like, three images.

**[08:23](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=503s)** And maybe one question for you is, how many people in the room prefer the first im- prefer the first image among these three?

**[08:32](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=512s)** What was the requirement?

**[08:34](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=514s)** So the, the-- This is a question, like, in general, you can ask a lot of questions. So does it, uh, adhere the prompt? Is it, is it what image do you prefer?

**[08:42](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=522s)** And so on. But-

**[08:44](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=524s)** What was the prompt?

**[08:44](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=524s)** The prompt was I, I think a little guy and a parrot or something like this. And yeah.

**[08:49](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=529s)** I like the first.

**[08:50](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=530s)** Okay. First. Who prefers the second image? Okay. A couple of people. Who prefers the third image?

**[08:58](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=538s)** The second image.

**[08:58](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=538s)** Okay. So what is great here is that we have seen that people have different preference. So it's important to see that if you do, like, manual inspection, you will be super biased to your own preference.

**[09:12](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=552s)** Right.

**[09:12](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=552s)** So it's very important to not trust only your preference, because then you have big surprise that actually it's not the, the, the models that are preferred by, by everyone.

**[09:21](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=561s)** Now we can do it again. Same question. Who prefers the first image in this case? I think the prompt was, like, probably a man eating some soup with past-- with, with pasta or something like this.

**[09:33](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=573s)** Okay. Who prefers the second image? Okay, great. And who prefers the third?

**[09:42](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=582s)** Okay. So that's also super interesting because I've seen some people changing their minds. So always on the left it was the, the, the Seedream model, middle FLUX.1, and on the, on the right, like, uh, one of the models we developed, P-Image.

**[09:57](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=597s)** And the idea is, like, also you are super biased toward the few samples that you look at. So when you do manual inspections, you are two times biased by you and by also the number of samples, the specific samples you, you look at.

**[10:09](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=609s)** So, so in general, the idea is, like, you should never only trust the ma- the, the, the, um, manual inspection. It's good to get a feeling, but it's not enough.

**[10:19](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=619s)** You should always ask many people, uh, to do it. And human evaluation is usually great, but you have to scale it, um, properly.

**[10:28](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=628s)** Another problem is that when you do now not human evaluation, but more, like, proper, like, uh, automated evaluation with, uh, with metrics, sometimes you have, like, non-consistent results. So for example, this is a bit small, but you can trust me.

**[10:44](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=644s)** We ranked like eight models regarding some metrics, like a very standard metrics which is called CLIP score. And sometimes people, when they try to evaluate image models, they do-- they check, uh, this metric first.

**[10:56](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=656s)** And you can see actually that if you check, like, the rankings for, uh, the three, uh, metrics we look, like CLIP score on different datasets, it change all the time.

**[11:05](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=665s)** And these metrics are supposed to be between zero or, uh, zero and one, or zero and one hundred. And actually the variations between models, they are super small. So it means, it means that it's hard to know from this metrics which is the best model.

**[11:19](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=679s)** What you should do is actually first having some clear understanding of what the metric does, and also use multiple m- multiple of them.

**[11:29](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=689s)** So here, for example, this is another type of metric. When you know your, you know your use case, for example, you know to, you, you know you want to be the best at text rendering, you-- there are a lot of text rendering metrics that would be better to evaluate your models.

**[11:42](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=702s)** So here you can see again, like, the ranking is way more consistent. You have always Z-Image being the first and P-Image be- being the second model. And also the variations, they are way more signi- significant.

**[11:53](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=713s)** So the models are supposed to be zero, uh, the metrics are supposed to be between zero and one, and there are, like, clear difference, uh, between, like, every, uh, every model.

**[12:04](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=724s)** So yes, in general, very important. Understand your metrics. People usually tend to just use some metrics and say, "Okay, I did my benchmark," and then I stop here. But it's important to understand what you actually measure with this.

**[12:18](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=738s)** And now a l- a last problem, which is actually common to the, the, the, the first and second method to, that we're re- that we've seen before, is that usually quality is driven by compute.

**[12:28](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=748s)** So here, this is ChatGPT image. And for the evaluation, uh, Design Arena, uh, I think, or maybe it's, uh, LM Arena, um, they did like 27, uh, 26, uh, K, uh, battles.

**[12:43](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=763s)** So it means they generated 20, um, 26K, uh, images. And each of these image takes one minute to generate. So here I summarize all this information. S- sixty-two seconds, uh, 26K, uh, evaluations.

**[12:58](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=778s)** And in total to do these 26K evaluations it takes 20 days of compute. In terms of cost, it's 5K, uh, just 5K just to, to, to run this evaluation.

**[13:09](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=789s)** And in terms of energy it's approximately, you know, 556 kilowatt, uh, kilowatt hour. So I know that people might not have the order of magnitude of what it represents, this amount of energy, so just to give, like, some idea, I check my Strava and check how much energy I was consuming by running a marathon, and actually it

**[13:29](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=809s)** represent 400 marathon just to generate all these images. So it's a lot. Uh, I'm tired after one marathon, so I don't want to do 400 for sure.

**[13:38](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=818s)** Now there are some alternative. You can use some different models. So of course this is a model that we've, we've done that does, like, um, real-time generation and editing of, of images in less than one second.

**[13:49](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=829s)** And for the same amount of, uh, evaluation, it takes only seven hours. It takes also, like, way less edi- it uses also way, um, way less, uh, money, so $265.

**[14:01](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=841s)** And instead of running 500, uh, 500 marathons, I just need to run four marathons. So if three of you want to run a marathon with me, it will be enough to, to, to do this.

**[14:13](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=853s)** So again, the idea is, like, people tend to just look at quality, but it's important not to look only at quality, but also at efficiency, because sometimes the, the additional gain you get with quality is not worth the efficiency of the, the, the compute cost.

**[14:27](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=867s)** So to the question, what model is state-of-the-art? The answer is there are multiple state-of-the-art model. And the tool I prefer for this is usually the Pareto plots, where basically on the X-axis you have one efficiency metric.

**[14:42](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=882s)** For example, on the left it's, uh, ta- latency for the generation of an image. On the right it's the price for the generation of an image.

**[14:51](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=891s)** On the Y-axis, you have some quality score, let's say the Elo score. And here you can draw the Pareto front in red. And you can see that there is not one single state-of-the-art model, but there are actually multiple of them, and there are like three or four.

**[15:05](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=905s)** And you can see that even though the quality score is not-- there is no big variations, it's alway- always between one thousand uh, one hundred and one thousand two hundreds, there is a big difference in terms of efficiency.

**[15:18](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=918s)** So you can be, like, really like times, times, I don't know, twenty times faster just by using the different model.

**[15:26](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=926s)** Even better, if you know the specific task you want to do, you can do like the Pareto for- front not with, um, a quality metric which focuses on general, general capability, but really based on quality metrics which is for the target use case.

**[15:41](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=941s)** So this is some Pareto front focusing on text rendering. And here, for example, we optimized a lot like the FLUX.2 model, FLUX.2/FLUX models. And we worked with BFL for, for this.

**[15:53](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=953s)** And you can see that you can get way faster, and you can still be on the Pareto front, uh, for the specific use case of text rendering.

**[16:02](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=962s)** So is benchmarking dead? The idea is it's not dead. We can do it properly and get a lot of useful information out of this. And if you use it, uh, in a better way, like, by taking all these, uh, you know, rules, um, when using the evaluation, you will usu- usually not find a large long, uh, a

**[16:20](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=980s)** large foundational model, but more like a lot of small, uh, preference models that will be very good for your use case. So I just listed a couple of takeaways, which are, like, evaluate on many samples.

**[16:32](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=992s)** You look at the user-- use case conditions. Use multiple benchmarks or efficiency. Uh, which are key things to keep in mind when evaluating models. And how, how to reach like state-of-the-art models in general.

**[16:44](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=1004s)** Like this is what we are doing at Pruna. We are actually building a lot of what we call preference models with, with-- that are served behind endpoint, endpoints.

**[16:54](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=1014s)** We have the fastest, for example, image, uh, models, video models that can run between one seconds to five seconds.

**[17:02](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=1022s)** And but we also try to give a lot to the open source with a lot of open source contributions with a package to show you how to compress your models on your own.

**[17:11](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=1031s)** Uh, also a lot of materials on all the best re- research papers for efficiency or even like some efficiency course.

**[17:18](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=1038s)** So thanks for your attention. [audience applauding] I think we are out, out of time, but if there are any questions, happy to take them.

**[17:39](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=1059s)** Okay, perfect. And, ah, you have a question?

**[17:41](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=1061s)** Yeah. Yeah. So about the compression that you guys do, like, uh, could you like e-elaborate like on how you do compression on video models and, uh, image models?

**[17:52](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=1072s)** Uh, sure. So actually, there are multiple, like, I mean, you know it as well. There are a lot of family of compression, uh, methods. So of course you, you can guess like quantization things we do a lot.

**[18:03](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=1083s)** And we do it a different quant- quantization for every specific module in the, in the model, which is super important. Uh, we can do also some pruning where we just remove some components which are not important.

**[18:14](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=1094s)** And, uh, for all these image and video models, something that works quite well is working on the steps of the denoiser, um, like when you generate a video or an, an image, you usually use like twenty to fifty steps to generate like, um, uh, the, the content.

**[18:31](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=1111s)** And you can actually reduce it a lot either via distillation of or caching methods.

**[18:36](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=1116s)** Okay.

**[18:36](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=1116s)** So you can instead of doing like fifty times the computations using the same backbone, you can do it way less, I don't know, twenty times or even like four times, depending on how aggressive you want to be.

**[18:47](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=1127s)** No, I'm asking because I, I'm actually on MLS video we are, we're like doing some caching.

**[18:52](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=1132s)** Yeah.

**[18:52](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=1132s)** And I wanted to understand if, if you guys know something different that I could like use-

**[18:56](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=1136s)** Yeah

**[18:56](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=1136s)** ... to make it even faster.

**[18:58](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=1138s)** So we have a, like, in our package, we have a lot of open source, uh, algorithms for good caching. Uh, but we have also some internal, you know, algorithms that we have for the models we serve behind the, the endpoint.

**[19:11](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=1151s)** But, uh, yes, there are really advanced caching methods and so on, but yeah.

**[19:14](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=1154s)** Thank you.

**[19:15](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=1155s)** Sure.

**[19:16](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=1156s)** Awesome talk.

**[19:16](https://www.youtube.com/watch?v=hqHC6Z_lXyo&t=1156s)** Thanks. Okay, then [outro music]
