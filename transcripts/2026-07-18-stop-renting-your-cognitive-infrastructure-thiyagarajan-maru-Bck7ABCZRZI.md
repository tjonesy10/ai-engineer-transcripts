---
title: "Stop Renting Your Cognitive Infrastructure - Thiyagarajan Maruthavanan, Kalmantic Labs"
video_id: "Bck7ABCZRZI"
url: "https://www.youtube.com/watch?v=Bck7ABCZRZI"
upload_date: "2026-07-18"
date_precision: "exact"
duration: "7:52"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1561
---

# Stop Renting Your Cognitive Infrastructure - Thiyagarajan Maruthavanan, Kalmantic Labs

[Watch on YouTube](https://www.youtube.com/watch?v=Bck7ABCZRZI) · uploaded 2026-07-18 · 7:52 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/Bck7ABCZRZI-stop-renting-your-cognitive-infrastructure))

## Transcript

**[00:00](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=0s)** One of the largest retailers in the country spent close to two hundred million dollars on inference with Anthropic and decided that things got way out of hand and built their own infrastructure.

**[00:09](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=9s)** I'm pretty sure most of you have read the news from Uber CTO on how they had planned a budget of their tokens for an entire year, and it got over in month four.

**[00:19](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=19s)** I'm also confident that half of you in this room have come to a very similar conclusion that as time goes by, the cost of intelligence really builds. Using inference feels like, you know, it's one of the most inexpensive thing.

**[00:30](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=30s)** But then this is very different from using a phone where you get a bill once every month, and then you have like a specific set of amount that you can actually anchor your mind to.

**[00:40](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=40s)** But in case of using these rented intelligence platform, they are like prepaid. You load credits. It's almost as if you're loading credits inside a casino. You put some, and then you pull it, and then you are so addicted to it, then you end up doing more and more of it.

**[00:54](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=54s)** And by some time, you realize that you've blown past the threshold that you had mentally kept in mind. And I had this experience myself. I built an app called Ultasuno, and I experienced the inference cost ballooning here.

**[01:07](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=67s)** Suno.com, has anybody heard about suno.com? Yeah, suno.com is this application that allows a user to turn a text prompt into music. What I was interested in is, is doing the reverse, which is given a particular song, what prompt could have actually generated it?

**[01:23](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=83s)** This is something that I wanted, so I built this, and I was having a lot of fun using this application, shared it with a few friends, and spread w-wide around.

**[01:32](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=92s)** I had hundreds of thousands of users, but then the cost ballooned way more than what I had anticipated. Hundreds of thousands of dollars had to spend on inference. Now, this happens for many reason.

**[01:43](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=103s)** There are many talks that are there at AI itself, where people talk about how you need to manage your context better,

**[01:50](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=110s)** and many people forget about doing compression of their input token. And when there are agent loops, then there are many of these calls that are happening which are very, very wasteful.

**[02:00](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=120s)** The inference endpoint that is consuming this is completely unaware of the shape of the workload and which is why this happens. And I have this other issue that had happened.

**[02:08](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=128s)** Three weeks ago, my key got stolen. Someone in China got hold of it and then was sucking my endpoint dry. I could see the cost rise up from seven thousand to seven thousand five hundred dollars to eight thousand go on and so forth.

**[02:23](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=143s)** Thanks to my co-founder, who heads the research and technology, we were able to arrest it at ten thousand dollars. Otherwise, it could have been a hundred thousand dollars. Now, many people suggest that the alternative to rented intelligence platform is is to use token factory.

**[02:35](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=155s)** Token factory is, is basically saying that why are you paying money to Anthropic and OpenAI? Instead, go open source, have these open-source models that are already deployed somewhere on the cloud, and then they are provisioned as tokens per second.

**[02:48](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=168s)** There are neo clouds, and then there are inference endpoint providers who actually do this. In fact, there is also an argument saying that, you know, you can build this token factory locally.

**[02:56](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=176s)** There are AI Twitter influencers who actually talk about building inference in your garage, in your basement. Buy GPU cards, rig them up together, and then you could actually run a local token factory.

**[03:08](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=188s)** In fact, I was in-inspired by that a little bit. I bought my own DGX Sparks, and then I first moved Ultasuno from Anthropic to DGX Sparks. It worked well.

**[03:19](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=199s)** I ran into this one issue of memory being the bottleneck, and then it was good enough that I started building my next applications. I started having agents. I have some agents that I need for running my research lab, so these agents started shaping up inside the DGX Sparks, you know, two, six, eight, 12, and it worked all

**[03:36](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=216s)** right. The issue, though, is, is that, you know, it may not be reliable for enterprise, which is what I exactly faced. Three enterprises reached out to me to replicate the same setup for them.

**[03:47](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=227s)** But for enterprises, renting and leasing don't cut it. Bill is a problem, but then there are secondary set of problems that makes it extremely ineffective approach. The enterprises that reached out to me, one was a fund, another a hospital, and the third a tax practice, and each of them had different wall that they had hit.

**[04:06](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=246s)** The fund, it was an investment fund. They were running an investment analyst on a neo cloud architecture, and they didn't want somebody else to dictate as to what the rate limit that they could consume.

**[04:16](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=256s)** So control became a big issue for them to actually go with token factories. Hospital had a different issue. They used the use case, it worked well, but later when they went through an audit, a third-party vendor dependency was red-lined, and then they couldn't go forward.

**[04:32](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=272s)** The tax practice was a completely different issue. In a tax practice, what is happening is, is when intelligence generates a recommendation, you want to be able to recreate it.

**[04:42](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=282s)** And when you don't have access to the in-depth of the model, you will not be able to do this, and that became the issue. So that brings me to the most important point of this presentation.

**[04:52](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=292s)** Where do you sit? When do you stop renting infrastructure? If you're a startup, if you're a founder who is doing pre-product market fit work, so you're still figuring out that the use case that you have, if there is demand for it, you can get by, by renting.

**[05:05](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=305s)** But if you're post-product market fit, you cannot afford to do. And if you're an enterprise who's already budgeted a project, which means you're telling that you are assuming that this particular use case has product market fit, then again, you cannot ignore to build your own infrastructure.

**[05:21](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=321s)** Which is what I realized, and I said that this, this situation is, is like if you're going to a new city, you may initially start with saying that, "I don't want to buy a house.

**[05:31](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=331s)** Let me actually rent and see." Sometimes you might even Airbnb. You experience the environment, you experience the city, the neighborhood, but then eventually you have to buy the house.

**[05:40](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=340s)** You cannot raise a family in an Airbnb. As I went through this experience, I decided, I came to the conclusion that I need to build my own inference infrastructure for the apps, the agents, and the scaling of the apps that I'm building.

**[05:53](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=353s)** And I call this as JustInfer. And while I went through this exercise, I realized that there is optimization to be done at multiple layers. Even at the renting and the lease layer, you can do optimization around input cost, token management, and then, you know, context management and so on and so forth.

**[06:09](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=369s)** Some of those experiences that I've had in the last couple of months combined it into an open source project and published it as JustTokenMax. If you have used Headroom from Netflix, then this is an alternative to it.

**[06:21](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=381s)** We have benchmarked against Headroom, and on many parameters, JustTokenMax is, is far superior. If this is a thing that is of interest to you, give it a try, maybe a GitHub star if you like it.

**[06:31](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=391s)** And I also wrote the book called Peak Inference: Infraeconomics of AI Inference, when you have to think about building your own inference infrastructure. The AI market is, is very different compared to the rest of the technology market that used to exist because here the rules of the game change every three to six months, which means it becomes

**[06:50](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=410s)** a very noisy marketplace. You talk to someone like Jensen, he would say, "Token factory is the future." You hear someone like a Satya Nadella, he will say, "Unmetered intelligence is the future.

**[06:59](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=419s)** It is going to be local." And then when you hear neo clouds and inference endpoint providers, they'll say, "Hey, inference endpoint providers are the ones that are going to capture the value in the marketplace."

**[07:08](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=428s)** Now, my experience working from application to agents to scaling them and then building my own inference infrastructure taught me that if you want to learn, you can rent, but if you want to earn, then you have to own.

**[07:22](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=442s)** And if there was the one sentence that you were to take away from this entire presentation, it is that: Rent to learn, own to earn. But then you have to come to your own answers.

**[07:32](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=452s)** Thank you. And if any of these topics are of interest to you, then I'm happy to talk to you about renting, about JustTokenMax, about how to build your own inference infrastructure.

**[07:44](https://www.youtube.com/watch?v=Bck7ABCZRZI&t=464s)** I'm here [REDACTED:username] the AI Engineers Conference for the next three days. Hit me up on, uh, Twitter [REDACTED:username] or through my site, mtrajan.com.
