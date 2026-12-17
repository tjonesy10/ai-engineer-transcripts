---
title: "What Is a Humanoid Foundation Model? An Introduction to GR00T N1 - Annika & Aastha"
video_id: "mWKYvT9Lc50"
url: "https://www.youtube.com/watch?v=mWKYvT9Lc50"
upload_date: "2025-07-28"
date_precision: "exact"
duration: "17:47"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3111
---

# What Is a Humanoid Foundation Model? An Introduction to GR00T N1 - Annika & Aastha

[Watch on YouTube](https://www.youtube.com/watch?v=mWKYvT9Lc50) · uploaded 2025-07-28 · 17:47 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/mWKYvT9Lc50-what-is-humanoid-foundation-model-introduction))

## Transcript

**[00:00](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=0s)** [on hold music] Hi everyone, I'm Annika.

**[00:17](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=17s)** Uh, this is Aastha. We both work at NVIDIA, and we were part of the team that developed the GR00T N1, uh, robotics foundation model. So today, we're gonna give you a sense of what that is and, and how you go about building a robotics foundation model.

**[00:31](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=31s)** But before we get into it, uh, I feel like a lot of people start talks here with a hot take. Uh, so the hot take that I'm bringing to an AI conference is that we're not necessarily running out of jobs.

**[00:42](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=42s)** Uh, so this was a report done by McKinsey, uh, part of their Global Institute, showing that in the world's 30, uh, most advanced economies, there's actually too many jobs, uh, for the number of people that could fill them.

**[00:56](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=56s)** And really the two things you should look at in this whole graph is the 4.2x, that's been the, the rate at which we're getting more jobs than people could fill it over the last decade, and this line that I'm highlighting in red, that's where we're in trouble, where there's just more jobs than able-bodied people to fill those

**[01:12](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=72s)** jobs. Uh, and obviously, uh, there's a real conversation around AI and jobs, so it helps to look at what industries, uh, are h- largely affected. I'm gonna highlight a couple in red.

**[01:24](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=84s)** So leisure, hospitality, healthcare, construction, transportation, manufacturing. Um, I, I guess you can figure out what they have in common. None of them can be solved by ChatGPT alone. Uh, they require operating instruments, uh, and devices in the physical world, uh, and they require physical AI.

**[01:45](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=105s)** So that's, that's really the big challenge, uh, that I see over the coming years, is how do we take this huge amount of inte- intelligence that we're seeing in language models, um, and make it operable in the, in the physical world.

**[01:57](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=117s)** The other question around humanoids is: Why do we build them to look like humans? Um, it's not just because we want them to look like us. The world was made for humans.

**[02:06](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=126s)** Uh, it's very hard to have generalist robots operate in our world and be generally useful, uh, without copying our physical form. Uh, there's a lot of specialist robots that do incredible things.

**[02:18](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=138s)** I don't know if you got to try the espresso, uh, from the barista robot downstairs. Makes a good espresso. Uh, but that robot couldn't even cook rice. [chuckles] So if we want a robot that can do multiple tasks for you, um, it's just a lot easier to try and imagine that that robot, uh, can operate in, in our

**[02:35](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=155s)** human world. So how do we do this? There's three big buckets, three big stages. First one is data, collecting or generating or multiplying data, which we'll talk quite a lot about.

**[02:47](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=167s)** Um, and now that you have this synthetic and, and real data, but largely synthetic data, uh, you train a model. We'll also talk about what that architecture and, and training paradigm looks like.

**[02:58](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=178s)** And then finally, we deploy, uh, on the robot, uh, or at the edge. Uh, this is what we call the physical AI life cycle, so generate the data, consume the data, and then finally deploy and, um, have this robot operable in the physical world.

**[03:15](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=195s)** NVIDIA also likes to call this the three-computer problem, because they have very different compute characteristics. So at the simulation stage, you're looking for a computer that's powerful at simulating, something like an OVX Omniverse machine.

**[03:28](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=208s)** Um, there's a lot of really interesting work happening on the simulation side, but that has a very different type of, uh, workload than when we're training and we're using a DGX to just consume this enormous amounts of data and, and learn, learn from that.

**[03:42](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=222s)** And then finally, when we're deploying at the edge, it needs to be a model that's small enough and efficient enough, uh, to run on an edge, edge device, uh, like an AGX.

**[03:52](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=232s)** Um, and really this is, this is Project GR00T. So Project GR00T is NVIDIA's strategy, uh, for bringing humanoid and other forms of robotics, uh, into the world, and it's everything from the compute infrastructure to the software to the research that's needed.

**[04:07](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=247s)** It's not simply, um, just one foundation model. But that is what we'll be fo- focusing on in this talk because, uh, that's what, what we worked on. Uh, so the GR00T N1 Foundation model was announced at GTC in March.

**[04:20](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=260s)** Uh, it is open source, uh, it is highly customizable, um, and a very big part of it that is cross-embodiment. So basically, you can take this base model, uh, the specific embodiments that we have fine-tuned for, uh, but the whole premise is that you can take this base model, it's a two billion parameter model, which in the

**[04:36](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=276s)** world of LLMs is tiny, but still pretty sizable for a robot, um, and then go and, go and modify it for your embodiments, your use cases. So let's start with the first huge, daunting task in the world of robotics:

**[04:50](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=290s)** data. Um, when, when the GR00T team actually started thinking about data, uh, they put together this idea of the data pyramid, which is very elegant, but it was born out of desperation and necessity.

**[05:03](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=303s)** Um, the data you want does not exist in quantities. There's no-- there is no internet-scale, uh, dataset to scrape or download or put together because, uh, robots ha- haven't made it YouTube yet.

**[05:15](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=315s)** Uh, so really at the top of the pyramid, we have the real world data, which is robots doing things, real robots doing real tasks and solving them. Um, and how it's collected is humans teleoperate a robot most of the time.

**[05:27](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=327s)** So wearing, uh, like an Apple Vision Pro and wearing gloves. There's all kinds of ways to teleoperate the robot. But you have a real robot successfully completing a task, and then you have that ground truth data. [lip smack]

**[05:39](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=339s)** So you can imagine this is very small in quantity, very expensive, um, and we put 24 hours per robot per day 'cause that's how many hours a human has.

**[05:49](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=349s)** But the reality is that humans and robots get tired, uh, so it's not even 24 hours. Uh, so really this is, is very, very limited dataset. Uh, and then at the bottom of the pyramid, we have the internet.

**[06:00](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=360s)** So we have- Huge amounts of video data, and it's typically humans solving tasks. So you can imagine someone collecting a cooking video tutorial, uh, and putting that out there.

**[06:12](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=372s)** Uh, with this unstructured data, it's not necessarily relevant to robots, um, but there is some value in that, so we, we didn't wanna completely discard it. It, it forms part of this cohesive data strategy.

**[06:23](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=383s)** Uh, and then f- in the middle, synthetic data. Uh, and this is, this is a topic that could fill this whole entire talk, and I've cut down so many slides on, on just this section because in theory, this is infinite, right?

**[06:37](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=397s)** You could just let the GPU keep generating more data. Um, but in practice, creating high quality simulation environments is very labor-intensive, and it requires serious skill. Um, and then on top of that, uh, the other technique, which I will share a little bit about...

**[06:54](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=414s)** Oh, sorry. Let me go one back. Uh, is, is taking the human trajectories that we do collect, so human teleoperation data, and trying to multiply it, um, through essentially video generation models, so through world foundation models that we fine-tune to do this task.

**[07:10](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=430s)** Uh, but even in that case, there's, there's a lot of active research in how we take the little bits of high quality data that we have and multiply it, as well as how we, uh, s- effectively combine, uh, simulation data with this real world data.

**[07:24](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=444s)** Uh, so this is DreamGen. This was something that was announced at Computex, uh, very recently. Uh, all in all, this data piece is a huge part of what the Project GR00T is about.

**[07:35](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=455s)** Um, so there's many, many solutions here in terms of the teleop, uh, and the data strategy. But for now, the next piece is, how do we bring all this data into an architecture?

**[07:45](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=465s)** Uh, so I'm gonna hand over to Aastha to explain that part.

**[07:48](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=468s)** Thank you, Annika. Um, do you guys hear me? All right. Awesome. Uh, so before we dive into... Thank you. Before we dive into the architecture, I'm going to show to you what an example input looks like and what an example output looks like.

**[08:03](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=483s)** So what you see here is the image observation, the robot state, and the language prompt. That's the input. And then what's the output? The output is a robot action trajectory.

**[08:14](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=494s)** So the prompt was to pick up the industrial object and place it in the yellow bin, and that's what the robot does. It picks up and places it in the yellow bin very neatly.

**[08:23](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=503s)** But this is what it appears to us as humans, but is the robot or the humanoid seeing the same? Not really. The humanoid sees this. It sees a bunch of vectors, floating point vectors, which control the different joints.

**[08:39](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=519s)** So you're seeing the output as a trajectory, which is like motion of the robot hand, but that's not what the robot is seeing. It uses these vectors to actually generate a continuous action.

**[08:51](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=531s)** And to set context on what a robot state and action is, you can imagine the state is the robot's snapshot at an instant, instance of time. So including the physique of the robot and the environment, that's the state, and then the action is what the robot decides to do next based on the state.

**[09:12](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=552s)** So moving on and diving a bit deeper into the architecture. The GR00T N1 system introduced a very interesting concept, and this concept is inspired from Daniel Kahneman's book, Thinking, Fast and Slow.

**[09:27](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=567s)** Uh, show of hands, how many of you have read the book? Amazing. That helps to explain. So it's inspired by the same concept, but it has-- it's applied to a robotics con- context.

**[09:39](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=579s)** So we have two systems, System 1, System 2. System 2, you can imagine, is the brain of the robot or the brain of the model. So that's the part which is actually trying to break down the complex tasks, so make it simpler such that the System 1 can execute on it.

**[09:57](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=597s)** So you can think of System 2 as the planner, which executes slowly to break down the complex task, and then System 1 is the fast one. It operates almost at 120 hertz, and it basically executes on the task that System 2 puts out for it.

**[10:13](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=613s)** And then now we're going to delve another level deeper into the architecture, and it's okay if all of this is complicated to you because it's not very straightforward. [chuckles] So we have the input as the robot state and the noised action.

**[10:27](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=627s)** You must be wondering why we've called it noised action. Noised action is a natural state because these sensors don't capture the action perfectly, so we have noised action. Uh, and then they're passed to a state encoder and an action encoder, which generate some tokens.

**[10:43](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=643s)** Uh, and, um, you may be familiar with tokens. We've talked about LLMs, agents a lot, so the same concept, but just different kinds of tokens, so state tokens, action tokens.

**[10:55](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=655s)** And then it's passed through a diffusion transformer block, and the diffusion transformer block is essentially, um, multiple layers of cross-attention and self-attention.

**[11:06](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=666s)** And bringing in the other piece, which is the vision input and the text input. So you have the vision encoder, which takes the image input, generates some tokens, passes it to the VLM to bring it to, like, a standardized encoding format, and then the text tokenizer, which takes the text input, again, does the same, passes through the

**[11:25](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=685s)** VLM. And then all of this, uh, all of the output tokens from the VLM, uh, in this case, in case of GR00T N1, it was the Eagle 2 VLM, is passed into the cross-attention, uh, layer of the diffusion transformer block, and then you get some output tokens.

**[11:44](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=704s)** These are the output tokens. Uh, but these output tokens are still not ready to be consumed by the physical robot, so you need to make it consumable by the physical robot.

**[11:55](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=715s)** And that's where you have this key piece called the action decoder. So it, it may seem like there's lots of encoders, lots of decoders, but you can say that the action decoder is the one which gives the model capability to be a generalist.

**[12:09](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=729s)** So you're giving it an action decoder which is specific to the embodiment that you're going to use, whether it's a humanoid hand or a robot arm, an industrial robot arm, that's where that action decoder comes into place.

**[12:21](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=741s)** It's specific to the embodiment you're trying to use. And then it's going to translate it specific to your embodiment and output an action vector, which can be translated into continuous robot motion or embodiment motion.

**[12:36](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=756s)** Just going to give you a second to digest all of this. Uh, so you can see that the action decoder is very, very important because otherwise you would only be able to train a model for one specific embodiment.

**[12:47](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=767s)** But this model can leverage foundation knowledge from all different, um, embodiments and then bring it to one particular embodiment. The concept,

**[12:57](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=777s)** the concept is similar to the concept of a foundation model, essentially. Uh, moving on to the next slide.

**[13:06](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=786s)** There are two main ways of robot learning. Uh, and the reason I chose to keep this slide is because it came up a lot in the conversations I was having the past couple of days.

**[13:16](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=796s)** Uh, there are two ways of training robots. One is imitation learning, and the other is through reinforcement learning. Imitation learning, uh, in simple English terms, imitation means to copy someone, like learn by copying.

**[13:33](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=813s)** That's exactly what's happening here. So you have a human expert, and the robot is trying to copy the human expert, and, uh, you're trying to minimize the loss between the expert and the human.

**[13:44](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=824s)** So you have a gold standard, you're trying to match up to the gold standard. And then in case of reinforcement learning, it's more of a trial and error format.

**[13:52](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=832s)** So what you're doing is you just, uh, maximize the reward. So you don't have a golden state, you're trying to just reach wherever you can, the best you can.

**[14:02](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=842s)** You can think of it similar to having siblings. When there are siblings, parents try to compare between the two, and they're like, "You need to be like your elder sibling."

**[14:10](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=850s)** But then there's no sibling, and in that case, you can just be as good as you want. [laughing]

**[14:15](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=855s)** So, so that's reinforcement learning for you. And like all things good and bad in this world, both of them come with pros and cons. Uh, with the imitation learning, you're severely bottlenecked by the expert data, which is quite expensive.

**[14:28](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=868s)** Uh, but in case of reinforcement learning, you don't have that bottleneck, but it's... the key challenge is the sim to real. So there's a huge gap between going from sim to real, and it's a active area of research.

**[14:40](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=880s)** A lot of research labs, uh, universities are going behind it. So that was the two ways of training robots, and, uh, GR00T N1 used both of these in some ways.

**[14:51](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=891s)** Um, here is an example of the trained model. What can it do? So on the left, you see the model being able to do a few pick and place tasks in the kitchen.

**[15:02](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=902s)** On the right top, uh, you can see with enough training, the model can be taught how to be romantic as well. Uh, you don't see all the fallen champagne glasses and fallen flowers which be-went behind capturing this perfect snap.

**[15:16](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=916s)** Uh, and then the bottom right, uh, is two robot friends trying to get, uh, do an industrial task, like a pick and place task again. But these are not, um, the only tasks that these, these humanoids or robots can be do- can be doing.

**[15:29](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=929s)** They can be extended to any task, any environment, uh, and that's why we have a foundation model, a generalist foundation model, which can be expanded to any downstream task.

**[15:42](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=942s)** So this is going to be my conclusion. Uh, there are three core principles that we spoke about today, and each of these is very hefty by itself. Uh, but primarily the data pyramid.

**[15:57](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=957s)** Annika spoke about this. In case of LLMs, uh, or text data or text models, you have the whole internet which you can be scraping to generate data, but there's no such internet scale data for actions.

**[16:10](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=970s)** So that is one of the key challenges that you need to address, either via simulation or by imitation learning, ge-generating expert data, teleoperation, all sorts of things. The next thing is the dual system architecture.

**[16:23](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=983s)** Uh, previously what used to happen was each of these components was trained independently, and that resulted in some kind of disagreement between the two systems. The GR00T N1 introduces this coherent, uh, architecture where both the System 1 and System 2 are being co-trained, and that kind of helps to optimize the whole stack instead of ident- individually trying

**[16:48](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=1008s)** to train, train the pieces. And then the third piece and the final piece, uh, is the generalist model. So in case of the generalist model, you are able to leverage foundation knowledge from the model and extend it to different embodiments, different tasks.

**[17:05](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=1025s)** You're-- You can think of it like how you have, in case of large language models, you have a base foundation Llama 2 70B model, or there's Llama 4 now or Llama 3.

**[17:15](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=1035s)** I, I don't know which is the latest. But you can extend it, uh, to any fi... You can fine-tune it to any task or, like, domain adapt it. Similarly, you have the GR00T N1 model, which can be adapted to any embodiment and any downstream task.

**[17:30](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=1050s)** Thank you so much for attending our talk today. Uh, we're really happy you were here. Uh, please let us know if you have questions. We'll be outside hanging out.

**[17:38](https://www.youtube.com/watch?v=mWKYvT9Lc50&t=1058s)** Uh, thank you so much. We appreciate it. [clapping] [upbeat music]
