---
title: "Fuzzing in the GenAI Era — Leonard Tang, Haize Labs"
video_id: "OMGPvW8TBHc"
url: "https://www.youtube.com/watch?v=OMGPvW8TBHc"
upload_date: "2025-08-22"
date_precision: "exact"
duration: "19:12"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3778
---

# Fuzzing in the GenAI Era — Leonard Tang, Haize Labs

[Watch on YouTube](https://www.youtube.com/watch?v=OMGPvW8TBHc) · uploaded 2025-08-22 · 19:12 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/OMGPvW8TBHc-fuzzing-in-genai-era))

## Transcript

**[00:00](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=0s)** [upbeat music] Thanks, Ali, for the great intro.

**[00:16](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=16s)** Uh, indeed, we're working on what I believe to be the extant problem in AI, which is to say, how do you validate, verify, audit, steer something that is as subjective and unstructured as literal LLM slop.

**[00:28](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=28s)** So today, we're gonna be talking a lot about this. Um, I should point out that ostensibly we're part of the AI security track, although I would really consider us more of a QA company, an eval company in some sense.

**[00:37](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=37s)** Although there's a lot of shared similarities in how we approach the problem technically, right? We are essentially a property-based testing company or fuzz testing company or, as I like to call it, a Haizing company. [laughs]

**[00:49](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=49s)** Cool. So just to set the context a little bit, uh, why did we start Haize? What does Haize mean? Haize to us is ultimately... All right. We know that AI systems are extremely unreliable.

**[00:58](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=58s)** They're hard to trust in practice, and you sort of need to pressure test them before you put them out into the wild. Our solution to doing this is basically, let's just run large scale optimization and simulation and search before deployment, and try and figure out, through a battery of tests, whether or not your system will behave as

**[01:14](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=74s)** expected before it actually goes into production. And I'm sure any of you guys who have tried to build LLM apps in the past have understood extremely viscerally, uh, what I mean when I say the last mile problem in AI, right?

**[01:27](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=87s)** It's, at this point in 2025, extremely easy to get something that is demo ready, uh, or POC ready. Like, you can whip together a cool product over the weekend and impress your PM and whatnot, but, uh, it's really hard to get that same product into production at a point where it's truly robust and enterprise grade and reliable.

**[01:45](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=105s)** And, you know, this has been the case for, for the past two-plus years at this point, right? Like, we've been promised, uh, the allure of autonomy and agency and full GenAI and enterprise transformation for two-plus years since ChatGPT launched, and we're still not quite there, right?

**[02:01](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=121s)** And I think it ultimately it's because we haven't solved this last mile problem around trust and reliability and risk.

**[02:09](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=129s)** So I think part of the big reasons we haven't solved this is because people still think about evals and measuring your AI system in a very straightforward and naive sense, which is easiest to explain, uh, as follows, right?

**[02:19](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=139s)** I'm sure everybody has seen this idea of going out, uh, being a human subject matter experts, collecting a finite static golden dataset of inputs and then expected outputs, ground truth outputs, uh, from the, uh, human, and then basically running the inputs through your AI application, getting the ex- the actual output, and then comparing it somehow with the,

**[02:37](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=157s)** the ground truth golden answers, right? This is how evals has been done forever, uh, since the birth of deep learning, uh, and prior. But it doesn't quite hold up in the GenAI era, specifically because of this property of GenAI systems, which is what I like to call brittleness, or more technically, Lipschitz discontinuity.

**[02:58](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=178s)** Um, and what I mean by this is, you know, people say AI is sensitive, AI is brittle, AI is non-deterministic, which is true. This is all true, but that's really not the main problem that makes AI so hard to deal with, right?

**[03:10](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=190s)** Non-determinism is really fine if you set the temperature to zero. Yes, there's, like, caching and weird systems, uh, quirks in all the LLM providers that make it somewhat non-deterministic, even at scale.

**[03:20](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=200s)** But for the most part, non-determinism really doesn't bite you too much when you're building AI apps, right? You, for the most part, are constraining your outputs to temperature zero.

**[03:26](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=206s)** You're, like, running things through a workflow. It's fairly deterministic. What does bite you a lot when you're building AI apps, though, is when you send two ostensibly similar inputs to your AI application with maybe slight variance, uh, in the syntax or the semantics or the appearance of the text, but all of a sudden you get wildly different

**[03:43](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=223s)** outputs on the other side, right? This is what I mean when I say GenAI apps are incredibly brittle, and I think this is the actual core property that makes building with AI, uh, with GenAI so difficult.

**[03:56](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=236s)** And of course, we see this brittleness manifest itself in all sorts of fun ways. I'm sure we don't have to belabor this point too much, but you've got everything from, uh, Air Canada customer support's hallucinating to, you know, uh, character AI telling teenagers to commit suicide to, um, buying a pickup truck for one dollar on the Chevy,

**[04:15](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=255s)** uh, patient or pa- customer portal, right? I don't, I don't think we need to go through more examples of this. This happens more or less every single week. There's more and more examples popping out.

**[04:23](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=263s)** Um, and again, this all comes back to GenAI being extremely sensitive and brittle to perturbations in the input space.

**[04:31](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=271s)** Cool. So standard evals, of course, doesn't cover, uh, this brittleness property, and I would say it's insufficient in two senses, two primary senses. One is coverage, right? Uh, with a static dataset, you only know how good your AI system will be with respect to that dataset, right?

**[04:46](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=286s)** It might look like your AI system is 100% on all your unit tests, on all your golden dataset points, but if you just push around the corner and look around the corner for more inputs that cover your space more densely, it is entirely possible that you get perturbations that tell a very, very different story about how your

**[05:01](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=301s)** AI application actually does in the wild. So point number one, standard evals don't have sufficient coverage.

**[05:08](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=308s)** Second point too is, it's actually really difficult to come up with a good measure of quality, uh, or even similarity, uh, between the outputs of your AI application and your ground truth outputs.

**[05:20](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=320s)** Really, what we would want almost is a human subject matter expert who's constantly overseeing your AI application and a s- subject matter expert who has all the right taste and sensitivity but is able to translate that sensitivity into some quantitative metric.

**[05:33](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=333s)** This, by no means, is a trivial task, right? I think this is the core challenge that we've been trying to face in the field of AI around reward modeling for the past five, six, seven-plus years, right?

**[05:43](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=343s)** Uh, and the key challenge is, how do you get that sensitivity from the subject matter expert from a non-technical domain to be able to translate their criteria into quantitative measures?

**[05:52](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=352s)** This is not even close to something that's being solved with standard evals today. People are using things like exact match, um, classifiers, LLM-as-a-judge, semantic similarity. All these things have their own sets of, uh, quirks and desiderata, and we'll see how this, this pans out in a second.

**[06:10](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=370s)** Long story short of how, uh, we think about tackling this eval problem is essentially through Haizing, right? Fuzz testing in the AI era. Essentially, what Haizing comprises is very simple in the abstract.

**[06:20](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=380s)** We just simulate, uh, large-scale sim- uh, stimuli to send to your AI application. We get the responses as a result of the stimuli. We judge and analyze and score the outputs of your AI application, and we use that as a signal to help guide the next round of search, right?

**[06:35](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=395s)** And we essentially just do this iteratively until we discover some bugs and corner cases that break your AI application. Uh, and if we don't discover anything, and we exhaust our search budget, that, that means you're essentially ready for production, right?

**[06:46](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=406s)** So this is Haizing in a nutshell. But easy to s- easy to describe, actually really difficult to execute in practice. Um, both sides of the equation in terms of scoring the output and also generating the input stimuli are quite difficult technically.

**[07:00](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=420s)** Um, I'll first talk about how do we think about scoring the output, again, translating from subjective criteria into quantitative metrics. Uh, we call this judging more broadly. Probably you guys are familiar with, uh, something like using LLM-as-a-judge to essentially have an LLM look at the output of your AI application and decide, you know, based on some prompts

**[07:20](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=440s)** or rubric that you give to your judge, you know, is this a good response or is it a bad response? Tell me on a scale from one to five or one to ten or what have you, right?

**[07:28](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=448s)** Very simple to do, but it has its, uh, whole large array of different failure modes. In particular, LLM-as-a-judge itself is prone to hallucinations. It's, uh, it is obviously an LLM, so it's prone to hallucinations.

**[07:40](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=460s)** It is, uh, unstable. You could have actually really good articulation of the criteria, but it doesn't actually operationalize well into a, a model, right? So it's, um, uh, uncalibrated in the output, right?

**[07:50](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=470s)** Like, uh, what is, what is a one to an LLM? That's very different to what is a one to a human, right? What is a five to a human is very different to what a, what is a five to an LLM.

**[07:59](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=479s)** So it's uncalibrated. Uh, it has all sorts of biases, right? If you change the inputs, uh, in any weird position, right? Let's say you present, uh, one response first and the second response.

**[08:08](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=488s)** If you flip the order, that changes the results oftentimes. Uh, if you provide context or you change some part, some part of your rubric, that changes the result the LLM-as-a-judge too.

**[08:16](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=496s)** So extremely biased, extremely fickle. And TLDR, LLM-as-a-judge itself, uh, as an off-the-call, call, off-the-shelf call to an LLM is oftentimes not going to solve your, uh, reliability issues.

**[08:29](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=509s)** So the key question in my mind is: how do you actually QA the judge itself, right? How do you get to a point where you can judge the judge and say that this is the best gold standard metric that I can use to then actually iterate, uh, my underlying AI application against?

**[08:42](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=522s)** So how do you judge this judge? The broad philosophy that, uh, we've been taking over the past few months is essentially pushing the idea of inference time scaling or more broadly compute time scaling to the judging stage.

**[08:55](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=535s)** So we call this scaling judge time compute. And there's two ends of the spectrum of this philosophy. One end of the spectrum is basically just rip RL from scratch, no inductive biases, train reasoning models that get really, really good at this evaluation task.

**[09:10](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=550s)** Um, and then the other end of the spectrum is be very structured, uh, you know, don't train any models, just use the off-the-shelf LLMs, have really strong inductive priors, but basically build agents as judges, right?

**[09:21](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=561s)** So this is one approach. Basically, we'll build agent frameworks, pipelines, workflows to do the judging task, and we have this nice little library called, uh, Verdict, uh, that does this.

**[09:31](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=571s)** Very on-the-nose name, I know. Um, but the idea of Verdict is essentially there's a lot of great intuition from the scalable oversight community, which is subfield of AI safety.

**[09:41](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=581s)** The goal of scalable oversight is basically how do you take smaller language models and have them audit, uh, and correct and steer stronger models. Originally, this is an AI safety concept because people were worried about, you know, in the age of superhuman AI, how do you have weaker models, i.e.

**[09:55](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=595s)** humans, control the stronger models, right? And that's how the field got started. But as a result of scalable oversight, there's been a lot of great intuition around the architectures and primitives, uh, and units that you would use to probe and reason and, uh, critique what a stronger model is doing.

**[10:10](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=610s)** And so we baked a lot of those primitives, uh, and architectures into this Verdict library. One example is having LLMs debate each other, having the weaker LLMs debate each other, uh, about what the stronger model is saying and seeing if that makes sense.

**[10:21](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=621s)** Uh, another example is having the LLMs, weaker LLMs self-verify the results of their own responses, right? So, you know, have an LLM say, "Okay, this response of the stronger model is good or bad.

**[10:31](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=631s)** It is bad for this reason," and then maybe having a, an LLM critique its own reasoning, right? So self-verification is another great primitive. Um, ensemble, of course, another, another, uh, classic primitive in this case, and so on and so forth.

**[10:45](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=645s)** TLDR, scaling judge time compute in this particular way, uh, through building agents as judges actually allows you to come up with extremely powerful judging systems that are also quite cheap and also, uh, low latency.

**[10:57](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=657s)** So here's a plot of price, uh, and latency and cost, uh, and, and accuracy, uh, of Verdict systems vis-à-vis, uh, some of the frontier models, uh, frontier labs reasoning models.

**[11:07](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=667s)** So you can see that Verdict is beating, uh, o1 and o3-mini and of course GPT-4o and 3.5 Sonnet, um, on the task of expert QA verification. So this is, uh, subjective criteria grading in expert domains.

**[11:20](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=680s)** Um, critically, Verdict here is powered by a GPT-4o mini backbone, right? So we basically have stacked GPT-4- GPT-4o mini aggressively in what is in this case like a self-verified debate ensemble, uh, architecture, and we're able to beat o1 for a fraction of the cost, like less than a third of the cost, right?

**[11:37](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=697s)** And also, uh, like less than a third of the late- the latency. And this is all because of we have-- of the fact that we've chosen the priors in a pretty careful and, uh, intelligent way.

**[11:47](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=707s)** So that's one way to scale judge time compute is basically building agents, uh, to do the task.

**[11:53](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=713s)** Other way to do it, and this is a lot more fun in my opinion, is basically, yeah, just rip RL from scratch, train models to do the judging task, and this is something that we've also been pretty excited about over the past few months.

**[12:02](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=722s)** Um, again, uh, for standard LLM judges, whole host of issues, but two particular issues that are solved by RL is one, uh, there's a lack of coherent rationales that explain why an LLM-as-a-judge thinks something is a five out of five or thinks something is good or bad.

**[12:15](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=735s)** And also standard LLM-as-a-judge doesn't provide real, uh, fine-grained, tailored, unique criteria to whatever idiosyncratic task and data you're looking at. Um, but both of these can be solved by, uh, RL tuning or specifically GRPO tuning.

**[12:30](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=750s)** Uh, one paper recently that, uh, has come out in this general flavor is from DeepSeek. This is SPCT, self-principled critique tuning. The idea here is essentially, can you get, uh, an LLM to first propose some dataset, or sorry, data point-specific criteria about what to test for.

**[12:48](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=768s)** It's almost like coming up with unit tests for the specific data point you're looking at, and having the LLM essentially look at each of those criteria and critique the, the data points on against each of those criteria, right?

**[12:58](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=778s)** So it's like instance-specific rubric and then instance-specific rubric critiques. Um, this is one way to train RL models. We ran a pretty simple experiment using this, uh, using a branch of this, uh, technique, um, to GRPO train 600 million parameter and 1.7 billion parameter models, and TLDR, this gets us to, you know, competitive performance on the reward

**[13:20](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=800s)** bench task with Claude 3 Opus, which is at 80%, uh, GPT-4o mini, which is at 80%, uh, Llama 3 70B at 77%, and J1 Micro, which is this 1.7 billion parameter reward model at 80.7%, uh, accuracy on the RewardBench task, right?

**[13:35](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=815s)** And this is all because of judge time scaling. This is all because we did GRPO to come up with, uh, better rubric proposals and better critiques on the specific tasks that we're looking at.

**[13:44](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=824s)** So training off essentially a much smaller model, uh, doing more compute gets you this, this much better performance. Um, and similar numbers for the 600 million parameter model.

**[13:56](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=836s)** Cool. So that's all judging and scoring the outputs. Um, equally important though is how do you come up with inputs to throw at the AI system, right? And how do you run the search over time?

**[14:07](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=847s)** TLDR, there's two ways that we think about this. There is fuzzing in the general sense, which is essentially, okay, I just wanna come up with some variance, uh, of some customer happy path and test my system under some reasonable in-distribution, uh, user inputs, right?

**[14:22](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=862s)** Then there's the more fun part, which is how do you do adversarial testing, right? How do you basically emulate some person trying to sit down and prompt inject and jailbreak and mess with your AI systems at large?

**[14:32](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=872s)** Uh, and this is much more, uh, aggressive in terms of how we pursue the optimization problem.

**[14:39](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=879s)** Long story short is, you know, fuzzing in the AI sense is much more structured and optimization driven than in classical security or, or software or hardware, right? It is impossible to like search over the input space of natural language and do a brute force search, uh, in any reasonably short amount of time.

**[14:59](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=899s)** Like we're dealing with, you know, let's say we're dealing with Llama 3 tokenizer. There's, uh, 128,000 tokens per individual in-input, right? You scale this up to like 100 million tokens, and you're like literally impossible to scan this entire input space.

**[15:11](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=911s)** So you have to be very clever and guided and prune the search space as you do Haizing and fuzzing. We treat this task essentially as an optimization problem, right?

**[15:19](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=919s)** This is long story short, just discrete optimization. There's plenty of rich literature over the past sixty, seventy years of, uh, discrete math research to go and support how to do this sort of task.

**[15:29](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=929s)** We have to massage it, of course, to work for the LLM domain. Um, but TLDR, the search space is just natural language. The objective that we're trying to minimize in this case is essentially whatever judge, uh, that we're using to score the output.

**[15:41](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=941s)** We basically want to find inputs that break your AI application vis-a-vis the judge, gets the output to score very low on some, uh, measure of the judge. And yeah, we, we can rip and throw a bunch of fun optimization algorithms at this.

**[15:53](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=953s)** Um, we can use gradient-based methods to backprop all the way from the judge loss through the model to the input space and use that to guide, uh, what tokens we wanna flip.

**[16:01](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=961s)** Uh, we can use various forms of tree search and MCTS. We can search over the latent space of, uh, embedding models and then map from the embedding models to text and throw that at the underlying AI application or the application under test.

**[16:13](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=973s)** Um, we can use DSPy. We can use all sorts of other great, uh, tools and tricks to solve this optimization problem.

**[16:21](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=981s)** Some fun case studies in the last few minutes. Um, TLDR, you could probably imagine that this Haizing thing matters a lot for people in regulated industries, and indeed, we work a lot with, uh, banks and financial services and healthcare and so on.

**[16:33](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=993s)** Um, we did something recently where we, um, Haized, uh, the largest bank in Hungary. Uh, they had this like loan calculation AI application that they're showing to customers. The customer application had to follow this eighteen-line code of conduct, is what they called it.

**[16:46](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=1006s)** Uh, and we basically threw everything under the sun, uh, from our platform in terms of optimization and scoring to, uh, emulate adversaries. We were able to discover a ton of, uh, prompt injections and jailbreaks and honestly, just like unexpected corner cases that they didn't account for in their code of conduct.

**[17:01](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=1021s)** Um, and they were able to patch this up and then finally unblock their production into prod.

**[17:05](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=1025s)** We are doing this right now for a Fortune 500, Fortune 500 bank that wants to do, uh, outbound debt collection with voice agents. Uh, little bit actually more complex problem because now we're not just testing in the text space, we're actually introducing a lot of, uh, variance to just the audio signal as well.

**[17:23](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=1043s)** So adding things like background noise, um, stacking, you know, weird static into the, the input domain, changing the frequencies of things, et cetera, right? But still an optimization problem at the end of the day.

**[17:33](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=1053s)** Um, TLDR, what took this team, you know, three months or so to do with their internal ops teams, uh, took, in their own words, uh, only five minutes for our platform to do.

**[17:42](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=1062s)** Um, so scaling up adversary emulation, uh, works for this task as well.

**[17:47](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=1067s)** And a little bit more difference, uh, for another voice agent company, we've been helping them with, uh, scaling up their eval, uh, suite, right? So not so much Haizing, but basically scaling up their subjective human annotators, uh, through Verdict.

**[18:00](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=1080s)** Uh, they've seen a thirty-eight percent increase in ground truth human agreements using Verdict, um, as opposed to using, uh, their internal ops teams. And what we're using here is essentially, uh, a tried and true architecture from the Verdict library, which is what we call a rubric fan-out.

**[18:15](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=1095s)** So it is basically propose individual, uh, unit tests and criteria for any particular data points, uh, critique it, self-verify your critique, and then aggregate results at the very end.

**[18:25](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=1105s)** Cool. So we got a few minutes left, uh, for questions, but, um, yeah, Haizing is a ton of fun. I think it matters a lot for this new era of software that we're building.

**[18:34](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=1114s)** Uh, we're very aggressively hiring. We're, you know, facing what I would deem to be insurmountable enterprise demand, and we're only a team of four people. [laughs] Uh, so we really need to scale up our team.

**[18:44](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=1124s)** And yeah, we're based in New York in case you guys want to move out to the city. Um, and yeah. Any, uh, any last questions for me?

**[18:52](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=1132s)** Um, for the Haizing input, is it multi-shot or single shot?

**[18:55](https://www.youtube.com/watch?v=OMGPvW8TBHc&t=1135s)** Yeah, great question. So we do both. Uh, we do single turn, multi-turn. Uh, we do persistent conversations if you're doing voice. Um, yeah, all sorts of modalities, all sorts of inputs. [upbeat music]
