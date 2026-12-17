---
title: "Using AI to Build an Infinite Game: Jeff Schomay"
video_id: "_KFbT6eph5A"
url: "https://www.youtube.com/watch?v=_KFbT6eph5A"
upload_date: "2024-02-01"
date_precision: "exact"
duration: "11:08"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1538
---

# Using AI to Build an Infinite Game: Jeff Schomay

[Watch on YouTube](https://www.youtube.com/watch?v=_KFbT6eph5A) · uploaded 2024-02-01 · 11:08 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/_KFbT6eph5A-using-ai-build-infinite-game))

## Transcript

**[00:00](https://www.youtube.com/watch?v=_KFbT6eph5A&t=0s)** [upbeat music] Hi everyone.

**[00:15](https://www.youtube.com/watch?v=_KFbT6eph5A&t=15s)** I'm Jeff Schomay, and I wanna share with you an interesting generative AI project that I recently did. Not too long ago, I made a game with a hundred percent AI-generated content.

**[00:30](https://www.youtube.com/watch?v=_KFbT6eph5A&t=30s)** It's a simple game where you're wandering around, lost in the forest, and you go from scene to scene, having encounters that impact your vigor and your courage. And the idea is that you want to find your home before you run out of courage.

**[00:48](https://www.youtube.com/watch?v=_KFbT6eph5A&t=48s)** There's sixteen scenes in a four-by-four grid, and so if you play a few times, you will have seen them all. Now, my favorite part of making this game was generating each scene and just seeing what AI would come up with.

**[01:04](https://www.youtube.com/watch?v=_KFbT6eph5A&t=64s)** And I thought, "Wouldn't it be cool to share that experience with the player? What if every time they went to a new scene it was generated fresh for them, and every game would be unique and different this way?

**[01:19](https://www.youtube.com/watch?v=_KFbT6eph5A&t=79s)** It would be a game of infinite exploration."

**[01:24](https://www.youtube.com/watch?v=_KFbT6eph5A&t=84s)** That sounded so cool that I wanted to try to do it. Now, the first thing that I would need to do is to generate each scene and have a consistent way of doing that.

**[01:35](https://www.youtube.com/watch?v=_KFbT6eph5A&t=95s)** My scene definitions are JSON objects that describe what the scene is when you first find it, as well as when you come back to it later, and how that impacts your stats.

**[01:48](https://www.youtube.com/watch?v=_KFbT6eph5A&t=108s)** So I started out by using OpenAI's completion endpoint and doing some prompt engineering.

**[01:57](https://www.youtube.com/watch?v=_KFbT6eph5A&t=117s)** This is the prompt that I used. This is a very detailed prompt. It's rather long, but it worked really well. Most of the time, I would get scenes that had the right JSON format and the content was good.

**[02:15](https://www.youtube.com/watch?v=_KFbT6eph5A&t=135s)** It was fitting, it was varied, it was interesting, so I was happy with this. But I wanted to make it even more reliable, and I decided to fine-tune a model.

**[02:29](https://www.youtube.com/watch?v=_KFbT6eph5A&t=149s)** I used OpenAI's fine-tuning endpoint, and they recommend fifty to a hundred examples. I generated fifty examples just like these and used them to fine-tune.

**[02:47](https://www.youtube.com/watch?v=_KFbT6eph5A&t=167s)** Now, the key is I shortened the prompt. I simplified it, I took out any of the JSON, and just generally described what I wanted, hoping that that information would be embedded in the training data.

**[03:07](https://www.youtube.com/watch?v=_KFbT6eph5A&t=187s)** And I tried this out. I wasn't sure if it would work, and I tried it. It only cost about a dollar or two. That includes generating all the examples and doing the fine-tuning.

**[03:21](https://www.youtube.com/watch?v=_KFbT6eph5A&t=201s)** And when I tried it, I was very happy to find that it worked perfectly. Even though I didn't mention the JSON at all, it came out perfect because of what was in the examples, and that meant I had less tokens in the prompt, which is faster and cheaper and just easier to work with.

**[03:44](https://www.youtube.com/watch?v=_KFbT6eph5A&t=224s)** So I was really pleased with how this worked.

**[03:48](https://www.youtube.com/watch?v=_KFbT6eph5A&t=228s)** The next step was to make the images. Now, I used a tool called Leonardo. Leonardo not only lets you generate images, they also let you create your own image models.

**[04:03](https://www.youtube.com/watch?v=_KFbT6eph5A&t=243s)** And this is great for a game because it means that you can have stylistically consistent images, which is exactly what I needed. So I spent a while using all the different parameters that Leonardo offers and working with the prompt to try and find an image that looked right and that I liked.

**[04:24](https://www.youtube.com/watch?v=_KFbT6eph5A&t=264s)** It turned out that using the description directly from the scene as the prompt made nice pictures, which I was surprised about since it had, like, second person and said things other than what was in there, but it worked out great.

**[04:40](https://www.youtube.com/watch?v=_KFbT6eph5A&t=280s)** Now, the tricky part with fine-tuning an image model is that you need consistent images that have... Like, the parts that should be the same are the same in all of your training data, but the parts that you want to vary need to be varied, otherwise it will overfit and all of your images will look the same.

**[05:01](https://www.youtube.com/watch?v=_KFbT6eph5A&t=301s)** But if you don't have that consistency between them, then it won't really know what you want, and you won't get that good stylistic consistency. This was really tricky, especially in my case.

**[05:14](https://www.youtube.com/watch?v=_KFbT6eph5A&t=314s)** I needed the perspective and the scale to be consistent from scene to scene. Obviously, I needed them all to be set in the forest, and I wanted to have this overall tone and texture that looked the same.

**[05:29](https://www.youtube.com/watch?v=_KFbT6eph5A&t=329s)** Some of my scenes have people in them, some have animals, some have buildings, some have nothing, and so it was hard to get that variety. I ended up having to train a couple of models with different parameters, different sets of images, but I eventually found one that worked out.

**[05:48](https://www.youtube.com/watch?v=_KFbT6eph5A&t=348s)** And to test it out, I generated a lot of images. I mean, a whole bunch. And you can see they all have similar features, like the zigzag path down the middle, obviously the trees, and the look, and everything looks the same, and yet...

**[06:09](https://www.youtube.com/watch?v=_KFbT6eph5A&t=369s)** There's plenty of variety. Each one is unique and different, but still feels cohesive, which I am very pleased about. So now I had everything I needed to put it together and make the game.

**[06:23](https://www.youtube.com/watch?v=_KFbT6eph5A&t=383s)** I made a simple asset server that had an AI pipeline starting by requesting a new scene from OpenAI's endpoint using my custom model. Once I get that, I validate the JSON to make sure that it's got all the keys it needs.

**[06:42](https://www.youtube.com/watch?v=_KFbT6eph5A&t=402s)** If it's good, I take the description and I send that to Leonardo. Leonardo makes an image from my custom model, gives it back to me, I put it all together, and send it off.

**[06:54](https://www.youtube.com/watch?v=_KFbT6eph5A&t=414s)** Now, did this work? Well, let me show you. Here is an example scene that was created,

**[07:03](https://www.youtube.com/watch?v=_KFbT6eph5A&t=423s)** and I'm very happy with it. I made a simple preview server so that I could scroll through a bunch of these scenes that I generated to make sure they worked, and it looked good.

**[07:18](https://www.youtube.com/watch?v=_KFbT6eph5A&t=438s)** So I made some changes to the game to request images each time the player went to a new scene. Now, there was a problem here. It takes 10, 20, sometimes 30 seconds to do this, and that wouldn't be good for the play experience.

**[07:40](https://www.youtube.com/watch?v=_KFbT6eph5A&t=460s)** So what I did is I added some caching. I pre-fill a bunch of these scenes, and then as scenes are taken out of it, I fill it back up again once it gets below a certain threshold.

**[07:54](https://www.youtube.com/watch?v=_KFbT6eph5A&t=474s)** And that way, there's always a scene that's ready to go.

**[08:00](https://www.youtube.com/watch?v=_KFbT6eph5A&t=480s)** With that, the game was ready, and I'm gonna share it with you right now. Now, keep in mind,

**[08:07](https://www.youtube.com/watch?v=_KFbT6eph5A&t=487s)** everything that we see has never been seen before and will never be seen again.

**[08:15](https://www.youtube.com/watch?v=_KFbT6eph5A&t=495s)** So this is the game. You always start out at this lamppost, and you have to wander around and find your way home. Your stats are in the bottom left corner.

**[08:26](https://www.youtube.com/watch?v=_KFbT6eph5A&t=506s)** As your vigor goes down, your speed goes down as well, and as the courage goes down, the viewport will get smaller and smaller. Let's look around and explore. We're gonna move down.

**[08:39](https://www.youtube.com/watch?v=_KFbT6eph5A&t=519s)** And here's the first generated scene. This looks really cool. This is like a, uh... You encounter a soft blue pulsating light coming from the organic formation scattered around the glade.

**[08:51](https://www.youtube.com/watch?v=_KFbT6eph5A&t=531s)** Your fear and tiredness lift, and you feel rejuvenated, and the vigor goes up, but I'm already at full. So that's really cool. Let's head off in this direction now.

**[09:01](https://www.youtube.com/watch?v=_KFbT6eph5A&t=541s)** I won't read all of these, but this looks like a cool, like, campfire scene, which is really neat, and I'm gonna head down.

**[09:12](https://www.youtube.com/watch?v=_KFbT6eph5A&t=552s)** And what have we got here? There's a, a large dark cave over here at the end of the path somewhere, and it's, it's daunting, so my courage is going down.

**[09:21](https://www.youtube.com/watch?v=_KFbT6eph5A&t=561s)** Let's head this way instead. And now we've gotten into some fog, foggy trees, and

**[09:32](https://www.youtube.com/watch?v=_KFbT6eph5A&t=572s)** hard to see. Let's go back. Uh, this is, like, a really windy road that we're going through.

**[09:41](https://www.youtube.com/watch?v=_KFbT6eph5A&t=581s)** Let's head down. Oh, I'm back where I started. Well, this is the game, and it would continue on and on and on until you found your way home, and then you can just play again, and it would be different every time.

**[09:55](https://www.youtube.com/watch?v=_KFbT6eph5A&t=595s)** That's great. I just have a few closing thoughts. One thing is that these images are low resolution. They're 512 pixels, and I could make them a higher resolution by adding an AI upscaler to my pipeline.

**[10:14](https://www.youtube.com/watch?v=_KFbT6eph5A&t=614s)** It would add more time, so it's a trade-off. Also, I could get more creative with adding something to the prompt to make a scene. For example, I could let the user select a theme or maybe even get the time of day or the current weather at the location of where the p- user is at, and then the

**[10:37](https://www.youtube.com/watch?v=_KFbT6eph5A&t=637s)** scenes could be generated to match where they are for a very immersive experience.

**[10:44](https://www.youtube.com/watch?v=_KFbT6eph5A&t=644s)** And of course, I can use this same process on other projects.

**[10:51](https://www.youtube.com/watch?v=_KFbT6eph5A&t=651s)** That's all. I hope that you found this interesting and enjoyed watching it as much as I enjoyed putting it all together. Thank you so much. [outro music]
