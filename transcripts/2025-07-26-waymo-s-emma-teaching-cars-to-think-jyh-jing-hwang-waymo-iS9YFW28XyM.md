---
title: "Waymo's EMMA: Teaching Cars to Think - Jyh Jing Hwang, Waymo"
video_id: "iS9YFW28XyM"
url: "https://www.youtube.com/watch?v=iS9YFW28XyM"
upload_date: "2025-07-26"
date_precision: "exact"
duration: "17:28"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2697
---

# Waymo's EMMA: Teaching Cars to Think - Jyh Jing Hwang, Waymo

[Watch on YouTube](https://www.youtube.com/watch?v=iS9YFW28XyM) · uploaded 2025-07-26 · 17:28 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/iS9YFW28XyM-waymos-emma-teaching-cars-think))

## Transcript

**[00:00](https://www.youtube.com/watch?v=iS9YFW28XyM&t=0s)** [on-hold music] So I, I think a lot of people here already took Waymo here in San Francisco.

**[00:21](https://www.youtube.com/watch?v=iS9YFW28XyM&t=21s)** So we drive every day, and I think the technology just works as you all witness. So, uh, I'm gonna talk a little bit about the history of autonomous driving research, like what it took to, to, to take us here and in the current status.

**[00:36](https://www.youtube.com/watch?v=iS9YFW28XyM&t=36s)** So in the autonomous driving history, uh, people started the research in 1980s, where it's just very simple neural networks. There are three layers. And over time, people start to think about, you know, going deeper and deeper.

**[00:51](https://www.youtube.com/watch?v=iS9YFW28XyM&t=51s)** And then in around, uh, 2020, there is papers from NVIDIA and other, uh, research labs publishing end-to-end driving models. And this is one of the videos that they published at that time, right?

**[01:04](https://www.youtube.com/watch?v=iS9YFW28XyM&t=64s)** And then we can, we can check it out, right? The, the, the car in front driving is the autonomous driving cars from the research labs at that time. And you can see that it's actually drifting, right?

**[01:15](https://www.youtube.com/watch?v=iS9YFW28XyM&t=75s)** So this is more like a L2, uh, sort of technology, and [chuckles] you, you wouldn't want to basically ride in it. So why is an L4 system that Waymo has so much better, right?

**[01:27](https://www.youtube.com/watch?v=iS9YFW28XyM&t=87s)** You can see it drives around the San Francisco in various regions, in downtown areas, and it avoids pedestrians, cyclists, and it makes roads very safe. So, so the secret is very basically on the top, where, uh, you can see that this is a sort of visualization or debugging screen, where it visualize everything that the system understands.

**[01:50](https://www.youtube.com/watch?v=iS9YFW28XyM&t=110s)** So it can actually capture all the cars, pedestrians, cyclists, traffic lights, crossroads, and it understand almost everything related to driving. And we can see, uh, this is a very complicated system.

**[02:05](https://www.youtube.com/watch?v=iS9YFW28XyM&t=125s)** If we break it down, it's basically a perception system where it understands the world, and there is a prediction system that basically predicts the future of... future world states given the current one.

**[02:18](https://www.youtube.com/watch?v=iS9YFW28XyM&t=138s)** And finally, there is a planning system that basically tell us, like, how we should drive in this scenario. Like, we should turn right, how much acceleration, how much steering, et cetera.

**[02:29](https://www.youtube.com/watch?v=iS9YFW28XyM&t=149s)** So this is the, the whole autonomous driving system that is very complicated and dedicated. But it, it solves problems, right? It drives in San Francisco today. So what else?

**[02:40](https://www.youtube.com/watch?v=iS9YFW28XyM&t=160s)** So what are we heading with autonomous driving? The, the answer is scaling, right? So we've proven that we are operating in Phoenix, San Francisco, Austin, and Los Angeles today, and it's offering the rider-only service.

**[02:57](https://www.youtube.com/watch?v=iS9YFW28XyM&t=177s)** However, we are-- our ambition is not going to stop in just four cities now. So in this year, we are doing a road trip where we are visiting about 10 cities, um, in various locations.

**[03:09](https://www.youtube.com/watch?v=iS9YFW28XyM&t=189s)** Here is the map. And you can even see that we are actually going across the globe to, to Tokyo, Japan. So there is a lot of challenges when we start to scale.

**[03:24](https://www.youtube.com/watch?v=iS9YFW28XyM&t=204s)** So just recently, we finished a open challenge for participants to solve some of the hardest problems that we see in our scaling. So let's replay the video a little bit here.

**[03:38](https://www.youtube.com/watch?v=iS9YFW28XyM&t=218s)** So on the, on the top left, there is a marathon runner on the right, and then there is, uh, cones around the, the, the, the roads. And most interestingly is that when we drive, uh, closer to the intersection, if you look at the traffic light, it's actually red.

**[03:55](https://www.youtube.com/watch?v=iS9YFW28XyM&t=235s)** But there is a traffic control man waving us to go ahead. So it's actually green. [laughing] And, and this is very confusing, right? And all these long tails are very challenging to solve.

**[04:06](https://www.youtube.com/watch?v=iS9YFW28XyM&t=246s)** And there are challenges in, like, a lot of times that you've never seen it in your entire life of driving. But for Waymo, at Waymo scale, we will see very, very often, and we need to solve them to, in order to scale.

**[04:23](https://www.youtube.com/watch?v=iS9YFW28XyM&t=263s)** So one of the, the, the, the solutions arises where foundation model is, is very generalizable, right? So let's just take a example here that we feed in Gemini. Right, you can see the video where when we were driving peacefully, suddenly there are a, a, a bunch of angry birds, right?

**[04:41](https://www.youtube.com/watch?v=iS9YFW28XyM&t=281s)** They, they appear and attack our car virtually, right? So that's where we need to react. But for a car to understand the scenario, it also unders-- has to understand, okay, this is a flock of birds and how they are going to behave, how they are going to interact with the car, right?

**[04:58](https://www.youtube.com/watch?v=iS9YFW28XyM&t=298s)** This is not the everyday driving that you see, but this is a critical long tail. So let's see what Gemini responds. So Gemini basically says that a large flock of birds suddenly takes flight from the ground in front of the vehicle, and the expected behavior is basically to slow down and, uh, remain alert and possibly adjust the

**[05:20](https://www.youtube.com/watch?v=iS9YFW28XyM&t=320s)** speed, uh, afterwards. So this is a very, basically, I would say, perfect answer to how we should drive with respect to this scenario. And this is another scenario where you can see there is a scooter rider in front of us, and unfortunately, uh, she slipped, right?

**[05:38](https://www.youtube.com/watch?v=iS9YFW28XyM&t=338s)** And this is because Ge-- basically, it's at night and there, there was rain earlier, so the, the road was wet. So these kind of events also happens, um, quite often, like when the scale is large, right?

**[05:54](https://www.youtube.com/watch?v=iS9YFW28XyM&t=354s)** But this is a very much a safety critical events that we, we really want to get it right and get it perfect. And let's ask Gemini again. And Gemini actually identified the entire scenario correctly, and even identify a, a gas station, uh, in faraway scene.

**[06:11](https://www.youtube.com/watch?v=iS9YFW28XyM&t=371s)** So I, I think it's very telling that in today's foundation models, they actually generalize well in these kind of rare events. And the questions becomes like, how, how do we, like how do we leverage this technology for autonomous driving?

**[06:30](https://www.youtube.com/watch?v=iS9YFW28XyM&t=390s)** So here is our exploration, uh, in research, where we want to have a more generalizable autonomous driving system by leveraging Gemini or other multimodal large language models.

**[06:43](https://www.youtube.com/watch?v=iS9YFW28XyM&t=403s)** So here we, we call this EMMA. So this is the simplest form of EMMA, where the idea is very straightforward. Yeah. Gemini is very good at generalizing in various scenarios.

**[06:55](https://www.youtube.com/watch?v=iS9YFW28XyM&t=415s)** So let's just put it to drive. So how do we do that? Um, so on the top left is about router, where we want to know where we are going in this current, uh, driving.

**[07:10](https://www.youtube.com/watch?v=iS9YFW28XyM&t=430s)** So for example, like you can think about it as a Google Map signal, and then it tell us, "You should turn left or turn right at the next intersection," something like that.

**[07:19](https://www.youtube.com/watch?v=iS9YFW28XyM&t=439s)** And then we translate it into text, just pure text. And then on the bottom left, we have the, the, the vehicle with surrounding cameras. There are eight cameras in this image, and it covers 360 degrees.

**[07:33](https://www.youtube.com/watch?v=iS9YFW28XyM&t=453s)** And then we just input this video and the text, the, the routing text to, to EMMA, basically built on top of Gemini, and then we ask Gemini how to drive in the next scenario, right?

**[07:46](https://www.youtube.com/watch?v=iS9YFW28XyM&t=466s)** So Gemini will output, um, future waypoints, which means the future locations of this car should be in in the next few seconds. So this, this, this method is very simple, right?

**[07:58](https://www.youtube.com/watch?v=iS9YFW28XyM&t=478s)** Like, and there are three major traits here. The first thing is that it is self-supervised, because whenever we have a driving log, right, we know where the car were.

**[08:10](https://www.youtube.com/watch?v=iS9YFW28XyM&t=490s)** So at any time point, we can use this formulation to train the model, because we know where the future the car should be in. So this is sup-- self-supervised, very scalable.

**[08:21](https://www.youtube.com/watch?v=iS9YFW28XyM&t=501s)** The second thing is it is camera only. We, we don't have lidar yet because, you know, Gemini is a camera model. So we only need cameras to drive. The third thing is that it is high-definition map free.

**[08:33](https://www.youtube.com/watch?v=iS9YFW28XyM&t=513s)** I think for people who are-- who understand autonomous driving technology to a certain extent, like we usually hear that Waymo's car needs a lot of map priors. So in this model, we actually don't need any maps besides Google Map.

**[08:49](https://www.youtube.com/watch?v=iS9YFW28XyM&t=529s)** So how, how was the performance here? So we, we basically conducted a-- on a research benchmark called nuScenes. This is one of the most popular open-loop planner benchmarks. And for this simple model, it achieves state-of-the-art quality compared to all other models at that time.

**[09:06](https://www.youtube.com/watch?v=iS9YFW28XyM&t=546s)** So basically, whatever like customized model, small model, large models, like with this simple formulation, we can already achieve the, the best quality.

**[09:17](https://www.youtube.com/watch?v=iS9YFW28XyM&t=557s)** So now we are thinking more towards like, okay, so the self-supervised method does work to some extent, but there are a lot of drawbacks that we want to basically remedy, right?

**[09:28](https://www.youtube.com/watch?v=iS9YFW28XyM&t=568s)** The first thing is that, okay, we have had a lot of labeled data, a lot of expert models. How do we leverage them to further improve the quality? The second thing is that there is a very clear drawback about end-to-end models where the explainability is not there, right?

**[09:47](https://www.youtube.com/watch?v=iS9YFW28XyM&t=587s)** Like we can only see the, the output of planner, but we don't know what happens inside. So here is what we do, right? We basically have a chain-of-thought process before outputting the, the planner.

**[10:01](https://www.youtube.com/watch?v=iS9YFW28XyM&t=601s)** So basically, we let the model explain itself about how it should drive in this scenario. For example, we ask the model to identify critical objects on the road first.

**[10:13](https://www.youtube.com/watch?v=iS9YFW28XyM&t=613s)** In this scenario, they, they identify the cyclist and the vehicle. And then we ask them to explain what kind of behaviors those critical objects will, will do and what kind of driving meta decision that we should, we should go for.

**[10:27](https://www.youtube.com/watch?v=iS9YFW28XyM&t=627s)** And in this scenario, it says we should just keep the normal speed. In some of the scenario, it will say we should yield or slow down, something like that.

**[10:37](https://www.youtube.com/watch?v=iS9YFW28XyM&t=637s)** And with this, we actually achieved an even better planner. Um, it's measured in our own Waymo Open Motion Dataset. And this, this dataset is actually hundred K dataset, about hundred times larger than the nuScenes dataset.

**[10:52](https://www.youtube.com/watch?v=iS9YFW28XyM&t=652s)** And more importantly is that the baselines are much stronger because they are not-- they, they are specialized models. They are Wayformer and MotionLM. So they are basically built on top of very sophisticated oracle perception system, and they takes inputs from, from those oracle perception and road graph, that's basically high-definition map, and traffic light states.

**[11:16](https://www.youtube.com/watch?v=iS9YFW28XyM&t=676s)** So they have inputs from everything almost, and then their own job is to output the planner. So this is-- these are very strong baselines. And with chain-of-thought reasoning, you can see that it actually comes on top.

**[11:29](https://www.youtube.com/watch?v=iS9YFW28XyM&t=689s)** So with this architecture, we actually, uh, see that. It actually performs very well in the academic setting.

**[11:39](https://www.youtube.com/watch?v=iS9YFW28XyM&t=699s)** So one promise in foundation model is that, you know, OpenAI created this kind of popularized the scaling laws. It basically says that the quality will keep improving if you have a larger model and larger dataset.

**[11:52](https://www.youtube.com/watch?v=iS9YFW28XyM&t=712s)** And we, we, we are showing here that if we train, like this is a dataset that's magnitude larger than any of the academic datasets that's released publicly. And we see that if we keep training, uh, more data- And we see the quality keeps improving.

**[12:11](https://www.youtube.com/watch?v=iS9YFW28XyM&t=731s)** So the, the y-axis is the perplexity here. So it basically means that the lower the perplexity, the better the planner results. So we see the quality can, can be further improved.

**[12:24](https://www.youtube.com/watch?v=iS9YFW28XyM&t=744s)** So, um, we talk about the explainability here, and one thing that we also are thinking about is that, uh, why not just train, um, various tasks, right? Like, because it is a vision language models at the core, and the language part is super flexible, we can basically formulate any types of tasks with it.

**[12:48](https://www.youtube.com/watch?v=iS9YFW28XyM&t=768s)** So, so we think about, like, let's make EMMA the most generalizable model possible, right? So we add a lot of different tasks into it. Uh, in this example, we, we demonstrate 3D detection, road graph estimation, and some kind of freeform VQA here.

**[13:05](https://www.youtube.com/watch?v=iS9YFW28XyM&t=785s)** And for any prompt on the left, uh, if you enter it, then EMMA will spit out the answers correspondingly. So it will have the first one is the, the end-to-end driving, the second one is 3D detection, et cetera.

**[13:18](https://www.youtube.com/watch?v=iS9YFW28XyM&t=798s)** And then we decode and visualize the results on the right.

**[13:24](https://www.youtube.com/watch?v=iS9YFW28XyM&t=804s)** So we also measure the, the detection quality here on our Waymo Open Dataset. So it actually achieves a very similar quality compared to other state-of-the-art models. So this demonstrates the EMMA's capability on generalizing two different tasks and co-training them together.

**[13:43](https://www.youtube.com/watch?v=iS9YFW28XyM&t=823s)** So here, here are some visualization of the EMMA's outputs, including the driving trajectory detection and road graph. So I think the, the predictions are, are reasonably well.

**[13:57](https://www.youtube.com/watch?v=iS9YFW28XyM&t=837s)** So now it seems like we have, um, some kind of prototype for, for end-to-end multimodal large language models. But then the, the question comes next is about how we evaluate it, validate the version, and make sure that it's safe.

**[14:12](https://www.youtube.com/watch?v=iS9YFW28XyM&t=852s)** So evaluation is part of, you know, the, the entire solution, right? We cannot really make, make this model succeed without any evaluation. And does... For evaluation previously, all the results I showed was about open loop evaluation, which means that we just replay the video and then see the...

**[14:33](https://www.youtube.com/watch?v=iS9YFW28XyM&t=873s)** check the model quality. But this is usually not the most faithful way to, to, to do evaluation, so there are simulations and real world road testing. And simulation means that we create a, a virtual world where we can test our model to drive the car in that world.

**[14:52](https://www.youtube.com/watch?v=iS9YFW28XyM&t=892s)** And real road testing is just deploying it. So the difficulties are different, and usually we trust simulation a lot more compared to open loop.

**[15:04](https://www.youtube.com/watch?v=iS9YFW28XyM&t=904s)** So one thing that we are also thinking about is that, yes, foundation models in the generative world are, are, is also very advanced. This is a Veo 2 from Google DeepMind, where we see the videos generated are very realistic.

**[15:18](https://www.youtube.com/watch?v=iS9YFW28XyM&t=918s)** So we are also thinking about maybe we can leverage it for simulation. So this is also, like, our latest research, um, sensor simulation for end-to-end driving evaluation. So for this model, we actually use a open sourced, um, generative models from Google, and then we generate the, the, the videos, and then we use that to basically place our

**[15:42](https://www.youtube.com/watch?v=iS9YFW28XyM&t=942s)** EMMA, and then we can evaluate the, the quality. And we can also control in various conditions, like we can change the weather, we can change the time, we can change a lot of different ways.

**[15:54](https://www.youtube.com/watch?v=iS9YFW28XyM&t=954s)** Uh, due to time, I basically removed those videos, so sorry about that, the visual part. So this is the results where we can test our EMMA planner in various conditions, right?

**[16:06](https://www.youtube.com/watch?v=iS9YFW28XyM&t=966s)** We can switch from rain to no rain. We can switch different time in day. And this is very much like,

**[16:16](https://www.youtube.com/watch?v=iS9YFW28XyM&t=976s)** um, aligns with our intuition, where when it rains, when the weather is bad, then usually our planner gets a little bit worse because it's, it's a camera-only model, so it, it affects the camera domain.

**[16:29](https://www.youtube.com/watch?v=iS9YFW28XyM&t=989s)** And then for time of day is also kind of aligns where, uh, at night usually the quality is worse compared in the, in the daytime. So usually at noon or at, in the afternoon, the model will perform the best.

**[16:44](https://www.youtube.com/watch?v=iS9YFW28XyM&t=1004s)** So this is the, the last slide. So these are all generated videos that we, we, we test our models in. So I think this is a ongoing research where I, I think it's a very exciting field where we have all the foundation models, and because Waymo and Google are both belongs to Alphabet, so we get to ac-

**[17:04](https://www.youtube.com/watch?v=iS9YFW28XyM&t=1024s)** get access to all these models for free, [chuckles] sort of. Yeah, so, so we, we basically try to adapt them and try to see if we can improve the generalization and, and help Waymo to scale to the next big thing.

**[17:18](https://www.youtube.com/watch?v=iS9YFW28XyM&t=1038s)** So thank you. Thank you for your attention. [audience applauding] [upbeat music]
