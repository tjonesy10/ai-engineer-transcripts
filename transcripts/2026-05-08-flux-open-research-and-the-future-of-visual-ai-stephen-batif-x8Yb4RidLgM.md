---
title: "FLUX, Open Research, and the Future of Visual AI — Stephen Batifol, Black Forest Labs"
video_id: "x8Yb4RidLgM"
url: "https://www.youtube.com/watch?v=x8Yb4RidLgM"
upload_date: "2026-05-08"
date_precision: "exact"
duration: "22:32"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4229
---

# FLUX, Open Research, and the Future of Visual AI — Stephen Batifol, Black Forest Labs

[Watch on YouTube](https://www.youtube.com/watch?v=x8Yb4RidLgM) · uploaded 2026-05-08 · 22:32 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/x8Yb4RidLgM-black-forest-labs-flux-open-research-future))

## Transcript

**[00:00](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=0s)** [upbeat music] Thank you for coming today.

**[00:16](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=16s)** I really appreciate it. Uh, thank you for coming to this talk, which is Black Forest Labs, FLUX open research and the future of visual AI. I'm gonna start quickly with a quick intro of myself.

**[00:27](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=27s)** Uh, I'm Stephen Bat-Batifol, sorry. I'm a developer relation engineers at BFL. And I wanna start with two questions. First, who here knows about BFL? Raise your hand.

**[00:39](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=39s)** Okay. Who here knows FLUX? Okay. About the same people, actually. Uh, but for the people that don't know BFL, I have a quick intro, so you're not lost. But BFL at G- at a glance, we are the team behind Stable Diffusion, Latent Diffusion and the FLUX models as well.

**[00:57](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=57s)** Our team has more than two hundred thousand academic citations. And we don't only build models, we actually al- also work with enterprises and customers with them. So some of our customers are Microsoft, Adobe, Canva, Mistral, and many more.

**[01:14](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=74s)** And the way we started is we started in August twenty twenty-four with FLUX.1. FLUX.1 was the first breakthrough, you know. That was the model that was the big competitor to Stable Diffusion back then, and that was really the breakthrough where people were like, "Oh, this is a really cool model."

**[01:30](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=90s)** We released it in open source in the first place. So really that was the one that was text-to-image only and you could run it on your laptop. That was a game changer as well.

**[01:41](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=101s)** And the anatomy was really good in comparison to the other models and especially in comparison to other models that were way bigger. So this is where we really had a breakthrough and Clem from Hugging Face actually gave us a shout-out back then.

**[01:54](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=114s)** This is fairly old, but FLUX was actually the model that was the most liked on Hugging Face back then. This is not true anymore, uh, but back then that was really the thing and that was really good and really big actually for a company that was, you know, coming out of nowhere and just released this model.

**[02:11](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=131s)** We then released FLUX Kontext, which was the first open source editing model in the world that was like the combination of text-to-image and image editing as well. This one, now what I'm showing you here, what I'm showing you here, you know, it's obvious because now we have editing models everywhere.

**[02:27](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=147s)** But back then there was a big breakthrough where you could do both text-to-image and image editing at the same time. If I have an example here, we have this input image and then you remove the snowflake from the face.

**[02:39](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=159s)** You know, you can see you have the character consistency. But you can also then move this person to be in Freiburg, which is where our headquarter is. You know, she's chilling, uh, taking a selfie in the streets of Freiburg and then you can, you know, do some local editing where you can change the background to be snowy

**[02:55](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=175s)** and then you also have snow on her face and everything. It was also the model that was really one of the fastest back then. You know, if you remember, this is the time where you had the first GPT image where it would take like forty, fifty seconds to generate or edit images.

**[03:09](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=189s)** Whereas Kontext, if I remember correctly, was like seven to eight seconds.

**[03:14](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=194s)** It was also really useful to tell stories. I've seen a lot of use cases from our partners, from our customers, where they would start with an input image and then create a storyboard like we see here.

**[03:25](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=205s)** We have the famous seagull here, you know, which has the VR headsets, drinking a beer in a bar. But then you can actually create other things. They can have a friend that is joining and that is then drinking with them.

**[03:36](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=216s)** Now, you know, I guess they got a bit tipsy and they're wearing hats in the bar. Then they're going outside and then, you know, this is a story you could create.

**[03:44](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=224s)** And that was really useful actually for video model or for animation models. You know, you would give those images as input frames or as end frames and then the video model could then create different content.

**[03:58](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=238s)** In November, we released FLUX.2, which is our steps towards what we call visual intelligence. FLUX.2 was, uh, as our base, still our base, our best model, sorry. Um, those are samples which I don't know if you can see clearly, but in my opinion they are like really amazing samples and it's impossible to basically tell they are AI

**[04:18](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=258s)** generated. If you look at the hands, if you look at the veins, if you look, you know, at the bracelets of the person on the left, there's personally no way that I would tell it's AI generated.

**[04:29](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=269s)** Same for the turtles you see on the right side. Same for the dog or cat actually that is in the bath. That would be very, very hard to get the sample like this, um, but those are AI generated.

**[04:42](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=282s)** And then you have more as well. So it's not only the people or animals. You know, you could do like some proper product photography. You can see it with a waffle here on the bottom right or you can make some very cute images like this person, you know, on the left that is riding, driving the moped with

**[04:56](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=296s)** some balloons. And this is what we released in November. But it's not only an image generation, it's also an image editing model at the same time. Um, you can see on the left we have six images that we give to the model and my prompt was literally like create an outfit with those images and then the model

**[05:16](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=316s)** is intelligent enough to actually, you know, make things that make sense. Like the jacket, you know, is worn properly. Same for the tie. And on the right side it's a bit more of a simple use case where you have the sofa and then you have to imagine, you know, maybe you are an e-commerce website or you're a

**[05:34](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=334s)** sofa maker and then you want to people to imagine, you know, what it looks like in your flat or what it really would look like if you were to buy it.

**[05:42](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=342s)** And those use cases are really, really important and those are like the main use cases we have currently for FLUX.2. But it also takes you up to ten images simultaneously, so you can really edit a lot of images at the same time and then you can create magic things.

**[05:57](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=357s)** It's very good at character, product and style consistency.

**[06:03](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=363s)** And what I wanna make clear is that BFL as a company and as a research lab, our first operating principle is to release state-of-the-art models. This is what we wanna focus on.

**[06:14](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=374s)** This is what we wanna do as a company. You know, we wanna raise the bar on quality with every release we do. So we did it in the past, you know, with FLUX.1 when it came out.

**[06:24](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=384s)** We did it with Kontext. Uh, FLUX.2 was our best image model to date. It's the first one we released that was actually multi-reference as well. It was state-of-the-art in the open source world.

**[06:34](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=394s)** It was state-of-the-art for text-to-image and image editing. In January, we released FLUX.2 Klein, which is a step towards, like, interactive editing and interactive generation. It generates and edits images in less than a second.

**[06:50](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=410s)** I'll talk a bit more about it later on during the talk. But I think the fastest it can do, if I remember correctly, it's five hundred milliseconds for editing and three hundred milliseconds for generation.

**[07:00](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=420s)** So basically real time. But this is not it. We also have more things that are coming, and this is where I want to talk about today.

**[07:10](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=430s)** So I mentioned it, we are a research company first. We publish things in the open. We publish paper. We really wanna make sure that the field is moving forward with us, you know.

**[07:20](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=440s)** This is our big focus as well, so it's state-of-the-art model, publishing things in the open, and that's what we wanna do. But I want to first take a step back and tell you a bit, you know, about, like, how do you train models, and especially gener- um, models that are generating content, generating images and everything.

**[07:40](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=460s)** You know, when they generate things, when you train them, they actually don't understand what they're generating. You know, they don't understand that my glass here should be actually on this table.

**[07:50](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=470s)** I shouldn't go through it. Because you train them, you have images, and then, you know, you add some random noise to those images, and then you just try to denoise them.

**[07:59](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=479s)** That's what you do. That's what those models are doing. And when you denoise images, you never learn, you know, that my glass shouldn't go through here. You, like, never learn that, you know, you're sitting on a chair, you shouldn't go through it.

**[08:12](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=492s)** So what do you do is that you use-- you do what is called, like, representation alignment. So you use an external model that actually knows about this and that is an encoder, that is like an image encoder, that is teaching our model, "Hey, he is currently sitting on a chair.

**[08:28](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=508s)** He shouldn't go through it." And those models are external, and they are really, like, trained to segment images, whereas our models are trained to generate images or generate videos or generate audio.

**[08:40](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=520s)** And you try to align them to be on the same objective so that our generative model actually learns, "Okay, you shouldn't go through the chair. My glass should stay on this table."

**[08:50](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=530s)** And this is great because it really improves the way generative models are working. We can see here on the right, you know, it is seventy times faster to actually converge and to reduce the loss when you use this external alignment.

**[09:04](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=544s)** So you're like, "Okay, this is great." But as usual, if something is working well, there are also counterparts to it. So the first one is that you have a scaling ceiling.

**[09:16](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=556s)** You imagine you're working with a model that is external, that has been trained. It's a checkpoint. You're not changing it anymore. What if you train a new model and you have a generative model that you wanna scale up?

**[09:27](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=567s)** You're still, like, limited by this encoder that you have on the side, you know? You're never actually scaling up fully with it. Also, those are specialized in modalities. You have an encoder, for example, DINOv2, and the other one that I can't remember, uh, it's specialized in images only.

**[09:45](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=585s)** What if you want your model to generate images, audio, video and more? You would have to have encoders for all of those. And you can imagine then you would have like a very Frankenstein setup, you know, nothing would really make sense.

**[09:59](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=599s)** And the objectives also misalign, so I've shared it before. We wanna generate content. We wanna generate images or audio. The other one is here to segment things. So, like, they have different objectives, and you're trying to make them work together, and it works great, but it's also not perfect.

**[10:17](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=617s)** Here you see on the right side we have DINOv2 and DINOv3. DINOv3 is a better model technically per se than DINOv2. But when you train your model, actually getting worse performances.

**[10:29](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=629s)** You know, DINOv3 is here in right in red and green, and so you're getting worse performances. So you're like, "Okay, like, this is supposed to be a better model, and yet when I do train a model to generate things, then it gets worse."

**[10:43](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=643s)** And there's also, like, not really any rules as to why, you know, certain encoders should work or others shouldn't.

**[10:51](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=651s)** So how can we solve this? How can you teach, you know, a model representation directly without this external encoder? This is what we released about a month and a half ago now, which is a research paper.

**[11:04](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=664s)** You can read it. It's called SelfFlow. It's in the open. We released it to really make sure, you know, we're moving the field forward again, and it's not only us benefiting from it.

**[11:13](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=673s)** And it's basically a scalable approach to training multimodal generative models. So they use self-supervised learning, so you don't need any other models, you know, to train it. And I'm gonna try to go in tiny bit more details into it.

**[11:28](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=688s)** But we combine representation learning and generation in the same flow. And you see here on the left, you have videos, images, audio. You have different modalities.

**[11:40](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=700s)** What do you do when you usually train a model? You add some noise. You add some random noise. You try to denoise it, and then you align it with the encoder, you know.

**[11:48](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=708s)** How do we do it then? We actually add two different kind of noises that are both random, and they're both different. The first one we're adding is actually we're adding a lot of noise to the assets.

**[11:59](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=719s)** So this is the one you see at the top. And the other one we're adding, like, a low amount of noise. This is what you see at the bottom And the idea is that then we have two models that are actually working together.

**[12:11](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=731s)** We have the student one, which is always getting the images with the most noises and is trying to denoise them, and then the teacher one, which is basically a more stable version of the student's, is always getting the low, um, noises images.

**[12:26](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=746s)** And then the student one is actually trying to learn two things at the same time. It's trying to minimize the loss for the generation and the loss in representation.

**[12:36](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=756s)** And this is how then you actually work across different modalities. You know, this is then you only have one model, you don't have anything external. And if you actually scale up your model, then you're scaling up your student, you're scaling up your teacher, and you don't have to worry about the encoder that you have on the side

**[12:52](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=772s)** anymore. And this is where we're working on. This is something, you know, we are currently using for different models that we're training. Um, and this is, you know, where we believe the future is gonna be and to get rid of those encoders that we have.

**[13:08](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=788s)** We actually trained models. Uh, so those, disclaimer, those are research models. They're not meant to be released in production. Uh, but we released actually one model on all those modalities.

**[13:18](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=798s)** On the left, we're comparing flow matching, which is the usual way of training models, with ours. And you can see we are better in audio, so this is what you see in orange on the right side.

**[13:29](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=809s)** And then we're also better in images, so the dashed lines is the baseline, and then we are like the full line where we can see we are also better at images and also better at video.

**[13:40](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=820s)** So with this approach, without having the encoder and the external model that you may struggle with, you actually get better at every modality that you're training your model on.

**[13:50](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=830s)** It's also converging faster. You can see on the right, you know, the baseline is converging. It's actually hitting a plateau, whereas we are converging faster, and we're still, you know, decreasing the loss.

**[14:02](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=842s)** And I'm pretty sure that if we were to go towards two million steps, you know, the baseline would really plateau and then wouldn't really get any better, maybe actually get worse, whereas we would still go down in loss.

**[14:15](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=855s)** And this is the difference between the two. If you used FLUX in the past or if you used different models, you know, to generate, you may have noticed the text might not be perfect or, you know, things don't really make sense.

**[14:27](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=867s)** This is what you see at the top, where on the left it's like the future is FLUX. But you can see, you know, you have like some letters that are missing, or maybe you have two letters, like on worlds, for example, you have two Ls instead of one.

**[14:40](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=880s)** Whereas with this approach now, in the SelfFlow approach, you can see at the bottom everything makes sense. There's like-- They learn representation. You know, they learn that FLUX then for the letters should be like one next to the, to the other, and the same on the mirror, same on the tree.

**[14:55](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=895s)** And this is where we believe this is the future.

**[14:59](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=899s)** But on top of this, we can see some comparisons here. On the left is a baseline where, again, the letters are wrong, and on the right, you can see that the letters are correct.

**[15:10](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=910s)** Here is the same for the anatomy, where you see on the left, you know, you have like a face. It's looking a bit odd, let's put it that way.

**[15:17](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=917s)** And on the right, this is the one with SelfFlow. And again, this is not like a production model where, you know, you expect the face to be like perfect, but you can see that the anatomy is way better than what you have on the left.

**[15:30](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=930s)** But I wanna show you as well some different generation if it loads. Yes. Thank you. Uh, this is also possible...

**[15:39](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=939s)** This is also possible for video generation. So this is the same model that has been trained on images, now also can generate videos. On the left, you see the baseline.

**[15:49](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=949s)** It's a weird way to do a push-up, let's put it that way. Uh, whereas on the right, it's a perfect form. You know, the arms are correct, the hair as well is correct, and nothing is wrong in it.

**[15:59](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=959s)** And this is, you know, a way to actually fix all those artifacts that you may see usually in generations.

**[16:06](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=966s)** So same here for the birds. Oops, my bad. Yes. Thank you. Uh, it's the same here for the birds where...

**[16:15](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=975s)** Thank you. Where you see on the left side, you have the baseline. There's a lot of flickering. There's a lot of like, you know, weird things happening because the model was using this encoder or was trying to align things.

**[16:26](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=986s)** Whereas on the right side, with SelfFlow, it just does it perfectly and like the, the bird, you know, is walking on the floor, and there's no flickering or anything.

**[16:35](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=995s)** But it's not only about images or videos or audio. You train those jointly, so you can also actually generate things jointly. We have here an example of a video and audio sample where the idea is that we have someone that is saying hello from the Black Forest.

**[16:53](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1013s)** Uh, I will just play them, and you will hear the difference. Again, this is not a production-ready model, so it's not like perfect, but you can hear the difference, hopefully.

**[17:02](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1022s)** Hello from the Black Forest. Hello from the Black Forest. Hello from the Black Forest.

**[17:07](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1027s)** And so this one was the baseline where if you hear it correct-- if you try to pay attention to what he's saying, you hear like, "Hello from the Black Forest."

**[17:15](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1035s)** Ooh. There's a bit of like weird things at the end.

**[17:19](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1039s)** Hello from the Black Forest. Hello from the Black Forest.

**[17:22](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1042s)** Whereas on the right side, you can see, you know, the prompt is really just say, "Hello from the Black Forest," and then it ends here. And yeah, this is the same model that was trained on those images that we've seen before on video and on video and audio.

**[17:35](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1055s)** Hello from the Black Forest.

**[17:38](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1058s)** Thank you. But this is cool and this is great, but what if you could also teach robots on how to use this? This is also the same model. This one is trained on actions and not only on images, video or audio, so it can also predict actions.

**[17:54](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1074s)** And what I'm gonna show you now, it's a robot that is trying to pick up a can and make it closer to us.

**[18:01](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1081s)** On the left, this is a baseline. Again, you see some like flickering. You see like the, the arm is doing weird things. Whereas on the right, for the same amount of steps, you can see SelfFlow, the robot is picking up the can directly and like bringing it closer And this is where we're going as well as a

**[18:16](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1096s)** company. This is where we're really interested is, like, not only image generation or video, but it's also doing actions and doing more things towards physical AI.

**[18:26](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1106s)** And there's more. It's also how do we make our models faster because this is really important for us. This is a demo of Klein, which is, you know, like near real-time editing.

**[18:37](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1117s)** You see it on the right side. This is, you know, generated with Klein on Krea, where you see the edits. And this is not a video model, this is-- those are images that are always editing in real-time.

**[18:49](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1129s)** Not only they are faster, they're also actually at least on par or better than other models. And I'm almost out of time, or they added five minutes, so I don't know if I'm...

**[18:59](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1139s)** Okay, cool. So I'm not out of time, so I can chill. Uh, so yes, here on the left you can see, you know, we have Klein, uh, that is 4B and 9B that is compared to the other open source models.

**[19:10](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1150s)** So it's at least on par, while the latency, you know, it's like zero point five seconds, while Qwen is like around like fifteen seconds. You know? And if you are like on par and you're like way faster, then this is really, really good for us.

**[19:24](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1164s)** Same for image to image. You can see the editing for Klein 9B, we are at like a tiny bit more than zero point five seconds, whereas Qwen is still at around fifteen seconds.

**[19:34](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1174s)** And then same for multi-ref, you add it but we're still at less than a second, whereas Qwen is more towards the twenty seconds. And this is what is really, really important for us because you really want to actually generate things in real-time.

**[19:48](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1188s)** This is where we believe the road toward visual intelligence, this is where we're going as a company in the future. And why does it matter? 'Cause like I mentioned it, real-time generation.

**[19:59](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1199s)** So you can imagine you render mock-ups as fast as you think. You know, you don't have to wait, you don't have to wait like ten seconds, twenty, a minute or two.

**[20:08](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1208s)** You do things in real-time, and you can guide them in real-time. This is also where we're going. You can think, you know, interactive visual engines for gaming or films where you really render a movie as you prompt it.

**[20:21](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1221s)** On top of this, there's also world models. The idea of world models and behind it and why it matters for us, it's you train your models to understand and simulate geometry, the relationship and like different interaction of the world.

**[20:36](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1236s)** And you may be like, "Okay, that's cool from a research perspective. Why do we care?" The reason is robots. Uh, that's why we care. That's why, you know, robotics and automation, this is where we're taking BFL, and that's why we also wanna go towards world models, is to train agents in those generative world to scale self-driving and

**[20:55](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1255s)** automate every manufacturing. And I think that is it. Thank you very much. [audience applauding]

**[21:05](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1265s)** Do we take... Yeah, I think we can take questions.

**[21:09](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1269s)** Can you share something where you base your training off for the world models?

**[21:14](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1274s)** Uh, you mean the data?

**[21:15](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1275s)** Yes.

**[21:15](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1275s)** Can't really. Uh, this is trade secrets. I mean, data is very sensitive, as you can imagine, so I can't really share this. We're partnering with a lot of people though for it.

**[21:25](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1285s)** Uh, how do you store the state of the world in those action prediction models?

**[21:29](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1289s)** Mm-hmm. Well, this is-- What the model is learning is basically like those representation. You know, the model is learning that in itself as like the state and it has like some kind of memory, and this is, uh, the way we do it.

**[21:41](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1301s)** What is that some kind of memory? Is it like in the, in the context window or is it external and you gather it or-

**[21:47](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1307s)** No, it's... Yeah, it's the context window that you have. You know, you train and then you have the tokens and then they'd be like, "Oh look, I've moved. Here is where I should be then next."

**[21:55](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1315s)** And can you then run it for long or does it do some compaction?

**[22:00](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1320s)** Uh, define long. What do you call with long?

**[22:03](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1323s)** Uh, indefinitely.

**[22:05](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1325s)** Indefinitely? Uh, that I'm not sure. I mean, there's always gonna be a limit. Uh, so you may have, you know, like a sliding window. Um, but this is the way we show it.

**[22:15](https://www.youtube.com/watch?v=x8Yb4RidLgM&t=1335s)** Thank you. [upbeat music]
