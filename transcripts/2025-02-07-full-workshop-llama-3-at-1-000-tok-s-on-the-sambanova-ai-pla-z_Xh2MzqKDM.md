---
title: "[Full Workshop] Llama 3 at 1,000 tok/s on the SambaNova AI Platform"
video_id: "z_Xh2MzqKDM"
url: "https://www.youtube.com/watch?v=z_Xh2MzqKDM"
upload_date: "2025-02-07"
date_precision: "exact"
duration: "1:00:58"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 8960
---

# [Full Workshop] Llama 3 at 1,000 tok/s on the SambaNova AI Platform

[Watch on YouTube](https://www.youtube.com/watch?v=z_Xh2MzqKDM) · uploaded 2025-02-07 · 1:00:58 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/z_Xh2MzqKDM-llama-3-at-1000-tok-s-on))

## Transcript

**[00:00](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=0s)** [upbeat music] All right. Well[REDACTED:password] hi everyone. Thanks so much for joining us today.

**[00:17](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=17s)** Um[REDACTED:password] so today I get the great opportunity of introducing SambaNova and some of our capabilities around reaching over a thousand tokens per second using Llama 3. Today[REDACTED:password] I'm gonna spend a little bit of time getting you oriented around SambaNova[REDACTED:password] some of the capabilities that we provide as an AI platform[REDACTED:password] and also some of the underlying technologies that

**[00:40](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=40s)** are providing the means of achieving some of the accomplishments[REDACTED:password] like a thousand tokens per second. Before I start jumping into the content[REDACTED:password] I wanna take the opportunity to introduce some of my colleagues really quick.

**[00:52](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=52s)** So joining me today[REDACTED:password] I have Petro Milan[REDACTED:password] who is a principal AI engineer. He's gonna also be leading our workshop component and be here as we're getting hands-on with the technology.

**[01:03](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=63s)** I also have Varun Krishna[REDACTED:password] who is a senior pr- uh[REDACTED:password] senior principal AI solutions engineer[REDACTED:password] uh[REDACTED:password] joining me as well. And I'm Rachelle Mattern. I'm our director of solutions engineering.

**[01:15](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=75s)** I serve our global customer base at SambaNova.

**[01:19](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=79s)** So before jumping into our content[REDACTED:password] I just wanna cover what are we gonna be talking about today. So we're gonna start off with a little bit of housekeeping[REDACTED:password] uh[REDACTED:password] talk a little bit about the prerequisites.

**[01:28](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=88s)** We are gonna be getting hands-on today[REDACTED:password] and also introduce our Discord channel[REDACTED:password] which is where we're gonna be communicating with one another and also sharing some content and information that you're gonna need[REDACTED:password] such as files and[REDACTED:password] and other[REDACTED:password] uh[REDACTED:password] like API and s- uh[REDACTED:password] uh[REDACTED:password] keys and things like that.

**[01:43](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=103s)** Um[REDACTED:password] I'm gonna talk about SambaNova[REDACTED:password] just get you oriented around who are we and how are we achieving a thousand tokens per second. Um[REDACTED:password] then I'm gonna pass it off to Petro.

**[01:53](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=113s)** He's going to[REDACTED:password] uh[REDACTED:password] talk you through our workshop today[REDACTED:password] how we're gonna get hands-on[REDACTED:password] get you oriented around[REDACTED:password] uh[REDACTED:password] uh[REDACTED:password] how to get started[REDACTED:password] uh[REDACTED:password] and we're actually gonna go through a live build[REDACTED:password] and we'll support you along the way.

**[02:06](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=126s)** Uh[REDACTED:password] we'll also spend some time around questions[REDACTED:password] uh[REDACTED:password] just in case that[REDACTED:password] um[REDACTED:password] you have any questions about SambaNova[REDACTED:password] our technology[REDACTED:password] or anything that we're doing in the hands-on component.

**[02:15](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=135s)** So before we get started[REDACTED:password] I wanna talk a little bit about prerequisites. So first of all[REDACTED:password] we are gonna be using our laptops[REDACTED:password] so[REDACTED:password] uh[REDACTED:password] hopefully you have them today.

**[02:23](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=143s)** Uh[REDACTED:password] and we're also going to need internet access to get through our workshop. Uh[REDACTED:password] we're gonna be working in a Python environment[REDACTED:password] um[REDACTED:password] so hopefully we have Python set up and ready.

**[02:32](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=152s)** Um[REDACTED:password] and also we're gonna be needing to install some packages[REDACTED:password] uh[REDACTED:password] through pip. Um[REDACTED:password] we are gonna be working in Discord[REDACTED:password] so if you don't mind[REDACTED:password] uh[REDACTED:password] I'm gonna give everybody just a second to hopefully get on Discord and[REDACTED:password] um[REDACTED:password] and join our channel.

**[02:47](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=167s)** So I'll just give everyone a quick moment to[REDACTED:password] to get set up.

**[02:54](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=174s)** Once you're set up[REDACTED:password] just maybe give me a thumbs up so[REDACTED:password] so I know.

**[03:05](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=185s)** Question?

**[03:06](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=186s)** What is the Wi-Fi password?

**[03:09](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=189s)** The Wi-Fi password.

**[03:09](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=189s)** Uh[REDACTED:password] what[REDACTED:password] what is-

**[03:10](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=190s)** TimeToBuild[REDACTED:password] [REDACTED:password] T[REDACTED:password] uh- What is the- [REDACTED:password] T[REDACTED:password] [REDACTED:password] B. The general one[REDACTED:password] not the one that says speaker.

**[03:18](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=198s)** Okay.

**[03:19](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=199s)** AI-

**[03:19](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=199s)** AI engineer.

**[03:20](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=200s)** Okay. So just to repeat[REDACTED:password] uh[REDACTED:password] it's AI engineer. The password is [REDACTED:password].

**[03:28](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=208s)** No[REDACTED:password] no[REDACTED:password] [REDACTED:password] T[REDACTED:password] [REDACTED:password] T[REDACTED:password] [REDACTED:password] I.

**[03:30](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=210s)** Okay. All-- it[REDACTED:password] it's [laughs] all capitalized[REDACTED:password] each word. But concatenated.

**[03:34](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=214s)** But concatenated.

**[03:35](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=215s)** Okay. Good?

**[03:43](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=223s)** Um-

**[03:44](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=224s)** Were you able to join?

**[03:45](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=225s)** Yes.

**[03:46](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=226s)** Okay. Awesome. Cool. Just wanna make sure there's no problems. Awesome. We'll give everyone a couple minutes who just got Wi-Fi access.

**[04:15](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=255s)** All right. Um[REDACTED:password] in case you haven't got a chance to set up[REDACTED:password] maybe just take a picture of this really quick. We'll also go back to it[REDACTED:password] um[REDACTED:password] before we kick off the hands-on component.

**[04:24](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=264s)** Um[REDACTED:password] but want to spend a little bit of time just getting you oriented around us at SambaNova. So SambaNova[REDACTED:password] we are a full stack AI platform[REDACTED:password] and we've existed since twenty seventeen.

**[04:37](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=277s)** Uh[REDACTED:password] we were founded out of Stanford University[REDACTED:password] so two of our[REDACTED:password] uh[REDACTED:password] co-founders are actually Stanford professors[REDACTED:password] uh[REDACTED:password] Kunle and also Chris.

**[04:48](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=288s)** Um[REDACTED:password] both of them[REDACTED:password] and including Rodrigo[REDACTED:password] each bring a unique perspective to our founding team[REDACTED:password] uh[REDACTED:password] including previous[REDACTED:password] uh[REDACTED:password] startups that were[REDACTED:password] uh[REDACTED:password] acquired and had[REDACTED:password] uh[REDACTED:password] various exits.

**[05:00](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=300s)** Uh[REDACTED:password] also building other AI startups that are pretty well known in the industry[REDACTED:password] such as Snorkel[REDACTED:password] Together AI[REDACTED:password] um[REDACTED:password] and also a really[REDACTED:password] uh[REDACTED:password] depth of experience around building out hardware and chips.

**[05:11](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=311s)** Um[REDACTED:password] we are[REDACTED:password] uh[REDACTED:password] building the full stack from the ground up[REDACTED:password] so that means we build our own chip[REDACTED:password] um[REDACTED:password] I'll go into that a little bit layer- later[REDACTED:password] but also all the way through the system level and the software layer.

**[05:23](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=323s)** Um[REDACTED:password] we're on our fourth generation st- uh[REDACTED:password] chip[REDACTED:password] um[REDACTED:password] and we have built a entire stack that allows you to both fine-tune models[REDACTED:password] pre-train models[REDACTED:password] and also deploy those models with really high performant inference.

**[05:38](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=338s)** Um[REDACTED:password] we have achieved over a billion dollars in funding from various well-known names like BlackRock or Google Ventures[REDACTED:password] Intel[REDACTED:password] GIC[REDACTED:password] um[REDACTED:password] and so we are really well established to solve the challenge around b- building and deploying AI hardware.

**[05:57](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=357s)** So what exactly are we targeting[REDACTED:password] and what exactly are we trying to solve for? Our customer base comes from a wide variety of enterprises and also to government organizations.

**[06:08](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=368s)** So we're really aiming to deliver capabilities that can help service the enterprise-grade AI capabilities that companies and governments require to deliver[REDACTED:password] um[REDACTED:password] unique and differentiated capabilities and also things like sovereign AI.

**[06:23](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=383s)** Um[REDACTED:password] our ca-- our underlying platform is delivering the means to actually achieve the scale of a trillion parameters[REDACTED:password] uh[REDACTED:password] plus. Um[REDACTED:password] and we're doing that through delivering full stack capabilities.

**[06:37](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=397s)** When I say full stack[REDACTED:password] um[REDACTED:password] m-many folks have probably utilized many of these technologies on[REDACTED:password] uh[REDACTED:password] this slide. We're not necessarily trying to compete with every single layer[REDACTED:password] uh[REDACTED:password] involved here.

**[06:47](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=407s)** But what we are trying to do is ease the process of getting started and ease the journey along the way. And so instead of having to make a decision at every single one of these layers[REDACTED:password] we are actually integrating things into a very seamless experience[REDACTED:password] from deciding on what chip is going to work with[REDACTED:password] uh[REDACTED:password] what compute[REDACTED:password]

**[07:07](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=427s)** what compute and chip is going to work with what operation systems[REDACTED:password] what operation system works with what models. You don't have to actually make each of these decisions and know that they have to integrate with one another.

**[07:19](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=439s)** We actually create this very seamless experience along the way[REDACTED:password] um[REDACTED:password] where everything kinda orchestrates and works very nicely.

**[07:28](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=448s)** And what we're doing at the end of this is actually delivering the capability to not only fine-tune[REDACTED:password] but deliver really[REDACTED:password] really fast inference capabilities. So we're gonna demo a little bit of this later[REDACTED:password] but[REDACTED:password] uh[REDACTED:password] recently we released a[REDACTED:password] a[REDACTED:password] a demo[REDACTED:password] um[REDACTED:password] that you can actually go try live[REDACTED:password] and we'll do so later[REDACTED:password] called Samba-1 Turbo.

**[07:47](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=467s)** This is[REDACTED:password] uh[REDACTED:password] exceeding world records around[REDACTED:password] uh[REDACTED:password] speed of inference[REDACTED:password] especially when it comes to Llama 3. Um[REDACTED:password] and you can see that through some of the metrics that were re-recently published[REDACTED:password] um[REDACTED:password] through[REDACTED:password] uh[REDACTED:password] Artificial Analysis.

**[08:01](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=481s)** Artificial Analysis did a[REDACTED:password] um[REDACTED:password] a benchmarking exercise to understand the different capabilities[REDACTED:password] uh[REDACTED:password] the speed at which they are able to deliver inference throughput[REDACTED:password] um[REDACTED:password] for a thousand tokens per second across various hardware providers.

**[08:17](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=497s)** And what you can see is that we are far exceeding[REDACTED:password] as a platform[REDACTED:password] um[REDACTED:password] the th-the throughput capabilities compared to some of the oth-other providers out there. And so I wanna kinda talk a little bit about how are we enabling such speed.

**[08:33](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=513s)** Um[REDACTED:password] so when it comes to the underlying technology[REDACTED:password] many of us have experienced some of these trends in the industry. Many of us got started with what you see on the right-hand side of the slide[REDACTED:password] which is the large monolithic model.

**[08:46](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=526s)** This is the likes of[REDACTED:password] like[REDACTED:password] an OpenAI[REDACTED:password] for example[REDACTED:password] or a Gemini or a Claude. And many of us started our LLM journey or our generative AI journey using some of these technologies.

**[08:57](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=537s)** But along the way[REDACTED:password] many[REDACTED:password] uh[REDACTED:password] many other capabilities in the open source community started to pop up[REDACTED:password] specifically these smaller models. And these smaller models allowed us to do things like fine-tuning and actually adapting some of these models to our enterprise data and our enterprise requirements.

**[09:13](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=553s)** And so that really started to take off in the industry[REDACTED:password] and each of these started to see different pros and cons associated with them. When it came to large monolithic models[REDACTED:password] when we actually started to put these into practice when it came to enterprise applications[REDACTED:password] one of the reasons many of us leaned into this is because of

**[09:30](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=570s)** the broad capabilities that the likes of OpenAI brought[REDACTED:password] right? And also the ease of integration in terms of OpenAI into the actual platform itself. It's super easy to manage[REDACTED:password] and it also was trained on the internet's data[REDACTED:password] and so it can handle a lot of different things.

**[09:46](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=586s)** But when it came to actual enterprise applications[REDACTED:password] enterprises have unique capabilities required to deliver on some of the use cases and challenges they're trying to solve for. For example[REDACTED:password] enterprises have unique data that they[REDACTED:password] they[REDACTED:password] you know[REDACTED:password] als-oftentimes segregate from the internet[REDACTED:password] or most of the time segregate from the internet[REDACTED:password] um[REDACTED:password] that's proprietary to them.

**[10:09](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=609s)** And oftentimes they have spent the last ten years trying to actually aggregate that data into the likes of data lakes and other[REDACTED:password] um[REDACTED:password] uh[REDACTED:password] kind of centralized capabilities. And so now how do you actually transform that into AI capabilities that you can leverage?

**[10:24](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=624s)** That was very difficult when it came to large monolithic models. The other challenges that we saw is that many started to become very concerned about security when it came to OpenAI.

**[10:33](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=633s)** They wanted to preserve[REDACTED:password] uh[REDACTED:password] data privacy. They wanted to also own and use the model as a differentiation for themselves. Um[REDACTED:password] and then also as you start to see more and more adoption[REDACTED:password] that cost just started to skyrocket.

**[10:47](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=647s)** Um[REDACTED:password] OpenAI and[REDACTED:password] and a lot of these closed source models charge on a per token rate. And so as you start to utilize more and more LLMs[REDACTED:password] uh[REDACTED:password] and utilize LLMs[REDACTED:password] uh[REDACTED:password] more heavily[REDACTED:password] the cost just starts to go up and up and up and up[REDACTED:password] and it's really[REDACTED:password] really hard to control.

**[11:03](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=663s)** On the other hand[REDACTED:password] when it came to adopting the smaller expert models or the smaller[REDACTED:password] uh[REDACTED:password] open source models like the likes of Llama 3-8B that we'll talk about later[REDACTED:password] um[REDACTED:password] we were able to address some of the enterprise accuracy concerns by actually pre-training[REDACTED:password] fine-tuning these models to adapt them to the enterprise requirements.

**[11:23](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=683s)** Um[REDACTED:password] while we were doing this at a smaller scale to address[REDACTED:password] like[REDACTED:password] different capabilities and tasks that we needed to solve for in the enterprise[REDACTED:password] they weren't trying to solve[REDACTED:password] like[REDACTED:password] a broad set of tasks and also adopt a broad set of general knowledge.

**[11:38](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=698s)** Um[REDACTED:password] thus manageability became a little bit challenging because now we have all of these kinda like micro models that we have to orchestrate and have them work together. Um[REDACTED:password] but we were able to solve for some things like security and model ownership.

**[11:51](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=711s)** Uh[REDACTED:password] data privacy and data ownership. Um[REDACTED:password] but again[REDACTED:password] because we had so many of these and we had to fine-tune each one of these[REDACTED:password] the cost also became very challenging.

**[12:00](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=720s)** So what were-- what are we trying to solve for[REDACTED:password] uh[REDACTED:password] through our capability of Samba-1? We're trying to bring the best of both of these[REDACTED:password] uh[REDACTED:password] paradigms together[REDACTED:password]

**[12:12](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=732s)** um[REDACTED:password] to deliver the[REDACTED:password] the capabilities of each[REDACTED:password] um[REDACTED:password] in a very simplistic way. And the way we actually deliver this is through four core capabilities. First of all[REDACTED:password] we take all of those expert models behind the scenes.

**[12:27](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=747s)** So let's just say we fine-tuned a model for our legal purposes. We fine-tuned a model for our HR purposes. We fine-tuned a model for coding capabilities. Each of those have different groups and tasks and use cases that are going to consume those.

**[12:44](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=764s)** But we want to really ease the experience of having to integrate those into the application. So we put all of those behind a secure single endpoint. And so you only have to interface with one endpoint to gain access to all these various models.

**[12:59](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=779s)** Now we need to determine how are we gonna actually use those or consume those various models behind the scenes. So now we need[REDACTED:password] uh[REDACTED:password] capabilities around orchestration. So one of the other capabilities we're delivering as a part of this is around[REDACTED:password] um[REDACTED:password] routing.

**[13:13](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=793s)** So we're delivering the ability to determine based off of an incoming prompt[REDACTED:password] what is the best-suited expert behind the scenes to solve that prompt? And we're doing so through a router.

**[13:25](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=805s)** We're also bringing the means of dynamically fine-tuning. Every expert is going to have a different cadence in which fine-tuning is going to make sense. Um[REDACTED:password] so maybe your finance model gets adjusted at annually when your policies are updated.

**[13:40](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=820s)** But maybe your coding model[REDACTED:password] because you're pushing code so regularly[REDACTED:password] needs to get updated on a quarterly basis. And so you wanna actually be able to schedule your fine-tuning jobs and adjust and swap these models at the rate at which it makes sense to actually retrain these models.

**[13:57](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=837s)** And lastly[REDACTED:password] you have a bunch of models under the scenes. Not every application or group is going to or should be able to access each of those models. So now you need to figure out a way to[REDACTED:password] uh[REDACTED:password] manage the access controls for these.

**[14:10](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=850s)** So what we're also deliver-delivering as a part of this capability is model-level RBAC. So you can actually determine this application or this person or this group of people should be able to access this set of models.

**[14:23](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=863s)** And it allows you a ton of efficiency from a computation and management operations standpoint with the security and fine-grained control that you need to actually manage acc-access to these different models and data under-underlying these models.

**[14:38](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=878s)** So within Samba-1[REDACTED:password] we have two ways of delivering this. We have something called a flexible CoE that allows you to kind of determine exactly what models lie under the hood[REDACTED:password] and we also have a pre-composed version of Samba-1 composition of experts.

**[14:53](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=893s)** So our pre-trained[REDACTED:password] um[REDACTED:password] or our pre-configured[REDACTED:password] I should say[REDACTED:password] or pre-composed version of this model has ninety-two underlying experts. And when I say experts[REDACTED:password] I'm really referring to a[REDACTED:password] a[REDACTED:password] a specific model[REDACTED:password] um[REDACTED:password] that can bring different capabilities[REDACTED:password] uh[REDACTED:password] associated with it.

**[15:10](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=910s)** And within those ninety-two experts[REDACTED:password] we have a broad range of languages that are covered within those models[REDACTED:password] a broad range of domains[REDACTED:password] and a diverse set of tasks that are very[REDACTED:password] very relevant to the enterprise.

**[15:24](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=924s)** All of these models are supported by seven different foundation model architectures[REDACTED:password] including Llama Two[REDACTED:password] Llama Three[REDACTED:password] Mistral Falcon[REDACTED:password] Bloom[REDACTED:password] and even some multimodal capabilities such as[REDACTED:password] like[REDACTED:password] Lava[REDACTED:password] Clip[REDACTED:password] Deep Lot[REDACTED:password] um[REDACTED:password] that is kind of starting to support some of the multimodal trends that are coming.

**[15:42](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=942s)** And of all these ninety-two models[REDACTED:password] we are actually delivering and partnering with organizations to[REDACTED:password] um[REDACTED:password] create and contribute back to the open source community. So out of the ninety-two experts[REDACTED:password] twelve of them are actually ones that we've helped[REDACTED:password] uh[REDACTED:password] e-either develop ourselves or co-develop with organizations out there[REDACTED:password] including some of the language capabilities that we've delivered[REDACTED:password] such

**[16:05](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=965s)** as models that can support things like Thai or Japanese[REDACTED:password] Hungarian. Um[REDACTED:password] and through that[REDACTED:password] we've developed a lot of experience on how to actually adapt models to different languages.

**[16:16](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=976s)** Um[REDACTED:password] we've also[REDACTED:password] uh[REDACTED:password] created a model for text to SQL capabilities and delivered[REDACTED:password] uh[REDACTED:password] really[REDACTED:password] really good results through that model for text to SQL. And lastly[REDACTED:password] we have contributed back to Bloom Chat.

**[16:30](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=990s)** Uh[REDACTED:password] it's the second-largest open source model[REDACTED:password] um[REDACTED:password] and[REDACTED:password] uh[REDACTED:password] it's also bringing a lot of the multilingual capabilities.

**[16:38](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=998s)** So organizations essentially[REDACTED:password] as they're constructing these different composition of experts[REDACTED:password] can add as many expert models as they need. As I mentioned before[REDACTED:password] while we have that pre-configured composition[REDACTED:password] this is really intended for you to be able to construct exactly what you need in terms of models under the hood.

**[16:56](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1016s)** So you can add as many as you need.

**[17:00](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1020s)** So our end goal with this is to really be able to bring the capabilities that enterprises need to[REDACTED:password] um[REDACTED:password] handle the diverse set of use cases and capabilities they need to solve their problems.

**[17:11](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1031s)** And so one of the things that we've created along the way to measure ourselves against this is an enterprise-grade AI benchmarking set. And this is really tailored to understand our capabilities against the best-in-industry models across various[REDACTED:password] uh[REDACTED:password] enterprise-specific tasks and domains that are needed.

**[17:30](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1050s)** Things like information extraction[REDACTED:password] that's where many[REDACTED:password] many enterprises are starting[REDACTED:password] um[REDACTED:password] but also a broad set of capabilities like text to SQL[REDACTED:password] coding[REDACTED:password] function calling. Um[REDACTED:password] and we're measuring ourselves against GPT-3.5 Turbo and GPT-4.

**[17:45](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1065s)** Um[REDACTED:password] and what we can see is along the way[REDACTED:password] um[REDACTED:password] we're meeting or exceeding[REDACTED:password] um[REDACTED:password] the capabilities that[REDACTED:password] that OpenAI is bringing.

**[17:55](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1075s)** Um[REDACTED:password] but alongside the capabilities[REDACTED:password] you also need to orchestrate these models. I talked a little bit about this before[REDACTED:password] but one of the deliverables as far as Samba-1[REDACTED:password] uh[REDACTED:password] from a product standpoint is we're bringing routing capabilities so that you can actually[REDACTED:password] uh[REDACTED:password] take a prompt[REDACTED:password] determine what is the bex- best-suited expert[REDACTED:password] and then route to that.

**[18:13](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1093s)** Um[REDACTED:password] there's also scenarios where you may need to do something outside of routing. You may actually just wanna directly call a specific model or[REDACTED:password] in the case that is popping up really[REDACTED:password] really regularly now with agentic AI[REDACTED:password] you may need to do model chaining.

**[18:28](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1108s)** So that's another capability that we're bringing as a part of the product suite for Samba-1.

**[18:37](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1117s)** And so how are[REDACTED:password] how are we actually uniquely set up to deliver the composition of experts capability[REDACTED:password] um[REDACTED:password] and also the really fast inference speed that we're gonna see[REDACTED:password] uh[REDACTED:password] briefly?

**[18:48](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1128s)** So I mentioned earlier[REDACTED:password] but we are a full stack[REDACTED:password] uh[REDACTED:password] AI platform[REDACTED:password] but we also build our own chip. Our chip[REDACTED:password] we call that an RDU or a Reconfigurable Data Flow Unit.

**[18:59](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1139s)** So instead of a GPU[REDACTED:password] we refer to our chip as an RDU. And our current version of that chip is called SN40L. And what is unique about SN40L is actually the memory structure of this chip.

**[19:12](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1152s)** So our chip supports a[REDACTED:password] a three-tiered[REDACTED:password] uh[REDACTED:password] memory architecture. So we have our on-chip memory[REDACTED:password] and then we have our high-bandwidth memory[REDACTED:password] and then we have a huge[REDACTED:password] uh[REDACTED:password] memory capacity in DDR.

**[19:26](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1166s)** And this really allows us to store a ton of models[REDACTED:password] um[REDACTED:password] and have those models be swapped in and out of various tiers within the memory[REDACTED:password] um[REDACTED:password] to achieve really strong performance and also really[REDACTED:password] really efficient compute utilization.

**[19:45](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1185s)** So what does this look like? Um[REDACTED:password] as I mentioned before[REDACTED:password] we can store up to five trillion parameters on DDR. So that's like if we were to store like three to four OpenAI's on a single chip.

**[19:59](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1199s)** And then as we need to actually execute those models[REDACTED:password] they can move up the memory stack. Um[REDACTED:password] and this allows us to[REDACTED:password] one[REDACTED:password] take into consideration what models need to be used at what time[REDACTED:password] and then two[REDACTED:password] do so in a really performant way because the[REDACTED:password] the network connectivity between these three layers is really tight.

**[20:23](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1223s)** So just to kinda go into some of the specs[REDACTED:password] um[REDACTED:password] our on[REDACTED:password] on-chip SRAM[REDACTED:password] uh[REDACTED:password] has four gigs. Uh[REDACTED:password] our high-bandwidth memory has five hundred and twelve gigs[REDACTED:password] and our DDR has up to six terabytes.

**[20:35](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1235s)** So[REDACTED:password] um[REDACTED:password] lots of memory to work with. And when we think about how does this compare to what you experience in the GPU world[REDACTED:password] when you think about the number-- If you wanna host a really large amount of models[REDACTED:password] when you have to do so on a GPU[REDACTED:password] you're basically needing to work with the memory that[REDACTED:password] that

**[20:55](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1255s)** is[REDACTED:password] uh[REDACTED:password] that the GPU has on-chip. But with us[REDACTED:password] because we have the DDR component[REDACTED:password] we're able to store a huge amount of models in a single system and keep it coupled with the other memory[REDACTED:password] uh[REDACTED:password] tiers.

**[21:08](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1268s)** And so with GPUs[REDACTED:password] you're often-- If you wanted to host five hundred different models[REDACTED:password] you're gonna have to actually[REDACTED:password] uh[REDACTED:password] align those models to various systems[REDACTED:password] and you're gonna have to basically call the various system to actually access each of those models.

**[21:21](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1281s)** With us[REDACTED:password] it's gonna be one underlying system[REDACTED:password] um[REDACTED:password] because we're able to store[REDACTED:password] again[REDACTED:password] up to five trillion parameters.

**[21:32](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1292s)** So[REDACTED:password] um[REDACTED:password] I'm gonna hand it over to Petro. Uh[REDACTED:password] what we're gonna do next is actually[REDACTED:password] uh[REDACTED:password] get the chance to get hands-on.

**[21:38](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1298s)** Um[REDACTED:password] and yeah[REDACTED:password] thanks[REDACTED:password] uh[REDACTED:password] Rachelle for the presentation. Um[REDACTED:password] so what we will be doing next is a[REDACTED:password] uh[REDACTED:password] demo of our Llama 3 and Samba-1[REDACTED:password] um[REDACTED:password] Turbo. And after this[REDACTED:password] um[REDACTED:password] we move to the[REDACTED:password] uh[REDACTED:password] hands-on portion of the workshop.

**[21:54](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1314s)** Um[REDACTED:password] so if you wanna try out our Llama 3 endpoint[REDACTED:password] um[REDACTED:password] so you can go to our website[REDACTED:password] uh[REDACTED:password] sambanova.umapi.

**[22:05](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1325s)** And then[REDACTED:password] uh[REDACTED:password] click on[REDACTED:password] uh[REDACTED:password] Samba-1 Turbo. So this is where you can access[REDACTED:password] um[REDACTED:password] our[REDACTED:password] um[REDACTED:password] chat infra. And here you have[REDACTED:password] um[REDACTED:password] options to select[REDACTED:password] um[REDACTED:password] various models[REDACTED:password] you know[REDACTED:password] Llama 3[REDACTED:password] um[REDACTED:password] 8B[REDACTED:password] 70B[REDACTED:password] our CoE[REDACTED:password] Mistral[REDACTED:password] and even some of our[REDACTED:password] um[REDACTED:password] in-house[REDACTED:password] um[REDACTED:password] models[REDACTED:password] uh[REDACTED:password] we trained ourselves like[REDACTED:password] you

**[22:30](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1350s)** know[REDACTED:password] [REDACTED:username] or others. Um[REDACTED:password] so yeah[REDACTED:password] we'll do a demo of Llama 3[REDACTED:password] um[REDACTED:password] 8B[REDACTED:password] and I'll ask it[REDACTED:password] uh[REDACTED:password] the following question. Um[REDACTED:password] so[REDACTED:password] you know[REDACTED:password] create a three-day-a-week workout schedule for intermediate fitness level.

**[22:46](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1366s)** Um[REDACTED:password] let[REDACTED:password] let me actually[REDACTED:password] uh[REDACTED:password] redo it again. You can see[REDACTED:password] you know[REDACTED:password] it gets[REDACTED:password] um[REDACTED:password] instant[REDACTED:password] uh[REDACTED:password] response. And then for the[REDACTED:password] uh[REDACTED:password] performance metrics[REDACTED:password] so you can see the[REDACTED:password] um[REDACTED:password] insights here.

**[22:59](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1379s)** Um[REDACTED:password] so few things[REDACTED:password] uh[REDACTED:password] to note. Um[REDACTED:password] so of course[REDACTED:password] we have a pretty high[REDACTED:password] uh[REDACTED:password] throughput[REDACTED:password] which is[REDACTED:password] uh[REDACTED:password] a thousand tokens[REDACTED:password] um[REDACTED:password] per second. But that's not only[REDACTED:password] um[REDACTED:password] the end of the story.

**[23:11](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1391s)** You know[REDACTED:password] we also have a pretty small[REDACTED:password] uh[REDACTED:password] time to first token[REDACTED:password] which is basically the[REDACTED:password] um[REDACTED:password] input inference time of point zero nine seconds. And we also have a pretty small[REDACTED:password] um[REDACTED:password] end-to-end[REDACTED:password] uh[REDACTED:password] total inference time of point six five seconds[REDACTED:password] right?

**[23:27](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1407s)** So with our full stack[REDACTED:password] um[REDACTED:password] platform[REDACTED:password] we can achieve high throughput and very small[REDACTED:password] um[REDACTED:password] inference time. And if-- Just want to do a comparison[REDACTED:password] let's say with[REDACTED:password] um[REDACTED:password] ChatGPT[REDACTED:password] uh[REDACTED:password] for instance.

**[23:41](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1421s)** Um[REDACTED:password] if you ask[REDACTED:password] uh[REDACTED:password] the same question[REDACTED:password] just copy it.

**[23:47](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1427s)** Um[REDACTED:password] yeah[REDACTED:password] you can clearly see the[REDACTED:password] uh[REDACTED:password] difference in speed

**[23:57](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1437s)** And the[REDACTED:password] uh[REDACTED:password] other[REDACTED:password] uh[REDACTED:password] cool thing which[REDACTED:password] uh[REDACTED:password] we built[REDACTED:password] so we have this[REDACTED:password] uh[REDACTED:password] real-time[REDACTED:password] uh[REDACTED:password] option where as you write your prompt[REDACTED:password] you can instantly see the model's response.

**[24:12](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1452s)** And as you change the prompt[REDACTED:password] you can also see the change in the response. Yeah. So let's say[REDACTED:password] I don't know[REDACTED:password] "Hi[REDACTED:password] I

**[24:22](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1462s)** want to write an email about blah[REDACTED:password] blah[REDACTED:password] blah[REDACTED:password]" right? So[REDACTED:password] but the point here is that[REDACTED:password] you know[REDACTED:password] with this[REDACTED:password] um[REDACTED:password] real-time option[REDACTED:password] you know[REDACTED:password] you can do[REDACTED:password] um[REDACTED:password] real-time chatting[REDACTED:password] and this can be helpful[REDACTED:password] for instance[REDACTED:password] if you're drafting emails or even if you want to do some[REDACTED:password] like[REDACTED:password] real-time[REDACTED:password] um[REDACTED:password] prompt engineering[REDACTED:password] let's say.

**[24:45](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1485s)** So yeah[REDACTED:password] that's it for the[REDACTED:password] uh[REDACTED:password] Samba-1[REDACTED:password] uh[REDACTED:password] Turbo. I can give maybe a few minutes for folks to try it out before we move on to the[REDACTED:password] um[REDACTED:password] hands-on.

**[24:54](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1494s)** Um[REDACTED:password] so again[REDACTED:password] you go to[REDACTED:password] uh[REDACTED:password] our website[REDACTED:password] sambanova.ai[REDACTED:password] and then you click on Samba-1 Turbo. Um[REDACTED:password] so you can do it from your laptop or from your cell phone.

**[25:08](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1508s)** Yes.

**[25:08](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1508s)** Yes[REDACTED:password] another question. Can we tweak the generation parameters like top-

**[25:11](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1511s)** Yes[REDACTED:password] yes[REDACTED:password] yes[REDACTED:password] yeah. Uh... Let me see how to do it on this[REDACTED:password] uh[REDACTED:password] UI.

**[25:27](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1527s)** Okay. I think[REDACTED:password] uh[REDACTED:password] from this UI it seems it is fixed but[REDACTED:password] um[REDACTED:password] in the hands-on once[REDACTED:password] uh[REDACTED:password] you will be calling our endpoint[REDACTED:password] um[REDACTED:password] from the API key[REDACTED:password] uh[REDACTED:password] we will be changing some of the[REDACTED:password] um[REDACTED:password] configs as well[REDACTED:password] so.

**[25:41](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1541s)** Yeah. Any other[REDACTED:password] uh[REDACTED:password] question?

**[26:10](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1570s)** Yeah. Were you able to[REDACTED:password] uh[REDACTED:password] try it out? Uh[REDACTED:password] okay. Great.

**[26:14](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1574s)** Okay. So I think[REDACTED:password] um[REDACTED:password] yeah[REDACTED:password] we can move on to the[REDACTED:password] um[REDACTED:password] hands-on[REDACTED:password] uh[REDACTED:password] portion. Um[REDACTED:password] so what I'll do first is just[REDACTED:password] um[REDACTED:password] introduce what[REDACTED:password] uh[REDACTED:password] um[REDACTED:password] I'll be talking about in this part[REDACTED:password] and then[REDACTED:password] uh[REDACTED:password] we'll dive in[REDACTED:password] um[REDACTED:password] to the[REDACTED:password] uh[REDACTED:password] hands-on.

**[26:31](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1591s)** So yeah[REDACTED:password] we prepared two[REDACTED:password] uh[REDACTED:password] exercises[REDACTED:password] um[REDACTED:password] for you today. So the first one is a basic[REDACTED:password] um[REDACTED:password] example to get you started. Um[REDACTED:password] so here[REDACTED:password] um[REDACTED:password] I'll be showing how you can load[REDACTED:password] um[REDACTED:password] environment variables[REDACTED:password] set up the[REDACTED:password] uh[REDACTED:password] SambaNova API key[REDACTED:password] um[REDACTED:password] initialize the LLM[REDACTED:password] and do a simple[REDACTED:password] um[REDACTED:password] uh[REDACTED:password] inference call in Python.

**[26:55](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1615s)** And the[REDACTED:password] uh[REDACTED:password] second[REDACTED:password] um[REDACTED:password] example is a more practical one. So we will be[REDACTED:password] uh[REDACTED:password] building and deploying a[REDACTED:password] uh[REDACTED:password] Q&A system[REDACTED:password] um[REDACTED:password] with RAG for[REDACTED:password] um[REDACTED:password] enterprise search[REDACTED:password] uh[REDACTED:password] using our platform.

**[27:09](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1629s)** And we will also be using[REDACTED:password] um[REDACTED:password] other libraries and packages like[REDACTED:password] you know[REDACTED:password] LangChain[REDACTED:password] um[REDACTED:password] various data loaders[REDACTED:password] uh[REDACTED:password] E5 large V2 embedding[REDACTED:password] um[REDACTED:password] ChromaDB vector store[REDACTED:password] and of course the Llama 3[REDACTED:password] um[REDACTED:password] endpoint[REDACTED:password] which runs at the speed of one thousand tokens per second.

**[27:30](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1650s)** So yeah[REDACTED:password] let's start with the basic[REDACTED:password] um[REDACTED:password] example. And[REDACTED:password] um[REDACTED:password] if you wanna f-follow along[REDACTED:password] so you can[REDACTED:password] uh[REDACTED:password] yeah[REDACTED:password] go to Google[REDACTED:password] write AI Starter Kit[REDACTED:password] uh[REDACTED:password] SambaNova[REDACTED:password] and then[REDACTED:password] uh[REDACTED:password] click on this link[REDACTED:password] or you can just[REDACTED:password] um[REDACTED:password] write this[REDACTED:password] uh[REDACTED:password] URL.

**[27:52](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1672s)** So this is our[REDACTED:password] uh[REDACTED:password] Starter Kit[REDACTED:password] uh[REDACTED:password] repo. Um[REDACTED:password] we have a collection of open source[REDACTED:password] um[REDACTED:password] examples on[REDACTED:password] um[REDACTED:password] GenAI apps. And[REDACTED:password] um[REDACTED:password] yeah[REDACTED:password] once you get there[REDACTED:password] yeah[REDACTED:password] you can go to[REDACTED:password] uh[REDACTED:password] Workshops[REDACTED:password]

**[28:10](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1690s)** AI Engineer 2024[REDACTED:password] um[REDACTED:password] Basic Examples. So I'll go over the README and then do a live demo[REDACTED:password] um[REDACTED:password] of the work of this[REDACTED:password] um[REDACTED:password] exercise[REDACTED:password] and then I'll give you[REDACTED:password] uh[REDACTED:password] some time to[REDACTED:password] uh[REDACTED:password] try it out.

**[28:25](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1705s)** So[REDACTED:password] um[REDACTED:password] yeah[REDACTED:password] first[REDACTED:password] um[REDACTED:password] you'll need to clone[REDACTED:password] uh[REDACTED:password] this[REDACTED:password] uh[REDACTED:password] repo here. And then[REDACTED:password] uh[REDACTED:password] you'll need to[REDACTED:password] uh[REDACTED:password] create a[REDACTED:password] um[REDACTED:password] .env file[REDACTED:password] um[REDACTED:password] in the repo root[REDACTED:password] uh[REDACTED:password] directory.

**[28:40](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1720s)** So this is where[REDACTED:password] um[REDACTED:password] we will be[REDACTED:password] uh[REDACTED:password] specifying the[REDACTED:password] uh[REDACTED:password] SambaStudio[REDACTED:password] um[REDACTED:password] API key. Um[REDACTED:password] yeah[REDACTED:password] so let me show you how this is done. Uh[REDACTED:password] it's gonna be...

**[28:54](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1734s)** Yeah[REDACTED:password] I guess with the two mic[REDACTED:password] uh[REDACTED:password] I have to find a way. [clears throat]

**[29:08](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1748s)** Yeah. Yeah[REDACTED:password] so I've already cloned[REDACTED:password] um[REDACTED:password] the repo. Yeah[REDACTED:password] the repo. And then[REDACTED:password] uh[REDACTED:password]

**[29:20](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1760s)** at this level[REDACTED:password] this is where you will need to create the[REDACTED:password] uh[REDACTED:password] .env file. So vi what... In your case[REDACTED:password] yeah[REDACTED:password] you'll have to do touch .env. And then[REDACTED:password]

**[29:35](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1775s)** yeah[REDACTED:password] you can add[REDACTED:password] uh[REDACTED:password] the[REDACTED:password] these information here. So for the first[REDACTED:password] um[REDACTED:password] hands-on[REDACTED:password] that's the[REDACTED:password] uh[REDACTED:password] um[REDACTED:password] only thing that you'll need. Um[REDACTED:password] and you can access or copy those from our[REDACTED:password] um[REDACTED:password] Discord[REDACTED:password] uh[REDACTED:password] channel.

**[29:52](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1792s)** So... Yeah[REDACTED:password] if you go to Discord Events.

**[30:09](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1809s)** Um[REDACTED:password] yeah[REDACTED:password] so you can copy either[REDACTED:password] um[REDACTED:password] of these keys. So we have two dedicated[REDACTED:password] you know[REDACTED:password] endpoints[REDACTED:password] um[REDACTED:password] for this workshop.

**[30:18](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1818s)** All right. And[REDACTED:password] uh[REDACTED:password] once we finish setting up the .env[REDACTED:password] uh[REDACTED:password] the third step is basically[REDACTED:password] you know[REDACTED:password] installing the[REDACTED:password] um[REDACTED:password] packages. So for this one[REDACTED:password] you can either do it with[REDACTED:password] you know[REDACTED:password] Conda or a Python environment.

**[30:33](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1833s)** Um[REDACTED:password] so first[REDACTED:password] yeah[REDACTED:password] we will go to the basic examples[REDACTED:password] um[REDACTED:password] repo. So just CD and then the repo path. Then you can create[REDACTED:password] um[REDACTED:password] a Conda[REDACTED:password] uh[REDACTED:password] environment.

**[30:46](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1846s)** So I would recommend using[REDACTED:password] uh[REDACTED:password] Python[REDACTED:password] um[REDACTED:password] three point ten. And then you activate your[REDACTED:password] uh[REDACTED:password] Conda environment. Um[REDACTED:password] and here we name it basic_x. And then[REDACTED:password] yeah[REDACTED:password] you just[REDACTED:password] um[REDACTED:password] install the requirements with the[REDACTED:password] uh[REDACTED:password] pip install -r[REDACTED:password] um[REDACTED:password] requirements.

**[31:04](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1864s)** And then you can use this[REDACTED:password] um[REDACTED:password] line to just[REDACTED:password] um[REDACTED:password] link the kernel to your[REDACTED:password] um[REDACTED:password] notebook. Okay?

**[31:13](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1873s)** So if I go to my terminal. Yeah. So we'll go to[REDACTED:password] uh[REDACTED:password] workshop[REDACTED:password]

**[31:27](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1887s)** AI engineer[REDACTED:password] basic examples. Okay[REDACTED:password] so this is where you can create the Conda. So I've already done it[REDACTED:password] um[REDACTED:password] beforehand[REDACTED:password] so I'm just going to activate the[REDACTED:password] uh[REDACTED:password] environment.

**[31:40](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1900s)** So... Yeah.

**[31:57](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1917s)** And this is the[REDACTED:password] uh[REDACTED:password] requirements file. So we only have[REDACTED:password] like[REDACTED:password] a few packages that is needed.

**[32:06](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1926s)** Yeah. And that's it[REDACTED:password] uh[REDACTED:password] for the installation. Um[REDACTED:password] so once this is done[REDACTED:password] yeah[REDACTED:password] you should be able to open[REDACTED:password] uh[REDACTED:password] the notebook. And again[REDACTED:password] you can do it[REDACTED:password] you know[REDACTED:password] from the terminal[REDACTED:password] which will route you to a browser or[REDACTED:password] um[REDACTED:password] uh[REDACTED:password] through VS Code.

**[32:22](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1942s)** So if you want to do it through the terminal[REDACTED:password] you just write Jupyter Notebook and then

**[32:30](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1950s)** the name of the notebook. So it's going to be[REDACTED:password] uh[REDACTED:password] example[REDACTED:password] uh[REDACTED:password] with[REDACTED:password] uh[REDACTED:password] SambaStudio.ipy[REDACTED:password] uh[REDACTED:password] oneB. I'm actually going to do the demo via VS Code just 'cause I can show you the[REDACTED:password] uh[REDACTED:password] timestamp.

**[32:46](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1966s)** So I already have this[REDACTED:password] uh[REDACTED:password] set up.

**[32:52](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1972s)** Okay[REDACTED:password] so you know we are in the basic examples repo and then example with Samba Studio. And again[REDACTED:password] if you're doing it[REDACTED:password] uh[REDACTED:password] with VS Code[REDACTED:password] just make sure that you have the[REDACTED:password] uh[REDACTED:password] kernel set up.

**[33:02](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1982s)** Um[REDACTED:password] so this is a pretty basic[REDACTED:password] um[REDACTED:password] script. So we will first[REDACTED:password] uh[REDACTED:password] let me just restart it. Yeah. So yeah[REDACTED:password] we will be loading[REDACTED:password]

**[33:16](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=1996s)** uh[REDACTED:password] the libraries. Um[REDACTED:password] so we a-actually have a wrapper with LangChain. So this is[REDACTED:password] um[REDACTED:password] where[REDACTED:password] uh[REDACTED:password] we will be[REDACTED:password] um[REDACTED:password] initializing and calling our endpoints. The second step is to load the[REDACTED:password] um[REDACTED:password] environment variables.

**[33:32](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2012s)** So these are actually the information which we added in the[REDACTED:password] uh[REDACTED:password] .env[REDACTED:password] uh[REDACTED:password] file.

**[33:38](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2018s)** And then[REDACTED:password] uh[REDACTED:password] we will initialize the[REDACTED:password] um[REDACTED:password] LLM. So yeah[REDACTED:password] we will be using the SambaStudio[REDACTED:password] um[REDACTED:password] wrapper[REDACTED:password] and[REDACTED:password] uh[REDACTED:password] we set the[REDACTED:password] um[REDACTED:password] SambaStudio API key[REDACTED:password] and then we specify the model config.

**[33:53](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2033s)** So I had a question earlier about[REDACTED:password] um[REDACTED:password] the model configs. Um[REDACTED:password] so this is where we can[REDACTED:password] uh[REDACTED:password] set this up and play with this. Um[REDACTED:password] again[REDACTED:password] I think most of you are familiar with these configs.

**[34:04](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2044s)** So[REDACTED:password] you know[REDACTED:password] do a sample. If you set it to false[REDACTED:password] this is basically a[REDACTED:password] um[REDACTED:password] deterministic output. If you set it to true[REDACTED:password] then it becomes[REDACTED:password] uh[REDACTED:password] probabilistic.

**[34:13](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2053s)** You can change the temperature and also the max tokens[REDACTED:password] um[REDACTED:password] to generate. And also this is basically our CoE endpoint[REDACTED:password] right? So we have one endpoint through which you can actually call[REDACTED:password] um[REDACTED:password] different models.

**[34:25](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2065s)** And in this case[REDACTED:password] uh[REDACTED:password] we set the expert to[REDACTED:password] uh[REDACTED:password] Meta Llama 3[REDACTED:password] um[REDACTED:password] 8B instruct. Okay? So I'll be running the[REDACTED:password] uh[REDACTED:password] the step. And yeah[REDACTED:password] we have now our model loaded and now we're[REDACTED:password] uh[REDACTED:password] good to go.

**[34:40](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2080s)** So[REDACTED:password] um[REDACTED:password] I'll first show you how you can do an inference call using a simple[REDACTED:password] um[REDACTED:password] invoke method in LangChain. Um[REDACTED:password] so just write llm.invoke and then add your prompt.

**[34:54](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2094s)** And the prompt here is[REDACTED:password] um: What is the [REDACTED:password] of[REDACTED:password] uh[REDACTED:password] France?

**[35:01](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2101s)** And what you'll[REDACTED:password] uh[REDACTED:password] notice is it gives the right answer[REDACTED:password] but also[REDACTED:password] um[REDACTED:password] give you other stuff which you didn't ask for. And this is a common thing with open source[REDACTED:password] um[REDACTED:password] models because when you ask a prompt you need to include the[REDACTED:password] uh[REDACTED:password] the special tags[REDACTED:password] right?

**[35:19](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2119s)** So in the case of[REDACTED:password] uh[REDACTED:password] Llama 3 you can get it from a Meta model card. So you'll have to actually in the prompt add these[REDACTED:password] uh[REDACTED:password] special tags or tokens.

**[35:30](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2130s)** Um[REDACTED:password] in particular you have to let the LLM know that this is the beginning of text and this is where you'll insert the user query[REDACTED:password] right? So[REDACTED:password] and then let the LLM know where it[REDACTED:password] uh[REDACTED:password] needs to[REDACTED:password] um[REDACTED:password] answer.

**[35:44](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2144s)** And once you have the special tags[REDACTED:password] um[REDACTED:password] inserted[REDACTED:password] um[REDACTED:password] now you should be able to get the right response. So this is the first way to do the[REDACTED:password] um[REDACTED:password] inference call.

**[35:53](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2153s)** The other way is to do it via a[REDACTED:password] um[REDACTED:password] LCL in LangChain. So basically[REDACTED:password] um[REDACTED:password] you can use the LCL to connect[REDACTED:password] um[REDACTED:password] a prompt template with LLM and an output parser.

**[36:05](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2165s)** And LangChain has very Um[REDACTED:password] templates that you can use. So[REDACTED:password] um[REDACTED:password] we are asking the same prompt. It's just that[REDACTED:password] uh[REDACTED:password] the main difference here[REDACTED:password] we are adding the country as a placeholder[REDACTED:password] and then when you prompt the model[REDACTED:password] you can actually specify the value of this country[REDACTED:password] right?

**[36:24](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2184s)** Yeah. So that's it for the basic[REDACTED:password] um[REDACTED:password] example[REDACTED:password] and as I said[REDACTED:password] this is just to get you started. So[REDACTED:password] um[REDACTED:password] yeah[REDACTED:password] we can spend ten minutes for you guys to try it out.

**[36:36](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2196s)** Um[REDACTED:password] me[REDACTED:password] Varun[REDACTED:password] and Rochelle will be here to help and[REDACTED:password] um[REDACTED:password] yeah[REDACTED:password] then we can move on to the second[REDACTED:password] um[REDACTED:password] exercise.

**[36:47](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2207s)** I could use a hand if you're available. [laughs] Um[REDACTED:password] it might[REDACTED:password] it might just be returning an empty string.

**[36:55](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2215s)** Oh[REDACTED:password] that's[REDACTED:password] that's it. It could be

**[37:04](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2224s)** Yeah[REDACTED:password] I'll move around if also people have questions.

**[37:10](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2230s)** It could be your environment.

**[37:12](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2232s)** I think on the GitHub-

**[37:13](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2233s)** The string is[REDACTED:password] it's an empty string.

**[37:15](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2235s)** Oh.

**[37:15](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2235s)** It's not-- The API call is just not-

**[37:17](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2237s)** Do you have the right endpoint set[REDACTED:password] basically? Uh...

**[37:22](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2242s)** Um[REDACTED:password] yeah[REDACTED:password] let me just bring my-

**[37:24](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2244s)** Can you open your .env? What? It's not working[REDACTED:password] right? I don't know. Uh.

**[37:31](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2251s)** Yeah. Let me just[REDACTED:password] um[REDACTED:password] compare the-

**[37:36](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2256s)** Um[REDACTED:password] yeah. Can you try the E4? The[REDACTED:password] the[REDACTED:password] the other one.

**[37:43](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2263s)** I used the second one. This is already outdated.

**[37:45](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2265s)** Oh[REDACTED:password] yeah. Actually[REDACTED:password] the one here is outdated[REDACTED:password] basically. So if you're using the one[REDACTED:password] the GitHub is outdated. So yeah[REDACTED:password] y-you[REDACTED:password] yeah[REDACTED:password] you need to use the one from Discord.

**[37:52](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2272s)** Yeah[REDACTED:password] 'cause yeah[REDACTED:password] this is like public[REDACTED:password] so everyone can actually[REDACTED:password] uh[REDACTED:password] yeah. Sorry about that. Yeah[REDACTED:password] so you can use[REDACTED:password] um[REDACTED:password] any one. You have it working[REDACTED:password] right?

**[38:01](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2281s)** Yeah.

**[38:01](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2281s)** Yeah[REDACTED:password] yeah. That is-- Yeah[REDACTED:password] yeah[REDACTED:password] got the whole thing. Um[REDACTED:password] yeah.

**[38:07](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2287s)** And yeah[REDACTED:password] basically for[REDACTED:password] you know[REDACTED:password] this workshop[REDACTED:password] the[REDACTED:password] uh[REDACTED:password] CoE endpoint[REDACTED:password] we've only[REDACTED:password] uh[REDACTED:password] activated the Llama Three. But eventually[REDACTED:password] um[REDACTED:password] like if you were to activate the whole CoE against just the same endpoint[REDACTED:password] then you can just switch between models basically[REDACTED:password] you know.

**[38:22](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2302s)** So[REDACTED:password] um...

**[38:26](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2306s)** Are the other benchmarks for the Llama 3 in the-- in terms of tokens per second? Like-

**[38:32](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2312s)** You mean[REDACTED:password] uh[REDACTED:password] performance?

**[38:34](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2314s)** Yeah[REDACTED:password] yeah.

**[38:34](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2314s)** Yeah. So I mean[REDACTED:password] there's the[REDACTED:password] uh[REDACTED:password] GPU numbers[REDACTED:password] right? Which I think[REDACTED:password] uh[REDACTED:password] Rochelle presented in the slide deck. Um[REDACTED:password] so we have like I think eight to fourteen x speed up with GPUs.

**[38:46](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2326s)** And there are also like[REDACTED:password] you know[REDACTED:password] other startups who have[REDACTED:password] um[REDACTED:password] also like high inference speeds[REDACTED:password] like[REDACTED:password] like basically Groq. But you know[REDACTED:password] one difference we have with the Groq is they run with five seventy-six chips.

**[38:57](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2337s)** We only do it with sixteen chips[REDACTED:password] basically. And you actually conserve the full precision. They do it with reduced[REDACTED:password] uh[REDACTED:password] precision[REDACTED:password] you know. So[REDACTED:password] um...

**[39:06](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2346s)** It's like weird to get a response that quickly.

**[39:09](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2349s)** Yeah[REDACTED:password] yeah[REDACTED:password] yeah.

**[39:10](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2350s)** It feels like a fake. [laughing]

**[39:12](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2352s)** I know. [laughing]

**[39:12](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2352s)** Is there anything-

**[39:13](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2353s)** Like a bot.

**[39:13](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2353s)** No. It's like-

**[39:15](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2355s)** So you just have to shake it out or something.

**[39:18](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2358s)** Yeah. Yeah. So I think the more and more people are getting into it[REDACTED:password] like they get the hang of it.

**[39:27](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2367s)** Yeah.

**[39:28](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2368s)** And then they kind of like put the whole problem for us to-

**[39:34](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2374s)** Yeah. We've done things too that we've started to have like a...

**[39:40](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2380s)** It just stopped. Um[REDACTED:password] so...

**[39:45](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2385s)** Were you able to[REDACTED:password] uh[REDACTED:password] get it right[REDACTED:password] or are you not trying it? That's fine. But yeah[REDACTED:password] let me know if you have questions.

**[39:51](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2391s)** So I've done this.

**[39:54](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2394s)** Okay[REDACTED:password] nice.

**[39:58](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2398s)** Yeah.

**[39:58](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2398s)** Yeah[REDACTED:password] maybe you can have our stuff there as well. Yeah[REDACTED:password] yeah. So now you can[REDACTED:password] yeah. But this is important if you want to try it out[REDACTED:password] you know.

**[40:05](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2405s)** So yeah. Okay[REDACTED:password] so no need for the migrate. Yeah.

**[40:09](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2409s)** So is it better? He said one second. How long did you-

**[40:18](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2418s)** Uh[REDACTED:password] which one are we using?

**[40:21](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2421s)** Let's try both. We tried the two that are in here[REDACTED:password] the E2 and E4.

**[40:25](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2425s)** Yeah. Then maybe your internet connection then.

**[40:28](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2428s)** I mean[REDACTED:password] I could pull up the webpage really quickly.

**[40:30](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2430s)** Yeah.

**[40:31](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2431s)** Yeah. No[REDACTED:password] it's not.

**[40:33](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2433s)** Uh[REDACTED:password] can you restart the[REDACTED:password] uh[REDACTED:password] notebook and then-

**[40:35](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2435s)** Yeah[REDACTED:password] he did that. Okay. Let's just try the next one.

**[40:40](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2440s)** I wonder if there's[REDACTED:password] um-- if it's authenticating.

**[40:48](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2448s)** Yeah. Like this should be faster. But anyway[REDACTED:password] let's[REDACTED:password] let's-

**[40:50](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2450s)** No[REDACTED:password] yeah[REDACTED:password] I mean[REDACTED:password] this one should take you three seconds. Yeah[REDACTED:password] that's it. Yeah. But because this is without the special tags[REDACTED:password] right? So 'cause it's a long[REDACTED:password] um[REDACTED:password] yeah.

**[40:57](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2457s)** But th-this one[REDACTED:password] yeah[REDACTED:password] should be just[REDACTED:password] yeah.

**[40:59](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2459s)** Oh[REDACTED:password] I see.

**[40:59](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2459s)** Quick. You know. So yeah[REDACTED:password] yeah.

**[41:01](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2461s)** Oh[REDACTED:password] it's just-

**[41:02](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2462s)** Yeah[REDACTED:password] yeah. No[REDACTED:password] because-

**[41:05](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2465s)** It's going on.

**[41:05](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2465s)** No[REDACTED:password] it's basically waiting for the whole thing to compete[REDACTED:password] and then we are outputting the answer[REDACTED:password] you know. So[REDACTED:password] um[REDACTED:password] yeah.

**[41:12](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2472s)** Yeah. So the[REDACTED:password] the same question-

**[41:16](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2476s)** You have questions? Were you able to try it out or just-

**[41:18](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2478s)** Yeah.

**[41:18](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2478s)** Okay. No[REDACTED:password] let me know if you have questions. Sure. Thanks.

**[41:22](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2482s)** This is[REDACTED:password] uh[REDACTED:password] this is just like a general use[REDACTED:password] uh[REDACTED:password] prompt. So these are non-prompts.

**[41:28](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2488s)** So that is like the one. That's what I was trying to see. Yeah.

**[41:32](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2492s)** Which I was[REDACTED:password] I was frustrated by that because we were getting like twenty-four.

**[41:37](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2497s)** Yeah. So we're calling the[REDACTED:password] the[REDACTED:password] uh[REDACTED:password] basic prompt generator. So the same question has been wrapped into... So what is the wrap? It's been wrapped into a prompt. So prompt template is basically a template using those tags.

**[41:52](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2512s)** So every[REDACTED:password] uh[REDACTED:password] language model has to be trained with a specific template. So you need to provide an instruction to the model in that template. So that's how the model directs answers.

**[42:02](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2522s)** If you don't provide any template[REDACTED:password] the model just kind of gives you[REDACTED:password] um[REDACTED:password] a random answer. And this is[REDACTED:password] this is not like a-- it's not specific to[REDACTED:password] um[REDACTED:password] this model.

**[42:10](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2530s)** This is just a lot of models

**[42:13](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2533s)** Other models are currently loaded in there. So that's what it is.

**[42:18](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2538s)** In the next[REDACTED:password] uh[REDACTED:password] [background chatter] in the next round [background chatter] uh-

**[42:26](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2546s)** Should move to the second one[REDACTED:password] or maybe just give a few more... [background chatter]

**[42:32](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2552s)** Yeah.

**[42:33](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2553s)** So[REDACTED:password] all right. Yeah. Yeah[REDACTED:password] just[REDACTED:password] just follow through. And if you could like change prompt and[REDACTED:password] um[REDACTED:password] and run [background chatter]

**[42:50](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2570s)** Yeah[REDACTED:password] so I[REDACTED:password] I mean[REDACTED:password] you can get it from the-- So if y-

**[42:52](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2572s)** Model card.

**[42:53](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2573s)** Yeah. So if you go to Google and then[REDACTED:password] uh[REDACTED:password] write Meta-3 Llama card[REDACTED:password] you[REDACTED:password] you'll get it there.

**[43:00](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2580s)** Okay.

**[43:00](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2580s)** Yeah.

**[43:01](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2581s)** So it comes with the entire model.

**[43:02](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2582s)** Yeah. Yeah. Like-

**[43:03](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2583s)** Yeah. Different models have different names. Okay[REDACTED:password] cool. Yeah. So we[REDACTED:password] we use amounts here. We have to use amount [background noise]

**[43:18](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2598s)** I think we can move to the second one since everyone tried it out. Yeah. [background chatter]

**[43:27](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2607s)** Yeah. Like maybe [laughing] yeah[REDACTED:password] yesterday. [clears throat] [background noise] Okay[REDACTED:password] cool. I think[REDACTED:password] uh[REDACTED:password] many of you were able to try out this simple[REDACTED:password] um[REDACTED:password] exercise.

**[43:46](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2626s)** But yeah[REDACTED:password] we'll move now to the[REDACTED:password] uh[REDACTED:password] second[REDACTED:password] uh[REDACTED:password] one. Everyone you wanna...

**[43:55](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2635s)** Um[REDACTED:password] yeah. Yeah. So[REDACTED:password] um[REDACTED:password] as I said earlier[REDACTED:password] this is going to be a[REDACTED:password] uh[REDACTED:password] Q&A[REDACTED:password] uh[REDACTED:password] system[REDACTED:password] um[REDACTED:password] with RAG.

**[44:14](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2654s)** And[REDACTED:password] uh[REDACTED:password] if you wanna follow along[REDACTED:password] um[REDACTED:password] again from the same repo[REDACTED:password] uh[REDACTED:password] go to Workshop[REDACTED:password] AI Engineer twenty twenty-four[REDACTED:password] and then EQRAG. And like the previous exercise[REDACTED:password] I'll go through the README[REDACTED:password] do a live demo of the installation and the run setup[REDACTED:password] and then[REDACTED:password] uh[REDACTED:password] give you some time to[REDACTED:password] um[REDACTED:password] try it out.

**[44:37](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2677s)** And the[REDACTED:password] uh[REDACTED:password] app here[REDACTED:password] we have two versions of it[REDACTED:password] one with a Jupyter Notebook and the other one[REDACTED:password] um[REDACTED:password] with[REDACTED:password] uh[REDACTED:password] Streamlit[REDACTED:password] which is a UI-based. And before I[REDACTED:password] uh[REDACTED:password] jump into the hands-on[REDACTED:password] just wanted to give a brief[REDACTED:password] um[REDACTED:password] overview of what RAG is.

**[44:56](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2696s)** Although I'm sure many of you already know[REDACTED:password] uh[REDACTED:password] this concept[REDACTED:password] but just for[REDACTED:password] um[REDACTED:password] completeness. So yeah. So RAG is a technique that[REDACTED:password] um[REDACTED:password] we can use to supplement[REDACTED:password] um[REDACTED:password] LLM with[REDACTED:password] um[REDACTED:password] additional information from[REDACTED:password] um[REDACTED:password] various sources to improve the model's response.

**[45:14](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2714s)** And RAG is very helpful[REDACTED:password] um[REDACTED:password] if you want to use an off-the-shelf LLM to ask a question[REDACTED:password] um[REDACTED:password] beyond its[REDACTED:password] uh[REDACTED:password] training data[REDACTED:password] or if you want to[REDACTED:password] um[REDACTED:password] have the LLM access to up-to-date information without[REDACTED:password] um[REDACTED:password] retraining it.

**[45:31](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2731s)** Also in RAG can help reduce[REDACTED:password] um[REDACTED:password] hallucinations in some[REDACTED:password] uh[REDACTED:password] context. And a typical[REDACTED:password] uh[REDACTED:password] RAG workflow[REDACTED:password]

**[45:41](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2741s)** um[REDACTED:password] consists of[REDACTED:password] yeah[REDACTED:password] the[REDACTED:password] uh[REDACTED:password] following steps.

**[45:49](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2749s)** So we first have[REDACTED:password] um[REDACTED:password] document loading and parsing. So this is where[REDACTED:password] um[REDACTED:password] we can use a data loader to actually load the data into a[REDACTED:password] um[REDACTED:password] digital text that we can edit and format.

**[46:03](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2763s)** Um[REDACTED:password] and[REDACTED:password] you know[REDACTED:password] various data loaders are[REDACTED:password] um[REDACTED:password] available depending on the[REDACTED:password] um[REDACTED:password] extension of the file you[REDACTED:password] you[REDACTED:password] you're using. So in a PDF[REDACTED:password] text[REDACTED:password] um[REDACTED:password] PowerPoint. After this[REDACTED:password] we have a splitting step.

**[46:16](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2776s)** So this is where[REDACTED:password] um[REDACTED:password] we will be splitting the document into[REDACTED:password] um[REDACTED:password] smaller chunks. And[REDACTED:password] you know[REDACTED:password] the chunk size and the overlap[REDACTED:password] all of these are[REDACTED:password] um[REDACTED:password] hyperparameters.

**[46:27](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2787s)** And the[REDACTED:password] uh[REDACTED:password] next step is[REDACTED:password] um[REDACTED:password] vectorization. So this is where[REDACTED:password] um[REDACTED:password] we will be using a[REDACTED:password] um[REDACTED:password] embedding model like E5-large-v2 to map each[REDACTED:password] uh[REDACTED:password] chunk to a[REDACTED:password] a numerical vector.

**[46:42](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2802s)** And[REDACTED:password] um[REDACTED:password] we can store[REDACTED:password] you know[REDACTED:password] the vectors along with the content and the metadata in a vector store like Faiss and ChromaDB. And today[REDACTED:password] um[REDACTED:password] we will be using[REDACTED:password] um[REDACTED:password] ChromaDB[REDACTED:password] which is[REDACTED:password] um[REDACTED:password] open source.

**[46:56](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2816s)** And again[REDACTED:password] the whole[REDACTED:password] uh[REDACTED:password] goal of this embedding is that it allows us to do[REDACTED:password] um[REDACTED:password] like semantic similarity and[REDACTED:password] uh[REDACTED:password] semantic search. And in the retrieval step[REDACTED:password] um[REDACTED:password] this is where we ask[REDACTED:password] uh[REDACTED:password] the question[REDACTED:password] which is going to also be embedded into the vector[REDACTED:password] um[REDACTED:password] space.

**[47:17](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2837s)** And then we have a retriever[REDACTED:password] which is going to[REDACTED:password] um[REDACTED:password] retrieve the closest[REDACTED:password] uh[REDACTED:password] chunk vectors to the query vector according to some[REDACTED:password] uh[REDACTED:password] similarity metric. And we can also add a re-ranker[REDACTED:password] which can re-rank the retrieved[REDACTED:password] uh[REDACTED:password] chunks[REDACTED:password] um[REDACTED:password] per[REDACTED:password] uh[REDACTED:password] relevance[REDACTED:password] and also remove some of the[REDACTED:password] um[REDACTED:password] unnecessary chunks.

**[47:40](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2860s)** And the last step is basically Q&A[REDACTED:password] um[REDACTED:password] generation. So this is where you provide the LLM[REDACTED:password] um[REDACTED:password] with the query and the final retrieved[REDACTED:password] uh[REDACTED:password] chunk to get the[REDACTED:password] uh[REDACTED:password] grounded response.

**[47:55](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2875s)** And[REDACTED:password] um[REDACTED:password] yeah[REDACTED:password] maybe also would like to precise that[REDACTED:password] um[REDACTED:password] in this exercise[REDACTED:password] so the-- we will be using third-party tools for document loading[REDACTED:password] splitting[REDACTED:password] and[REDACTED:password] uh[REDACTED:password] storage. For the embedding model[REDACTED:password] um[REDACTED:password] you can either run it on CPU or on our hardware[REDACTED:password] and we'll be doing both to show the differences.

**[48:15](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2895s)** And for the LLM part[REDACTED:password] this is gonna be done on our[REDACTED:password] um[REDACTED:password] hardware.

**[48:20](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2900s)** So yeah[REDACTED:password] that's it for the[REDACTED:password] uh[REDACTED:password] overview. I think[REDACTED:password] uh[REDACTED:password] we can move on to the[REDACTED:password] uh[REDACTED:password] README. Um[REDACTED:password] yeah[REDACTED:password] so we first[REDACTED:password] uh[REDACTED:password] clone[REDACTED:password] uh[REDACTED:password] the repo. I think if you've done the other[REDACTED:password] um[REDACTED:password] exercise[REDACTED:password] then you don't have to do[REDACTED:password] um[REDACTED:password] this step.

**[48:36](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2916s)** Um[REDACTED:password] same thing[REDACTED:password] um[REDACTED:password] after this[REDACTED:password] we will set up the[REDACTED:password] um[REDACTED:password] environment[REDACTED:password] um[REDACTED:password] variable. Um[REDACTED:password] so for this one[REDACTED:password] we will be using[REDACTED:password] uh[REDACTED:password] SambaStudio[REDACTED:password] um[REDACTED:password] API for the LLM[REDACTED:password] and also[REDACTED:password] uh[REDACTED:password] we will be using a embedding[REDACTED:password] um[REDACTED:password] API as well.

**[48:55](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2935s)** So both are available on Discord. Yeah[REDACTED:password] let me show you[REDACTED:password] uh[REDACTED:password] in the terminal.

**[49:06](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2946s)** Yeah[REDACTED:password] and actually[REDACTED:password] yeah[REDACTED:password] I would also recommend to deactivate your previous[REDACTED:password] um[REDACTED:password] environment.

**[49:15](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2955s)** Okay[REDACTED:password] so we go to the EKR rag[REDACTED:password] uh[REDACTED:password] repo. Um[REDACTED:password] yeah[REDACTED:password] actually[REDACTED:password] for the dot env file[REDACTED:password] this one you'll have to put it[REDACTED:password] um[REDACTED:password] at this level[REDACTED:password] the AI starter kit[REDACTED:password] okay?

**[49:27](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2967s)** So for this one[REDACTED:password] we will need the embed endpoint and API key and also the[REDACTED:password] uh[REDACTED:password] Samba Studio[REDACTED:password] um[REDACTED:password] endpoint and[REDACTED:password] and[REDACTED:password] and API key.

**[49:38](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2978s)** All right[REDACTED:password] then we go back to the[REDACTED:password] uh[REDACTED:password]

**[49:44](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2984s)** EKR rag folder[REDACTED:password] and then we are ready to go with the installation. So here we will be needing more packages. Um[REDACTED:password] so first[REDACTED:password] um[REDACTED:password] Tesseract[REDACTED:password] uh[REDACTED:password] this is our OCR[REDACTED:password] um[REDACTED:password] data extractor.

**[49:57](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=2997s)** So let's say you're using a Mac[REDACTED:password] um[REDACTED:password] just run brew install tesseract. And this one you can do it outside your local[REDACTED:password] um[REDACTED:password] environment. It should take[REDACTED:password] you know[REDACTED:password] a few minute to install.

**[50:10](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3010s)** And you also need[REDACTED:password] um[REDACTED:password] Poppler[REDACTED:password] if you don't have it already. Um[REDACTED:password] you can just do brew install[REDACTED:password] um[REDACTED:password] poppler.

**[50:18](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3018s)** And then[REDACTED:password] yeah[REDACTED:password] we will need to set our[REDACTED:password] um[REDACTED:password] virtual environment. So since this is a more complicated[REDACTED:password] um[REDACTED:password] exercise[REDACTED:password] I would just recommend to use[REDACTED:password] um[REDACTED:password] the[REDACTED:password] you know[REDACTED:password] default option[REDACTED:password] so the[REDACTED:password] uh[REDACTED:password] Python environment with a Python[REDACTED:password] um[REDACTED:password] three point ten.

**[50:37](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3037s)** So if you don't have[REDACTED:password] uh[REDACTED:password] Python three point ten[REDACTED:password] um[REDACTED:password] let's say on a Mac[REDACTED:password] you can install it using this[REDACTED:password] uh[REDACTED:password] command here[REDACTED:password] and then you can add the path to your shell[REDACTED:password] like bashrc or[REDACTED:password] uh[REDACTED:password] zshrc[REDACTED:password] um[REDACTED:password] using this command here[REDACTED:password] and then you can just source your[REDACTED:password] uh[REDACTED:password] shell file.

**[50:59](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3059s)** Okay? And then[REDACTED:password] yeah[REDACTED:password] we will[REDACTED:password] uh[REDACTED:password] go to the[REDACTED:password] uh[REDACTED:password] repo if you haven't done so already[REDACTED:password] um[REDACTED:password] create your Python environment. Um[REDACTED:password] so again[REDACTED:password] if you added this step here[REDACTED:password] then your laptop should recognize the Python three point ten[REDACTED:password] then minus m venv[REDACTED:password] and then the name of the environment.

**[51:19](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3079s)** You activate that environment[REDACTED:password] and then you run the install script. So this should take[REDACTED:password] I would say[REDACTED:password] you know[REDACTED:password] five minute if you have[REDACTED:password] um[REDACTED:password] good internet. And once this is done[REDACTED:password] you also need to install ipykernel and also[REDACTED:password] um[REDACTED:password] link your kernel to your[REDACTED:password] um[REDACTED:password] notebook.

**[51:41](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3101s)** So when we tested this on different laptops[REDACTED:password] um[REDACTED:password] you know[REDACTED:password] some folks were having also sometimes an LTK and SSL certificate[REDACTED:password] so you might also need to[REDACTED:password] uh[REDACTED:password] run this script here.

**[51:59](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3119s)** Yeah[REDACTED:password] it's in my bag[REDACTED:password] basically. Yeah[REDACTED:password] so let's activate the[REDACTED:password] uh[REDACTED:password] uh[REDACTED:password] Conda-- the Python environment.

**[52:15](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3135s)** Yeah[REDACTED:password] and this is the[REDACTED:password] uh[REDACTED:password] requirements file. And as[REDACTED:password] and as[REDACTED:password] as you can see[REDACTED:password] right[REDACTED:password] we have[REDACTED:password] uh[REDACTED:password] more packages here.

**[52:22](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3142s)** And then[REDACTED:password] um[REDACTED:password] yeah[REDACTED:password] this is the file which you may need to also[REDACTED:password] um[REDACTED:password] run as well.

**[52:30](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3150s)** Yeah[REDACTED:password] and once this is set up[REDACTED:password] that's all you need to[REDACTED:password] uh[REDACTED:password] run. Yeah[REDACTED:password] that's fine. I can do it.

**[52:38](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3158s)** Yeah[REDACTED:password] uh[REDACTED:password] the[REDACTED:password] the notebook. And as I said earlier[REDACTED:password] right[REDACTED:password] so we[REDACTED:password] uh[REDACTED:password] have the app in a notebook and in a Streamlit. So for the[REDACTED:password] uh[REDACTED:password] notebook[REDACTED:password] um[REDACTED:password] again[REDACTED:password] right[REDACTED:password] you can open it from the terminal or[REDACTED:password] uh[REDACTED:password] from VS Code.

**[52:54](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3174s)** Let me do it[REDACTED:password] um[REDACTED:password] from VS Code.

**[53:03](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3183s)** Yeah[REDACTED:password] so you'll go to the EKR rag[REDACTED:password] uh[REDACTED:password] repo notebooks[REDACTED:password] and then[REDACTED:password] um[REDACTED:password] rag_lcl.ipynb. And this is going to be our main[REDACTED:password] uh[REDACTED:password] script[REDACTED:password] which is using actually[REDACTED:password] you know[REDACTED:password] files and modules from other[REDACTED:password] um[REDACTED:password] files.

**[53:20](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3200s)** So in particular[REDACTED:password] uh[REDACTED:password] we will be using the[REDACTED:password] um[REDACTED:password]

**[53:25](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3205s)** the document_retrieval.py and also[REDACTED:password] uh[REDACTED:password] some files[REDACTED:password] uh[REDACTED:password] from the vector DB[REDACTED:password] which I'll explain in[REDACTED:password] in more details. All right[REDACTED:password] so[REDACTED:password] um[REDACTED:password] let's go maybe first over the structure of the notebook.

**[53:40](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3220s)** Um[REDACTED:password] so we first[REDACTED:password] um[REDACTED:password] import[REDACTED:password] uh[REDACTED:password] the libraries and set the required path. So you don't have to do[REDACTED:password] um[REDACTED:password] anything at this point[REDACTED:password] but yeah[REDACTED:password] just know that the kit directory[REDACTED:password] this is the absolute path for your EKR rag.

**[53:56](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3236s)** And then the repo directory[REDACTED:password] this is the absolute path for the[REDACTED:password] um[REDACTED:password] AI starter kit. So let's run this[REDACTED:password] uh[REDACTED:password] repo.

**[54:07](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3247s)** And then for the[REDACTED:password] uh[REDACTED:password] document[REDACTED:password] uh[REDACTED:password] loading and splitting[REDACTED:password] um[REDACTED:password]

**[54:12](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3252s)** yeah[REDACTED:password] so we added[REDACTED:password] um[REDACTED:password] you know[REDACTED:password] various[REDACTED:password] um[REDACTED:password] data loaders[REDACTED:password] you know[REDACTED:password] like PyPDF and Unstructured. And which[REDACTED:password] uh[REDACTED:password] data loader you want[REDACTED:password] uh[REDACTED:password] you can set this up[REDACTED:password] um[REDACTED:password] in the config file.

**[54:26](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3266s)** Which is[REDACTED:password] um[REDACTED:password] here. So yeah[REDACTED:password] I'm just gonna do a test with PyPDF2 for now[REDACTED:password] but we can switch to other[REDACTED:password] um[REDACTED:password] data loaders[REDACTED:password] um[REDACTED:password] afterwards.

**[54:38](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3278s)** And[REDACTED:password] um[REDACTED:password] yeah[REDACTED:password] for the experiment[REDACTED:password] I will be using the SN40L[REDACTED:password] um[REDACTED:password] paper. So this is an archive paper which we[REDACTED:password] um[REDACTED:password] recently[REDACTED:password] uh[REDACTED:password] submitted. So this contains like information about the stack[REDACTED:password] the hardware[REDACTED:password] and our[REDACTED:password] um[REDACTED:password] uh[REDACTED:password] CoE.

**[54:54](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3294s)** Um[REDACTED:password] I can show you[REDACTED:password] uh[REDACTED:password] the paper as well. Um[REDACTED:password] we also have it in[REDACTED:password] uh[REDACTED:password] GitHub[REDACTED:password] but you can also[REDACTED:password] um[REDACTED:password] upload your own[REDACTED:password] um[REDACTED:password] PDF.

**[55:04](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3304s)** And yeah[REDACTED:password] you'll have it to put it under Data[REDACTED:password] temp[REDACTED:password] and then...

**[55:14](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3314s)** Yeah[REDACTED:password] this is the[REDACTED:password] uh[REDACTED:password] paper that I'll be using[REDACTED:password] uh[REDACTED:password] uh[REDACTED:password] for the demo.

**[55:23](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3323s)** All right. And[REDACTED:password] uh[REDACTED:password] let's go back to our VS Code. So this is where[REDACTED:password] um[REDACTED:password] you know[REDACTED:password] we will be using PyPDF to actually load the content[REDACTED:password] um[REDACTED:password] into a list.

**[55:35](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3335s)** And then[REDACTED:password] um[REDACTED:password] we are using the[REDACTED:password] uh[REDACTED:password] recursive[REDACTED:password] uh[REDACTED:password] splitter from[REDACTED:password] um[REDACTED:password] LangChain. So what I'll do first is go into the notebook[REDACTED:password] and then we can go into the functions in more details if you are[REDACTED:password] um[REDACTED:password] interested.

**[55:49](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3349s)** Yeah[REDACTED:password] so let's run this step. Yeah[REDACTED:password] and[REDACTED:password] um[REDACTED:password] in the config[REDACTED:password] um[REDACTED:password] so I set the[REDACTED:password] uh[REDACTED:password] chunk size to twelve hundred[REDACTED:password] and then the[REDACTED:password] uh[REDACTED:password] chunk overlap to two forty[REDACTED:password] but again[REDACTED:password] you can change those configs.

**[56:11](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3371s)** So for this fifteen-page[REDACTED:password] um[REDACTED:password] PDF[REDACTED:password] we end up getting[REDACTED:password] um[REDACTED:password] eighty-nine chunks.

**[56:17](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3377s)** The next step is the[REDACTED:password] uh[REDACTED:password] vectorization and storage. So this is where[REDACTED:password] um[REDACTED:password] we will be using the embedding model to map each[REDACTED:password] uh[REDACTED:password] chunk to a embedding vector.

**[56:28](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3388s)** And as I said earlier[REDACTED:password] right? So we can actually run the embedding model either on CPU or on RDU. So RDU is basically our AI chip. So if you want to do it on RDU[REDACTED:password] then you'll have to go to the config.yaml file[REDACTED:password] and then[REDACTED:password] uh[REDACTED:password] set the type to[REDACTED:password] uh[REDACTED:password] SambaStudio.

**[56:47](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3407s)** And then[REDACTED:password] uh[REDACTED:password] batch size[REDACTED:password] so this one you can have it either one or[REDACTED:password] uh[REDACTED:password] thirty-two. So thirty-two means that we are actually processing thirty-two chunks at the same time.

**[56:58](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3418s)** And this is a standalone[REDACTED:password] um[REDACTED:password] endpoint[REDACTED:password] so yeah[REDACTED:password] the CoE is set to[REDACTED:password] um[REDACTED:password] false. And I'll show later[REDACTED:password] um[REDACTED:password] if you want to run the endpoint[REDACTED:password] um[REDACTED:password] for the embedding on your laptop[REDACTED:password] uh[REDACTED:password] how you can change the configs[REDACTED:password] um[REDACTED:password] for that.

**[57:13](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3433s)** All right? And then[REDACTED:password] yeah[REDACTED:password] let's run the[REDACTED:password] uh[REDACTED:password] vectorization. And after this[REDACTED:password] we're actually storing or indexing the embedding vectors[REDACTED:password] um[REDACTED:password] into the ChromaDB vector store.

**[57:26](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3446s)** I think[REDACTED:password] uh[REDACTED:password] this should take around[REDACTED:password] uh[REDACTED:password] ten seconds. Let me see what's happening.

**[57:34](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3454s)** It just restarted.

**[57:37](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3457s)** Yeah[REDACTED:password] yeah. Yeah[REDACTED:password] always good to restart the notebooks. I'll just go over the steps again. [clears throat]

**[57:54](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3474s)** Okay. Yeah[REDACTED:password] so it took[REDACTED:password] you know[REDACTED:password] four seconds to embed the whole thing. And[REDACTED:password] uh[REDACTED:password] yeah[REDACTED:password] this is where[REDACTED:password] um[REDACTED:password] we will initialize our[REDACTED:password] um[REDACTED:password] QA chain.

**[58:11](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3491s)** Um[REDACTED:password] so again[REDACTED:password] we have different[REDACTED:password] uh[REDACTED:password] wrappers and classes[REDACTED:password] which I can go over it in details[REDACTED:password] um[REDACTED:password] afterwards. But for now[REDACTED:password] let's just execute[REDACTED:password] uh[REDACTED:password] the cell. Yeah[REDACTED:password] now you're ready to go[REDACTED:password] um[REDACTED:password] ask a question.

**[58:24](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3504s)** And then what happens is[REDACTED:password] right[REDACTED:password] through this QA chain[REDACTED:password] the question gets embedded to the vector[REDACTED:password] uh[REDACTED:password] space. We retrieve the[REDACTED:password] uh[REDACTED:password] top K chunks. So in this experiment[REDACTED:password] yeah[REDACTED:password] we have this set to three[REDACTED:password] since I won't be using a re-ranker[REDACTED:password] but I can also show you how to use the re-ranker.

**[58:44](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3524s)** And then[REDACTED:password] yeah[REDACTED:password] the question and the context are provided as[REDACTED:password] uh[REDACTED:password] co- basically[REDACTED:password] uh[REDACTED:password] context for the LLM to get the answer. So yeah[REDACTED:password] what is a monolithic model?

**[58:57](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3537s)** And you can see that[REDACTED:password] right? The response is[REDACTED:password] um[REDACTED:password] instantaneous.

**[59:02](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3542s)** Yeah[REDACTED:password] so that's it for the[REDACTED:password] um[REDACTED:password] uh[REDACTED:password] experiment. Uh[REDACTED:password] let's maybe try ask it a bit more complicated question. So if I open the PDF again[REDACTED:password]

**[59:13](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3553s)** uh... I think[REDACTED:password] yeah[REDACTED:password] there was a table in the PDF. [clears throat]

**[59:30](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3570s)** Yeah[REDACTED:password] like this is a table[REDACTED:password] you know[REDACTED:password] showing[REDACTED:password] um[REDACTED:password] operation intensity versus fusion level. So yeah[REDACTED:password] let's see if PyPDF is able to[REDACTED:password] um[REDACTED:password] uh[REDACTED:password] retrieve[REDACTED:password] uh[REDACTED:password] some of the information from this table here.

**[59:44](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3584s)** So I already have the[REDACTED:password] uh[REDACTED:password] questions prepared. Let's try to access those.

**[59:51](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3591s)** Yeah[REDACTED:password] so yeah[REDACTED:password] it got the response[REDACTED:password] right? So four[REDACTED:password] ten point four[REDACTED:password] basically. Um[REDACTED:password] and again[REDACTED:password] if you end up having like more complicated[REDACTED:password] um[REDACTED:password] tables in PDF[REDACTED:password] um[REDACTED:password] in this case[REDACTED:password] I would recommend to switch to the Unstructured[REDACTED:password] um[REDACTED:password] data loader.

**[1:00:04](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3604s)** And for this[REDACTED:password] yeah[REDACTED:password] all you have to do is just go to the config file and then[REDACTED:password] um[REDACTED:password] change[REDACTED:password] uh[REDACTED:password] PyPDF to[REDACTED:password] um[REDACTED:password] Unstructured.

**[1:00:13](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3613s)** So yeah[REDACTED:password] that's it for[REDACTED:password] uh[REDACTED:password] this second[REDACTED:password] um[REDACTED:password] exercise. Um[REDACTED:password]

**[1:00:20](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3620s)** I can go into more details about each[REDACTED:password] uh[REDACTED:password] function if you're interested[REDACTED:password] um[REDACTED:password] or have you try it out first[REDACTED:password] and then you can maybe[REDACTED:password] uh[REDACTED:password] come back and then[REDACTED:password] um[REDACTED:password] go over the[REDACTED:password] the[REDACTED:password] uh[REDACTED:password] functions.

**[1:00:34](https://www.youtube.com/watch?v=z_Xh2MzqKDM&t=3634s)** Um[REDACTED:password] yeah[REDACTED:password] so do you wanna maybe try it out first[REDACTED:password] I guess? Okay[REDACTED:password] great. [upbeat music]
