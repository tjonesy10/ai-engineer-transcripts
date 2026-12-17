---
title: "From Mixture of Experts to Mixture of Agents with Super Fast Inference - Daniel Kim & Daria Soboleva"
video_id: "tzRvcTEapzo"
url: "https://www.youtube.com/watch?v=tzRvcTEapzo"
upload_date: "2025-06-27"
date_precision: "exact"
duration: "53:15"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 9914
---

# From Mixture of Experts to Mixture of Agents with Super Fast Inference - Daniel Kim & Daria Soboleva

[Watch on YouTube](https://www.youtube.com/watch?v=tzRvcTEapzo) · uploaded 2025-06-27 · 53:15 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/tzRvcTEapzo-from-mixture-experts-mixture-agents-super-fast))

## Transcript

**[00:00](https://www.youtube.com/watch?v=tzRvcTEapzo&t=0s)** [upbeat music] This is, uh, the API key, so if you haven't scanned this already, please scan it.

**[00:21](https://www.youtube.com/watch?v=tzRvcTEapzo&t=21s)** Um, it'll take you to our cloud, where you can sign up for a free API key. This will be the only thing you kind of need to do the workshop today.

**[00:30](https://www.youtube.com/watch?v=tzRvcTEapzo&t=30s)** Everyone got a picture? Everyone good? Cool.

**[00:35](https://www.youtube.com/watch?v=tzRvcTEapzo&t=35s)** Okay. Um, hello, everyone. Uh, we are very excited to see you here. Today, we organized a very fun workshop for all of you. Uh, we're gonna first start with explanation of what Mixture of Experts is and what...

**[00:47](https://www.youtube.com/watch?v=tzRvcTEapzo&t=47s)** Like, why this architecture matters, and then we're gonna use agents to create something very similar to it, but it's called Mixture of Agents, so you replace your experts with real agents.

**[00:57](https://www.youtube.com/watch?v=tzRvcTEapzo&t=57s)** Um, there will be a code-along session, so everyone will build their own app at the end.

**[01:04](https://www.youtube.com/watch?v=tzRvcTEapzo&t=64s)** And, um, for the agenda, first of all, we're gonna introduce the concept, what is the Mixture of Experts, why this architecture exists, and what kind of models are using it.

**[01:13](https://www.youtube.com/watch?v=tzRvcTEapzo&t=73s)** Um, and, uh, this is basically, like, the way for us to continue improving the models that we build. Uh, so, like, ChatGPT, think about that models. How do we scale them further so they become smarter, more inta- intelligent?

**[01:25](https://www.youtube.com/watch?v=tzRvcTEapzo&t=85s)** And there are two ways to do it. So one is to pre-train from scratch with mixture of experts architecture. Another way is building a mixture of agents, so when you combine already pre-trained model together into one complex architecture.

**[01:37](https://www.youtube.com/watch?v=tzRvcTEapzo&t=97s)** So we're gonna build exactly approach number two in a hands-on workshop, and, uh, at the end, we will have Q&A, so if you guys are interested, um, about these models, what we do with these models at Cerebras, or you have any other questions, we can answer that.

**[01:52](https://www.youtube.com/watch?v=tzRvcTEapzo&t=112s)** Um, yeah, a little bit about me. So m- I'm a head research scientist at Cerebras. I worked there for almost 4.5 years. Um, I am specifically focused at researching mixture of experts architectures and, um, just other architectures that help us improve the LLMs and make the training more hardware efficient.

**[02:11](https://www.youtube.com/watch?v=tzRvcTEapzo&t=131s)** Um, in the past, I spent some time working on data scaling, so I created a data set called SlimPajama. Um, that data set was the largest, uh, the, the best in quality data set when it was released.

**[02:23](https://www.youtube.com/watch?v=tzRvcTEapzo&t=143s)** Um, and yeah, prior to Cerebras, I was at Google working on research and engineering projects.

**[02:29](https://www.youtube.com/watch?v=tzRvcTEapzo&t=149s)** Perfect. Hi, my name is Daniel. I'm the head of growth here at Cerebras. I do both developer activations, developer marketing, but I also do startup sales. So if you need tokens and you're trying to run your startup, and you wanna use Cerebras in production, after the workshop, come talk to me.

**[02:48](https://www.youtube.com/watch?v=tzRvcTEapzo&t=168s)** I am the token, the token arbiter for Cerebras for everyone that is not enterprise. Um, and if you have a cool research project you wanna use Cerebras for, I am also the person to talk to, so if you want tokens for your project, talk to me.

**[03:00](https://www.youtube.com/watch?v=tzRvcTEapzo&t=180s)** I also really like hot pot. Um, I had hot pot three times in the last week. [laughs] Um, so yeah, that's, that's a little bit about me. I'm based in San Francisco, and I do a lot of these types of workshops and events and things like that.

**[03:12](https://www.youtube.com/watch?v=tzRvcTEapzo&t=192s)** Um, and here's my Twitter, uh, if you guys wanna follow me. Um, and this is our intern, Kevin. Uh, he's not here with us 'cause he's taking his last high school final.

**[03:22](https://www.youtube.com/watch?v=tzRvcTEapzo&t=202s)** He's in high school. But I wanted to put him here because he's the, uh, person that built 99% of the workshop that you're gonna be doing here today, and I wanted to make sure we shouted him out.

**[03:31](https://www.youtube.com/watch?v=tzRvcTEapzo&t=211s)** Wait, I wanna take a selfie with him.

**[03:34](https://www.youtube.com/watch?v=tzRvcTEapzo&t=214s)** Oh. [clapping]

**[03:35](https://www.youtube.com/watch?v=tzRvcTEapzo&t=215s)** I want to show him 'cause he doesn't know I'm doing this. Okay. [laughs] Um, and yeah, he's, uh, going to school in UCLA coming in the fall, but he's currently in high school.

**[03:44](https://www.youtube.com/watch?v=tzRvcTEapzo&t=224s)** So yeah, and that's his Twitter if you guys wanna follow him.

**[03:47](https://www.youtube.com/watch?v=tzRvcTEapzo&t=227s)** Great. Before we get started, who here has heard of Cerebras?

**[03:52](https://www.youtube.com/watch?v=tzRvcTEapzo&t=232s)** Okay.

**[03:52](https://www.youtube.com/watch?v=tzRvcTEapzo&t=232s)** Ooh.

**[03:53](https://www.youtube.com/watch?v=tzRvcTEapzo&t=233s)** Pretty good. Last time I asked this question, like eight months ago, the, there was, like, two hands in a room full of like this. So it's so much progress that we've made in the couple...

**[04:00](https://www.youtube.com/watch?v=tzRvcTEapzo&t=240s)** last couple months. So I will dive a little bit deeper into what Cerebras and why our hardware is so much superior than our competitors in the later part of our presentation.

**[04:11](https://www.youtube.com/watch?v=tzRvcTEapzo&t=251s)** But quickly, Cerebras is a hardware company that makes custom silicon that, uh, runs AI models super-duper fast. And here's a side by side of the chips, uh, comparing us to an, uh, NVIDIA H100, so there's just a sizable difference here.

**[04:25](https://www.youtube.com/watch?v=tzRvcTEapzo&t=265s)** And, um, things that make our hardware architecture super dominant kind of, like, all boils down to the innovations we've made in the hardware itself and how we're able to linearly scale with larger models, which I'll get into later.

**[04:38](https://www.youtube.com/watch?v=tzRvcTEapzo&t=278s)** But currently, we hold the world record in every single model we host publicly, um, and it's not even close. So for Llama 3.3-70B, we're s- around 15.5 times faster than the fastest inference provider on a GPU.

**[04:52](https://www.youtube.com/watch?v=tzRvcTEapzo&t=292s)** So if you want kind of, like, something that doesn't compare to anything that's currently in the market, Cerebras is kind of your only option for fast inference. So that's what our company does, and this is what I'm bringing to startups.

**[05:01](https://www.youtube.com/watch?v=tzRvcTEapzo&t=301s)** So if you're a startup that wants this inference, you should come talk to me after the talk.

**[05:06](https://www.youtube.com/watch?v=tzRvcTEapzo&t=306s)** So what are we doing today?

**[05:07](https://www.youtube.com/watch?v=tzRvcTEapzo&t=307s)** Yeah. So actually, spoiler alert, we're gonna use Cerebras, uh, hardware today for our, uh, workshop. So if you, you guys can, um, actually try it. But, uh, before, uh, I wanna explain what we're actually building.

**[05:19](https://www.youtube.com/watch?v=tzRvcTEapzo&t=319s)** So we're gonna build, um, an application with a mixture of agents. Um, each agent will be a separate LLM. Um, and kinda like right now, I want to explain why this is beneficial, why we wanna build that, um, and why this architecture is better compared to, like, a monolithic one LLM that we use right now.

**[05:38](https://www.youtube.com/watch?v=tzRvcTEapzo&t=338s)** Ah, thank you. Yeah, so, um, sort of like from like pre-training perspective, how do we make, uh, large models more intelligent, better? How do we scale them faster? So all of these type of questions we ask at Cerebras, uh, when we have our hardware, we can scale, uh, models pretty fast, but like how do we make them

**[05:56](https://www.youtube.com/watch?v=tzRvcTEapzo&t=356s)** more efficient? What kind of architectures we need to invest in? So, um, I kinda wanted to give sort of like the evolution that happened in the LLM space, uh, for you guys.

**[06:06](https://www.youtube.com/watch?v=tzRvcTEapzo&t=366s)** So we started with the GPT-3 that was released a few years ago, and the model there, um, was quite small. Um, and basically what GPT-3 paper showed is that if you continue scaling the model size, you're gonna improve the performance.

**[06:19](https://www.youtube.com/watch?v=tzRvcTEapzo&t=379s)** Your models will have better skill sets. That's how you're gonna scale it. Um, the, the, the next thing that we saw in the LLM evolution is you actually have to spend a lot of time improving your data that you pre-train on.

**[06:32](https://www.youtube.com/watch?v=tzRvcTEapzo&t=392s)** So Llama model, uh, became bigger, but it also spent a lot of time on curating the dataset and scaling the, the, the number of, uh, tokens you train for as well.

**[06:41](https://www.youtube.com/watch?v=tzRvcTEapzo&t=401s)** And now, uh, you guys probably heard about DeepSeek-V3 that was released a few months ago. That model took some additional innovations into place. So if you wanna go even larger, you see like GPT-3 is thr- 13 billion, Llama 3 is 400 billion, and DeepSeek-V3 is 600 billion.

**[06:56](https://www.youtube.com/watch?v=tzRvcTEapzo&t=416s)** So if you wanna continue scaling the model size, which is what gives us better models, we need to come up with not just dataset improvements, but also architecture improvements.

**[07:07](https://www.youtube.com/watch?v=tzRvcTEapzo&t=427s)** So how do we actually, um, improve the models and thus like serve the large models? Because as you increase the number of parameters, you have to come up with a, like a way to scale it, uh, to scale your inference infrastructure and make it more efficient.

**[07:21](https://www.youtube.com/watch?v=tzRvcTEapzo&t=441s)** Uh, the answer here is Mixture of Experts. Um, and these type of models, like to just give you like an overview how it works, imagine that you have a transformer architecture, which is what we use as a backbone for large language models.

**[07:35](https://www.youtube.com/watch?v=tzRvcTEapzo&t=455s)** It has different types of layers. So here I highlighted ... Like, there are more layers there, but like one important layer, some important layers are embedding attention and feed-forward layers.

**[07:45](https://www.youtube.com/watch?v=tzRvcTEapzo&t=465s)** They all have different types of purposes in the network. Um, and now we're gonna see like how, uh, we change the standard transformer bottle- transformer architecture into something called Mixture of Experts.

**[07:57](https://www.youtube.com/watch?v=tzRvcTEapzo&t=477s)** So if you look at different layers and you do some interpretability work, you will figure out that a feed-forward network has a specific bottleneck. It has a challenge because feed-forward network sort of like has to disentangle all the information that, um, previous layers, uh, process, like attention layer.

**[08:14](https://www.youtube.com/watch?v=tzRvcTEapzo&t=494s)** So you can think about it this way. Um, feed-forward network has to decide which neuron in the network to activate when it sees a Golden Gate Bridge in a text.

**[08:23](https://www.youtube.com/watch?v=tzRvcTEapzo&t=503s)** So it's really hard because the, the, the task that we have for LLMs, sometimes they have different languages, sometimes, sometimes they require different specializations. It could be like math domain, biology, et cetera.

**[08:34](https://www.youtube.com/watch?v=tzRvcTEapzo&t=514s)** So feed-forward network has the hardest job in, in the whole. Um, so how does Mixture of Experts solve this bottleneck? Um, instead of having one monolithic feed-forward network, we will create separate feed-forward networks, and we will call them experts, as you can see on the right side of the screen.

**[08:52](https://www.youtube.com/watch?v=tzRvcTEapzo&t=532s)** Um, each expert will be specialized in a specific task. So you can think about this way. One expert can be solving math problems. Another expert can be a biology teacher, right?

**[09:03](https://www.youtube.com/watch?v=tzRvcTEapzo&t=543s)** And the other thing that is crucial here, this, this type of architecture allows us to increase parameters of the model. You create multiple copies of the feed-forward network, but you don't have to activate all of them for every token you route through the network.

**[09:18](https://www.youtube.com/watch?v=tzRvcTEapzo&t=558s)** You can see that there is an additional network called router within our network, which basically decides which expert to select for a particular token. So you can click next.

**[09:29](https://www.youtube.com/watch?v=tzRvcTEapzo&t=569s)** Yeah. And that allows us to actually increase the width of the model, increase the capacity of the model, uh, and scale the parameters because we know that from parameters you're getting better skills without increasing the inference time.

**[09:42](https://www.youtube.com/watch?v=tzRvcTEapzo&t=582s)** So you can actually activate same number of parameters as for the monolithic model, so you will mi- match like in terms of the time, but you will be better in quality because you trained a larger model.

**[09:54](https://www.youtube.com/watch?v=tzRvcTEapzo&t=594s)** Um, yeah, so, um, sort of like to close on, on this, um, this is, uh, the approach that other, uh, companies are using. Like, this is the industry standard right now.

**[10:04](https://www.youtube.com/watch?v=tzRvcTEapzo&t=604s)** OpenAI, GPT-4 models, Anthropic Claude, all of them are using this way, um, this approach to scale the models, um, and to gain better skills, uh, for, for their models.

**[10:16](https://www.youtube.com/watch?v=tzRvcTEapzo&t=616s)** So yeah, MoE models are really, really cool, and they are kind of like becoming the industry standard for being able to run large, large parameter models in a efficient way, so you don't have to continuously just add hardware to be able to run better and better quality models.

**[10:30](https://www.youtube.com/watch?v=tzRvcTEapzo&t=630s)** But there are some other approaches that also work. So something I wanna talk a little bit about is inference time compute. Um, last year, I believe, um, uh, Ilya Sutskever, uh, gave a talk at NeurIPS around how it i- we're in the age of inference time compute, where we have just thrown as much data as possible when

**[10:47](https://www.youtube.com/watch?v=tzRvcTEapzo&t=647s)** we pre-train these really, really large models, and eventually we're gonna hit a data wall, right? Where we have no more additional unique data to train our models with. So now what we can do is do more compute after the model has been trained to be able to get better and better results and more and more intelligent models.

**[11:06](https://www.youtube.com/watch?v=tzRvcTEapzo&t=666s)** So an example of, um, problems that benchmarks test for are math problems. So I wanna first take a, um, math problem from the AIME Math Competition, um, and see how certain, um, models kind of tackle this kind of problem.

**[11:20](https://www.youtube.com/watch?v=tzRvcTEapzo&t=680s)** And the thing with these types of math problems is that it's harder for, like, uh, a single non-reasoning model to be able to solve these, because they require multiple steps and sequential thought, where it's really hard to do things like this without reasoning.

**[11:33](https://www.youtube.com/watch?v=tzRvcTEapzo&t=693s)** And when I ran this exact problem through GPT-4o, which is not a reasoning model, it took 45 seconds to come to the wrong answer, and this is like the frontier model.

**[11:43](https://www.youtube.com/watch?v=tzRvcTEapzo&t=703s)** But, uh, ChatGPT o3, um, uh, sorry, GPT o3, which is a reasoning model, took 293 seconds to come up with the right answer. So this is it on the right Uh, on do- doing everything correctly, but it just took 293 seconds.

**[11:57](https://www.youtube.com/watch?v=tzRvcTEapzo&t=717s)** So if you want something in a reasonable, within three business days kind of timeline [laughing] This is, like ... This is probably not the solution for you. Like, imagine you're, like, do- scrolling through an app, and it just l- is loading for six min- or three minutes or, uh, uh, four minutes and 53 seconds.

**[12:11](https://www.youtube.com/watch?v=tzRvcTEapzo&t=731s)** That's just, like, an unreasonable amount of time for a lot of, like, tasks.

**[12:17](https://www.youtube.com/watch?v=tzRvcTEapzo&t=737s)** So I wanna introduce something called Mixture of Agents, which is leveraging the collective intelligence of multiple LLMs to come to the right answer. And the ... I, I think, like, because Cerebras is a super-fast inference provider, I'm sure everyone can see where this is going.

**[12:29](https://www.youtube.com/watch?v=tzRvcTEapzo&t=749s)** So a Mixture of Agents is basically the ability to take advantage of these earth-shattering speeds from our hardware and apply them into harder problems like this. So it's not just about speed, it's about getting higher intelligence with less smart models.

**[12:44](https://www.youtube.com/watch?v=tzRvcTEapzo&t=764s)** And Mixture of Agents is... A lot of it is inspired by Mixture of E-Experts architecture. Because essentially you're trying to do the same thing. You're trying to squeeze out as much intelligence in an efficient way from a lot of, like, a, a lot of, like, kind of, uh, tokens, whether it's within the model or outside of the

**[13:00](https://www.youtube.com/watch?v=tzRvcTEapzo&t=780s)** model. So the... Basically how it works is that you send inputs to multiple LLMs with custom system prompts, like agents, and then each model gives its own response, and then basically a final model combines all of the answers from all the individual models into a single answer, and this has shown that it outperforms even frontier models on

**[13:19](https://www.youtube.com/watch?v=tzRvcTEapzo&t=799s)** certain, uh, benchmarks, um, a- as benchmarked by, uh, Together AI, which, who's the ones that kind of came up with this idea and this term.

**[13:28](https://www.youtube.com/watch?v=tzRvcTEapzo&t=808s)** Um, so I wanna show you an example of a startup that's actually building in production with Cerebras in this Mixture of Agents model.

**[13:39](https://www.youtube.com/watch?v=tzRvcTEapzo&t=819s)** There's a YouTube video.

**[13:40](https://www.youtube.com/watch?v=tzRvcTEapzo&t=820s)** Should we read it?

**[13:40](https://www.youtube.com/watch?v=tzRvcTEapzo&t=820s)** Let's, let's see. Worst case, I can just show the Google Drive link.

**[13:45](https://www.youtube.com/watch?v=tzRvcTEapzo&t=825s)** Sorry, the internet, as you all know, is not great. So I hope this loads. If not... Wait, I think I have it locally saved. One second. Uh.

**[13:56](https://www.youtube.com/watch?v=tzRvcTEapzo&t=836s)** Oh yeah, I do have it locally saved. Perfect. So this is, uh, NinjaTech, uh, .ai, and you can try this product in production right now, and they're basically building a smarter, uh, like, chat, uh, chatbot, and this is NinjaTech solving the same exact question in 7.4 seconds and getting the answer correct.

**[14:16](https://www.youtube.com/watch?v=tzRvcTEapzo&t=856s)** So people are using this type of technique and our inference together in production to solve really hard questions like this math problem. Cool.

**[14:31](https://www.youtube.com/watch?v=tzRvcTEapzo&t=871s)** Okay, hopefully. Please, please, tech gods. [laughing] [laughing] Okay, cool. So we, uh, basically with, uh... What this startup did was take, um, a bunch of models and a bunch of LLM calls and get the right answer that a frontier model, reasoning model, took 293 seconds all the way down to seven seconds.

**[14:54](https://www.youtube.com/watch?v=tzRvcTEapzo&t=894s)** And here's how their whole application works. So they have a planning agent that spits out eight potential proposals for the right answer,

**[15:04](https://www.youtube.com/watch?v=tzRvcTEapzo&t=904s)** and then another agent, a critique agent, comes in and be like, "Hey, are these, any of them feasible answers to this particular problem that I'm trying to solve?" In this case, all of them were bad.

**[15:14](https://www.youtube.com/watch?v=tzRvcTEapzo&t=914s)** So then what happens is that the planning agent goes back to the drawing board and then spits out 16K context worth of thinking tokens of eight answer proposals, and then the same virtuous cycle happens where the critique agent's like, "Are any of them good?"

**[15:27](https://www.youtube.com/watch?v=tzRvcTEapzo&t=927s)** In this case, uh, in the example I showed before, two of them were potential answer candidates that could've been the correct answer, and then another agent, a summarization agent, takes those two top answers and then turns them in to the final answer, which is eventually the right answer.

**[15:42](https://www.youtube.com/watch?v=tzRvcTEapzo&t=942s)** So this whole process, even though it took seven seconds, took over 500,000 tokens to be generated and 32 LLM calls, some of them in parallel, some of them sequential.

**[15:52](https://www.youtube.com/watch?v=tzRvcTEapzo&t=952s)** So this type of system allows you to take advantage of non-frontier models, even open source models that may not perform as well on benchmarks, and turn them into performing better than frontier models.

**[16:06](https://www.youtube.com/watch?v=tzRvcTEapzo&t=966s)** So w- yeah, like I said, again, why don't people use o3 in production? It's because it's very slow. Like, what... I, I can't even think about, like, use cases where you can wait five minutes to...

**[16:17](https://www.youtube.com/watch?v=tzRvcTEapzo&t=977s)** to come up with an answer, unless it's, like, very asynchronous.

**[16:21](https://www.youtube.com/watch?v=tzRvcTEapzo&t=981s)** And Cerebras solves the speed bottleneck. Um, and obviously Cerebras is the leader in fast inference, so I wanna show you why we are so fast. So this is an architecture diagram of a GPU, and highlighted in red is the core, or the thing that does all the mathematical computations that allow LLMs to predict the next token.

**[16:40](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1000s)** In this particular GPU, which is the H100, there are around 17,000 cores on this chip.

**[16:47](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1007s)** The problem is that the memory where all the weights and all the, uh, intermediate calculations and all the other information needed to produce the next token is stored largely off the chip, and these memory channels that communicate between the cores and the o- external memory become bottlenecks as you run larger and larger models, because of course you

**[17:07](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1027s)** have to transfer in more weights, and you have to transfer in more intermediate calculations in the KV cache while you're trying to calculate the next token.

**[17:16](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1036s)** Cerebras tackles this by having a radically different memory management system. We have 900,000 individual cores on one chip, and then with those 900,000 cores, we have 900,000 individual memory stores that are distributed all across the chip, one to one with our compute cores, and each core has direct access to memory.

**[17:38](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1058s)** The core-specific memory holds the same set of weights regardless of what you're putting into the system. So basically you don't need to wait for the external weights or the intermediate calculations to load to be able to do the computations.

**[17:51](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1071s)** We can just do it in real time, because there's no kind of memory transfer time that you need to wait for. Everything is just on the chip.

**[17:59](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1079s)** And Cerebras scales linearly across larger models. The thing that makes Cerebras really fast with super large models is that the only piece of data that's being transferred from chip to chip is activations.

**[18:11](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1091s)** That's the only piece of data that travels. It can even be, like, transferred using a single Ethernet cord, that amount of data. It's very small. With a DGX cluster with multiple GPUs, they have to transfer so many activations and cache computations in between layers because single GPUs cannot do multiple layers of computations via hundreds of NVLink connectors,

**[18:32](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1112s)** switches, et cetera. And that networking piece is the reason why we're so dominant compared to NVIDIA GPUs.

**[18:40](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1120s)** So Daria, how does this all translate?

**[18:43](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1123s)** Sure, yeah. Um, I probably wanna start with, like, a problem that I have and see how many people have the same problem. So when I interact with a monolithic model, with just one model, I usually ask to solve a particular problem, and then it doesn't get the right solution right away usually if the problem is complex, right?

**[19:01](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1141s)** So I have to continue prompting it and refining it, and at some point hitting the number of tokens that the model can process or something like that, and start over the chat from scratch.

**[19:11](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1151s)** Does anyone else have the same problem? Okay, cool, so I'm not alone. [laughs] Here, uh, what we do, uh, with mixture of agents, we're gonna specialize each agent to solve a particular portion of the problem.

**[19:26](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1166s)** So imagine you have a very complex problem, um, I don't know, you need to do a surgery, let's say, right? Imagine that. So we need different types of people to help with the surgery, and we're gonna ask each expert to specialize in one specific part of the surgery so they all together can work and produce, like, a

**[19:41](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1181s)** better result compared to just one person who can do a surgery, right? So we're gonna do it through prompt engineering. Um, and the, the one nice thing about it is instead of doing multiple rounds, multiple iterations to find the best solution at the end, you're gonna find a solution at the zero shot, so you...

**[19:59](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1199s)** At the one shot. You're gonna ask one question, and because each kinda, like, agent is already specialized in solving a particular portion of the task, they will, they will combine the result together and it's gonna be the final solution without continuous prompting.

**[20:13](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1213s)** So this is what we're gonna build today.

**[20:15](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1215s)** So this is the time for the hands-on workshop. So before we move on, this is, like, the second time I'm showing this. [laughs] Everyone ha- needs an API key. This is, like, the one thing you need to do for the workshop.

**[20:25](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1225s)** So everyone, get an API key. Okay, cool. And then you... Uh, please, uh, go to this GitHub link, um, and then star and fork the repo. That's, um, the next step.

**[20:36](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1236s)** Kevin created it. Kevin.

**[20:38](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1238s)** Yeah.

**[20:38](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1238s)** Not Daniel, Kevin. [laughs]

**[20:39](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1239s)** But I don't have, uh, HD shots of Kevin going like this. [laughs] So, uh, that's me.

**[20:45](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1245s)** Yeah.

**[20:50](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1250s)** This is also in our Slack channel if you don't want a QR code scan. So if you are in the AI engineer Slack channel, feel free to go to, um-

**[20:58](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1258s)** Yeah, we also dropped the slides there, and, uh, you guys-

**[21:01](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1261s)** Yeah

**[21:01](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1261s)** ... can interact there if you want, help each other out.

**[21:04](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1264s)** It's called MO- wait, MOA-

**[21:06](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1266s)** MoE Workshop

**[21:07](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1267s)** ... dash Workshop

**[21:07](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1267s)** Does anyone, uh-

**[21:08](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1268s)** Yeah

**[21:08](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1268s)** ... have issues finding that, let us know.

**[21:11](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1271s)** Yeah. And once you guys, uh, star and fork the repo, um, we're gonna deploy this app via Streamlit, or you can run it locally, whatever you prefer. Um, I just don't wanna deal with Python installation issues, so that's why we're...

**[21:25](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1285s)** I- I suggest if you have the internet bandwidth to go through Streamlit, but if not, doing it locally via, um, Python is fine.

**[21:33](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1293s)** And just quickly, uh, Daniel was going through the slides, but if you wanna come back to some of the steps, we shared it in the Slack channel. So you can open slides 50 to 54.

**[21:42](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1302s)** They will have the same instructions.

**[21:44](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1304s)** What's the Slack channel?

**[21:45](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1305s)** Um, MoE-

**[21:46](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1306s)** It's-

**[21:46](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1306s)** ... Mixture of Agents, uh-

**[21:49](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1309s)** Dash

**[21:50](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1310s)** ... dash, uh, Workshop

**[21:53](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1313s)** Yeah, so once you star and fork the repo, uh, you basically are gonna deploy it via Streamlit, um, or locally. Um, and basically how you deploy it on Streamlit is you go to streamlit.io.

**[22:05](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1325s)** I would suggest logging in with GitHub. That way everything is set up for you. Um,

**[22:10](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1330s)** and then deploy the cerebras-moa-workshop that you have forked into your GitHub repo, changing the main file path, and then clicking advanced settings. And once you click advanced settings, um, you have...

**[22:23](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1343s)** Uh, you just plug in your Cerebras API key here, and that's how you run the app.

**[22:28](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1348s)** So I'll, uh, wait, like, uh, like two, let's say three minutes, uh, for everyone to go and clone and, um, spin up their, um, app, and then we can go from there.

**[22:41](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1361s)** Uh, raise your hand if you need help from me or Daria. We can help you get set up if you have any questions.

**[22:47](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1367s)** Okay, let me set a timer.

**[22:49](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1369s)** If you guys wanna have an access to the presentation, here is the QR code to our Slack channel called MoE Workshop, and if you want steps on how to set up the, uh, everything with the Streamlit, you can go to the slide 50 to 54.

**[23:04](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1384s)** I already shared it in a chat there.

**[23:09](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1389s)** Yeah?

**[23:10](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1390s)** I think Kevin committed the API key. Can we just use that one?

**[23:15](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1395s)** Kevin committed the API key. Goddammit. [laughs] [laughs]

**[23:20](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1400s)** Thank you so much for [laughs] for bringing that up. [laughs] [laughs]

**[23:27](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1407s)** It's okay. His API key is rate limited. It's not like he has, like, the god API key. [laughs] But it's okay. He's an intern, right? Like [laughs]

**[23:35](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1415s)** yeah, feel free to, like, use your own though, please. [laughs] That'd be great. [laughs] 'Cause that will get rate limited. If everyone uses it, it's gonna, like, obviously get rate limited.

**[23:47](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1427s)** Daniel, I think-

**[23:47](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1427s)** I'm glad that my boss is not here.

**[23:49](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1429s)** Yeah. [laughs] [laughs]

**[23:50](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1430s)** So the secret just stays between you, us, and the internet, you know? 'Cause apparently this getting in-

**[23:56](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1436s)** The door is being record... It's being recorded. [laughs]

**[23:58](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1438s)** No, I know, I know. [laughs] I'm gonna rotate it right now. [laughs]

**[24:05](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1445s)** Perfect.

**[24:08](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1448s)** Daniel, I think we are getting the prize for the funnest workshop ever, right?

**[24:12](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1452s)** Wait, really?

**[24:12](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1452s)** Yeah, probably, right? [laughs] API key is committed. [laughs]

**[24:15](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1455s)** I kind of want a win though. [laughs] So like, um, if everyone wants to vote for us as, like, the most popular/funnest workshop, you know. I wouldn't say no, you know. [laughs]

**[24:26](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1466s)** I said how many secrets are there for you to actually-

**[24:28](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1468s)** Oh, it's a bribery thing. Okay, I see. I see. [laughs] There are strings attached to this vote. I see. I see. [laughs]

**[24:36](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1476s)** Yeah, let us know if you have any trouble spinning up the workshop, and then using definitely your own API key. Um. [laughs]

**[24:48](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1488s)** Okay.

**[24:50](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1490s)** Do we have a slide how the, um, workshop page-

**[24:53](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1493s)** I can use some help

**[24:53](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1493s)** ... front page should look like?

**[24:54](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1494s)** Yeah. Um-

**[24:55](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1495s)** I think I can use some help.

**[24:57](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1497s)** Wait, what?

**[24:58](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1498s)** Sorry?

**[24:58](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1498s)** I could use some help.

**[24:59](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1499s)** Oh, okay.

**[24:59](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1499s)** You need some help? Okay.

**[25:02](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1502s)** So I downloaded it. What do I do next?

**[25:06](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1506s)** Oh, no, you, you... It's in the README. It's basically you have to install, like, all the requirements file, and then you run one command.

**[25:15](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1515s)** It's very simple. We made it... We tried to make it as simple as possible.

**[25:18](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1518s)** Thank you, timer.

**[25:19](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1519s)** So... Oh, yeah. When, when you have it all run- running, it should look like something like this. I would say very sexy UI, you know. [laughs] [laughs]

**[25:28](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1528s)** So, um, we wanted you to really experience what MoA systems look like, because I feel like this is a very new concept, and it's a great way... This kind of app that Kevin built is a great way for you to get started with h- what the possibilities are with MoA systems, maybe in production.

**[25:44](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1544s)** So, um, basically how this UI works is that in the top you configure your summarization agent, basically the thing that summarizes all the things and it actually, like, aggregates all the individual results from your individual agents into one.

**[25:57](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1557s)** Um, we have a very basic system prompt here. You can change it if you want. And then under Agent Management, we have individual agents that you can create with custom prompts, and you...

**[26:09](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1569s)** Here you can adjust things like the temperature, the model, as well as the specific prompt that you wanna put in the agent, and also rename it, you know, to something fun.

**[26:19](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1579s)** Um, and here you can delete agents, or you can create new ones. So you can have more than three, and you can also have different layers. You can have multiple, like, uh, iterations of how many times you want them to go through the solution.

**[26:32](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1592s)** And basically, the first part is not competitive. It's just gonna be us all having fun, right? So it's gonna... I, I can ask a question here like, "Plan a trip to San Francisco for me and my friend Daria

**[26:46](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1606s)** from, from 3:00 PM to 9:00 PM," and then see.

**[26:53](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1613s)** And then what it's doing is behind the scenes it's basically spawning all of the individual agents, and then going through multiple layers of calculations for it to return the final answer.

**[27:03](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1623s)** Here we have three layers with multiple LLM calls, so it might take a little bit of time.

**[27:10](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1630s)** It's just the Wi-Fi.

**[27:11](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1631s)** Oh, it's probably the Wi-Fi actually.

**[27:13](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1633s)** Yeah.

**[27:13](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1633s)** Um, can, can you zoom to me the-

**[27:15](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1635s)** Oh, yeah

**[27:16](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1636s)** ...

**[27:19](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1639s)** And if anyone doesn't see a screen like this, could you guys let me know? And I can come and help you with any steps.

**[27:25](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1645s)** Wow, the Wi-Fi is really bad. Does anyone not have the screen?

**[27:41](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1661s)** I have the other thing.

**[27:42](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1662s)** You don't?

**[27:43](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1663s)** Yeah. So, um, I'm studying the cloud [microphone feedback] and, um, in regards to setting the secrets. So if I want... Well, hold on. So that's where I'm stuck at in regards to

**[27:53](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1673s)** Okay. Maybe I can just, like, walk you through what-

**[27:55](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1675s)** Oh, yeah

**[27:55](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1675s)** ... what we see right now on screen.

**[27:57](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1677s)** Just delete this, and then just put cerebras_api-

**[27:57](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1677s)** Um, there are multiple layers that we created

**[27:59](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1679s)** ... key equal-

**[28:00](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1680s)** Each layer is basically a set of models, and they are connected together. Layers are sequential, but at each layer models are processed in parallel. So once we get the output from layer one, they will...

**[28:10](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1690s)** it will be combined together as an input for layer two. And then after the layer three there is, uh, this, like, uh, final model that we call summarization model that will process the final output combining the results from, uh, previous layers.

**[28:24](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1704s)** So all of these tokens were generated, sacrificed [laughs] [laughs]

**[28:30](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1710s)** ... for, for the final answer. So all of these tokens basically allow you to cover more surface area and have a more comprehensive answer.

**[28:38](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1718s)** So all of this was generated through all the other models.

**[28:44](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1724s)** Yes?

**[28:45](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1725s)** So each layer is an agent, right?

**[28:49](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1729s)** So each layer has a set of agents-

**[28:51](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1731s)** Okay

**[28:51](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1731s)** ... that operate together.

**[28:53](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1733s)** Okay.

**[28:53](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1733s)** Their output is finalized after that layer, so you can think about it's concatenated and used as an input to the next layer.

**[29:02](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1742s)** Okay.

**[29:03](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1743s)** Was everyone able to ask a very fun personal question to the MoA chat? Anyone struggling with that? Happy to help.

**[29:15](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1755s)** Okay, great. So now comes the actual competitive fun part of the co- uh, of the workshop. This is all f- fun and games until comes the competition. [laughs] So, uh, then go and select the AI configure...

**[29:27](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1767s)** uh, AI configuration challenge. And basically, your job is to come up with the perfect MoA system to generate... Okay, perfect code is a little extra. Maybe it's, like- [laughs] ...

**[29:39](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1779s)** really good code. Really good code.

**[29:41](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1781s)** We believe in you.

**[29:42](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1782s)** Um, so instead of writing code yourself, you'll become an AI prompt engineer and system architect, and your goal is to configure your AI agent, like mixture of agents system, to automatically generate code that scores the maximum 120 points in our automated grader.

**[29:57](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1797s)** And basically, uh, to participate you just have to go into configure AI and generate. So here you can select. So I can actually just do it with you for the first one.

**[30:06](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1806s)** So here it has some very awesome preset responses. So let me... So let's see. You can, like, set some awesome presets that our intern created And then we can generate the code.

**[30:25](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1825s)** Hopefully the Wi-Fi is good. Okay, the code has been generated. So here, the code has been generated, and we can submit the solution. And here-

**[30:33](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1833s)** Baseline

**[30:35](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1835s)** ... the baseline is already designed with the prompt, the preset prompts, to be at, like, C, and your job is to be an A student because we're all overachievers in this room.

**[30:43](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1843s)** So basically, you can now change things like the prompt itself or the model. So let's, like, set it to the Qwen model and then see what happens. So we can generate the code again

**[30:57](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1857s)** and then submit the solution for grading. And here it's scored slightly better. So we went from a C to a B. [laughs] B. It's a solid B with literally just by changing the model, model, like, the, the model that it uses for the main agent.

**[31:12](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1872s)** So your job for the rest of this workshop is to figure out first what is the right combination of the main model, the number of cycles, like how many layers you want, the temperature, as well as the system prompt or the main prompt, and as well as the individual layers that will h- uh, that will spawn for

**[31:31](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1891s)** every single iteration. So here you can, uh, select different models, different particular prompts, and then use that to come up with the right answer. And I believe Daria and our intern both got perfect scores, so you're s- uh, shooting for perfect scores for your mixture of agent system.

**[31:47](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1907s)** Do we, do we have a function somewhere that we've given them?

**[31:50](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1910s)** Wait, uh-

**[31:50](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1910s)** Like, the actual Python function that has, uh, bugs in it?

**[31:55](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1915s)** Uh, no, that gets, um, inputted through here.

**[31:56](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1916s)** Okay.

**[31:56](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1916s)** So you can just, like, change this.

**[31:58](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1918s)** But, um, how do they... where do they find the function?

**[32:02](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1922s)** Oh, they don't. They kind of optimize it. Oh, it's right here.

**[32:05](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1925s)** Uh, no, no, no.

**[32:07](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1927s)** Default challenge.

**[32:07](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1927s)** The def- a default challenge. Where is the function itself, like the Python function?

**[32:11](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1931s)** Mm. No, it's the function. This is the function we're running.

**[32:15](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1935s)** Where is the implementation of the function that we give them as a baseline?

**[32:18](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1938s)** Oh, we don't. It, it, it... The, the, the... We change this so the challenge, like, generates the Python function from scratch.

**[32:24](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1944s)** Okay, okay. Gotcha. Okay. So this is important to say. Like, let's come back to that and set up the challenge-

**[32:29](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1949s)** Mm-hmm

**[32:29](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1949s)** ... right? 'Cause we have engineers-

**[32:30](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1950s)** Yeah

**[32:30](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1950s)** ... who know how to write Python. Um, so the challenge is here. We want to create a function that's called calculate_user_metrics, and the purpose is basically to calculate the metrics, right?

**[32:41](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1961s)** Uh, we have some details here what the function is supposed to, um, output-

**[32:45](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1965s)** Wait, um-

**[32:45](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1965s)** ... given an input

**[32:45](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1965s)** ... yeah, so this is the, the test that is used when you click grading. This is, like, the, the, the input to your AI agent system.

**[32:55](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1975s)** This is the input that will go in. And then basically, um-

**[32:59](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1979s)** Okay, I'm gonna send them the baseline function-

**[33:02](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1982s)** Okay, yeah

**[33:02](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1982s)** ... in the chat.

**[33:03](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1983s)** Feel free.

**[33:03](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1983s)** So imagine this, like, you have an interview, um, let's say a tech company, right? And at the interview they can ask you to optimize a function. For us, today, it's Python function.

**[33:13](https://www.youtube.com/watch?v=tzRvcTEapzo&t=1993s)** This Python function has some bugs, and it's also not optimized. So what we want from you is using LLMs, basically find the solution that fixes all the bugs and optimizes to the level that you get the maximum score.

**[33:25](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2005s)** We created the grader that basically will use, um, like, LLM-generated function, um, as an input, and it will give you a score. And an idea is to get 120 out of 120.

**[33:37](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2017s)** Um, you can see we already created some specific agents to help you solve this task in one shot. One agent is working with bugs. Um, it basically tries to find all the bugs in edge cases.

**[33:50](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2030s)** One agent is working-

**[33:51](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2031s)** This one

**[33:51](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2031s)** ... with, um-

**[33:51](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2031s)** Performance

**[33:52](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2032s)** ... yeah, performance, so it's gonna optimize it. You don't, you don't, like, recompute some stuff. Um, and the last one is com- what is it?

**[33:59](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2039s)** Just, like, overall.

**[34:00](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2040s)** Oh, just overall.

**[34:01](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2041s)** Just, like, general.

**[34:01](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2041s)** Yeah. So, like, the final, the final, like, model, uh, the way it can work, you can ask it to look at the outputs from, like, three or whatever number of agents you created at previous layer and kinda create a final function using the inputs from different, um, agents.

**[34:16](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2056s)** And I'm gonna send you the, uh, Python function in the Slack channel. So if you guys see some errors yourself, like engineers, right? You can actually configure the prompts this way.

**[34:26](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2066s)** You can ask one agent to, like, "Oh, I see that there is an empty list that we try to, like, access by index, right? Could you please fix that?"

**[34:33](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2073s)** And that agent will work on that specific problem. Um, or you can also see what the default config outputs and, and figure out, like, what are the remaining issues in the Python function.

**[34:44](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2084s)** So it's sort of like vibe coding but with, with your brains, right? Um- [laughs]

**[34:48](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2088s)** Isn't that vibe coding? Don't you vibe code with your brain? [laughs] Well, I don't know.

**[34:51](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2091s)** Well, I've seen, I've seen multiple ways. [laughs]

**[34:52](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2092s)** Do you turn off your brain when you vibe code and just like you really let the computer take over, huh? [laughs]

**[34:58](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2098s)** Sign up

**[35:01](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2101s)** Oh, it's... This is should be default. Like, this is literally... I just... All I did was spun up the Streamlit app. Like, are you not seeing it?

**[35:08](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2108s)** Oh, no, you have to go to the... Okay, you have to... Sorry, can you scroll up here?

**[35:13](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2113s)** And there will be a prize for whoever gets the highest score, actually. Have I thought about what the prize will be? [laughs] Not yet. So I'll take suggestions from the winner.

**[35:22](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2122s)** What about the lowest score? [laughs] Great.

**[35:27](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2127s)** How about you get zero?

**[35:28](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2128s)** Sorry, I don't know how to respond to that. I'm, I'm, like, erroring out right now. [laughs]

**[35:35](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2135s)** Not the lowest score. That's so funny.

**[35:37](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2137s)** It's actually quite good. If they can get zero, it means they can get maximum too. [laughs]

**[35:41](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2141s)** Oh, really?

**[35:42](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2142s)** Yeah. If you get, like, low... zero, let us know.

**[35:45](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2145s)** Wait, if... To get zero, can't you just edit the thing to be like, just return nothing? Wouldn't that, wouldn't that be zero?

**[35:52](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2152s)** Or be like write a-

**[35:53](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2153s)** Ooh

**[35:53](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2153s)** ... write a Rust function-

**[35:54](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2154s)** Try it. Try it

**[35:54](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2154s)** ... and then the grader will be like, [laughs] "It's Rust." [laughs]

**[35:59](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2159s)** Don't give them ideas.

**[36:00](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2160s)** Oh, okay. Okay, sorry. [laughs]

**[36:08](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2168s)** But yeah, if someone is really interested in getting maximum score and you need hints, try it yourself though, but, like, if you need hints, we're happy to give you some hints.

**[36:16](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2176s)** Oh, yeah, we can do hints, I guess. You know? [laughs]

**[36:24](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2184s)** ... hits the max score or zero, please let us know

**[36:27](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2187s)** Z- not the zero, Daria. Not the zero

**[36:29](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2189s)** No, I wanna see the first people who get zero [laughs]

**[36:31](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2191s)** Not the zero, Daria. Not the zero [laughs]

**[36:38](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2198s)** What is this current, uh, score to get [inaudible]

**[36:41](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2201s)** Sorry, what'd you say?

**[36:44](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2204s)** Like, is the top score, what is the existing top score?

**[36:47](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2207s)** But you- you put the correct spectrum

**[36:48](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2208s)** No, it's the perfect score. There was, like, three people that got it

**[36:51](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2211s)** No, that's my invitation

**[36:52](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2212s)** It's on.

**[36:53](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2213s)** Okay, everyone. Okay, can you raise your hand if you got the 120 perfect score? [applause]

**[36:59](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2219s)** Okay, everyone, congratulations. Wow, we got hella winners. Okay.

**[37:04](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2224s)** Um, a- after the Q&A, please come up to us so I can get your email, and then I can get you something fun. I don't know what it will be, so please, when you come up to me, come with suggestions of what you want.

**[37:14](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2234s)** But, like, let's keep it realistic. No Teslas, no, no, like, no large gifts like that, okay? Like, uh, so something fun.

**[37:23](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2243s)** How about a date with you?

**[37:25](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2245s)** Huh?

**[37:25](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2245s)** How about a date with you?

**[37:26](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2246s)** Oh. [laughs] Uh, I don't know about that one. Okay. Um, before we ke- you all keep going, 'cause I feel like a lot of people got the challenge, so great job, you guys.

**[37:37](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2257s)** Um, I want to do a quick Q&A with me and Daria. So if you don't mind, if you can come up with one of those if you have questions for us about anything Cerebras-related or Mixture of Agents or Mixture of Experts, come ask us questions right now, please.

**[37:53](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2273s)** Wait, can you come up to the mic? I'm so sorry for you to do this, but apparently, like, that's how we get content.

**[38:00](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2280s)** Um, do you guys got, like, something to approach the microphones with? [laughs]

**[38:04](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2284s)** Can you, can you come to the mic? I'm so sorry. You have to do cardio.

**[38:08](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2288s)** How do you-

**[38:09](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2289s)** Yeah, if you gu- guys can, like-

**[38:11](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2291s)** Okay

**[38:11](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2291s)** ... hit the mic.

**[38:12](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2292s)** How do you, how do you AutoML this stuff?

**[38:15](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2295s)** AutoML this stuff?

**[38:16](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2296s)** Yeah. Okay, so I mean, it's all fun and all to go manually and figure out the prompt. What if the prompt's slightly harder, where it would take you 100 hours or 1,000 hours to figure out the prompts and you said, "I wanna throw a solution to solve this"?

**[38:34](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2314s)** That's my question.

**[38:36](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2316s)** I mean, I feel like in the application-

**[38:37](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2317s)** Which is gonna happen, right? So I don't think that's

**[38:38](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2318s)** No, I mean, it's already happening. If you look at, like-

**[38:41](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2321s)** Okay

**[38:41](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2321s)** ... um, like, um, Devin, for example, right? Like, the code gen startup. You ask it to do something and, like, a couple hours later it comes back to you with, like, a proposed solution, right?

**[38:49](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2329s)** And it tackling beyond just, like, fix a snippet of code. It's just building whole new systems or whole new applications. So that kind of thing is already happening. It's all about, like, how can Cerebras as a company that builds custom hardware, how can we enable those people so instead of taking hours, it takes minutes?

**[39:05](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2345s)** So it's ... I don't think it's the technology that's not there yet. It's about, like, how do we make it usable in the current, like, landscape that doesn't take s- that's not so painful?

**[39:16](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2356s)** So I think it's, like, actually it's already happening. Like, to- to- to u- apply AI towards these really hard multi-hour problems. This is kind of a small scale simulation of what you could do with a lot faster inference to speed that up.

**[39:30](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2370s)** What regions are your, uh, is your hardware currently running in? And do you have plans for, uh, global distribution?

**[39:37](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2377s)** Yeah. So right now we opened, I think, uh, six data centers in the US in the last year, and we are opening one in France this year, and then we, uh, currently have plans for one in Canada as well.

**[39:49](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2389s)** And we only expect that to go more global as the time goes on.

**[39:54](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2394s)** And, uh, one more. How- how long does it take you to onboard a new model when a- a new model's released or a new version of a model?

**[40:00](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2400s)** That's a great question. I think it depends on the model. So the- the blocker for us to onboard a new model is if we have all the kernels that are written to make sure that it supports the new model.

**[40:10](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2410s)** And in some cases, like Qwen 32B, that you all have access to, that took very little time because that architecture was very similar to Llama architecture in terms of the kernels needed to run it, and we had all the available kernels.

**[40:23](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2423s)** So all it took was all a bunch of QA-ing and, like, implementing API-level features to get that to work on our system. On the other hand, there are other models, um, that are extremely hard because we don't have the right kernels ready yet to support that model at, uh, in an efficient way.

**[40:38](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2438s)** So that takes more time because the kernel engineering team needs to write the custom kernels needed for that model. So it really depends on the model architecture.

**[40:46](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2446s)** Thanks.

**[40:48](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2448s)** Um, got a question about, um, power consumption. So

**[40:53](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2453s)** this sort of new t- architecture's gonna take shorter amount of time, but what about power consumption? Like, are we talking about similar to what NVIDIA's doing, or is it more, is it less?

**[41:06](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2466s)** Yeah, that's a great question, and I think it's not a one-to-one, right? Because we have a just c- completely different chip architecture, so it really depends on the workload.

**[41:14](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2474s)** But, uh, we've observed, and this is what we put in our website, that it's around a third of the power consumption of NVIDIA GPUs for the equivalent workload. It's just that our chips are a lot more massive, so it has a lot more throughput and a lot more, like ...

**[41:26](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2486s)** It can just take in a lot and generate more. Um, and- and it takes a significant number of chips, uh, NVIDIA chips, to match, like, what one system can do.

**[41:35](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2495s)** So it's not an apples to apples, but, like, I think, uh, we are a lot more power efficient in most use cases.

**[41:43](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2503s)** That's a great question.

**[41:45](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2505s)** It is. I do get that question also, so it's a very commonly asked question, I think. Everyone's like, "How does this big chip take in energy?" Okay. What's up?

**[41:54](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2514s)** Uh, my question is about a mixture of, uh, agents when I compare with, um, I don't know, like, um, the SOTA models, you know? Like, um, benchmarks-wise, where I sh- I should put it.

**[42:08](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2528s)** I think it's, like, about the configuration of the MoA agent, and I think that's where things get a little bit tricky. It's like- If you have really shitty prompts for your MoA system, it's gonna perform shittily, right?

**[42:19](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2539s)** So it's about like a tu- it's like tuning all of the prompts in your MoA system, and then it will perform better in the benchmark. So you actually do need to put in...

**[42:27](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2547s)** It's not like an out of the box thing, right? Because it's not training. It's like-

**[42:30](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2550s)** Mm

**[42:30](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2550s)** ... optimizing the system for your use case. So you need to make sure that you put in the engineering work needed to optimize all of the whole system, whether it's like using the right models or is it writing the like...

**[42:42](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2562s)** All of the combination of the things needs to work out for it to be better. The whole point though is that it can be better. It's just that you have to like actually like engineer it to be better.

**[42:51](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2571s)** Well, I think like from the theory perspective, if you have like... If you have an idea of like what's the ensemble learning case, where you create like multiple models that communicate between each other, and like together, ensemble basically provides a more robust, better solution than just one model.

**[43:07](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2587s)** So this is inspired by that, by like, you know, like decision trees or like-

**[43:10](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2590s)** Yeah

**[43:10](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2590s)** ... you know, when we created like standard ML models, we always get like more... less, less I guess like, um, memorized solution, uh, more generalized from multiple models. So in theory, even if you configure each model the same way and create the same prompt, the final answer can be better than just one model.

**[43:29](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2609s)** Yeah, yeah. Like, uh, XGBoost got to my mind when I saw the, that kind of approach, right? Like, you have multiple, uh, like a swarm of decisions and then you can get like, um...

**[43:41](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2621s)** I, I guess what I'm trying to get at is maybe there is a trade-offs when you have like too many, um, trees or agents.

**[43:49](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2629s)** Yeah.

**[43:50](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2630s)** And, uh, like, um, maybe like, uh, if the question that you need is too off, uh, it, it, it-

**[43:58](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2638s)** Can it like o- like can it like create worse solution if you create too many agents?

**[44:04](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2644s)** I, I guess if there is a danger of, uh, being more like a homogeneous answer-

**[44:10](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2650s)** Mm

**[44:10](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2650s)** ... if you have, uh, too many agents.

**[44:13](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2653s)** Mm.

**[44:13](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2653s)** Because maybe you have like a single agent that gets, gets this right, but you have like-

**[44:19](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2659s)** Right

**[44:19](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2659s)** ... 2,000 agents that get it wrong.

**[44:20](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2660s)** Yeah. This is a very good question. And so for like Mixture of Experts, when we create different experts, we also think about it this way, like how many agent, how many experts you wanna have, so then they're all kind of like used in a network.

**[44:32](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2672s)** So here, what's likely gonna happen, if you create too many agents, not all of them are gonna be used. So you will create like redundancy in the network, and you will just spend more time like getting the output from like ex- like agents here, and they're not gonna be used in the final solution, if that makes sense.

**[44:48](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2688s)** Yeah, yeah. I feel like, like feature importance in XGBoost, right?

**[44:51](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2691s)** Yes, yes, yes.

**[44:53](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2693s)** Okay, cool. I got it. Thank you.

**[44:55](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2695s)** Yeah. Hi. Uh, do you all support like bringing your own fine-tune model? Uh, like let's say if it's fine-tune on like Qwen 32 billion itself, uh, which you already support.

**[45:03](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2703s)** We do for enterprise clients. I know that's not the answer anyone wants to hear, but right now we are working on supporting LoRA fine-tune models. That's in the roadmap, but it's not currently supported.

**[45:14](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2714s)** But if you're an enterprise customer that's looking to onboard, uh, custom models, uh, we do have a number of customers, uh, running fine-tune models in our cloud.

**[45:28](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2728s)** Hello. Yes, a short question. Uh, did you already tried diffusion text generation models? Like they're 10 time faster than simple LLMs, and they may have super different architecture and how it, uh, fits your approaches and cores.

**[45:46](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2746s)** I'm curious, are you working on diffusion models yourself?

**[45:49](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2749s)** Uh, no. Not now. We mostly trying to use it, onboard it from pragmatic perspective, and they already really fast and probably with, uh, with your approach it will be much faster, like 10 time.

**[46:02](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2762s)** Yeah. So from like diffusion models, um, they're definitely like one of the architecture to consider after Mixture of Experts and transformer-based architectures. Um, the field is es- exploring different types of models.

**[46:13](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2773s)** There is state-space models, you know, all of them have different like improvements on top of the existing transformer decoder. I would say right now they're still in sort of like research.

**[46:23](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2783s)** Yeah.

**[46:23](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2783s)** So in our like inference API, uh, we kind of try to put models that are proven to be the best and they are like robust. For diffusion models, I think we still trying to scale, like from the research perspective, trying to figure out what's the best recipe to train them.

**[46:38](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2798s)** But, um, I, I know that this is a very interesting research direction that, uh, labs are looking at.

**[46:44](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2804s)** Thank you.

**[46:44](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2804s)** I did see an internal demo though that was insane around diffusion models. So I, uh, like diffusion models, uh, on Cerebras hardware is gonna be insane when it, when it comes out.

**[46:53](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2813s)** Yes. [laughs]

**[46:55](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2815s)** That's not helpful to anyone, but, you know, I thought- [laughs] ... I'd just throw that in there. [laughs] I can't even talk about it 'cause it's, the, the guy was like, "Don't talk about it now." [laughs]

**[47:02](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2822s)** But I'm like... But I'm being very vague about it, you know.

**[47:05](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2825s)** So I have a question related to what the previous gentleman asked about fine-tuning model. So say for example, I have a new architecture-

**[47:14](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2834s)** Mm-hmm

**[47:15](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2835s)** ... um, which, which has got certain different layers which are not there on, uh, not supported by Cerebras or does not have those kernels defined. What would happen for those kind of situation?

**[47:25](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2845s)** Yeah, that's a great question. I think, uh, one of our customers, Mistral, um, is a great example of this, where they brought in a custom architecture model, um, and they were like, "Hey, uh, we wanna run this on Cerebras."

**[47:35](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2855s)** And basically what it happens is like a partnership and a collaboration between their engineers and our engineers to make sure that all of the kernels are in place to support their new architecture.

**[47:43](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2863s)** So it's very simple. It's just like all, all our hardware is, if you think about it, is a bunch of memory and a bunch of compute that are organized in a very efficient way in a very v- like large surface area.

**[47:54](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2874s)** That's all it is. So we can technically, in theory, support like a very diverse set of models and architectures that may not even exist yet.

**[48:01](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2881s)** Okay.

**[48:01](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2881s)** So it's all about like creating that partnership and figuring out like how do we support the models that we don't yet support.

**[48:07](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2887s)** So that partnership is more about de- defining those kernels so that the architecture can take-

**[48:10](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2890s)** Um, there's al- also other quirks about models. Like if there is like custom like RL or something, you know, like it's all about like making sure everything is supported that you wanna run in your model.

**[48:20](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2900s)** Thank you.

**[48:24](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2904s)** Okay. Um, okay, last call for questions.

**[48:32](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2912s)** Yeah. Um, so I got here late, but do you think you'll ever do, uh, real time APIs and sort of those other multimodal models as well?

**[48:42](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2922s)** So we actually support, uh, we released our first multimodal API, uh, not available publicly, but through the Mistral app. So now if you use Mistral, uh, Mistral Large 2, uh, the, the Le Chat, um, par- ma- some of the image-based queries are running on hardware.

**[48:57](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2937s)** So, uh, next comes our cloud. So once we have it running in one place, we assume, uh, we're going to scale it into our public cloud. So that will be coming pretty soon actually to our Cerebras cloud for multimodal.

**[49:08](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2948s)** Around real time, we are actually thinking about this, so like I would love to learn more about your use case. Um, so yeah, real time is definitely a very interesting, I think, idea for the company because of the speed of our inference.

**[49:21](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2961s)** I think it'll be great in like real time use cases.

**[49:25](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2965s)** I think we have time for more questions.

**[49:27](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2967s)** Yeah, we do. We have like so much time.

**[49:28](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2968s)** It's like forty, forty minutes left.

**[49:29](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2969s)** Yeah. Maybe not all forty-five minutes though, but you know. [laughs] What's up?

**[49:34](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2974s)** So I'm curious, have, has there been, uh, models, um, engineered especially for Cerebras hardware? As in like, you know, you have new types of capabilities, and I'm curious, uh, uh, how good are people at exploiting those capabilities, right?

**[49:45](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2985s)** Because people are taking existing models, and yes, it's easy to, you know, port them if you have the kernels, but what about stuff that you really would, um, encourage people to try?

**[49:56](https://www.youtube.com/watch?v=tzRvcTEapzo&t=2996s)** Wow, this is a very good question. Um, so it really depends on what your use case is. If you are a researcher who wants to try a new architecture and train it, I would say we have specific, um, advantages for unstructured sparsity algorithms.

**[50:11](https://www.youtube.com/watch?v=tzRvcTEapzo&t=3011s)** So you can try that. Um, I don't think it's at the speed of any other hardware. Um, so like if you try that on GPU, it's gonna be hard.

**[50:19](https://www.youtube.com/watch?v=tzRvcTEapzo&t=3019s)** Um, that's for pre-training side. For inference side, um-

**[50:23](https://www.youtube.com/watch?v=tzRvcTEapzo&t=3023s)** I think for inference side, not yet, because we released inference like nine months ago. So it's a very, very new product, and as we're working with, uh, frontier model companies like Mistral, we're planning on have- working with them even more closely to design models specifically to take advantage of not only our current generation of chips, but our

**[50:41](https://www.youtube.com/watch?v=tzRvcTEapzo&t=3041s)** future generations of chips. We'll have even more, uh, optimizations.

**[50:45](https://www.youtube.com/watch?v=tzRvcTEapzo&t=3045s)** But maybe from the inference perspective, if you have a very large model you wanna serve, then Cerebras is the best position to do that. It's gonna be s- gonna scale, you know, multiple chips.

**[50:55](https://www.youtube.com/watch?v=tzRvcTEapzo&t=3055s)** You're gonna use multiple chips, and you won't have to like distribute the model weights and wait, you know, uh, for all this like orch- orchestration to work together. Um, so I would say like the best use case here is like if you have a very large model, then use Cerebras inference.

**[51:12](https://www.youtube.com/watch?v=tzRvcTEapzo&t=3072s)** So I have two questions. First is, you know, like what kind of model sizes can be hosted simultaneously on, on a Cerebras instance?

**[51:21](https://www.youtube.com/watch?v=tzRvcTEapzo&t=3081s)** On one instance or like in a s- like what, what-

**[51:23](https://www.youtube.com/watch?v=tzRvcTEapzo&t=3083s)** Well, like when I'm using it now, I don't know how many, uh,

**[51:28](https://www.youtube.com/watch?v=tzRvcTEapzo&t=3088s)** VMs are currently-

**[51:30](https://www.youtube.com/watch?v=tzRvcTEapzo&t=3090s)** So it's not a VM, it's like the number of systems, but basically there's no limit to the size of the system because what we can do is we can just infinitely add more chips.

**[51:39](https://www.youtube.com/watch?v=tzRvcTEapzo&t=3099s)** Like, so like go, go... We can go from like as small as like an eight billion parameter model, and we can go all the way up to like, like Maverick is a recent model that we onboarded.

**[51:49](https://www.youtube.com/watch?v=tzRvcTEapzo&t=3109s)** We're planning on supporting the bigger Meta models, you know. Um, there's no limit because we can just scale linearly. Our networking architecture actually very simple, just-

**[51:58](https://www.youtube.com/watch?v=tzRvcTEapzo&t=3118s)** But there's a cost associated with it.

**[51:59](https://www.youtube.com/watch?v=tzRvcTEapzo&t=3119s)** Of course.

**[52:00](https://www.youtube.com/watch?v=tzRvcTEapzo&t=3120s)** Right. So, uh, and would... I wouldn't be able to partition a, a single, uh, SoC or, or one Cerebras instance into-

**[52:10](https://www.youtube.com/watch?v=tzRvcTEapzo&t=3130s)** Oh, we can't. We don't offer that right now in our cloud. Basically-

**[52:13](https://www.youtube.com/watch?v=tzRvcTEapzo&t=3133s)** You can't partition.

**[52:13](https://www.youtube.com/watch?v=tzRvcTEapzo&t=3133s)** No. We basically handle it... We handle the load... It's an a... We currently only offer the service unless it's like an on-prem client with just an API. So, um, we give you rate limits that you can hit, and we in the back end provision the number of systems needed to match your, like, workload.

**[52:29](https://www.youtube.com/watch?v=tzRvcTEapzo&t=3149s)** For the public API that y- everyone use today, that's a shared pool where we set rate limits for each user, and then they can consume until that rate limit.

**[52:41](https://www.youtube.com/watch?v=tzRvcTEapzo&t=3161s)** Great question. Awesome. Um, if there are no more questions, um, uh, me and, um, Daria will be up here, uh, if you have more questions to come up to us.

**[52:51](https://www.youtube.com/watch?v=tzRvcTEapzo&t=3171s)** Or if you're a startup looking for inference, I'm the guy to talk to. And if you also got one twenty, please bring you getting one twenty. Like get the proof, and then I'll get your email and give me ideas for prizes, and then we can go from there.

**[53:05](https://www.youtube.com/watch?v=tzRvcTEapzo&t=3185s)** Thanks so much for coming, everyone.

**[53:06](https://www.youtube.com/watch?v=tzRvcTEapzo&t=3186s)** Thank you. [clapping] [outro music]
