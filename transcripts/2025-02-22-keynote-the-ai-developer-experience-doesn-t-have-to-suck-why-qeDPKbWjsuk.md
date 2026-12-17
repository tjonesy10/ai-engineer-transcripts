---
title: "Keynote: The AI developer experience doesn't have to suck – why and how we built Modal"
video_id: "qeDPKbWjsuk"
url: "https://www.youtube.com/watch?v=qeDPKbWjsuk"
upload_date: "2025-02-22"
date_precision: "exact"
duration: "21:38"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4191
---

# Keynote: The AI developer experience doesn't have to suck – why and how we built Modal

[Watch on YouTube](https://www.youtube.com/watch?v=qeDPKbWjsuk) · uploaded 2025-02-22 · 21:38 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/qeDPKbWjsuk-keynote-ai-developer-experience-doesnt-have-suck))

## Transcript

**[00:00](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=0s)** Hi, my name is Erik [REDACTED:username]. It's great to be here virtually. Uh, who am I? I am the CEO of a company called Modal. We are based here in New York.

**[00:10](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=10s)** Most of my background is in data, AI, machine learning, and in particular, I was at Spotify for many years and built a music recommendation system there. I did leave about 10 years ago and did all kinds of other stuff in between.

**[00:21](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=21s)** But started Modal about four or five years ago during the pandemic, and the mission I had at that point was to build an infrastructure platform for data, AI, machine learning in a way that takes all the-- that, that makes it fun again to write these applications.

**[00:40](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=40s)** To, to basically to, to deploy models, scale them out, run large-scale batch jobs, making it possible to focus on writing code and not have to deal with the infrastructure.

**[00:49](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=49s)** As it turned out, GenAI was a perfect use case for this. We just didn't know it at that time. Uh, Modal is very much focused on high code use cases.

**[00:57](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=57s)** What that means is we focus on people who wanna write their own code, in particular writing their own models, but also in many cases, using existing models in a way where you have-- wanna have control over the workflow or, or other thing.

**[01:08](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=68s)** And so you can think of us more as like Kubernetes or AWS Lambda in the sense that we can run arbitrary containers or arbitrary code. We do focus on Python right now, might add other languages in the future.

**[01:19](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=79s)** Unlike system like Kubernetes, we're fully managed, so we, we run all the infrastructure. We have a big pool of thousands of GPUs and CPUs, uh, but we let you run all kinds of applications in our cloud and, uh, this could really be anything.

**[01:35](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=95s)** In that sense, we're not an AI API. We don't have one model or ten models that we put behind an API doing next token prediction. You can really run anything, which puts a little bit more onus on the developer to, to build this thing, but it also makes this a lot more powerful.

**[01:50](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=110s)** In particular, when I think about platforms and how they make you productive and makes it fun to write code, a lot of my experience is that it comes down to fast feedback loops.

**[02:02](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=122s)** So in order to make engineers fast and make them more productive, you wanna have this like super fast feedback loop that let you iterate on code very quickly. I think cloud has been a phenomenal invention and lets us build things with, you know, far more powerful things, but it's arguably a step backwards in terms of developer experience.

**[02:19](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=139s)** And, and thinking a lot about this problem, what, what I realized was in order to solve this, we had to build our own system to start containers in the cloud very fast.

**[02:28](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=148s)** 'Cause if you can start containers in the cloud very fast, you can take code that r- that the user is building locally and execute in the cloud, maybe inside a custom image, running on a GPU, whatever, uh, and, and have that sort of fast feedback loop that you like when you run things c- locally.

**[02:43](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=163s)** Uh, as it turns out, solving container cold start in a distributed system is a very, very deep rabbit hole. We had to build our own scheduler, we had to build it all, all-- build our own file system, and, and many other things.

**[02:55](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=175s)** So we, we, we set out on a multi-year journey that we still haven't completed, building a lot of this very, very core, very foundational infrastructure. Modal today, you can think of it as two facets.

**[03:04](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=184s)** One is a big resource pool. We run thousands of GPUs, different types, H100s, A100s, L4s, T4s, you name it. And the only way to access those is through a Python SDK.

**[03:16](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=196s)** We might add other languages in the future, like I mentioned, but right now it's Python. And, and the reason we started with Python is obviously that Python is such a dominant language in AI, machine learning, and, and data applications.

**[03:28](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=208s)** One way to think about Modal is that it's a serverless framework that basically lets you take any Python function and turn that into serverless function. And so you do that by applying this decorator, as you can see in this code sample.

**[03:40](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=220s)** I'll show you a little bit more examples in a second. Uh, people use Modal for very large scale applications, but also small scale applications. The, the biggest use case is most likely GenAI inference.

**[03:52](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=232s)** Uh, we in particular have seen a lot of traction within Diffusion models. So for instance, AI-generated music, video, images, but also a lot of batch jobs, a lot of, for instance, processing very large scale medical images or doing computer vision on, on frames of videos.

**[04:12](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=252s)** Um, seeing a lot of traction in computational bio, things like protein folding, both things running on GPUs or, or but also CPUs. Of course, LLMs. You can't talk about GenAI without mentioning LLMs.

**[04:23](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=263s)** We have a lot of fine-tuning applications, batch embeddings, uh, of course inference as well. Uh, some of our customers, one customer I'm, um, I always think is incredibly cool is, is Suno.

**[04:35](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=275s)** They, uh, do AI-generated music, uh, and, and run a lot of their inference on Modal. Uh, but we have many other use cases for, for Modal. Uh, some running at very large scale, uh, doing all kinds of different, different applications.

**[04:50](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=290s)** Modal, it's a little bit abstract to talk about Modal without going into code, so I'm gonna do some live coding. Uh, so let's jump into a terminal, and I'll show you exactly-- uh, try to give you an idea of like what it looks like in code.

**[05:03](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=303s)** So let's look at a very, very basic Modal application. Uh, Modal, basically, one way to think about it is we take Python functions and turn them into things that run in the cloud.

**[05:14](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=314s)** Uh, there's a very simple function in it called square, which run- returns a square of a number and also prints some stuff to standard error. And this decorator that we apply, app.function,

**[05:25](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=325s)** takes that and turns that into a serverless function running in the cloud. And there's a few different ways to invoke this thing, but we have a little thing here that basically makes sure to trigger it from our laptop when we run it from the command line.

**[05:36](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=336s)** So we're gonna do that. So Modal has a little command line interface where basically it lets you run things interactively. And what happens when we run this thing is we take the code, we stick it in a container, we execute it in the cloud.

**[05:49](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=349s)** As it's executing, it streams the output back. And the whole point of this is like we wanna make it fast and feel like we're almost developing things locally. It's almost as fast as running things locally.

**[05:58](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=358s)** And this extends to things like, let's say you wanna edit this thing,

**[06:02](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=362s)** uh, and just, you know, print something else.

**[06:05](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=365s)** And in- instead of having to rebuild a container, push up the container to the cloud, download logs, et cetera, with this slow feedback loop, we just-- it just picks up the latest code, right, and rebuilds the container automatically and all these things, right?

**[06:17](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=377s)** And so while you're, like, building applications and rewriting code, you can always just run things in the cloud very, very fast. So far, this is, uh, just showcases like the sort of iteration speed, but also, let's, let's look at the power of Modal.

**[06:30](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=390s)** Like, what can you do with Modal? Like, what kinds of stuff can you... Can we get to scale? Can we run things on, on, on other types of hardware?

**[06:36](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=396s)** So let's, let's actually run this on an H100, and, and the way in Modal you do that is by saying just on the function decorator, you say gpu equals one G-- H100.

**[06:47](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=407s)** Uh, we have a bunch of other types, as I mentioned. We have A-A100s and T4s and all kinds of other ones. But let's run this on an A-H100, which is NVIDIA's flagship.

**[06:56](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=416s)** Um, and we can get access to an H100 in a couple of seconds. This is obviously not using the H100, uh, but we're running it in a container that has access to an H100.

**[07:07](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=427s)** So let's say we wanna actually access it. Now we need to probably install some software, right? So we might wanna install Torch in this case. Uh, and there's a few different ways you can do that in Modal.

**[07:17](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=437s)** You can give us a Dockerfile. You can also point to Docker image. But the easiest thing to do that is to basically define the entire compute environment in code.

**[07:26](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=446s)** So we're gonna define the con-con- the container image using Modal's Python SDK. So we're gonna say image equals modal.Image.debian_slim() as the base image, and we're gonna pip install torch.

**[07:39](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=459s)** And then we're gonna use this image on this function, and we're gonna import torch. And just to show that it works, we're gonna print

**[07:47](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=467s)** torch.cuda.getdevice_name(). And hopefully this works when I run this. We'll delete this line. And when I run this thing, hopefully it will print something like we're running on an H100.

**[08:00](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=480s)** And, um, as you can see, it's still very fast, but slightly slower this time, uh, because loading Torch takes a little bit of extra overhead. And we'll talk about in a second what we've done to, to reduce that overhead, but, but it takes maybe about a second to initialize Torch.

**[08:17](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=497s)** Uh, okay, cool. So now we can run stuff on H-H100s. Let's try to run things on a lot of H100s. Uh, and so let's try to scale things out a little bit.

**[08:27](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=507s)** Uh, in Modal, any function can... You can map over any function in Modal just in code. So instead of calling just a single function invocation, we're gonna fan out and do a thousand, or maybe let's do ten thousand function invocation.

**[08:40](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=520s)** And you can do this in code by just saying we're gonna map over five thousand. I said ten thousand, actually, so let's do that. And we're gonna unpack the, the iterator, and let's, um, print x just to show some progress.

**[08:57](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=537s)** And what Modal does when you fan out is that it's gonna spin up as many containers as possible. And so you can see we're already running five containers, six containers, eight containers.

**[09:08](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=548s)** Uh, it makes it very easy to, to fan out and start, you know, even hundreds of containers or even thousands of containers running on GPUs. If we keep this running for several minutes, we can easily scale up to very large, um, number.

**[09:21](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=561s)** Um, so this gives you basically the ability to take something like, you know, that needs a lot of compute and, you know, something like a, a batch job and fan out, spin up thousands of containers, parallelize over it, and, and get results much faster.

**[09:37](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=577s)** Uh, we're gonna s- take a look at the

**[09:40](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=580s)** UI for a second. Uh, Modal also has a UI, uh, that you can access if you go to the, uh, website. Uh, the, the URL is printed in the console.

**[09:52](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=592s)** So let's take a look at that. Uh, so we can see the app details in our UI. There's all kinds of interesting things here. Modal has a pretty rich UI that lets you see container metrics, logs, uh, lets you set up users, and many other things.

**[10:08](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=608s)** Uh, so if you zoom in, for instance, on the number of containers, we can see here we spun up eighteen containers at peak. As I mentioned, if we had kept going, we would reach a much larger number.

**[10:17](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=617s)** Uh, we got up to eighteen containers at this point. Can look at the CPU utilization, GPU, et cetera. Um, could look at GPU temperature, thirty-three Celsius. Uh, even the, the watt consumption.

**[10:30](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=630s)** So there's a lot, a lot of other things here. We can look at app logs and many other things. Um,

**[10:36](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=636s)** okay, let's switch back to the terminal for a second and see some other stuff. There's a lot of stuff, so I'm not gonna go into every single possibility of how to use Modal.

**[10:48](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=648s)** But one thing I didn't show that I think is interesting and very valuable is you can also deploy these things. So, so far we only showed how to run things interactively, which means we have sort of, you know, we run things from our laptop.

**[11:00](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=660s)** But if I take this code and deploy this using modal deploy,

**[11:06](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=666s)** uh, we get this persistent endpoint. And what's nice about that is now we have this thing we can call from any other context in Python. And I'm just gonna show this using my REPL.

**[11:16](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=676s)** If we import modal, and if we do lookup like this,

**[11:22](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=682s)** uh, we get this handle to this remote function. So let's call this, and the first time we're gonna call it, we're gonna have incur a cold start. So it's gonna take a couple seconds 'cause the container has to start up.

**[11:32](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=692s)** And remember, we're, we're importing torch, and we're running this on an H100, so it takes a little bit of extra time. The container keeps running for a few, for, for, for sixty seconds by default, and then it shuts down.

**[11:41](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=701s)** So the... Now it's actually idle. So if we call this again, typically it'll be a little bit faster. And, uh, we're obviously, you know, wasting an enormous amount of, uh, FLOPS using a GPU to calculate the square root of a number.

**[11:53](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=713s)** Uh, but, but this showcases, you know, how you can easily take things and deploy it, uh, even on very powerful hardware and, uh, and build these serverless endpoints. For instance, doing inference and, and, you know...

**[12:04](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=724s)** And Modal handles all the scaling. So when you invoke this function multiple times, we'll just scale up using more and more containers and shut down. Um- And many other things you can do with Modal.

**[12:14](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=734s)** You can, uh, set up distributed file systems that you can mount to each container, so you can, like, exchange information using the file system. You can s-set up web endpoints, you can set up cron jobs, and many other things.

**[12:27](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=747s)** Uh, so this hopefully gives you a little bit more of an idea of, like, what Modal looks like from an engineering perspective. Like, what does it look like when you're interacting through code with Modal?

**[12:36](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=756s)** Let's talk a bit about how Modal works under the hood. And as I mentioned, Modal, in order to deliver on this developer experience that I always wanted to have, we had to go down this very deep rabbit hole and build a lot of custom infrastructure ourself, and that's the only way we felt that we can make it

**[12:52](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=772s)** fast enough. We couldn't use Kubernetes, we couldn't use Docker, so we had to build a lot of this stuff ourselves. And it should be pointed out we're standing on shoulders of giants here.

**[13:01](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=781s)** Uh, we're using a fantastic container runtime called gVisor, uh, that gives us isolation, but we had to build a lot of stuff around it. Uh, we had to build our own scheduler and many other things, but we're obviously using a lot of the existing things in Linux and, and other systems, and we're using fantastic cloud tools as

**[13:18](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=798s)** well. Uh, in order to deliver the developer experience that we wanted to, as I mentioned, and the feedback loop that we wanted too, we had to figure out container cold start.

**[13:27](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=807s)** And container cold start, starting containers fast in a distributed system is a hard problem. So let's talk about what containers are to start with. Containers are, and this is my super crude, unfair generalization of what a container is or a container image, it's basically two things.

**[13:44](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=824s)** It's a root file system, so that's like the slash that you have in, in Linux that contains all the data on your drive. And then it's a bunch of stuff to iso-isolate processes so they can't tamper with each other.

**[13:56](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=836s)** Uh, there are many inefficiencies with how container images are stored and how container images are transferred. In particular, one of the issues is that there's a lot of junk.

**[14:08](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=848s)** There's a lot of stuff we're never gonna read. Like, many container images has Perl installed by default, man pages, locale information, time zone information for Uzbekistan. You're never gonna read this stuff, so we're sending all this data back and forth and, and, and the, the core thing here is we wanna start containers on a remote file, on

**[14:25](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=865s)** a remote worker very fast. We wanna minimize the amount of data that has to be transferred. We wanna do as little as possible. The other inefficiency is that there's a lot of redundancy in this.

**[14:35](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=875s)** Uh, a lot of the files that are being transferred back and forth are actually the same files. So if you grab just, like, three very different, uh, container images like I did in this case, and you look at the files, it actually turns out to be mostly the same files to a very large extent.

**[14:49](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=889s)** So with those two tricks, with those two observations, there's a number of tricks we can do and, and we... So we built what's called a content-addressed storage. And this is not a new invention.

**[14:59](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=899s)** This is not something we came up with, but it's rarely used in production systems. Notably, AWS Lambda actually uses the same technique. And the idea is that instead of storing the images directly, we store the images, the container images, as just a bunch of metadata that points to blobs.

**[15:18](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=918s)** And for each blob, we compute a checksum or a hash value, and then we use that to deduplicate all the blobs, 'cause there's an enormous amount of redundancy in these blobs.

**[15:29](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=929s)** And this means the container images themselves are actually just little pieces of metadata, and in many cases, we can cache a very large percentage of the container images, and we can also avoid pulling data that we, we're not gonna need by lazy loading a lot of the data on access.

**[15:49](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=949s)** Uh, this is tricky because container cold start, in particular with Python, is very latency sensitive because we end up doing a lot of very sequential file accesses. So in many cases, when a container starts up in Modal or, or in any, in Python in any case, uh, it requires reading every single module, every single Python module, which

**[16:12](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=972s)** is many, in many cases it ends up being several thousand Python modules. Each one of them requires accessing the file system, and so what we can't allow is that to take several milliseconds, 'cause if you're doing something that takes several milliseconds and you're doing it a thousand times, it ends up taking several seconds, and we wanna avoid

**[16:31](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=991s)** that. So there's a lot of tricks that we have to do in order to basically get this down below a second. We do a lot of prefetching. We do a lot of task tracing.

**[16:40](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=1000s)** We look at, you know, historical runs and see what types of files was accessed last time it ran. And then building these containers is, is obviously also another whole challenge.

**[16:51](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=1011s)** We, we basically built our own container image builders. Uh, another technique that we're also more recently started leveraging is we can snapshot the CPU memory. So we talked about how we snapshot the container images, and we, we, we, we cache a lot of the data, which means, like, when you're loading it, you don't have to fetch a

**[17:09](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=1029s)** lot of data. But what if we can avoid loading the data in the first place? What if we can just, like, revert to the, the memory state, the CPU memory, the RAM of, of, uh, a container?

**[17:20](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=1040s)** And as it turns out, gVisor actually supports this, and that's another way that arguably supersedes a lot of the previous stuff. Uh, in practice, they end up kind of both reinforcing this, this container cold start.

**[17:31](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=1051s)** But this lets us cut down even more dramatically, uh, th-things like Stable Diffusion we can now start in, in a couple of seconds, even though it involves loading very, very large, uh, model weights like, you know, five or 10 gigabytes.

**[17:44](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=1064s)** Uh, we're also looking at GPU snapshotting, which will make things even more, even faster, which is very exciting. Um, and so doing all these things, you know, owning the entire stack, owning the file system, you know, building a storage system.

**[18:00](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=1080s)** I didn't talk about the storage system. We, we basically use R2, and we run in many different regions, and so we use both the CDN and the, the, the R2.

**[18:08](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=1088s)** And, and, and so all these optimizations together means we- Kind of solved the problem of container cold start. And let's remember, what it-- why did we originally set out to start this thing is because we wanted to deliver good developer experience.

**[18:24](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=1104s)** As it turns out, it's good for other things too. So container cold start is also good because it enables serverless. So what does serverless mean? Uh, it means a lot of different things.

**[18:35](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=1115s)** I think part of l- why sometimes I avoid the term serverless is that it has so many different definitions. But the, the promise of serverless was always don't provision more than you actually need.

**[18:46](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=1126s)** Just, just, you know, only ch- pay for capacity you're actually using. And so especially with GPUs, which are very expensive, as it turns out, you can pack-- take a lot of different users, pull them together, and give people dynamically the resources they need and get dramatically better utilization.

**[19:09](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=1149s)** And so that in turn means we can get lower cost. It means there's no capacity planning. It, it also, because we can pool a lot of these users, the, the variance, the, the total variance goes down, the relative variance, uh, which means we can run a much more predictable set of, of resource pools, uh, the, the total

**[19:28](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=1168s)** capacity that we run. Uh, which is another problem, by the way. So we need to run thousands of GPUs. We use a lot of different cloud vendors. We use a lot of different regions.

**[19:37](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=1177s)** We scale up and down continuously. Uh, in fact, we actually end up solving a mixed integer programming problem to, to do this, uh, minimizing the total cost spend. Uh, and, and this is some of the stuff we have to do for, for our customers so they don't have to think about it.

**[19:51](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=1191s)** So through Modal, you can come in, you can request 100 GPUs. Under the hood, there's enormous amount of work that we had to put in in order to get the capacity somewhere in the world, uh, you know, spinning up GPUs if needed.

**[20:04](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=1204s)** Uh, but in many cases, it happens instantaneously because we can maintain a buffer that makes it very fast to get access to these compute resources for any customer. Um, this was very technical, but just to kind of go back and look at a high level again, uh, why do people like Modal?

**[20:21](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=1221s)** People pick Modal in-- because they can run their own code. We're not an AI API, so to speak. You can run almost anything with Modal. Uh, we make it possible to iterate very quickly.

**[20:32](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=1232s)** We're fully usage based. So when you run things in Modal, you only pay for the time the containers are actually active. You have to never think about capacity. You don't have to, you know, go out and buy, you know, hundreds of GPUs or thousands of GPUs.

**[20:45](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=1245s)** We can get you that within, you know, seconds or at least minutes. Uh, so there's a lot of things, the sort of burden of infrastructure, building your own internal platform, setting up Kubernetes, setting up, you know, Docker and all these things.

**[20:57](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=1257s)** You don't have to think about this with Modal.

**[21:00](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=1260s)** Um, how do you try Modal? It's actually very simple. Uh, you go to your terminal and you do pip install modal. The, the Python client automatically, you know, configures itself to connect to, uh, Modal, and you can immediately start running stuff because we give everyone $30 a month, uh, per, per month of free credits.

**[21:17](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=1277s)** If you are a startup, uh, we can give you up to $50,000 in credits in order for you to get started.

**[21:25](https://www.youtube.com/watch?v=qeDPKbWjsuk&t=1285s)** Thank you, and I really hope you enjoyed this. And if you have any questions, feel free to reach out, [REDACTED:email_address]. Uh, you can also follow me on Twitter, [REDACTED:username], or check out my blog, erikbern.com.
