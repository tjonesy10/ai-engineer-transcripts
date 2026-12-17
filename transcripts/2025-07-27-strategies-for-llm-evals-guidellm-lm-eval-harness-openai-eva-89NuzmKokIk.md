---
title: "Strategies for LLM Evals (GuideLLM, lm-eval-harness, OpenAI Evals Workshop) — Taylor Jordan Smith"
video_id: "89NuzmKokIk"
url: "https://www.youtube.com/watch?v=89NuzmKokIk"
upload_date: "2025-07-27"
date_precision: "exact"
duration: "32:28"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 5400
---

# Strategies for LLM Evals (GuideLLM, lm-eval-harness, OpenAI Evals Workshop) — Taylor Jordan Smith

[Watch on YouTube](https://www.youtube.com/watch?v=89NuzmKokIk) · uploaded 2025-07-27 · 32:28 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/89NuzmKokIk-strategies-llm-evals-guidellm-lm-eval-harness))

## Transcript

**[00:00](https://www.youtube.com/watch?v=89NuzmKokIk&t=0s)** [on hold music] Hello, everybody.

**[00:16](https://www.youtube.com/watch?v=89NuzmKokIk&t=16s)** Um, my name is Taylor Smith. I am an AI developer advocate slash evangelist slash technical marketing and other titles depending on where I am. Um, I work at Red Hat in our AI business unit 'cause yes, we do also do AI too now.

**[00:35](https://www.youtube.com/watch?v=89NuzmKokIk&t=35s)** Great. Um, I'm really happy to be here. This is my first time at this conference, so I'm new to the conference, new to speaking at this conference, ready to have a good time and also relax in about an hour and a half and just learn stuff.

**[00:49](https://www.youtube.com/watch?v=89NuzmKokIk&t=49s)** Stoked that this was at nine AM. Um, my presentation clicker isn't working, so I'm gonna be a little bit glued over here. But to kind of overview what we're gonna do today, I'm gonna talk a little bit about kind of the issues of setting up a large language model in production and the reason why you need evaluations

**[01:07](https://www.youtube.com/watch?v=89NuzmKokIk&t=67s)** and benchmarks and all of these things, and why that is so critical. And then I do have some hands-on activities that we'll get to do to use some evaluation, um, methods and benchmark tools to kind of get a sense of what is out there to use, how we can use those tools, what that might look like to

**[01:26](https://www.youtube.com/watch?v=89NuzmKokIk&t=86s)** put it all together for an actual production system. So

**[01:31](https://www.youtube.com/watch?v=89NuzmKokIk&t=91s)** ready? Are you excited?

**[01:33](https://www.youtube.com/watch?v=89NuzmKokIk&t=93s)** Mm-hmm. Yeah.

**[01:33](https://www.youtube.com/watch?v=89NuzmKokIk&t=93s)** Yay. First thing in the morning, love that. I'm glad it's nine AM 'cause that feels like a reasonable start time. I don't like that eight AM stuff that happens.

**[01:42](https://www.youtube.com/watch?v=89NuzmKokIk&t=102s)** Um, setting up generative AI tech in production, if you think about it, crazy pants, okay? And there's so many things that could go wrong. This is such a complex type of technology that is very creative.

**[01:56](https://www.youtube.com/watch?v=89NuzmKokIk&t=116s)** Setting this up to be scalable and reliable and safe is challenging, okay? That's why we need evaluations, that's why we need all of these tests and we need to be careful, we need to understand the technology we're working with when we're looking to implement this as well.

**[02:10](https://www.youtube.com/watch?v=89NuzmKokIk&t=130s)** So hard to do. Most organizations, so they don't typically start off with a multi-agent framework, right, and go crazy. Typically, they're gonna have a kind of standard repeatable path to maturity.

**[02:26](https://www.youtube.com/watch?v=89NuzmKokIk&t=146s)** They might start out with, "Okay, how can I automate some things with AI? Can I have like a chatbot type of situation?" That's kind of the standard that everybody starts out with.

**[02:34](https://www.youtube.com/watch?v=89NuzmKokIk&t=154s)** "Okay, I maybe wanna implement a RAG setup. All right, let's start to look at agents." To-- For, uh, on the Red Hat side, we're still dealing with probably like the first three phases of this maturity with our customers, and that's where a lot of people, um, still are.

**[02:47](https://www.youtube.com/watch?v=89NuzmKokIk&t=167s)** But we get to talk about all the cool advanced stuff at this conference, so we can plan ahead and think about what we want to implement. But enterprises, they need to take an incremental approach to do this successfully.

**[03:01](https://www.youtube.com/watch?v=89NuzmKokIk&t=181s)** GenAI models, they have a number of drawbacks, right? And we all know about these things. Policy restrictions. Typically, if you're a developer at a company or have whatever type of role, you're restricted in the type of AI that you can use.

**[03:16](https://www.youtube.com/watch?v=89NuzmKokIk&t=196s)** Red Hat was just, um, allowed to use ma-- what-- Gemini was just made available to us, but before that, we weren't really allowed to use anything

**[03:26](https://www.youtube.com/watch?v=89NuzmKokIk&t=206s)** officially. [chuckles] Um, so the company policy restrictions of the tools you can use and the AI you can use is pretty locked down typically. The legal exposures and risks of these models, you know, there was the glue incident.

**[03:42](https://www.youtube.com/watch?v=89NuzmKokIk&t=222s)** Um, they're gonna say crazy stuff sometimes. How do we guardrail against that and how do we protect our customers against that and account for that when that does happen because it's hard to, um, completely avoid?

**[03:53](https://www.youtube.com/watch?v=89NuzmKokIk&t=233s)** There's the bias and discrimination issues. Most of the internet data is still largely Eurocentric and US-based, so the models trained on this public internet data, of course, is gonna be a little skewed, right?

**[04:06](https://www.youtube.com/watch?v=89NuzmKokIk&t=246s)** So we need to be aware of it, just like in re-regular everyday life. We know that bias and discrimination exists. How do we account and kind of provide guardrails to make sure that we adjust and prevent what we can?

**[04:20](https://www.youtube.com/watch?v=89NuzmKokIk&t=260s)** Cost and performance, that's probably kind of a baseline big one. How much these GenAI models cost to run at scale and production, and the performance, throughput, latency, et cetera, that we need to account for when we have these production systems set up.

**[04:36](https://www.youtube.com/watch?v=89NuzmKokIk&t=276s)** And then the knowledge cutoff as well is another limitation. You know, these large frontier models have a knowledge cutoff 'cause they're not consistently trained, so you might be working with a model that was cut off a year ago, so it's not gonna have that up-to-date information, which is why they, you know, implement RAG systems and agent systems

**[04:53](https://www.youtube.com/watch?v=89NuzmKokIk&t=293s)** to look out into the internet for more up-to-date info. These are just some of the kind of drawbacks we need to be aware of and account for.

**[05:01](https://www.youtube.com/watch?v=89NuzmKokIk&t=301s)** Inference at scale. No matter how-- I'm gonna go kind of into these categories a little more in depth. No matter how good your model is, if it's not fast, if it's not reliable, if it's not affordable, you're screwed a little bit from the get-go, okay?

**[05:16](https://www.youtube.com/watch?v=89NuzmKokIk&t=316s)** So this graphic, it shows a classic bottleneck type of scenario. You got concurrent user requests, which might be represented by those green, yellow, and orange dots flowing into a system.

**[05:25](https://www.youtube.com/watch?v=89NuzmKokIk&t=325s)** But then traditional inference runtimes typically can't handle that kind of load efficiently. Um, to serve real world traffic, whether you're powering a customer support agent, a developer type of copilot system, or maybe a RAG pipeline, you need an inference engine that's purpose-built for scale.

**[05:42](https://www.youtube.com/watch?v=89NuzmKokIk&t=342s)** So that's where inference runtimes like TRT, SGLang, which I know we have a session on or at least a couple sessions on, vLLM, um, that's where Red Hat's kind of focusing.

**[05:53](https://www.youtube.com/watch?v=89NuzmKokIk&t=353s)** That's where those type of production-grade inference runtimes really need to be utilized.

**[06:00](https://www.youtube.com/watch?v=89NuzmKokIk&t=360s)** There's a lot of pain points with inference that I just want to double down on, and some of the activity will be benchmarking and evaluating, um, these types of metrics.

**[06:10](https://www.youtube.com/watch?v=89NuzmKokIk&t=370s)** Model inference performance evaluation under enterprise-level workload scenarios, it's very complicated to actually evaluate this appropriately. It requires manual setup of evaluation runs with various parameters you have to test.

**[06:26](https://www.youtube.com/watch?v=89NuzmKokIk&t=386s)** The compute load just for performance evaluations as well is also pretty taxing. Um, you have to make sure the datasets that you're using for benchmarking are compatible with the models that you're using.

**[06:38](https://www.youtube.com/watch?v=89NuzmKokIk&t=398s)** The resource optimization and identifying sizing so that you're efficiently using your hardware appropriately for whatever model size you're using, that's a big challenge, um, for enterprises today, making sure they're efficiently using their GPU investments.

**[06:54](https://www.youtube.com/watch?v=89NuzmKokIk&t=414s)** And then actually cost estimating is a little bit of a black magic thing. Like, it's really hard to do that appropriately. Um, you have to, like, backwards math map inference performance to tokens, and it's a whole thing.

**[07:08](https://www.youtube.com/watch?v=89NuzmKokIk&t=428s)** So these are what enterprises are trying to achieve, and it's hard.

**[07:13](https://www.youtube.com/watch?v=89NuzmKokIk&t=433s)** Um, just a little kind of more examples of the challenges. So we have, you know, this is just an example of stable diffusion bias. Like I said, most of our data is Eurocentric.

**[07:23](https://www.youtube.com/watch?v=89NuzmKokIk&t=443s)** This is going to be there, so how do we-- what tools can we use to provide guardrails against this type of behavior?

**[07:30](https://www.youtube.com/watch?v=89NuzmKokIk&t=450s)** The glue incident, this was because there was re- something on Reddit was, like, it-- like a joke, um, satire, and, uh, this AI overview tool used that information and didn't have the right mitigation techniques in place to identify that's satire.

**[07:47](https://www.youtube.com/watch?v=89NuzmKokIk&t=467s)** So then it came out in that, um, AI overview, uh, suggestion.

**[07:53](https://www.youtube.com/watch?v=89NuzmKokIk&t=473s)** And then we have this, um, like, mad situation where a lot of the-- we're getting into a lot of synthetic data on the internet, and each generation of these AI models that come out are consuming more and more AI-generated data, which over time is going to get you-- Oh, there's music happening.

**[08:12](https://www.youtube.com/watch?v=89NuzmKokIk&t=492s)** Um, further away from that original human-anchored data. So this is going to lead to a loss of output diversity, a loss of pr- a loss of precision. This would be an area where you would need to use those kind of accuracy evals to mitigate aga- and identify that this is occurring.

**[08:31](https://www.youtube.com/watch?v=89NuzmKokIk&t=511s)** So just to cover, of course, Google and the Stable Diffusion project, they have m- introduced additional evaluation frameworks and mitigation techniques to address this. Um, just like any time we have any story like that, right?

**[08:45](https://www.youtube.com/watch?v=89NuzmKokIk&t=525s)** They are certainly working to make sure that that does not happen again. We don't know with the closed source, um, AI offerings how exactly they're doing that, but we can speculate.

**[08:55](https://www.youtube.com/watch?v=89NuzmKokIk&t=535s)** You know, the AI overview technology maybe introduced more RAG mitigations to where it, uh, helps to identify that that was satire or whatever the case is. Um, it has more safeguarding triggers.

**[09:09](https://www.youtube.com/watch?v=89NuzmKokIk&t=549s)** Um, the Stable Diffusion model likely introduced some level of bias mitigation guardrails. So we need-- So of course, they've been working to fix this, but ideally, we don't run into this, and we prevent it ahead of time before a model release or before an application release.

**[09:27](https://www.youtube.com/watch?v=89NuzmKokIk&t=567s)** So how do we prevent these kinds of issues at scale in production environments? I want to just look at a couple of definitions because sometimes evaluation and benchmarking are terms used, um, kind of-- they kind of conflate a little bit, and people kind of use them for whatever they want.

**[09:43](https://www.youtube.com/watch?v=89NuzmKokIk&t=583s)** So benchmarking is just a subcategory of evaluation. Evaluation is a comprehensive process to assess a model end to end, and it could include a lot of different kinds of evaluations about a lot of different components.

**[09:57](https://www.youtube.com/watch?v=89NuzmKokIk&t=597s)** Benchmarking is very specifically controlled specific datasets and specific tasks typically used to compare models against one another. So this would be like a latency score that compares different hardware setups and different models or, like, the MMLU benchmark scoring, things like that.

**[10:17](https://www.youtube.com/watch?v=89NuzmKokIk&t=617s)** We'll look at both custom evals that aren't benchmarking and also some benchmarks in our hands-on.

**[10:24](https://www.youtube.com/watch?v=89NuzmKokIk&t=624s)** These are just some examples of what is typically considered a model evaluation versus a benchmarking specific test, just to kind of get a little bit of a sense. Um, but again, like, there's so many types of evaluations, so many tools.

**[10:40](https://www.youtube.com/watch?v=89NuzmKokIk&t=640s)** You can customize it in so many different ways, but this kind of helps hopefully a little bit with the definitions.

**[10:47](https://www.youtube.com/watch?v=89NuzmKokIk&t=647s)** So hopefully kind of seeing all these challenges with GenAI, we understand that this is a critical process. Um, you need to manage risk for customers. Like, there's less of a concern, right, when I'm tinkering on my laptop, whatever, you know.

**[11:02](https://www.youtube.com/watch?v=89NuzmKokIk&t=662s)** I see something weird, who cares? But when we're talking about a production-level environment, we're serving thousands, whatever, customers, we need to think about these things obviously more in these types of scenarios.

**[11:12](https://www.youtube.com/watch?v=89NuzmKokIk&t=672s)** The credibility of the company, when those stories come out, that takes a hit for a good chunk of time. Um, and you obviously also need to continuously improve your evaluation frameworks as well because you're not going to catch everything.

**[11:26](https://www.youtube.com/watch?v=89NuzmKokIk&t=686s)** You need that CI process to make sure you are continuously improving your evaluations and benchmark setups.

**[11:34](https://www.youtube.com/watch?v=89NuzmKokIk&t=694s)** It's also going to very much depend on the type of system that you have, what you set up. So again, it's very much there's tons of tools. This could look a lot of different ways.

**[11:43](https://www.youtube.com/watch?v=89NuzmKokIk&t=703s)** We'll get a sense of it today. If you have a RAG setup, you're going to be maybe focused on a-- the Ragas, um, benchmark or evaluation tool, agents. You need to look at function tool calling capabilities, et cetera.

**[11:58](https://www.youtube.com/watch?v=89NuzmKokIk&t=718s)** You can kind of get a sense there's going to be specific metrics that you need to set up and look for depending on the system that you have, which requires a lot of planning in advance and kind of architecture scoping.

**[12:12](https://www.youtube.com/watch?v=89NuzmKokIk&t=732s)** I'll give an example of a RAG use case, and also it's incremental too, 'cause you could-- And I'll, I'll talk about this a bit. Like, you could literally evaluate every single part of things, but that's going to be, um, time and resource extensive to set up immediately.

**[12:29](https://www.youtube.com/watch?v=89NuzmKokIk&t=749s)** So you likely wanna take an incremental approach with these types of setups. So you might start out with, "Okay, I'm just going to evaluate the chunk retrieval, my retrieval application in a RAG system.

**[12:40](https://www.youtube.com/watch?v=89NuzmKokIk&t=760s)** I wanna set up some kind of evaluation test there. I might just want to set up a latency throughput eva- um, benchmark test for my LLM output." You can start with those kind of incremental approaches for specific components, and then from there, based on priority levels as well, branch out into a full system eval that covers all

**[13:02](https://www.youtube.com/watch?v=89NuzmKokIk&t=782s)** the components, the integration layer of how the components work together, the UI end-to-end experience, and kind of have a software engineering kind of test pyramid approach to this, where you have that unit test layer kind of approach at the bottom, um, integration layer in the middle, and that UI end-to-end at the top.

**[13:22](https://www.youtube.com/watch?v=89NuzmKokIk&t=802s)** And you can take that layer by layer as you're building this evaluation framework for your systems.

**[13:30](https://www.youtube.com/watch?v=89NuzmKokIk&t=810s)** So there-- we created this-- or we-- there is this pyramid [chuckles] also for model evaluation that represents the same kind of setup for, um, that, that software engineering pyramid, um, represents as well.

**[13:43](https://www.youtube.com/watch?v=89NuzmKokIk&t=823s)** So the base layer and, uh, very base layer is the system performance, 'cause like I said, no matter how good your model is, if you don't have fast throughput, you aren't able to handle concurrent users, you're gonna be in a bit of a pickle.

**[13:55](https://www.youtube.com/watch?v=89NuzmKokIk&t=835s)** GPU utilization, et cetera, you need to make sure kind of the basics are handled, uh, the, the-- as the main kind of event. Um, and we'll talk about-- That'll be the first hands-on activity is, is evaluating the system performance.

**[14:09](https://www.youtube.com/watch?v=89NuzmKokIk&t=849s)** Formatting might be making sure it's, um, religiously giving you JSON output that you need for your application, something like that. The factual accuracy, which we'll also talk about, um, in one of our hands-on, that would be like the MMLU benchmark, so evaluating that it's performing well on various subjects, kind of standard large language model accuracy, as well

**[14:31](https://www.youtube.com/watch?v=89NuzmKokIk&t=871s)** as if you've fine-tuned a model, potentially making sure that it's accurate based on the information that you fine-tuned that model on. And you kind of go up from there into, you know, safety, bias.

**[14:43](https://www.youtube.com/watch?v=89NuzmKokIk&t=883s)** S-- There might be specific custom evaluations that are very specific to your application. So gives you kind of a sense of the tiered approach that can be taken here.

**[14:53](https://www.youtube.com/watch?v=89NuzmKokIk&t=893s)** So we're gonna talk first system performance, and we're gonna have our first hands-on around this. We're gonna be looking at GuideLLM, which is kind of a new project that is associated with the vLLM inference runtime project.

**[15:06](https://www.youtube.com/watch?v=89NuzmKokIk&t=906s)** Um, we're gonna use that for system performance benchmarks like latency, throughput, and you'll get a little bit of hands-on there. The general user flow there is like you, you know, you select your model, you select your particular dataset that you wanna use to test throughput and to test inter-token latency, time to first token, those types of metrics.

**[15:28](https://www.youtube.com/watch?v=89NuzmKokIk&t=928s)** And then GuideLLM allows-- gives you a nice kind of, um, in-terminal UI to visualize the results of that. Uh, and then once you get kind of the results that you want based on your use case, again, then you're ready to deploy.

**[15:45](https://www.youtube.com/watch?v=89NuzmKokIk&t=945s)** We-- You'll see this in the hands-on as well, but you wanna test based on the use case, and the pri-- one of the primary ways you test via, via GuideLLM is adjusting the input and output tokens.

**[15:56](https://www.youtube.com/watch?v=89NuzmKokIk&t=956s)** So if you have a chatbot use case, a RAG use case, you can adjust the, um, input and output token levels based on your use case, and you'll see that in the hands-on and have an opportunity to kind of play around with that, depending on what you're most interested in.

**[16:10](https://www.youtube.com/watch?v=89NuzmKokIk&t=970s)** So we're gonna start with the hands-on. That is the link. That red.ht/evals is the link to the workshop. You will be signing in with your email. I have no marketing game.

**[16:24](https://www.youtube.com/watch?v=89NuzmKokIk&t=984s)** It just requires you to do that, so I'm not gonna haunt you after this. Um, you'll put in your email, and that is the password.

**[16:34](https://www.youtube.com/watch?v=89NuzmKokIk&t=994s)** And let me... Hold on. I just wanna show you. Well, I don't wanna take up one of the systems, um, otherwise I would show you. But you're going to get instruct-- Once you are in the workshop, you're gonna get your instructions on the left-hand side, and you're gonna have two terminals avail-- two terminal sessions available to you

**[16:51](https://www.youtube.com/watch?v=89NuzmKokIk&t=1011s)** on the right-hand side to the same system. It's a RHEL system. Um, the instructions will overview what the system includes a little bit for you so you get a sense.

**[17:00](https://www.youtube.com/watch?v=89NuzmKokIk&t=1020s)** Um, they each have an L4 GPU, as an example. Um, anything else I wanna call out before we get started? That'll be primarily what you use. It has Tmux enabled, if you like to use that to open up different things, and it gives you some flexibility.

**[17:17](https://www.youtube.com/watch?v=89NuzmKokIk&t=1037s)** We have three different activities. I'm gonna pause after each activity, so we can have a little bit of a discussion in between. Um, we'll kind of get-- This is my first time running this particular, uh, activity, so we'll gauge kind of the time it takes, but I'm gonna give it about fifteen, twenty minutes for this first one.

**[17:38](https://www.youtube.com/watch?v=89NuzmKokIk&t=1058s)** Okay, so I'm also pulling up a system, and I'm just gonna like walk through some of the stuff. The initial page is just gonna give you... If, of course, if it loads.

**[17:46](https://www.youtube.com/watch?v=89NuzmKokIk&t=1066s)** Jesus. The internet. Um, the initial page is just gonna give you a little bit of background and preparing your system instructions, and then my terminals are on this second tab.

**[17:57](https://www.youtube.com/watch?v=89NuzmKokIk&t=1077s)** And everything is gonna be glacial pace. Um, so the first thing I have to do, these systems don't have the container toolkit installed, so I just gotta do that.

**[18:07](https://www.youtube.com/watch?v=89NuzmKokIk&t=1087s)** Just some, uh, system logistics because I'm gonna be running vLLM inference runtime in a container, and I need that to work. So that's what that's doing. And then I'm gonna deploy a model with vllm.

**[18:23](https://www.youtube.com/watch?v=89NuzmKokIk&t=1103s)** I-- So you're gonna have to grab a Hugging Face token. Probably have gotten there by now. Probably most of us have a Hugging Face token, but just disclaimer there.

**[18:30](https://www.youtube.com/watch?v=89NuzmKokIk&t=1110s)** So incognito window, if you're hitting the Hugging Face rate limit to grab a new token.

**[18:37](https://www.youtube.com/watch?v=89NuzmKokIk&t=1117s)** So vllm you can also install locally, like if you have a Mac or whatever, um, Linux machine, but we're deploying it as a container here.

**[18:48](https://www.youtube.com/watch?v=89NuzmKokIk&t=1128s)** So I'm gonna get that deployed. And I'm, um, you can see the vllm serve command at the end, so that's just the vllm CLI tool, and I'm using an IBM Granite model because, you know, Red Hat, IBM.

**[18:59](https://www.youtube.com/watch?v=89NuzmKokIk&t=1139s)** Um, so we'll be working with that for a chunk of the activity. And it takes a bit for vllm to load the model, so you're gonna be waiting for info, the words "info" like four times in green, and then it's deployed.

**[19:16](https://www.youtube.com/watch?v=89NuzmKokIk&t=1156s)** What's nice about vllm is that it is, um, it's compatible with the safetensors format. So... And has anybody used TRT to load up a model? Okay, anyway, it's crazy, [chuckles] um, because it requires you to also convert the model formats initially.

**[19:31](https://www.youtube.com/watch?v=89NuzmKokIk&t=1171s)** Um, so there's less kind of configuration steps with vllm. Takes up less space too.

**[19:37](https://www.youtube.com/watch?v=89NuzmKokIk&t=1177s)** So when you do these kinds of system and performance, um, benchmarks, you can make a lot of adjustments like the, um, the input and output tokens that I mentioned, um, for the GuideLLM configurations.

**[19:49](https://www.youtube.com/watch?v=89NuzmKokIk&t=1189s)** But there's a lot of also configuration opportunities for the inference runtime itself, um, depending on what you're trying to do. So sometimes we'll reduce the max, um, the context window of the model so it runs more quickly, because if it's a big context window, it's gonna be pretty beefy.

**[20:06](https://www.youtube.com/watch?v=89NuzmKokIk&t=1206s)** There's a lot of knobs you can use for vllm. We're not really gonna touch that, um, this particular time, but just so you're aware. So I have my, my three in-- green infos, so that means it's working and the model is successfully deployed.

**[20:20](https://www.youtube.com/watch?v=89NuzmKokIk&t=1220s)** So I'm going to, um, get into my virtual environment, which is already in place. And then I already have GuideLLM installed, but I'm going to pip install GuideLLM. And these are copy buttons, by the way, so you can just easily copy-paste things over.

**[20:39](https://www.youtube.com/watch?v=89NuzmKokIk&t=1239s)** So once I have that up, then this command is set up to just work with the, um, model deployed by vllm, and that I'm just keeping up here in the top terminal.

**[20:49](https://www.youtube.com/watch?v=89NuzmKokIk&t=1249s)** You can run this in the background, but I'm just not doing that. And this is... So I have my target. Um, the rate type is a sweep of, uh, various benchmarks like intertoken latency.

**[21:02](https://www.youtube.com/watch?v=89NuzmKokIk&t=1262s)** There's various types of benchmarks that it'll run that you'll see in the output. Um, but these are all things that can be adjusted. You can run one particular benchmark at a time, for instance.

**[21:11](https://www.youtube.com/watch?v=89NuzmKokIk&t=1271s)** You can take a look at, I think it's, uh, guidellm --help, typical type of commands. You can kind of see what the-- where all the knobs are.

**[21:19](https://www.youtube.com/watch?v=89NuzmKokIk&t=1279s)** And the documentation is pretty good too. So that'll take a couple of minutes to run because I have it, um, set at a rate of five to reduce the amount of time that it takes to process.

**[21:33](https://www.youtube.com/watch?v=89NuzmKokIk&t=1293s)** So you can kind of get a sense of the output here once it all processes. And I have explainers on the left-hand side of kind of how to read some of this.

**[21:42](https://www.youtube.com/watch?v=89NuzmKokIk&t=1302s)** Um, the mean performance for each... So we have the, the benchmark info on the top and then benchmark stats on the bottom. Um,

**[21:52](https://www.youtube.com/watch?v=89NuzmKokIk&t=1312s)** so the-- for the constant rate, the-- on the le- very left-hand side, so those are the number of requests sent to the model per second at that particular rate.

**[22:01](https://www.youtube.com/watch?v=89NuzmKokIk&t=1321s)** So three-- the constant at three point six three, six point nine three. If I did written, um, the GuideLLM command rate and it was five, if I did rate ten, you would see more lines of that at, at, um, more progressive rates.

**[22:21](https://www.youtube.com/watch?v=89NuzmKokIk&t=1341s)** And, like, whether or not these numbers are good also totally depend on your use case as well. And I would be comparing... I would have a better hardware configuration obviously in production as well, because again, I'm j-- I'm running an eight billion parameter size or two?

**[22:35](https://www.youtube.com/watch?v=89NuzmKokIk&t=1355s)** Two, hmm, two billion parameter size model, um,

**[22:40](https://www.youtube.com/watch?v=89NuzmKokIk&t=1360s)** on an L4, which is, like, okay. But obviously if you're doing anything concurrently and at scale, like, that's going to go bonkers pretty quickly.

**[22:53](https://www.youtube.com/watch?v=89NuzmKokIk&t=1373s)** So you get like the mean performance, the median performance and P99, which is like the, the extreme level, um, which matters for SLOs and things like that.

**[23:04](https://www.youtube.com/watch?v=89NuzmKokIk&t=1384s)** And you can also output this into, um, JSON format as well to take a closer look.

**[23:11](https://www.youtube.com/watch?v=89NuzmKokIk&t=1391s)** So once you reach this, you can try also with an additional... Like tweak the parameters and then maybe compare the results and kind of see what, what that changed if you do a RAG setup.

**[23:24](https://www.youtube.com/watch?v=89NuzmKokIk&t=1404s)** Um, so I think we had-- I forget what we had, what the initial command said. Um, but you can adjust those based on a different use case and kind of compare and contrast what the stats look like after because it just takes a couple minutes to run.

**[23:41](https://www.youtube.com/watch?v=89NuzmKokIk&t=1421s)** Who's done with this first exercise? Okay, good. Great. We're a few minutes away from the additional, um, ten to fifteen systems being ready, so.

**[24:02](https://www.youtube.com/watch?v=89NuzmKokIk&t=1442s)** Just for the sake of time, I- Am not gonna do breaks for kind of discussion in between, if everybody's okay with that, and we can kind of just converse independently, and I'll just awkwardly walk around the room.

**[24:15](https://www.youtube.com/watch?v=89NuzmKokIk&t=1455s)** Um, so if you're done with activity one, move on to activity two, because there are three activities, and I wanna make sure everybody has appropriate time for each that they would like.

**[24:25](https://www.youtube.com/watch?v=89NuzmKokIk&t=1465s)** Um, but we will also have the systems up until probably about noon. I don't know, early afternoon. Um, we'll keep them up all-- if you wanted to also go back and look at it after.

**[24:35](https://www.youtube.com/watch?v=89NuzmKokIk&t=1475s)** So is that good with everybody? We just kinda steamroll power through. Steam through. Okay. That's a different problem. Yes.

**[24:51](https://www.youtube.com/watch?v=89NuzmKokIk&t=1491s)** So I have a new URL where we have three more available so far, but others are provisioning [chuckles] and I just wanted to go ahead and put the URL up.

**[24:59](https://www.youtube.com/watch?v=89NuzmKokIk&t=1499s)** It'll come... They'll appear here. And it's the same password, right, you said? It's the same password. Sorry? It's the same password you said?

**[25:14](https://www.youtube.com/watch?v=89NuzmKokIk&t=1514s)** Yeah. Okay. Okay, so that's the new URL. Three more systems, but they'll-- more will appear.

**[25:33](https://www.youtube.com/watch?v=89NuzmKokIk&t=1533s)** Um, I put descriptions on the left, um, to explain that, but I just wanted to heads up, we're kinda moving from system performance to now that kind of factual accuracy part of the pyramid, um, so you get a sense of...

**[25:46](https://www.youtube.com/watch?v=89NuzmKokIk&t=1546s)** So, so we're gonna be doing the MMLU Pro, um, in the second activity. And then the third activity is gonna be focused on safety and bias and more custom evals.

**[25:54](https://www.youtube.com/watch?v=89NuzmKokIk&t=1554s)** So that's the trajectory of activities. Feel free-- If one is also more interesting than the other, feel free to skip around. Totally fine. Can you explain more about the MMLU Pro?

**[26:03](https://www.youtube.com/watch?v=89NuzmKokIk&t=1563s)** I'm curious about [audio cuts out] or, you know, like, uh, proprietary datasets, if that's a thing. You can cu- you can basically customize everything because every-- like, all these things are open source, so you can create a similar type of eval in that multiple choice format that MMLU does with your own dataset.

**[26:24](https://www.youtube.com/watch?v=89NuzmKokIk&t=1584s)** Um, there's different ways to do custom accuracy evals with your fine-tuned data. So we kind of do it in a-- We have-- So as part of one of the products, we, we incorporate an eval for, um, our fine-tuned models on your proprietary data, and we do like a branch of MMLU, essentially.

**[26:42](https://www.youtube.com/watch?v=89NuzmKokIk&t=1602s)** So there's kind of-- there's a lot of ways to skin a cat, even though I love cats, um, in regards to how to set up the evals and a lot of tools available. [faintly]

**[26:51](https://www.youtube.com/watch?v=89NuzmKokIk&t=1611s)** Yeah. So yeah, yes. Okay. [chuckles] You can just like fork it and ch- and change the data sources. Yeah, yeah. Okay. Oh, great. Yeah, that's all.

**[27:07](https://www.youtube.com/watch?v=89NuzmKokIk&t=1627s)** Yeah. Put that link back up. The instructions don't-- Some of the instructions don't look updated as I expected, so I'm going-- what I'm going to do, um... Is everybody in the Slack for AI Engineer World's Fair?

**[27:24](https://www.youtube.com/watch?v=89NuzmKokIk&t=1644s)** I created a, um, Slack channel called Work- workshop-beyond-benchmarks, um, and I'm going to put

**[27:34](https://www.youtube.com/watch?v=89NuzmKokIk&t=1654s)** some of the... So activity three, does anybody see activity three? No. Okay. I'm putting content in this, um, in this Slack. Yeah. If people can-- The-- It's a public channel.

**[27:47](https://www.youtube.com/watch?v=89NuzmKokIk&t=1667s)** If people can go there, my, um... You'll see starting I'm-- the link is at activity two, but then you'll also see at the page for activity three.

**[28:00](https://www.youtube.com/watch?v=89NuzmKokIk&t=1680s)** It didn't-- Um, approaching activity three and are looking for that. The systems for some reason didn't render my latest changes yesterday where I improved on activity three, but I put the link to it, to my repo in the Slack channel, in this channel, if you search for it.

**[28:22](https://www.youtube.com/watch?v=89NuzmKokIk&t=1702s)** But there's information about the Slack in the emails that we got about the event, but also on the back of our badges as well to navigate there. And this will be good for after if anybody has any questions, and I can send more info about any particular tool here as well.

**[28:40](https://www.youtube.com/watch?v=89NuzmKokIk&t=1720s)** I wanted to have a wrap-up moment because we ha- we have about eight minutes, so please feel free to continue working. I put the link to the activities in the Slack channel.

**[28:49](https://www.youtube.com/watch?v=89NuzmKokIk&t=1729s)** These environments will be available, um, until the end of the day today, so you have time also to tinker around with whatever you want. Um, so you-- Just to kind of recap, we went through the fir-- This feels-- [chuckles]

**[29:02](https://www.youtube.com/watch?v=89NuzmKokIk&t=1742s)** Sounds funny. Um, the first was at that system performance latency throughput level. Did everybody kinda get through that successfully? Of course, there's-- I tried to include reading material and stuff to kind of look more into things after because it is, it is a very big topic, and there's a lot going on, and there's a lot of terms,

**[29:21](https://www.youtube.com/watch?v=89NuzmKokIk&t=1761s)** and it is very complicated. Um, so hopefully you can use it as a learning resour-- my GitHub repository as a learning resource to kind of poke around after. But we started there, and then we moved into the MMLU Pro with LM Eval Harness, um, which also allows you to do a lot of other evaluation, um, benchmarks as

**[29:37](https://www.youtube.com/watch?v=89NuzmKokIk&t=1777s)** a part of that LM Eval Harness framework. Um, I happened to choose MMLU Pro because it took the least amount of time, even though it took still ten minutes.

**[29:46](https://www.youtube.com/watch?v=89NuzmKokIk&t=1786s)** Um, but there's other ones also that you can play around with, um, within that LM Eval Harness repository. You can see the different, um, evals you can run there.

**[29:56](https://www.youtube.com/watch?v=89NuzmKokIk&t=1796s)** And then we ended with a safety evaluation with Prompt, which-- with promptfoo, which, um, is a tool that allows you to do a lot of customizing, um, and do your own evals.

**[30:06](https://www.youtube.com/watch?v=89NuzmKokIk&t=1806s)** Like, you can do all kinds of custom tests with promptfoo. So I wanted to get you exposed to that tool so that you can start looking around there as well.

**[30:15](https://www.youtube.com/watch?v=89NuzmKokIk&t=1815s)** That repository on GitHub also has a lot of different examples. So we used that particular, um, safety-focused example. But if you look at the promptfoo repository, it's very easy to play around with other types of examples as well.

**[30:29](https://www.youtube.com/watch?v=89NuzmKokIk&t=1829s)** Um, so we kind of moved up the pyramid throughout the activity, so hopefully you get a sense of kind of how you can layer this approach when you're looking at and trying to plan for how to strategically implement evals across your entire system.

**[30:44](https://www.youtube.com/watch?v=89NuzmKokIk&t=1844s)** Um, does anybody have any kind of questions or general what they experienced,

**[30:53](https://www.youtube.com/watch?v=89NuzmKokIk&t=1853s)** notes of import? Does this feel, like, valuable? I'm curious also about use cases and happy to talk to you after too. Yeah.

**[31:02](https://www.youtube.com/watch?v=89NuzmKokIk&t=1862s)** So, um, I'm, like, super new to evals and stuff.

**[31:05](https://www.youtube.com/watch?v=89NuzmKokIk&t=1865s)** Mm-hmm.

**[31:06](https://www.youtube.com/watch?v=89NuzmKokIk&t=1866s)** Uh, so, like, when I'm doing evals, it's like, uh, testing my prompts and, like, my datasets, or if I wanna switch, like, models out and stuff. For now, I'm actively thinking about, like, those evals, connecting those actually to, like, my production, like, running, like, use cases to, like, track that, like, my real performance matches kind of like

**[31:27](https://www.youtube.com/watch?v=89NuzmKokIk&t=1887s)** the drive-

**[31:28](https://www.youtube.com/watch?v=89NuzmKokIk&t=1888s)** Yeah

**[31:28](https://www.youtube.com/watch?v=89NuzmKokIk&t=1888s)** ... to see what is, like-- is there, like, a word for that concept or like-

**[31:32](https://www.youtube.com/watch?v=89NuzmKokIk&t=1892s)** Um, so for me, what I hear is the kind of CI/CD automation implementation of an evaluation framework, just like with software engineering testing, is kind of what I hear from that.

**[31:43](https://www.youtube.com/watch?v=89NuzmKokIk&t=1903s)** Um-

**[31:43](https://www.youtube.com/watch?v=89NuzmKokIk&t=1903s)** Exactly. Yeah

**[31:43](https://www.youtube.com/watch?v=89NuzmKokIk&t=1903s)** ... you know? Yeah. So I don't know. It, it's evaluation, but in a more CI/CD format.

**[31:49](https://www.youtube.com/watch?v=89NuzmKokIk&t=1909s)** Like, when it's actually running for, like, customers and stuff.

**[31:52](https://www.youtube.com/watch?v=89NuzmKokIk&t=1912s)** Yeah. You should have a CI/CD framework that includes these evaluation tests, just like for unit testing setups.

**[31:57](https://www.youtube.com/watch?v=89NuzmKokIk&t=1917s)** Gotcha.

**[32:02](https://www.youtube.com/watch?v=89NuzmKokIk&t=1922s)** Yeah. Anybody else?

**[32:05](https://www.youtube.com/watch?v=89NuzmKokIk&t=1925s)** It's on.

**[32:06](https://www.youtube.com/watch?v=89NuzmKokIk&t=1926s)** Okay. Thank you, everybody. I really appreciate it. Of course, feel free to... [audience applauding] Thank you.

**[32:12](https://www.youtube.com/watch?v=89NuzmKokIk&t=1932s)** Feel free to, um, continue to use the repo. [laughs] Message me on Slack. Again, the environment will be up until about 6:00 PM... 5:00 PM tonight. So thank you, everybody. [outro music]
