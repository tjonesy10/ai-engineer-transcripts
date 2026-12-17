---
title: "AI Engineering with the Google Gemini 2.5 Model Family - Philipp Schmid, Google DeepMind"
video_id: "zK9lYrLbjSg"
url: "https://www.youtube.com/watch?v=zK9lYrLbjSg"
upload_date: "2025-07-11"
date_precision: "exact"
duration: "1:44:51"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 16599
---

# AI Engineering with the Google Gemini 2.5 Model Family - Philipp Schmid, Google DeepMind

[Watch on YouTube](https://www.youtube.com/watch?v=zK9lYrLbjSg) · uploaded 2025-07-11 · 1:44:51 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/zK9lYrLbjSg-ai-engineering-google-gemini-2-5-model))

## Transcript

**[00:00](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=0s)** [upbeat music] Okay.

**[00:16](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=16s)** Hi, everyone. Welcome, welcome. Um, so welcome to our workshop, AI Engineering with the Google Gemini 2.5 family. So as it is a workshop, we are going to keep it super hands-on, so please ca-keep all computer open.

**[00:31](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=31s)** Uh, you don't need any Google account, um, like Google Cloud account. You can use your personal Gmail. It will be completely free for you to use. So that's the point.

**[00:39](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=39s)** Um, before we get started, can you maybe help me understand, how many of you has used Google Gemini before?

**[00:48](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=48s)** Oh, wow. That's, that's cool. That's a lot of hands, more than the last time I gave a talk like this. Um, so what, um, we are going to do, we have, like, three slides, so don't worry, not too much.

**[00:57](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=57s)** Uh, but we're going to focus on Gemini 2.5. So there's a Gemini 2.5 Pro model and a Gemini 2.5 Flash model. We're going to use the Flash model as it's available, uh, for free tier via API access.

**[01:09](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=69s)** So we are going to do coding. And both models are multimodal by default, meaning they can understand text, images, audio, videos, documents, and can generate text. We also have Gemini models which can generate images, which we are also going to use, and we have now Gemini models which can generate, uh, audio, so you can create speech from,

**[01:29](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=89s)** from text. Um, if you are curious where you can find those nice model cards with all of the feature, the model context, the output tokens, it's on the, the Gemini docs.

**[01:40](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=100s)** Um, as mentioned, we have two new, um, text-to-speech models since Google I/O last week, no, the week before. Um, those are really cool. You will try and see them later.

**[01:50](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=110s)** And now for the important details. So I created a Slack channel. If you are on the AI engineering Slack channel, you should be able to find it. Um, feel free to use it during the workshop.

**[01:58](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=118s)** You can ask questions. I try to regularly check, uh, to answer them, or even afterwards if you have questions, complete a workshop at home or next week, uh, I will take a look and make sure that you get all of the answers.

**[02:10](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=130s)** And then, uh, we have one QR code. Uh, it's AI Studio. You can also just enter in your browser ai.dev, uh, or ai.studio. It's which will brings you to AI Studio.

**[02:19](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=139s)** And the other link is, so there's a GitHub repository, uh, with the workshop we are going to do. The workshop, I can, like, now switch directly to it. So, um,

**[02:31](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=151s)** let's hope if the Wi-Fi give us some freedom. So the good part about a workshop is that we have Google Colabs. So there's not a lot of downloading, uh, happening, and it will all run in the Colab environment if you have a Google account.

**[02:45](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=165s)** And the other thing is what we need to do is in AI Studio to generate an API key. So the GitHub repository is now loaded. In the GitHub repository, we have a notebooks-

**[02:53](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=173s)** Can you use the slides please?

**[02:55](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=175s)** Uh, yeah, of course. Uh, sorry. So in the, uh, GitHub repository, we have a notebooks, uh, folder, which includes all of our four workshops, uh, plus a, a zero one, which is basically some minor instructions how to set up AI Studio, how to get an API key, and how to send your first request.

**[03:13](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=193s)** And then, uh, we have one, or the beginning section will be all about text generation, um, getting started, getting familiar a bit with the SDK. Uh, the second part will be all about multimodality.

**[03:23](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=203s)** How can Gemini understand images, video, audios? How can we generate images or audio? And then the third, um, section will be about function calling, structured outputs, the native tools.

**[03:33](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=213s)** How can I integrate Google Search into it? And then I guess, um, with all of the hype currently going on, we, we look at how you can integrate MCP servers together with Gemini using it as a model to call the different tools.

**[03:44](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=224s)** Um, also very nice, so there's a solutions, um, folder. The solutions folder includes the same notebooks, but with the solutions. So all of the notebooks include to-do text and also some code snippets, um, and some comments.

**[04:00](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=240s)** So there's a, a mix between working code snippets, code snippets which has some pointers, and straight up exercises with to-dos for, for you to do. Um, I will work with you through, like, the existing, uh, snippets, and then everyone can work on the exercises.

**[04:16](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=256s)** The idea is to, that we try to maybe use 30 minutes per different section. If you, for example, are already very familiar with how what I can do with text generation, and would la-rather, like, look at the multimodalities parts or at the function calling parts, feel free to, like, directly jump into the section.

**[04:33](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=273s)** And in general, we want to keep it very open, very dynamic. If you have questions related to the content, maybe unrelated, please keep them coming. Ask them in Slack.

**[04:43](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=283s)** Raise your hands. I'm not sure. Maybe we have some microphones here as well, so we can, like, give it to you to, uh, make it super interactive. So I guess let's get started.

**[04:52](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=292s)** So if you go to the notebooks, there's also a Colab, um, button you can click, which opens the notebook directly in Google Colab. And if you prefer, like, a local Jupyter environment, you can try to clone the repository.

**[05:02](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=302s)** I'm not sure if it works with Wi-Fi or not. Um, I guess Colab will be the easiest. And as mentioned before, the only requirement you basically have is a, a working Google account.

**[05:13](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=313s)** Can be your corporate one, can be your private one, can be one you create in the next five minutes. And the first step is, uh, what we need to do is basically go to AI Studio.

**[05:23](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=323s)** For the ones who-- you who are not familiar with AI Studio, AI Studio, um, is our developer platform to quickly test the models, to experiment with the models, uh, and also keep it very similar to the development code you will be use.

**[05:37](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=337s)** So if I try to run a request like, um, maybe let's ask something. What's the AI Engineering Summit? I can, on the right side, for example, enable a native tools connected with Google Search.

**[05:51](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=351s)** I have our Flash preview model. I can run the request, and we'll see how fast, yeah, the model is thinking. And the nice part here is, uh, I can also directly get the SDK code from Our request as soon as it's ready.

**[06:06](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=366s)** So if you are experimenting in AI Studio and you want to convert it into a Python script or want to play around with it, extend it, um, that's all possible.

**[06:15](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=375s)** So the AI Engineering Summit refers to in- several events focusing on artificial intelligence and engineering. That's great, and that also matches, like, the one from New York, which was done this February.

**[06:27](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=387s)** It's cool. So what you need to do to get your API key, at the top right is, uh, I can also make that bigger. Maybe it's easier. So we have, uh, Get API key at the top.

**[06:38](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=398s)** Um, you go to it. Um, sorry for ... It's German, uh, for being it's German. But on the top right corner, there should be A- a Create API key, a blue button.

**[06:47](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=407s)** And in there you should-- it should open, um, some, uh, I can click it. Should open some modal where you can either select your Google Cloud project. If there's none, you should be able to create one.

**[07:01](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=421s)** If ... Yep. Can you switch to light mode maybe? Uh, yeah. Yeah.

**[07:06](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=426s)** Of course. Um, appearance. Light. Okay. Good idea. Okay. Uh, once you select your Google Cloud project or create one, you should be able to create one.

**[07:27](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=447s)** And once it is created, um, you should have it available as a pop-up. If not, you can scroll down a bit. There are your API keys. Um, and then the second step would be to go into Colab and to go on the left side, uh, in the navigation.

**[07:42](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=462s)** So I can also ... Let me quickly change that to light mode as well.

**[07:46](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=466s)** Um, but anyways, left side there's a key, which is called [REDACTED:password]. And then you enter a name, which is Gemini API key, and then the value of your API key.

**[07:58](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=478s)** All of what I walked through is also part of the zero zero, um, setup and authentication notebook. So if it was too fast, you can, like, look up. There should be a screenshot of it where I clicked on where to add it.

**[08:09](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=489s)** If you are running locally, um, you need to expose the, um, API key as environment variable with the same name. Should be also part of our, um, notebook. So in the first cell, so basically what we try here is we check whether we are in Google Colab.

**[08:25](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=505s)** If we are in Colab ... Yep. Can we please go on to the next slide so we can follow along? Yeah. We ... No, don't worry. Like, we go through it one and then you have enough time to, like, five to 10 minutes to set it up yourself.

**[08:36](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=516s)** Okay? Quickly that we- Can we increase the font? Yep. Is there any PowerPoint presentation? No. No PowerPoint. Code only. Okay. Um, so we, we go through the API key setup in a minute.

**[08:49](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=529s)** You have plenty of time to do it yourself, and if you have questions, I'm very happy to come to your place and help you get it created. Just to complete the, the setup, so once you have created your API key, made it available to Colab or made it available in your environment, best is to open the first,

**[09:04](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=544s)** uh, notebook. It has a super small code snippet in it which uses your API key and generates, um, uh, uses Gemini 2.0 Flash to generate a first string. So our goal next five to 10 minutes is trying to get this working.

**[09:19](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=559s)** Okay? And again, going back, so we have those QR codes. One is for AI Studio. It's the left one. The other one is for the GitHub repository. You can also go to AI Studio, uh, ai.dev to enter AI Studio or go through Google Search.

**[09:37](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=577s)** And you can find the GitHub repository on my GitHub account. Um, it's like gemini.2.5.aiengineering.workshop. And, um, I will in the meantime change the appearance.

**[09:51](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=591s)** Can you go back to the previous slide? Yep, sorry. Sorry.

**[09:55](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=595s)** Where, um, where is the Google Colab link?

**[09:59](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=599s)** Um, so they are in the r- GitHub repository if you go to the Notebooks section. In each of the notebooks at the top there's a button which opens Colab directly with the notebook.

**[10:12](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=612s)** Okay. Thank you. Okay. Okay, quick check. Are we, are we ready?

**[10:19](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=619s)** Yeah. Any no's? No. I'm just looking for the- Okay, cool.

**[10:26](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=626s)** Sorry to interrupt. So the first section will be all about the, the defaults basically. LLM started with being text only. We generated text, so what would ... The first section basically covers, um, all of how can I generate text?

**[10:44](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=644s)** How can I, uh, take, uh, generate text and have, like, a streaming response? How can I count my tokens? It's, like, always important, right? To understand how many tokens did I use?

**[10:53](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=653s)** How much will it cost? And there are, like, a few exercises for you to try out different models, try out different prompts. It will also go a bit into detail on how the SDK works in terms of, like, which inputs you can provide.

**[11:07](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=667s)** So in the Google AI SDK we have, um, this, uh, concept of a client, and client has the, the models abstraction. The models abstraction has the method, uh, generate_content or, uh, generate_content_stream.

**[11:20](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=680s)** And I can also make it maybe a bit bigger. And, uh, each of the ... Or it has parameter for the model and the model ID is basically the Gemini model we want to use, which is defined at the top.

**[11:31](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=691s)** Uh, so all of those cells use the, the same concept. So all of the workshop section have the same. Um, if you think, okay, 2.5 Flash is not the right model for you, you can change it to a different model ID.

**[11:44](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=704s)** If you have, like, an paid account and want to use the Pro version you can also change it. Um, and, um, content is basically our way to provide, uh, data or conversation to chats and messages to, um, Gemini.

**[11:59](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=719s)** So the first, um, test basically is we ask it to generate three names for a coffee shop that emphasizes sustainability. And we use the client.models.generate_content. We have our model ID, our prompt, and then we get our response from, from Gemini.

**[12:17](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=737s)** And, um, if you have already set up everything, you can try prompting a few things, um, ask it to explain some terms or maybe, like, just change the model ID, and then we continue with, um, counting tokens.

**[12:32](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=752s)** So there are exercises in there, uh, which don't have any code snippets. The solutions part of the workshop has the code. So if you are getting stuck or if you want to look it up, uh, what I edit, uh, feel free to take a look there.

**[12:47](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=767s)** But, um, definitely try it first yourself. If you want to get familiar with the SDK, there are plenty of other snippets or exercises basically just to, uh, make sure that you understand the concepts and, um, can practice it.

**[13:00](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=780s)** And there are other cells which are partially done. So for example, the one we have here, which has some code comments and also some to-do calls. Here, the idea is really to, to h- force you now to learn new APIs.

**[13:13](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=793s)** So next to the, um, generate_content method, there's also a count_tokens, um, um, API, which we can use to count our tokens. So similar to our generate method, we provide our model ID and then our prompt here.

**[13:28](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=808s)** And basically what the, uh, API does is now it counts only the tokens for our prompt since we, we haven't generated something. So we can run it, um, and we get an input tokens of 11.

**[13:41](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=821s)** So the Gemini tokenizers are basically converted those two, four, six, eight, nine words plus a, a full stop to 11 tokens, uh, which is then, um, an estimate of roughly $0.00002.

**[13:59](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=839s)** Um, the count_tokens API doesn't expose the pricing, so basically what I did here is, like, looked up the 2.5 Flash pricing and calculated it. And similar to only counting the input tokens, we oftentimes also want to count the output tokens to understand, okay,

**[14:20](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=860s)** um, how much does it cost? So in the next, uh, example, we basically generate content, and each response has a very nice method which is called... Or like an abstraction which is called a text, which allows us to exily, uh, easily access the generation, but also has a usage_metadata object.

**[14:39](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=879s)** And a usage_metadata object includes all of our consumed tokens and generated tokens. So we have input tokens, uh, we have thought tokens. So Gemini, uh, 2.5 is a thinking model.

**[14:51](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=891s)** So before generating your response, it first generates thinking tokens, basically abos- an abstraction, where it uses more compute to have, like, more room to generate a good answer for you.

**[15:02](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=902s)** And then also the candidate tokens, uh, which are the response tokens at the end. And that's how we can calculate the total cost of a request, where we use the input, uh, token price and then our candidates tokens and the thought tokens.

**[15:15](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=915s)** And, um, for this case, it would be, um, less than, like, 0.2 cents. Yeah.

**[15:22](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=922s)** Is 2.5 Flash also a thinking model?

**[15:25](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=925s)** Yeah.

**[15:26](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=926s)** Okay.

**[15:26](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=926s)** Yep.

**[15:27](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=927s)** I just see different multipliers.

**[15:30](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=930s)** Yeah.

**[15:30](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=930s)** Is there, is there a different price for thoughts token in your estimate versus-

**[15:34](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=934s)** No. So, um, input and output tokens are calculated different. Um, as-

**[15:39](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=939s)** Input and output.

**[15:40](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=940s)** Yes. So we have prompt tokens. That's basically the input tokens of your prompt, and then we have the candidate tokens, which is the, your response, and the thought tokens.

**[15:48](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=948s)** And those basically have the same pricing, and the output tokens are much more expensive than the input tokens because that's where the computation mostly happens, and the input is just one encoding.

**[15:59](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=959s)** So that's why you always see, like, the big difference in output, uh, input pricing versus output pricing.

**[16:04](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=964s)** Is that an order of magnitude more expensive?

**[16:08](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=968s)** More.

**[16:08](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=968s)** More than order.

**[16:08](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=968s)** Yeah. So for Gemini 2.0 Flash, which is our, our most cost-effective and cheapest model, the input price for 1 million is 10 cents, and the output price is 40 cents.

**[16:20](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=980s)** Some of it, uh, 639 thought tokens. Like, is that data specific or is it a function of, uh, the prompt?

**[16:31](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=991s)** So you mean, like, why we got 639 thought token? So that's sadly not, like, directly visible to us. So we can, like, look up thought summaries. But basically, the model generates, first of all, like, a lot of, like, reasoning.

**[16:46](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1006s)** Of course, in our case, like, we, we ask it to generate a haiku. Might be not, like, the most, uh, [coughs] sorry, most difficult, um, prompt. Um, you can control the thought tokens with something called thinking budget, where you can limit how many tokens the model has to think or to reason.

**[17:02](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1022s)** So you have a, some sort of a cost control, but it's basically done dynamically based on your prompt. Okay. Yeah, there's also a question.

**[17:10](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1030s)** Yeah. I was just curious about the price for the output tokens.

**[17:12](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1032s)** Yeah.

**[17:13](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1033s)** I, I was just looking at the documentation that says $3.50 for thinking.

**[17:17](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1037s)** Yep.

**[17:17](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1037s)** 60 cents for thought tokens.

**[17:20](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1040s)** Yep.

**[17:21](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1041s)** Why is... It, it is, it seems different from what you've got here.

**[17:23](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1043s)** Yes. So, um, I can... Let me open the docs and make, make it easier. Um, so, um, Gemini 2.5 Flash is a hybrid model, so you can use it with thinking and without thinking.

**[17:36](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1056s)** And without thinking, basically the computation is much more cost-effective. As, um, you might know, like, the transformers is all based on attention, which is, isn't like,

**[17:48](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1068s)** uh, N by N, like, kind of calculation, so it gets bigger and bigger, which means it gets more and more and more compute intense. And, um, without thinking, it's, for us, much easier or efficient to run.

**[17:59](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1079s)** So if you set, um, thinking to, um, zero or, like, thinking budget to zero, uh, you are, you will have zero thought tokens. But you have, like, your candidate tokens, and those candidate tokens will then be charged with 60 cents.

**[18:15](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1095s)** But once you, once you use thinking, meaning a th- a thinking budget greater zero, you will, um, pay the price for the thinking tokens and for the output tokens, and that's where's the, the $3.5.

**[18:29](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1109s)** Is the thinking budget shared between sites? Is the thinking budget for, for, uh, for the whole thing?

**[18:36](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1116s)** Yes. Le- I will open the documentation, so we'll see it in, in one second.

**[18:41](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1121s)** And how do you turn thinking on or off? Do you have to control it with the budget or is there a flag? I saw you have some constant control, no constant-

**[18:48](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1128s)** Yeah. So, um, in any case, if you have, like, any questions, the Gemini docs are a great way to, like, find the answers or, like, just ask Google or Gemini directly.

**[18:57](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1137s)** And on the model capabilities, we have the thinking section, and there are, like, the thinking budgets. And if you want to disable thinking, you basically set the thinking budget to zero.

**[19:06](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1146s)** Uh, you can control it. It could be, uh, integer between, like, zero and 24,000. And then setting thinking budget to zero disables thinking. So that's your way to disable thinking.

**[19:18](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1158s)** Is the thinking budget like a number of, of reasoning traces to do? So if I say four, how does it know?

**[19:23](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1163s)** No, it's tokens. So-

**[19:25](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1165s)** Oh, it's tokens

**[19:25](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1165s)** ... yeah. So we, we have-

**[19:27](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1167s)** Okay.

**[19:27](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1167s)** Yeah. So we have seen in our example here, we had 600, a bit more than 600 thought tokens. So if we would set our thinking budget to 512, it would be a maximum of 512 thinking token.

**[19:38](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1178s)** Just cut it off. But how, how does it know how many reasoning traces to do or is that not controlled?

**[19:45](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1185s)** Uh, mm.

**[19:45](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1185s)** Doesn't it, does it spin out other reasoning traces or does it find some-

**[19:50](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1190s)** No.

**[19:51](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1191s)** No.

**[19:52](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1192s)** Okay.

**[19:53](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1193s)** So that's just the intermediate number of tokens for the chain of thought then?

**[19:56](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1196s)** I guess.

**[19:58](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1198s)** Oh.

**[19:58](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1198s)** Okay. Continuing w- uh, with our, um, notebook. So, and please continue yourself. Like, I'm ... Like, you can do it with your own tempo. Even, like, do it faster, slower, just to make sure that we are all on, like, the same page.

**[20:12](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1212s)** And I, I guess, like, the most interesting part about, like, streaming and, like, LLMs in general, as we all have seen it with ChatGPT, is that waiting for the whole response is a very bad user experience, right?

**[20:23](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1223s)** Like, who wants to wait, like, 60 seconds, two minutes for a response? So that's why, um, everyone now kind of uses streaming. And with the Gemini and the Gemini SDK, it's, like, super easy.

**[20:34](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1234s)** So instead of having just generate_content, we have generate_content_stream. Same input parameters, except that we now get, um, an iterator back from our, um, call, which we can loop over, and we can, like, print our, uh, chunk or, like, stream it back to our user using, uh, an HTTP service.

**[20:58](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1258s)** Okay. Cool. And then similar to other models, Gemini is a, a chat model, right? And, um, maybe you are familiar with the OpenAI SDK where you have the concept of messages, where you have, like, a different, like, inputs per user turn, assistant turn, user turn, and it makes it very, I would say, still

**[21:23](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1283s)** complex to manage yourself because you need to keep track of it. To make it easier, we, um, added something which is called a Chats API, um, which basically does all of the state management, uh, on the client, but as part of the SDK.

**[21:37](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1297s)** So you can create a chat, uh, with your, uh, model, and then you can basically send messages into, uh, the chat session. And the user, um, like in this case, let's, like, we are planning for a trip.

**[21:50](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1310s)** Um, we send a message, we get back the response. But also our chat session includes the user prompt and the assistant message. So instead of needing to create this object of user turns and model turns, we can directly, uh, continue with, like, sending our next message, um, asking, um, for some,

**[22:15](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1335s)** um, good food, uh, recommendations. And since we are in, like, a conversational setting, the model knows that we are, um ... Or, like, it mentioned for us to go to different European cities.

**[22:29](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1349s)** And based on, like, the next request, it uses, like, the whole, like, conversation as history, um, to get our response. Uh, can, like, also quickly

**[22:39](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1359s)** print the response here. And it gets some different examples. And then if you, of course, if you need to store it to a database on general, um, you have ...

**[22:57](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1377s)** We have a nice get, um, history method available, which allows you to basically retrieve the complete current state, and you can, like, store it or update it or whatever you wanna do.

**[23:08](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1388s)** Yeah?

**[23:14](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1394s)** Is the chat session history stored on the client or on the-

**[23:14](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1394s)** That's only a client abstraction. So the back end receives the same request if you would send it, like, as a single request, uh, with an array. It's only a client abstraction to make it easier for developers, people to quickly build.

**[23:28](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1408s)** So if I turn off my laptop, will the chat session be lost?

**[23:33](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1413s)** Yep. And then, um, similar to OpenAI or to other models, you can, like, give the model some kind of system instruction to have it behave differently, respond it in a different language, make sure it respects, like, policies or guideline you provide.

**[23:49](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1429s)** Um, this can be done through a generations, uh, config. So we have another argument now in our model call. Um, next to the model ID and the content, we have a config that we can provide our systems instructions.

**[24:02](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1442s)** And similar to the systems instruction, we can provide, um, other, um, generation configurations. So temperatures can be used to make the generation more creative or more deterministic. So if you, for example, build a retrieval augmented generation where you want the model really mostly trying to use what you provide as a context, there you would normally set the

**[24:23](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1463s)** temperature to a very low, um, value. If you work on some content writing, marketing, you would set the temperature to a very high value. We can control the max output tokens to make sure that we are not exceeding some budget, some length.

**[24:35](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1475s)** And top P and top K are also ways to make our generation more diverse.

**[24:44](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1484s)** Yeah. Um, so it-- Let me open. So here we have the, similar in the config, we have the thinking config, and in the thinking config you can basically set the thinking budget or also include the thoughts, uh, in your request.

**[24:59](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1499s)** Okay. And then, um, I think what's very more unique about, uh, what we can do with Gemini is that we have direct, direct support for files. So in this case, I download, uh, Adventures of Tom Sawyer, uh, a book completely, store it in a file, and I use the files, uh, API to upload the file to a

**[25:24](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1524s)** Google Cloud, uh, storage bucket, um, that is, um, free for you. So like if you, uh, don't want to use your own corporate bucket or whatever bucket with each AI Studio account, basically there's your personal, uh, bucket which stores the file for, I think, one day.

**[25:41](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1541s)** Uh, but you can control the, the time to live. And, um, instead of, um, needing to provide the whole file with your request, which can be very, um, intensive, you can upload it and then instead just provide the reference to the file.

**[25:57](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1557s)** And what, um, the Gemini API does behind the scenes, basically it downloads the file on the back end and makes it available inside your prompt. And similar here, we can, um...

**[26:09](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1569s)** We uploaded our book, we parsed it into our contents, uh, list here. So we don't no-- no longer have like a single prompt. We have now an array with our file, and we ask it to summarize the book.

**[26:20](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1580s)** And it was also done while I'm talking. And then we can also see, okay, the token usage now we had for, uh, was one hundred thousand tokens. So much bigger than what we tested before.

**[26:32](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1592s)** And using the file API makes it very easy, uh, also to work with, with PDFs, which we'll, um, see in like the next chapter. And then, um, as an exercise for you is, um, to combine a bit all of the things.

**[26:45](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1605s)** So how can I use the book to use the chat session to chat with our, uh, model to help me better understand it? Yeah.

**[26:52](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1612s)** So the file, uh, it will be-- It's not a private system, it's just in the context window?

**[26:58](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1618s)** Yeah. [whispering] So what you do is basically you upload the file from your client to the cloud into a bucket. And when you send a request, part of your... I mean, I can like show it.

**[27:10](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1630s)** Um, part of your request, uh, would be only the reference to where the file is stored. And what the Gemini API does behind the scenes is it loads the file into where the request runs and then puts it into the context.

**[27:24](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1644s)** So you can use now this file pointer for all requests, and you don't need to send it every time.

**[27:33](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1653s)** And here we also have like the URI. So that's basically where,

**[27:38](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1658s)** um, our file, um, is stored or can be accessed as well. Yeah.

**[27:43](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1663s)** Um, how do you deal with that-- I-is that o- That file is own-- Is that, um, hidden through obscurity? So is it only available to the chat agent reference to itself or-

**[27:56](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1676s)** It's only available to your user. So when you send a request, you send an API key, and this API key is basically used to get the file so nobody else can access the file.

**[28:07](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1687s)** Oh, so it's hidden by the API.

**[28:08](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1688s)** Yeah.

**[28:10](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1690s)** Nice.

**[28:10](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1690s)** Okay, cool.

**[28:12](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1692s)** Question.

**[28:12](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1692s)** Yeah.

**[28:14](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1694s)** What happens the file is too big for the, the, bigger than the context window? How Gemini handles that, you know, those basically problems?

**[28:24](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1704s)** So if you would use a PDF which has like more than a million tokens, basically what would happen? You would receive an error most likely, uh, with like saying it, uh, the file is like too big in terms of like, uh, context.

**[28:37](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1717s)** What you can do is basically you can use the, the file, uh, the file to count the tokens. So we have the file now here, and we can client, uh, models.count_tokens.

**[28:56](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1736s)** But because we need the whole file, so what would we do?

**[28:57](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1737s)** You would need to chunk it then. So if it, the file doesn't fit, it doesn't fit, and you would need to like think about, okay, can I chunk it?

**[29:04](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1744s)** Can I summarize it? Can I maybe do-- use other techniques to first extract the important information? And once I have, um, context, which is, um, smaller than the maximum context of my model, you can provide it again.

**[29:19](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1759s)** Yeah.

**[29:20](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1760s)** It, it doesn't have like those context-

**[29:22](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1762s)** No

**[29:22](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1762s)** ... because it chunk it?

**[29:25](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1765s)** No.

**[29:25](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1765s)** Are there any costs associated with file transfer?

**[29:28](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1768s)** With the files, f-files upload?

**[29:30](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1770s)** Uh, if there are any costs associated-

**[29:31](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1771s)** No

**[29:32](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1772s)** ... with file transfer?

**[29:33](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1773s)** No. So it's like... But it will be deleted. So don't expect the file you upload now to be there an hour or a day. Um, but you can like use the same concept with, uh, Vertex in your own bucket where you have like more control over it.

**[29:47](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1787s)** Where you can say, "Okay, maybe I'd want to upload it using a different API call or already have it available." That also works.

**[29:56](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1796s)** Thank you.

**[29:56](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1796s)** Oh, do you-

**[29:56](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1796s)** So there's an entry point to saying, "Use this in the Google storage bucket"?

**[30:00](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1800s)** With Vertex AI, yes.

**[30:01](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1801s)** With Vertex AI.

**[30:02](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1802s)** Yes. It's roughly the same, but you need to set up the client differently.

**[30:06](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1806s)** It's a different entry point.

**[30:08](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1808s)** Yeah.

**[30:08](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1808s)** I see.

**[30:08](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1808s)** Okay. Yeah.

**[30:09](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1809s)** So for the PDF-

**[30:11](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1811s)** Yeah

**[30:11](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1811s)** ... does it extract, uh, just the text, or would it also

**[30:17](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1817s)** Yeah, good question. So I mean, we can maybe directly jump into like the, the, the, the PDF section. So, um, continue with section one or jump to section two or three directly.

**[30:27](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1827s)** What I will do is like in the section two, which is all about multimodality, meaning we will cover, uh, visual understanding, audio understanding, videos, and document processing, and that's where I will like jump to.

**[30:40](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1840s)** Um, and part of the, um- Okay, being connected. Part of the, uh, working with PDFs basically. So similar to what we have seen a minute ago, we have a PDF.

**[30:55](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1855s)** In this case, it's basically an invoice from a supermarket. Um, I upload it, and I ask the model, like, what's the, the total amount? Uh, we can run it, and what happens behind the scenes I can show...

**[31:07](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1867s)** Oh. It's not here. Wait one second. Okay, we don't have the file here. I'll upload it quickly. But what happens, um, behind the scenes is we run OCR on your, [clears throat] on your PDF and provide the PDF as image.

**[31:26](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1886s)** Um, so you don't need to do it manually, so there's no like, "Hey, it's a PDF. Let's convert it to an image and then run OCR, and then I provide the image and the OCR."

**[31:36](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1896s)** That's not needed. Um, we are doing it for you. Okay.

**[31:44](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1904s)** Can we take questions?

**[31:46](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1906s)** Yep.

**[31:46](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1906s)** There's some questions.

**[31:47](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1907s)** Yeah, yeah, yeah, yep.

**[31:52](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1912s)** Hey. I'm just curious what the, what the point is of passing in the OCR text if you're passing the PDF as an image already.

**[32:01](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1921s)** Yeah. So OCR's, or, like, the image understanding is not perfect yet, right? If we reach a point where the model understands it, like, in the same way as without the text, then I guess there's no point.

**[32:15](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1935s)** But, like, based on, like, what we have seen and also what the industry does is you receive better results when you provide the OCR plus the image. Um, yeah, that's- that's basically it.

**[32:29](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1949s)** Yep.

**[32:30](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1950s)** Maybe you kinda missed that. So the PDF itself,

**[32:33](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1953s)** do you actually look at it as an image? So if there's tables and diagrams-

**[32:37](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1957s)** Yeah

**[32:38](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1958s)** ... and you extract it in image space, or you just take... There's also sometimes text hiding in the PDF for cut and paste.

**[32:45](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1965s)** No, I, I think... I, I mean, I don't know exactly, but I think it's just basic OCR. Nothing special. No magic. And then a screenshot of the PDF.

**[32:55](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1975s)** Okay. So it is an image space.

**[32:56](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1976s)** Yeah, so it's both. Okay. We can try again. We have now the PDF available. And in case, um,

**[33:03](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=1983s)** the workshop has multiple sections with files which are being part of the repository. So if you run into, like, a similar issue, especially for the image understanding part or the audio understanding part, uh, and you use Colab, you might need to download the files manually and then upload it.

**[33:20](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2000s)** But in our case, so we have now our invoice. I think we can, like, uh, we can quickly show it.

**[33:32](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2012s)** So I was shopping. In Germany we have a co- a supermarket called REWE, and I basically bought some butter, um, some bread, like, some sweet potatoes, and, uh, we prompted it and asked it, "Okay, what's the total amount?"

**[33:46](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2026s)** We can see here the total amount is, like, 20.20. Now let's see if we got it correctly, and we got it correctly. And it also correctly extracted it in German even if I prompted it in English, which I think is, like, pretty cool.

**[33:59](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2039s)** Okay. Let's start with the image understanding part.

**[34:04](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2044s)** Can I ask just one quick question?

**[34:05](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2045s)** Yeah, please.

**[34:06](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2046s)** Sorry. About the thinking budget.

**[34:08](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2048s)** Yeah.

**[34:09](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2049s)** Is, so it's not just omitting the thinking process that you see, it's actually changing the chain-of-thought?

**[34:15](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2055s)** I'm not exactly sure what happens. I only know that by defining the thinking budget, you can limit how many, how many tokens will be used or generated as a maximum, and very similar to what OpenAI has with, like, low, medium, high effort, we have a bit more granular control.

**[34:33](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2073s)** So we could technically do the same, say, like, low would be, like, 1,000 token thinking, medium would be maybe, like, 12,000 token thinking, and, uh, high would be 24,000 token thinking.

**[34:45](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2085s)** Uh, and it would then use, like, at a maximum those tokens to, before generating your response. But

**[34:51](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2091s)** what exactly happens I can't tell you.

**[34:54](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2094s)** 'Cause you said that you could set it to zero. Like, the model is trained to go through that chain-of-thought process, right? So that might actually skew the results or ...

**[35:03](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2103s)** Yeah. So without thinking, what we have seen, especially on more, like, math type of question where the model benefits from, like, the reasoning, uh, the performance is a bit worse.

**[35:13](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2113s)** But for, like, general everyday use, especially image understanding or, like, OCR, you can, like, easily run it without it. The truth it would be you need to try, and I think the, the real benefit here is that you have those granular controls so you can run evaluation of thinking budget zero, 1,000, 2,000, 4,000, and see how it

**[35:34](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2134s)** impacts your evaluation. And then you can, like, calculate for yourself, okay, how much am I able, or, like, what's my, my maximum cost of it, and, like, what's the, the accuracy I need to reach?

**[35:47](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2147s)** Okay. More questions or should we continue? There's a question. Yep.

**[35:53](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2153s)** Do you support any other file types or-

**[35:56](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2156s)** No. It's like, uh, there's a documentation for it, but it's like, uh, JSON, PDFs, all different image types, all different video types, uh, all different audio types. So all of the multimodal, um, features we support.

**[36:12](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2172s)** Um, if it gets a bit more specific with, like, .jsx file and .vue files for, like, web development, we are working on it, but it might ... I mean, you will see an error, and the easiest way is to just replace it with a .txt.

**[36:25](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2185s)** Like, if it was a Microsoft Excel file, you just-

**[36:27](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2187s)** No. I would say, like, those, um ... Like, you would need to, like, use, like, Markdown or, like, another library to convert it, and then, or, like, copy, paste the input and

**[36:38](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2198s)** ... Yep.

**[36:39](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2199s)** I actually have two questions. First question, is it because including the OCR along with the images-

**[36:55](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2215s)** So I'm not exactly sure what our researchers did. The only thing I know is that we get better performance when you provide the image plus the OCR.

**[37:04](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2224s)** So I guess there's a benefit of having both.

**[37:07](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2227s)** Awesome. And the second question is, the script you just showed us-

**[37:11](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2231s)** Yeah

**[37:11](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2231s)** ... is it essentially the same thing as we saw on the UI interface of Gemini, like going after the PDF files?

**[37:21](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2241s)** Yes, kinda. So the UI or the AI Studio, of course, doesn't use Python. Um, but it calls the same APIs behind the scenes. So the API behind the file upload one is the same API we call from AI Studio.

**[37:35](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2255s)** We call the same exact model. Both have the ex- same, uh, exact parameters, so it should be easily what you test and experiment in AI Studio, can you convert into code and run it locally.

**[37:47](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2267s)** There's also this, um, Get Code, um, button. So if you're on AI Studio and, I mean, we can quickly try uploading our invoice again.

**[38:00](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2280s)** And acknowledge. And use our prompt. So tier.

**[38:15](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2295s)** And now we run basically the same request, and we can now... We also have this, um... It's a bit hidden. It's like this code, um, button at the top, which, uh, where you can get the exact same code basically.

**[38:30](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2310s)** Takes a few seconds as the WiFi is super bad. But here you get, like, the exact same Python code where you create your client. We have our model. In this case, as we uploaded it manually, we provide the document not as a file URI.

**[38:42](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2322s)** We provide it directly as base64. We have our prompt. Uh, we have the model request already since we generated it. And then you can continue.

**[38:51](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2331s)** Okay, cool.

**[38:53](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2333s)** Uh, question.

**[38:54](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2334s)** Yeah.

**[38:55](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2335s)** Uh, can we still use the count tokens, uh, function for when we use a file upload?

**[39:00](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2340s)** Yeah. So I mean, we can quickly so try it. So we are here. We have our PDF. I think, I guess it's very interesting to know, like, how many, um, tokens will we use.

**[39:10](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2350s)** So, um, let's quickly count tokens. So if we go here,

**[39:25](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2365s)** we have our count_tokens, and now we use the same contents. We have the same model ID, we have our prompt, and we have our PDF.

**[39:33](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2373s)** And let's print our token count. And alternatively, what we also have done, so if you use the,

**[39:44](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2384s)** uh, response, so you run a request already, you should have access to the resp- or usage_metadata. Yes. And so we have our count tokens. So our PDF here is converted into, like, um, uh, roughly 500, uh, tokens.

**[39:58](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2398s)** Um, and the, the prompt we have is, like, around 20. And if we compare it to, like, the request we run, we see, okay, we have the same exact amount of prompt tokens.

**[40:07](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2407s)** And we have prompt details. We have our output tokens.

**[40:13](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2413s)** Thought tokens of 42 and candidate tokens of

**[40:18](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2418s)** 78. Okay. More questions or... Yeah. Okay.

**[40:24](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2424s)** Is the 560 here based on the OCR content of the files?

**[40:28](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2428s)** I think we don't charge for the OCR. I think one image is roughly 500 image, uh, like 500 tokens.

**[40:35](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2435s)** Gotcha. Okay.

**[40:36](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2436s)** Um-

**[40:37](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2437s)** This is really very much depending on the-

**[40:40](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2440s)** Not for you, no.

**[40:41](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2441s)** Thank you.

**[40:44](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2444s)** Okay. Yeah.

**[40:46](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2446s)** Um, can you share more about the parsing? Um, is it just OCR text or does it understand hierarchies and images inside the PDF as well?

**[40:55](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2455s)** So the PDF is converted into an image, and we provide the image. And if the image or, like, the PDF has tables, visuals, mind maps, uh, the model is trained on similar data, so it'll definitely understand parts of it.

**[41:11](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2471s)** I mean, we can, we can try it. I mean, maybe we can, like, search for some mind map and ask it something.

**[41:21](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2481s)** Um, you, maybe you can start thinking about a prompt

**[41:25](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2485s)** while I'm searching for a mind map. If WiFi allows us.

**[41:33](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2493s)** Okay. Okay, we have our mind map. I guess it's

**[41:44](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2504s)** just a mind map on how to do mind maps. Um, any, any idea what you would like to know?

**[41:50](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2510s)** I mean, what's the most central concept or idea?

**[41:53](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2513s)** Sorry?

**[41:54](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2514s)** What's the most central concept in the mind map? Yeah.

**[42:02](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2522s)** Like this?

**[42:03](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2523s)** Yeah.

**[42:03](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2523s)** Okay. I mean, I'm opening it, but I think on the small scale it looks correct with how to mind map.

**[42:25](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2545s)** Answers. Perfect. [laughs]

**[42:28](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2548s)** I think the, the, the issue that really tends to happen, right, like, for example, there's a table. Will the fidelity of the table, in fact, because we're gonna capture it as an image.

**[42:37](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2557s)** Will the fidelity of the image able to represent that table well? Because for example, that's actually a complicated table. So those are hard challenges, right? If you can basically keep it as a PDF, and if you're saying it's only Google OCR, and only that normal OCR, and then only through the image.

**[42:51](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2571s)** Like, if anything gets messed up, for example, from before, even if the mind mapping algorithm-

**[43:00](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2580s)** Yeah. So where we have seen the most success is to-- when you, like, separate a bit. So there are already, like, ex- very good existing methods which allow you to extract tables or other visuals from documents, and when you then, like, work with those images and tables directly and not, like, you...

**[43:18](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2598s)** The way how we work changes from, like, previously we provided a table, run OCR, then ask our question. Now we directly ask the question based on the table as the models get so good in, like, the multimodal understanding that it can combine, like, the different aspects.

**[43:33](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2613s)** I mean, we can try it maybe as a good example as well. Um, maybe we find some nice, I don't know,

**[43:41](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2621s)** invoice image or something. And then we can, like, ask it maybe to add something or to combine it, which would be very hard, I guess, for a, a normal model.

**[43:50](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2630s)** But in general, like, especially Gemini is so good with, like, the multimodal understanding. It also... Videos is like, uh, that's like my most new favorite thing, is like take a YouTube video which is, um, below one hour, put, put it into AI Studio, and, like, have it summarize it.

**[44:07](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2647s)** Or if you have, like, any specific question, like, it, it's so much faster than, like, sitting there even, like, watching it in, like, two speeds. You get a response in, like, 80 seconds or something, and you can, like, even, like, ask it to extract specific timestamps on when somebo- something was said or to help you, like, section

**[44:24](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2664s)** it very easily.

**[44:28](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2668s)** Is the nature of, uh, picture being sometimes [inaudible]

**[44:32](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2672s)** Sorry, can you speak a little bit louder?

**[44:34](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2674s)** Is the nature of prediction, I guess, not being just for the files provided by the user?

**[44:39](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2679s)** I don't think so. So AI Studio is, like, very developer centric, and we don't want to do too much black magic. There are safety filters and control which you can configure in the SDK or in the AI Studio.

**[44:53](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2693s)** And in AI Studio is under Advanced Settings. I have safety settings. I have all of them off. But if you, like, want to filter on very explicit content or hateful content, we run some classifications basically before and after to make sure that you are not creating, uh, for your users harmful content.

**[45:15](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2715s)** Okay. I have our invoice image. Okay. Okay.

**[45:35](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2735s)** What should we ask? How much it would cost if we subtract the pedal maybe?

**[45:44](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2744s)** Excuse me. I have a quick question.

**[45:46](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2746s)** Yeah.

**[45:48](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2748s)** I want to look into this. Uh, so does the PDF need to be really well formatted? Because the kind of problem that we face, generally the PDFs are auto-generated, right?

**[45:57](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2757s)** And that's why it's not always, uh, very well formatted. Like there is headers, footers, whatever on top of each other. Images, you know, on top of each other. Even then, I mean, ha- have you, uh, guys, like, seen the performance or done any calibration on those type of PDFs are uploaded or anyone [inaudible]

**[46:19](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2779s)** what type of PDFs do you, uh, use? How do you [inaudible] those?

**[46:24](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2784s)** So I sadly don't have an answer for this. I think we-- you can always think a bit about, like, would we as humans have struggled to understand those PDFs if they are, like, switch, switched up?

**[46:35](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2795s)** If yes, then most likely the model will do as well. I think one very nice part about Gemini AI Studio and the Gemini API is i- you can get started very quickly.

**[46:46](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2806s)** Like, all of us kind of set up within, like, twenty to thirty minutes a free account, uh, with access to Gemini 2.5 Flash via API, 2.5 Pro in the UI.

**[46:56](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2816s)** So the best thing always is, like, to test and to explore and evaluate. And even if you n- need to run like 1,000 PDFs, it's not very cost or, like, expensive anymore.

**[47:06](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2826s)** So it's really best thing is to run your own evals to get some more than, like, I try five EV, uh, PDFs in the UI, really look into it.

**[47:16](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2836s)** And if you have, like, any questions or problems, like, best way is to reach out to us. We have teams helping and building with customers, and then we can, like, iterate it on it together.

**[47:26](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2846s)** Uh, going back to your PDF, any question? Any prompt idea?

**[47:31](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2851s)** Yeah, I have a question.

**[47:32](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2852s)** Yeah.

**[47:34](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2854s)** I know you explained about security, but there are mandated, uh, security by law, which are, uh, LLM firewall or, uh, benchmarking automations or LLM guardrails or s- SCM posture management, uh, mandated by CISA.

**[47:55](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2875s)** So when I implement those rules, um, for, uh, either, uh, a defense or, uh, for financial applications,

**[48:08](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2888s)** how do you just a small set of... I know that Google is pretty strong in setting up those, um, security measures.

**[48:18](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2898s)** From a different perspective too, how do you integrate this Colab and the other security measures?

**[48:29](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2909s)** So I guess for those type of environments, uh, where you have a lot of, like, compliance regulations, best is to work with Google Cloud. So everything we do in AI Studio is also somewhat similar available in Google Cloud in Vertex AI, and Vertex AI provides more features for those kind of use cases.

**[48:51](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2931s)** They... I'm not exactly sure, but, um, they definitely have more, like, information they can provide on how to handle all of those things and those guardrails with Gemini.

**[49:03](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2943s)** So that-

**[49:04](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2944s)** So, so the go-- Yeah. Yeah. So does team need to

**[49:10](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2950s)** Global Google, uh, Google GCP environment. When I go global on GCP environment, then there are certain,

**[49:22](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2962s)** uh, performance and, uh, cost being more here, such as, um, um... So there are-- there's a guardrail for bot-based, and there's a guardrail for organization-based, and there's a guardrail based on the industry, industry-based.

**[49:44](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=2984s)** So we have to fit those platforms into, um, sm- uh, from gran- most granular level to all the way to industry-wide level. So, um, that's becoming... When I do it globally at GCP level, then it becomes, um, more expensive and as well as, uh, there can be a performance issue.

**[50:08](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3008s)** Yeah. So I know that there are regional endpoints for Gemini and Vertex AI as well, and also at Cloud Next, um, they announced a new Gemini on-device kind of thing, where big companies can buy basically a huge box where Gemini is pre-installed, and it gets delivered to your environment.

**[50:30](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3030s)** I'm not exactly sure about the details. Easiest is like to, to do a quick Google search and, and look for it. But those is exactly where, where Vertex provides you more features and support than AI Studio.

**[50:42](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3042s)** Yeah. Thanks. One of those last tech, uh, 2025 conference, uh, someone from Google, uh, also represented and, uh, that, that's a good platform, but I didn't know how you can integrate from here to there.

**[50:58](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3058s)** Yeah.

**[50:59](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3059s)** This is the most granular level.

**[51:01](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3061s)** Yeah.

**[51:01](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3061s)** How do you integrate from the most granular level to the global level? That, that's the part that I was... But anyway, thanks for it.

**[51:08](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3068s)** Okay. Maybe back to your PDF question, uh, regarding, uh, what to ask. So instead of like asking what, uh, the total sum was, I asked it to, to sum up the unit prices, which worked very nicely.

**[51:20](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3080s)** Of course, it's a, a very well-formatted PDF in this case, but, uh, the image understanding is like very good. And the new way of how we should think about it is like, I should ask the question directly based on the image before doing too much of processing we, we have been doing in the past.

**[51:38](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3098s)** Cool. Okay. We are now at like half time almost. I guess it's time we move maybe a bit away from all of the multimodality part into more about, uh, I guess, agentic, um, parts, which are, I would say, definitely more interesting, at least to me, um, especially if you combine in with like the multimodality parts.

**[51:58](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3118s)** So, um, okay. Um, so part three is, um, all about structured output and function calling. Do you know what structured outputs and function calling is and like how it roughly works?

**[52:17](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3137s)** Any hand signals yes or...

**[52:20](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3140s)** Yes.

**[52:20](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3140s)** Everyone? Okay. Not bad. Um, okay. So the part three, um, goes-- continues with PDFs, um, as they are kind of very interesting and also, um, we want to do structured outputs.

**[52:45](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3165s)** So structured outputs is for us a way to create more structured data structures from text, so which we can use to work way more easily afterwards, right? And at the end, we prefer structured output much better or much more because we can integrate it into other APIs.

**[53:02](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3182s)** We can connect APIs. And Gemini supports, or the SDK supports Pydantic. So Pydantic is a very nice Python library, which lets you create those data structures. And also we can create na- nested data structures.

**[53:14](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3194s)** So here we have a recipe, uh, with a name, ingredients, which is a list of strings, and then we have a recipe list, which is basically a list of our recipes, and we can provide it in our configuration.

**[53:26](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3206s)** So similar to the generation arguments or our thinking budget, we have, um, a response type and a response schema we can provide. Here we ask it, okay, can it generate two popular cookie recipes for us?

**[53:39](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3219s)** And we basically force it to use our, um, structure. And I already like nicely, um, printed it here. But if we look at the, the raw response, um,

**[53:54](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3234s)** of our model, we get back a, a JSON, uh, with, um, all of the different input fields. And there's also a nice to parse method, um, which allows us to convert it back into our Pydantic, uh, schema, and then we can access all of the,

**[54:14](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3254s)** the data points. And as we had our invoice, uh, we can now maybe like, like complete the exercise with you. Um, what if we like-- So we asked about the total amount, right?

**[54:29](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3269s)** But when working with PDFs, normally we want to have structured data as a result, right? Text is not very helpful for us when we want to put it into a database or want to work with it.

**[54:39](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3279s)** We really need those data schemas. And what is very nice about Gemini is that we can basically combine both of it. So we use our, um, structured output method with our multimodal capabilities for files, and we can

**[54:56](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3296s)** provide our, um, file. Oops.

**[55:33](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3333s)** Mm. Okay. Oh.

**[55:58](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3358s)** We need our invoice there. So maybe it's a good example. So I didn't change the recipe, uh, from our, like, data structure, whi-which we want to create, and we ask it to extract the information from our PDF.

**[56:11](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3371s)** Our PDF is an invoice from a supermarket, so it doesn't have a recipe name, ingredients, so Gemini did not generate or hallucinated something, so we get back a, a empty recipe list.

**[56:25](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3385s)** So if we now change it to our invoice data, um,

**[56:30](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3390s)** we should hopefully then see the correct extracted information.

**[56:44](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3404s)** Yes. So we extracted the date-

**[56:48](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3408s)** Mm-hmm

**[56:48](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3408s)** ... all of the items we bought, and all of the different prices. And with that data now, it makes it much more easier for us to work with, right?

**[56:57](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3417s)** If I have some kind of automated system where I need to, like, take in invoices, any kind of, like, PDF document, I can now provide, uh, a structured

**[57:09](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3429s)** to what information I want to extract, and Gemini does basically all of the matching for us, which is, like, super nice. And function calling basically is the same idea, but instead of, um, having, like, a data structure, our output is a name and the argument.

**[57:25](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3445s)** So similar to what we have, um, uh, we, we create, uh, this case it's like a function declaration. It's a structure of, like, how a function signature is done.

**[57:35](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3455s)** So we have a weather function, which has a name, a description, and, like, the properties, uh, which we need to provide. Um, there's the same function, but just as Python code.

**[57:45](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3465s)** And with function calling, we provide the function declaration and our prompt, and then the model generates a stru-a structured output which has the function name it wants to call and the, um, input and environment or the input arguments for how to call it.

**[58:00](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3480s)** So in our case, we have a weather function. We only have one location. Um, we provide it, uh, similar to all of the other configurations in our configuration, uh, argument.

**[58:11](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3491s)** This time we have tools, and we want to know what the weather is in Tokyo. And obviously, what's the weather fits into the description of our function as it r-helps us retrieve the current weather.

**[58:24](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3504s)** So if we run it, the model, uh, instead of generating a nice response, wants to call the get_weather method and with the location Tokyo. If I change the prompt to hello...

**[58:39](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3519s)** Oh. Makes sense. Uh, one second. So if I change to hello, we don't have a function call, right?

**[58:55](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3535s)** Like, the model correctly understands, A, that's just a greeting that responds and, like, how can I help you? So-- But we want to call a function. So

**[59:05](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3545s)** we have what's the weather is in Tokyo. And then the next step is for you as a developer, uh, to call the function, right? The models cannot call or invoke directly the function.

**[59:15](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3555s)** What you would normally then have in your, um, code or in your application's a way to identify, okay, which function is called. Could be a simple switch statement, um, to check, okay, what's the name?

**[59:25](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3565s)** And if you get a name, call the method with the provided argument. And then what you do is the output of your function is the next user input. Uh, so the model generates this name and arguments object, and we provide it as a user the output.

**[59:41](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3581s)** And in our case, it's the result. And if we look at the weather method we have, it's basically some dummy data about the temperature, the condition, and where it is.

**[59:54](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3594s)** And then the, the model generates a very nice response. So we have user input, model has a structured output, user provides the structured response, and then the model generates a very nice, user-friendly response.

**[1:00:05](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3605s)** So we call our function, the function returns to weather, and then the model generates a very nice response, which is the weather in Tokyo is sunny with a temperature of twenty-two degrees Celsius, and it feels like twenty-four degrees Celsius.

**[1:00:17](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3617s)** So you can think about it, okay, that's how I can integrate tools or make it or co-convert my LLM into an agent more or less or a way to call something.

**[1:00:27](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3627s)** Um, the get_weather method can be anything. It can be a database call. It can be a real API call. It can be, I don't know, reading emails, sending emails, all of the things we currently see with all of the MCP hype basically going on.

**[1:00:43](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3643s)** And MCP servers have tools as well, and those tools of MCP servers basically expose the same, um, declarations. So an MCP servers has the tools defin-- uh, defined. get_weather, for example, if it is in weather MCP server, and it has an endpoint or a method which you can call, which is list_tools.

**[1:01:04](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3664s)** And this list_tools, uh, method would then return the schemas of our functions. Which look very similar to what we have created here. And then what you do on your LLM side or client side is you t-take those schemas from the MCP server, provide it into your LLM call, and then the LLM generates, depending on the context,

**[1:01:25](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3685s)** uh, the output as well, which is structured. And then instead of calling the method on a client, as we did with our get_weather, you would use the MCP client again and then call the remote tool.

**[1:01:36](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3696s)** So very similar to what we have done here on the client side manually, but more abstracted away and more managed. And of course, the benefit here is that not every one of us needs to implement the get_weather method.

**[1:01:49](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3709s)** It's way easier to use, like, the weather MCP service from, I don't know, some weather provider. Similar, um, you don't want to use maybe your own personal Google Drive MCP server.

**[1:01:59](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3719s)** Best would be if Google creates those. So that's the whole idea why MCP servers is kinda so cool. So, and, um-

**[1:02:08](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3728s)** I think

**[1:02:08](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3728s)** Yeah, yeah, yeah.

**[1:02:09](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3729s)** How many tools can we have for the LLM tool?

**[1:02:11](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3731s)** So currently, we are working on improving and extending. Um, but currently the suggestion is probably between five to ten. And, um, if you have more tools, you can use embedding models to basically filter.

**[1:02:24](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3744s)** You have to use a prompt, and what you would do is basically run some similarity matching between the descriptions and, like, what makes sense, what doesn't make sense. And then you only, um, put the top tools so to speak.

**[1:02:37](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3757s)** A follow-up question. I think so Anthropic, they're, uh, this year they produced a solution of, like, they trained their model and ran one in a loop for about two hours.

**[1:02:44](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3764s)** Like, are they similar metrics for even, uh, Gemini?

**[1:02:49](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3769s)** I'm not sure about the claim from Anthropic and, like, how you do it. The only thing I can share is that Gemini 2.5 Pro was the first model to complete Pokémon Blue.

**[1:02:58](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3778s)** Uh, which ran, I think, for, like, two hundred hours straight. Um, the only, like, the, the big challenge here is, like, so we have, like, a limited context, right?

**[1:03:06](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3786s)** Which is for Gemini, one million. So if you would continue for two hours, you would definitely run out of, like, those two, like, one million tokens. And Anthropic, I'm not sure what their context currently is, but I'm pretty sure two hours is enough to run out.

**[1:03:19](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3799s)** So what you most likely do is you summarize, you compress the context and the conversation when what you provide to your model. So yes, I'm pretty sure Gemini can run for more than two hours, but it depends on, like, what you want to solve and how you are going to solve it.

**[1:03:35](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3815s)** Yep.

**[1:03:37](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3817s)** If you call a native tool, it seems like the background traces are all hidden. Is that correct? And is there any way to access them? Because you can imagine we use them for managing performance.

**[1:03:48](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3828s)** Yeah, that's correct. So native tools are the next section. We can go into it, um, in one second. And yes, the, currently the native tools are not, like, being returned in a way we had with, like, user assistant.

**[1:04:00](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3840s)** That's basically happening behind the scenes. And what the user gets is the final, uh, good assistant response. Um, that's great feedback, um, regarding, like, can we have them or not.

**[1:04:11](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3851s)** Like, very happy to take it to the team. I can definitely see why it would be helpful for u- for, like, people to directly build with it. Um, but for now it's not the case.

**[1:04:21](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3861s)** And speaking of native tools, so, um, Gemini can... It's basically trained to do native things. So function calling is very generic. We generate the de-declaration and can try to do everything.

**[1:04:35](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3875s)** Uh, but native tools are much easier to use, as you don't need to define or create a declaration. And they work basically on the back end side, so you don't need to execute anything.

**[1:04:45](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3885s)** And as native tools, we currently have Google Search available. Um, basically all of the native tools are in AI Studio here. So we have structured output. This is not a native tool which we used to get back the structures.

**[1:04:56](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3896s)** Code execution is a native tools, and basically means that we or Gemini runs code for us. So,

**[1:05:06](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3906s)** uh, function to sort, uh, top five cities based on population.

**[1:05:24](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3924s)** So what it can do is, like, run Python code for us. So if you prompt it to solve a task using Python, um, it should run for us the Python code.

**[1:05:37](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3937s)** So it generates the Python code, and it did not run it. That's a bad example.

**[1:05:43](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3943s)** You said create function and it didn't run.

**[1:05:45](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3945s)** Sorry?

**[1:05:45](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3945s)** Your prompt said create a function.

**[1:05:47](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3947s)** Oh. Did I? Ah. So okay, my bad, not Gemini's bad.

**[1:05:54](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3954s)** Use Python. Let's see what it does. Um,

**[1:06:02](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3962s)** okay, yeah, now it gets it. Thanks. Perfect. So we have some reasoning, and then it generates executable code. Executable code is also provided via the API, um, which runs for us Python.

**[1:06:15](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3975s)** So it writes the Python script, it executes the code, um, and it generates the matplotlib chart. And normally we... Okay, w- in the notebook, we have an example available on how you get the chart if we look into the code execution tool.

**[1:06:31](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=3991s)** So similar story here. We run it, and it returns the markdown, and you can also... Like, it can re-generate and return, um, images. So next to code execution tool, there is the URL context tool, which basically allows you to provide a URL as part of your prompt, and we, like, extract the information from the website behind the

**[1:06:51](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4011s)** scenes and make it available into your, uh, context. So instead of going to a website, Command A, Command C, Command V, uh, we do it for you. So in this case, I ask it, okay, like, what is the other benefits of Python?

**[1:07:06](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4026s)** Um, from like the URL. You can provide up to 20 URLs in one request. Behind the scenes, it goes to the URL, extracts the information, provides it as part of your prompt.

**[1:07:16](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4036s)** And if we look into our prompt, yeah, here, uh, it returned our nice matplotlib, um, chart, uh, which is very cool. And then a final

**[1:07:27](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4047s)** tool is, of course, Google and Google Search. Kinda makes sense. Um, so let me find it. Yeah. Uh, you can allow or enable Google Search, which then, um, allows Gemini to use or do a Google search behind the scenes.

**[1:07:45](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4065s)** And what happens here is that, uh, it takes our prompt,

**[1:07:48](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4068s)** um, in this case, what are the latest developments in renewable energies? And first, it converts it into one or multiple Google Search queries. Then it executes those, those Google Search queries, provides it back to the model, and then the model generates your final response from your user input and from all of the search results.

**[1:08:07](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4087s)** Currently, we don't, as mentioned, don't export or expose those tool calls. But, um, I guess especially helpful or interesting for, um, Google Search is that we have, um,

**[1:08:25](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4105s)** a grounding metadata object. Yes. So we have grounding support, uh, which basically allows or points exactly to where it got or, like, which information ref- uh, refers to which, um, source, and also grounding meta

**[1:08:50](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4130s)** information, which websites there is. Um, which websites were crawled. And in our case, so we have the... Yes, there.

**[1:09:00](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4140s)** Does the cost go up with these tool usage, or it's just part of the regular token?

**[1:09:04](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4144s)** So, um, for both code execution and grounding and URL context, we increase the context size, right?

**[1:09:13](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4153s)** Yes.

**[1:09:13](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4153s)** Those contexts will be billed. Uh, tokens will be billed. Uh, for Google Search, um, there's a free tier from, I think, fifteen hundred Google searches which are free. And then afterwards, I think they have thirty-five dollars per one thousand searches.

**[1:09:28](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4168s)** Uh, code execution, the Python running is free. Um, URL context is currently in preview, so I'm not sure what the, if and what the pricing will be. Um, yeah.

**[1:09:42](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4182s)** And I think, like, what's, what's very cool and, um, is part of the exercise if you already have done it or are going to do it later is you can combine those.

**[1:09:49](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4189s)** So you can use the Google Search tool with the URL context tool or the code execu- execution tool with the Google Search tool to basically have it done more agentically.

**[1:10:00](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4200s)** Like, first search for, like, what's the latest React or Python version, then write a Python script and run it and return it, um, which makes it very nice to use.

**[1:10:10](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4210s)** Are you guys planning to also include the researcher tool in that at all?

**[1:10:14](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4214s)** Sorry?

**[1:10:14](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4214s)** The deep research tool that Google has, is that also going to be released then?

**[1:10:18](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4218s)** Yeah. We, we have heard, like, a few people would like to have a deeper s- research API. I think the more people ask for it, the more likely it will going to be.

**[1:10:27](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4227s)** Um, maybe something I can, like, plug and share is so I, um, as part of, like, our team, we, um, yesterday we open sourced an example for how you can build your, um,

**[1:10:42](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4242s)** your own deep research using LangGraph with Gemini. Very similar to, um, wait. Very similar to what basically the, the whole deep research agents do. We have a, a question.

**[1:10:55](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4255s)** We generate queries. We then run, like, multiple web searches, and then, like, reflect and see, okay, was the user question already answered? Do I need to do more research?

**[1:11:04](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4264s)** And then you have this kind of loop for, okay, do I need to search other tools? Uh, it's completely open source. It uses all of the things we have currently seen today, Gemini 2.5 Flash, Gemini 2.0.

**[1:11:15](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4275s)** Um, so if you want your own deep research, that's probably the best way to start.

**[1:11:21](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4281s)** And just with, uh, coding, right, in there, are you still getting, uh, charged based on the, uh, tokens,

**[1:11:29](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4289s)** uh, or the LLM calls?

**[1:11:31](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4291s)** Yeah.

**[1:11:32](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4292s)** So there's no additional, uh, um, price for tools calling, uh, of course, if those tools are calling some APIs, then there will be

**[1:11:41](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4301s)** an additional pricing for those APIs, right?

**[1:11:42](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4302s)** So, so there is additional pricing for the Google Search.

**[1:11:48](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4308s)** Uh, we had it, like, two minutes ago. Basically, one thousand five hundred, uh, searches are free. If you use the native tool, then it costs money. And all of those tools, in a way, enrich your context.

**[1:11:59](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4319s)** So if you use the URL context tool which goes to a blog post and the blog post has ten thousand tokens, you pay for those ten thousand tokens as it's included into your prompt and then tries to answer your, your question.

**[1:12:12](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4332s)** For, like, the function calling we had, it's a bit different. Of course, we generate tokens, but, like, the structured output tokens are

**[1:12:20](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4340s)** less. Uh, and you do the function calling or, like, the, the Python call on your side.

**[1:12:26](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4346s)** One, one quick. Like, there are two tools which have overlapping functions like, uh, uh, in the same weather tool one, one tool which is giving... And the temperature one tool which is giving temperature and humidity.

**[1:12:38](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4358s)** How does the LLM figure out which one to call or, uh, call both of them or call one of them and-

**[1:13:40](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4420s)** Inputs and outputs of the tools are not dependent of each other, right? I can start my disco ball and the music at the same time, and not, okay, I first need to start my disco ball, and if it runs, I can, like, start the music.

**[1:13:52](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4432s)** Um, if you have more of those sequential tool calling, um, basically you need the input-- Uh, sorry, you need the output of the first function for the input of the second function.

**[1:14:01](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4441s)** Basically, if you... I don't know, you have, like, some kind of, uh, smart home system, um, and you want to set the temperature based on, like, the outside weather.

**[1:14:10](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4450s)** You would first need to check what's the weather and then, like, set your temperature inside of your house. Um, here would you basically provide instructions, uh, using the system prompt to your model to say, "Okay, um, to change the weather, you first need to look up the weather and then set the temperature."

**[1:14:26](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4466s)** And what Gemini would do, basically you have your user prompt. It generates the function at a func- structured function. You call the function, and instead of generating a user-friendly response, it generates another function call.

**[1:14:39](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4479s)** And then you can call it. So basically, it continues this function calling loop before generating a very nice user-friendly output.

**[1:14:47](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4487s)** Can you say that again? So can a function call be in a loop?

**[1:14:52](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4492s)** Yes, kinda. I mean, I can like... So there's an-- I put up an example, uh, for, like, the sequential, um, function calling. Uh-

**[1:15:03](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4503s)** Is there a way to manage multiple function calling timeouts and user responses? Uh, is there a library that helps us manage that? Should we do or should we have to write if there are multiple parallel function calls and some sequential and some may take longer?

**[1:15:19](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4519s)** Uh, is that workflow something we have to code for?

**[1:15:23](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4523s)** Yeah. So currently there's not a good way to handle, like, functions who could time out. Or, like, the best way-- So it's a, a bit like, I would say parallel calling is like you need to wait for all of the results to put in into the next one.

**[1:15:38](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4538s)** If one takes longer, you can basically provide an error message or not ready yet or something. But you would need to, to explore how it works on the Live API, which is basically our way to create real-time agents.

**[1:15:51](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4551s)** They are working something called asynchronous function calling, where, um, the conversation continues. So when you think about a customer support agent, which you can-- Which you talk to, right?

**[1:16:02](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4562s)** It would be very weird if the agent stops for, like, three minutes and doesn't say something because it needs to look up your information. So that, that's what they call asynchronous function calling.

**[1:16:12](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4572s)** So you can continue the conversation with the agent, but the agent runs a tool call and then, like, injects the response, uh, later. But it's only for the Live API.

**[1:16:21](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4581s)** And is that available as a Python library or how do we-

**[1:16:25](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4585s)** Yeah. So, um-

**[1:16:26](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4586s)** The Live API

**[1:16:27](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4587s)** ... documentation Live API. Um, it was launched on, I think, in I/O or at Cloud Next. Um, so yeah. There, there you have, like, uh, tool use with Live API, and there's asynchronous function calling, um, with code snippets for, for Python and JavaScript.

**[1:16:50](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4610s)** Cool. Yeah.

**[1:16:52](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4612s)** Is asynchronous function calling a synonym for, uh, parallel? Parallelize?

**[1:16:57](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4617s)** No. It's, it's more like I start a function call now. I need to continue my conversation. I get back the response ba- later. So instead of, like, getting the response, what you get back-

**[1:17:07](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4627s)** In the background.

**[1:17:08](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4628s)** Yes. What you get back from the model could be, for example, interrupted or scheduled so that you as a developer know, okay, I started something. The model knows it started something.

**[1:17:19](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4639s)** And then you can inject once the, your function is, the output is ready, put it back into the conversation, and then the model uses that information to continue.

**[1:17:30](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4650s)** And what about, uh, logs of, uh, all the API calls?

**[1:17:34](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4654s)** Yep.

**[1:17:34](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4654s)** Uh, so like the OpenAI Playground-

**[1:17:37](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4657s)** Yep

**[1:17:37](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4657s)** ... we can see. What, what's the equivalent?

**[1:17:40](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4660s)** Um, so in AI Studio, we don't have a feature like this. Um, but you can, like, use third-party tools like LangSmith or Arize AI Phoenix. Uh, but Vertex AI supports those features.

**[1:17:54](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4674s)** Okay. So if we have a-

**[1:17:57](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4677s)** Yeah. There was a question. Yeah.

**[1:17:58](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4678s)** Um, i- in Live API-

**[1:17:59](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4679s)** Yeah

**[1:17:59](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4679s)** ... previously, um, spatial understanding with bounding boxes and coordinates was bad.

**[1:18:04](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4684s)** Yeah.

**[1:18:05](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4685s)** In the Live API, we had to, like, transfer. Is-- Has it gotten better?

**[1:18:09](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4689s)** I don't know. The only thing I know is that, so previously there was only Gemini 2.0 Flash available in the Live API. But now we have Gemini 2.5 Flash, so basically the model we used in, like, the Jupyter Notebooks.

**[1:18:22](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4702s)** Um, you-- I guess you have to try or maybe, like, reach out to the people who are working more with it.

**[1:18:32](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4712s)** Okay. More questions? Yep.

**[1:18:39](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4719s)** How is URL context different from search? How is URL context different from search?

**[1:18:42](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4722s)** So URL context tool basically works based on the link you provide. So if you provide your own personal blog, it goes to that link and tries to extract the information and uses it in the context.

**[1:18:55](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4735s)** And search basically uses Google search, creates one or multiple search queries based on the prompt, searches, and then provides the outputs into your prompt. So if you already know where the source is for your prompt to create the best answer, URL context could be a good use case for it.

**[1:19:17](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4757s)** This agent was asked about real-time

**[1:19:19](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4759s)** Yeah

**[1:19:20](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4760s)** ... functionality. Does it also access, uh, paywalled content? Does it have access to paywalled content?

**[1:19:29](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4769s)** I don't know. You-- Paywall content, you mean like pages?

**[1:19:35](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4775s)** Websites.

**[1:19:37](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4777s)** I don't know. I would not expect to have it ex-- Like- But the Live API supports function calling. So if you have a subscription or, like, a way to access just paid content, you can create your own function, which the model can then invoke and use as a context for, for its, um, information.

**[1:19:59](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4799s)** Okay, cool. Then last section, I guess every one of you might have heard about Model Context Protocol by now, and that's, like, either our solution to how we all align on how to call agents or, like, what's the right thing to do.

**[1:20:14](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4814s)** I'm a big fan of it. Um, I think it makes it way more accessible for people to build agents, especially if we get more first-party remote MCP servers, um, where you can basically focus on building your agent instead of creating all of those functions.

**[1:20:28](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4828s)** I mean, I'm pretty sure there are, like, now a million get_weather functions which can be used, and I hope with, um, MCP we can, like, fix this. Uh, what we, um, shipped and announced at Google I/O is, um, native integration of MCP servers inside the Google Gen AI SDK.

**[1:20:44](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4844s)** So the SDK which we have used during the whole workshop, um, allows us to directly use MCP servers and sessions, which makes it even easier for all of us to integrate it.

**[1:20:55](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4855s)** So when we, um, look back at our function calling example, we needed to call a function, create a declaration, and all of those different things. And now with the MCP, uh, integration, we can basically, uh, only start or initialize our client.

**[1:21:12](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4872s)** Here I created an MCP weather service which kinda has the same functionality. And, um, all of the things we now need to do is, like, we use our generate_content method, and in our tools argument, we provide our session.

**[1:21:28](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4888s)** So we start our server, we create our session,

**[1:21:34](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4894s)** and we provide the session to, um, the Gemini SDK. And then what happens behind the scenes is basically the same function call loop we did manually. It's like, okay, what are the tools available?

**[1:21:48](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4908s)** Get all of the tools from the MCP servers, put them into the LLM call. If the LLM call makes a function call,

**[1:21:56](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4916s)** extract the function call, call the MCP server, get the response from the MCC-- MCP server, put it back into our conversation, have the model generate final response. Um, I guess it's, um, probably time to find out if Colab has Node installed and to see if it works.

**[1:22:20](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4940s)** Okay. Okay, it doesn't. What I can do is I can quickly set it up locally and show you in one second on how it

**[1:22:45](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4965s)** works.

**[1:22:55](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=4975s)** Okay.

**[1:24:16](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5056s)** Okay, so we are back. I'm in Cursor, same notebook,

**[1:24:21](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5061s)** same setup, and now I can, like, use it. And now basically what happens if I-- Let's not ask about London, right? We are in San Francisco. Um, let's ask it about the weather in San Francisco.

**[1:24:33](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5073s)** It now does all of, like, the different function calls and loops behind the scenes. The MCP server is very simple. It uses the Open-Meteo API, which is kind of free to use on a small scale for testing.

**[1:24:46](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5086s)** Um, so we generate the output, run all of the MCP calls. Might take a bit longer for the API call, and then we get back. Okay, the weather in San Francisco today will be seventeen degrees Celsius at zero, and then all of the other numbers.

**[1:25:05](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5105s)** And that's basically now all you need to, to combine or connect an MCP server with the, the Gemini SDK, which is like... I mean, it fits on a single screen, like, which is easy enough for you to get started.

**[1:25:17](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5117s)** Um, we use here, like, a, a local running MCP server, but it works the same way with a remote MCP server. That's, um, also the exercise, uh, for, for this, um, part of the workshop.

**[1:25:28](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5128s)** So basically, uh, [REDACTED:username] from, uh, the Cognition AI guys, so Hint or Devin, they had a-- have a very nice remote MCP server which, um, can talk to GitHub repositories.

**[1:25:39](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5139s)** So instead of, like, creating a stdio client, you can use the streamable HTTP client. And connect a remote MCP server to Gemini to talk to it. And, um, yeah, basically benefit for one of the advancements currently happening in AI.

**[1:25:55](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5155s)** Do we have more questions? Yep.

**[1:25:58](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5158s)** Yeah. Don't you also have the ADK that is launched recently?

**[1:26:01](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5161s)** Yep.

**[1:26:02](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5162s)** And there's Gemini SDK. How close these two things interplay, and what is the first thing I understood in SDKs?

**[1:26:09](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5169s)** So ADK is, um, for those of you who don't know, is like Agent Development Kit. It's an, uh, agent library which adds a lot of more abstraction on top of like the, the client, uh, SDK we used.

**[1:26:22](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5182s)** It makes it a lot easier to do all of the tool calling, um, integrates MCP server as well, makes it much more easier to manage like multiple agents or deploy it to cloud.

**[1:26:33](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5193s)** So it has a lot of, I would say, batteries included. Uh, question again, depends on you if you would like to use, uh, frameworks or rather prefer building it yourself.

**[1:26:43](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5203s)** I see a bit benefit of like getting started very quickly using agentic frameworks. But the more abstraction you add, right, the more-- the less you know on the first time, and then maybe you need, you need to dig a bit deeper later and all of the, the advancements or speed you get in the beginning will be your

**[1:27:00](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5220s)** slowdowns in the future. But ADK is definitely a great way to start. They also have like tons of examples. It has support for, uh, Gemini and the Gemini API, so definitely a good way to, to take a look.

**[1:27:11](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5231s)** Yep.

**[1:27:14](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5234s)** When you use a YouTube in URL to better tools, is it turned back on the ground and taking significant people search around like this?

**[1:27:20](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5240s)** Um, no. I don't think so. Uh, but what you can do with, uh, YouTube links or YouTube videos is you can ask it to return timestamps for you as the response.

**[1:27:32](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5252s)** And it works very nicely. Uh, so it, it's very accurately because so basically a video is more or less just many images behind each other, right? And currently, uh, when we process videos, it will be done at one frames per second.

**[1:27:48](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5268s)** And you will always have like the timestamp, the image, the timestamp, the image. That's how Gemini exactly knows at what place in the video is, I don't know, a man jumping or dancing or something.

**[1:28:03](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5283s)** So it's analyzing one frame per second-

**[1:28:06](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5286s)** Yes

**[1:28:06](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5286s)** ... and then describing it.

**[1:28:08](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5288s)** It depends on your pro-- I mean, we can-- I mean, it's part of the section, um-

**[1:28:13](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5293s)** Yeah, I use that all the time-

**[1:28:14](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5294s)** Okay, cool

**[1:28:14](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5294s)** ... to like summarize videos. But yeah.

**[1:28:17](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5297s)** Yeah, but yeah. Basically what happens with videos is, I mean, videos are on twenty-four frames per second or even more that like easily lets the, the context explode.

**[1:28:26](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5306s)** Yeah.

**[1:28:26](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5306s)** So currently what is done is that is we have one frame per second. So if you have sixty seconds, it would be sixty images, uh, which makes it also easy to count how many tokens it would be, and it's also how we can fit in, um, a one-hour long video into one million tokens basically.

**[1:28:44](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5324s)** Is it using the transcript from YouTube or is it doing, uh-

**[1:28:50](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5330s)** No, it's-

**[1:28:50](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5330s)** ... speech to text or-

**[1:28:52](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5332s)** It's all multimodal natively.

**[1:28:55](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5335s)** Oh, okay. It's not using-

**[1:28:56](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5336s)** No. I mean, you can like easily upload normal .MP4 files, and you can ask it like what was saying or said in, in the video.

**[1:29:04](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5344s)** Yeah, I tried that for Dutch-speaking stuff. It was quite good.

**[1:29:07](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5347s)** Okay, cool. Yep.

**[1:29:12](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5352s)** I was wondering if you've, uh, played around with any of the memory in some ways. I saw you had the Mem0-

**[1:29:17](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5357s)** Yeah

**[1:29:18](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5358s)** ... people in there. Just 'cause Gemini seems to struggle a bit with the

**[1:29:21](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5361s)** memory stuff that they have known, so.

**[1:29:25](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5365s)** So I'm also like, maybe for you if you don't know, is like memory is basically next to tools what makes an agent an agent. And for memory, we have short-term memory and long-term memory.

**[1:29:35](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5375s)** Short-term memory is basically your conversation, which is part of your current like state when you talk to an agent. And long-term memory is basically memory or like information about a previous interaction or something about the user.

**[1:29:49](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5389s)** And long-term memory is not like part of the LLM, which we need to provide externally. And Mem0 is like something I looked at it because it's very nice. It's does it implicitly.

**[1:30:00](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5400s)** So basically it takes the conversation and tries to create a nice abstraction for you, we-- which you can include. Um, I'm not sure like what the current state is like, how or what works well with Gemini.

**[1:30:12](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5412s)** I'm like, what I always see or where Gemini really shines is the long context. So the better your information extraction is and like what you provide to the model based on the memory, I think it works very well.

**[1:30:24](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5424s)** I'm not sure about those tool calling memory kind of systems.

**[1:30:29](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5429s)** Yep.

**[1:30:30](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5430s)** In terms of context window, is there other plans-

**[1:30:33](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5433s)** Yeah

**[1:30:33](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5433s)** ... for using memory?

**[1:30:34](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5434s)** Yeah. So we are working on two million. Um, not sure when it is like generally available, but.

**[1:30:40](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5440s)** I know internally you basically go to ten million for that.

**[1:30:42](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5442s)** Yeah, like there, there was research, but you know, like the bigger you go, the more expensive you get. And do you want to pay like fifty dollars per one million tokens?

**[1:30:52](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5452s)** You're not paying for token, July.

**[1:30:53](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5453s)** Yeah. [laughs] More questions or everyone working?

**[1:31:01](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5461s)** Just a question.

**[1:31:01](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5461s)** Yep, then.

**[1:31:04](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5464s)** So before MCP, we need to define the functions-

**[1:31:09](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5469s)** Yeah

**[1:31:09](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5469s)** ... and to call it ourselves.

**[1:31:11](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5471s)** Yeah.

**[1:31:11](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5471s)** And we need to decide the logic how to call the tool, when to call the tool ourselves as well.

**[1:31:16](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5476s)** No. So the, the difference with MCPs now and, uh, what we had previously is that we don't need to write and define the functions and the function declarations. The LLM sees at the end the exam sact-- exac-exact same thing.

**[1:31:35](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5495s)** So if I create my function declarations manually with a JSON schema, or if I retrieve them from an MCP server, those are the same things for the LLM. It's just makes it much easier to Not need to rewrite the same functionalities over and over again, right?

**[1:31:53](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5513s)** If you work at a company and you want to integrate APIs which you have internally, there's a pretty big chance that two teams write the same function declaration and the same wrapper to call it.

**[1:32:06](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5526s)** And the idea here is to only have one team needing to write it, and everyone to benefit from it. The same is with, like, public APIs like Google Maps, G Drive.

**[1:32:16](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5536s)** So MCPs gives us a way to collaboratively create, like, the best or, like, the standard as a way to how to call it. And then everyone can, can im- can implement the MCP tools, uh, which you need for your use case.

**[1:32:29](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5549s)** Yes. But with the MCP given a prompt, how does it decide which tool to use under the MCP?

**[1:32:38](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5558s)** It's-- So an MCP server, for example, exposes four tools. Um, you provide all of those four input schemas, which are like function declarations with a name, a description, and the parameters to your LLM call.

**[1:32:53](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5573s)** And then based on the prompt and those declarations, the LLM, in this case Gemini, decides if it should call a tool, which tool could to call, or should it call multiple tools.

**[1:33:05](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5585s)** And that's the same logic we had for normal or have for normal function calling. So there's no, no difference in that way. The only difference we see is that

**[1:33:18](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5598s)** MCP service being easily available or implemen- implementing many tools, people start to be very easy on how many to add, right? So we see people add, like, fifty, a hundred tools.

**[1:33:29](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5609s)** So we need to improve our LLMs to be able to have them really know, okay, which is the right tool to use when you have like fifty different tools available at once. [coughs]

**[1:33:38](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5618s)** Google A2A, is that an, um, like, part of the Gemini SDK or ADK, or is that maybe separate?

**[1:33:50](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5630s)** So there are examples for ADK to work with A2A. So A2A stands for Agent2Agent Protocol, which is done by the Google Cloud team. The idea here is, uh, to allow companies to build agents in different frameworks like LangChain, LangGraph, LlamaIndex, and then have a, uh, an easy way to create multi-agent systems that one agent can

**[1:34:13](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5653s)** call the other agent without needing to implement compl- complex logic. Um, but the Gemini SDK is like not directly, but there are great examples for it.

**[1:34:27](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5667s)** Cool. Yeah.

**[1:34:30](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5670s)** Is there a way for Gemini to, like, natively use website search data source, like in Colab, the same way, like, this is called

**[1:34:41](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5681s)** So we are working on basically browser use or computer use, use cases, which is available in preview, uh, which we are currently testing with a few companies, um, would-- that would allow Gemini to control UI.

**[1:34:56](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5696s)** So it could basically go to whatever website you want it to go to. And then there's, [coughs] sorry, the URL context tool where you can provide a website, and we would programmatically try to extract information from it.

**[1:35:09](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5709s)** Of course, it's like a-- If it's a super heavy JavaScript website, there's not much to extract. That's where, like, the, the browser use agent would then, um, be useful.

**[1:35:19](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5719s)** It's like an API for Mariner or something?

**[1:35:22](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5722s)** Yeah, kinda. Yeah. Hopefully coming soon.

**[1:35:29](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5729s)** Does browsing use, is there currently a spin up of a, a, a cloud, uh, browser environment? Or does it work more like

**[1:35:39](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5739s)** So it will return structured outputs again based on what you provide. So you can control a local environment. But we are also working with the Cloud Run team to make it super easy to you-- for you to run so that you can, like, run a Chrome instance on Cloud Run, uh, which Gemini can talk to and control,

**[1:35:56](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5756s)** or you can, like, control a local instance.

**[1:36:01](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5761s)** Both. It's gonna be a way.

**[1:36:01](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5761s)** Yeah. Yeah. Yeah.

**[1:36:04](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5764s)** How do you manage the authentication for the MCP?

**[1:36:09](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5769s)** That's a good question. I think the whole industry is currently trying to answer, like, what's the best way to handle agent authentication. So the MCP, um, as a protocol itself supports OAuth.

**[1:36:20](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5780s)** So basically, when you want to connect to an MCP server which is protected, you would get back a 403 with, like, not authorized, which can then trigger an OAuth flow on your client.

**[1:36:31](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5791s)** Maybe you've seen it in, like, Claude Desktop, where you get a pop-up, like, to log in with, I don't know, like, your, like, uh, Atlassian account or something. So that's, like, one way of doing it, but it definitely needs more work, right?

**[1:36:45](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5805s)** Do you want your agent to access all of your emails or all of your GitHub repos- repositories? Or how can you, like, scope it down to, like, only the one specific repository?

**[1:36:55](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5815s)** But they are currently, like, actively working on it. I know that Auth0 will be here tomorrow as well. Those guys are very great to talk to. I think I know that they're doing a lot there.

**[1:37:04](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5824s)** So... Yeah.

**[1:37:11](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5831s)** I was wondering if you could say something about the citation, citations and how that's different from, like, URL context. Maybe I was just struggling with trying to get application on it.

**[1:37:21](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5841s)** And also just sort of curious, like, how, like, how you trigger it as well as there can mess around with prompting and then sometimes the outputs can have their own

**[1:37:30](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5850s)** You mean, um, citation in when you just send a regular prompt or a citation when you, like, use Google search that have citations?

**[1:37:38](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5858s)** I think very specifically citation metadata, like the output field.

**[1:37:44](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5864s)** Yeah. So that's available at, like, the Google Search tool. Um, and it has information about which websites was used to, to retrieve. You can, um, click on the link directly to see where you land.

**[1:37:58](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5878s)** And then there's this, um, metadata or like chunking sup- or like grounding support, which basically has a start index and an end index from the answer, and then also which sources were used.

**[1:38:11](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5891s)** So you technically can highlight or put numbers behind it to help users understand, okay, that part of the response is generated based on those two, um, links.

**[1:38:25](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5905s)** I think the, the part I'm confused about is the, it seems like if you use the Google Search tool that the ground truth, the, those citations that you get there, but then like the citation metadata, it seems like it may be like guessing from the training data.

**[1:38:41](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5921s)** But-

**[1:38:42](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5922s)** Y- you mean in, in general, there are sometimes citation metadata or?

**[1:38:47](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5927s)** Sorry, what?

**[1:38:48](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5928s)** Wh- which citation data do you mean?

**[1:38:51](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5931s)** The one literally called citation metadata.

**[1:38:54](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5934s)** W-

**[1:38:54](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5934s)** Not grounding-

**[1:38:55](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5935s)** Okay

**[1:38:56](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5936s)** ... URL and such.

**[1:38:56](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5936s)** I know, or I only know that's part of like legal and like training, that if there's something referred directly, you need to like provide it. That's why it is there.

**[1:39:07](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5947s)** That's why it is not always there. Um, it can be there, but it doesn't must be. And it's not like for a user to, "Hey, that's coming from there," but it's more like, um, compliance basically why we need to have it.

**[1:39:20](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5960s)** So, all right. So follow up that, the thing I'm, the thing I'm interested in is you're familiar with like Anthropic's citations?

**[1:39:29](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5969s)** I only know about like their web search feature.

**[1:39:32](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5972s)** They have a citation thing where it's just whatever you pass as input, it'll give you direct quotes from that. So it's kinda like in their response-

**[1:39:40](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5980s)** Ah, okay

**[1:39:40](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5980s)** ...

**[1:39:41](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5981s)** So you provide as a context, like a document.

**[1:39:45](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5985s)** Yeah, you pass a local as input-

**[1:39:45](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5985s)** Okay

**[1:39:45](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5985s)** ... and it lists the citations where it's getting this from. Um, I imagine you could kinda like forge that-

**[1:39:51](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5991s)** Yeah

**[1:39:51](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=5991s)** ... through structured outputs. But I'm curious what like the best practices are with doing that, and if, if you could use, you know, structured outputs versus the, the URL context seems like another avenue you could go with that.

**[1:40:07](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6007s)** No, that's like a very good question. Currently, we don't have like the same experience as Anthropic has. Um, I guess the base is like to really try and like different prompting strategies and like what you want to achieve.

**[1:40:20](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6020s)** Um, yeah, no, but it's like good, good feedback.

**[1:40:24](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6024s)** Is that the approach NotebookLM is gonna take next?

**[1:40:28](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6028s)** Right, yeah. Are there, uh, are there any, um, public MCPs you can think of that are public so we can use them now?

**[1:40:36](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6036s)** Sadly, not yet. I hope, hopefully one day that you can like just, here's Gmail, here's Drive, and let's chat. Um, but currently there's no public remote MCP server.

**[1:40:51](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6051s)** And if, and if we wanted to, can you, can you, uh-

**[1:40:52](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6052s)** I don't know exactly what, what are the reasons. I think the more people ask for it, the easier it will be that we get one. So if you... Like, that's great feedback.

**[1:41:01](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6061s)** More people, um, if the more people are going to use MCP servers, the higher the chances are going to be. And I think in general, for MCP to succeed, we need more first party remote servers, right?

**[1:41:13](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6073s)** Because we cannot build a secure GitHub MCP servers. That's something GitHub needs to do because they know how their OAuth system works, how you can scope it. Um, so we really need those first party MCP servers in the long term.

**[1:41:28](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6088s)** Yep.

**[1:41:29](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6089s)** How should websites, prepare websites for the, the, the AI mode? Is there some changes required on the schema or anything else?

**[1:41:36](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6096s)** For, for AI mode?

**[1:41:38](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6098s)** Yeah.

**[1:41:39](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6099s)** I have no idea. I think, like, so AI mode, you mean about like inside Google Search?

**[1:41:44](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6104s)** Yeah.

**[1:41:45](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6105s)** I think in general, overall, same goes for like normal Google Search. It's like have high quality content, um, try to stick to like, um, web standards. Um, I guess same works here as well.

**[1:41:59](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6119s)** But I don't know. Sorry. Yeah.

**[1:42:02](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6122s)** When making like multiple calls with the files API, should it trigger the prompt caching for Gemini 2.5, or that's important to be clear?

**[1:42:12](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6132s)** It should. So if you uploaded a PDF, you need to make sure that you put a PDF at the first part of your prompt. So you'd like the, the automatic, um, caching works from the beginning to the end, right?

**[1:42:24](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6144s)** If you change the beginning, you can never cache like the long document. But if you put, uh, the PDF in the beginning and change the prompt behind it, it should work.

**[1:42:33](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6153s)** Yes. Yep.

**[1:42:36](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6156s)** I had a question, um, Google Search grounding as well. So sometimes there's a case where, um, the index that it provides, you know, the start, uh, end index-

**[1:42:44](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6164s)** Yeah

**[1:42:44](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6164s)** ... is actually out of range for, you know, like the length of the-

**[1:42:47](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6167s)** Really?

**[1:42:48](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6168s)** ... yeah, answers provided. Yeah. I was, I was curious if you had had any similar experiences.

**[1:42:52](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6172s)** No. But if you like have an example for us to reproduce and to share, that would be very helpful. The only thing I know is that, so sometimes there can be a start index, which can be null, which basically means it's zero.

**[1:43:04](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6184s)** Like, it starts at the beginning.

**[1:43:05](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6185s)** Yeah. Sometimes I get for even start and end actually outside of the range, 'cause I assume it's basically just a character count, right?

**[1:43:12](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6192s)** Yeah.

**[1:43:13](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6193s)** Um, the outside of the range of the input.

**[1:43:16](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6196s)** No, like if you have an example, please like send it to me on Twitter or somewhere, like-

**[1:43:20](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6200s)** I can actually do that

**[1:43:21](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6201s)** ... okay. That, that would be very helpful, because that should not be the case.

**[1:43:24](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6204s)** And then for the, um, excuse me, the ground- grounding metadata is two parts, the grounding supports and the grounding chunks.

**[1:43:30](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6210s)** Yeah.

**[1:43:30](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6210s)** Is there any way to actually, um, get the, the citation, or maybe that was the question that the gentleman asked, the citation from the website, basically the text that it refers to or not?

**[1:43:41](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6221s)** So that-

**[1:43:42](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6222s)** 'Cause you only get the website actually. So you just get the URL.

**[1:43:44](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6224s)** Yeah. No, like, so currently you get like the, the start and end of the response, which refers to something, but not the web part. But it's like, like please s- put it all together and like send it to us, like very happy to like talk to the Google Search team who is like building the native tool.

**[1:44:02](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6242s)** Um, that's super helpful with like to better understand like what you need.

**[1:44:08](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6248s)** Yeah. Thank you.

**[1:44:08](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6248s)** Okay. Cool. Then thanks all for coming. Um, please continue with the workshop. Try it out. If you have like any questions, we are very happy to receive any positive, negative feedback, any ideas, any pain points you have.

**[1:44:26](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6266s)** Um, we are available on like social channels. You can like find me, Philipp Schmid, basically everywhere. If not, we open a GitHub issue or be very noisy about when, when something doesn't work.

**[1:44:37](https://www.youtube.com/watch?v=zK9lYrLbjSg&t=6277s)** Uh, we, we always try to make sure it, we fix it. Cool. Thanks. [clapping] [outro music]
