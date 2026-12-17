---
title: "Foundry Local: Cutting-Edge AI experiences on device with ONNX Runtime/Olive — Emma Ning, Microsoft"
video_id: "l614N5W60ls"
url: "https://www.youtube.com/watch?v=l614N5W60ls"
upload_date: "2025-06-27"
date_precision: "exact"
duration: "22:52"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2796
---

# Foundry Local: Cutting-Edge AI experiences on device with ONNX Runtime/Olive — Emma Ning, Microsoft

[Watch on YouTube](https://www.youtube.com/watch?v=l614N5W60ls) · uploaded 2025-06-27 · 22:52 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/l614N5W60ls-foundry-local-cutting-edge-ai-experiences-on))

## Transcript

**[00:00](https://www.youtube.com/watch?v=l614N5W60ls&t=0s)** [upbeat music] Hello, everybody.

**[00:16](https://www.youtube.com/watch?v=l614N5W60ls&t=16s)** Uh, my name is Emma. I'm a program mani-- uh, product manager at Microsoft. It's a pleasure to talk to you today about Foundry Local, which enables developers to easily build up cross-platform applications powered by local AI.

**[00:35](https://www.youtube.com/watch?v=l614N5W60ls&t=35s)** So let's get started. Uh, the first question is, if the cloud AI is so powerful, why do we need local AI?

**[00:46](https://www.youtube.com/watch?v=l614N5W60ls&t=46s)** So here are four key reasons based on our conversations and observations with our customers. So first of all, how does cloud AI work in an environment with low network bandwidth or even offline access?

**[01:04](https://www.youtube.com/watch?v=l614N5W60ls&t=64s)** Many of you have experienced the bad internet during this conference, right? And a common sentence we have heard from many speakers with live demo is, "Oh, finger crossed. Hopefully the Wi-Fi connection is good."

**[01:20](https://www.youtube.com/watch?v=l614N5W60ls&t=80s)** So it's not their fault, uh, it's required by cloud AI. But it's not a concern at all for my session because my live demo runs entirely locally. So reason number two, privacy and security.

**[01:36](https://www.youtube.com/watch?v=l614N5W60ls&t=96s)** Many companies work with very sensitive data, uh, such as legal document and patient information. They need to process that da- data, uh, entirely locally without anything ever leaving device.

**[01:53](https://www.youtube.com/watch?v=l614N5W60ls&t=113s)** Right. And reason number three, cost efficiency. Um, think about, uh, game applications, uh, which is deployed to millions of devices. With hundreds of millions inference call every day, it's just not sustainable.

**[02:10](https://www.youtube.com/watch?v=l614N5W60ls&t=130s)** And reason number three, real-time latency. So many AI applications needs to respond in real time, and it's not just, uh, not possible if we wait on cloud. So that's why we need a local AI.

**[02:27](https://www.youtube.com/watch?v=l614N5W60ls&t=147s)** Then the next question, whether local AI is ready now.

**[02:33](https://www.youtube.com/watch?v=l614N5W60ls&t=153s)** So thanks, uh, thanks to the decades of progress in computing, hardware has become more and more powerful. So many client devices are equipped with modern GPUs, NPUs, capable of running advanced AI models.

**[02:49](https://www.youtube.com/watch?v=l614N5W60ls&t=169s)** Meanwhile, model companies are keeping publishing more and more models, which are leaner, faster, more optimized for local inference, such as, uh, Phi-4 Mini and, uh, DeepSeek, uh, small variants.

**[03:07](https://www.youtube.com/watch?v=l614N5W60ls&t=187s)** And we are also seeing more and more advanced, um, uh, state-of-art optimization techniques introduced at runtime level. So this convergence now makes the local AI a reality.

**[03:22](https://www.youtube.com/watch?v=l614N5W60ls&t=202s)** Then how do we build up the solution?

**[03:25](https://www.youtube.com/watch?v=l614N5W60ls&t=205s)** So Microsoft already, uh, has many, uh, great assets. Uh, Azure AI Foundry, uh, introduced, um, last year at, uh, Microsoft Ignite, uh, has been, uh, trusted by over seventy thousand organizations with over one, uh, thousand and nine hundred models.

**[03:44](https://www.youtube.com/watch?v=l614N5W60ls&t=224s)** And the ONNX Runtime, our cross-platform high-performance on-device inference engine, have now seen over ten million downloads per month. And our customers are pretty happy with the significant, uh, performance acceleration provided by ONNX Runtime compared to PyTorch.

**[04:05](https://www.youtube.com/watch?v=l614N5W60ls&t=245s)** And lastly, let's not forget Windows. The scale and the reach of Windows on client devices are massive. So when we think about, uh, democratizing AI, um, the millions of, um, you know, devices, uh, and the millions of customers using Windows devices really matter to us.

**[04:27](https://www.youtube.com/watch?v=l614N5W60ls&t=267s)** So we are not starting from scratch. We are bringing all those advanced assets into Foundry Local, an optimized end-to-end solution for seamless on-device AI.

**[04:42](https://www.youtube.com/watch?v=l614N5W60ls&t=282s)** So at the bottom, as you can see, it uses ONNX Runtime to accelerate performance across various kinds of hardware. On the top, uh, we are introducing a new Foundry Local management service, which host and manage model on your, on devi- on client device.

**[05:03](https://www.youtube.com/watch?v=l614N5W60ls&t=303s)** It also connects to Azure AI Foundry to download open source models on demand.

**[05:11](https://www.youtube.com/watch?v=l614N5W60ls&t=311s)** And for user experience, we provide Foundry Local CLI, which allows you easily explore models on device, and we also provide SDK so that developers can easily, uh, integrate Foundry Local into your own applications, um, from cloud to local, from different hardware.

**[05:32](https://www.youtube.com/watch?v=l614N5W60ls&t=332s)** So Foundry Local was officially announced just one month ago at Microsoft Build conference. It's available on both Windows and macOS. On the Windows, it is integrated into the platform, which makes the experience even simpler for Windows AI developer.

**[05:55](https://www.youtube.com/watch?v=l614N5W60ls&t=355s)** As I just mentioned, uh, Foundry Local accelerates performance across different kinds of silicon. We have been, uh, closely working with hardware vendors, including NVIDIA, Intel, AMD, Qualcomm, to integrate their hardware accelerators into Foundry Local, ensuring the best-in-class performance that you can get on their hardware.

**[06:22](https://www.youtube.com/watch?v=l614N5W60ls&t=382s)** So before our official announcement, uh, over 100 customers joined our private pre-preview. They have shared valuable feedback on how easy Foundry Local is to use and how good the performance it is.

**[06:38](https://www.youtube.com/watch?v=l614N5W60ls&t=398s)** So let's hear some of their feedback. [upbeat music]

**[06:46](https://www.youtube.com/watch?v=l614N5W60ls&t=406s)** Hey there. Tsavo here, CEO and co-founder at Pieces, where we've been on an ambitious journey to give developers artificial long-term memory across the OS. Now, offline-first AI is core to this vision, and in late 2022, we began to explore small language models running at the edge on all major platforms.

**[07:05](https://www.youtube.com/watch?v=l614N5W60ls&t=425s)** But between rolling our own llama.cpp and then to Ollama, frustrations around versioning, performance, and end-user experience still remained. That was until our recent partnership with Microsoft on their new Foundry Local platform, an end-to-end AI inference solution that offers ease of use and high performance across different hardware.

**[07:26](https://www.youtube.com/watch?v=l614N5W60ls&t=446s)** In no time, our team went from documentation access to a production-ready build with noticeable improvements in memory management, time to first token, and tokens per second. If you're looking to deploy on-device models, you can't go wrong with Foundry Local. [upbeat music]

**[07:42](https://www.youtube.com/watch?v=l614N5W60ls&t=462s)** We have been working on AI projects for our customers for several years now. Some clients want to use the latest AI technologies but are restricted from using external services when the information they want to process contains sensitive data.

**[07:56](https://www.youtube.com/watch?v=l614N5W60ls&t=476s)** Foundry Local is a perfect solution for these scenarios, as it allows us to easily run gen AI models locally. Here, we can see a solution that combines Foundry Local with a speech-to-text service- Hello, my name is Maria Rodriguez.

**[08:09](https://www.youtube.com/watch?v=l614N5W60ls&t=489s)** My savings account number is [REDACTED:account_number]- [upbeat music]

**[08:14](https://www.youtube.com/watch?v=l614N5W60ls&t=494s)** ... which also runs locally. One aspect we were really impressed by was the simplicity of the installation and the ease of using the models. With Foundry Local, we can now create hybrid solutions where part of the solution can be run locally. [upbeat music]

**[08:28](https://www.youtube.com/watch?v=l614N5W60ls&t=508s)** It's been our privilege to work with these customers to improve Foundry Local together. All right, I've talked enough. Who wants to see live demos? [laughs]

**[08:41](https://www.youtube.com/watch?v=l614N5W60ls&t=521s)** Okay, uh, let's do that. Um, [upbeat music] so first of all, we can, uh, let's see our CLI experience. So our Windows platform, you can, uh, install Foundry Local package using winget, and on macOS, uh, you can use Homebrew commands.

**[09:01](https://www.youtube.com/watch?v=l614N5W60ls&t=541s)** Um, so I have already installed Foundry Local, so...

**[09:12](https://www.youtube.com/watch?v=l614N5W60ls&t=552s)** So first, uh, we want to see what models supported by Foundry Local. So we can type foundry

**[09:23](https://www.youtube.com/watch?v=l614N5W60ls&t=563s)** model list. So as you can see, it supports many popular, uh, generative AI models, and for each model, you can get, uh, you can get different variants optimized for different hardware.

**[09:39](https://www.youtube.com/watch?v=l614N5W60ls&t=579s)** So, uh, you can see we have, uh, optimization version for CPU, for CUDA, for integrated GPU. Uh, we also provide NPU variants because, um, my device doesn't, um, contain Qualcomm NPU, so that variant doesn't show up.

**[09:56](https://www.youtube.com/watch?v=l614N5W60ls&t=596s)** Okay, so we want to run some models, right? And, um, if you haven't downloaded model, uh, for, before, the Foundry Local will download the model from the cloud and then run the model.

**[10:08](https://www.youtube.com/watch?v=l614N5W60ls&t=608s)** Um, it requires internet. But, uh, I have already pre-installed, uh, pre-downloaded model, so we don't need that. Uh, so we're gonna see what model I have already downloaded using foundry cache list.

**[10:24](https://www.youtube.com/watch?v=l614N5W60ls&t=624s)** So as you can see, I have downloaded, uh, four models here. So I want to, like, during our experiments, I want, uh, we w- might want to explore different models to see, um, the quality, to see the performance, then decide which model we want to use to build up our application, right?

**[10:41](https://www.youtube.com/watch?v=l614N5W60ls&t=641s)** So firstly, um, I want to try our foundry

**[10:47](https://www.youtube.com/watch?v=l614N5W60ls&t=647s)** model run Qwen two point five one, one point five billion model.

**[11:04](https://www.youtube.com/watch?v=l614N5W60ls&t=664s)** Since I have already downloaded this model, so the model loading is pretty quick. Uh, should be, uh, pretty quick. [laughs] Okay, uh, the model is set up. You can talk to the model directly.

**[11:15](https://www.youtube.com/watch?v=l614N5W60ls&t=675s)** So let's, uh, ask a simple question. What's ONNX Runtime?

**[11:22](https://www.youtube.com/watch?v=l614N5W60ls&t=682s)** Oh, it's pretty quick, right? Um, so I think, uh, we may want to see the, mm, latency number. So let's, uh, exit here and rerun it with, sorry,

**[11:37](https://www.youtube.com/watch?v=l614N5W60ls&t=697s)** verbose mode. And same question. Okay. So here we get around the ninety tokens per second. Um, we also want to try a different model, so let's do that.

**[11:53](https://www.youtube.com/watch?v=l614N5W60ls&t=713s)** Um, we want to try foundry model run,

**[12:03](https://www.youtube.com/watch?v=l614N5W60ls&t=723s)** uh, this Phi-4 Mini. Also with verbose mode.

**[12:19](https://www.youtube.com/watch?v=l614N5W60ls&t=739s)** So it's loading the model. Okay, model is set up. Same question what's ONNX Runtime. So Phi-4 Mini is, um, more advanced than, like, Qwen model.

**[12:39](https://www.youtube.com/watch?v=l614N5W60ls&t=759s)** The model size is, um, bigger than, uh, the Qwen model. So, uh, I would say in terms of the performance, it, uh, is a bit smaller than Qwen model.

**[12:49](https://www.youtube.com/watch?v=l614N5W60ls&t=769s)** But, uh, in terms of the quality, as you can see, uh, Phi-4 Mini, uh, can provide more detailed information. Uh, all right. So, uh, personally, uh, I vote, um, Phi-4 Mini, so I want to use this model to build up an application.

**[13:06](https://www.youtube.com/watch?v=l614N5W60ls&t=786s)** So what application do we want to build? Uh, I guess many of you have such experience. Your team move to a new organization either to ramp up the existing project very quickly, and there are many long, detailed document, uh, documents, uh, you need to read.

**[13:25](https://www.youtube.com/watch?v=l614N5W60ls&t=805s)** And it's very time-consuming to read every words, right? So you may want some high-level summarized version of, um, all of this project so you can quickly ramp up. And...

**[13:36](https://www.youtube.com/watch?v=l614N5W60ls&t=816s)** But this project is an internal project. You cannot upload all those documents to cloud. And meanwhile you have, you know, some of your team members are using Windows, some of your team members are using Mac.

**[13:49](https://www.youtube.com/watch?v=l614N5W60ls&t=829s)** So you want to build a application cross-platform powered by local AI. So let's do that.

**[13:58](https://www.youtube.com/watch?v=l614N5W60ls&t=838s)** So I have this application setting up. Um, so what it does, um, so we can run it first.

**[14:14](https://www.youtube.com/watch?v=l614N5W60ls&t=854s)** Oh, um, and let's click the existing conversation.

**[14:28](https://www.youtube.com/watch?v=l614N5W60ls&t=868s)** All right, um, so the app is setting up. Basically, it is used to summarize content. Uh, you can give it, uh, your URL, or you give the local file, so it can do summarization.

**[14:40](https://www.youtube.com/watch?v=l614N5W60ls&t=880s)** And it also has a setting tab. You can choose the model you want to run. Uh, as mentioned before, I prefer Phi-4 Mini, so because I want to get some, uh, more detailed information.

**[14:54](https://www.youtube.com/watch?v=l614N5W60ls&t=894s)** So, uh, we can put, uh, this model ID

**[15:00](https://www.youtube.com/watch?v=l614N5W60ls&t=900s)** here. Then, uh, we'll pass it with our project document, and let it to give me some high-level information.

**[15:21](https://www.youtube.com/watch?v=l614N5W60ls&t=921s)** So I will hit summarization. So as you can see, the summar-uh, summarized version is coming out and, uh, it says, "Foundry Local is useful to build up cross-platform AI applications that run directly on device."

**[15:35](https://www.youtube.com/watch?v=l614N5W60ls&t=935s)** That's pretty cool. And, uh, then let's take a look at the code quickly. So as you can see, uh, we, in terms of SDK, we, um, provide a Python SDK and a JavaScript, uh, JavaScript, uh, SDK.

**[15:52](https://www.youtube.com/watch?v=l614N5W60ls&t=952s)** So here we use a JavaScript one. So we, uh, create the Foundry Local manager and, uh, we...

**[16:02](https://www.youtube.com/watch?v=l614N5W60ls&t=962s)** And we initial this manager. Oh, um, just a second. What I say?

**[16:17](https://www.youtube.com/watch?v=l614N5W60ls&t=977s)** Yeah. So initial the manager with the model name. Um, so as you can see, I passed Phi-4 Mini here. And then, um, it use, uh, Foundry Local endpoint to create a client, and then you just wait, uh, for the chat to, uh, be complete, uh, to be completed, and output the result.

**[16:36](https://www.youtube.com/watch?v=l614N5W60ls&t=996s)** So, um, this is the application, uh, running on Windows. Uh, I, some of, um, one team member is using Mac, so I want, um, he to use on my app as well.

**[16:49](https://www.youtube.com/watch?v=l614N5W60ls&t=1009s)** So I package the whole project and share to him, and let's see what his experience is.

**[16:59](https://www.youtube.com/watch?v=l614N5W60ls&t=1019s)** He take the project and record a demo for me. So as you can see, the exactly, uh, same code and, uh, he just, uh, use the same command in npm run start to start this, um, application.

**[17:15](https://www.youtube.com/watch?v=l614N5W60ls&t=1035s)** And exactly UI, exactly application and, oh, he choose Qwen model. Um, maybe he like this model more. And he also use the same document, uh, documents I used, uh, in my previous demo, and hit Summarize button.

**[17:35](https://www.youtube.com/watch?v=l614N5W60ls&t=1055s)** So, uh, as we, uh, see in the previous demo, uh, Qwen model is kind of, uh, provide more brief information, um, than, uh, Phi-4 Mini model. So as you can see here, it also shows the summarization is more, like, shorter than what, uh, Phi-4 Mini provides.

**[17:55](https://www.youtube.com/watch?v=l614N5W60ls&t=1075s)** Okay. So we build up cross-platform applications. Um, is that all my demo? Of course not. We forgot one important thing, agent, right? So everybody talks about agent, so we-- So do I.

**[18:11](https://www.youtube.com/watch?v=l614N5W60ls&t=1091s)** So Foundry Local enables you to easily create and bu- and run a local agent using local model and MCP servers. Um, this feature is still in private preview, but I want to give you a slip, um, gi- give you a quick, uh, look so you know, uh, how it works.

**[18:33](https://www.youtube.com/watch?v=l614N5W60ls&t=1113s)** So let's back to our, uh, CMD. So, uh, we can u-

**[18:41](https://www.youtube.com/watch?v=l614N5W60ls&t=1121s)** uh, use foundry agent list to show all the available agents, uh, in a Foundry Local. As you can see, we have built up, uh, three sample agents here. So in terms of the concept, an agent in a Foundry Local, um, consists of one model and one or more MCP servers based on your

**[19:05](https://www.youtube.com/watch?v=l614N5W60ls&t=1145s)** need. So you can use, um, one model from the list and pick up, uh, whatever MCP server you like to create your own agent. But here, um, we want to run the existing one.

**[19:17](https://www.youtube.com/watch?v=l614N5W60ls&t=1157s)** So I'm interested in this OCR agent, so, uh, let's see, uh, foundry agent info, uh, to know what it can do.

**[19:35](https://www.youtube.com/watch?v=l614N5W60ls&t=1175s)** Okay, so it can extract the text from images in your local device and this agent, um, contains one, uh, model, which is the Phi-4 Mini Meta V1 and the two MCP servers.

**[19:49](https://www.youtube.com/watch?v=l614N5W60ls&t=1189s)** One is file system MCP server, one OCR Mini MCP server. So let's run this, uh, agent, foundry agent run.

**[20:03](https://www.youtube.com/watch?v=l614N5W60ls&t=1203s)** So this command will, uh, check the dependencies of this agent first. If, um, the dependency hasn't been installed before, it will, uh, installed with your permission. So I have already installed all those, uh, dependencies, so, uh, it just run.

**[20:20](https://www.youtube.com/watch?v=l614N5W60ls&t=1220s)** Okay. The agent is setting up. Uh, it ask for permission to use this MCP server, so let's say yes.

**[20:29](https://www.youtube.com/watch?v=l614N5W60ls&t=1229s)** And he ask a directory you want it to access. Uh, I give it, um, the demo photo. And he also ask a permission for the OCR MCP server.

**[20:45](https://www.youtube.com/watch?v=l614N5W60ls&t=1245s)** I will say yes. So all right, so it-- from here you can get all the tools supported by this agent. So literally the tools, um, provided in the MCP servers.

**[21:00](https://www.youtube.com/watch?v=l614N5W60ls&t=1260s)** So you can get some tools related to file system, tools related to OCR. So, uh, what we want it to do, so here

**[21:11](https://www.youtube.com/watch?v=l614N5W60ls&t=1271s)** is the user requirement. I want it to find my receipt, um, process it, and get the total amount from it. So let's see, uh, whether it can complete this task or not.

**[21:26](https://www.youtube.com/watch?v=l614N5W60ls&t=1286s)** So it starts to thinking because it needs to figure out which tool to use. Okay, uh, the first tool to use is search file, because it nee- he, it needs to find the receipt and then, uh, he figure out to use the, um,

**[21:42](https://www.youtube.com/watch?v=l614N5W60ls&t=1302s)** after search, it'll use the OCR one to, uh, extract the text and then get the output, get the total amount. Okay, that's cool. So that's all my demo. Um, so finally, I know it's a little bit over time, but I just quickly wrap up.

**[22:00](https://www.youtube.com/watch?v=l614N5W60ls&t=1320s)** So Foundry Local enables you to build up, um, applications powered by local AI. And, uh, one best practice, um, so local model generally are not, uh, ca- uh, not that capable, uh, as cloud model.

**[22:18](https://www.youtube.com/watch?v=l614N5W60ls&t=1338s)** So, um, you cannot expect it to do the fancy work that cloud model or cloud agent can do, but it has unlock a lot of potential. So I leave that to you guys to explore.

**[22:32](https://www.youtube.com/watch?v=l614N5W60ls&t=1352s)** Uh, if you want to get more information, uh, here is the link, and you want to, uh, try out our agent, uh, feature, you can sign up our, you know, our private preview form.

**[22:44](https://www.youtube.com/watch?v=l614N5W60ls&t=1364s)** All right, uh, thanks, everyone. [outro music]
