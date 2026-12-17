---
title: "Self-Training Agents: Hermes Agent, HF Traces, Skills, MCP & Finetuning  — Merve Noyan, Hugging Face"
video_id: "OV56RddyFuU"
url: "https://www.youtube.com/watch?v=OV56RddyFuU"
upload_date: "2026-05-13"
date_precision: "exact"
duration: "19:11"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2992
---

# Self-Training Agents: Hermes Agent, HF Traces, Skills, MCP & Finetuning  — Merve Noyan, Hugging Face

[Watch on YouTube](https://www.youtube.com/watch?v=OV56RddyFuU) · uploaded 2026-05-13 · 19:11 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/OV56RddyFuU-self-training-agents-hermes-agent-hf-traces))

## Transcript

**[00:00](https://www.youtube.com/watch?v=OV56RddyFuU&t=0s)** [on hold music] Hello, everyone, and welcome to this talk in, uh, Open Agent, uh, Ecosystem, and, uh, I would like to call it Having an AI Engineer at Your Fingertips.

**[00:25](https://www.youtube.com/watch?v=OV56RddyFuU&t=25s)** Um, I'm Merve, and I work in the open source team of Hugging Face. How many of you are hugging f- using Hugging Face on daily basis?

**[00:33](https://www.youtube.com/watch?v=OV56RddyFuU&t=33s)** Oh, let's change that. This is not okay. Um, but first, let's talk a bit about open source and what it is. So when it comes to machine learning, open source is absolutely differential.

**[00:45](https://www.youtube.com/watch?v=OV56RddyFuU&t=45s)** Basically, you have the open-weight models, um, that go in with non-commercial licenses. We call them open-weight. And then we have open source models that have, uh, commercially available licenses, such as this one from DeepSeek.

**[01:00](https://www.youtube.com/watch?v=OV56RddyFuU&t=60s)** It's called, uh, uh, MIT License or Apache 2.0. And then there is, like, even more open license, uh, models that have the code open. If you have, like, agents there, the harness is open, everything is open, and this matters even more by the fact that, like, yesterday or the other day, it was revealed that the Claude, uh,

**[01:21](https://www.youtube.com/watch?v=OV56RddyFuU&t=81s)** performance was going down. Uh, so if you, if you have everything in the open, nothing changes without you knowing, no performance degradation without you knowing. Everything's great. Uh, but on top of it, if you have access to the weights, you can shrink them, you can quantize them, you can fine-tune them if you feel like it.

**[01:44](https://www.youtube.com/watch?v=OV56RddyFuU&t=104s)** And it's absolute guaranteed privacy for your end user because, uh, you can deploy it to edge devices, browsers without the data going somewhere else. Uh, this matters a lot, in my opinion, even more these days with the security breaches and everything.

**[02:02](https://www.youtube.com/watch?v=OV56RddyFuU&t=122s)** And there was this argument maybe a few years ago that open source models aren't as good as closed.

**[02:08](https://www.youtube.com/watch?v=OV56RddyFuU&t=128s)** No, no, no, no. No, this is not the case. Like you see, for instance, the latest, uh, GLM 5.1 is absolutely crushing it, and I'm actually using it in my coding setup.

**[02:17](https://www.youtube.com/watch?v=OV56RddyFuU&t=137s)** Uh, the, this is the, uh, Artificial Analysis Intelligence Index, and the green ones are open models, meanwhile the black ones are the closed models. And we are-- we just catched up, and we will catch up even more with the upcoming models and stuff.

**[02:35](https://www.youtube.com/watch?v=OV56RddyFuU&t=155s)** And let's go back to Hugging Face Hub. So everything is facilitated through Hugging Face Hub, all of the open releases. It's the infra layer for all of your open source, uh, workflows.

**[02:48](https://www.youtube.com/watch?v=OV56RddyFuU&t=168s)** And as of now, it's hosting even more models. I should have updated the number. It's probably close to three million. A lot of datasets, spaces, and everything, but that's not all when it comes to the agentic ecosystem, and this is what we are gonna talk about today.

**[03:03](https://www.youtube.com/watch?v=OV56RddyFuU&t=183s)** So when you go to the models, uh, you can filter for agentic models. Uh, they are mostly the trending ones. And there is, like, two types of models, in my opinion.

**[03:15](https://www.youtube.com/watch?v=OV56RddyFuU&t=195s)** There is the v-vision LMs, and then there is the LLMs. And the vision LMs can also act as, like, a computer use agent over the screenshots. They know where to click, et cetera, which is pretty cool.

**[03:27](https://www.youtube.com/watch?v=OV56RddyFuU&t=207s)** And one trend I have recently noticed is the fact that you have, uh, labs releasing their LLMs as vision, uh, with vision capabilities day zero. Like, for instance, the Gemma 4 was an omni model, and still it's an agentic model.

**[03:45](https://www.youtube.com/watch?v=OV56RddyFuU&t=225s)** There is a Qwen 3.5. Uh, there is Kimi Ki- uh, Kimi K2.5. These were VLMs. So I foresee that all of these models will be, over time, uh, released day zero with vision capabilities.

**[04:00](https://www.youtube.com/watch?v=OV56RddyFuU&t=240s)** And, uh, it's super easy to run this actually. Like, you can just use, like, vLLM, uh, MLX, or, like, llama.cpp, llama-server, uh, from the get go with, like, few lines of code.

**[04:13](https://www.youtube.com/watch?v=OV56RddyFuU&t=253s)** Like, it used to be much more, um, friction-y, but these days, this is, uh, not a big deal.

**[04:21](https://www.youtube.com/watch?v=OV56RddyFuU&t=261s)** And if you want to compare open models, we have recently launched this feature called Benchmark Datasets. So when you go to the datasets, on the left-hand side, there is like, uh, on the bottom, there is a bench-benchmark button.

**[04:35](https://www.youtube.com/watch?v=OV56RddyFuU&t=275s)** You just click it, and then you can see the popular benchmarks such as SWE, uh, SWE-bench Pro or Humanity's Last Exam or AIME and others. And when you go to, for instance, SWE-bench to see, like, how your agent is, like, good in coding and stuff, uh, you see the open models ranked according to the scores.

**[04:59](https://www.youtube.com/watch?v=OV56RddyFuU&t=299s)** So, like, currently, GLM 5.1 is top of the list.

**[05:04](https://www.youtube.com/watch?v=OV56RddyFuU&t=304s)** So it's also easy to pick an open model these days because there's three million models out there, and it used to be a challenge to pick different models.

**[05:14](https://www.youtube.com/watch?v=OV56RddyFuU&t=314s)** And if you actually want to vibe check it, Hugging Face has this ser- uh, service called Inference Providers, uh, which does routing for the best models to best providers, like all of the providers out there.

**[05:26](https://www.youtube.com/watch?v=OV56RddyFuU&t=326s)** There's Groq, Cerebras, I don't know, Novita, ev-everything. And then it's super easy to compare them as well if you see, like, uh, you have the cheapest or the fastest option.

**[05:39](https://www.youtube.com/watch?v=OV56RddyFuU&t=339s)** Actually, I had to truncate it, but also there is the Tool Use column, so you can actually pick one of the open source models for the agentic use case and stuff.

**[05:48](https://www.youtube.com/watch?v=OV56RddyFuU&t=348s)** And going back to agents after all of these, uh, Hugging Face Hub shill, uh, Hugging Face Hub actually recently has shipped a ton of, uh, features for you to use open models with agents, agents and stuff.

**[06:04](https://www.youtube.com/watch?v=OV56RddyFuU&t=364s)** And first off, like, there is the MCP server where you can plug the hub into your LLM And there is, uh, skills, uh, which allow you to even vibe train models.

**[06:16](https://www.youtube.com/watch?v=OV56RddyFuU&t=376s)** Like, you just go to your agent and say, "Train Qwen two-- three point five on this data set for me," and then it just trains. Which to me is like a sci-fi at this point because it used to not exist and, like, there is so many things going on in the back and, uh, and the a-agent actually

**[06:34](https://www.youtube.com/watch?v=OV56RddyFuU&t=394s)** handles them very well. And then there is the local agents, so you can run full coding agents, uh, locally from models with Hugging Face Hub because we integrate very well to them.

**[06:48](https://www.youtube.com/watch?v=OV56RddyFuU&t=408s)** And coming to the first one, so basically my talk will be consisting about all of these. Uh, coming to the first one, there is the local coding agents and your options, you have, like, actually many, many options, but, like, one of my favorites is Pi because it's, like, super simple to set up.

**[07:06](https://www.youtube.com/watch?v=OV56RddyFuU&t=426s)** Uh, basically you can... I, I think you can also use it with inference providers remotely, but also if you want to serve, like, a local coding agent, you can use llama.cpp to serve it, and then Pi will directly consume that.

**[07:19](https://www.youtube.com/watch?v=OV56RddyFuU&t=439s)** And, uh, something very cool is also llama-agent, which is baked into llama.cpp as a binary that you can just directly execute and start a model by giving Hugging Face Hub ID.

**[07:32](https://www.youtube.com/watch?v=OV56RddyFuU&t=452s)** So it's super easy as well to get a local agent running.

**[07:38](https://www.youtube.com/watch?v=OV56RddyFuU&t=458s)** Uh, I will share my slides on my Twitter account after, so no need to take pictures. [chuckles] My-- one of my most favorite things these days is Hermes Agent, and I will just die on this hill.

**[07:50](https://www.youtube.com/watch?v=OV56RddyFuU&t=470s)** So this is like, this is a bit one step even further to, uh, from the, uh, OpenClaw by means of memory management and everything, and it's actually super easy to get started with that.

**[08:03](https://www.youtube.com/watch?v=OV56RddyFuU&t=483s)** And, uh, it is you can either use it locally or with Hugging Face Inference Providers. So for instance, I was playing with that. Uh, like, the setup wizard does everything for you.

**[08:15](https://www.youtube.com/watch?v=OV56RddyFuU&t=495s)** You just give the keys and stuff and then integrate into your Slack or WhatsApp or whatever, and you're good to go. And I absolutely recommend using this. If you want to use it with an open model, I absolutely recommend GL-GLM 5.1.

**[08:30](https://www.youtube.com/watch?v=OV56RddyFuU&t=510s)** For instance, I actually failed initially to integrate into Slack. I have witnesses in here, my colleague, uh, Nils is here. And, um, I asked GLM 5.1 to fix it, uh, with the Hermes Agent, and it's fixed on its own and it's, uh, it was a good day.

**[08:49](https://www.youtube.com/watch?v=OV56RddyFuU&t=529s)** Like, uh, I, I think GLM 5.1 is a very good model and I cannot... I can't absolutely wait to use it with Gemma 4. But also this weekend, there was, like, on Twitter, there was a rumored, uh, MiniMax model coming up, so I will also probably try with that and share my findings.

**[09:10](https://www.youtube.com/watch?v=OV56RddyFuU&t=550s)** So I absolutely recommend using Hermes Agent with the open models.

**[09:17](https://www.youtube.com/watch?v=OV56RddyFuU&t=557s)** And one more thing, so basically, uh, Hugging Face Hub now has a new dataset repository type called traces, and this is basically all of your, uh, Codex, uh, Claude Code or Pi traces, they host it.

**[09:33](https://www.youtube.com/watch?v=OV56RddyFuU&t=573s)** And for instance, if you go to your, um, if you pushed, uh, a trace, uh, and then you go over there, you will see in the dataset viewer, if you click on the traces column, uh, it pops up like this.

**[09:50](https://www.youtube.com/watch?v=OV56RddyFuU&t=590s)** It is very nicely parsed, and you can just explore your data. And then later, if you want, you can even train a model on that, which is pretty cool in my opinion.

**[10:00](https://www.youtube.com/watch?v=OV56RddyFuU&t=600s)** And, uh, if you want to push your agent traces, you, you can just upload your sessions from, uh, these, uh, paths and nothing else is needed. And we will also probably have Hermes Agent very soon for traces.

**[10:15](https://www.youtube.com/watch?v=OV56RddyFuU&t=615s)** Uh, going back, if you want to use-- i-if you want more options to serve LLM behind the agent locally, so some tips and tricks in finding a good model.

**[10:25](https://www.youtube.com/watch?v=OV56RddyFuU&t=625s)** You just go to Hugging Face. There is an Other tab. Under the Other tab, there is the Apps. So these apps are like LM Studio, Jan, um, llama.cpp, everything that is for local serving is over there.

**[10:40](https://www.youtube.com/watch?v=OV56RddyFuU&t=640s)** And when you filter for them, you have the models that are supported by these, uh, by these, uh, local apps. So whatever you want to serve, we have you covered.

**[10:52](https://www.youtube.com/watch?v=OV56RddyFuU&t=652s)** And when you go to the model repository, something very cool in my opinion is that on the left-hand, right-hand side, there is GGUF, uh, section. So basically GGUF, if you don't know, it's supported.

**[11:04](https://www.youtube.com/watch?v=OV56RddyFuU&t=664s)** It's, it's basically comes in llama.cpp, the file, uh, format, uh, that is supported in many things like Ollama, LM Studio, everything. And you have the hardware compatibility. For instance, the Gemma 4 larger model, if you quantize it to four-bit, it fits inside an L4 GPU, uh, with the twenty-four gigabyte of VRAM.

**[11:29](https://www.youtube.com/watch?v=OV56RddyFuU&t=689s)** So I think this is very cool, and this is also served to, uh, MLX repositories as well. And when you go to the, again, to the model repository, if you have absolutely zero clue on how to serve this model, on top right there is Use This Model, and you have the options of the local apps that the

**[11:46](https://www.youtube.com/watch?v=OV56RddyFuU&t=706s)** model is supported in. And when you click that, you see, like, only with few lines of command, uh, that you can run, you install, you get the model served, and voila.

**[11:57](https://www.youtube.com/watch?v=OV56RddyFuU&t=717s)** It's very, very convenient to run the open models these days.

**[12:03](https://www.youtube.com/watch?v=OV56RddyFuU&t=723s)** And lastly, supercharging your coding agents using Hugging Face skills. So there is-- we have like bunch of skills in order to get you started with training, uh, I don't know, inferring with the open models, using open models, exploring open datasets, using AI apps, everything.

**[12:24](https://www.youtube.com/watch?v=OV56RddyFuU&t=744s)** And, uh, we have this thing called Hugging Face CLI skill, which allows coding agents to manage repositories, uh, run jobs, launch demos and everything. And this is how you can install it.

**[12:37](https://www.youtube.com/watch?v=OV56RddyFuU&t=757s)** Uh, you can just, uh, type HF skills on Google, and you will find the, uh, commands. Uh, but we have more skills than that. So basically, this allows you to plug Hub in into your agent, like give you all of the, uh, Hugging Face Hub exploration.

**[12:53](https://www.youtube.com/watch?v=OV56RddyFuU&t=773s)** But rest of the skills are super cool. There is LLM trainer skill. Basically, this is, uh, this is not only for LLMs, but also vision-language models. You can just tell the model to, okay, train this model on this dataset, and it will just kick off the job remotely, uh, on our infra or like y-locally, wherever you want.

**[13:16](https://www.youtube.com/watch?v=OV56RddyFuU&t=796s)** And there is Gradio skill, which allows you to build demos, and there is Hugging Face dataset skill, which allows you to, um, explore datasets, uh, through our Dataset Viewer API, and you can install it very easily.

**[13:32](https://www.youtube.com/watch?v=OV56RddyFuU&t=812s)** Again, we come with more integrations. I just put, uh, Claude and Gemini here.

**[13:39](https://www.youtube.com/watch?v=OV56RddyFuU&t=819s)** So putting this into action, for instance, I asked the model, uh, to... I, I asked Claude Code to say, "Hey, can you train Qwen2-VL on LLaVA-InstructMix?" Which is like a vision-language dataset.

**[13:54](https://www.youtube.com/watch?v=OV56RddyFuU&t=834s)** And it asked me a few questions. It said, "Okay, which instance would you like this to go in?" Because you have multiple options. Uh, the model actually, like in the backend, the agent actually, uh, calculates the amount of VRAM required to run, uh, fine-tune that model in a given batch size and everything.

**[14:13](https://www.youtube.com/watch?v=OV56RddyFuU&t=853s)** So it handles everything for you. It just asks you a few questions, "Okay, what is your validation split?" Blah, blah. And then it just l-launches the job, which to me is absolute sci-fi still to this day as a person who have been training models since, I don't know, beginning of my career, like, uh, six, six years. [chuckles]

**[14:33](https://www.youtube.com/watch?v=OV56RddyFuU&t=873s)** And you-- at the end, you just find your model on Hub. And this is not limited to LLMs and VLMs. I have recently shipped, um, skills for, for instance, training object detectors or, I don't know, s-Segment Anything Model and everything for vision.

**[14:51](https://www.youtube.com/watch?v=OV56RddyFuU&t=891s)** It handles, for instance, different bounding box types and everything. You just give the command and let it handle everything.

**[15:00](https://www.youtube.com/watch?v=OV56RddyFuU&t=900s)** And going back to MCP, what do we serve? Uh, we have models, dataset, spaces, search for your task, uh, semantic search for spaces. So if you don't know spaces, it's like the App Store of AI.

**[15:13](https://www.youtube.com/watch?v=OV56RddyFuU&t=913s)** You have a ton of, uh, apps over there for absolutely everything you could see. And also we have something called jobs, which allows you to kick off, uh, one-off jobs that ends like, uh, if it fails or if it succeeds, and you pay for the amount of time it was up.

**[15:32](https://www.youtube.com/watch?v=OV56RddyFuU&t=932s)** And also you can query these apps from MCP. Like, I'm gonna show you shortly, but it plays nicely with all of your favorite platforms.

**[15:43](https://www.youtube.com/watch?v=OV56RddyFuU&t=943s)** And so for instance, in here I ask the model, "Generate image of a baklava made of yarn," and then it will call, uh, the Hugging Face space of Qwen-Image, which is an image generation model hosted remotely, and then it will query that and it will bring, um, the output of that.

**[16:02](https://www.youtube.com/watch?v=OV56RddyFuU&t=962s)** It's works very nice. Look. But you need to turn on, there is a setting in the MCP called dynamic spaces. If you want more options of like... If you want absolutely all of the spaces, you need to turn that on, which is a bit of, b-bit experimental.

**[16:22](https://www.youtube.com/watch?v=OV56RddyFuU&t=982s)** And here is some few ideas that you can use spaces MCP, uh, but you're absolutely not limited to those. And tying it all together, my colleague, Nils, has built, uh, something, I, which I found cool, so I wanted to share.

**[16:36](https://www.youtube.com/watch?v=OV56RddyFuU&t=996s)** So basically, on Hugging Face Hub, there is papers and these papers, basically AI-related papers. We want people to be able to ask questions to these papers or share. Uh, but not all of the papers come with markdown, uh, which the model, which we can index and stuff.

**[16:56](https://www.youtube.com/watch?v=OV56RddyFuU&t=1016s)** So we OCR thirty, thirty thousand papers, uh, using Codex, Open OCR models and jobs all through prompting, which is a bit crazy. So the steps to do that is firstly, pick an OCR model that is cheap and nice and performant.

**[17:12](https://www.youtube.com/watch?v=OV56RddyFuU&t=1032s)** Ask the LLM to kick off a processing job and actually write the code for that and then kick it off on Hugging Face infra, and then let the skill set up the instance of hosting that model and everything without you going through the pain of the napkin math, and then profits.

**[17:31](https://www.youtube.com/watch?v=OV56RddyFuU&t=1051s)** So to pick an OCR model, you need to, um, you need-- you can go to olmOCR-Bench, which is a benchmark dataset that I have previously shown you.

**[17:40](https://www.youtube.com/watch?v=OV56RddyFuU&t=1060s)** The first result is Chandra OCR. But don't be fooled by this. We have just today shipped a skill that you can just ask the model, "Okay, what is the best model on OCR for fine-tuning?"

**[17:54](https://www.youtube.com/watch?v=OV56RddyFuU&t=1074s)** And it will also make recommendations around fine-tuning and stuff. So i-if you need like smaller models, et cetera, it will handle everything for you with this skill. So it's pretty cool.

**[18:04](https://www.youtube.com/watch?v=OV56RddyFuU&t=1084s)** Check it out. Um, once you pick the model, okay, we, in this case, we use Chandra. Uh, we ask model to write the script, and it did. And then the agent just does the la-napkin math for the instance and, uh, calculates the cost of the running job and everything.

**[18:25](https://www.youtube.com/watch?v=OV56RddyFuU&t=1105s)** And then these jobs will be... So, so basically, these jobs will be rerun. So we have recently launched this infra, uh, product called Buckets, uh, which is like, uh, S3 buckets, but much cheaper and faster, um, that you can use with, uh, mounting.

**[18:42](https://www.youtube.com/watch?v=OV56RddyFuU&t=1122s)** And yeah, basically, um, you can just use that. And you can get started, uh, in these links. I hope you like this talk. Thank you so much. [audience clapping] [outro jingle]
