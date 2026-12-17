---
title: "Insights from Snorkel AI running Azure AI Infrastructure: Humza Iqbal and Lachlan Ainley"
video_id: "LJa1SjCkYas"
url: "https://www.youtube.com/watch?v=LJa1SjCkYas"
upload_date: "2025-02-08"
date_precision: "exact"
duration: "20:46"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3695
---

# Insights from Snorkel AI running Azure AI Infrastructure: Humza Iqbal and Lachlan Ainley

[Watch on YouTube](https://www.youtube.com/watch?v=LJa1SjCkYas) · uploaded 2025-02-08 · 20:46 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/LJa1SjCkYas-insights-from-snorkel-ai-running-azure-ai))

## Transcript

**[00:00](https://www.youtube.com/watch?v=LJa1SjCkYas&t=0s)** [on-hold music] Hey, everyone. Thanks so much for coming. I'm Humza.

**[00:16](https://www.youtube.com/watch?v=LJa1SjCkYas&t=16s)** I'm an applied research scientist at Snorkel on the, uh, computer vision team, uh, working on fine-tuning, you know, foundation models for enterprise use cases.

**[00:26](https://www.youtube.com/watch?v=LJa1SjCkYas&t=26s)** Thanks, Humza. Um, I like the ears. Uh-

**[00:30](https://www.youtube.com/watch?v=LJa1SjCkYas&t=30s)** Thank you. [chuckles]

**[00:32](https://www.youtube.com/watch?v=LJa1SjCkYas&t=32s)** Why don't you start out by telling the folks a little bit about, uh, Snorkel and what you do there? It's a, it's an interesting name. Any, any relation to, like, AI for scuba diving or anything like that?

**[00:43](https://www.youtube.com/watch?v=LJa1SjCkYas&t=43s)** Uh, well, hot tubs actually, because snorkel.com, once I joined the company, I learned it was a hot tub company. But no, actually, we don't do anything for scuba diving or hot tubbing.

**[00:54](https://www.youtube.com/watch?v=LJa1SjCkYas&t=54s)** Um, and to give a little bit of context, the main problem that we're trying to solve is, like, you know, data development for the enterprise. So, uh, what-- one key thing that I kinda wanna take note of is the fact that, you know, out-of-the-box LLMs rarely meet enterprise quality, latency, and cr-cost requirements.

**[01:12](https://www.youtube.com/watch?v=LJa1SjCkYas&t=72s)** You know, to give some context, our customers are, like, Fortune 500 companies, like banks, insurance companies, places like that. And for them to deploy their models, they really need them to be very reliable and very accurate.

**[01:24](https://www.youtube.com/watch?v=LJa1SjCkYas&t=84s)** And off-the-shelf models like Claude or GPT-4 or, or Gemini may get you part of the way there, but they, but they don't h-have that, you know, final mile that really, you know, says, "Yes, we can, like, deploy these completely."

**[01:38](https://www.youtube.com/watch?v=LJa1SjCkYas&t=98s)** So what we focus on is developing data to fine-tune these models to get them there.

**[01:44](https://www.youtube.com/watch?v=LJa1SjCkYas&t=104s)** So Humza, this, this makes sense, but, um, why is it hard? What, what, what's the challenge in addressing this issue?

**[01:52](https://www.youtube.com/watch?v=LJa1SjCkYas&t=112s)** Yeah. So, uh, data development is fundamentally challenging, and there's a few key reasons for that. One is that, you know, RAG is just a starting point. You know, you guys may have heard of, like, you know, using, like, RAG to h-hook up, like, you know, enterprise knowledge databases to these models and get them to help give what,

**[02:10](https://www.youtube.com/watch?v=LJa1SjCkYas&t=130s)** you know, these models were not pre-trained on. And I don't wanna rag on it. It's great and all, but it's just a starting point. You know, it won't get you all the way there.

**[02:20](https://www.youtube.com/watch?v=LJa1SjCkYas&t=140s)** And, you know, quality in your data is absolutely key. Um, and finding and maintaining the right data is critical, um, because, you know, a lot of times, you know, the common instruction tuning datasets may be very big, but they don't contain exactly the information that you need.

**[02:36](https://www.youtube.com/watch?v=LJa1SjCkYas&t=156s)** Like, if you're training specifically on, I don't know, a specific type of bank policy or a specific type of policy for certain industries, you need that very key slice of information to be able to really, um, improve these models.

**[02:53](https://www.youtube.com/watch?v=LJa1SjCkYas&t=173s)** So I think folks have a good understanding of what you guys do and, and why you do it. Why don't you talk a little bit about what Snorkel is and, and what you're famous for besides the interesting name?

**[03:05](https://www.youtube.com/watch?v=LJa1SjCkYas&t=185s)** Yeah. So, uh, Snorkel pioneered data development, uh, for LLMs, and we're trusted by, you know, many different companies. We've worked with lots of companies in, like, you know, the Fortune 500 and all that.

**[03:16](https://www.youtube.com/watch?v=LJa1SjCkYas&t=196s)** Um, we were spun up out of the Stanford AI Lab quite a while ago and have a lot, like, you know, a decade of experience in, like, data development 'cause it's key to, like, you know, many aspects of ML, and we've published many papers in, you know, a lot of hot fields like prompting, RAG, architectures, and so

**[03:32](https://www.youtube.com/watch?v=LJa1SjCkYas&t=212s)** on.

**[03:33](https://www.youtube.com/watch?v=LJa1SjCkYas&t=213s)** Okay. Nice. Um, I think we're gonna switch, uh, context here for a bit and talk a little bit about the specific research projects-

**[03:43](https://www.youtube.com/watch?v=LJa1SjCkYas&t=223s)** Mm-hmm

**[03:43](https://www.youtube.com/watch?v=LJa1SjCkYas&t=223s)** ... you, you guys are focused on. Um, you guys take a research-first culture.

**[03:48](https://www.youtube.com/watch?v=LJa1SjCkYas&t=228s)** Yep.

**[03:48](https://www.youtube.com/watch?v=LJa1SjCkYas&t=228s)** Why don't you explain a little bit about that and, and, and the projects?

**[03:53](https://www.youtube.com/watch?v=LJa1SjCkYas&t=233s)** Yeah. Thanks, Lachlan. So, uh, first I kinda wanna talk a little bit about our research focus overall. Uh, so really what we-- the core question we try to answer is: How can enterprises best develop their data for custom AI models?

**[04:06](https://www.youtube.com/watch?v=LJa1SjCkYas&t=246s)** Um, you know, so we ha-- there are a few different directions we wanna pursue overall. One is keeping SMEs in the loop while maximizing the value of their time.

**[04:15](https://www.youtube.com/watch?v=LJa1SjCkYas&t=255s)** Um, you know, because again, like, for a lot of these industries, we need the subject-matter experts that know the key details in order to be able to, um, you know, provide feedback to models and help them be able to improve.

**[04:27](https://www.youtube.com/watch?v=LJa1SjCkYas&t=267s)** Um, the second is, you know, make data development programmatic, scalable, and auditable. Uh, because, you know, while we do need SMEs, at the same time, we also need to make things scalable in a way that solely manual intervention isn't.

**[04:42](https://www.youtube.com/watch?v=LJa1SjCkYas&t=282s)** So it's really being able to combine those two things together that make, make this important. And the third is continuous evaluation with domain-specific dynamic benchmarks. Um, you know, I'm sure you all have seen things like LMSYS or whatnot, and it's pretty good to see, you know, a general understanding of where a lot of these LLMs fall in

**[05:02](https://www.youtube.com/watch?v=LJa1SjCkYas&t=302s)** terms of their ability to do things. But for specific industries, you need specific benchmarks to say, "How good is it at this?" Like, you know, uh, a bank isn't going to care about how, how well these LLMs do at, say, grade school math, right?

**[05:17](https://www.youtube.com/watch?v=LJa1SjCkYas&t=317s)** So there's that. And I wanna go into a little bit more detail and talk about some active research projects we're working on right now. One is fine-grained evaluation and looking at, you know, where evaluation for these models is broken.

**[05:32](https://www.youtube.com/watch?v=LJa1SjCkYas&t=332s)** One particular area is, you know, in long context models. Um, you know, you guys may have seen things like the needle in the haystack test, where you take a bunch of, like, Paul Graham essays and insert some sentence and see how well it can find that.

**[05:45](https://www.youtube.com/watch?v=LJa1SjCkYas&t=345s)** But, you know, we-- one thing we found is that, again, that, that doesn't necessarily give a, a proper sense of how these models handle long context in other domains.

**[05:54](https://www.youtube.com/watch?v=LJa1SjCkYas&t=354s)** And, you know, really, again, breaking everything down domain by domain is super critical. So, you know, fi-figuring out how can we improve long context overall.

**[06:04](https://www.youtube.com/watch?v=LJa1SjCkYas&t=364s)** Um, another key area is enterprise alignment. Um, you know, making sure that these LLMs comply with, you know, company goals, regulations and all that. You know, we don't want our LLMs to be committing any career-limiting moves while outputting text.

**[06:18](https://www.youtube.com/watch?v=LJa1SjCkYas&t=378s)** Um, and another area which is particularly near and dear to me 'cause I work on it actively is multimodal alignment. Um, we find that, you know, these models trained on public data, you know, underperform in like, you know, specific domains.

**[06:31](https://www.youtube.com/watch?v=LJa1SjCkYas&t=391s)** And one area we're working on is using these large vision language models or LVLMs to be able to generate synthetic data without manual annotation to be able to train, you know, downstream models.

**[06:42](https://www.youtube.com/watch?v=LJa1SjCkYas&t=402s)** So kind of being able to really have this flywheel of going from like da- specific data generation in the loop to, um, model training is something that we're very excited about.

**[06:53](https://www.youtube.com/watch?v=LJa1SjCkYas&t=413s)** That's great, uh, Humza. We, we-- we're excited that a lot of these projects are happening on Azure's AI infrastructure. Obviously as well, um, I think if, if you forward the slides a little bit, um, I think, you know, you went through an experience with Azure, uh, getting on board and r-running these projects.

**[07:15](https://www.youtube.com/watch?v=LJa1SjCkYas&t=435s)** I think people are really interested to maybe understand, um, what are the best practices you had working with our infrastructure, some of the, um,

**[07:25](https://www.youtube.com/watch?v=LJa1SjCkYas&t=445s)** uh, pitfalls and, and the benefits as well? Um, you know, uh, this one's my slide. I, I, uh, I think the way we think about infrastructure that's supporting this wave of AI, it's really about optimizing it in every sense possible for, um, for the different AI applications and use.

**[07:46](https://www.youtube.com/watch?v=LJa1SjCkYas&t=466s)** You know, we look at everything from our Azure data centers. We have over three hundred worldwide. The CPU or the host, so combining our virtual machines with the right, uh, CPUs, um, and offering the right throughput.

**[08:00](https://www.youtube.com/watch?v=LJa1SjCkYas&t=480s)** Uh, the accelerator, um, we use a diversity of, of accelerators from AMD, NVIDIA, and our own first-party silicon, as well with the Maia, uh, with the Maia chip. We have topologies that, you know, optimize that I/O between the different layers and obviously the, the networking, um, throughput as well.

**[08:21](https://www.youtube.com/watch?v=LJa1SjCkYas&t=501s)** So it's really about making sure that we can take the best of breed at what we do at a supercomputing scale, uh, and deliver that back to the customer so we have a real cycle around, um, you know, learning from working with organizations like OpenAI, Mistral, and others that have trained their models on Azure's infrastructure, and then

**[08:42](https://www.youtube.com/watch?v=LJa1SjCkYas&t=522s)** being able to democratize that and deliver it back to, to customers as well. And so, uh, Humza, with that, um, why don't you share a little bit more about what exactly you guys did on, on Azure?

**[08:56](https://www.youtube.com/watch?v=LJa1SjCkYas&t=536s)** Uh, yeah. So, so first we'll, uh, we'll actually talk a little bit about how we do distributed training in general with Azure. So we, so we have a stack, you know, um, and so on the ML framework side, you know, we use PyTorch, you know, pretty standard framework.

**[09:10](https://www.youtube.com/watch?v=LJa1SjCkYas&t=550s)** Um, we also use a library called Horovod, which handles multi-node communication. So if we have like multiple Azure VMs, how do they communicate with each other? Um, it allow, it allows for faster communication across nodes.

**[09:22](https://www.youtube.com/watch?v=LJa1SjCkYas&t=562s)** And on the underlying, you know, hardware layer, you know, we use a bunch of Azure VMs. They could be like A100s or H100s, and the- they're all, you know, we connect to them.

**[09:33](https://www.youtube.com/watch?v=LJa1SjCkYas&t=573s)** We use Horovod to connect to them and send gradients through for distributed training, and they all read and write to a single network file system or NFS. You can basically think of an NFS as being a shared file system that every machine has access to as if it were a local file system, which makes it very seamless

**[09:49](https://www.youtube.com/watch?v=LJa1SjCkYas&t=589s)** to read data or write checkpoints for models.

**[09:53](https://www.youtube.com/watch?v=LJa1SjCkYas&t=593s)** Um, so that's kind of our overall, um, infra stack.

**[10:00](https://www.youtube.com/watch?v=LJa1SjCkYas&t=600s)** And what about running on, on Azure? Um, you guys had some specific workloads that, that you were covering.

**[10:08](https://www.youtube.com/watch?v=LJa1SjCkYas&t=608s)** Yeah. Um, so we've run a number of projects on Azure, um, and we've run them on different sizes from like, you know, one node to dozens of nodes. So, you know, we've run like DPO-aligned models, uh, with a bunch of instruction response pr-preference datasets.

**[10:22](https://www.youtube.com/watch?v=LJa1SjCkYas&t=622s)** Um, we've run like, you know, s- preference optimization techniques and, and using-- and the things we've did that have used the most compute have been large-scale distributed training jobs, um, for multimodal training and inference, um, you know, with like dozens of GPUs.

**[10:37](https://www.youtube.com/watch?v=LJa1SjCkYas&t=637s)** Um, so yeah, these are the kinds of workloads that we've run.

**[10:43](https://www.youtube.com/watch?v=LJa1SjCkYas&t=643s)** Fantastic. Um, the... I think, um, you had some lessons learned throughout as well. It wasn't, you know, I think it's not always smooth sailing with these types of jobs.

**[10:56](https://www.youtube.com/watch?v=LJa1SjCkYas&t=656s)** So, um, any, any best practices, traps for young players, uh, out there in terms of, uh, your experience?

**[11:05](https://www.youtube.com/watch?v=LJa1SjCkYas&t=665s)** Yeah, absolutely. Um, so there's a number of key architectural considerations to keep in mind. One is having enough nodes to support, you know, your ideal batch size. So on the CV side, you know, when I was training like, you know, let's say like CLIP-based models, one thing I learned is that, you know, you want, you-- we want

**[11:22](https://www.youtube.com/watch?v=LJa1SjCkYas&t=682s)** enough nodes to have a certain batch size, but we also didn't want too many such that we would either fall into the trap of having too large a batch size or underutilizing whichever nodes we were using.

**[11:34](https://www.youtube.com/watch?v=LJa1SjCkYas&t=694s)** So getting that balance right was pretty important. Another thing is networking bottlenecks. We w- we want to make sure all of our data and nodes are close together. Like, you know, imagine if, for example, you had your, um, a bunch of your, your data in like US West, and maybe you had your nodes in like, you know,

**[11:51](https://www.youtube.com/watch?v=LJa1SjCkYas&t=711s)** um, Asia or something like that, right? You know, that's like a simple example, but bottom line is networking communication is pretty important, and you wanna make sure that, you know, when you're sending this data across, that's not going to be a bottleneck when you-- 'cause if you're training, one thing that'll happen is when you send gradients to

**[12:07](https://www.youtube.com/watch?v=LJa1SjCkYas&t=727s)** different copies of the model, that could be a bottleneck there. Another bottleneck could be data reading, um, because recall that, you know, while your model is training and you're doing your forward and backward propagations, um, asynchronously, you're loading in data to be fed to the model.

**[12:23](https://www.youtube.com/watch?v=LJa1SjCkYas&t=743s)** Um- And so this is where the NFS read speed is absolutely critical. Um, if your NFS is not reading in your data fast enough, then you could be bottlenecked waiting for data to be processed, and your model isn't actually crunching.

**[12:36](https://www.youtube.com/watch?v=LJa1SjCkYas&t=756s)** Um, and, you know, one key, key takeaway for both of these is make sure your GPU uti-utilization is good. nvidia-smi is your best friend here. If you see your GPU utilization being low, you know, don't be afraid to look into why, and, you know, you can, you know, do different things to debug.

**[12:52](https://www.youtube.com/watch?v=LJa1SjCkYas&t=772s)** Like, if it's multi-node, for example, then, you know, you can test networking and stuff like that. If it's on a single node, that likely means it's a data loading issue.

**[13:00](https://www.youtube.com/watch?v=LJa1SjCkYas&t=780s)** So there's lots of different way, ways and tools that you can use to step into these things. And, you know, don't underestimate the basics of, like, reliability, flexibility, and manageability.

**[13:10](https://www.youtube.com/watch?v=LJa1SjCkYas&t=790s)** So, you know, one thing that we were-- we really cared about as a team is we wanted to make sure that our data distrib-- That, you know, when we were training experiments, right, we were, like, you know, going through...

**[13:20](https://www.youtube.com/watch?v=LJa1SjCkYas&t=800s)** Sometimes we needed all the nodes, sometimes we needed very few, and, you know, being able to work with instances that gave us that flexibility over a long period of time is very important.

**[13:30](https://www.youtube.com/watch?v=LJa1SjCkYas&t=810s)** You know, when we were shopping around, some cloud providers only let us use compute for a fixed amount of time, like maybe, say, a month or two months, and, you know, as a trade-off, we'd have a bunch of compute.

**[13:40](https://www.youtube.com/watch?v=LJa1SjCkYas&t=820s)** But that didn't really work for us because we weren't in it for training a model for some fixed amount of time. We wanted something where we could go on and off for a longer period of time.

**[13:53](https://www.youtube.com/watch?v=LJa1SjCkYas&t=833s)** That's, that's great insight, Humza. I, I think, um, also we, we talked about some of the advantages of using Azure, which, um, would be great if you could shamelessly plug that for Azure as well.

**[14:05](https://www.youtube.com/watch?v=LJa1SjCkYas&t=845s)** Yeah, happy to. So, you know, one was availability. You know, the Azure VMs were, were dedicated and allowed us to adjust our capacity on demand. Um, the reliability was pretty good.

**[14:15](https://www.youtube.com/watch?v=LJa1SjCkYas&t=855s)** It was consistently dependable with, like, no real issues. You know, NFS throughput was also quite good. You know, um, again, right, like, you know, if your NFS is bad, then that means that, you know, you're not reading in data fast enough or, for example, being able to dynamically change the size of your NFS if, let's say, for

**[14:33](https://www.youtube.com/watch?v=LJa1SjCkYas&t=873s)** example, you need more or less capacity. If you, if you need more because you suddenly have more data than you realized you had before, then you need to be able to tell it that.

**[14:40](https://www.youtube.com/watch?v=LJa1SjCkYas&t=880s)** At the same time, if you realize that, you know, your, your NFS is over-provisioned, you don't wanna be, you know, overpaying on Azure bills. Um, though I'm sure Lachlan wouldn't mind that.

**[14:49](https://www.youtube.com/watch?v=LJa1SjCkYas&t=889s)** But, uh, and, you know, the ease of use is very important, you know. Clear documentation and straightforward process, you know. Like, as the guy that set up Azure for my team, I really didn't like it if other people needed to bug me, and thankfully, once I got things working, it just worked, and I did not need to

**[15:06](https://www.youtube.com/watch?v=LJa1SjCkYas&t=906s)** be paged, so that is very important.

**[15:10](https://www.youtube.com/watch?v=LJa1SjCkYas&t=910s)** That's really good to hear, Humza. Um, yeah, I, I think, like, you know, uh, this is fantastic, and, and I think you had some specific data points. Uh, you guys recently went through a process to go from the A100s through to the H100s or the VMs leveraging those.

**[15:30](https://www.youtube.com/watch?v=LJa1SjCkYas&t=930s)** Um, can you share a bit of insight around what you observed with that experience?

**[15:34](https://www.youtube.com/watch?v=LJa1SjCkYas&t=934s)** Yeah. Um, so the key takeaway is that H100s are really good. Um, one thing we wanted to do when we were doing this was do a cost analysis and see, okay, for a given number of H100s and a given number of A100s that cost the same amount, what kind of training and inference are we getting?

**[15:50](https://www.youtube.com/watch?v=LJa1SjCkYas&t=950s)** And so here you can see we're comparing two H100s to four A100s because that's what works out about the same cost-wise. And we're doing better on both training and inference, um, which means that we're doing better per dollar just by switching here.

**[16:04](https://www.youtube.com/watch?v=LJa1SjCkYas&t=964s)** And, you know, one t-- There are a couple key points I really wanna emphasize here. One is that, um, you know, it's really nice when you just have a very simple plug-and-play change that works.

**[16:15](https://www.youtube.com/watch?v=LJa1SjCkYas&t=975s)** You know, there's a lot of ongoing work to optimize, you know, you know, especially, like, things like inference, for example, with your KV caches, your partial KV caches, your speculative decodings, and it's really nice to be able to say, "Hey, let's just do something simple and have it work."

**[16:29](https://www.youtube.com/watch?v=LJa1SjCkYas&t=989s)** And the second is that with this faster inference in particular, we can g- we can go through more synthetic data, higher end model accuracy, and it just enables us a flywheel of faster iteration, which is super critical for being able to, like, do more development.

**[16:44](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1004s)** Yeah. I, I mean, you can see from the numbers the, the performance is there, and it's... I'm, I'm, I'm assuming that internally, just that ability to do more with fewer GPUs has been a really, um, great benefit for you guys-

**[16:58](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1018s)** Yep

**[16:58](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1018s)** ... across all the work you're doing. Um-

**[17:01](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1021s)** Is there any-

**[17:01](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1021s)** Oh, sorry.

**[17:02](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1022s)** Um, just a question on the last slide. Is there any reasons why the inference time is taking longer than the training time?

**[17:13](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1033s)** Um, so your question is why the, uh, training time-- why the inference is taking longer than the training time?

**[17:19](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1039s)** Mm, I think it was because we were doing a larger batch size, and it just happened to work out that way. That for whatever batch size we were doing, it just wound up taking longer.

**[17:30](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1050s)** 'Cause, yeah, with, with training, you typically need a smaller batch size 'cause you have to, to put more things in memory for backprop, and somehow it just wo-wound up working that way.

**[17:40](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1060s)** So-

**[17:42](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1062s)** So the last little comparison of the hardware of H100 and A100, is there a comparison of, like, um, [inaudible]

**[17:50](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1070s)** batch size and [inaudible]?

**[17:51](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1071s)** Do you want the mic?

**[17:55](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1075s)** Um-

**[17:57](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1077s)** Is it a full RPO?

**[17:57](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1077s)** No, 'cause I know that when we were comparing training inference across the hardware, the, those were kept fixed. Like, whatever inference batch size we were using for the H100 was the same as the A100.

**[18:08](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1088s)** Um, so that, that wasn't a, that wasn't a factor.

**[18:12](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1092s)** So they were increased [inaudible].

**[18:15](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1095s)** Yeah. [inaudible]

**[18:18](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1098s)** Yeah, so, uh, uh, speaking about, um, what's next, I think this is a good segue. So, uh, with the next slide- Um, just from our point of view with, with Azure, we are sort of adopting, and we spoke about, um, optimizing at every layer of the stack.

**[18:36](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1116s)** And I think the addition of our Maia, uh, AI accelerator that's used for our own internal workloads across Microsoft 365. Uh, but we, we've just announced the AMD MI300X with, uh, the high bandwidth memory.

**[18:51](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1131s)** We've got the NVIDIA A100s, the H100s, and we'll be adopting Blackwell. What's really exciting is

**[18:59](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1139s)** the pace of innovation in, in silicon has never been like this before. We're talking with NVIDIA almost doing two releases a year. Previously, you know, I, I, I think it might have been one every two years or something like that.

**[19:14](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1154s)** Uh, it's really amazing to see this growth in the, in the silicon, how far we're getting, and what Humza just shared, the ability to do more and more with less, uh, on, on the infrastructure as well.

**[19:27](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1167s)** And so, um, I think, you know, certainly as far as Azure and our AI infrastructure strategy is to continue to adopt these new evolutions and really make sure the right GPUs are used in the right places for the right workloads.

**[19:43](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1183s)** Humza, what about for Snorkel AI? What's next?

**[19:46](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1186s)** Yeah. So to give you all a sneak peek into what we're working on actively at Snorkel, what-- do we have a number of directions. You know, one is to, you know, say, like, you know, better data leads to better gen AI and get better prototypes to production.

**[19:58](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1198s)** So we want to explore new ways to programmatically utilize preference signals for data synthesis and curation. We also want to develop scalable SME entry points for data development using rationales and custom taxonomies.

**[20:10](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1210s)** Um, and finally, we want, you know, better multimodal retrieval algorithms, um, and we want to evaluate those on domain-specific datasets to scale up the retrieval models we have. So, and we're, of course, excited to do all these things on Azure AI Infra.

**[20:27](https://www.youtube.com/watch?v=LJa1SjCkYas&t=1227s)** Fantastic, Humza. Well, thank you so much for, for presenting and, and speaking on behalf of, uh, Microsoft. We, we really appreciate it. Thank you guys so much. [outro music]
