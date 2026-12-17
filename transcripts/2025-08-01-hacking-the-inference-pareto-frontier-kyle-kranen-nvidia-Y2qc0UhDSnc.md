---
title: "Hacking the Inference Pareto Frontier - Kyle Kranen, NVIDIA"
video_id: "Y2qc0UhDSnc"
url: "https://www.youtube.com/watch?v=Y2qc0UhDSnc"
upload_date: "2025-08-01"
date_precision: "exact"
duration: "20:25"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3732
---

# Hacking the Inference Pareto Frontier - Kyle Kranen, NVIDIA

[Watch on YouTube](https://www.youtube.com/watch?v=Y2qc0UhDSnc) · uploaded 2025-08-01 · 20:25 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/Y2qc0UhDSnc-hacking-inference-pareto-frontier))

## Transcript

**[00:00](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=0s)** [on hold music] Hey there, everyone.

**[00:15](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=15s)** I'm Kyle Kranen, and today I'll be talking about how to break the inference Pareto pr-frontier in your advantage. Um, really, the thing that enables the success is that a good model and a good system that takes into account the actual constraints for what you need from your deployment is actually key to the success of both your deployment

**[00:34](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=34s)** and the application that is backed by it. Um, so who am I and why am I talking about this? Uh, as I said, my name's Kyle Kranen. Uh, previously, I work at...

**[00:44](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=44s)** Or currently, I work at NVIDIA. Uh, previously at NVIDIA, I was, uh, leading and GM-ing the largest inference deployment at NVIDIA with a multiple tens of millions of dollar quarterly cloud bill.

**[00:57](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=57s)** Uh, and now I'm an architect and lead for a project that we just released in open source called NVIDIA Dynamo that aims to do things like enable data center scale inference to manipulate your deployment and manipulate the Pa-Pareto frontier in order to achieve better SLAs or achieve lower costs for your existing SLAs with techniques like disaggregation or

**[01:17](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=77s)** more techniques that I'll talk about later in the talk. Dynamo is, uh, or the Dynamo meetup is linked right here. You can learn more about Dynamo there if you wanna look it up, and I'll also have that, uh, at the end of the talk as well.

**[01:29](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=89s)** Um, so the three things that we or I like to think about when I'm thinking about whether or not something can actually be deployed and used is really simple.

**[01:39](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=99s)** It's quality, whether or not your application and the system around your model is capable of, you know, completing tasks with some level of accuracy or quality. Latency, whether or not the task can be completed in a fast enough envelope for, you know, either the user to be happy or to meet safety guarantees, like for robotics.

**[01:57](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=117s)** Uh, and cost. Can the LLM complete the task cheaply enough per request in order for you to meet whatever, you know, margin requirements you have for your application? Um, and one of the ways that we generally compare these three things is through a Pareto frontier.

**[02:14](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=134s)** Now, uh, the Pr-frontier I'm showing here is two-dimensional. Uh, it's actually really hard to plot things in 3D on a 2D slide, so I'm gonna just show two dimensions.

**[02:22](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=142s)** Really what this looks like is you have this, like, edge that d- Oh. Is it working? Uh, we have this edge that sort of represents the best or to the top and rightmost points that we achieve for, uh, you know, a specific set of attributes.

**[02:39](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=159s)** So in this case, we have the TPS per GPU, which is effectively a cost metric. How many requests can you handle per GPU per second? And the user TPS, which is a responsiveness metric, right?

**[02:49](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=169s)** So this is the, the latency versus the cost. And for different applications, really, you want to enable your Pareto front-- e-enable... Or you actually really only want one point on the Pareto frontier.

**[03:01](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=181s)** It's, right, what is your operating latency? What is the operating quality you need? And how can you minimize cost for that? Now, this really actually depends on the application you're talking about.

**[03:10](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=190s)** So one of the most important things you're doing when you're thinking about breaking the Cr-Pareto frontier is you're thinking about your application. So for example, if we're talking about personal cancer cures, which is a topic that's talked about a lot in the context of generative AI, uh, in that situation, uh, latency and cost are pretty much no

**[03:28](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=208s)** object, right? You could spend millions of dollars on proving out a single cure, and if it works, the return on investment is so high that it doesn't really matter.

**[03:37](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=217s)** Um, to take a different example, tab completion like those that you see in popular IDEs like Cursor all are very, very dependent upon snappiness. The user expects that when they press Tab, they will see a recommendation for the next line or the next set of, you know, tokens very, very quickly.

**[03:56](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=236s)** And then to take an-another code example, with respect to async code commits, things like, uh, you know, uh, Cursor's, um, what's it called? It's Agent mode and, um, you know, other applications where the, the chatbot or application is working next to the user, there's not as much a consideration for latency, but there is a concern for both

**[04:18](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=258s)** quality and cost. Uh, and this sort of breaks down how... Or this sort of depends upon what the user expects from the application. Does it-- Do, do they expect it to be fast?

**[04:30](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=270s)** Do they expect it to be slow? Are they involved in the loop with this application?

**[04:35](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=275s)** Now, there are a series of, you know, techniques that are pretty commonly known about that all, you know, support the manipulation of this frontier. For example, quantization speeds up your latency, and it also decreases your cost because you can produce higher batch sizes.

**[04:49](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=289s)** Retrieval-augmented generation generally slows down your application, makes it higher latency, increases the cost, but also increases the quality. And reasoning, for example, similar, m-you know, you produce more tokens to think.

**[05:01](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=301s)** And changing the model config allows you to do any of these things. If you change how the model is represented in a parallel manner, uh, you can significantly change the characteristics of, uh, speed, cost, and theoretically quality if you're talking about non-haloed context parallelism.

**[05:16](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=316s)** Um, the thing that I wanna impart upon you before we jump into, like, a lot more of these advanced techniques is that these techniques can be compounded. So for example, if you have an initial application and has some required f-performance, you can actually stack, for example, retrieval-augmented generation in order to increase the quality but make the latency

**[05:34](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=334s)** worse. And you can also stack on top of that quantization of the model in order to speed up your latency. The point I'm, you know, trying to, trying to make here is that you really have this toolbox of a sets of large sets of tools that you can use together, and the tools themselves are not independent and

**[05:52](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=352s)** can be combined in very sometimes non-obvious ways in order to actually break your Pareto frontier or squeeze it in different directions in order to support your application. Um, so there are three things outside of those techniques that I, I, I tend to l- I tend to think drive, uh, you know, the how you can modify the Pareto

**[06:14](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=374s)** frontier, uh, w- going forward. Those three are scale, structure, and dynamism.

**[06:20](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=380s)** Um, so one of the things that is, you know, really relevant in the realm of scale is disaggregation. So for those that aren't aware, uh, KV caching is a technique by which you take the k- k-val-- key and value vectors that are associated with each token, and you cache them, uh, so that when you're doing autoregressive generation,

**[06:40](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=400s)** you don't have to generate the entire set of key and value vectors for the entire sequence up to this point. You can just generate new ones and put them back into the KV cache.

**[06:50](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=410s)** Uh, what this actually means is that we effectively have two phases of generation, one in which you're generating the prefill or filling up your KV cache, and one in which you're actually generating new KV cache as well as new tokens and producing output.

**[07:06](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=426s)** Now, um, disaggregation as a technique basically allows you to have these, you know, two phases which were typically used on the same set of GPUs, uh, onto multiple different s- workers and sets of GPUs.

**[07:19](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=439s)** And this provides a couple of key benefits that we'll go into right now. Um, the three really big benefits here are that you will-- you can really now take two, uh, sort of phases that have dir- very different needs.

**[07:32](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=452s)** Uh, prefill is very compute-bound, and decode, depending on the ap- application and model, can be very memory-bound. And it allows you to do a granular load matching between those two phases.

**[07:42](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=462s)** Wha-- And what this m-means is, uh, you know, compute saturates relatively early, uh, to use DeepSeek-R1 as an example. Compute satu-saturates relatively early, and you may use, uh, relatively few, uh, GPUs for your prefill instances and have them handle a lower batch size.

**[07:57](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=477s)** But handle a much larger batch size with many more GPUs for your decode instances. And this split and this heterogeneity between the two actually allows you to produce far more performance.

**[08:11](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=491s)** Um, the other thing is that, you know, one of the, one of the problems is that if you have in-flight batching, you have many tokens coming in at the same time that are in different phases of generation, right?

**[08:21](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=501s)** If you have a request that's doing prefill and a request that's doing decode on the same machine, you get scheduling conflicts, and the scheduler basically has to decide whether or not it handles new tokens.

**[08:29](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=509s)** Uh, there's some te-techniques to handle this, like in-flight batching and chunk piggybacking. Uh, or sorry, chunk, chunk piggybacking. But, um, generally, there is a cost to doing that mutual scheduling, so splitting this out makes the scheduling simpler.

**[08:42](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=522s)** Now, there's an asterisk to this, which is that... Uh, sorry, really quickly, and I'll, I'll go over the, the performance numbers. I'm gonna use Llama 70B as an example.

**[08:49](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=529s)** Right, right here, we have on our left axis or the-- or Y-axis, we have the tokens per second per GPU. On our X-axis, we have the tokens per second per user, right?

**[08:57](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=537s)** Up and to the right is better. Um, if we choose one operating point at latency, disaggregating on the same number of GPUs, sixteen total H100s, we can achieve up to two times, uh, the tokens per second per GPU at a fixed latency, which means that you're now paying two times less for your application.

**[09:16](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=556s)** Um, there are some constraints, though. Uh, the use case really does dictate performance for, for disaggregation. Uh, for example, low input length use cases have little to no speed up because, uh, you don't ha- actually have as much of the scheduling problem.

**[09:31](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=571s)** They're very prefill light, so you're basically just doing decode the entire time. Um, and then per the graph, disaggregation, and I'm... I'll go back to the graph, actually. Disaggregation is, is, is useful in, usually in the middle of the graph.

**[09:43](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=583s)** In very high, high latency, high throughput scenarios, which would be the left and top of the graph, and low latency, low throughput scenarios, the bottom right, uh, aggregated tends to reconfer- reconverge with disaggregated and produce a little bit more performance in those cases.

**[09:59](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=599s)** Uh, that being said, for a lot of user, you know, interactive applications, disaggregation makes the most sense because users tend to read that between or care about things in the realm of twenty to

**[10:13](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=613s)** two hundred tokens per second. Um, the other thing that's kind of a caveat about this is that configuration is really important. Um, since you're separating these two phases into prefill and generation, the balance between the number of workers for prefill and decoding dictates the performance.

**[10:30](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=630s)** So for example, if you have too many decode workers, you're pref-- you're, you're basically gonna have, uh, decode workers that are starving for work. And if you have too many prefill workers, uh, they're going to be generating work for the decode workers, and the decode workers are gonna be being pushed down by, you know, just an inc-increasing amount of load

**[10:46](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=646s)** and increasing queue depth. Um, and the other thing is that mo-modifying this is kind of expensive and hard because the balance between prefill and decode depends on the paral-- the parallel configs of each.

**[10:58](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=658s)** So it's like this really wide configuration space. One other thing that we've talked about with respect to scale is routing. So we talked about how this KV is important.

**[11:08](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=668s)** Um, one of the things that we have to do for pref- uh, prefill decode disaggregation is that we need to actually transfer the KV between machines. And, uh, in some sense, there is actually an affinity for some me-machines to do some work since the KV cache of previous requests is actually stored on those GPUs or offloaded onto,

**[11:27](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=687s)** uh, system memory, host, or external storage, uh, during the course of, of inference. So, um, I actually labeled this wrong. Uh, this is not the smart router. Um, uh, this in, in, in, in a naive case, you would route pretty much exclusively randomly, right?

**[11:45](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=705s)** Um, or, or towards, uh, you know, s- anyth-anything, right? So in this case, we're biasing towards... We're, we're not biasing towards anything. We're, we're sampling randomly. Alternatively, uh, you know, if we're talking about this, uh, if routing to worker three in this case, it could also be that you're optimizing for purely your KV match.

**[12:02](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=722s)** Um- If you're doing... Uh, uh, this is actually inverted. If you're doing a, a KV-based router, um, uh, you, uh, may end up biasing towards machines that have too high KV load and therefore are not going to be able to handle the requests, you end up with queuing.

**[12:17](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=737s)** Uh, w- in a smart case, you actually wanna minimize the, uh, sort of this cost function that includes both the amount of prefix match that you can get from, uh...

**[12:28](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=748s)** Or m-maximize the prefix match that you can get from, uh, the work that's already been done on that node and the amount of load that it already exists on that node.

**[12:36](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=756s)** Um, and as you scale out, as you ge-get more and more GPUs, um, in a, in a d- in a deployment, you actually end up with more and more represented KV space that's local to those machines.

**[12:49](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=769s)** And because of that, having a larger and larger deployment means that you get an asymptotically increasing, uh, KV cache hit rate, which means that you're d-doing less and less prefill work over time.

**[13:01](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=781s)** So routing, you know, here to give it a report card, increases your speed and cost, and doesn't really have an effect upon quality because it's, it's doing the same work that it would normally do.

**[13:11](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=791s)** Um, now we talk about structure. Structure is really important because we have a lot of these workloads that you guys have probably seen at AI Engineer World's Fair, like agents, for example.

**[13:20](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=800s)** Um, agents impart a structure on the workload in that they have moderately predictable usage patterns between concurrent requests. So an example here is inference time scaling. This is a cool graph we'll go over really quickly.

**[13:32](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=812s)** For example, we have three models here. In green, we have an 8B model. In yellow, we have a 49B model, and in red, we have a 235B model. We find that with inference time scaling, that is to re-query the model and to, you know, prompt it to reconsider its results or reason more about its results, we can

**[13:49](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=829s)** produce better and better results. And you actually see this really interesting trend where, uh, y- with about three or four times of re-querying, we can see that the 8B model i-is basically on par with respect to quality as the 49B model, and the 49B is almost on par with respect to quality as the two fif- thirty-five B

**[14:08](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=848s)** model. Um, and we note here that, like, the cost of querying that 8B model,

**[14:16](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=856s)** you know, uh, even querying it multiple times, is actually lower than querying the, uh, the larger model, right? And i-in this sense, you know, we, we ba- we basically see that inference time scaling can be considered sort of as, uh, you know, increasing quality at the cost of speed and at the cost of, uh, cost, right?

**[14:37](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=877s)** Because you're, you're re-querying it. But alternatively, if you keep la- quality fixed, um, you can basically get lower latency and lower cost by using a smaller model and re-querying it multiple times.

**[14:52](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=892s)** And the structure that we infer or from doing that re-querying allows us to do better scheduling. So in this graph, we have a series of curves that represent basically, uh, the runtime of a, of a given reasoning example, uh, from the Natural Plan dataset and the, uh, basically the, the, um, concurrency.

**[15:12](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=912s)** So this is like a graph of, like, how many you can r- how many in- concurrent instances you can run at once. And, uh, we sample across all this, uh, this concurrency.

**[15:20](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=920s)** We see that implementing disaggregation gives us a small benefit, uh, mostly because this dataset is very ISL, uh, sh- short ISL, long OSL. Um, you don't get a to- whole ton of benefit from disaggregation in this case.

**[15:32](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=932s)** Basically, making, uh, you know, removing a round trip by making the q-q- re-queries come from the router instead of coming from the user or the client on the outside allows you to really decrease these round trips with respect to latency.

**[15:45](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=945s)** And then on top of that, making the router aware and making the LLM scheduler aware that you are doing, you know, repeat work, you're re-querying it, actually gives you an increased benefit, that is the red line to the green line.

**[15:58](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=958s)** That is to say, amongst a wide variety of models, a- and if we assume that the quality is fixed, we can actually use inference time scaling and some smart techniques in order to significantly de-decrease latency and increase throughput while maintaining the same quality.

**[16:13](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=973s)** One last thing, and I'm gonna go through this really quick because I'm getting low on time, is manipulating K-K and V values, right? We've sort of talked about how before there's this work that we do in prefill that we don't wanna lose.

**[16:24](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=984s)** We d- we do routing to ensure that we, uh, don't lose this KV. And, you know, if we have like a workflow where we know the runtimes of things.

**[16:34](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=994s)** So for example, if we do a, you know, a tool call, for example, and we know this tool call takes a moderately deterministic amount of time, we basically end up with this, this, uh, KV eviction, right?

**[16:48](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=1008s)** If we have a tool call that takes thirty seconds, the KV is gonna be swept out from HBM, and you're not, you're not gonna be able to use it in the future because it's no longer being cached.

**[16:56](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=1016s)** But if we know that it's going to be used again, why not just offload it, right? Basically, inference time scaling gives you structure to manipulate your KV. Tool calling gives you structure to manipulate your KV.

**[17:09](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=1029s)** So instead of doing another prefill, uh, the second time, you might, for example, do prefill once, do, uh, you know, the LLM call, the decode once, uh, move it to host memory, and then, you know, at the time at which you expect the tool to complete, you move it right back into me- into GPU memory, so that

**[17:26](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=1046s)** it's ready for the next LLM call that will include this added context from the tool.

**[17:31](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=1051s)** So KV manipulation, you know, again, increases your speed and decreases your cost while also, you know, improving your quality. Or not improving quality, keeping quality constant. Um, the last thing that we have to talk about here is dynamism.

**[17:44](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=1064s)** Um, worker specialization is really important. As I said, since you have, uh, different cha- characteristics of disaggregation at different input sequence lengths and output sequence lengths, you actually want to have a mix of aggregated and disaggregated workers based on where you are in the OSL/ISL histogram.

**[18:01](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=1081s)** So at, you know, lower input sequence lengths and higher output sequence lengths, you might want to do aggregated with a higher tensor parallelism. In the middle of the range, you may wanna use-- In the middle of the input sequence range, you may, may wanna use disaggregated.

**[18:13](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=1093s)** And in the, you know, long context, uh, co- You know, its regime, you may wanna use disaggregated with context parallelism. Now, uh, again, this differs model to model, uh, and this is just an exemplary graph.

**[18:26](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=1106s)** But, um, generally, if you specialize workers, you can also increase, uh, increase your speed, decrease your cost while keeping quality the same. Because again, you're not actually touching the execu- what the model is executing.

**[18:39](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=1119s)** You're not touching the math it's doing. Um, one last thing about dynamism is load balance is quite important. As I mentioned earlier, doing... looking at the amount of P and D workers is really important to determine whether or not your disaggregated deployment is going to be successful.

**[18:56](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=1136s)** So for example, if you have a histogram that you initially create your configuration based off of, for example, if you have app A and app B that have, like, these two input sequence length and output sequence lengths, you may end up with a scenario where a change in user distribution causes significant issues with your deployment.

**[19:13](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=1153s)** Your de- in this case, by when you increase your s- s- input sequence length and output sequence length by a little bit, but more your input sequence length, you may create more demand for prefill workers than you do for decode workers, so your balance will change over time.

**[19:27](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=1167s)** And this has been empirically proven by a wide variety of people that publish data. Um, and you actually have to do auto-scaling across these two, you know, types of instances in real time to account for changes in user usage distribution of your platform.

**[19:45](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=1185s)** Um, so in this case, dynamic load balancing, uh, increases your speed and keeps your costs low. But mostly, it's, it's really just essential to ensuring that disaggre- disaggre- disaggregation actually works to maximum potential.

**[19:59](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=1199s)** Um, okay, last things. Uh, here is the, uh, Dynamo repo. It's right here. Um, uh, it's [REDACTED:url]. Um, we also have a Dynamo meetup that is being hosted tomorrow, Thursday from 5:00 to 8:00 PM here in San Francisco.

**[20:13](https://www.youtube.com/watch?v=Y2qc0UhDSnc&t=1213s)** Uh, please come. We're gonna be talking a lot more about how we actually implement these things at the event. [outro music]
