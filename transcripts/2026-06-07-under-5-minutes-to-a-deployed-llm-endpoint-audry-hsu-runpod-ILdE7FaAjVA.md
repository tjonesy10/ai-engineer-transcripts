---
title: "Under 5 minutes to a deployed LLM endpoint — Audry Hsu, RunPod"
video_id: "ILdE7FaAjVA"
url: "https://www.youtube.com/watch?v=ILdE7FaAjVA"
upload_date: "2026-06-07"
date_precision: "exact"
duration: "13:26"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1819
---

# Under 5 minutes to a deployed LLM endpoint — Audry Hsu, RunPod

[Watch on YouTube](https://www.youtube.com/watch?v=ILdE7FaAjVA) · uploaded 2026-06-07 · 13:26 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/ILdE7FaAjVA-under-5-minutes-deployed-llm-endpoint))

## Transcript

**[00:00](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=0s)** [upbeat music] Audry.

**[00:15](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=15s)** Um, I am from RunPod. Um, this is an intro to RunPod. Can I just get a quick hands to see how many people have already heard of RunPod or maybe even used RunPod before?

**[00:27](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=27s)** Okay, newbies for everybody. Great. Um, so RunPod, we are a cloud AI infrastructure company. So we have the hardware, we have the GPUs, and we make it easy for developers to deploy, um, models.

**[00:43](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=43s)** And that can be your own private model, it can be an open source model from Hugging Face. Doesn't matter to us. You bring your code, and we'll bring the rest.

**[00:54](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=54s)** Um, just really quickly, what problems does RunPod solve? Like, why are we even here today? Um, infrastructure can be hard managing it. Um, [sighs]

**[01:05](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=65s)** I think about back in the day before we had AWS, um, Google Cloud, when everybody would have to have on-prem servers and manage those, maintain those. That is something that we don't want to have to do as developers.

**[01:18](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=78s)** Those are things that we happily, um, have moved away from and given off to DevOps, and now it's even, it's even more abstracted for us. GPU access is slow and opaque.

**[01:30](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=90s)** So, um, I don't know if you-- if anybody has tried to buy a GPU recently. We're in a global supply crunch. Um, it's a bit like in COVID when everybody went to the store and bought all the toilet paper because we didn't know how, how long they would need to be at home for.

**[01:48](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=108s)** We're a little bit in that right now. Um, but we expect the market will recover, um, as customers, companies, people figure out a little bit better-- uh, get a little bit better at, um, estimating what kind of compute they need.

**[02:01](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=121s)** Um, and then last, builder primary focus should be building. So again, um, we wanna build app... We as so-software developers, uh, we bring, bring the value through the applications that we build, um, not for managing the infrastructure.

**[02:19](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=139s)** And I think RunPod has a pretty unique story. These are, these are our founders, Zhen and Pardeep. Um, so they had a couple of GPU rigs in their basement in 2022.

**[02:30](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=150s)** Um, failed crypto mining, and then so they were like, "What are we gonna do with our GPUs now?" Um, so they prototyped what is now the foundations of RunPod.

**[02:40](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=160s)** They posted on Reddit and said, "Hey, anyone wanna use these GPUs for free? Just give us feedback on it." And that is literally how our company has started, and we have been, um, revenue generating ever since.

**[02:56](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=176s)** Um, and the reason why I wanna tell this story is, um, not because it's, it's very, like, bootstrappy, but because, um, the origin, origin story of RunPod has always started with, uh, builders and getting feedback from the community, and that is still true today.

**[03:13](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=193s)** So I won't promise that we'll be perfect, but, um, we are definitely very engaged with, um, our users on, on Reddit. Um, on Reddit, on Discord. So, um, we're always trying to stay engaged with y'all.

**[03:26](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=206s)** Um, just at a glance, to give you an idea of RunPod, we have over five hundred thousand developers on our platforms, thirty-plus data centers across the world, including, um, Europe and the EU.

**[03:40](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=220s)** Um, and we've just passed a significant revenue milestone for us, a hundred and twenty million in annual recurring revenue.

**[03:50](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=230s)** Uh, these are just a few of our customers. Um, you might be surprised to see some of the AI cloud-native companies on here too, but, um, they come to us for the same reasons that most of our customers come to us.

**[04:03](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=243s)** It's, um, because they need flexible and reliable GPU infrastructure.

**[04:12](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=252s)** This is a really high over-- high-level overview of, um, different ways you can build on RunPod. So I would say our... at our core, um, Pods, it's our sandbox virtual environment.

**[04:26](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=266s)** We spin up a container for you, um, allocate GPUs to it, and we manage the rest. You just bring your, um, Dockerfiles. You bring your code. Serverless, um, it's our auto-scaling product.

**[04:42](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=282s)** So when you're thinking more about, like, bursty workloads or batch workloads, um, Serverless is really great because, um, instead of being always on like a container is, Serverless, um, your workers spin down, and when they're idle, you don't pay for anything.

**[04:59](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=299s)** Clusters, um, if you're doing some heavy duty training, there's a place for you as well on RunPod. Um, multi-node clusters with high-speed networking. And then the Hub, which I'll, I'll, I'll switch to in a second.

**[05:12](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=312s)** Um, it's kind of like our central repository for AI repos. Um, these are already pre-configured, pre-vetted. Um, we have a couple of examples of listings by RunPod for popular models, but also our community con- um, contributes to them as well.

**[05:29](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=329s)** So they're just repos that you can fork, you can watch, and then, um, you can star and deploy on RunPod.

**[05:39](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=339s)** Um, so today we're gonna be talking mostly about Serverless. Um, so Serverless is best for real-time inference. I talked about the auto-scaling that comes with it. Um, why teams use it is mostly because they don't need to, um, preempt and figure out how much compute they need ahead of time.

**[06:01](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=361s)** Um- You can set, you can configure the number of max workers that you wanna scale up to. You can set limits for caps, for spending caps, and you can also configure workers that are always on, so they're, um, already have your models downloaded, and they can respond to requests, um, immediately.

**[06:19](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=379s)** For a lot of teams, serverless is the fastest way, um, if you want to start deploying a production-ready API.

**[06:30](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=390s)** And now I'm going to switch over and just show y'all really quick how easy it is to get started and deploy something.

**[06:45](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=405s)** Okay. Where are we? [clears throat] Okay, so right now I'm, um, gonna do everything via the console so that it's nice and pretty for you guys to see.

**[07:03](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=423s)** But we also have, um, CLI support. We have skills, um, to help work with RunPod, everything that's ready for your agent. So you don't have to read our documents, but since we're all humans here today, I'm gonna show you via the console.

**[07:19](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=439s)** Um, we'll start in the Hub, which is... If you're just trying to explore and see what's out there, what is something that you can get up and running right now, the Hub is a great place to start.

**[07:32](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=452s)** So like I mentioned, these are already vetted open source listings for, um, AI repos, and I am going to pick vLLM. Um, and I'll just open the underlying

**[07:48](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=468s)** repository as well, so you c- guys can see what... It is literally just a GitHub, um, repo.

**[07:56](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=476s)** It tells you how to get set up for it. Um,

**[08:01](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=481s)** we can see there's already the Dockerfile here. It's already pre-configured for you. It's got some defaults for you. Um, depending on the listing, you can, uh, pass in different environmental variables,

**[08:15](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=495s)** um, to configure it how you wish. But I'm just gonna go ahead and click deploy, and

**[08:28](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=508s)** I have a model that I wanted. I've...

**[08:37](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=517s)** Let me see. I was gonna just pick Qwen.

**[08:44](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=524s)** Works well. This is gonna download it from Hugging Face, and just expand the advanced options, and look for the max model length. And I'm gonna bump this up for the context window and leave everything else as the defaults.

**[09:02](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=542s)** But there's settings for Max LoRAs. Um, all of these configuration options get passed as, um,

**[09:11](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=551s)** as flags to the, uh, vllm serve. And

**[09:19](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=559s)** I'm gonna spin it up as an endpoint here.

**[09:25](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=565s)** So this might take a minute since... or two, since this is the very... I just created it. We've gotta initialize my workers. Let's check out.

**[09:35](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=575s)** So the default configuration here is it's gonna deploy on some H100s, and A100s are the backup here. I have my pricing. This is l- a fraction of a cent per second.

**[09:48](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=588s)** Um, like I mentioned before, that this is only going to be charged for while the worker is actually running and handling a request. Max workers is where I can bump this up if I want to have

**[10:02](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=602s)** my workload scale up, up to 15 workers at a time. And I can set, [smacks lips] um, some active workers, ones that I want always to be on, that I don't want, um, the container to ever spin down.

**[10:16](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=616s)** And I can save that. Okay, so how do I in- how does one interact with the serverless endpoint? Um,

**[10:27](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=627s)** this is just an API, uh, HTTP endpoint right here. Um, we provisioned this endpoint for you. You can send requests to this. Your customers can send requests to this.

**[10:37](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=637s)** If I just hit run, and I'm gonna add a few. Let's...

**[10:45](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=645s)** What should, what should we ask the LLM today? Does anyone...

**[10:52](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=652s)** Okay. How did... I'm, I'm [REDACTED:origin], so how did Big Ben get its name? I don't know.

**[11:02](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=662s)** Um, okay, while these requests are queued, let me check on our workers.

**[11:08](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=668s)** Okay. We have a handful that are in- initializing. Um, this is the containers being created. That's the model being downloaded, um, getting ready. And the ones that are running, they've already finished.

**[11:21](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=681s)** These are probably gonna be the ones who are gonna pick up those requests that we just added. I've got telemetry about, um...

**[11:30](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=690s)** It's blank right now, but the number of requests, execution time, delay time. So you have observability into how your endpoints are operating.

**[11:41](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=701s)** And let's see. Okay, it's already done. I've got a request back, and it sat in the queue for about 41 seconds. Um, that's going to be a l- little bit longer than all of the subsequent requests because of some of the cold start time that I talked about, like downloading the model, um, initializing the first container.

**[12:02](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=722s)** But, um, execution time, only about one and a half seconds. So yeah, that was probably less than five minutes to get s- started and get something deployed, um, on serverless from a Hub listing.

**[12:22](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=742s)** Does anyone have any questions? This is, this is a very short and sweet intro. Um, we have another session later today at 4:00, um, and that one is gonna be focused on our Python Flash, um, SDK.

**[12:36](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=756s)** And that one is going to be completely via the terminal. Um, and I'm gonna sh- walk you through how I can spin up, uh, and deploy my code on...

**[12:47](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=767s)** my code as a remote, remote function onto a GPU, um, and, uh, deploy in the end, and make it, like, a production-ready endpoint here as well.

**[13:04](https://www.youtube.com/watch?v=ILdE7FaAjVA&t=784s)** Okay. But that's all I got for today, so yeah. Thanks. Thanks for coming. [laughs] [audience applauds] [upbeat music]
