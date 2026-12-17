---
title: "The Unbearable Lightness of Agent Optimization — Alberto Romero, Jointly"
video_id: "zfvEMNmVlNY"
url: "https://www.youtube.com/watch?v=zfvEMNmVlNY"
upload_date: "2025-11-24"
date_precision: "exact"
duration: "17:58"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2186
---

# The Unbearable Lightness of Agent Optimization — Alberto Romero, Jointly

[Watch on YouTube](https://www.youtube.com/watch?v=zfvEMNmVlNY) · uploaded 2025-11-24 · 17:58 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/zfvEMNmVlNY-unbearable-lightness-agent-optimization))

## Transcript

**[00:03](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=3s)** Right. Hello, everyone. Uh, today I will present Meta-Adaptive Context Engineering, or Meta-ACE for short, which is a new framework designed to optimize AI agents beyond single dimension approaches. We will explore how orchestrating multiple adaptation strategies can overcome the limitations of existing context engineering methods.

**[00:25](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=25s)** Now, a little introduction about myself. Uh, so I'm Alberto Romero. I'm the co-founder and CEO at Jointly. And for context, at Jointly, we build domain-specialized agents for regulated industries where policy adherence constraints are particularly strict.

**[00:41](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=41s)** Most of our research work is in the area of self-optimizing agent architectures, uh, using systematic approaches.

**[00:49](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=49s)** Now, about myself, I have spent, uh, twenty plus years at the intersection of AI and data. Uh, some of my recent experience includes being the CTO and co-founder of Humn.ai, uh, think ML-based risk prediction for mobility, which was acquired by Aioi in twenty twenty-three.

**[01:07](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=67s)** And in my previous role, I headed up Citibank's GenAI engineering team.

**[01:13](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=73s)** Now, here's our agenda for today. Um, we'll begin with the motivation and problems that current systems face. Then we'll review the ACE framework and its limitations.

**[01:26](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=86s)** Um, after surveying recent research, uh, insights, we'll introduce the Meta-ACE approach. We'll discuss its architecture and strategy toolbox, show some results, um, and finish with future directions and challenges.

**[01:43](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=103s)** Now, the Agentic Context Engineering framework, or ACE for short, uh, for which you've got the paper link, uh, on the slide there. So it's, it's a very popular framework, um, and the paper, um, came out a few months ago.

**[01:58](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=118s)** Um, basically organizes adaptation into three roles. First of all, there's a generator that produces reasoning paths. Then there's a reflector that extracts lessons. And finally, there is a curator that synthesizes these lessons into incremental updates.

**[02:14](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=134s)** ACE, uh, uses incremental delta updates and a grow and refine mechanism to prevent context collapse and maintain relevance.

**[02:23](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=143s)** Now, most importantly, it can improve without labeled data by learning directly from execution feedback.

**[02:32](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=152s)** Now, so ACE has been, um, quite successful and has achieved substantial gains across some of the most popular agent benchmarks like AppWorld or FiNER, uh, of almost an eleven percent compared to previous state-of-the-art approaches such as GEPA or DC.

**[02:50](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=170s)** Um, and it's also achieved an eight point six percent, um, uh, gain on financial reasoning tasks.

**[02:58](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=178s)** Um, there are four fundamental limitations, um, for ACE that I'm going to reflect on and, um, just discuss on the next slide. Um, and those form the basis for, um, for Meta-ACE, basically.

**[03:15](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=195s)** Now, as I was saying, um, despite its strengths, ACE has got four critical failure modes. First, it is highly dependent on the reflector. Um, so when reflection fails, the context becomes noisy and even harmful.

**[03:32](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=212s)** Uh, secondly, there's feedback brittleness, which means that when ground truth signals are weak or absent, ACE may reinforce incorrect behaviors.

**[03:43](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=223s)** Third, the, the task complexity blindness, um, which leads to treat simple and complex tasks the same, which can be a waste of resource, uh, and also missed opportunities, um, for optimization.

**[03:59](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=239s)** And then finally, um, ACE optimizes only the context dimension, so ignores compute, memory, and parameter updates.

**[04:08](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=248s)** Now, the twenty-four and twenty-five research landscape offers, um, four key insights, in my views. First of all, uh, verification mech-mechanisms, uh, like self-evaluation, multi-model consensus, and execution checks are really important for robustness of any solution.

**[04:28](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=268s)** Secondly, uh, adaptive compute allocation shows that small models can outperform much larger ones by selectively increasing inference steps.

**[04:39](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=279s)** The third one is that structured memory architectures, uh, outperform linear context, context accumulation by organizing facts as graphs or multi-granular memories.

**[04:51](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=291s)** And then finally, test-time training bridges inference and learning, uh, and enables, uh, temporary parameter updates to yield large accuracy gains. So these advances suggest that we need a hybrid multi-dimensional system.

**[05:08](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=308s)** Now, Meta-ACE, um, addresses ACE's limitation by adding a meta-controller that learns to orchestrate multiple adaptation strategies based on a task's complexity, uncertainty, verifiability, and also resource constraints.

**[05:25](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=325s)** So instead of applying the same procedure to every problem, Meta-ACE profiles each task and allocates the right combination of strategies across context, compute, verification, memory, and parameter dimensions.

**[05:40](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=340s)** Um, so this adaptive, uh, learned coordination is what enables it to outperform single dimension methods.

**[05:50](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=350s)** Now, the, the Meta-ACE framework consists of four layers, so getting into the architecture. Um, the first layer is the task profiling one, which assesses complexity, uncertainty, verifiability, and resource budgets.

**[06:06](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=366s)** Then there is a lightweight meta-controller that selects and allocates adaptation strategies accordingly.

**[06:13](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=373s)** The next layer down is a strategy execution one, and that carries out the reflection, adaptive compute, hierarchical verification, structured memory retrieval, and selective, uh, test-time training. And then finally, uh, there's a feedback aggregation layer that collects the outcomes and updates the meta-controller's policy through meta-learning.

**[06:36](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=396s)** So this layer design allows the system to learn from its experience and, uh, continuously refine its decision-making.

**[06:47](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=407s)** In terms of the task profiling, um, there are four key dimensions that are being assessed. The first one is, uh, semantic co-complexity. So this is basically an embedding-based similarity to, uh, known task distributions that gets produced.

**[07:05](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=425s)** Uh, second one is uncertainty quantification. Uh, think of it as a relative softmax, uh, scoring pr- that predicts model confidence.

**[07:15](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=435s)** The third one is verifiability assessment, so whether we can execute and validate the output.

**[07:22](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=442s)** And then the fourth one is resource availability. So we take into consideration the context window, the compute budget, and even other constraints such as time.

**[07:33](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=453s)** So the output of this layer, of the task profiling layer, is a thirty-two dimensional task embedding, which is what feeds, uh, as input into the meta-controller.

**[07:45](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=465s)** Now, in terms of the strategy toolbox, um, Meta-ACE draws from six strategies. First one is minimal context, which uses concise prompts for simple tasks.

**[07:58](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=478s)** Uh, then we use ACE reflection, uh, which retains the generator-reflector-curator loop for incremental knowledge accumulation, um, as established by, uh, standard ACE.

**[08:11](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=491s)** Then we also use adaptive compute, which scales the number of reasoning steps or samples based on the task difficulty.

**[08:19](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=499s)** We also use, uh, hierarchical verification that combines self-evaluation and multi-model consensus and execution checks.

**[08:28](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=508s)** Uh, adaptive memory, uh, that retrieves relevant information from structured multi-granular memories. And then finally, we use selective test-time training, which applies temporary parameter updates such as LoRA adapters for high-stakes tasks.

**[08:44](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=524s)** So the meta-controller learns to combine these tools effectively over time.

**[08:51](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=531s)** Now, the, um, reward formula, um, upon which the, the learning strategy is selected accounts for the following components. Um, the first one is the correctness of an action or prediction, which is accuracy.

**[09:07](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=547s)** Then we also have the penalty associated, um, with resources used or negative outcomes, so one minus cost. And then is the trustworthiness of the models, which is self-expressed certainty.

**[09:21](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=561s)** So the confidence calibration basically, uh, with weighted importance determined by the hyperparameters alpha, beta, and gamma.

**[09:31](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=571s)** In terms of the, um, uh, meta-learning loop, um, we have four sources of feedback collection. Uh, first of all is task outcomes, the success, failure, or correctness, um, of the task.

**[09:46](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=586s)** Then we've got the strategy performance. So what is the individual contribution of each strategy to the overall performance of the task?

**[09:56](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=596s)** Then we also have efficiency metrics such as the compute, latency, memory. And then finally, we've got confidence calibration. So were predictions accurate?

**[10:10](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=610s)** Um, so moving on to, um, how we go on about, uh, solving the, um, uh, the limitations from ACE. The first one was the weak reflector problem. So ACE's issue is that there is, uh, a fifty to sixty percent performance drop when reflector quality degrades.

**[10:30](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=630s)** Um, with Meta-ACE, we introduce, um, uh, three things, basically. So first of all is, uh, quality gates. Um, so it's a learned classifier that blocks harmful deltas. And secondly, there's a multi-signal reflector, uh, or reflection, which basically, um, is an ensemble of specialist models, uh, when there is a level of uncertainty.

**[10:56](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=656s)** Uh, and then the third one is adaptive strategy allocation. So the meta-controller learns when reflection fails, and then it routes to verification or test-time compute instead.

**[11:09](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=669s)** Um, so we, we can expect to maintain an eighty percent plus performance even when the, uh, reflector degrades around, uh, thirty percent.

**[11:21](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=681s)** Now, the, the second, um, limitation we had was, um, the feedback quality brittleness. So what we observe with ACE is that there can be significant degradation without reliable ground truth signals.

**[11:36](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=696s)** Uh, with Meta-ACE, we introduce a hierarchical verification cascade, um, where we can expect a fifty to sixty percent reduction in errors from poor feedback, and that's through three tiers.

**[11:49](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=709s)** The first tier is self-verification, which is just fast filter. We just accept if the confidence level is over a certain value. Second tier is a multi-model consensus, so we leverage a diverse range of models such as GPT-4, Claude, and DeepSeek, and we do confidence-weighted voting.

**[12:11](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=731s)** And then the tier three is execution-based verification, uh, where we leverage code sandbox, APA, API validation, and schema compliance.

**[12:23](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=743s)** Um, the, the third, um, limitation we had was, uh, task complexity mismatch. Um, so in a sense, the fact that ACE, uh, uses uniform processing, um, also for simple tasks, which can be a, a waste of resource.

**[12:42](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=762s)** So Meta-ACE adapts, uh, strategy allocation dynamically rather than using the same heavy pipeline for everything. The alphas are allocation weights for the six optimization strategies, and they represent how much computational budget is assigned to each strategy for a given task.

**[13:01](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=781s)** So simple tasks, um, require minimal processing, can save, uh, nine... around a ninety percent, uh, compute compared to standard ACE. Moderate tasks, um, is more of a balanced approach, um, that include ACE plus verification.

**[13:21](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=801s)** And then complex tasks, um, basically heavy test time compute, multiple attempts, and memory retrieval.

**[13:31](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=811s)** Um, so just to conclude with some results, um, and, and these are initial results. Uh, we have observed, um, around an eight to eleven percent, uh, improvement on agent benchmarks.

**[13:46](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=826s)** Um, we have also observed a six to eight points improvement on, on some domain-specific tasks. Um, also a thirty to forty percent reduction in compute costs, um, through the allocation of, um, adaptive strategies.

**[14:04](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=844s)** Um, and overall, there's, um, there's more robustness, more consistency. Um, and, you know, we can generalize better. We can use the framework across, uh, a diverse, uh, range of, of domains.

**[14:19](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=859s)** So the conclusion is that, um, Meta-ACE can, can orchestrate a context, compute, and verification, and memory and parameter adaptation, um, and produce a robust, uh, self-improvement, um, framework for agents.

**[14:35](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=875s)** Um, future work will implement, uh, and evaluate the full system across, uh, a, a more diverse range of domains, and we'll continue exploring meta-learning, um, and this would involve also incorporating, um, additional strategies as well.

**[14:56](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=896s)** Now, I also wanted to touch on, um, additional applications of Meta-ACE that I think are, are quite relevant. Um, so first one is, um, for multimodal AI systems. So for example, deciding when to use vision versus, uh, language processing, again, can be, um, a, uh, like a, a meta-adaptive, uh, strategy decisioning.

**[15:22](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=922s)** Um, also when you have, uh, compound AI systems that, um, require different models for different stages, um, and the complexity is, um, you know, is substantial, uh, we can actually, um, uh, in a, in a meta-adaptive manner, uh, select the most effective, uh, strategies to, to

**[15:46](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=946s)** resolve a task end-to-end. Um, also, um, for human collaboration. Um, so in other words, to determine when to have a human in the loop. And also for continual learning systems, um, where we are balancing exploration versus exploitation.

**[16:07](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=967s)** Um, so the, the core takeaway is that optimization requires a meta layer of intelligence, um, and that has to be trained, um, and, you know, um, it requires, um, a lot of trial and error before it can actually, um, perform at the right level.

**[16:27](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=987s)** In terms of the future direction and challenges, um, there are still several challenges that remain. So the meta-controller's training, um, may be unstable, um, due to sparse rewards, and th-this can be mitigated through curriculum learning.

**[16:42](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=1002s)** Uh, also robust advantage estimation and, um, regularization of entropy.

**[16:49](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=1009s)** Also, the computational overhead from profiling and multiple, uh, strategies, um, needs to be reduced with efficient models. Um, we can leverage things like lazy execution, batching, and caching.

**[17:04](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=1024s)** Um, also, uh, the ver-verification, uh, cascades can be brittle if all models, um, make the same mistake. So we need diverse models, um, with confidence weighting and human oversight, um, as well as active learning.

**[17:22](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=1042s)** Uh, meta-learning loops require substantial data. Uh, synthetic task gen, uh, task generation or policy learning, uh, transfer from related domains and simple, efficient algorithms, uh, can also help as well.

**[17:37](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=1057s)** And finally, uh, addressing these chan- these challenges, um, is going to be key to scaling, uh, Meta-ACE and applying it across, um, a wide range of domains.

**[17:48](https://www.youtube.com/watch?v=zfvEMNmVlNY&t=1068s)** So that was all from me. Thank you very much for listening. Um, and yeah, uh, appreciate you being there. Thank you.
