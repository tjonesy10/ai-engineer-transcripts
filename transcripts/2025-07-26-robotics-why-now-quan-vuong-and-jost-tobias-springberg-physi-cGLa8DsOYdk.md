---
title: "Robotics: why now? - Quan Vuong and Jost Tobias Springberg, Physical Intelligence"
video_id: "cGLa8DsOYdk"
url: "https://www.youtube.com/watch?v=cGLa8DsOYdk"
upload_date: "2025-07-26"
date_precision: "exact"
duration: "18:07"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3273
---

# Robotics: why now? - Quan Vuong and Jost Tobias Springberg, Physical Intelligence

[Watch on YouTube](https://www.youtube.com/watch?v=cGLa8DsOYdk) · uploaded 2025-07-26 · 18:07 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/cGLa8DsOYdk-robotics-why-now))

## Transcript

**[00:00](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=0s)** [upbeat music] So good morning.

**[00:16](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=16s)** Uh, thanks for being here with us. My name is Quan. This is Tobi. Um, our mission is to make a model that can control any robot to do any task.

**[00:26](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=26s)** Now, this is not something that's ready today. Uh, we believe that there are multiple scientific, uh, breakthrough that needs to happen for us to get there. And so we're very open.

**[00:35](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=35s)** We publish our research, we open source our model, and we re- talk very publicly about what is it that we do.

**[00:41](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=41s)** And so if you think about robotics before, and not to say that it's not useful, you know, it's incredibly impactful on the world, um, but the scenario that you often see robotic in, it's either in a very constrained environment such as, you know, a factory, very repe- repetitive motion, very structure environment.

**[00:58](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=58s)** Um, and then when you try to bring them into the real world, just kind of like semi-structure. I think this is a pretty kind of well-known video of a full-body humanoid, you know, struggling to perform a somewhat simple task.

**[01:12](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=72s)** Um, it was from some time ago. Um, if you look at robotics today, what do you see? You see,

**[01:25](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=85s)** you see kind of humanoid dancing. I know-- I don't think I can do that dance move. Um, [laughing]

**[01:32](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=92s)** um, I'll try. And so, uh, you see, you see kind of very complex physical motion that robots are capable of. Um, and you also see, uh, this video on the right, which is what we released late last year of a robot operating with kind of somewhat semi-structure objects.

**[01:48](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=108s)** You know, this is clothing that just came out of a dryer that ran before, so it's very hard to control, you know, the exact initial scene of, you know, how the shirt should be.

**[01:57](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=117s)** You know, it takes out all of the shirts, manage to put them in a basket, and in the full video, you know, it goes on to, you know, bring it to a table and then complete to fold them.

**[02:06](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=126s)** So what really changed? You know, the obvious answer is that there is this AI wave that we're all riding on. Robotic benefits a lot from kind of general AI development.

**[02:15](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=135s)** Uh, but there is also this vision-language-action model that, uh, we're pioneering. And so what are they? I'll pass it off to Tobi.

**[02:24](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=144s)** Cool. Yeah. So vision-language-action models, what are they? As Quan asked. Um, well, you probably all know by now what a multimodal LLM, or we often refer to it as a vision-language model, or VLM, is by now.

**[02:37](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=157s)** Um, essentially, a VLM generally takes text and images as input, so you have some sort of prompt for the model. Um, and then it embeds them and pass them to a transformer model to autoregressively produce an answer in text, right?

**[02:50](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=170s)** So you interact with these models probably, uh, as I do every day now. Um, so and then a VLA is essentially an adaptation of a VLM for the purpose of robotics.

**[03:00](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=180s)** The model additionally gets inputs describing the robot state, so the-- such as its joints positions, and, um, instead of asking questions about what's going on in the scene, we ask the model to produce actions to control the robot directly, right?

**[03:17](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=197s)** So if VLMs and VLAs are so similar in kind of principle, then what are the additional engineering challenges that we face when we try to train such a VLA?

**[03:27](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=207s)** Um, to understand this, I wanna contrast a little bit pipelines for VLM training to what we have to do when we train a VLA for robotics. So when you as kind of like a downstream customer of these like big models that have been trained want to use a VLM, you generally kind of take, um, a model, and

**[03:44](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=224s)** you can source data from the web, and maybe you have a little bit of extra data that, that you have for your specific task that you're interested in that you supplement.

**[03:52](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=232s)** Um, and then you probably train and use an off-the-shelf model, and you fine-tune it on a large cluster somewhere in the cloud. And then finally, you can use well-established libraries for inference and deployment in the cloud, right?

**[04:03](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=243s)** So all of this is like probably bread and butter for, for a bunch of you.

**[04:08](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=248s)** Now, in contrast to that, um, if we wanna do VLA training,

**[04:12](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=252s)** um, you want to train a model to exhibit kind of dexterous frontier-level behavior, then it's an open question what the analog of data source for the web actually is, right?

**[04:24](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=264s)** And we believe that this is kind of a trillion-dollar question for the industry in some sense, and it's an entirely open research question, as Quan already, uh, said.

**[04:33](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=273s)** And then secondly, while we can use, um, VLM backbones, so we can reuse some pretrained models, we typically have to adapt them and adapt the model architectures in order to allow for models that can control robots at so- somehow high frequency controls that we need to actually make progress.

**[04:50](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=290s)** And then finally, we-- there's also no standard solution for deploying large robot policies in multiple locations on premise, on device for robots, right? So this just doesn't exist. I won't really have time to talk about the third thing in detail here, but I wanna dive into a little bit about data and model training for robotics that we

**[05:09](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=309s)** do at PAI. So first, how can we design a data engine that enables robust, highly dexterous policies for difficult tasks with robots? At PAI, we kind of believe that there currently is no standard solution for this at all that would enable us to do this, and so we're building essentially a data engine from the ground up from

**[05:27](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=327s)** zero. We are designing this pipeline to get us very quickly to some sort of impressive capability, and I hope at the end of the talk you agree that it looks somewhat impressive, but also to enable significant scaling in the next few years.

**[05:39](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=339s)** Um, so we've seen firsthand that operationalizing this pipeline is actually kind of one of the main ingredients. It's probably more than fifty percent of the work is getting the data pipeline right, getting the right data, getting it to be high quality.

**[05:51](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=351s)** So how does it work? Well, we typically start from a set of ever-expanding tasks that we pick to test what's possible in the moment, right? So these are tasks such as folding clothes, bagging groceries, many other tasks that we're interested in.

**[06:04](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=364s)** And we then have human operators control our robots using a custom runtime and teleoperation system.

**[06:10](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=370s)** You can see the system in this video here. Uh, so what happens there is there's human operators, and they are controlling what we call leader arms, where they basically trace out motions with their arms, with, uh, robot arms kind of strapped to their arms, and the motion gets transferred via software to the actual robot end effectors, right?

**[06:28](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=388s)** And this way you can demonstrate fairly intricate, highly dexterous tasks and collect that data for training afterwards. Um, and then afterwards, we have a bunch of, uh, facilities to do kind of, uh, tracking of metrics of what's going on at the moment.

**[06:47](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=407s)** I think there's another slide here. Yep. Uh, so we basically schedule these data collection, uh, sessions all the time, and each dash in this, uh, dashboard here show us from this week, this is I think from Th- from Tuesday, an operator doing a specific episode for a specific task, right?

**[07:03](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=423s)** So we collect a lot of this data all around the clock, basically.

**[07:07](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=427s)** And then we, uh, annotate that data in the cloud. We, we, we serve it, uh, in, in big buckets there and can filter it back down based on annotations and use it for model training.

**[07:19](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=439s)** After we've trained, we then get policies that can actually solve the demonstrated tasks autonomously. So here in this video, you see a model that is Pi Zero. So this is the model that Quan referred to earlier already that we released, uh, late last year.

**[07:32](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=452s)** And as you can see, it can kind of do these like f- fairly impressive, highly dexterous tasks such as, as shirt folding.

**[07:40](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=460s)** Okay, so how far have we gotten by following this approach? Well, when we started, the biggest publicly available dataset was the Open X-Embodiment dataset, which contained about three thousand eight hundred hours of data, largely from static scenes in different robot labs around the world.

**[07:56](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=476s)** After kind of running this data pipeline that I've described for six months, we had collected about ten thousand hours of successful episodes as a successful data, uh, in tens of environments covering hundreds of different tasks, enabling, for example, the kind of shirt folding policies you, you saw before.

**[08:11](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=491s)** Oops. Um, cool. Is that video actually playing? Why is that video not playing?

**[08:20](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=500s)** Can I get it to play? It can't.

**[08:26](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=506s)** Let's see what we do with the next video. Um, and then after another six months, oh, this plays, uh, we have collected many more hours of data in static scenes, but crucially have also started to collect significant amounts of data using mobile manipulation setups such as the ones you, you see here.

**[08:42](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=522s)** So the data now spans many, many more tasks, and importantly has massively grown in diversity, covering hundreds of different scenes and, and environments. And as you can imagine, this scale and diversity enables new leaps, as you can kind of see here by this policy that is r- already running autonomously, and I'll go into detail a little bit

**[08:59](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=539s)** how this works, but also brings lots of additional engineering challenges.

**[09:04](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=544s)** So now that we have kind of described how we get the data, then the question is what kind of capabilities can we elicit with this data in VLAs, right?

**[09:13](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=553s)** And to understand where we are today, I think it's kind of useful to draw an analogy between industry trends for VLMs and VLAs, which have been kind of ongoing in the last three years.

**[09:23](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=563s)** So first, for multimodal LLMs or VLMs, we have seen a constant stream of improvements over the last three years, kind of starting from initial conversational agents that you've all interacted with, all the way to the RL-trained multimodal reasoning models and coding assistants that we all have today, right?

**[09:40](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=580s)** And we all use. Um, for VLAs, they follow a similar but time-lagged trajectory, basically. So initial VLAs such as, uh, RT-2, for example, done by some of my colleagues that are now at PAI, emerged in twenty twenty-three after LLMs had already been enhanced with, with vision encoders.

**[09:58](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=598s)** And in fact, actually some of the earliest multimodal LLMs were trained for robotics purposes by some of my colleagues, Danny and others, that are now working with us at PAI.

**[10:09](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=609s)** These were kind of impressive as first proofs of concept and showed some generalization capabilities, so you could kind of like ask them to pick different objects in the same kind of scene that, that kind of is in the training data.

**[10:20](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=620s)** But they are generally held back by a lack of, of available robot data. But, you know, nonetheless, they sparked this big explosion of interest in the field, which is probably why you're here today.

**[10:30](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=630s)** Um, then in the mid-twenty, so mid-twenty twenty-four towards end twenty twenty-four, the first kind of really dexterous multi-robot VLAs, uh, appeared, right? And the industry at large has now produced several of those.

**[10:42](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=642s)** Uh, there are models, for example, such as Gemini for robotics or NVIDIA's GR00T models that I think you'll hear a little bit about later as well. And our entry in this category was Pi Zero, which we believe is kind of perhaps the most dexterous, uh, multi-robot model that you can, you can use, and in fact is open

**[11:00](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=660s)** source as well. So these models generally adjust architectures to produce actions via diffusion to enable kind of very fast generation at, uh, high frequencies you need for, for robot control.

**[11:12](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=672s)** So if that's where we were then, what's next? Where are we now, right? Um,

**[11:18](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=678s)** so for us, the next leap was to study just how exactly model capabilities change when we increase data collection diversity, and this led us to develop π0.5, which is basically a VLA with open world generalization.

**[11:32](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=692s)** And I wanna talk a little bit more about this. Um, so what does this look like? In general, we have expanded massively, as I kinda said, the data we take in during training.

**[11:40](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=700s)** It now consists on both static and mobile robot data on the right here, as well as an extended set of multimodal VLM data, such as data from the web, object detection data, and general language annotations for the robot data that we've collected.

**[11:54](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=714s)** So we have a huge annotation pipeline as well, and this is what's on the left here. We then feed this data into a specially designed VLM, which starts from a pretrained transformer model and is expanded with an action expert transformer to the right.

**[12:08](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=728s)** This VLM part, so the big backbone of it, is trained to give predictions for both general questions about the scene now, but also to subdivide high-level requests that a human might have, uh, for the model, such as, for example, clean my bedroom, right?

**[12:22](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=742s)** So it is trained to subdivide these tasks into, um, subtasks such as pick up a pillow in the case of cleaning the bedroom. And at the same time, the action expert transformer can attend to the internals of the large VLM and can run at much higher rate and produces the actual continuous output actions via diffusion flow matching

**[12:40](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=760s)** objective, basically. Cool. I hope this video plays.

**[12:47](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=767s)** Can we get it to play? Yes. So training this architecture on all our data then leads us to a VLA that can perform difficult long-horizon tasks of up to ten minutes in, in each episode.

**[13:00](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=780s)** And this is, I think, much, much longer than what we've seen before, right? And it can do this in entirely unseen homes, showcasing perhaps the first sign, like the first true sign that broad generalization can emerge from VLA training.

**[13:13](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=793s)** So in this video here, you see my, uh, colleague Chelsea prompting the model in, uh, in an, yeah, you know, uh, an entirely h- new home that is not in the training data to essentially do p-perform multiple cleaning tasks such as cleaning a surface here, uh, in a kitchen.

**[13:33](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=813s)** Cool. And to understand this a-ability to generalize a little bit further, we tested how it emerges by training π0.5 on a fixed number of data, but varying the number of, uh, homes from which data was introduced during training.

**[13:49](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=829s)** Basically, then, uh, testing it in a held-out location, right? And as you can see, with increasing amounts of locations added, so this is the yellow curve here, performance generally increases in the test scene, as you would expect, until it surprisingly perhaps matches and even slightly surpasses training with the held-out scene specifically, right?

**[14:07](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=847s)** So this was a very cool result for us because we saw that we could kind of expand with more and more training data collections in different homes the capabilities of the model in new environments, which I think is, is pretty cool.

**[14:23](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=863s)** And then here we see the same model performing a bedroom cleanup task in a new home. And in this specific case, Laura, a colleague of mine, uh, is prompting a model only to basically clean the bedroom, right?

**[14:35](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=875s)** And you see here the power of this, these capabilities of subdividing into several tasks such as, you know, throwing trash in the bin and then, uh, cleaning, uh, making a bed basically.

**[14:45](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=885s)** And the-- as you can see at the bottom with the timer, you know, this policy is autonomously collecting, uh, uh, controlling this robot for multiple minutes at a time, basically.

**[14:57](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=897s)** Cool. And with that, uh, I give it back to Quan to talk to you a little bit about partnerships.

**[15:03](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=903s)** Thank you, Tobi. So what you're seeing is a robot that we have never seen in person. Um, we mean the team at PAI, uh, will never have access to it.

**[15:16](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=916s)** Um, this robot is running very, very far away from where our office is. Um, it's performing a somewhat interesting task of making a cup of coffee end to end.

**[15:27](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=927s)** Um, and it works pretty well. We didn't need to kind of iterate many times to, to, to be able to produce this video. Now, why is this important? Um, when you think about robotic, you know, oftentimes you would think about hardware, you would think about kind of real deployment challenges.

**[15:45](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=945s)** Now, those are important, uh, but it's our belief that actually one of the main bottleneck is software and just model intelligence. And if you think about what, if successful, would scale with maximum velocity in the sense that, you know, suddenly next year you have thousand and millions of robot deploy, uh, it-it's really about demonstrating the hypothesis that

**[16:06](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=966s)** our model can run across many different hardware platform out there, um, without us having to invest significant time and effort into trying to work with that hardware platform. So I think the demonstration that we've never touched this robot before, we don't know how it works internally, and yet our model can control that robot to perform a fairly

**[16:26](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=986s)** interesting task, um, is a piece of evidence in that direction. Uh, we have many more evidence here. Um, and so that's why it's important. Um, we are also very open when we work with other company because we believe that, you know, the problem is far from being solved.

**[16:42](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=1002s)** So when we work with this company, for example, that you can ask how do we run inference, we literally sent them the model checkpoint for them to run like inference with.

**[16:51](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=1011s)** Um, and you know, we, we have very low level technical discussion with them. This is to say that, you know, if you think there is a company that we should be talking to, um, please let us know.

**[17:01](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=1021s)** You can let me and Tobi know in person, and also, you know, just shoot us an email. Um, yep.

**[17:09](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=1029s)** And if you ask, you know, what is our biggest bottleneck right now? Uh, because we're after this mission of building a model that can work on any robot to perform any task, um, it's a scientific problem, engineering problem, operation problem that are far from being solved.

**[17:26](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=1046s)** And so our biggest bottleneck really is we need the best people in the world in this area to help us accelerate progress. Um, and so for a research organization, you know, any role that you might think we might need, we're hiring for it.

**[17:38](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=1058s)** Even if there is a role that you think you're exceptional at that, you know, we don't have on our website, please feel free to also let us know that, you know, you should really be hiring for this role and happy to have a conversation with you about it.

**[17:49](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=1069s)** Um, again, you can talk to me and Tobi in person about, you know, what is our hiring needs right now, but you can also apply online and shoot us a DM on Twitter.

**[17:58](https://www.youtube.com/watch?v=cGLa8DsOYdk&t=1078s)** Uh, thank you for listening. [clapping] [upbeat music]
