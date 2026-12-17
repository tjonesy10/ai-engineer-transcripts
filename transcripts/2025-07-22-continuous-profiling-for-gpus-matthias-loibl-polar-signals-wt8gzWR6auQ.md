---
title: "Continuous Profiling for GPUs — Matthias Loibl, Polar Signals"
video_id: "wt8gzWR6auQ"
url: "https://www.youtube.com/watch?v=wt8gzWR6auQ"
upload_date: "2025-07-22"
date_precision: "exact"
duration: "11:31"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1799
---

# Continuous Profiling for GPUs — Matthias Loibl, Polar Signals

[Watch on YouTube](https://www.youtube.com/watch?v=wt8gzWR6auQ) · uploaded 2025-07-22 · 11:31 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/wt8gzWR6auQ-maximize-gpu-efficiency-continuous-profiling-gpus))

## Transcript

**[00:00](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=0s)** [upbeat music] Great. Uh, thank you for, for coming.

**[00:17](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=17s)** Um, I'm gonna talk about maximizing GPU efficiency with continuous profiling for GPUs. Um, so what is profiling? Profiling is pretty much as old as programming. I think it was, like, firstly-- uh, first done in, like, the 1970s.

**[00:32](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=32s)** I think some IBM folks were, were trying to figure out what was happening on their computers back then. So it's been around basically forever in computer science. And, uh, what are we doing with profiling?

**[00:46](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=46s)** We are profiling, um, basically, uh, anything that, that we can to, [chuckles] to inform our, um, view of the world. We wanna see, like, the memory or CPU and GPU, um, time spent.

**[00:59](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=59s)** We want to see the usage of the individual instructions and the frequency and duration of these function calls. So, um, yeah, a lot of different approaches to profiling, but, um, yeah, it's generally speaking, super, super important to, to performance engineering.

**[01:16](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=76s)** So why would we do this? Uh, obviously to improve performance, and also we can save money. So if we, um, improve our, um, software by, like, ten percent, we might be able to just, like, turn off ten percent of our, like, servers and save a bunch of money, right?

**[01:32](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=92s)** Um, so that would be great. And, um, there are two different kinds of, of profiling typically, um, that, that we're seeing these days. So one is tracing profiling, um, and that is you record each and every e-event all the time constantly.

**[01:48](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=108s)** But, um, obviously, that's great for, like, getting, like, the best, uh, possible, uh, view onto the system, but it's, like, pretty high cost, um, and generates a lot of data, so it's, like, hard to, to do, uh, continuously.

**[02:05](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=125s)** And that is why we're, uh, doing sampled, uh, profiling. So what we do is basically we sample for a certain duration, like ten seconds, and we, uh, only sample a hundred times per second or, like, twenty times per second, et cetera.

**[02:19](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=139s)** Uh, you can tweak that, uh, how often do you wanna profile, um, and, and, and sample. So, like, a hundred times per second isn't that much for a CPU, and that's why you get, like, less than, like a percent overhead on, on the CPU and, like, only like four megabytes of overhead, uh, for the memory profiling.

**[02:38](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=158s)** Um, you will most definitely miss things, but if you do it always on, um, you will eventually see most of the relevant things, right? Like, one stack that executed once isn't, like, relevant to us anyway.

**[02:53](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=173s)** Like, we wanna see the, the big picture.

**[02:57](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=177s)** Um, so yeah, this is basically what we're, what, what we're doing. We, we see, like, the stacks on the left-hand side executing, and these are, like, the functions that are calling each other, and we are just, um, like twenty times per second or a hundred times per second, taking, taking note, um, on what exact, uh, stack we're

**[03:16](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=196s)** seeing on the CPU, um, or which stack is, like, allocating, uh, et cetera.

**[03:24](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=204s)** Yeah, and that allows us to, like, do it always on, do it in production. Um, your machine is not the production environment, so it is pretty important to be able to do this in production and actually see what's happening, uh, out there in the real world and do it with lo-- uh, low overhead.

**[03:42](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=222s)** And we are actually using, uh, Linux eBPF.

**[03:46](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=226s)** And because we're u-using something, um, that the kernel is doing, we, we don't even have to, uh, change any of your, uh, applications. That means, um, you start one thing and it will start, um, profiling all of your applications.

**[04:02](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=242s)** So you don't really have to instrument. Quickly about me. I'm Matthias Loibl, flew in from, uh, Berlin, Germany, and I'm the director of Polar Signals Cloud, and I'm also a maintainer of Prometheus, Prometheus Operator, Parca as the open source, uh, version of all of what I'm talking about today, and some other projects.

**[04:26](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=266s)** So, um, we are basically here for, like, GPUs, right? And we just earlier this year, uh, after, like, working on CPU and memory profiling for the last three or four years, um, started, um, a preview on GPU profiling.

**[04:43](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=283s)** So I'm gonna talk about this today and, uh, why, why we think it's pretty, pretty great. Um, as you can see in this, uh, screenshot, um, we're talking to NVIDIA NVML to get these metrics out of, uh, your GPU.

**[04:58](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=298s)** So we can see in the blue ch-- the blue line on top, we can see the overall utilization of the node, and then the orange, uh, line is one particular process on the GPU.

**[05:11](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=311s)** Um, so we can see-- Over here, we can see the process ID. So we see individual processes, but we also see the overall, uh, nodes utilization, um, further down the memory utilization and the clock speed, et cetera.

**[05:26](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=326s)** And that will kind of inform, um, where we wanna look at, um, the performance of our system, right? So sometimes we can see the utilization drop down, and that might be something that we wanna investigate to really make sure that we are using, uh, our GPUs to the fullest.

**[05:42](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=342s)** Uh, just couple of more metrics we are collecting. So there's, like, the power utilization, and the dashed line is the power limit, and then the temperature. Temperature sometimes is important because, like, eventually, if you're, like, always at, like, eighty degrees Celsius, you're, you're gonna get throttled, um, by the GPU, um, quite significantly.

**[06:03](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=363s)** And then obviously PCIe throughput Um, it's interesting, are you bound by the data you are transferring between CPU and GPU? Perfect. Yeah, so, uh, just to repeat, like, um, the negative one is, uh, receiving whereas the, um, positive ones are sending 10 megabytes per second, uh, through PCIe.

**[06:24](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=384s)** And then we can, uh, use all of those metrics to correlate from the CPU prof- uh, from the s- uh, GPU metrics to the CPU, um, profiles that we're storing.

**[06:34](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=394s)** So we're, like, collecting, like we have done the last f- three or four years, uh, using eBPF, those, uh, CPU stacks. Um, and we wanna, like, see what is happening on the CPU.

**[06:46](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=406s)** So in this case we might wanna look at a particular stack on, uh, CPU zero, um, right before the end because there was some activity, for example. So we can drag and drop and select a particular, uh, time range, and then we are presented vis- with a flame chart.

**[07:03](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=423s)** Um, and in the flame charts we can see what the CPU is doing while the GPU is not fully utilized. So in, in this case we're, we, we can see that, uh, Python is actually calling, um, eventually the, the CUDA, uh, functions further down.

**[07:21](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=441s)** Um, but oftentimes you, you will see that, like, the CPU is, um, pretty actively, uh, trying to load data and being busy that way and not, not, uh, keeping the GPU busy.

**[07:34](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=454s)** Um, if you are, um, using Python we can see it. If you're using Rust to integrate, uh, with CUDA, for example, um, that also works, but any compiled language is going to show up, uh, in those stack traces, and even some of the interpreted languages are going to show up, uh, like Ruby, Python, um, uh, JVM, et

**[07:53](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=473s)** cetera. So while there's a focus at this conference, um, that we're talking about GPUs here, it really works with, like, any language and, and any application. So web servers, databases, and vector databases for example, um, also are interested in improving their performance obviously.

**[08:13](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=493s)** Uh, something super exciting that we first, uh, uh, introduced this morning, so this is, like, um, super fresh, uh, and hot off the press, is GPU time profiling. So, um, as you heard, like, I, I was talking about, like, these CPU profiles, and we, we look how, how much, uh, time is spent on, uh, individual functions on

**[08:35](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=515s)** the CPU. But we are, like, more in- interested in, uh, GPU time spent, uh, by these functions. So here's, like, a small example of CUDA functions, and basically what we do is we tell the Linux kernel to, um...

**[08:52](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=532s)** Whenever there's a CUDA stack getting put on the, on the CPU, to tell us the start time of that, uh, function, and then eventually tell us the s- uh, time when that, uh, kernel terminates, and then we know the duration of how much time, uh, that particular kernel was spending on, on the GPU.

**[09:11](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=551s)** Um, and, and that's super interesting obviously because now we can actually see how much, uh, GPU time these individual, um, functions are taking on the GPU. And here's a bit m- more of a real [chuckles] world example.

**[09:26](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=566s)** So, um, at the top we can see, uh, uh, on the... Yeah, on the right-hand side we can see, like, the main function in Python, and then calling down into, uh, libcuda down here.

**[09:37](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=577s)** And the width of these, um, stacks that we're seeing is, like, the actual time that we had these functions, uh, take up in, in the GPU. So this is showing CPU and GPU?

**[09:50](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=590s)** Yeah, so this is, like, basically, um, the stack on the CPU- Like- ... down to here, and then the leaf of each stack is the function that was taking time on the GPU.

**[10:03](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=603s)** Okay. W- what do the colors mean? Uh, the colors are different, um,

**[10:09](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=609s)** binaries in this case that are running on your machine. So that's why, like, blue up here for example is, is Python, and then there's, like, some, some I think CUDA, uh, down here.

**[10:21](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=621s)** Yeah, great question. Uh, how do you get started? Because we, um, we run, uh, on Linux using eBPF. You have a binary that you can, that you can run, uh, using systemd or Docker works as well, but we also have a DaemonSet for Kubernetes.

**[10:39](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=639s)** Um, and you deploy that, you get the m- manifest YAML and give it a token. Um, and then some of our customers are already using it for CPU and memory profiling, and they're starting to also integrate, um, their platforms with our GPU profiling.

**[10:55](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=655s)** Uh, especially like Turbopuffer, um, are, are interested in, in improving their performance of their, uh, vector engine, right?

**[11:06](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=666s)** And that's really it. Um, please visit, visit our booth. Um, um, you get, um... The first 10 people get, like, to sign up for a consultation get two hours for free if you want to, and we can also do discounts for seed and Series A startups.

**[11:22](https://www.youtube.com/watch?v=wt8gzWR6auQ&t=682s)** And that's really it. Thank you so much. [outro music]
