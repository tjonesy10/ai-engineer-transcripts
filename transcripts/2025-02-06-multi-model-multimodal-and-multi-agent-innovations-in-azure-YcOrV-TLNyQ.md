---
title: "Multi model multimodal and multi agent innovations in Azure AI: Cedric Vidal"
video_id: "YcOrV-TLNyQ"
url: "https://www.youtube.com/watch?v=YcOrV-TLNyQ"
upload_date: "2025-02-06"
date_precision: "exact"
duration: "28:56"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3755
---

# Multi model multimodal and multi agent innovations in Azure AI: Cedric Vidal

[Watch on YouTube](https://www.youtube.com/watch?v=YcOrV-TLNyQ) · uploaded 2025-02-06 · 28:56 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/YcOrV-TLNyQ-multi-model-multimodal-multi-agent-innovations))

## Transcript

**[00:00](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=0s)** [on hold music] Uh, so, um, I'm Cédric Vidal.

**[00:16](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=16s)** I'm an, uh, principal AI advocate at Microsoft. Uh, and today, uh, I'm going to, uh... We're going to do quite cool stuff. Uh, we're going to do-- to talk about multi many things.

**[00:29](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=29s)** Uh, multi, uh, models, multimodality, multilingual, multi-agents. Uh, all of this with, uh, Azure AI. Um, so yeah. And also one particularity is, uh, apart from a few slides at the beginning, it's only demos.

**[00:45](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=45s)** Uh, and to be honest, bear with me in case, uh, one of them or all of them don't work. [laughs] Uh, but, uh, it's gonna be fun. We'll see how it goes.

**[00:55](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=55s)** Um, so as you know, you know, Azure AI is, uh, the best AI platform, uh, out there. Uh, we have, um, a lot of, uh, AI, uh, services. Uh, we can do, uh, machine learning.

**[01:09](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=69s)** Uh, and we also, uh, do all of that responsibly with the whole responsible AI framework. And we encapsulate all of this, um, in the Azure AI Studio, and I'm going to do, uh, a lot of demos, uh, of i-- Azure AI Studio today.

**[01:28](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=88s)** And, um, since now almost a year, a bit more than a year, um, we've been, uh, partnering with OpenAI, of course. Uh, and we have all of the OpenAI models available on Azure on the Azure platform.

**[01:41](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=101s)** But, uh, we're gonna see that, uh, in addition to all the Mo-- OpenAI models that we have and all the modalities that we can get using those, we also have many more models available o-on the platform for, um, uh, text of course, uh, vision, uh, and speech.

**[02:01](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=121s)** Um, and many organizations trust us today, uh, to, uh, use, uh, AI and build their products. Um,

**[02:11](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=131s)** so without, um, further ado. So, uh, I'm going to jump in the demos very quickly. But before I do, so we've had many things announced at Build a couple of months ago.

**[02:24](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=144s)** Uh, we've had, uh, the GA version of Azure AI Studio. We've had, uh, the latest, uh, model from OpenAI, GPT-4, uh, Omni, uh, which supports, uh, text, vision, uh, and soon speech.

**[02:37](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=157s)** Uh, we've had the new small la-language models, um, from Microsoft, from MS Research called Phi-3. Um, now we have also announced GPT-4 Turbo with Vision, uh, DALL·E 3, and Whisper.

**[02:51](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=171s)** Um, we've announced the Assistants, uh, API that allows to, uh, build, uh, agents, and I'm going to demo it. Uh, we've announced the fine-tuning for GPT-4, the new, uh, inference batch API.

**[03:06](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=186s)** Um, and um, also another very cool thing I'm going to demo today, and you had a glimpse of it. Uh, I mean, I guess the surprise is kind of, um, uh, out, uh, but the video, video translation service that I'm going to demo.

**[03:21](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=201s)** Um, and Azure AI Studio. Oh, yeah. So let's go straight to the demos now. Um, so apart from those slides, now it's only demos.

**[03:32](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=212s)** So the fun begins. Um, okay. The first demo. So we've had, um, Azure. I mean, uh, uh, like a year ago when, uh, everything started, uh, you didn't have much, uh, many choices.

**[03:48](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=228s)** It was basically, uh, GPT or, or GPT. The, the only modality available was text. Um, but now things have changed dramatically. Now, we support also, uh, multimodal vision, mixing text and vision, and this opens a completely new era of use cases.

**[04:07](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=247s)** For example, here and, um, let me zoom. So I'm going to demo, uh, GPT-4, um, o. And actually I selected Vision here, but what I wanted to select was GPT-4o.

**[04:20](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=260s)** Um, and I'm going to demonstrate a use case where... So it is kind of small right now, but, uh, this is, um, a menu from a restaurant. Um, and I'm going to ask what's vegan on the menu today.

**[04:38](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=278s)** So here we can see the menu a bit better.

**[04:42](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=282s)** So as you can see, we have, uh, winter chicory salad, uh, duck, sea bass, et cetera. Um, and what's very interesting here is that, uh, the menu that you just saw was, um, the, the font is funny, but it's printed.

**[04:58](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=298s)** Uh, so it's a font from a computer. Uh, and GPT-4o does a very good job at reading what's on the menu. Um, and let me zoom here so that we can see what's...

**[05:11](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=311s)** So I asked whether there were vegan options today on the menu. And what's interesting is that it looks, it mixes vision, so it extracted all the text from the image.

**[05:23](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=323s)** But not, not only that, but it reasons on it. So it analyzed all the items on the menu today and for each one of them, uh, looked at which ones were, uh, vegan.

**[05:33](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=333s)** And as you can see here, uh, the cauliflower soup and winter, um, uh, chicory salad. Uh, let me zoom. Ah.

**[05:44](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=344s)** Up. Okay. So, okay. Both mention, uh, vege-vegetarian and vegan versions. Um, so that's a very good example of how to mix, uh, text and reasoning.

**[06:00](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=360s)** Something that was not possible before with just OCRs, which becomes available with the new generation of multimodal, um, models.

**[06:10](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=370s)** Another example, slightly harder because this one has

**[06:20](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=380s)** handwritten text. So this menu has not been printed. It has been written by hand on a chalkboard.

**[06:33](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=393s)** So as you can see... Oh, and it's in French. Um, so not only does it recognize handwritten, um, uh, sentences written on a chalkboard in a picture, but it also translates it and reasons on it.

**[06:54](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=414s)** So that's three things that the model is doing all at once, thanks to, uh, multimodality. Uh, this is very important to understand how it differs from what we were doing before, because before we were using image to text to extract the text and then reason on it.

**[07:12](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=432s)** Now, the model understands natively both pixels and text, and in its internal, um, representation has the same vectors for the same concepts, visual concept and textual concepts.

**[07:30](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=450s)** That's a very important, um, thing to understand. And as you can see here,

**[07:41](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=461s)** it displays, um, the answer. Uh, I mean, the, the... I, I ask what's on the menu today. So it's displaying the, um, entries of the menu in French with the English, uh, translation because I asked the question in English.

**[07:57](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=477s)** Uh, and I could also... Oh, yeah, I asked-- Okay, that's funny. Um, because I asked what's good on the menu today. And so

**[08:07](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=487s)** the choice of what's good would depend on your personal taste preferences. [laughs]

**[08:12](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=492s)** Uh, and, uh, the menu offers a variety of traditional French dishes that could cater anyway, um, today. So yeah. So let's move on now to the next, uh, demo.

**[08:24](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=504s)** So we looked at, uh, you know, something that you might wanna do on the-- at the restaurant, uh, when you are in a foreign country and you don't understand what's in the menu, and you want to u- to get a better understanding, uh, if you have a, a special diet.

**[08:37](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=517s)** So that's very, uh, convenient. But that technology can also be used for more serious, um, challenges, uh, or use cases. So in this case,

**[08:50](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=530s)** we're going to look... And that's actually, uh, an actual use case, um, fr- from a discussion I had a couple of weeks ago with a customer working in the energy industry.

**[09:01](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=541s)** Um, and so here we have, um, a picture of electric poles, uh, that fell on the ground. And I can ask a very open question. What's going on here?

**[09:20](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=560s)** By the way, you can see how fast the model replies, which is quite something.

**[09:27](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=567s)** So not only is GPT-4o, um, understanding both images and text, but it's also much faster, uh, at, uh, answering. So as you can see here, the image shows several power lines and utility poles that have fallen or are leaning, indicating damage to the infrastructure.

**[09:45](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=585s)** I'm not gonna read everything, but what matters here is if I was, uh, working in the energy transport industry, uh, I might want to observe, um, continuously all the infrastructure of all the networks, like for a whole country, um, uh, at the edge to make sure that the network is operational.

**[10:07](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=607s)** So I might want to automate looking at all the video cameras, uh, of, uh, filming the, um, the, the infrastructure. So I could ask, "Is the electricity working here?"

**[10:28](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=628s)** It is highly unlikely that the electricity is working in the area shown in the image. Of course, here I ask the question in natural language, and the answer is presented to me in natural language too.

**[10:40](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=640s)** But I could also ask for the output to be generated in JSON in a format that could be interpreted by code so that I can automate, um, like dashboards and monitoring of, uh, re- infrastructure in real time.

**[10:58](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=658s)** Um, another use case is for the insurance industry. So here we have a house that we can ask what happened.

**[11:13](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=673s)** The image shows a house that has collapsed and is severely ti- tilted. Uh, uh, natural disasters such as hurricanes, earthquakes, or landslide. Um, so yeah, that's also a very interesting use case for the insurance industry.

**[11:36](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=696s)** Next. So, uh, so next time-- The next one is not gonna be a surprise because there was a spoiler. But, um, so we talked about, um,

**[11:46](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=706s)** multimodal models, but now we're gonna talk about another modality, uh, speech. Uh, the, um, Azure AI, uh, team, uh, product team has released, uh, an amazing new feature which allows you to translate, uh, videos.

**[12:04](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=724s)** So here I'm gonna play that video. So disclaimer, that's me on the video. [laughs]

**[12:11](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=731s)** Um, this is our new video translation service. With this, I can translate videos into other languages in my own voice. Jetzt kann ich Deutsch sprechen, wie ich es immer wollte.

**[12:24](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=744s)** Me hubiera gustado saber hablar español, pero ahora puedo hablarlo sin haber aprendido el idioma. Posso anche sussurrare in italiano. そして日本語で大きな声で話してください。 This will make the world more inclusive.

**[12:39](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=759s)** So what's really impressive about, um, that video is not only the fact that now I can speak German. [laughs] But [laughs], um, it took into consideration, uh, the intonation of what I was saying.

**[12:54](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=774s)** So when I was whispering, it was whispering, too. When I was yelling, it was yelling, too. Um, so it, it takes into account, um, the, the language and, and the tone.

**[13:07](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=787s)** A disclaimer, I stitched the different videos together myself using post-processing. But apart from that, I didn't do anything. Like, the, the, the service did that all by itself.

**[13:19](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=799s)** Um, now... Yes? Um, so as I understand, these are, uh, these are, uh, native models. Uh, do these success embeddings models as well? Uh. What is success embeddings? Okay, I'm gonna talk about embeddings models in a minute.

**[13:31](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=811s)** Okay. [laughs] Um, so, tak, tak, tak, where was I? Uh, model catalog. And thank you. That's a good segue, actually, because... So like I was saying, like, a, a, a year ago when GPT-4, ChatGPT was released, uh, basically you had almost no choice.

**[13:51](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=831s)** Now, the amount of models available on the Azure AI model catalog is extraordinary. Um, so here, uh, I'm gonna remove, uh, that, uh, filter here so that we display all of them.

**[14:07](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=847s)** So as you can see here, we have 1,600 models available in the model catalog right now. And what I like, there is one specific feature that I really like, is deployment options.

**[14:23](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=863s)** Here you can select serverless API. So you have two ways to de- to deploy, uh, models on Azure AI at the moment. You can deploy them serverless or you can, uh, deploy them, uh, using your infrastructure.

**[14:39](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=879s)** Uh, bring your own infrastructure means basically that you, uh, rent for GPUs, that you pay for GPUs whether you use the endpoint or not. Uh, serverless means that you pay for the token and that the infrastructure is, uh, managed for you by the vendor.

**[14:57](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=897s)** Um, and paying by the token is nothing new. You've been doing that with OpenAI GPT, uh, ever since it was released. But now you can do it for many vendors on the marketplace.

**[15:08](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=908s)** And as you can see here, those are all the vendors and all the models that are available on the catalog right now serverless. So you pay by the token and you have n- nothing to, um, manage yourself.

**[15:20](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=920s)** Uh, not to mention the fact that, um, getting GPUs right now is not the easiest. Uh, so being able to use those models serverless is... makes it much easier.

**[15:31](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=931s)** Um, and because we have so many models now, it- it's kind of hard to know which one to use. So now we also have the model benchmarks where we compare, not all, but we compare many of the models that are available in the catalog.

**[15:46](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=946s)** And you can look at the accuracy as, as, as well as a bunch of other metrics to figure out which model you wanna use for your use case.

**[15:58](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=958s)** One... Okay, let's hope that the Wi-Fi is not dead. Okay. Uh, one of those models, uh, w- that I want to focus on today, because we talked about GPT-4o, which is a very big model, uh, able to do text and, uh, visual analysis.

**[16:18](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=978s)** But, and Microsoft Research also came up with our own text and visual multimod- uh, modal model called Phi-3 Vision 128k. Um, this model is very, very interesting.

**[16:34](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=994s)** It's a family of model. We have a vision version. We have, uh, many sizes. That one specifically is very interesting because, um, I'm going to upload one of the use case.

**[16:47](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1007s)** For example, randomly, the same use case as the one I, uh, talked about before with GPT-4o. Um, so is electricity, uh, electricity working here?

**[17:05](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1025s)** And so what's really interesting here, um, is that the model, um, being, despite being much smaller and the explanation is a bit simpler.

**[17:22](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1042s)** But still, Phi-3 Vision is able to analyze the image and give a very good answer about the fact that the electricity most likely is not working here because of an outage, uh, or disruption.

**[17:35](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1055s)** So now you have the, uh, possibility in addition to GPT-4o to use Phi-3 Vision for that.

**[17:47](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1067s)** And not only can you use Phi-3 Vision as a service on Azure AI, we also have in the Phi-3 family a very, very small model, uh, of 3.8, uh, billion parameters, which, uh, weighs under, uh, roughly two gigabytes.

**[18:06](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1086s)** Uh, and here, if I refresh, um, the, uh, window here, and Dan, I hope I didn't make a mistake. No, it's okay. And so model size two gigabytes. And here, Phi-3 3.8 gigabytes quantized with four bits is run- is downloading in the browser and running locally on the edge using WebGPU,

**[18:31](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1111s)** which is a new HTML5, uh, specification allowing application and browser to get access to the GPU. And so here I can ask, um,

**[18:41](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1121s)** "What do you know about the Rivian R2?" And you, you know, you're... This is gonna be a segue to one of the next subjects I'm gonna be talking about after.

**[19:01](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1141s)** And so as you can see, you get an answer generated in the browser at... I mean, look at how fast it is for a model running locally. Um, so okay, uh, I have a Mac which has an Apple silicon and, uh, some kind of GPU support, but it's by no mean a horse- a horsepower, uh, machine.

**[19:24](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1164s)** Uh, it's a MacBook Pro M2, I believe. Uh, and as you can see, it's running very, very well in the browser. That means that I can disconnect the Wi-Fi.

**[19:34](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1174s)** So I'm not gonna do it now, but you could disconnect the Wi-Fi and, and it would still run locally. It's, um, which is also very interesting for, um, um,

**[19:46](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1186s)** you know, uh, to process, uh, sensitive data.

**[19:50](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1190s)** Next thing, chat. So here, w- if I ask the question, uh, "What are the, uh, different

**[20:02](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1202s)** Rivian models?" So I'm asking GPT-4 Turbo, um, which was last updated in April 2023. It knows about the Rivian R1T, the R1S.

**[20:21](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1221s)** Also, uh, Amazon's, um, Rivian truck, and that's all. Now

**[20:29](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1229s)** I can select an index to do RAG, Retrieval Augmented Generation, where I can ground the, my model into my own documents. And I'm not gonna show that now, but what I did, uh, befo- to prepare the demo, I just took a bunch of Wikipedia pages of Rivian models that I uploaded to the index,

**[20:54](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1254s)** um, and now I am querying. So if I ask again the same question, "What are the different

**[21:04](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1264s)** Rivian models?" Huh, is it bugging? [laughs]

**[21:20](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1280s)** That's the problem with live demos. Uh, let me clear. I'm gonna copy that.

**[21:28](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1288s)** I'm gonna copy, clear, and rerun. Okay. Uh, I'm gonna refresh.

**[21:46](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1306s)** Okay. I have the index still selected. Now I should be able to... Huh.

**[21:53](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1313s)** Um, is it the model? Let's try with Phi-3 Turbo.

**[22:02](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1322s)** Yeah. So now, um, so apparently we have a, a bug with the other model, but, uh, with Phi-3 Turbo it works. And here you can see that we have the R1T, the R1S, the newly released R3, and we should have...

**[22:17](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1337s)** It doesn't mention the R2, but um, but it me- it does mention the R3. Um, so if I ask, "What about the R2?"

**[22:31](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1351s)** Yeah. So it does know about it. Um, so this is very interesting because it allows to use an LLM on up-to-date, uh, information. Now, let's move on to the next demo.

**[22:45](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1365s)** Um, so I'm gonna skip that one, but what I can show here is one thing which is very important is evaluation of models. Because when you build a LLM, uh, application, you want to be able to evaluate how good they are.

**[23:01](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1381s)** And when you make modifications to the system prompt or you change your models on your application, you wanna make sure that it continues to work as expected. So inside Azure AI Studio, you have a feature called Evaluation, which allows you to run, um, a bunch of metrics.

**[23:17](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1397s)** Here I show coherence, groundedness, and relevance. Groundedness is something that is very important for RAG applications because you wanna make sure that the answer is grounded into the documents.

**[23:28](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1408s)** So this system allows you to do that monitor- moderately, uh, easily. And as you can see here, so I used a very simple dataset that I prepared for the demo.

**[23:38](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1418s)** So I have only one entry in my, um, evaluation dataset. But still, it shows, um, that for that question, which is, "What are the different Rivian models?" The coherence was four.

**[23:50](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1430s)** It was w- well grounded because it's evaluated between one and five.

**[23:56](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1436s)** Um, next, something very cool that I absolutely want to show you before we run out of time. So here, um, this is one example of how to build an agent with code interpreter.

**[24:09](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1449s)** Last Sunday, and that's real data from last Sunday, I went kite surfing, uh, in the [REDACTED:location], in the [REDACTED:location]. And I did a pretty good in a session that I recording using my watch.

**[24:21](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1461s)** And I exported the GPX file from, uh, my session from my watch. And now I can ask question, which I up- up- uploaded the file to Code Interpreter. And now I can ask question about it.

**[24:35](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1475s)** So I can say, "Hey, how long was I on the water?"

**[24:46](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1486s)** And so here, the LLM is going to automatically generate Python code and execute it in a sandbox to analyze the file that I uploaded, which is a GPX XML file.

**[24:59](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1499s)** So it's not a CSV. Usually, when you see those demos, they use CSVs, right? But here, I'm using an XML file, which is more complicated. Um, and you're gonna see that it should work.

**[25:12](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1512s)** Yeah, 42 minutes. That's roughly how much time I was on the water. And now I can ask,

**[25:20](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1520s)** "How many turns, how many tacks did I do?"

**[25:27](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1527s)** So a tack in, uh, sailing is basically a turn. Um, and here, this is a much harder question because asking how many tacks I did requires not only analyzing the GPS coordinates, but also analyzing the d- the angular differentiation, difference between each point and applying a threshold to decide which of the points on the

**[25:52](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1552s)** path are actually turns. And as you can see here, it replies with 217. And now we can ask,

**[26:01](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1561s)** "Can you draw my session on a map?"

**[26:12](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1572s)** Because I wanna see visually what it looks like, right? It's more fun. Um, so while it generate... What's very interesting here is that I have no expertise in GPX.

**[26:23](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1583s)** Like, I don't know the file format. I could, uh... Like, if I show you what it looks like, it's pretty, um, uh, you know, technical and, uh, it's very hard to parse.

**[26:33](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1593s)** So here, without any explanation of what the file format is, Code Interpreter figured that out by itself. And here,

**[26:48](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1608s)** here's the map that it drew. And I'm gonna skip. I could have asked, "Hey, can you please..." And I did that to prepare the demo. "Can you please add draw red crosses for each one of my turns?"

**[27:02](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1622s)** And here is the result. Can you imagine how powerful that is? Like, I didn't code a single line.

**[27:12](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1632s)** Um, and 57. Can I show last thing? [laughs]

**[27:22](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1642s)** Uh, well, re- real quick. Um, here's, uh, something pretty cool that I wanna show you too. Uh, this is GitHub Workspaces, and here I can go to that repository, and I can...

**[27:36](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1656s)** So it's a preview, pre-access, and I can ask, "Can you add a Java GUI

**[27:48](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1668s)** frontend?" So this is a demo. Uh, I don't know if you noticed, but that was Python code. And I ask, "Can you generate a Java GUI frontend?" And it's gonna automatically, using an LLM, figure out what is the state of the r- code repository, figure out the, uh, what it contains, what it does not.

**[28:10](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1690s)** So it's gonna, um, write specifications, and based on the specification, we can ask to generate a plan. And every step of the way, if it makes a mistake, we can ask it to make corrections.

**[28:24](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1704s)** This is preview. This is not yet available. Uh, but this is incredibly powerful. Uh, and that's upcoming. [claps hands]

**[28:34](https://www.youtube.com/watch?v=YcOrV-TLNyQ&t=1714s)** And I'm over. [laughs] [upbeat music]
