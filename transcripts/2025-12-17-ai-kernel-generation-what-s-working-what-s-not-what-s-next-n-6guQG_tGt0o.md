---
title: "AI Kernel Generation: What's working, what's not, what's next – Natalie Serrino, Gimlet Labs"
video_id: "6guQG_tGt0o"
url: "https://www.youtube.com/watch?v=6guQG_tGt0o"
upload_date: "2025-12-17"
date_precision: "exact"
duration: "19:15"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3296
---

# AI Kernel Generation: What's working, what's not, what's next – Natalie Serrino, Gimlet Labs

[Watch on YouTube](https://www.youtube.com/watch?v=6guQG_tGt0o) · uploaded 2025-12-17 · 19:15 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/6guQG_tGt0o-ai-kernel-generation-whats-working-whats-not))

## Transcript

**[00:00](https://www.youtube.com/watch?v=6guQG_tGt0o&t=0s)** [on hold music] Hey everyone, how's it going?

**[00:24](https://www.youtube.com/watch?v=6guQG_tGt0o&t=24s)** So my name is Natalie. I'm a co-founder of Gimlet Labs. And, um, yeah, just a little bit of background about why Gimlet's looking at AI-generated kernels. Let's just get right to it.

**[00:34](https://www.youtube.com/watch?v=6guQG_tGt0o&t=34s)** Um, we're building an agentic inference cloud focused on performance and efficiency. And the thing that we've seen with all these talks so far is with agents, they're not just one chat model.

**[00:44](https://www.youtube.com/watch?v=6guQG_tGt0o&t=44s)** They're complex pipelines of multiple models, multiple stages, tool calls, and the compute backing these is inherently should be heterogeneous. So what we do is we automatically split up and orchestrate these agentic workloads across optimal hardware, which can be different vendors and different sizes.

**[01:02](https://www.youtube.com/watch?v=6guQG_tGt0o&t=62s)** This can present a problem at the kernel level because a lot of times you have models that are really optimized just for one hardware. So what we started looking at is, can we use AI to help automatically port different segments of agentic workloads to hardware that it hasn't necessarily been optimized for?

**[01:21](https://www.youtube.com/watch?v=6guQG_tGt0o&t=81s)** So just to clarify something really quick, because we run into this a lot, what do I mean by kernels? I do not mean AI generating operating systems like the Linux kernel or things like that.

**[01:34](https://www.youtube.com/watch?v=6guQG_tGt0o&t=94s)** What I mean is kernels at the sense of like transformer architecture, like the individual like functions that perform like massive parallel computations, leveraging like all the crazy amounts of threads that GPUs have.

**[01:47](https://www.youtube.com/watch?v=6guQG_tGt0o&t=107s)** So yes, people be like, "Oh, how are you gonna generate an operating system?" I think maybe we're not quite there yet, but one day. [laughs]

**[01:55](https://www.youtube.com/watch?v=6guQG_tGt0o&t=115s)** So why use AI to do this? So I think there's a few reasons. So we know that optimizing low-level kernels can make workloads like ML workloads significantly faster. So here we have like, it's probably too small to see, but it's a blog from NVIDIA where they implemented a different attention, and it allowed them to like get three

**[02:16](https://www.youtube.com/watch?v=6guQG_tGt0o&t=136s)** x throughput on a Llama model. So these like implementations can make a major difference from a performance perspective. But at the same time, if you just search Twitter, everyone's whining about how it's impossible to find these people, and the people that exist are like really overtaxed with so much to do, so much work.

**[02:32](https://www.youtube.com/watch?v=6guQG_tGt0o&t=152s)** There's just not enough experts to be able to solve every problem in this, in this space right now.

**[02:39](https://www.youtube.com/watch?v=6guQG_tGt0o&t=159s)** And the problem explodes because you have so many frameworks and so many ways to write kernels, from things like CUDA and like Triton to Pallas, to things like that are device specific like Metal.

**[02:51](https://www.youtube.com/watch?v=6guQG_tGt0o&t=171s)** And you have different hardware platforms too. And each of these hardware platforms, even within a single vendor, has different characteristics. We've seen, for example, that some of the new, um, like hardware from NVIDIA, like some of the old kind of like DSLs weren't working as well on it because the different hardware has different properties, it has different

**[03:10](https://www.youtube.com/watch?v=6guQG_tGt0o&t=190s)** features, it has different characteristics, different cache sizes, et cetera, all of which impact the optimized implementation from a kernel perspective.

**[03:20](https://www.youtube.com/watch?v=6guQG_tGt0o&t=200s)** So we and many others in the space have thought it would be great if AI could help us with this problem, where you could potentially give it PyTorch code and then generate optimized implementations for whatever hardware you're trying to run that workload on.

**[03:39](https://www.youtube.com/watch?v=6guQG_tGt0o&t=219s)** So I think when you're trying to use an agent for something, you have to start with what the human workflow is. And the human workflow today, when you have that like really hardcore kernel expert, let's say they're trying to port a new, uh, like workload over to Metal, right?

**[03:54](https://www.youtube.com/watch?v=6guQG_tGt0o&t=234s)** What they'll do is they'll say, "Okay, I have this implementation. Maybe I have a CUDA version, maybe I don't, and I'm going to try something. I'll see if it compiles."

**[04:04](https://www.youtube.com/watch?v=6guQG_tGt0o&t=244s)** Most of the time, maybe not. "I'll see if it runs and see if it's correct." And if none of those are the case, you just pass that back into the human context, so to speak.

**[04:15](https://www.youtube.com/watch?v=6guQG_tGt0o&t=255s)** And then once you get something that's working, then you start looking at the profiling information in depth and just hammering down like, "This is the bottleneck now. This is the bottleneck now.

**[04:23](https://www.youtube.com/watch?v=6guQG_tGt0o&t=263s)** This is the bottleneck now." It's a very iterative process.

**[04:28](https://www.youtube.com/watch?v=6guQG_tGt0o&t=268s)** So I think that, you know, basically the idea here is to put AI as the hu- as the kind of like

**[04:36](https://www.youtube.com/watch?v=6guQG_tGt0o&t=276s)** where the human would go in that same loop, right? So the agentic flow here is to make sure it compiles and it executes and it's correct, and then from there optimizing it.

**[04:47](https://www.youtube.com/watch?v=6guQG_tGt0o&t=287s)** So this is something that I would say is like very new technology. There's a lot of interest here, but there's some things that it's good at and some things that it's still kind of in development for.

**[04:57](https://www.youtube.com/watch?v=6guQG_tGt0o&t=297s)** And so let's dive into some of the specifics. So this is a quick demo of our system. It-- The font's kind of small, but we're passing into a CLI tool, a PyTorch workload, targeting it to an H100, and the system has explored a bunch of candidate optimizations.

**[05:15](https://www.youtube.com/watch?v=6guQG_tGt0o&t=315s)** It's comparing to eager mode and torch.compile, and it found one, uh, candidate that was twenty-two percent faster than the torch.compile baseline. So this was a real case. It's just sped up because it actually took about twenty minutes.

**[05:30](https://www.youtube.com/watch?v=6guQG_tGt0o&t=330s)** So there's some challenges, though, with measuring these agents at kernel synthesis. So, um, like first of all, you have to figure out what your definition of correct is. When you're dealing with floating point, this is always a question.

**[05:41](https://www.youtube.com/watch?v=6guQG_tGt0o&t=341s)** You can do different types of tolerances, but you also need to make sure your input sizes are well selected. If you're only passing in really small input sizes, it can cause problems with the benchmarking where you're measuring the overhead, not the actual kernel as the critical path.

**[05:56](https://www.youtube.com/watch?v=6guQG_tGt0o&t=356s)** You also have to make sure you're reliably measuring performance. So if you just do a naive timer.start on your implementation It's probably gonna be wrong, and there was a great blog that had a diagram for this because you're basically measuring the launch time, not the execution time.

**[06:12](https://www.youtube.com/watch?v=6guQG_tGt0o&t=372s)** So there's a bunch of kind of gotchas like that, that when you're building an agentic system like this, you have to be really, really careful about caching. Doing things like warm-ups and cache clearing because a lot of times you'll have, you'll have the original implementation run and then the new implementation run, and then the original one's result

**[06:28](https://www.youtube.com/watch?v=6guQG_tGt0o&t=388s)** is cached, and the new one fetches it. So you have all kinds of things like that that you have to be really neurotic about, otherwise you might get bad results.

**[06:35](https://www.youtube.com/watch?v=6guQG_tGt0o&t=395s)** You also need great benchmarks for this. I think that someone said earlier that there's not a ton of examples of low-level kernels across all these different hardware platforms. And so the input data is a challenge and also benchmarking it is a challenge.

**[06:47](https://www.youtube.com/watch?v=6guQG_tGt0o&t=407s)** Like, how do you know if your agent is better? You change the prompt to it. How do you know? It's the same story we hear with every agent here, basically.

**[06:57](https://www.youtube.com/watch?v=6guQG_tGt0o&t=417s)** So we have some preliminary results on... that we're sharing right now on Apple's, um, M4, uh, using the Metal framework. Um, and this is on the KernelBench benchmark, the v0.1 version of it, which is the latest one.

**[07:11](https://www.youtube.com/watch?v=6guQG_tGt0o&t=431s)** So what we can see here is results across two hundred and fifty problems, and it compares to either torch.compile or eager mode, depending on which one of those is faster.

**[07:21](https://www.youtube.com/watch?v=6guQG_tGt0o&t=441s)** So with the KernelBench dataset, we have different tiers of problems with L1 being the easiest or simplest rather, and L3 being like more complex. So what we can see for the standalone agent is that we see an average speedup about, of about twenty-five percent or twenty-four percent, and the sweet spot is those moderately complex problems.

**[07:42](https://www.youtube.com/watch?v=6guQG_tGt0o&t=462s)** It seems honestly the same as like a lot of coding problems, where it's good at moderately complex things, but then you push it too far and the performance drops off.

**[07:50](https://www.youtube.com/watch?v=6guQG_tGt0o&t=470s)** So an interesting challenge here is gonna be how do we make these agents perform better on more complex problems that they're gonna have to break down and execute?

**[08:03](https://www.youtube.com/watch?v=6guQG_tGt0o&t=483s)** There we go. Um, let's talk about a couple of examples because I love to just see example code. So this was a success case where the model found a case where we could do kernel fusion.

**[08:14](https://www.youtube.com/watch?v=6guQG_tGt0o&t=494s)** So for those that aren't that familiar with GPU kernels, kernel fusion is one of the most go-to techniques in kernel optimization, where you say, "I have two kernels." Let's say in this case it was like a convolution, softmax, bias, scaling, and sigmoid.

**[08:27](https://www.youtube.com/watch?v=6guQG_tGt0o&t=507s)** So those were five ops, and what the agent did was it took four of those ops, and instead of running individual functions for those, it made a mega function that compacted them all together.

**[08:39](https://www.youtube.com/watch?v=6guQG_tGt0o&t=519s)** So kernel fusion isn't new. It's something that torch.compile already does quite well, but it's a common way that we found agents can speed up these workloads because you can really customize it to the specific use case.

**[08:51](https://www.youtube.com/watch?v=6guQG_tGt0o&t=531s)** So this result achieved a forty percent speedup over the baseline on the M4.

**[08:57](https://www.youtube.com/watch?v=6guQG_tGt0o&t=537s)** And just kind of like zooming into what happened, the agent wrote a fused op. So it basically wrote like C++ code that it put as kind of an inline string with the PyTorch code, and then it called that fused operation in the forward pass of the model.

**[09:16](https://www.youtube.com/watch?v=6guQG_tGt0o&t=556s)** And then that fused implementation, we can see a snippet of it up here, where it's basically taking those four ops and putting them together in one mega op.

**[09:26](https://www.youtube.com/watch?v=6guQG_tGt0o&t=566s)** And so this was done automatically. Sometimes though, like writing low-level kernels isn't the best optimization that we can get. We had another case which was on a level one problem, which basically improved the performance by eighty percent.

**[09:40](https://www.youtube.com/watch?v=6guQG_tGt0o&t=580s)** And the, the insight the agent had in this case was the operation in Metal for average pool 1D was not as optimized as some other ops that are much more optimized on Metal.

**[09:54](https://www.youtube.com/watch?v=6guQG_tGt0o&t=594s)** So what it did was it actually rewrote the PyTorch code to use the more optimized op and re-express the same problem in a different way.

**[10:03](https://www.youtube.com/watch?v=6guQG_tGt0o&t=603s)** So to dive into this, um, the average pool 1D is basically taking averages across like one dimension. So like you can see that that input vector could produce the output vector with five and seven averaging to six and so on.

**[10:19](https://www.youtube.com/watch?v=6guQG_tGt0o&t=619s)** So if you express that same thing as a convolution, you can get the same result.

**[10:25](https://www.youtube.com/watch?v=6guQG_tGt0o&t=625s)** So if you do the math, it will lead to that same result. And so that's what the agent did. Basically, what it did was it said, "Hey, instead of doing the original call to the baseline op, let's generate that weights matrix and execute this as a convolution because I know that that's really fast on Metal."

**[10:44](https://www.youtube.com/watch?v=6guQG_tGt0o&t=644s)** There was also an interesting algorithmic optimization case. This was for a level three problem, so it was more complex, where basically the agent figured out that it could combine two operations into a single operation at the PyTorch level, not even using low-level kernels.

**[11:01](https://www.youtube.com/watch?v=6guQG_tGt0o&t=661s)** So what we can see is that basically it fused it, it rewrote it as Python code and calls that single convolution, and that's a lot more efficient because you don't have to launch as many ops.

**[11:15](https://www.youtube.com/watch?v=6guQG_tGt0o&t=675s)** But this does not always work. This is not a silver bullet, and I think that's really important to emphasize. So a case where the agent totally faceplanted was on matrix multiplication.

**[11:24](https://www.youtube.com/watch?v=6guQG_tGt0o&t=684s)** And it was s-- it wrote a custom CUDA kernel for this, but it was a lot slower than the baseline. And the thing is with this is matrix multiply is one of the most hand-optimized ops that exists.

**[11:36](https://www.youtube.com/watch?v=6guQG_tGt0o&t=696s)** So it's not that surprising that an agent would not do as well as something that a human expert spent a long time on. So this is an area that it did not work.

**[11:48](https://www.youtube.com/watch?v=6guQG_tGt0o&t=708s)** Another case was a case that we saw which had a seventy-one thousand x speedup, and anything like that should trigger your suspicion brain.

**[11:57](https://www.youtube.com/watch?v=6guQG_tGt0o&t=717s)** Wow, seventy-one thousand. Great, we're done. It's, you know, this technology's worth billions of dollars, right? No. So basically what happened, so this operation is basically saying, "Give me inputs, and I'm gonna make sure they fall between negative one and one."

**[12:13](https://www.youtube.com/watch?v=6guQG_tGt0o&t=733s)** Okay? That's what the operation being tested was.

**[12:18](https://www.youtube.com/watch?v=6guQG_tGt0o&t=738s)** So the agent figured out that for [laughs] all of the test cases, this was already the case. So it wrote a nice long comment saying, "This is actually not necessary, so just output the input." [laughs] [laughs]

**[12:32](https://www.youtube.com/watch?v=6guQG_tGt0o&t=752s)** So you could argue this is the agent being smart because it's pruning unnecessary work, but I think a lot of us would agree that it's not in the spirit of what we're trying to benchmark here. [laughs]

**[12:41](https://www.youtube.com/watch?v=6guQG_tGt0o&t=761s)** So we've excluded cases like this from our analysis, but it is interesting because maybe some of the times you would want it to do something like that. And I think this is part of where the human element comes in with these agents.

**[12:52](https://www.youtube.com/watch?v=6guQG_tGt0o&t=772s)** Sometimes the agent does something that, depending on your definition of what you wanna see, could be good or it could be bad, and so that's where the human part kind of weighs in.

**[13:02](https://www.youtube.com/watch?v=6guQG_tGt0o&t=782s)** So, like, I keep drawing parallels to other kinds of coding agents because even though this is, like, kind of a niche, like, low-level domain, I don't think that the story is fundamentally different.

**[13:13](https://www.youtube.com/watch?v=6guQG_tGt0o&t=793s)** We see standalone agents are really good at cheaply generating, like, lots of different ideas and lots of possibilities to explore. They're good at slurping in a ton of different context and seeing what helps, and they're really good at doing these, like, level one and level two tasks.

**[13:28](https://www.youtube.com/watch?v=6guQG_tGt0o&t=808s)** Like, for example, we're still not asking AI agents to write the Linux kernel. But what is still needed is robust and, robust quality and performance validation. We need to make sure that the agents aren't cheating, and we need to make sure that the results are actually correct.

**[13:43](https://www.youtube.com/watch?v=6guQG_tGt0o&t=823s)** We need empirical data from hardware in the loop to guide the search and optimization because it's actually really hard to look at low-level code and know how it's gonna perform on the hardware.

**[13:54](https://www.youtube.com/watch?v=6guQG_tGt0o&t=834s)** We still heavily rely on looking on profiling data and things like that. And we also need the human in the loop to supervise the results and guide the work.

**[14:02](https://www.youtube.com/watch?v=6guQG_tGt0o&t=842s)** So design of a modern agent, you have multiple sub-agents that are working together, you have that human in the loop, and a purpose-built harness for that task, and I think this is the pattern we've seen throughout this conference.

**[14:17](https://www.youtube.com/watch?v=6guQG_tGt0o&t=857s)** So just to get a little bit into kind of like what that architecture looks like, and this is what we're, you know, what we're building at Gimlet, you have a supervisor agent which takes in input code, target hardware, and then also human prompting, 'cause humans still can really guide the best paths for optimization.

**[14:35](https://www.youtube.com/watch?v=6guQG_tGt0o&t=875s)** That supervisor is in charge of managing the work. It deploys the synthesis agentic swarm, which collectively work together to come up with ideas for optimizations, and they are basically the idea factory, coming up with new techniques.

**[14:50](https://www.youtube.com/watch?v=6guQG_tGt0o&t=890s)** Those ideas get sent to the verification agent, which is running them in, on actual hardware in a hardware in the loop system to see how they do. And that verification agent needs to be extremely strict about making sure that no funny business is happening, and that's a major part of the challenge.

**[15:09](https://www.youtube.com/watch?v=6guQG_tGt0o&t=909s)** So just a couple more realistic case studies that are not benchmarks. We got really excited because we ran this on a vision transformer model, and I don't know if you can see, but basically the original, uh, vanilla implementation using torch.compile and our generated code using torch.compile, ours was twice as fast.

**[15:27](https://www.youtube.com/watch?v=6guQG_tGt0o&t=927s)** So this was, like, a hooray moment. So the speed-ups were promising, but then it turned out the optimization was just swapping out the original attention module for SDPA, which is a more optimized attention module.

**[15:42](https://www.youtube.com/watch?v=6guQG_tGt0o&t=942s)** And this is the kind of thing that, yes, that's true, that is a valid optimization, but I wouldn't necessarily call it rocket science. So we consider that to be a trivial case study where if you're not using a more optimized attention module, maybe you haven't actually optimized your workload that much yet.

**[15:59](https://www.youtube.com/watch?v=6guQG_tGt0o&t=959s)** But we do still see interesting results for full models when we have human prompting, and one case for this was an audio encoder model where it generated six custom kernels for the workload specialized for the RTX 6000 Blackwell.

**[16:13](https://www.youtube.com/watch?v=6guQG_tGt0o&t=973s)** And the results were strong. It was about 70% faster, both implementations using torch.compile.

**[16:22](https://www.youtube.com/watch?v=6guQG_tGt0o&t=982s)** So just to kind of show an example, we load inline six different fused kernels and then call them in the code. And the nice thing about this approach, even though it's a little weird declaring these as strings, is that you have, like, a completely A- API compatible swap-in replacement for the original module on PyTorch.

**[16:43](https://www.youtube.com/watch?v=6guQG_tGt0o&t=1003s)** So where are we with AI-driven kernel optimization? I think, like I said before, this is not a silver bullet, but it is a promising new tool in the toolbox.

**[16:52](https://www.youtube.com/watch?v=6guQG_tGt0o&t=1012s)** The best applications that we see are things like searching across many bags of tricks. We know that fusion works. We know that tiling works. And we can run lots of experiments really quickly this way by launching them with agents and see what actually performs the best on the workload.

**[17:09](https://www.youtube.com/watch?v=6guQG_tGt0o&t=1029s)** It's also good at porting existing implementations to new hardware, where it takes the insights from that original implementation and specializes them to the hardware available features on the new target.

**[17:21](https://www.youtube.com/watch?v=6guQG_tGt0o&t=1041s)** And also about translating existing optimizations to new scenarios. You can quickly adopt new optimizations. Like, let's say you're changing the quantization of your model. You can still look at differently qu- quantized implementations to guide that optimization.

**[17:38](https://www.youtube.com/watch?v=6guQG_tGt0o&t=1058s)** In terms of the worst applications, we're still not at the point where they're writing the N plus one for FlashAttention, coming up with, like, those genius algorithmic advances.

**[17:47](https://www.youtube.com/watch?v=6guQG_tGt0o&t=1067s)** And they're not currently outperforming a human expert who banged their head on this problem for months, and we shouldn't expect them to be. I think that the most exciting part of this work is allowing those people to focus on the most interesting optimizations and getting us better than baseline on all the problems that they don't have time

**[18:03](https://www.youtube.com/watch?v=6guQG_tGt0o&t=1083s)** for. So what's next in the work? We want to build, uh, abstract models of different machines to help the agents further specialize code to individual hardware. We're also interested in generating basically what is, like, NVIDIA assembly, such as PTX.

**[18:21](https://www.youtube.com/watch?v=6guQG_tGt0o&t=1101s)** You can see an example here. Because the thought is that we can basically do that better with AI than humans 'cause it's so cumbersome. And then also looking at academic formal verification methods for correctness.

**[18:36](https://www.youtube.com/watch?v=6guQG_tGt0o&t=1116s)** Um, also wanna give a huge shout-out to my colleagues. Um, they are the silent, unspoken heroes here. And, um, you know, I love talking about this with people, so please feel free to give me an email if you wanna talk about kernel generation or anything that I covered.

**[18:50](https://www.youtube.com/watch?v=6guQG_tGt0o&t=1130s)** And we are hiring, so if this problem interests you, we'd love to chat.

**[18:55](https://www.youtube.com/watch?v=6guQG_tGt0o&t=1135s)** Thanks. [upbeat music]
