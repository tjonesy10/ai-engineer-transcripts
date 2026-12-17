---
title: "Build & deploy AI-powered apps — Paige Bailey, Google DeepMind"
video_id: "G_bHFmEAarM"
url: "https://www.youtube.com/watch?v=G_bHFmEAarM"
upload_date: "2026-04-29"
date_precision: "exact"
duration: "1:03:20"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 9977
---

# Build & deploy AI-powered apps — Paige Bailey, Google DeepMind

[Watch on YouTube](https://www.youtube.com/watch?v=G_bHFmEAarM) · uploaded 2026-04-29 · 1:03:20 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/G_bHFmEAarM-build-deploy-ai-powered-apps))

## Transcript

**[00:00](https://www.youtube.com/watch?v=G_bHFmEAarM&t=0s)** [upbeat music] Can everyone hear me?

**[00:19](https://www.youtube.com/watch?v=G_bHFmEAarM&t=19s)** Yeah.

**[00:19](https://www.youtube.com/watch?v=G_bHFmEAarM&t=19s)** Excellent. Awesome. Greetings, valiant few. Um, uh, I'm not sure how many folks have heard, um, but there were some electrical issues in the rest of the building. Um, so, uh, so y'all were the ones who showed up early, which means that y'all are part of the few that get to hear the talks.

**[00:36](https://www.youtube.com/watch?v=G_bHFmEAarM&t=36s)** Um, so if you don't feel lucky, uh, uh, just wait. Like, you know, uh, there is, uh, you are definitely, uh, you are definitely experiencing, um, something, uh, something special this morning.

**[00:49](https://www.youtube.com/watch?v=G_bHFmEAarM&t=49s)** Um, and then, uh, for anybody who wants to come back and hear more or you missed the Gen Media session a little bit earlier today, um, we're going to be doing a whistle-stop tour of all of the presentations, uh, for DeepMind this afternoon.

**[01:02](https://www.youtube.com/watch?v=G_bHFmEAarM&t=62s)** Um, so you can come back and meet more of the team and kind of hear more about all of the talks and all of the technologies. Um, I also really, really love for sessions to be interactive, so I'm going to show you some demos.

**[01:14](https://www.youtube.com/watch?v=G_bHFmEAarM&t=74s)** Um, this is going to be very demo-heavy as opposed to slide-heavy. Um, and then if you have any questions along the way, please feel free to shout them out.

**[01:22](https://www.youtube.com/watch?v=G_bHFmEAarM&t=82s)** It's always much more interesting if this is, uh, you know, more of a conversation than just me, like, showing stuff, um, uh, over and over again. So, uh, I don't think it's a secret, uh, and also, I guess, introductions.

**[01:35](https://www.youtube.com/watch?v=G_bHFmEAarM&t=95s)** Hi, everybody. My name is Paige. I, uh, do, uh, I'm one of the eng leads for developer relations at Google DeepMind. Um, I've been doing machine learning for a really long time.

**[01:46](https://www.youtube.com/watch?v=G_bHFmEAarM&t=106s)** I started in two thousand and nine and was contributing to some of the early days of open source scientific computing libraries, things like NumPy, SciPy, scikit-learn, um, and then did product for a couple of years.

**[01:57](https://www.youtube.com/watch?v=G_bHFmEAarM&t=117s)** I'm back on the engineering ladder, um, and really, really love that now it's really, really hard to, to nitpick, um, what's product, what's engineering, what's design, and what's DevRel.

**[02:08](https://www.youtube.com/watch?v=G_bHFmEAarM&t=128s)** Um, and all of the roles seem to be conflated a little bit. Um, so I don't think it's a secret that Google has been a little bit busy over the course of the last while.

**[02:18](https://www.youtube.com/watch?v=G_bHFmEAarM&t=138s)** Um, over the last month and a half, we've been releasing models, um, so fast I feel like everybody's got a little bit of whiplash. Um, uh, Gemini 3.1 Flash Live, which we'll take a look at in a second.

**[02:30](https://www.youtube.com/watch?v=G_bHFmEAarM&t=150s)** Gemini 3.1 Pro and Flash Lite, um, so respectively our largest and smaller model, um, that are, uh, performant, efficient, able to do a lot of things, um, very, very quickly and at low cost profiles.

**[02:44](https://www.youtube.com/watch?v=G_bHFmEAarM&t=164s)** Um, we actually just had Augment Code, if anybody is familiar with Augment Code, replatform, um, their entire agent system to default to Gemini 3.1 Pro, specifically for performance plus cost re- uh, related reasons.

**[02:59](https://www.youtube.com/watch?v=G_bHFmEAarM&t=179s)** Um, Nano Banana 2 for image generation and editing. Our embeddings model, um, which is supporting video and images and audio and text and code all in the same embedding space.

**[03:11](https://www.youtube.com/watch?v=G_bHFmEAarM&t=191s)** So you can say, "Show me all of the content related to cats," and it will show you not just video of cats, not just images, but also things like, uh, audio of a cat purring or meowing, um, or, like, books about cats, all sorts of stuff.

**[03:26](https://www.youtube.com/watch?v=G_bHFmEAarM&t=206s)** Um, Lyria 3 for music generation, um, which you saw if you were in the Gen Media session just a little while ago. Genie 3 for world model building, um, so being able to dynamically generate new worlds based on user input.

**[03:40](https://www.youtube.com/watch?v=G_bHFmEAarM&t=220s)** Um, our full stack runtime for AI Studio, which includes things like databases and OAuth. Um, Gemma 4, which is part of our open model family. We're lucky enough to have a member of the Gemma team, um, here at AIE, uh, this, uh, uh, this week.

**[03:56](https://www.youtube.com/watch?v=G_bHFmEAarM&t=236s)** Um, so definitely, um, Ian, raise your hand. Um, yep. Greetings. Uh, so, uh, so the Gemma, uh, the Gemma team, if you're interested in open models, would be excellent to talk to.

**[04:08](https://www.youtube.com/watch?v=G_bHFmEAarM&t=248s)** Um, and then also Veo 3.1 Lite for video generation at a cost profile that's pretty compelling. Um, so lots of different stuff. Uh, just a show of hands. How many, how many folks have heard of all of these models before?

**[04:23](https://www.youtube.com/watch?v=G_bHFmEAarM&t=263s)** Um, excellent. Uh, and, uh, the DeepMinders in the back row, like, hopefully, uh, hopefully, uh, like, that was, uh, like... Yep. The, uh... But if you haven't heard of any of these, by the end of the session you'll know all about them, um, and hopefully, uh, know which ones you could use or consider for your projects.

**[04:44](https://www.youtube.com/watch?v=G_bHFmEAarM&t=284s)** Um, so I don't think it's a secret that, uh, that Gemini is, is kind of special in the industry. Um, one of the reasons that it's very special is that it's multimodal both for inputs and also multimodal in terms of outputs.

**[04:59](https://www.youtube.com/watch?v=G_bHFmEAarM&t=299s)** Um, so it supports video, images, audio, text, code for inputs, um, but it can also output multiple modalities. It can output text and code, but also audio, um, uh, images.

**[05:11](https://www.youtube.com/watch?v=G_bHFmEAarM&t=311s)** It can, uh, uh, images and text interweaved, and most of the other models on the market are only capable of handling text and code, um, as outputs, uh, and only things like static images as inputs.

**[05:25](https://www.youtube.com/watch?v=G_bHFmEAarM&t=325s)** Um, so it's pretty compelling to see what you're able to do. Um, and via our APIs, you're also able to handle flexible, um, uh, kind of input formats. So you can have PDFs with embedded images.

**[05:38](https://www.youtube.com/watch?v=G_bHFmEAarM&t=338s)** Um, you can have, uh, you know, different types of video, different types of audio, um, uh, that, that you can serve as, as tokens for inference.

**[05:48](https://www.youtube.com/watch?v=G_bHFmEAarM&t=348s)** But again, a lot cooler to see it rather than to just have me talking about it and waxing poetic. Um, so I am going to go ahead and go to AI Studio real quick, um, and pull up, uh, pull up my personal instance of AI Studio, which is, uh, you know, I always say it, but if you

**[06:08](https://www.youtube.com/watch?v=G_bHFmEAarM&t=368s)** see anything embarrassing, please don't judge me. Um, so this is-- How many folks have used AI Studio before?

**[06:17](https://www.youtube.com/watch?v=G_bHFmEAarM&t=377s)** Cool. Excellent. For folks who have never used it, you can access it at ai.dev or ai.studio or aistudio.google.com. Um, it works just with your personal Gmail account, um, so you can get started for free.

**[06:31](https://www.youtube.com/watch?v=G_bHFmEAarM&t=391s)** Uh, you can select different models here off to the right. Um, so you can see that there are different kind of pills here for the kinds of modalities that you might wanna work with, so things like video for, um, uh, like video generation, um, Veo 3.1, uh, uh, 3.1 Fast and 3.1 Lite are all kind of in

**[06:53](https://www.youtube.com/watch?v=G_bHFmEAarM&t=413s)** this tier section. Um, you can also select the different Gemini models, so Gemini 3 Flash Preview, um, Flash Lite Preview. I'm going to select that one just for the interest of time.

**[07:05](https://www.youtube.com/watch?v=G_bHFmEAarM&t=425s)** And you can also do things like toggle on and configure many of these different tools here off to the right. Um, so you can specify things like structured outputs, um, code execution, which we'll take a look at in a second, function calling.

**[07:19](https://www.youtube.com/watch?v=G_bHFmEAarM&t=439s)** Um, you can turn on things like grounding with Google Search, so just automatically incorporate that as a tool, um, grounding with Google Maps, uh, and also even things like URL context, which gives you kind of like poor man's retrieval.

**[07:32](https://www.youtube.com/watch?v=G_bHFmEAarM&t=452s)** Um, uh, you can have a list of URLs and then incorporate that into the model's context window so it can use that, um, to ground some of its outputs.

**[07:43](https://www.youtube.com/watch?v=G_bHFmEAarM&t=463s)** Um, and as I'm sure all of y'all know, um, models are kind of limited based on the data that they have as part of their pre-training and post-training mixtures.

**[07:51](https://www.youtube.com/watch?v=G_bHFmEAarM&t=471s)** So if they're only trained on data up to a specific point, that's all of the insight that they have out of the box for those, uh, kinds of data.

**[08:00](https://www.youtube.com/watch?v=G_bHFmEAarM&t=480s)** If you want it to be able to answer questions that happened after that date, um, you're going to have to give it access to tools, either through search or through retrieval in order to do that work.

**[08:11](https://www.youtube.com/watch?v=G_bHFmEAarM&t=491s)** Um, and again, if anybody has questions as I'm kind of rambling along, feel free to raise your hand and shout them out. This is a small enough group that we can, um, that it should be pretty fun.

**[08:22](https://www.youtube.com/watch?v=G_bHFmEAarM&t=502s)** Cool. So I, I've turned on grounding with Google Search. Um, you can also add, uh, you can also add media. So you can connect to Drive, you can upload files, you can record audio, um, uh, add camera footage, link a YouTube video, link sample media.

**[08:39](https://www.youtube.com/watch?v=G_bHFmEAarM&t=519s)** Um, and YouTube just works via URL, so you can paste in a YouTube URL, um, and have that, uh, be used for inference with the Gemini models. So as an example, I haven't tried this, um, so we'll see if it works.

**[08:53](https://www.youtube.com/watch?v=G_bHFmEAarM&t=533s)** Uh, uh, but we can take a look, uh, to see, uh, to see if we can find a dinosaur video. Um, I love T-Rexes, so this, uh, so this past, uh, weekend in the [REDACTED:location], we have this thing called [REDACTED:location] Big Wheels, um, which, uh...

**[09:12](https://www.youtube.com/watch?v=G_bHFmEAarM&t=552s)** And it defaults to one frame per second. You can also specify different start and end times. Um, so just for the interest of speed, um, I might specify start time as, like, maybe zero zero zero, um, or, uh, zero seconds, and then maybe end time would be, uh, um, maybe, like, three hundred seconds.

**[09:36](https://www.youtube.com/watch?v=G_bHFmEAarM&t=576s)** Um, uh, and you can see that this ends up being around twenty-seven thousand six hundred tokens for five minutes of content. Um, but I could say create a table, um, with timestamps

**[09:52](https://www.youtube.com/watch?v=G_bHFmEAarM&t=592s)** for all of the kinds of dinosaurs that, uh, come on in, uh, you see in this video. No worries. It's all good. Uh, uh, make sure to include a fun fact about each dinosaur type, um, and then hit Run.

**[10:12](https://www.youtube.com/watch?v=G_bHFmEAarM&t=612s)** Um, but, uh, what I was saying about [REDACTED:location] Big Wheels is that there's a big bendy hill in San Francisco, um, with a whole bunch of very whiplash sort of turns, and everybody gets a little tricycle and rides down it.

**[10:24](https://www.youtube.com/watch?v=G_bHFmEAarM&t=624s)** Um, and I did that this past weekend. Um, it's an Easter Sunday tradition. Um, but I was dressed as a dinosaur and was handing out dinosaur Easter eggs, um, so this is very on brand.

**[10:36](https://www.youtube.com/watch?v=G_bHFmEAarM&t=636s)** And what's happening behind the scenes is we've turned on grounding with Google Search, um, so we have search as a tool which can help inform some of our fun facts.

**[10:44](https://www.youtube.com/watch?v=G_bHFmEAarM&t=644s)** We've got the video that's being pulled in, so the, the first, um, five minutes worth of content. Um, we can see the, the different dinosaur types. Um, Rexy and his parents, um, obviously have a lot of appearances in this first episode, um, as well as a Brachiosaurus, a Velociraptor, and a Pteranodon, which is a flying reptile.

**[11:06](https://www.youtube.com/watch?v=G_bHFmEAarM&t=666s)** Um, uh, and I love that it's, uh, I love that it's calling out the true fact, um, that, uh, that Pteranodons are pterosaurs, not dinosaurs. Um, and the, uh, and you can also see the different, uh, the different citations along the way, um, uh, from the, the URLs that are informing all of these fun facts.

**[11:28](https://www.youtube.com/watch?v=G_bHFmEAarM&t=688s)** Um, you can also click Get Code, uh, to see all of the code that you would need in order to replicate the experiment that you just did in AI Studio.

**[11:35](https://www.youtube.com/watch?v=G_bHFmEAarM&t=695s)** So it selects the appropriate model, it shows you how you would handle the URI for YouTube, um, and then it also gives you insight into the, the prompt that you can use for the video, um, in order to, in order to do the work in Python, in TypeScript, in, uh, Java, whatever your favorite language might be.

**[11:54](https://www.youtube.com/watch?v=G_bHFmEAarM&t=714s)** Um, and if you wanted to not use a YouTube URL, if you wanted to use your own video, you would be able to pass that to the model too.

**[12:03](https://www.youtube.com/watch?v=G_bHFmEAarM&t=723s)** Um, it's just really, really handy to be able to pull in a YouTube URL, um, as opposed to having to do the process of downloading it and then kind of, um, sending it off, um, sending it off yourself.

**[12:14](https://www.youtube.com/watch?v=G_bHFmEAarM&t=734s)** Um, and now I also wanna watch this episode of Rexy the Little T-Rex. Um, uh, this looks very cool. If you hadn't seen as well in the thinking config, you have different thinking settings for all of our Gemini 3.1 series.

**[12:30](https://www.youtube.com/watch?v=G_bHFmEAarM&t=750s)** Um, so minimal, low, medium, and high. If you want the model to spend more tokens thinking, um, you can turn on high thinking. Um, but in, uh... I often just keep it on minimal or low just for time's sake.

**[12:44](https://www.youtube.com/watch?v=G_bHFmEAarM&t=764s)** Um, for Gemini 3.1 Flash Lite, uh, you, you get a really nice, uh, price, uh, versus, uh, sort of price, um, price performance and co- uh, and also speed profile for, for the models.

**[13:00](https://www.youtube.com/watch?v=G_bHFmEAarM&t=780s)** Um, so you're not having to make big, big trade-offs between them.

**[13:06](https://www.youtube.com/watch?v=G_bHFmEAarM&t=786s)** So that is how you would, uh, interact with Gemini 3.1 Flash Lite, um, within AI Studio for video analysis. Um, one of the other slept upon features, I think, in our APIs as well as in AI Studio in general, um, is compare mode and also code execution, which we see here off to the right.

**[13:27](https://www.youtube.com/watch?v=G_bHFmEAarM&t=807s)** So if I turn on code execution, um, what we do is we give Gemini a sandboxed environment with Python and a whole bunch of data science libraries pre-installed, um, where it can kind of pull in, um, those libraries as tools to, to kind of help solve arbitrary data science tasks.

**[13:44](https://www.youtube.com/watch?v=G_bHFmEAarM&t=824s)** Um, and since this is, uh, sort of giving the model access to it in a sandboxed environment, you don't run the risk of having any of this impact your local environment, which is quite nice.

**[13:55](https://www.youtube.com/watch?v=G_bHFmEAarM&t=835s)** Um, the, uh... So as an example, um, if I select Gemini 3.1 Flash Lite preview, turn on code execution, go into compare mode, I might try to compare it against Gemini 3 Flash preview, also with code execution.

**[14:09](https://www.youtube.com/watch?v=G_bHFmEAarM&t=849s)** Um, and then one of the things that you can do, um, and we'll see if this works, um, is you can select a picture. So this is just some Lego bricks.

**[14:22](https://www.youtube.com/watch?v=G_bHFmEAarM&t=862s)** Um, what I can do is paste this in.

**[14:27](https://www.youtube.com/watch?v=G_bHFmEAarM&t=867s)** We can make sure that it's, uh, secure and safe, um, uh, for the corporate overlords. Um, this image itself is around 1,000 tokens, but I could say something like, "Draw bounding boxes around all of the green Lego bricks, uh, using Python."

**[14:47](https://www.youtube.com/watch?v=G_bHFmEAarM&t=887s)** Um, make su- and then maybe display the image with, hi, with bounding boxes,

**[14:55](https://www.youtube.com/watch?v=G_bHFmEAarM&t=895s)** and hit Run. And what should happen is that we see a head-to-head comparison of the two different models. Um, Gemini 3.1 Flash Lite was able to get it right out of the gate, um, which is pretty wild.

**[15:08](https://www.youtube.com/watch?v=G_bHFmEAarM&t=908s)** So this super, super tiny model worked really, really fast, wrote the Python code to, uh, to pull in the image, to analyze it, and to define the bounding boxes.

**[15:18](https://www.youtube.com/watch?v=G_bHFmEAarM&t=918s)** Um, and then if you hover over the token consumption, the amount of dollars required to do this work is pretty wild, right? Like, so, so being able to, uh, being able to pull in an image, do this kind of analysis, you could have also asked for things like segmentation masks.

**[15:37](https://www.youtube.com/watch?v=G_bHFmEAarM&t=937s)** Um, you could have asked to count, um, specific kinds of entities in the, in the photo, um, again, using bounding boxes or something similar. Um, and all of this was done at well under a fraction of a penny.

**[15:51](https://www.youtube.com/watch?v=G_bHFmEAarM&t=951s)** Um, so, so strongly, strongly recommend experimenting with the, uh, the smaller weight models, especially turning on these tools to help them do their work more effectively. Um, and the, uh, like you can also see that Gemini 3 Flash preview got to the, got to the same answer.

**[16:08](https://www.youtube.com/watch?v=G_bHFmEAarM&t=968s)** It just took a little while longer. Um, and then the, the cost, um, is slightly more, but still well under a penny. Um,

**[16:20](https://www.youtube.com/watch?v=G_bHFmEAarM&t=980s)** cool. Um, so this, uh, that's compare mode, again, using Gemini 3.1 Flash Lite, um, just with the addition of code execution along the way. Um, for folks who might be interested in URL context, just because I know that this is, this is something that we've heard quite a bit about from, um, from folks that are, that are using

**[16:43](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1003s)** the, the Gemini APIs pretty regularly, if you turn on URL context, um, you can do things like add URLs. So I'm going to pull in a URL for a blog post about Gemma 4, um, which was released just recently last week after the model's training data cut off.

**[17:01](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1021s)** Um, I'm going to pull in, uh, you know, a blog post about Genie 3, um, also after the model's training data cut off. Um, and I could say something to the effect of compare and contrast, um, uh, Genie 3 and Gemma 4.

**[17:18](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1038s)** Um, tell me, uh, how they're similar, uh, different, or completely unrelated. Um, and they're mostly completely unrelated, but we'll see what the model thinks. Um, hit, uh, maybe turn on medium for the thinking level, um, and then hit Run.

**[17:37](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1057s)** And what we should also see is that the model is able to give its output, but cite each one of the sources that it's using in order to make its assumptions.

**[17:47](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1067s)** Um, so you can see the different sources down at the bottom, um, the two URLs that I had used. You can use, uh, you know, many, many more than just two.

**[17:57](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1077s)** Um, but it cites each one of the, the sources in line as it's making assessments along the way. Um, and so you can use publicly available information, and then there are also tools within Vertex that allow you to do retrieval on custom, um, custom documents that are internal only, um, without necessarily having to set up a vector

**[18:18](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1098s)** database for, for retrieval. And again, if you click Get code, it gives you all of the code that you would need to replicate what you're, what you're doing in the, uh, in the AI Studio interface.

**[18:35](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1115s)** Cool. So we've talked about, uh, we've talked about the Gemini 3.1 series of models. Um, you can also use, uh, you can also use 3.1 Pro Preview, which is our largest, uh, model series.

**[18:49](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1129s)** It's also our most expensive. Our, our, kind of, uh, by virtue of being larger, it's also a little bit slower. Um, Gemini 3 Flash is kind of the workhorse.

**[18:59](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1139s)** It's the, the model that we see most commonly used in production, and then Gemini 3.1 Flash Lite is also gaining traction, especially for people who are using Gemini 2.0 Flash or 2.5 Flash.

**[19:11](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1151s)** Um, and then for our Gemini Live series, how many people have seen or heard of Gemini Live before?

**[19:20](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1160s)** Cool. Couple of hands. Like, thank you, thank you DeepMinders for, uh, for, uh, like, uh, you know, like, paying, uh, uh, like, uh, paying attention and also for using the models.

**[19:34](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1174s)** Um, Gemini Live, it gives you the ability to share your screen, share a video feed, share audio with a model, and have a conversation with it dynamically, um, including things like adding custom function calls, um, generating automatic function responses, and then also doing things like grounding with Google Search.

**[19:52](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1192s)** Um, so I can turn on grounding with Google Search again, um, just as a tool that the model can call. Um, and then I can give the model access to my screen to help me either navigate a, an app, um, to help me answer questions about what it sees, um, and to do that in a broad variety

**[20:10](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1210s)** of languages, accents, et cetera. Um, so as an example, I can start screen sharing.

**[20:24](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1224s)** And s- Hey there, Gemini. Uh, can you tell me what you see on the screen?

**[20:30](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1230s)** I see a Google search for Lego bricks and pieces. There are tons of images of colorful Lego bricks, sets, and bulk collections from various websites. On the right, there's a larger image featuring close-ups of red, yellow, blue, and green bricks.

**[20:45](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1245s)** Are you looking for something specific on this page?

**[20:48](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1248s)** And do any of y'all, does anybody in the room speak a language that is not English?

**[20:54](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1254s)** Yep. Guillaume, like, you would n- you would not, uh, like, you would- I see ... you would not be a reliable narrator. Like, but at least, like, last night, we tried this, and one of our colleagues yelled out, "Yes," uh, very confidently, um, a language that they do not speak.

**[21:09](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1269s)** And so we did not have anybody to verify. But, uh, I saw a couple of hands on the front row. What, what languages do y'all speak? Italian. Italian? Okay.

**[21:17](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1277s)** So I'm going to... Are you okay with verifying if the model is, is, like, saying true things in Italian? Okay. Cool, cool. Thank you for being our fact-checker. Hey, Gemini, uh, could you tell me what you, uh, could you tell me what you said again, just tell me in Italian?

**[21:34](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1294s)** And then also, could you tell me what the weather is like in London today, also in Italian?

**[21:40](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1300s)** Certo. Per quanto riguarda i risultati della tua ricerca, vedo tantissime immagini di mattoncini Lego colorati, set e collezioni sfuse. C'è anche un'immagine più grande con mattoncini rossi, gialli, blu e verdi.

**[21:54](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1314s)** Per quanto riguarda il meteo, a Londra oggi è previsto un tempo nuvoloso con possibilità di pioggia. Ti serve qualche altra informazione?

**[22:03](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1323s)** Correct. It was good? Excellent. Yeah. Very cool. Um, and so, so you can, uh, you can ask for different languages. You can also say, "Hey, Gemini, can you tell me a poem about what you see on the screen?

**[22:16](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1336s)** But could you, uh, could you tell me it using a Texan accent?"

**[22:22](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1342s)** Well, howdy there. Let me take a gander at this here screen. I see piles of Lego bricks, a colorful commotion. [laughs] Like a tiny town fixing to rise from a plastic ocean. [laughs]

**[22:35](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1355s)** Red and yellow, blue and green, in batches big and small. Ready to build a castle tall- [laughs] ... or maybe just a wall. Folks wanna buy 'em, sell 'em, trade 'em, from all over the place.

**[22:47](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1367s)** To put a smile, I reckon, on a little builder's face. Anything else you need help with, partner?

**[22:52](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1372s)** Hmm. That's giving me flashbacks to my hometown. But, um, but, uh, you can change, uh, you can change all of this dynamically just, uh, by asking naturally within the flow of conversation.

**[23:04](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1384s)** Um, so you could imagine practically a scenario, like perhaps you have, um, an entryway in a bank, um, and there's some sort of a screen. Somebody comes in, starts speaking in Spanish, or starts speaking in their, uh, you know, the language that they feel most confident in, and the model's able to dynamically respond and answer their questions

**[23:22](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1402s)** in a language that's familiar to them. Um, or you could, uh, kind of specify within system instructions, um, what the, uh, what language, dialect, accent, style you might want the model to adopt.

**[23:38](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1418s)** Um, so if you only want the model to respond in a specific language or a specific style or with a specific tone, um, strongly, strongly recommend, uh, modifying the system instructions.

**[23:48](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1428s)** And same as always, if I click Get code, you see all of the code that you would need to use to replicate the experiment that you did, um, within the UI.

**[23:57](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1437s)** Um, so you can see the, the media resolution settings, um, the settings for compression, um, and all of that kind of, uh, kind of incorporated in naturally. Um, I can also do things like share video feeds, so...

**[24:15](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1455s)** Hey there, Gemini. Uh, how many fingers am I holding up?

**[24:19](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1459s)** You're holding up two fingers.

**[24:22](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1462s)** What about now?

**[24:25](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1465s)** That's a thumbs up.

**[24:29](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1469s)** And so, uh, so big, big, uh, kind of, uh, spectrum of things that you can accomplish with Gemini Live. And a- again, just a very, very low price point compared to other solutions that make you kind of stitch together the speech-to-text LLM understanding and text-to-speech pipeline with all of the video content inputs and outputs all by yourself.

**[24:51](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1491s)** Um, we have another feature, uh... Like, I, I always feel like, um, whenever I'm describing AI Studio, I'm just like, "And also, and also, and also you can do all these other things."

**[25:03](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1503s)** Um, we have another feature called Build, which if you've played with v0.dev or Lovable feels very similar. Um, it gives you the option to, to kind of create and deploy, um, and to share, um, a whole spectrum of apps.

**[25:19](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1519s)** And now we have even added support for things like databases and authentication. Um, so you can add a database. You can add, um, login with Google. You can add custom API keys, um, that are all kind of kept secure for you.

**[25:35](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1535s)** Um, and you can also, uh, of course, create and edit existing apps. Um, so you saw a little while ago, uh, some examples using, um, using music, uh, um, from, uh, from Lyria 3, which is exciting.

**[25:50](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1550s)** Guillaume, who created the Lyria Studio a- app is in the, is in the back today, um, and is, uh... Like, these are all really, really fascinating to play with if you haven't had a chance to experiment with some of the generative media models.

**[26:05](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1565s)** Um, you can see some of the examples with Nano Banana 2 as well, um, and also with MediaPipe. So as an example, if I click on this app, um, you can, uh, see that it's requesting camera access.

**[26:18](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1578s)** This is a game that's taking in, um, kind of the, the location of my hand, so I can grab, uh, grab and kind of, uh... We can all find out that I play this game really badly.

**[26:31](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1591s)** Um, but you can, uh, sort of play, um, the, uh, the game and then also inspect all of the code that's used to create the app itself. Um, but for the purposes of this, I'm going to just show you how you can get started with creating an app from scratch just based on anything that you could possibly

**[26:50](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1610s)** imagine. Um, so and I'm going to use database and authentication, um, so, so we can, uh, so we can sort of, uh, add f- uh, Firestore and authorize it, um, sort of the Google login with Firebase.

**[27:06](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1626s)** And I will click this little speech-to-text microphone that we have here. So, uh, it's easier than me typing out all of the details. Um, but as an example,

**[27:18](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1638s)** uh, create an app that allows me to upload, uh, uh, to upload a picture of a bookshelf. Um, the bookshelf, uh, should have a lot of books in kind of profile view, so we can see all of the spines and maybe some information about, um, the titles of the books, uh, the authors' names, et cetera.

**[27:41](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1661s)** But the app should use Google Search Grounding to add more information. So what we should get is, like, the author name, um, the, the title name, a description of the book, kind of what the, the category of the book might be.

**[27:55](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1675s)** Um, and it should, uh, the app should ask the user to log in, um, with their Google login. It should save all of that information for the user, um, to, uh, to a database.

**[28:09](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1689s)** Um, and, uh, you know, we should be able to, to have that persist. So it's, it's basically like you take a picture of your bookshelf, um, and it automatically catalogs all of your books for you,

**[28:24](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1704s)** which is a lot. Like, that, uh, that in theory would've been a startup, you know, three, four years ago. Um, but, uh, this looks reasonably correct, um, so I'm going to go ahead and click Build.

**[28:37](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1717s)** Um, and what's happening behind the scenes is you can see Gemini 3.1 Pro Preview kicks in. Um, it starts thinking and planning about what would be needed in order to create this app.

**[28:47](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1727s)** Since it's doing a lot, standing up a database, like thinking about authentication, it's gonna take a while, and while it is, um, we're going to be, uh, kind of going to, uh, going to show another couple of demos, um, so, uh, so we can let the, let the model cook in the background.

**[29:04](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1744s)** Um, and then if it needs to, if it needs me to take any actions, there will also be, like, a little ping, um, so we can, we can hear it in the background, um, just in case, uh, just in case along the way.

**[29:17](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1757s)** Um, so I am going to minimize this a little bit, um, and I'm going to pull up my, uh, pull up my other browser window. Um, and we're gonna take a look at Project Genie.

**[29:30](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1770s)** Um, so how many people have heard of Genie before? Yep. Excellent. So all of the hands in the back row, thank you. And then, uh, also, uh, also a few folks, uh, here in the audience as well.

**[29:43](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1783s)** Um, Genie 3 is DeepMind's model for generating new worlds. So you can describe a kind of a scene, um, describe a character, and then actively experience it, uh, with each frame generated dynamically.

**[30:00](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1800s)** No physics engine behind the scenes, no Unity, no Unreal Engine, just each frame generated dynamically pixel by pixel. You can navigate it using the arrow keys off to the left, so the, um, the WASD keys, um, within the, the Genie app.

**[30:16](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1816s)** Um, and you can also change the video perspective using the arrow keys, uh, do things like click the space bar. Um, but it's everything from this, like, volcanic landscape where you're navigating with, uh, with kind of a, a rover- Um, to things like navigating a watery landscape on a jet ski, and you can see that if you

**[30:35](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1835s)** hit one of these lights, um, uh, it actually responds as if there was some sort of a physics engine based on its, uh, training data and other information [chime] that it's seen along the way.

**[30:45](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1845s)** Um, it also sounds like, uh, AI Studio might have done something, so we'll take a look at that in just a second, too. Um, and then, uh, you can also see things like hurricanes and what it would be like to experience a hurricane in Florida.

**[31:00](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1860s)** Um, a jellyfish, you know, and these thermal underwater, um, situations. Um, just really wild and very magical sorts of experiences, anything you could, uh, anything you could create. Um, so let's take a look at what AI Studio is asking me for.

**[31:16](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1876s)** So it wants me to enable the Firebase database, um, and it looks like it's setting that up, so that seems good. Um, like it's on track. Um, and I'm going to head over to Project Genie, and we're going to explore and create a world, um, if I could sign in.

**[31:45](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1905s)** We're very big on security. For good reason.

**[31:51](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1911s)** Yeah. Then, uh, so we have the, uh, we have the option to create an environment, to create a character, and since I am feeling homesick after hearing that, like, Texas twang about, uh, uh, about the poem for L- Lego bricks, I'm going to say, um,

**[32:16](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1936s)** uh, Big Bend National Park, uh, in Texas, um, in the middle of the summer. Um, sun shining in the sky, um, but all of the, uh, rock formations are made out of Lego bricks, um, and the, uh, the

**[32:41](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1961s)** sky has a rainbow, um, a quadruple rainbow. Um, why not? And that, uh, that I can guarantee you is, is not, like, a, a situation, um, that, that exists in actual Texas.

**[32:59](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1979s)** Um, uh, uh, ground is, uh, sandy and dusty. Um, and then maybe the character is, um,

**[33:10](https://www.youtube.com/watch?v=G_bHFmEAarM&t=1990s)** uh... What would be a good idea for a character? Um, ostrich with a rocket blaster, um, and goggles.

**[33:26](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2006s)** Maybe make it pink. So pink ostrich. Uh, cool. I don't think Texas has ever had that. So, uh, we'll see, we'll see what gets, uh, what gets created. Behind the scenes, Genie 3 is actually a composition of models, so it's not just one model.

**[33:43](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2023s)** It's, uh, Nano Banana, Veo, um, Gemini to help with prompting all kind of stitched together, along with some really, really interesting approaches towards distributed systems and compute. Oh my gosh, this is amazing.

**[33:57](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2037s)** Um, like, I immediately want a YouTube video about this guy. Also, we see some Lego brick rock formations, so let's create this world. Um, and then what we should be able to do is navigate through it, again, using the arrow keys, uh, the arrow keys to change the visualization and the views, and the WASD keys, um, to

**[34:17](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2057s)** navigate the, the little dude around the world. Um, um, so, so we've got, uh, we've got the, the, um, like, a couple little options for the ostriches, um, each one moving.

**[34:32](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2072s)** Um, so you can see that it's also seems to have given him, like, very, very muscular arms. Like, maybe, maybe it, uh, wants the, the ostrich to, um, uh, to, to kind of, uh, be a, um, like a military, a military grade fighter.

**[34:53](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2093s)** Um, but you can see it, you can see it walking around, um, navigating the Lego bricks. And then if I turn around, um, let me see if I can find my way out of this rock formation.

**[35:06](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2106s)** Um, you can even have it investigate some of the, some of the scenes. So we've got the, the rainbows. Um, if I'm remembering correctly, if you walk towards this canyon, there should be a river at the bottom, so we can try to make him jump into the canyon.

**[35:22](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2122s)** Um, but, uh, but all of this is kind of captured, again, just dynamically, um, by the, uh, by the Genie 3, by the Genie 3 model harness itself. Um, so come on.

**[35:36](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2136s)** Oh, no, I didn't make it in time. Um, but it's, it's really interesting to, to see some of the things that you can build. One of our colleagues, um, [REDACTED:username] on Twitter, so [REDACTED:username], um, uh, uh, created a game where you're a fish and you have to escape a kitchen, and you're just, like, bouncing along as a

**[35:57](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2157s)** fish, uh, you know, trying to, trying to get out, um, before it's dinner time. Um, so it's, uh, really, really cool to, to be able to see some of these things in action.

**[36:08](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2168s)** Um, Genie 3 is not currently available as an API just yet, um, but the team is, uh, you know, actively thinking about a trusted tester program. Um, and today you can access Genie 3 through a, an Ultra subscription, um, though the Ultra subscription is only available with Genie in a, in a select number of countries.

**[36:29](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2189s)** So I strongly recommend, um, taking a look at that.

**[36:34](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2194s)** Yep, question.

**[36:35](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2195s)** From my understanding... Very cool, but this is like a video model essentially that it does render to the, uh, um, frames. Like, it, it's not like a 3D mesh-

**[36:49](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2209s)** No

**[36:49](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2209s)** ... or anything like that.

**[36:50](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2210s)** No, it-

**[36:51](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2211s)** So you cannot ingest this to, like, um, Unity game engines?

**[36:54](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2214s)** No, you would not be able to create the 3D game meshes or pull them, uh, pull, like, this ostrich dude in as an asset for a game. It is just the pixels.

**[37:04](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2224s)** Um, so we have seen people, um, couple together things like the, the images that are generated with Nano Banana and, and kind of use additional techniques to turn them into 3D assets.

**[37:16](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2236s)** Um, but, uh, but that does require additional work. This isn't automatically creating the 3D assets for the games themselves. Yeah. But it's a, it's a really, really good question.

**[37:27](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2247s)** There are some other companies, um, there are some other companies that are taking different approaches for world model building. So Fei-Fei Li's company, as an example, at World Labs, uh, is taking a, a different approach towards building out these, uh, these environments that do incorporate more of kind of like the Unity, Unreal Engine style asset generation.

**[37:49](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2269s)** Um, but, but I think it's, uh, longer term, um, as all of the models seem to converge on many input modalities, many output modalities, um, we'll probably see all of that kind of converge as well.

**[38:01](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2281s)** Um, and so I, I wouldn't be surprised if in the future there would be an opportunity to have, like, video as an ingested thing for a model and then 3D world, or, like, the code for it produced externally.

**[38:14](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2294s)** Yeah. Especially given that with Gemini today, you can already, um, kind of give it, uh, give it an image and then say, "Please create, like, an SVG of this image."

**[38:25](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2305s)** Um, and it can do it pretty well, which actually might be a fun demo. So, like... But one I've never tried before. So, like, let's see, let's see if it actually works, um, and hopefully is not just me, um, pretending that it does.

**[38:38](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2318s)** Uh, so but what you can do is if we... Making sure I'm still sharing my screen. Cool. Um-

**[38:45](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2325s)** By the time doing, uh, uh, riding bicycles and things-

**[38:48](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2328s)** Uh, well, y- so but that, but that benchmark has gotten saturated, right? Like, the, so, so, uh, I'll take the Lego bricks, uh, the Lego bricks photo that we had just used, um, and say something like, "Create an SVG, um, of this image."

**[39:08](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2348s)** Um, "SVG representation of this image," which is a very, very simplistic prompt. I could probably get a lot better, um, I could probably get a lot better results by asking Gemini to expand upon this prompt, um, as opposed to, uh, as opposed to me just kind of, like, spitballing a really, really simple one.

**[39:27](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2367s)** Um, so if we don't get great results, we'll ask Gemini to rewrite our prompt to, um, to improve it. And so we can see the, the thinking kick in.

**[39:36](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2376s)** One of my most favorite hackathon projects ever, um, uh, they, uh, created, uh, they used Nano Banana actually to take an input image and then to show step by step how you would be, uh, how you would draw it, um, um, with the, the different, the different stroke marks along the way.

**[39:57](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2397s)** Um, but we can see that it's thinking through the perspective. Um, it's defining the bricks. It's thinking about the dimensions of the bricks. It's calculating a grid, defining some colors.

**[40:09](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2409s)** Since I turned on the thinking level to be high for the Gemini 3.1 Pro model, um, it's doing an awful, awful lot of thinking about, uh, simulating the, the rotations and the transformations.

**[40:23](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2423s)** Um, we can see, see that happen along the way. It also sounds like AI Studio, um, has an update, um, for the bookshelf cataloger. So let's take a look at that while the SVG is generated.

**[40:37](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2437s)** Um, uh, Firebase terms accepted. Uh, let's retry,

**[40:44](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2444s)** um, to see, to see what it's doing. And it looks like it was able to create some code for the TypeScript, the CSS, et cetera. I wonder if because I started using Gemini 3.1 Pro in a different tab, um, maybe it got a little bit tired.

**[41:03](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2463s)** But we'll see. Um, I also really, really love that you can experiment with the generative media models in AI Studio. So if you were here for the earlier session, um, you saw Guillaume share a lot about Lyria, about, uh, our, our Nano Banana models, about Veo 3.1 Lite.

**[41:24](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2484s)** Uh, and so as an example, with Nano Banana 2, um, you also have the option to do things like image search grounding. So you can turn on image search, and it will kind of reverse the image search and bring back, um, things that are, that are tightly aligned, um, with what you're asking for.

**[41:42](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2502s)** So as an example, I could add sample media for this, um, like, this cute little dog. Um, maybe sample media for, um...

**[41:56](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2516s)** Let's see. Sample media for... Hey there. Greetings.

**[42:01](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2521s)** Sorry.

**[42:02](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2522s)** Welcome. Like, the, uh, uh, sample media for, um, maybe this, uh, outside, uh, this very, very nature-friendly, um, location, and then say something like, "Show me the dog in the middle of the natural park, um, with a can of Celsius," um,

**[42:27](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2547s)** which if you have never had Celsius, like, bless your heart. Like, that seems like a great life. Um, Celsius is, like, a notoriously, uh, a notoriously disgusting, or at least from my perspective it's pretty disgusting, um, uh, but very popular at hackathons, caffeinated beverages that tastes, um, that, that tastes a little bit like battery acid.

**[42:51](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2571s)** Um, at least to me. Like, I'm sure it tastes delicious to, to many other folks. Um, it's also very low calorie, so, so it's, uh, it's a little bit like a Red Bull alternative.

**[43:01](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2581s)** But I've given it a picture of a dog, the picture of this natural scene. I've turned on r- a reverse image search, um, so it should be able to pull in details about what a Celsius can might look like.

**[43:12](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2592s)** Um, and it's thinking through the assignment. It's got my little dog in the natural scene with a can of Celsius. Um, and you can also, if you hover over the token consumption, see that, uh, in comparison to the Nano Banana, um, the, the kind of pro model or pro tier model, um, it's much, much more cost-effective than,

**[43:34](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2614s)** uh, than previous iterations. So, uh, if you're, if you're interested in using the Nano Banana series, Nano Banana 2 is a good one to get started. And just as always, if you click Get Code, um, it gives you the code that you would need to, uh, to replicate whatever you just did in the AI Studio UI, just

**[43:54](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2634s)** using TypeScript or Python or whatever it might be.

**[43:57](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2637s)** Just switch off thinking if you need it fast.

**[44:00](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2640s)** This is true. Like, the... If you, if you want the, uh... Just as, as always, if you, uh, change the thinking settings to be minimal or low, um, the model will give you a response much more quickly.

**[44:12](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2652s)** Whereas if you ask it to think, it will spend, um, a lot of time generating tokens for planning and for reasoning about the task that you've described.

**[44:22](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2662s)** Cool. And so let's go back to this SVG representation. It looks like we've got a first pass. Um, so I'm going to copy. Um, I'm going to go to an SVG visualizer, um, just an online one, um, and then paste in that.

**[44:39](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2679s)** And it looks like we've got our Lego bricks. They're a little bit distorted, um, but they, but they look pretty reasonable, honestly. Um, and then the, as a reminder, the, the picture that we were trying to replicate is this one, and it was able to get all of the different kinds of Lego bricks, just not in the

**[44:56](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2696s)** right configuration setting. Um, so it's really, really cool to see, um, that you can kind of pull in an image, um, and then with, uh, a... This was a very, very simple prompt, but with a, a much more detailed prompt, you would probably be able to, to get a much better representation.

**[45:16](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2716s)** I'm also curious, like, if I turn on code execution, um, like, I wonder if it would be able to have, um, uh... I wonder if it would be able to invoke code execution as a tool call in order to do that more effectively.

**[45:32](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2732s)** Um, and so we'll see that, we'll see that in a second. Um,

**[45:39](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2739s)** so it does look like it was able to, uh, it does look like it was able to pull in an appropriate library to, to think through the, um, to think through the process of generating, um, generating SVGs,

**[45:55](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2755s)** or an SVG for the image. And it's even doing the segmentation. This is very cool. Um,

**[46:07](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2767s)** and for folks who came in a little bit, a little bit later, code execution is a tool, um, automatically invokable via the API that'll, gives Gemini the option to, to kind of create a sandboxed Python environment with a whole bunch of data science libraries pre-installed, and it can invoke those as kind of sub-tools, um, within the environment.

**[46:30](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2790s)** Wow. Awesome. Very, very cool. So, uh, we're also still, uh, building out the, the, uh, the bookshelf visualizer. It looks like it's creating the, the Firebase blueprint, um, uh, as well as some of the rules.

**[46:47](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2807s)** And so if we go back to code, we can see all of this, um, getting generated along the way. Um, another thing that I, I strongly, strongly recommend folks take a look at if you've, uh, if you have interest, is our video generation c- uh, series.

**[47:05](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2825s)** So, um, we have a new model called Veo 3.1 Lite that also gives you the option to create, um, really, really nice stock footage backed with audio, um, as well as, uh, as well as basically anything that you would be using the, the larger tier series of Veo to do, um, just with the, the m- model itself.

**[47:29](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2849s)** Um, so as an example, uh, let's go to, uh, let's go to Gemini and ask it to help us generate a prompt. Um, I'm just going to, to turn on thinking to be low, um, and say something like, "Create a prompt for a video generation model, um, to generate stock footage, uh, for a vegan

**[47:54](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2874s)** basketball themed, uh, food truck. Uh, uh, make sure that the food options are Warriors, uh, themed," um, which is, uh, uh, which is a San Francisco, which is a San Francisco team.

**[48:14](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2894s)** And then hit Run. And then what we're going to do is we're going to take this output prompt, um, and then put it in, uh, put it in Veo 3.1 Lite.

**[48:35](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2915s)** Hit Run. You can see that the output resolution is set to 720p. You have a couple of different options for output resolution, not 4K, um, which is something that, uh, that you would need to use kind of a higher tier video generation model for.

**[48:51](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2931s)** You can also specify different aspect ratios, so 16 by 9 or 9 by 16 if you want more of a mobile app experience. And you can also, uh, sort of configure the video duration.

**[49:03](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2943s)** So if you want eight seconds versus if you want, um, you know, something a little bit more concise, like four or six seconds, um, you can pull that in.

**[49:12](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2952s)** Um, as well as, uh, uh, this is a paid tier model, so you would have to attach an API key in order to use it. Um, the handy thing, or another handy thing about AI Studio is that if you expand the settings off to the left, um, you can see there's a section called Get API key.

**[49:31](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2971s)** Um, and if you click Get API key, you can create, um, you can create one that's acceptable for free tier use, just out of the box without having to...

**[49:40](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2980s)** Oh my gosh, Chef Curry. This is amazing. Chef Curry. Uh, ah. [upbeat music]

**[49:49](https://www.youtube.com/watch?v=G_bHFmEAarM&t=2989s)** Splash Brothers. And that does look like tofu, like tofu barbacoa with kale and with avocado and with edamame. Like, I would... Oh my gosh. I love this.

**[50:04](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3004s)** Ah. No kidding. Like, as-- And I am absolutely going to send this to somebody I know, because their dream is to start, like, a vegan basketball food truck. Um, the, uh, as well as, like, a custom vegan nut butter business, which I think would be a really...

**[50:19](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3019s)** Like, apparently nut butters have, like, a 50 to 60% margin. Um, so if any of us need, like, a, a hobby plan, uh, like maybe, maybe cultivating some of these culinary hobbies is a good, is a good one to take.

**[50:34](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3034s)** Um, the-- Another thing that I, I want to make sure to mention, we talked about it a little bit, is, and, uh, we have Ian from the Gemma team also available in the back.

**[50:45](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3045s)** Um, he'll come... He'll be coming back, uh, later this afternoon to discuss as well. Um, but we just recently released our Gemma 4 series of models, which are extremely, extremely powerful.

**[50:57](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3057s)** Um, so they're, they're able to punch far above their weight, um, in terms of the, the parameter size and the compute footprint associated. But they're, uh, but you can use them via the APIs in AI Studio as well for free.

**[51:12](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3072s)** Um, so if you, if you want to be able to test out the Gemma series of models, you can have this kind of try before you buy experience within AI Studio, um, before downloading them to your own infrastructure.

**[51:24](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3084s)** Or if you don't necessarily have a spare GPU at home, um, hiding out in your closet, uh, you can just kind of, uh, you can ping it through the AI Studio interface as well.

**[51:36](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3096s)** Um, and if you click, um, I'm gonna, uh, do another, another prompt, um, and then pull in just, uh, pull in just an example image. Um, the, the Gemma 4 models also support multimodal understanding, so they can analyze audio or video or images.

**[51:57](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3117s)** You can say something like, um, "Generate a brief description, um, of this image."

**[52:05](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3125s)** Turn thinking level to minimal. And then the, the Gemma models are, are pretty fast as well. Um, so if you, if you need a lighter weight model accessible via an API that you can work with for free, or if you need a model that you can download, use on your own infrastructure, fine-tune and run for free with

**[52:26](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3146s)** an Apache 2 license, um, the Gemma 4 models are an incredible option for you to try.

**[52:33](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3153s)** Um, they also run on mobile devices for the smallest versions. So you can have one locally downloaded to your Pixel. Um, the next series of Pixels, uh, like Pixel 10, should have Gemma already added to it.

**[52:48](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3168s)** Um, and then Chrome as a browser is also incorporating the Gemma models.

**[52:55](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3175s)** Cool. So we've, uh, seen the Vegan Warrior food truck. We've seen Genie 3. We've seen our open model family. Um, some, uh, some Lego bricks and pieces. Um, it looks like the, the AI Studio app is still cooking a little bit.

**[53:11](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3191s)** Um, and, uh, one of the other things, one of the other things that was mentioned was, um, one of the other things that was mentioned was, uh, the Lyria model, um, which is also available via AI Studio.

**[53:28](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3208s)** Um, so if we go to audio, uh, you can see a couple of different models that are available to try via API. So Lyria 3 Pro Preview, Lyria 3 Clip Preview.

**[53:41](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3221s)** Um, so as an example, uh, if I click on this guy, um, you can see the, the kind of some of the, the automatic templates that you can use with it.

**[53:52](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3232s)** So acoustic folk, um, '90s alt rock, et cetera. But I really, really love this app that Guillaume built, um, which you can find in the gallery and can also remix to your heart's content, and it incorporates, uh, different sound configurations.

**[54:10](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3250s)** Um, so if we preview this guy, uh, you can see an option to create your own sound. So a clip, um, maybe electronic, uh, danceable, um, uh, vegan food truck, uh, vegan basketball food truck,

**[54:30](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3270s)** um, and Legos. Uh, and then, uh, we talked about Italian. What language do you speak, sir, in the front row? Oh, me? Yep. Spanish. Spanish? Excellent. Uh, Spanish. Um, uh, lyrics in Spanish.

**[54:48](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3288s)** Um, and then create. And we should see the, the clip start synthesizing. Um, it looks-- That does look pretty, pretty Spanish. Um, and we'll see, we'll see what it means for electronic and...

**[55:06](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3306s)** Oh my gosh, that's amazing. That is so cool. Um. [singing]

**[55:11](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3311s)** En el food truck vegano, la fiesta empezó. Con mi equipo de basket, qué buen sazón. Piezas de Lego de todos los colores. Construyendo un mundo de sabores. Baila con el ritmo de la capital.

**[55:30](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3330s)** Goza una energía monumental. Es la fiesta vegana. La fiesta vegana. ¡Vamos!

**[55:40](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3340s)** This is good. This is-

**[55:42](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3342s)** Advertising agency

**[55:43](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3343s)** ... you know, like, it's s- [laughs] So, well, so, so we've got a video for it. We've got, uh, we've got a theme song for it. Like, clearly this is something that we should all be, like, uh, like our post-ASI plan is now, like, we're gonna start a vegan food truck that's basketball themed and Legos.

**[56:01](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3361s)** Um, but this is, uh, this is our Lyria 3 model. Um, uh, we had a session, a great session about generated media just before this, um, led by Guillaume.

**[56:12](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3372s)** Um, so if you missed it, uh, it should be recorded, and you can watch it, you can watch it afterwards, and then we'll also be talking a little bit about it in the workshop later this afternoon.

**[56:22](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3382s)** Um, but again, all of the code is kind of available for the app, so you can experiment with it and test it out. Um, and then we'll also take a look at the...

**[56:30](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3390s)** Oh, cool. So it looks like our bookshelf cataloger is done. Um, I'm going to go ahead and sign in with Google. Um, so it should ask me to log in with my personal Gmail account.

**[56:42](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3402s)** Um, we're gonna continue. So it's signed in as me, which is great. Um, we're gonna upload a photo, so I'm going to find a bookshelf, um, with books on it.

**[56:57](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3417s)** Like, a smaller one to make it a little bit easier.

**[57:05](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3425s)** Let's go with I've Tried. So we'll see what this one looks like. Yep. So this one has some, uh, this one has some, like, handwritten style text that I wanna see if the, the model will be able to pick up on.

**[57:21](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3441s)** And also, you can't really see some of the, some of the author names, so I wanna see if it'll be able to, um, sort of figure out what the, what the book title is, even though it can't see everything on the spines.

**[57:35](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3455s)** Um, I'm going to upload this photo that we just downloaded.

**[57:41](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3461s)** And it shows the latest upload. It's figuring out the book details, and it's adding all of them. So it's, it's figured out the, the different kinds of books, the, the name of the authors, um, the, the descriptions of the books.

**[57:58](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3478s)** Um, and then if I sign out and sign back in again,

**[58:05](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3485s)** it should be able to also persist. Yep, so it persists all of the books that I had on my shelf. Um, and then if I wanted to share it with all of y'all,

**[58:15](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3495s)** um, uh, and copy the link, um, uh, make public.

**[58:22](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3502s)** So public, anybody can access. Um, if anybody wanted to, uh, like, QR code generator.

**[58:35](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3515s)** Um, yeah, if anybody wanted to try out this, uh, this bookshelf, um, app themselves, you can access it by, uh, by trying out the QR code there, um, and going to it.

**[58:48](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3528s)** Um, which is pretty wild, right? Like, it's also a one-button click deploy to deploy to Cloud Run. Um, though, uh, like, in the interest of not burning up my quota too awful much, uh, like, that is, uh, I will refrain from doing it for this app in particular.

**[59:06](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3546s)** Um, but those are, those are most of the things that I, that I wanted to show. Um, so let me go back to the slides again. I hate slides.

**[59:17](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3557s)** Like, I'm pretty allergic to them. Um, we'll see, uh, we'll see how this works.

**[59:25](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3565s)** Um, so we've talked about Lyria. Um, another thing that you can use, the Gemini Live model, so that real-time interaction model that we were just, uh, that we were just playing around with, is in robotics.

**[59:39](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3579s)** So this is a robot called Pupper. Um, it is completely, uh, like, open sourced. You can 3D print all of the parts. It's running Raspberry Pi. All of the software is open sourced.

**[59:52](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3592s)** But it's using the Gemini models behind the scenes for things like object detection and, and, um, to, to be able to, to respond to its environment. You can also run Gemini Live p- uh, with the Pupper.

**[1:00:04](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3604s)** Um, you can use it to, to kind of flexibly tell the robot, um, what to do, and the, the way to orchestrate this isn't having Gemini Live, um, control the robotic actions.

**[1:00:16](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3616s)** You would have it kind of build the plan and then invoke models that might be local on the robot in order to, to do things like, um, pick up specific items.

**[1:00:26](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3626s)** But you can use Gemini to build the plan to, to accomplish those tasks. Um, and then also things like augmented reality. Gemini Live is great at giving directions, at kind of responding to things that it sees, at describing, you know, how to do math that might be on a whiteboard, um, and even, uh, you know, enabling things

**[1:00:47](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3647s)** like, um, real-time transcription of, uh, you know, if somebody's speaking to you in Chinese, being able to, to transcribe just in English, um, what the, what the person is saying.

**[1:00:59](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3659s)** Um, so lots of really, really cool things are capable, um, with these multimodal systems. Um, and with that, uh, it feels like a good place to stop, to ask for questions, um, and to also, I know I'm the only thing standing in between all of us and lunch.

**[1:01:18](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3678s)** Like hopefully, hopefully get us all, uh, to the cafeteria or the, the session with the food a little bit early. Um, does anybody have any questions? Did anybody learn anything new?

**[1:01:31](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3691s)** Um, cool, cool. Yeah?

**[1:01:37](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3697s)** Are there any plans to use some sort of native app for the Google AI tools or something like, like Codex for-

**[1:01:43](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3703s)** So, so yes. Uh, there, there, uh, not, not so much a co- Codex, but there, but there is, uh, there is a plan, um, to have an AI Studio app, which Logan has alluded to, um, at least a few times on Twitter.

**[1:02:00](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3720s)** Um, so stay tuned. Um, stay tuned. Uh, it, it should be, it should be interesting to see, um, uh, and the, the team's very excited.

**[1:02:14](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3734s)** Yeah. Excellent, and you can also use the Gemini APIs with, um, all of the things that you know and love, like OpenClaw. Um, uh, we have a colleague, Ali, who is very emotionally invested in his Telegram plus Gemini setup, um, and uses it all the time to, uh, to invoke, uh, like workspace actions and to, uh, and

**[1:02:36](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3756s)** coupled with Google Search. Um, so definitely, uh, especially given the free tier for the Gemma models and for some of our Gemini models, um, Gemini plus OpenClaw is a, is a good path forward.

**[1:02:52](https://www.youtube.com/watch?v=G_bHFmEAarM&t=3772s)** Cool. Excellent. Well, thank y'all all for coming. Thank y'all for being early as well, and then hope to see you tomorrow and later this afternoon. [audience applauding] [upbeat music]
