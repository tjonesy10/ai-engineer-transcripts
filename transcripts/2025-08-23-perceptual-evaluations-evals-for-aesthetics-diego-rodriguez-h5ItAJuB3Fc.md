---
title: "Perceptual Evaluations: Evals for Aesthetics — Diego Rodriguez, Krea.ai"
video_id: "h5ItAJuB3Fc"
url: "https://www.youtube.com/watch?v=h5ItAJuB3Fc"
upload_date: "2025-08-23"
date_precision: "exact"
duration: "16:28"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2471
---

# Perceptual Evaluations: Evals for Aesthetics — Diego Rodriguez, Krea.ai

[Watch on YouTube](https://www.youtube.com/watch?v=h5ItAJuB3Fc) · uploaded 2025-08-23 · 16:28 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/h5ItAJuB3Fc-perceptual-evaluations-evals-aesthetics))

## Transcript

**[00:00](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=0s)** [on hold music] Okay, so hello everyone.

**[00:16](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=16s)** Uh, my name is Diego Rodriguez. Uh, I'm the co-founder of Krea, a startup in the AI space like many others, uh, in particular generative media, multimedia, multimodal, and all the, uh, buzzwords.

**[00:30](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=30s)** But, uh, I, I come here mainly to tell a story about,

**[00:35](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=35s)** hmm, how we think about evaluations when we have to take into account human perception and human opinion and aesthetics, uh, into the mix, right? So I'm gonna start with a very simple story, is like I put an AI-generated image of a hand, obviously it looks horrible.

**[00:56](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=56s)** Uh, and then I ask o3, "What do you think of this image?" Then he thought for seventeen seconds, obviously tool calling, does Python analysis, OpenCV goes crazy. And then after he charges me a few cents, it's like, "Oh, just a couple of melting joints there."

**[01:11](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=71s)** It's like, it's mostly natural, but like... [chuckles] And it's like, okay, we have like what many people claim is basically AGI, and it is completely unable of answering a very simple question.

**[01:23](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=83s)** And, and like th-does it... That's a surprising thing if you think about it because we as humans, uh, when people see that image, it's like we just react so naturally, right?

**[01:36](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=96s)** Against that it's like, "Ugh, what is that?" Like, that, that, that's not natural. And, and I feel like that's precisely what AI models are being trained on. A, on human data, right?

**[01:45](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=105s)** Uh, uh, second on human preference data. Uh, and, and third, like in a way limited by the data that we humans ba-ba-based on our preconceived notions and perception and all of that.

**[02:01](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=121s)** So that's what this talk is about, about why, what, um, what can we do better, and honestly to ask ourselves some questions that I think are not being asked enough in the field.

**[02:14](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=134s)** Um, cool. So a tiny, tiny bit of history. Uh, there's, uh... We all know about Claude, uh, Claude Shannon that is, the [chuckles] the father of information theory. Uh, and according to many, his master thesis is one of the most important master thesis in the world, where he laid foundations for digital circuits and then eventually communication and all...

**[02:39](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=159s)** And, uh, to a degree, we can say that even LLMs, uh, nowadays, right? If we fast-forward. Um, and I wanna,

**[02:49](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=169s)** I wanna focus on the infor-- a-all the, like the fact that we

**[02:56](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=176s)** call his work foundational in information theory, while when he published it, it was actually called ma- like Mathematical Foundation for Communication Theory, and he was always focused on communication.

**[03:09](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=189s)** Um, there's this image, uh, appears on that work, uh, and it's all about, okay, this is the source, this is the channel, this is destination, there can be some noise there.

**[03:21](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=201s)** Um, and as a, well, as a founder of a company that is focusing on, on media,

**[03:29](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=209s)** to me it's interesting to realize like these parallels between classic information theory and communication. Uh, let me see. Did I put the image? Let's see. Well, if you... I didn't put the image, but if you have any context around variational autoencoders or neural networks and whatever, you, you can squint and be like, "Oh, is that a neural

**[03:51](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=231s)** network?" Right? Um, and in the context of information and communication, I wanna talk about how compression is going to be, uh, related to how we think about evaluation, right?

**[04:09](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=249s)** And I'm gonna talk in, for an example, for, for example, on JPEG. Um, JPEG exploits

**[04:18](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=258s)** like human nature in the sense that we are very sensitive to brightness, but not so much to color, and this is a i-illusion that also talks about that, where A and B is actually the same color, but we are basically unable to perceive it until we do this, and then suddenly it's like, "Oh, really?"

**[04:33](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=273s)** Um, and it's kinda like, what's going on there, right? Um, and so JPEG just does the same thing where, okay, we have RGB color space to represent images with computers.

**[04:44](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=284s)** Uh, we notice that there's a diagonal that represents the brightness of the images. We can change into a different color space, uh, that separates color versus brightness, and then we can downsample the channels around color because we are actually not even that sensitive to it, so we can remove that or parts of it.

**[05:04](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=304s)** And then, uh, once we do that, this is, uh, an image where we can see the, uh, brightness and color components separated. Once we downsample, we can try to recreate the image, and this is an example of like basically original image and then the image with the downsampled color looks the same to us, uh, and the image

**[05:23](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=323s)** is like fifty percent less information, right? Mm.

**[05:28](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=328s)** And other stuff. There's Hussman-- uh, Huffman coding and more stuff, but like the point is the same, right? And then the thing is if you exploit the same for audio, like what can we hear?

**[05:42](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=342s)** What can we not hear? Well, you, you do the same and we have MP3. And then if you do the exact same thing across time, well, congrats, now you have MP4.

**[05:50](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=350s)** It's like it's all this principle of like let's exploit how we humans perceive the world, right? Um,

**[05:58](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=358s)** but this made me think about myself because I studied audiovisual systems engineering, which is engineering around all of these microph- how microphones work, how speakers work. And it was just interesting to me that I was coding.

**[06:13](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=373s)** I start deleting information. I know for a fact that I'm deleting information, yet-- And then I re-render the image, and I see the same. It's like, like philosophers always tell you about like, "Oh, we are limited by our senses," but like this is the first time that I was like, I'm seeing it, right?

**[06:28](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=388s)** Like, I am not seeing the difference. Um,

**[06:33](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=393s)** but then if all-- i- if, if a lot of our data is the Internet, right? Like we're scraping data from the Internet, bunch of those images are also compressed, right?

**[06:44](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=404s)** Like, are we taking into account that perhaps our AIs are limited too because we're kinda like cont-- like

**[06:53](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=413s)** we have some sort of contagion going on of our flaws into the AI? Um,

**[07:00](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=420s)** and then it gets more tricky because, for instance, uh, this is a, just a screenshot I took from a paper. I think it's called clean-FID. And FID scores, for all of you who don't have context, is one of the standard metrics used for, uh, how well, for instance, diffusion models are, are reproducing an image.

**[07:20](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=440s)** But then you start adding JPEG artifacts, and the score is like, "Oh, no, no, no. This is horrible. Horrible image." And it's like perceptually, the four images are basically the same, yet the FID score is like, "No, no, no.

**[07:31](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=451s)** This is really bad." So then it's like, why are we using FID scores or metrics along those lines to deci- to decide how this generative AI model is good or bad, right?

**[07:42](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=462s)** Um, so the thing is sometimes I feel like we are focused on measuring just things that are easy to measure, right? Like prompt adheren- adherence with CLIP. Hmm, how many objects are there?

**[07:55](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=475s)** Uh, is this blue? Is this red? Et cetera.

**[07:59](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=479s)** But what about here? Oh, it's like, oh, no. Really bad, really bad generator because that's not how clock looks and the sky, that makes no sense. And it's like, okay, how, h-

**[08:13](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=493s)** not only are we limiting our AIs by our human perceptions, uh, on top of that, we forget about r- the relativity of metrics, right? Like, uh, no, actually this is art, and this is great.

**[08:29](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=509s)** And, and, and, and there's sometimes meaning behind the work that is not-- Like, it is conveyed in the image, but only if you're human. You, you get it, right?

**[08:39](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=519s)** Like, oh, this is what the author is trying to tell me. But I feel like the metrics don't show that. And kinda like

**[08:46](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=526s)** commercially and professionally, my job is kinda like, okay, how can we make a company that

**[08:53](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=533s)** allows creatives, artists of all sorts, uh, we can start with imagery, we can start with, with video, but to better express themselves. But how are we supposed to do that if this is kinda like the state of the art, right?

**[09:05](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=545s)** Um, then a friend of mine, uh, Cheng Lu, actually he works at, at Midjourney. He was, uh-- He has, um,

**[09:18](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=558s)** like he has great talks that you should all check, but he told me once, a little bit over a year ago, a quote that I just can't stop thinking about, which goes something like,

**[09:30](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=570s)** "Hey, man, if you think about it, like predicting the car back when everything was horses, it's not that hard." I was like, "What?" Like, "Yeah, it's not that hard to, to like...

**[09:41](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=581s)** Oh, cars are the future," and whatever. It's like we have s- we have a thing that goes like this. We have horses that make energy, so you swap the thing for the engine.

**[09:49](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=589s)** That's essentially a car, right? It's like, come on, how hard is that? He's like, "You know what's hard to predict? Traffic." [laughs]

**[09:56](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=596s)** Right? And, and then I just kept thinking about it. I was like, oh, man, like as engineers, as researchers, as founders, what are the traffics that we're missing now?

**[10:06](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=606s)** 'Cause I feel like everyone's focused on like, yeah, but you can, you can, I don't know, transform from JSON to YAML. I'm like, who cares? Like, dude, who cares? [laughs]

**[10:13](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=613s)** Like, or, or yes, it's important, right? Like, but

**[10:19](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=619s)** what kind of big picture are we all missing, right? Um, then he talks about, well, you know, the myth of the Tower of Babel, where i- i- i- in a nutshell, it's like

**[10:36](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=636s)** God-- Like we, we wanna go and meet God, and then he's like, "No, I don't want that. So instead, I'm just gonna confuse all of you, and then you're not gonna be able to, uh, coordinate.

**[10:50](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=650s)** Uh, and then you're all-- each one is gonna speak a different language, and then it's just g- basically gonna be impossible to keep the thing going." Which like reminds me of like standard infrastructure meetings w- with backend engineers.

**[11:03](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=663s)** It's like, "No, we should use Kubernetes." "No, we should use..." And it's like it's just all fighting and whatever, and nothing get to be-- nothing gets built. And I'm like, "Dude, God is winning.

**[11:10](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=670s)** Goddammit." Um, but then this makes me think about like

**[11:17](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=677s)** we are now in-- We just entered the age where you can have

**[11:23](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=683s)** models... Essentially, they solve translation, right? Or they solve it to a very high degree. So, so what happens now that we, that we can all speak our own languages, yet at the same time communicate with each other?

**[11:39](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=699s)** I'm already doing it. For instance, I do sometimes customer support manually for Krea, and I literally speak Japanese with some of my users, and I don't speak Japanese. I learn a little bit, but I don't speak it.

**[11:51](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=711s)** And, and, and like I'm now able to provide an excellent founder-led, whatever that means, uh, customer support level to a country that otherwise I would be unable to do, right?

**[12:04](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=724s)** And- And so I invite us all to think about what that really means, um,

**[12:15](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=735s)** because this for, for instance, means that we can now understand better or transmit our own opinion better to others. And

**[12:26](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=746s)** on the previous point that I was talking about with the art,

**[12:30](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=750s)** that's kinda like an opinion, right? Like, evals are not just about, are there four cats here? It's about this cat is blue, and it's like, yeah, but is it blue or is it teal?

**[12:41](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=761s)** What kind of blue? And I don't like this blue, and all of that. Um, so

**[12:48](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=768s)** like, in a nutshell, it's like how, how do we eval our evals, right? Like, from my opinion, like from my opinion, this is bad. Um, then I want metrics that take into account my op- my opinion too, and then it's like, okay, consider myself I may be a visual learner.

**[13:05](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=785s)** What that means is, like, maybe your eval should take into account how we humans perceive images, right? So, and, and, and also the, the nature of the data, such as, oh, it's all trained on JPEG on the internet, so take into account the artifacts, take into account, uh, like all of these while,

**[13:30](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=810s)** while training your data. Um, okay, I guess mandatory slide before the thank you. Uh, bunch of users, bunch of money. We did all of that with eight people, now we're 12.

**[13:41](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=821s)** And this is an email that I set up today for high priority applications, uh, for every- anyone who wants to work on research around, uh, aesthetics research, uh, hyper-personalization, scaling generative AI models in real time for multimedia, image, video, audio, 3D, uh, across the globe.

**[13:59](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=839s)** Uh, we have customers like those, and that's it. Thank you. Oh, here. [audience applauding]

**[14:09](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=849s)** Q&A? Okay, perfect. Any questions? Uh... [speaking]

**[14:33](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=873s)** Yeah, okay. There's many points there. Can you, like, reframe the question? Like...

**[14:40](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=880s)** So we were working on a proof of concept. So by showing them, uh, uh, if it's, uh, if the bias is, like, less visual, what would it do to the

**[14:49](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=889s)** Yeah. [speaking] Yeah. [speaking]

**[15:10](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=910s)** Yeah. So, so the question, like, in a nutshell is, like, are there, uh, perceptually aware metrics, right? Like-

**[15:19](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=919s)** Yeah.

**[15:19](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=919s)** Like, okay, you... I showed an example of FID score. It changes a lot with JPEG artifacts. Are those where it's almost like the opposite, bare- barely changes, uh, and the metric is still good?

**[15:29](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=929s)** Like, there are some, and many of these are used also in traditional, uh, encoding, uh, techniques. Um, but in a way, I'm here to invite us all to start thinking about those.

**[15:43](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=943s)** Like, like to-- We can actually train.

**[15:52](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=952s)** Right.

**[15:52](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=952s)** Like, we can train, uh... I mean, it's, it's ca- it's called a classifier, right? Like, or, or, or, or a continuous classifier. We can train so that it understands what we mean, and it's like, "Hey, I show you these five images.

**[16:03](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=963s)** These five images are actually all good." And then they can have all sorts of artifact, not just JPEG artifact. And this is exactly where machine learning excels, right? When it's all about opinions, and it's like, "Let me just show, and you will know," you know?

**[16:16](https://www.youtube.com/watch?v=h5ItAJuB3Fc&t=976s)** You know what? You, you will know when you see it. That's precisely the type of question that AI is amazing at. [outro music]
