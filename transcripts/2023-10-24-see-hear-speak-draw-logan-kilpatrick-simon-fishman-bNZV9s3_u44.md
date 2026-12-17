---
title: "See, Hear, Speak, Draw: Logan Kilpatrick & Simón Fishman"
video_id: "bNZV9s3_u44"
url: "https://www.youtube.com/watch?v=bNZV9s3_u44"
upload_date: "2023-10-24"
date_precision: "exact"
duration: "18:43"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3526
---

# See, Hear, Speak, Draw: Logan Kilpatrick & Simón Fishman

[Watch on YouTube](https://www.youtube.com/watch?v=bNZV9s3_u44) · uploaded 2023-10-24 · 18:43 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/bNZV9s3_u44-see-hear-speak-draw))

## Transcript

**[00:00](https://www.youtube.com/watch?v=bNZV9s3_u44&t=0s)** [upbeat music] So you can think of OpenAI as a, as a product and research company.

**[00:17](https://www.youtube.com/watch?v=bNZV9s3_u44&t=17s)** Uh, eh, we build awesome models and then we think about what are some of the best ways to apply them to solve the biggest problems that humanity faces. And so there's this, uh, deployment pipeline.

**[00:29](https://www.youtube.com/watch?v=bNZV9s3_u44&t=29s)** Logan and I sit at the end of this deployment pipeline. We work with, uh, people in the real world that are using OpenAI's models. We spend our time thinking about what are some of the best ways to use our models, what are some of the hardest problems that haven't been solved yet, and how can we apply, uh,

**[00:45](https://www.youtube.com/watch?v=bNZV9s3_u44&t=45s)** OpenAI technology to solve these? Um, I'm on the Applied team, and I'm a engineer.

**[00:51](https://www.youtube.com/watch?v=bNZV9s3_u44&t=51s)** Yeah. And my name's Logan Kilpatrick, and I do developer relations stuff, so helping people build fun and exciting, uh, products and services using our, using our API.

**[01:05](https://www.youtube.com/watch?v=bNZV9s3_u44&t=65s)** So yeah, folks saw from the title of the talk, uh, we'll, we'll talk about multimodal stuff, but I think it's important to start off with, with where we are today.

**[01:14](https://www.youtube.com/watch?v=bNZV9s3_u44&t=74s)** And I think, you know, as, as we all know, people who have been building in the AI space for the last six, 12, 18 months, um, 2023 has really been the year of chatbots.

**[01:22](https://www.youtube.com/watch?v=bNZV9s3_u44&t=82s)** And I think it's, uh, it's been incredible to see how much people have actually been able to do, how much value you can create in the world with, like, just a simple chatbot.

**[01:31](https://www.youtube.com/watch?v=bNZV9s3_u44&t=91s)** Um, and it's, i- it still blows my mind to think about how rudimentary these systems are and how much more value that's gonna be created, um, in the next year, in the next decade.

**[01:41](https://www.youtube.com/watch?v=bNZV9s3_u44&t=101s)** Um, and that's why I'm excited for 2024, which I think is, is really gonna be the... I don't know if I can trademark this, but the year of multimodal models.

**[01:49](https://www.youtube.com/watch?v=bNZV9s3_u44&t=109s)** Um, it's a tongue twister, but also- [laughs] ... hopefully the domain is available, yearofmultimodals.com. Um- [laughs] No, don't, don't buy it if it's available. [laughs] [laughs] Uh, yeah, so I'm, I'm excited. We-- OpenAI has a ton of multimodal capabilities that are, that are in the works.

**[02:05](https://www.youtube.com/watch?v=bNZV9s3_u44&t=125s)** Um, some folks might have already tried some of these in ChatGPT in the iOS app or the, the web app today, things like, uh, vision, taking in images, describing them.

**[02:13](https://www.youtube.com/watch?v=bNZV9s3_u44&t=133s)** Um, we'll, we'll show that later on. Um, also the ability to generate images. We've had this historically with, with DALL·E 2, but, uh, DALL·E 3 really... If, if folks have tried it, it, it takes things to the next level, so excited to, to show some of that today as well.

**[02:29](https://www.youtube.com/watch?v=bNZV9s3_u44&t=149s)** Cool. So if you, if you think of, uh, the way that multimodal capabilities are working right now, eh, it's a little bit of a, of a setup of islands where we have DALL·E that takes texts and generates images.

**[02:43](https://www.youtube.com/watch?v=bNZV9s3_u44&t=163s)** We have Whisper that takes an audio and gen- generates text transcripts. Uh, we have a GPT-V with vision capabilities, GPT-4 with Vision capabilities that takes images and text and can reason over both at the same time.

**[02:56](https://www.youtube.com/watch?v=bNZV9s3_u44&t=176s)** Um, but right now these, these are all very disparate things. Uh, eh, however, you can think of text as a connective tissue between all of these models. Eh, and there's a lot of interesting things that, that, uh, we can build right now, uh, eh, using that paradigm.

**[03:16](https://www.youtube.com/watch?v=bNZV9s3_u44&t=196s)** But what we're actually really excited for is, uh, a future in which there's unity between all these modalities and, eh... And this is where we're going. This is not where we're today.

**[03:28](https://www.youtube.com/watch?v=bNZV9s3_u44&t=208s)** Uh, but you can, you can think of models in the same way that, like, GPT can consume, uh, images and text simultaneously. Uh, maybe in the future we'll consume even more modalities and we'll output even more modalities and we'll be able to reason about them in the, at the same time.

**[03:41](https://www.youtube.com/watch?v=bNZV9s3_u44&t=221s)** However, we're not there yet. And so, uh, today Logan and I are gonna show you just, like, some, some, uh, architecture patterns and some ways in which you can, uh, mimic this kind of situation with what we have available today, eh, and, and, and some of the patterns that you can start to think about as we move

**[03:59](https://www.youtube.com/watch?v=bNZV9s3_u44&t=239s)** towards this future in which models can, eh, reason way beyond text.

**[04:05](https://www.youtube.com/watch?v=bNZV9s3_u44&t=245s)** As Simón and I were, were making these demos today, um, waiting till the, the last minute as, as always, it, it was really interesting to see that, like, really much of the work of making multimodal systems today is, like, how do you hook everything up together and connect the different modalities?

**[04:20](https://www.youtube.com/watch?v=bNZV9s3_u44&t=260s)** And again, as Simón said, using text as sort of the, the bridge between different modalities. Um, but it, it's gonna be super interesting to see, like, how much developer efficiency gains there are when you no longer have to do that and you really just have, like, a single model that can do text in, text out, video at

**[04:34](https://www.youtube.com/watch?v=bNZV9s3_u44&t=274s)** some point, you know, speech in, speech out at some point. Um, so it'll be super cool to, to see when that's possible and, uh, make, make, making demos even, uh, even easier and simpler.

**[04:45](https://www.youtube.com/watch?v=bNZV9s3_u44&t=285s)** Cool. All right. Well, uh, we'll show you guys two demos today. Uh, a- and we'll talk about, like, some, some high-level ideas and some high-level concepts. Uh, and hopefully at the end of it you'll, you'll be inspired to think about, like, well, what are some of the things that, uh, maybe you're not able to build today, but

**[05:00](https://www.youtube.com/watch?v=bNZV9s3_u44&t=300s)** you'll be able to build, uh, six months, a year from now, eh, and how you should start thinking about your products, uh, um, uh, as they are able to incorporate more, uh, modalities.

**[05:11](https://www.youtube.com/watch?v=bNZV9s3_u44&t=311s)** Cool. So on to demo number one. Uh, this is a, it's a, it's a very, very simple DALL·E Vision loop. Um-

**[05:22](https://www.youtube.com/watch?v=bNZV9s3_u44&t=322s)** Yeah

**[05:22](https://www.youtube.com/watch?v=bNZV9s3_u44&t=322s)** ... do you wanna walk us through?

**[05:22](https://www.youtube.com/watch?v=bNZV9s3_u44&t=322s)** So yeah, [laughs] sorry. Um, excited to, to look at this demo. So Simón will, will pull up the demo, and I'll, I'll sort of just walk through. But the basic idea is let's take a real image.

**[05:32](https://www.youtube.com/watch?v=bNZV9s3_u44&t=332s)** Um, let's use GPT-V, um, or GPT-4 with, with image inputs to essentially create a nice human, uh, readable, understandable description of that image. Um, and then we'll put that into DALL·E 3 and actually go and generate a synthetic version of that image.

**[05:48](https://www.youtube.com/watch?v=bNZV9s3_u44&t=348s)** Um, so this whole pipeline takes a little bit to run because, uh, it's not a production, um, system at the moment. Uh, but the nice part is, uh, we've got a couple of examples ready and we can...

**[06:01](https://www.youtube.com/watch?v=bNZV9s3_u44&t=361s)** You wanna kick one off live as well? [laughs] We can-

**[06:03](https://www.youtube.com/watch?v=bNZV9s3_u44&t=363s)** Cool. Okay

**[06:04](https://www.youtube.com/watch?v=bNZV9s3_u44&t=364s)** ... let it run in the background. [laughs]

**[06:05](https://www.youtube.com/watch?v=bNZV9s3_u44&t=365s)** So very, very-- this is a, a fun, simple idea. But, uh, the, this is a, a photo that I took in the lobby downstairs, uh, just when you walk into the, the hotel.

**[06:16](https://www.youtube.com/watch?v=bNZV9s3_u44&t=376s)** Uh, there are these, uh, kind of like, uh, Halloween-themed painted ladies. Um, uh, and so what we did here is that we asked, uh, GPT-4 with Vision to describe this image in detail Uh, and then we asked it to, uh, generate, uh, a description for DALL·E to, uh, generate a new image based on this.

**[06:36](https://www.youtube.com/watch?v=bNZV9s3_u44&t=396s)** Um, uh, you can see it, it does an okay job. Here's a description of the image. Here's a prompt it uses. Uh, it, it picks up on a lot of details like the, the RIP in the tombstone and the all dogs, uh, welcome, uh, thing here, and then it generates a whole new image.

**[06:52](https://www.youtube.com/watch?v=bNZV9s3_u44&t=412s)** But there's a lot of details that are off, you know? Like, the, the, um, the marble is black and the, uh, the spiders are white. Eh, and so what we do next is that we pass the-

**[07:05](https://www.youtube.com/watch?v=bNZV9s3_u44&t=425s)** It's close.

**[07:05](https://www.youtube.com/watch?v=bNZV9s3_u44&t=425s)** Yeah, it's close enough.

**[07:06](https://www.youtube.com/watch?v=bNZV9s3_u44&t=426s)** It's close. [laughs]

**[07:06](https://www.youtube.com/watch?v=bNZV9s3_u44&t=426s)** Uh, [laughs] but we give the two images to the GPT with Vision again, um, and we ask it to compare them, uh, and see what are some of the differences.

**[07:15](https://www.youtube.com/watch?v=bNZV9s3_u44&t=435s)** And, uh, it, it picks up on a lot of the, the different details. And then we ask it to create a new, a new image based on these, uh, differences, and it goes ahead.

**[07:25](https://www.youtube.com/watch?v=bNZV9s3_u44&t=445s)** New image. You see. [laughs] [laughs] Uh, all the black marble is gone. The spider is now larger [laughs] and black. [laughs] Uh, but you know, it, it, it matches them closely. And I think this, this is just to illustrate.

**[07:38](https://www.youtube.com/watch?v=bNZV9s3_u44&t=458s)** I think there's a long way to go, but this is to illustrate the idea that there are plenty of tasks that we do right now in AI where we, we

**[07:47](https://www.youtube.com/watch?v=bNZV9s3_u44&t=467s)** need the human in the loop to be able to evaluate a visual output that a model produces, compare it with something else, then, like, iterate on the instructions, pass that again to another model.

**[07:56](https://www.youtube.com/watch?v=bNZV9s3_u44&t=476s)** And so th- that, that's a pipeline where we, like, thought that humans were very essential and that we're probably gonna continue to be essential for some time. And now that's something that, uh, the models can do by themselves.

**[08:05](https://www.youtube.com/watch?v=bNZV9s3_u44&t=485s)** Um, a- and there's a couple of, uh, of, uh, interesting, uh,

**[08:09](https://www.youtube.com/watch?v=bNZV9s3_u44&t=489s)** uh, patterns here, I think. I think one of them is describing images. That's powerful because now you have an image. Y- now you have text, and you can reason about that text.

**[08:16](https://www.youtube.com/watch?v=bNZV9s3_u44&t=496s)** You can do a lot of things with that text. But another really powerful element is, like, uh, comparing images, um, uh, and, and, and spotting differences, uh, like having, like, a final destination that you want to get to and, like, a current destination.

**[08:29](https://www.youtube.com/watch?v=bNZV9s3_u44&t=509s)** And, uh, a- and that pattern of comparing things, you can apply to a lot of things. So imagine, uh, talking now. We're, we're-- Logan and I were just chatting about, like, some other, like, ways that you can apply this and, and, and, uh, Logan's idea was imagine you are, uh, curating, uh, your room and you're, you just

**[08:43](https://www.youtube.com/watch?v=bNZV9s3_u44&t=523s)** moved to a new place. Uh, and you're on Instagram, and you find some images of, like, a vibe that you like and, and like, maybe some object. And, and then you can grab that image.

**[08:52](https://www.youtube.com/watch?v=bNZV9s3_u44&t=532s)** You can give that to GPT-4 with Vision, and you can tell it, like, "Okay, now, like, like, crawl through Amazon and find, like, all the lamps that match this vibe that I want for my room."

**[09:01](https://www.youtube.com/watch?v=bNZV9s3_u44&t=541s)** Um-

**[09:02](https://www.youtube.com/watch?v=bNZV9s3_u44&t=542s)** I want this so badly.

**[09:03](https://www.youtube.com/watch?v=bNZV9s3_u44&t=543s)** Yeah.

**[09:03](https://www.youtube.com/watch?v=bNZV9s3_u44&t=543s)** This would be so cool.

**[09:03](https://www.youtube.com/watch?v=bNZV9s3_u44&t=543s)** And, and, and so [laughs]

**[09:04](https://www.youtube.com/watch?v=bNZV9s3_u44&t=544s)** I can't do interior design, so it's like I, I would love to be able to just be like, "Get me all the stuff that matches this specific vibe." It's, it's a, a hard problem right now.

**[09:12](https://www.youtube.com/watch?v=bNZV9s3_u44&t=552s)** Yeah. Um, and a couple-

**[09:14](https://www.youtube.com/watch?v=bNZV9s3_u44&t=554s)** Simón, can I make one other quick comment, which is just-

**[09:16](https://www.youtube.com/watch?v=bNZV9s3_u44&t=556s)** For sure

**[09:16](https://www.youtube.com/watch?v=bNZV9s3_u44&t=556s)** ... I, I think also, you know, folks were, were laughing, you know, in, in good jest when this, when this third image came up, came up. I think it's important to know that there's, there's, like, no prompt engineering or anything like that that's happening.

**[09:27](https://www.youtube.com/watch?v=bNZV9s3_u44&t=567s)** This is, like, the, the rawest output that you can get. This is a, a one-hour demo version. So people can, uh, will hopefully go wild with this once it's available through the API and, like, ideally get much better results than, than we're seeing today.

**[09:40](https://www.youtube.com/watch?v=bNZV9s3_u44&t=580s)** Um, yeah.

**[09:41](https://www.youtube.com/watch?v=bNZV9s3_u44&t=581s)** Yeah.

**[09:41](https://www.youtube.com/watch?v=bNZV9s3_u44&t=581s)** Probably using a bunch of techniques that other people talked about at the conference so far.

**[09:44](https://www.youtube.com/watch?v=bNZV9s3_u44&t=584s)** Right.

**[09:44](https://www.youtube.com/watch?v=bNZV9s3_u44&t=584s)** So this is the, the very basic version of, of this demo.

**[09:48](https://www.youtube.com/watch?v=bNZV9s3_u44&t=588s)** Yeah. And, and we wanted to keep it simple and minimal just to illustrate the, the, the power of the models. This is as raw as you can get when it comes to the models.

**[09:56](https://www.youtube.com/watch?v=bNZV9s3_u44&t=596s)** The, like, there is almost all the completion output is going straight into the model, and, and I think there's, like, 50 lines of code. So, like, the majority of the power lifting is being done by the models here.

**[10:06](https://www.youtube.com/watch?v=bNZV9s3_u44&t=606s)** Um, um, another quick example that I'll show you guys, and then I'll try to do one live, uh, which will probably, uh, be tragic. But, uh, [laughs]

**[10:17](https://www.youtube.com/watch?v=bNZV9s3_u44&t=617s)** um, so this is, this is the backstage right here. [laughs] [laughs]

**[10:22](https://www.youtube.com/watch?v=bNZV9s3_u44&t=622s)** Uh, uh, I just took this photo right before walking on stage. Uh, uh, you can see that, uh, GPT with Vision does a really good job actually of describing that.

**[10:30](https://www.youtube.com/watch?v=bNZV9s3_u44&t=630s)** Uh, the, there's the monitors, and there's boxes, and there's cables, and there's whatnot. Uh, uh, and then this is the image that DALL·E generates, DALL·E 3. Uh, so you can see blue carpet, cables, boxes, all the elements.

**[10:44](https://www.youtube.com/watch?v=bNZV9s3_u44&t=644s)** And then it goes on to spot the differences, and it notices, for example, that in this image, there are all these vertical lights that are not present in the first image.

**[10:52](https://www.youtube.com/watch?v=bNZV9s3_u44&t=652s)** It says that here. Uh, lighting. Like, all this, like, vertical lights on the walls and ceilings which adds... Uh, but then it rewrites the prompt, and it gets rid of all the vertical lights. [laughs] [laughs]

**[11:05](https://www.youtube.com/watch?v=bNZV9s3_u44&t=665s)** And it g- and it, and it adds the, uh, the curtain in the back, which wasn't present here but is present in the, the black curtain here. Um, so little, l- just little interesting things.

**[11:14](https://www.youtube.com/watch?v=bNZV9s3_u44&t=674s)** It's still a long way to go, but, like, uh, this, this new, this whole new... This opens a whole new box of interaction patterns, the, the, the fact that now you can reason visually.

**[11:22](https://www.youtube.com/watch?v=bNZV9s3_u44&t=682s)** Um, cool. And, and let's give a shot to, uh, a live example. So this, uh, this was a, a trail run that I did over the weekend, uh, up in [REDACTED:location].

**[11:34](https://www.youtube.com/watch?v=bNZV9s3_u44&t=694s)** Um, and so I'm just gonna do it from scratch. Um,

**[11:41](https://www.youtube.com/watch?v=bNZV9s3_u44&t=701s)** hope that it works. [laughs]

**[11:45](https://www.youtube.com/watch?v=bNZV9s3_u44&t=705s)** If you wanna go to another-

**[11:46](https://www.youtube.com/watch?v=bNZV9s3_u44&t=706s)** There you go. [laughs] Uh, cool. So the image depicts a, a serene and picturesque woodland setting. Uh, the focus of the image is a wooden boardwalk or a footbridge that winds through the dense forest.

**[11:59](https://www.youtube.com/watch?v=bNZV9s3_u44&t=719s)** Uh, very detailed description. Light filters through the trees. [laughs] Uh, and I'm just passing that raw just straight to DALL·E.

**[12:10](https://www.youtube.com/watch?v=bNZV9s3_u44&t=730s)** Yeah. And if, if folks have seen what happens in the, the DALL·E, uh, mode in the ChatGPT iOS app, for example, it's actually doing a little bit. I, I don't, uh, know off the top of my head, like, what the prompt is for that, but it's, it's doing some amount of prompt engineering.

**[12:25](https://www.youtube.com/watch?v=bNZV9s3_u44&t=745s)** Like, if folks have actually tried to use, like, our Labs product before to make DALL·E images, you have to do that prompt engineering yourself. Um, and I think that's been one of the limitations.

**[12:34](https://www.youtube.com/watch?v=bNZV9s3_u44&t=754s)** Like, if people used Midjourney or, or other, um- Other image models in the past, like it's just kind of hard to make good prompts that work well for these systems, so it's nice that the, uh, the model can, can take a stab at doing it for you.

**[12:51](https://www.youtube.com/watch?v=bNZV9s3_u44&t=771s)** It's telling us a lot of how the, the second image is a lot more beautiful and more detailed [laughs] [laughs] Which checks out. [applause]

**[13:10](https://www.youtube.com/watch?v=bNZV9s3_u44&t=790s)** It's, it's also interesting to see, uh, just for folks to, to think about. It's interesting to see that like it's still of these, um, image models, like the main limitation as we're seeing-

**[13:20](https://www.youtube.com/watch?v=bNZV9s3_u44&t=800s)** I know

**[13:20](https://www.youtube.com/watch?v=bNZV9s3_u44&t=800s)** ... this demo in real time is actually- [laughs]

**[13:24](https://www.youtube.com/watch?v=bNZV9s3_u44&t=804s)** No. [laughs] [laughs] Of course. [laughs] [applause] Here you go.

**[13:33](https://www.youtube.com/watch?v=bNZV9s3_u44&t=813s)** We're going back to the slides. Next... Go back a slide to where we have, you know, the time.

**[13:37](https://www.youtube.com/watch?v=bNZV9s3_u44&t=817s)** All right. I'm gonna leave it running, and then at, at the end if we, if we have time it'll probably work the second round because-

**[13:43](https://www.youtube.com/watch?v=bNZV9s3_u44&t=823s)** It worked the three times before this [laughs]

**[13:46](https://www.youtube.com/watch?v=bNZV9s3_u44&t=826s)** Um, cool. Okay. For the second demo, um, uh, we're gonna take it a little bit further, and we're gonna do something, uh, w- with video. Uh, and the idea here is that there's a lot of video summarization demos out there that we've seen.

**[14:06](https://www.youtube.com/watch?v=bNZV9s3_u44&t=846s)** Uh, the majority of them just take a transcript and then, uh, ask GPT-4 to summarize this transcript. However, videos have a lot of, uh, information in them that is conveyed visually.

**[14:16](https://www.youtube.com/watch?v=bNZV9s3_u44&t=856s)** And so, uh, what we're doing here is that we're taking frames from the video, um, and then we're asking GPT-4 with Vision to describe all the frames, and then we are asking Whisper to transcribe the video.

**[14:29](https://www.youtube.com/watch?v=bNZV9s3_u44&t=869s)** And now we have this long textual representation of the video that not only includes all the audio information, but also includes visual information from the video. And then we're doing some exciting like mixes on that, uh, that Logan will tell you about.

**[14:42](https://www.youtube.com/watch?v=bNZV9s3_u44&t=882s)** Yeah. I'm ready for the next slide. Um, yeah, so for, for this demo we're literally just taking the GPT-4 introduction, uh, video folks have seen on YouTube. It's a good video if you haven't seen it before.

**[14:55](https://www.youtube.com/watch?v=bNZV9s3_u44&t=895s)** Um, so taking the video raw from YouTube. Go to the next slide. Uh, taking the video raw from YouTube, again, like Simón said, cutting up those, uh, the different frames from the video, putting those into, to GPT-4 with image input, getting the summaries which you can see, and I know it's really hard.

**[15:12](https://www.youtube.com/watch?v=bNZV9s3_u44&t=912s)** Um, but literally just like actually saying what's... Th- these are simple images, so it's easy to capture the, the depth of what's shown here. Um, taking those images and then going to the next piece which is essentially a big, another, another wonderful J- DALL·E image, but a big description of, uh, of the transcript and then all of

**[15:34](https://www.youtube.com/watch?v=bNZV9s3_u44&t=934s)** the image... Essentially like image embeddings is the, is the easiest way of thinking about it. So if you wanna actually see the results of this, QR code bottom right-hand corner is real.

**[15:44](https://www.youtube.com/watch?v=bNZV9s3_u44&t=944s)** Um, you can scan it and see the resulting article. It's, it's pretty- [laughs] [laughs]

**[15:52](https://www.youtube.com/watch?v=bNZV9s3_u44&t=952s)** It's pretty good. Um, it does a good job, and I think for, for me, you know, why this is exciting is 'cause you can sort of capture the, again, capture the depth of, uh, of what happens in a video.

**[16:04](https://www.youtube.com/watch?v=bNZV9s3_u44&t=964s)** So a DALL·E image to start, and then a bunch of actual frames that like match up with the contextual representation of what's being talked about in the blog post.

**[16:13](https://www.youtube.com/watch?v=bNZV9s3_u44&t=973s)** Um, and again, there's no hand... I, I couldn't open source the code 'cause it has a bunch of unreleased APIs, but no, no sort of magic behind the scenes stuff that's happening.

**[16:24](https://www.youtube.com/watch?v=bNZV9s3_u44&t=984s)** This is like a raw, crappy prompt, um, to generate this, uh, this blog post. Which I think is, again, I think it's really cool and, um, takes videos and, and makes them more accessible in, in the, in the text form.

**[16:38](https://www.youtube.com/watch?v=bNZV9s3_u44&t=998s)** So I like it.

**[16:39](https://www.youtube.com/watch?v=bNZV9s3_u44&t=999s)** Cool. Let's see if this finished. No.

**[16:46](https://www.youtube.com/watch?v=bNZV9s3_u44&t=1006s)** Oh. [laughs]

**[16:47](https://www.youtube.com/watch?v=bNZV9s3_u44&t=1007s)** Oh, well. Um... [laughs] Cool.

**[16:55](https://www.youtube.com/watch?v=bNZV9s3_u44&t=1015s)** Can you bring it back a sec?

**[16:55](https://www.youtube.com/watch?v=bNZV9s3_u44&t=1015s)** Oh, yeah. Sure. Cool. [laughs] [laughs] Okay. Uh, so some, some, uh, concluding takeaways.

**[17:11](https://www.youtube.com/watch?v=bNZV9s3_u44&t=1031s)** Um, uh, start thinking multimodal. Uh, that's, that's something net new that's, that's happening these days and, and if you have any crazy ideas that you think, "Wow, it would be really cool if, if technology could do this," uh, we'll probably be able to get there and, and the products that you'll be able to build six months from

**[17:30](https://www.youtube.com/watch?v=bNZV9s3_u44&t=1050s)** now, a year from now are gonna be incredible. So start having this in mind as, as, as people who are building AI products and people who are building companies.

**[17:39](https://www.youtube.com/watch?v=bNZV9s3_u44&t=1059s)** Um, think of text as a, as a connecting tissue right now. Uh, and, and I think this is a very powerful concept, and that's gonna continue to be the case for the near future.

**[17:49](https://www.youtube.com/watch?v=bNZV9s3_u44&t=1069s)** Uh, uh, and there are many powerful patterns that are yet to be explored when it comes to multimodal stuff, especially when it comes to, to, uh, doing things with images.

**[17:57](https://www.youtube.com/watch?v=bNZV9s3_u44&t=1077s)** Uh, so really excited to, uh, soon get this in the hands of all of you guys and, and to see what you all build with this. I think it's, uh, it's really exciting, uh, to see, uh, AI start to venture into the visual world.

**[18:12](https://www.youtube.com/watch?v=bNZV9s3_u44&t=1092s)** Yeah, agents with image input is gonna be sick. I can't wait.

**[18:15](https://www.youtube.com/watch?v=bNZV9s3_u44&t=1095s)** Yeah.

**[18:15](https://www.youtube.com/watch?v=bNZV9s3_u44&t=1095s)** I feel like so much of the internet is, requires that. Yeah, and we're excited. I think there's, there's a lot of stuff that's gonna happen in the, in the near future and, um, I think it's cool to be able to hopefully get a glimpse of, of what some of those use cases look like.

**[18:27](https://www.youtube.com/watch?v=bNZV9s3_u44&t=1107s)** So anything else you wanna say, Simón?

**[18:30](https://www.youtube.com/watch?v=bNZV9s3_u44&t=1110s)** No, that's good.

**[18:31](https://www.youtube.com/watch?v=bNZV9s3_u44&t=1111s)** All right.

**[18:31](https://www.youtube.com/watch?v=bNZV9s3_u44&t=1111s)** Yeah.

**[18:31](https://www.youtube.com/watch?v=bNZV9s3_u44&t=1111s)** This was wonderful. Thank you all. [applause]

**[18:33](https://www.youtube.com/watch?v=bNZV9s3_u44&t=1113s)** Thank you all. [upbeat music]
