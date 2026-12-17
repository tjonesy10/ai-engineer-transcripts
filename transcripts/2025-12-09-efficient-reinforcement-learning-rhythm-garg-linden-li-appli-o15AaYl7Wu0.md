---
title: "Efficient Reinforcement Learning – Rhythm Garg & Linden Li, Applied Compute"
video_id: "o15AaYl7Wu0"
url: "https://www.youtube.com/watch?v=o15AaYl7Wu0"
upload_date: "2025-12-09"
date_precision: "exact"
duration: "20:19"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3974
---

# Efficient Reinforcement Learning – Rhythm Garg & Linden Li, Applied Compute

[Watch on YouTube](https://www.youtube.com/watch?v=o15AaYl7Wu0) · uploaded 2025-12-09 · 20:19 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/o15AaYl7Wu0-efficient-reinforcement-learning))

## Transcript

**[00:00](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=0s)** [upbeat electronic music] Hey, everyone, it's great to meet you all.

**[00:22](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=22s)** Really great to be here today. My name is Rhythm. This is my co-founder, Linden. Our third co-founder, Yash, couldn't make it today, but we're all very excited to be here.

**[00:30](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=30s)** Um, three of us were previously researchers at OpenAI, and now we're bringing frontier AI inside of enterprise at Applied Compute. Today, we're gonna be talking about efficient reinforcement learning.

**[00:43](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=43s)** As some context on Applied Compute, we help enterprises build their own intelligence to power real work in their company. We think a lot about how do we push AI beyond productivity into real automations that deliver ROI that's quantitative for the company.

**[00:58](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=58s)** Once we build a system that's specialized to the way that a company operates for a particular use case, we deploy it with a data flywheel so that it gets better over time the more and more that you use it.

**[01:09](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=69s)** Picture an in-house expert at a company that's always at the forefront of their field.

**[01:16](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=76s)** RL mechanically is the, is the tool that we use in order to bring these out-of-distribution data sets in distribution for the models today. Yash, Linden, and I all worked on the RL effort at OpenAI in its early days, and we saw firsthand the power of RL in going and maximizing these public benchmarks.

**[01:35](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=95s)** Now we're taking that a step further and helping enterprises go solve the problems they care the most about, sort of their private benchmarks.

**[01:44](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=104s)** So here's a very high-level overview of how high compute RL helps LLMs acquire these reasoning and intelligence capabilities.

**[01:53](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=113s)** Let's say that you have a data set of math problems, and we pick four of them for an RL training step.

**[02:01](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=121s)** Then we'll take an open source model, say, one of the GPT-OSS models or one of the Llama models, and we have the model attempt each of those four problems a hundred times.

**[02:10](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=130s)** So each of these one hundred attempts is the model thinking through how it would get to the final answer and then ending off with, with the final answer itself.

**[02:17](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=137s)** And these are many, many reasoning tokens in its thinking trajectory. We can grade all of these answers,

**[02:24](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=144s)** and when the model is correct, we can bias the model's weights to reinforce its thinking trace in that attempt. When it's incorrect, we can discourage the model from having that kind of behavior again.

**[02:35](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=155s)** So in, in this fashion, as we train, do more and more training steps with batches of four problems, a hundred attempts each, the model learns to reason and solve math problems, and it becomes really, really good at math.

**[02:45](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=165s)** Of course, at Applied Compute, we're not really helping enterprises solve math problems, but this is kind of the mechanism by which we're able to teach the models to get really, really good at tasks that they care about.

**[02:56](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=176s)** So as we mentioned, the type of RL work that we do at Applied Compute is actually quite different from the labs. So these, these are some real-life photos from, from the labs and a photo we took at the, at the Applied Compute office the other day.

**[03:07](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=187s)** Um, the, they, you know, the labs do these big training runs over several weeks. We do more specialized runs.

**[03:15](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=195s)** And, you know, there's a couple of aspects of RL training that are particularly important to us.

**[03:21](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=201s)** We need our runs to be fast so that we can train a model and deliver it to a customer very quickly on the order of days.

**[03:27](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=207s)** They have to be cheap so that our unit costs work, and we're able to scale the business sustainably.

**[03:33](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=213s)** And importantly, and this is a point that I think, um, you know, it's, it's easy to miss, we need our estimates for how long these training jobs will be to be very low variance because we don't wanna just be generally fast, we wanna be reliably fast when we work with customers.

**[03:48](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=228s)** And so the research problem for us that is very business critical is can we build an RL stack that is so efficient so that in conjunction with our agent-building platform, we are really able to scale up this use case specific training motion?

**[04:06](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=246s)** So let's start with an inefficient form of RL, which is synchronous RL. In synchronous RL, sampling and training happen in lockstep. So there's some simplifications here, but, but let's say that we wanna train on batches of eight samples.

**[04:19](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=259s)** That means we're gonna wait for all eight samples to finish and basically finish completion before we start training, and then we're gonna repeat this process again.

**[04:29](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=269s)** As a result, we have a lot of idle GPUs that are waiting on that third straggler sample to complete.

**[04:36](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=276s)** So in other words, in synchronous RL, our step times are dictated by whatever sample takes the longest time in order to complete.

**[04:43](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=283s)** To illustrate why this is bad, we took 40 arithmetic problems, requested 32 samples each for each of them with Qwen-30B, and we measured how long it would take for the, for these samples to complete.

**[04:56](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=296s)** It turns out that ninety-nine percent of the samples completed in about 40 seconds. Took another 80 seconds to get that last percent of samples to complete. Really has a long tail.

**[05:06](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=306s)** So as you'd expect, if you look at the throughput chart, the GPUs are doing a lot of work at the beginning when all of the sampling requests are launched, but by the end they're very, very underutilized because they're waiting on those last samples to complete.

**[05:18](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=318s)** The technical term we use at Applied Compute is the GPUs are slacking. Um, so synchronous RL is not an efficient way to, to use these GPUs.

**[05:27](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=327s)** In order to solve this problem, we need to break the condition that sampling and training need to happen in lockstep. In other words, we need to allow training while we're sampling.

**[05:37](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=337s)** This is called asynchronous RL, and, and there are many approaches to doing asynchronous RL. One that we particularly like is PipelineRL from Piché et al.

**[05:46](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=346s)** We're gonna make some simpli-simplifications here, but in asynchronous PipelineRL, we dedicate some GPUs to sampling and some GPUs to training. The sampling workers never stop. They're constantly doing inference with high batch size.

**[05:59](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=359s)** As samples complete, they get added to a queue for training, and the training workers pull a batch from the queue to train on. After a, a batch has been trained on, the training workers propagate the new model weights to all of the sampling workers for what's called an in-flight weight update.

**[06:14](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=374s)** And this is really what differentiates PipelineRL. The sampling workers might be in the middle of a sample, but their weights will still get updated if, if a training step just completed.

**[06:27](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=387s)** As a result, we end up with samples that had multiple versions of the policy that contributed to the sample in order to generate it. In other words, there are stale tokens in some of these, in some of these samples.

**[06:38](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=398s)** Let's take a look at one sample to make this a bit more clear.

**[06:42](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=402s)** As you can see, there's three versions of the policy at time steps t, t plus one, and t plus two that were used to generate this sample since there were two completed train steps and in turn, two in-flight weight updates while this sample was being generated.

**[06:56](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=416s)** So when this sample gets trained on in the t plus three to t plus four training batch, we will have some tokens that came from policy three steps behind, some that came from policy two steps behind, and those last two tokens that came from a policy that was one step behind.

**[07:11](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=431s)** Now, let's say that we only tolerate staleness up to two.

**[07:15](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=435s)** That means we're not going to allow the in-flight weight update after the t plus one to t plus two training batch completes. And that means the training workers are just gonna be idle, waiting for the sample to complete before they can propagate that in-flight weight update and start training on the next batch.

**[07:29](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=449s)** Because if they were to do the in-flight weight update, that would cause the sample to have staleness three, as we just saw.

**[07:35](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=455s)** And if we only tolerate staleness one, the training workers are gonna be idle for even longer,

**[07:42](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=462s)** which is bad. So as you increase how much staleness you tolerate, you have less idle GPUs in general. But as we all know, there's no free lunch. Um, this is the standard policy gradient with an importance ratio to adjust for the fact that we're sampling from a policy at time step t and training with the policy at

**[07:59](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=479s)** time step t, t plus k, given that there's k staleness. The importance ratio is what makes this policy gradient unbiased, but the variance of that ratio increases as you increase staleness.

**[08:10](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=490s)** And so, this is kind of the big issue here because now with, with higher variance importance ratio, learning can become unstable and cause divergence. The concrete trade-off is we want a lot of staleness for fast RL runs, but a s- a lot of staleness makes learning unstable, which then requires innovating on the algorithm and the science.

**[08:28](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=508s)** And this is one of the primary research problems that we focus on here at Applied Compute, and as I was talking about earlier, it directly flows back into our core business.

**[08:38](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=518s)** For the purpose of this talk, we're gonna focus on a simpler subproblem. Let's assume that we have good science and algorithmic innovations that allow us to tolerate staleness up to some fixed threshold, and we have some fixed compute budget, as usually exists in the world.

**[08:52](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=532s)** What is the highest throughput way for us to do RL in this setting?

**[08:57](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=537s)** Cool. Thanks, Rhythm. So we pose this as a modeling problem of our end-to-end system, which, you know, admittedly is a little bit complicated at first. But we did find that we can get surprisingly far with some first principle systems modeling.

**[09:11](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=551s)** And as with any modeling problem, let's figure out the cast of characters that describe the system, and then we'll think about how they all fit together to model it.

**[09:19](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=559s)** So the first cast member is some proxy of compute budget, and which in this case we have as the number of GPUs. In the synchronous setting, like Rhythm just explained, all the GPUs will either be used for training or sampling since they happen one after the other.

**[09:33](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=573s)** But in the asynchronous setting, it's a little bit trickier 'cause we can choose to allocate that pool of GPU c- GPU compute as much as we want for training or as much as we want for sampling, and that leads to some design decisions.

**[09:45](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=585s)** The next is the training batch size, which is some proxy of the workload that we have, uh, on the, on the overall system. And this is kind of an ML decision, but in short, what we have is a batch of problems, which is a subset of our dataset.

**[09:58](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=598s)** Let's say we have N math problems that we'll wanna train on, and for each of these problems, we're gonna sample N problems in parallel. So if the problems are really difficult, we might sample more to encourage some diversity in the samples to encourage the model to learn some potentially, uh, divergent strategies.

**[10:16](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=616s)** The next thing we need is some proxy of sampling throughput. And to get some intuition of what we should choose here as a modeling decision, let's look at how some modern inference engines service requests.

**[10:26](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=626s)** So in GPU memory, we have the model weights, the activations, and some runtime state called the KV cache in memory. And given this trained model, we're gonna run the forward pass several times, where each forward pass samples the next token, and then we'll write to the KV cache.

**[10:42](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=642s)** And so what this model shows is that a principal estimate that we should do is we should find some way to measure the latency per GPU of the forward pass.

**[10:52](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=652s)** And this ends up being a pretty good choice in practice, 'cause from the system's angle, the inference throughput that we choose is largely determined by the batch size that we perform sampling with.

**[11:02](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=662s)** So what I've shown here in the red square is a batch of tokens that are all forwarded at the same time. And this sampling forward pass needs to be as large as possible to efficiently utilize the GPUs subject to the runtime constraint that we don't actually run out of memory, uh, in the KV cache.

**[11:19](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=679s)** So what we can then do is we can fit a latency curve as a function of batch size, and that latency curve will look something like this. You'll have some regime where it's memory bound, and when it increases, it becomes compute bound, and there's some functional form below.

**[11:33](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=693s)** And to explain the details of why we chose this decision, what we have here is an equation that's based on the roofline model from systems. At lower batch sizes, which I've highlighted in yellow here, we, uh, don't have that much work to do 'cause there isn't that much compute to do on the processor, and there's so many

**[11:48](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=708s)** parameters needing to load in at the same time. And so as a result, when you add incremental work, it doesn't really add that much latency to the overall system since the processor is so fast at doing math that we're just waiting on memory to stream parameters in from the pro- from memory to the processor.

**[12:06](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=726s)** But as the batch sizes begin to get larger, we then get bottlenecked by the processor, and the more we add to our batch, the slower the forward pass takes.

**[12:14](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=734s)** And just for good measure, we have this sigmoid here that just sort of modulates the smooth transition at this hinge point here to show that there's this subtle transition from a memory-bound computation to one that's more compute-bound and bottlenecked by the processor.

**[12:28](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=748s)** The final cast member is some proxy of training throughput, and we chose to measure this on, on a per GPU basis. So in this case, the model takes in the training batch size, so the parameter we saw earlier, and we typically do this by fitting a proxy of our empirical workloads.

**[12:43](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=763s)** The units here is how many each train-- how many tokens per second each training GPU processes. So it needs to do the forward, the backward, and some optimizer steps.

**[12:53](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=773s)** So given these four cast members, we can then begin modeling the system. And the first idea we had, although Rhythm, you know, suggested that this might not be a great idea, we can think about how to use a synchronous setup.

**[13:04](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=784s)** And this might be a good idea from first principles because we definitely meet the staleness constraint 'cause we don't train on stale data, and we always use the entire GPU fleet for either training or sampling, making sure that we're using efficient use of the hardware.

**[13:18](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=798s)** Let's think about how to actually model this. There are two things we need to know. We need to know the batch size at which generation runs, and we also need to know the response length distribution to figure out how our training workload's gonna work and also how long the sampling's going to take.

**[13:32](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=812s)** And so what I'm showing here in this simulation is a couple of engines. Each square is a request being processed, and they get darker and darker as we make progress throughout the batch.

**[13:42](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=822s)** And as they finish samples, they write to the queue. And on the right-hand side is a time series metric, maybe something that you'd see in Grafana if you're monitoring production metrics.

**[13:50](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=830s)** And what you can see is that the batch size begins very high, but it slowly goes down over time as it eventually goes to zero and all the samples complete, and we can finally run an optimization step.

**[14:00](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=840s)** After the step completes, we run this in a loop, and we move on to the next step. And so as a result, we can have the following sampling procedure.

**[14:08](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=848s)** We do maximum tokens inference forward passes, where maximum tokens is the total number of forward passes we do for the longest request. We use the fitted latency estimator to figure out how long that forward pass will take, and then the response length distribution will tell us how many responses to drop.

**[14:25](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=865s)** And so what we're showing in this video here is this entire thing of the response length distribution that we feed into the latency estimator. At training time, we can compute the total number of tokens that we just sampled in the batch and divide by the total, uh, training throughput, uh, which is just the number of GPUs multiplied

**[14:40](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=880s)** by the per GPU training throughput. And so what we have here is a simulation of what this latency curve looks like. So we have the CDF of the response length distribution that tells us how many responses we should drop on the left and the latency curve on the right.

**[14:53](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=893s)** And this roughly kind of tracks 'cause as we add more GPUs, we'd expect the latency per step to go down.

**[15:00](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=900s)** The next idea, given that the synchronous setup might not be the most principled choice, as Rhythm showed, is an asynchronous setup. But it's not just as easy as just sort of provisioning the compute between training and inference because if we don't do this carefully, we might actually run into the idle GPU problem again.

**[15:16](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=916s)** And to show this, let's illustrate two extremes of what this allocation problem looks like. Let's fir-- Let's, let's first look at one end of the spectrum where we provision way too many inference GPUs and not that many samplers.

**[15:27](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=927s)** In this case, we're consuming from a queue much faster than we're actually producing from it because the sampling workers are producing work significantly faster than-- uh, significantly slower than we can actually consume them.

**[15:39](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=939s)** When the red square grays out, it shows that they're idle. And what this diagram should hopefully illustrate is that for a lot of the time, we're actually not using that, and it has the same problem of low GPU utilization in the synchronous case as shown earlier.

**[15:53](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=953s)** On the other end of the extreme, we can provision way too many sampling GPUs, in which case our production rate is way faster than the rate that we actually consume them in.

**[16:03](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=963s)** So here we've doubled the number of overall sampling GPUs and halved the number of training GPUs. As you can see, they produce samples at much more rapid of a rate.

**[16:12](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=972s)** But this index here in each yellow square, which is the staleness count of each sample, goes up. And as time moves on, we get more and more stale, and so the samples get more and more kind of, uh, less, more and more transparent as a result, and we learn less from each individual sample.

**[16:28](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=988s)** So let's think about how we can actually model this workload then to, uh, t-to determine an optimal async workload. In this case, the picture looks a little bit different because in steady state, the batch size is relatively consistent compared to the synchronous setup where it kind of goes down over time.

**[16:42](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=1002s)** So on the right-hand h-side here, we have the same time series metrics. But in this case, it's a little bit different because the yellow squares are always full because every time we complete a sample, a new sample goes in, and we can continue writing to the queue.

**[16:54](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=1014s)** And so that batch size with a little bit of wiggles just for good measure is, like, a l- uh, is pretty consistent over the course of a run. Now, obviously, the caveat here is that this batch size will certainly go down as we, [laughs] you know, as response lengths go up because we run out of cache, uh, KV

**[17:08](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=1028s)** cache, but that's kind of a separate story. And actually, our model accommodates for that because we're actually accommodating for response length distribution.

**[17:17](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=1037s)** We can then begin to figure out the optimal layout, and there's two kind of constraints that we have to satisfy now that we know that the generation batch size is roughly consistent throughout the course of a run.

**[17:26](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=1046s)** The first invariant that we need to have is that the production and consumption rate are roughly equal. So on the left-hand side of this equality, we have the training throughput, which is the number of training GPUs multiplied by the per GPU, uh, throughput.

**[17:38](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=1058s)** And then also we have the number of sampling GPUs multiplied by the sampling throughput, which is just the batch size multiplied by the latency to actually do a forward pass on that batch size.

**[17:48](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=1068s)** And the next thing is that given that Rhythm, um, uh, i-indicated that if we have too much staleness, that can be bad from an ML, ML perspective. We wanna make sure that our max theoretical staleness or simulated staleness doesn't exceed what our ML can handle.

**[18:02](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=1082s)** And so here we have the max staleness on the left, which is equal to, on the top, how much time the longest request took in the batch, which is just the maximum number of tokens multiplied by the number of, uh, by the amount of time each token forward pass takes.

**[18:16](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=1096s)** And the bottom here, we have the length of a training step, which is the training batch size multiplied by the mean sequen-- uh, by the mean sequence length.

**[18:25](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=1105s)** So the simulation here then will sweep through multiple different values of the number of training GPUs. And since we have a fixed pool of compute, that then implies a certain number of GPUs used for sampling.

**[18:36](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=1116s)** And for this number of sampling GPUs, we can compute the minimum steady-state generation batch size to make sure that we don't blow out of memory, uh, subject to our KV cache memory constraints, and also such that we have maximum throughput on the gen- on the sampling side.

**[18:50](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=1130s)** And the final thing is we wanna prune out all simulations where the sampling throughput brings us over the maximum possible staleness. We look at that simulation, we can run it end-to-end similarly, parameterized by the response length.

**[19:02](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=1142s)** We see that this kind of roughly simulates a 60% speed-up relative to our synchronous baseline, assuming that the GPU compute is optimally allocated between training and sampling.

**[19:12](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=1152s)** As a result, when we sweep layouts within these constraints, this allows us to limit staleness but also make sure that we have our runs running at maximal throughput without actually doing the run itself.

**[19:23](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=1163s)** And so this gives us insight to simulate different workloads before actually running them on the GPU because these runs can actually be fairly expensive. And so this allows us to ask, answer scientific questions from first principles like, what is the optimal configuration that we, we should have of our GPU compute if we made response lengths very long?

**[19:40](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=1180s)** 'Cause oftentimes when models learn via reinforcement learning, they begin to think for much longer. And also what empirical throughputs we should target during our performance optimization. So this has been a really useful piece of technology for simulation, and it has informed a lot of the systems and research design decisions that we make.

**[19:56](https://www.youtube.com/watch?v=o15AaYl7Wu0&t=1196s)** Cool. Thanks for your time, and find us afterwards to jam on some more RL research engineering together later. Thank you. [audience applauding] [upbeat music]
