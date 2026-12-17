---
title: "[Full Workshop] Building Metrics that actually work — David Karam, Pi Labs (fmr Google Search)"
video_id: "jxrGodnopHo"
url: "https://www.youtube.com/watch?v=jxrGodnopHo"
upload_date: "2025-07-28"
date_precision: "exact"
duration: "40:28"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 7930
---

# [Full Workshop] Building Metrics that actually work — David Karam, Pi Labs (fmr Google Search)

[Watch on YouTube](https://www.youtube.com/watch?v=jxrGodnopHo) · uploaded 2025-07-28 · 40:28 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/jxrGodnopHo-building-metrics-that-actually-work))

## Transcript

**[00:00](https://www.youtube.com/watch?v=jxrGodnopHo&t=0s)** [upbeat music] Uh, we're a bit early, but I guess everyone's here, so we will get started.

**[00:19](https://www.youtube.com/watch?v=jxrGodnopHo&t=19s)** Um, maybe we'll spend, uh, the first few minutes to get people a little oriented. And actually we, we are, we are quite curious, like, what brings people here.

**[00:30](https://www.youtube.com/watch?v=jxrGodnopHo&t=30s)** Yeah, why, wh- why are you here? [laughs] [laughs]

**[00:33](https://www.youtube.com/watch?v=jxrGodnopHo&t=33s)** Uh, what, what about evals, uh, did-- do you... Like, maybe by a show of hands, a few people, like, have you done evals before? Okay. And okay. H- have you struggled with them?

**[00:48](https://www.youtube.com/watch?v=jxrGodnopHo&t=48s)** Is it-- Was it hard? Maybe by, again, show of hands.

**[00:50](https://www.youtube.com/watch?v=jxrGodnopHo&t=50s)** Away from the speaker.

**[00:52](https://www.youtube.com/watch?v=jxrGodnopHo&t=52s)** Um, are you-- Well, so people who have not done evals before, what bring, what brings you here?

**[01:00](https://www.youtube.com/watch?v=jxrGodnopHo&t=60s)** Somebody? Anyone wants to volunteer?

**[01:03](https://www.youtube.com/watch?v=jxrGodnopHo&t=63s)** Yeah, feel, feel free to raise your hand.

**[01:05](https://www.youtube.com/watch?v=jxrGodnopHo&t=65s)** All right.

**[01:05](https://www.youtube.com/watch?v=jxrGodnopHo&t=65s)** Sorry. Should I move away from the speaker?

**[01:09](https://www.youtube.com/watch?v=jxrGodnopHo&t=69s)** A little bit maybe.

**[01:10](https://www.youtube.com/watch?v=jxrGodnopHo&t=70s)** A little bit. All right, I'll stand on this side.

**[01:11](https://www.youtube.com/watch?v=jxrGodnopHo&t=71s)** He's trying to understand, like, how to approach it better.

**[01:14](https://www.youtube.com/watch?v=jxrGodnopHo&t=74s)** Oh, I, I see. Oh.

**[01:16](https://www.youtube.com/watch?v=jxrGodnopHo&t=76s)** Okay, so, so trying to understand how to, how to approach evals. Um, for people who have tried before, what have they struggled with? What has been the... Go ahead.

**[01:28](https://www.youtube.com/watch?v=jxrGodnopHo&t=88s)** I think the struggle for me is to define the metrics that... Because it's hard to... Like, I do, um, tax research equations. So first, it's hard to define what the correct answer is.

**[01:39](https://www.youtube.com/watch?v=jxrGodnopHo&t=99s)** It can be many different ways. And two is, um, there are end-based business questions and that you can turn into SQL. And how do you pragmatically

**[01:51](https://www.youtube.com/watch?v=jxrGodnopHo&t=111s)** improve it versus I design unit tests, and I review it, and I do it again, and I feel like that's still very, um, manual and labor-intensive to me.

**[02:01](https://www.youtube.com/watch?v=jxrGodnopHo&t=121s)** Right.

**[02:03](https://www.youtube.com/watch?v=jxrGodnopHo&t=123s)** Yeah.

**[02:03](https://www.youtube.com/watch?v=jxrGodnopHo&t=123s)** Yeah, so the evals can be labor-intensive. Evals can be hard to, hard to set up. Um, they can be painful to get st- Oh. Get started with. Um, any other thoughts?

**[02:17](https://www.youtube.com/watch?v=jxrGodnopHo&t=137s)** Go ahead.

**[02:19](https://www.youtube.com/watch?v=jxrGodnopHo&t=139s)** Well, it's like machine learning is dependent upon training data. Agents are depending upon evals to provide feedback from the world to let them know whether or not they're getting it right.

**[02:30](https://www.youtube.com/watch?v=jxrGodnopHo&t=150s)** And clearly, it's, it's a sophisticated and challenging problem. So, like, how to do science, you have to have experiments. This is like that. How do you experiment?

**[02:39](https://www.youtube.com/watch?v=jxrGodnopHo&t=159s)** Right. So we are all-

**[02:40](https://www.youtube.com/watch?v=jxrGodnopHo&t=160s)** I'm just saying it's super important.

**[02:41](https://www.youtube.com/watch?v=jxrGodnopHo&t=161s)** Yeah, we are all getting pulled into the, the world of data science and machine learning in some ways, even if we, we don't want to. Go ahead.

**[02:50](https://www.youtube.com/watch?v=jxrGodnopHo&t=170s)** Yeah, sorry. Uh, before engineering, I was a part of quality assurance team. And you know, all these years people wasn't happy that testing, testing takes, I don't know, thirty percent of feature development time.

**[03:03](https://www.youtube.com/watch?v=jxrGodnopHo&t=183s)** And now with AI, I think that evaluation took eighty percent of feature development time, and [laughs] people even more not happy about it. And we are trying to find ways, uh, also to, to find the shortcuts, but it seems that it's not always possible because each case is so unique that you just can't to reuse some previous works,

**[03:26](https://www.youtube.com/watch?v=jxrGodnopHo&t=206s)** and you have to create many things from scratch on different levels. And, and because of this unclear nature, pro- probabilistic nature of, uh, evaluation, it's every time you spend such a way-

**[03:38](https://www.youtube.com/watch?v=jxrGodnopHo&t=218s)** Speak up. The audience can't hear.

**[03:40](https://www.youtube.com/watch?v=jxrGodnopHo&t=220s)** -to find problem, the more optimized way to do evaluation.

**[03:45](https://www.youtube.com/watch?v=jxrGodnopHo&t=225s)** Right. So basically, um... You said speak up or speak low? Okay, speak up. Okay. [laughs] Um,

**[03:55](https://www.youtube.com/watch?v=jxrGodnopHo&t=235s)** yeah, so, so basically, like, um, it's custom sub- subjective evals, like for your specific use case. You can't just copy-paste something that exists. Much like tests, we used to do testing.

**[04:07](https://www.youtube.com/watch?v=jxrGodnopHo&t=247s)** Some people did testing, some didn't. But now for, for... in the world of AI, everyone has to do evals. Everyone is spending a lot of time doing evals. Uh, the best practices don't exist.

**[04:18](https://www.youtube.com/watch?v=jxrGodnopHo&t=258s)** So I... Go ahead, please.

**[04:20](https://www.youtube.com/watch?v=jxrGodnopHo&t=260s)** Well, uh, I was just going to add that I'm looking first to understand how synthetic data is playing a role there, and especially for novelty like type of problems where you don't have access to real, like real world data to use as a baseline.

**[04:33](https://www.youtube.com/watch?v=jxrGodnopHo&t=273s)** So how much of this can impact the eval system?

**[04:37](https://www.youtube.com/watch?v=jxrGodnopHo&t=277s)** Right. Uh, there are like two aspects of evals. There's the synthetic data, and there are the metrics. Metrics are checking, synthetic data is testing it. Uh, how-- what does synthetic data do?

**[04:49](https://www.youtube.com/watch?v=jxrGodnopHo&t=289s)** How do you generate good synthetic data to test and evaluate? Um, go ahead.

**[04:55](https://www.youtube.com/watch?v=jxrGodnopHo&t=295s)** Mine goes along with the first comment. We've been trying local prompt on LLM models and use AI to evaluate, but in the end, it's just not accurate. So we have to do it manually and so hoping to learn then what are some acceptable ways to-

**[05:11](https://www.youtube.com/watch?v=jxrGodnopHo&t=311s)** Right

**[05:11](https://www.youtube.com/watch?v=jxrGodnopHo&t=311s)** ...[inaudible].

**[05:13](https://www.youtube.com/watch?v=jxrGodnopHo&t=313s)** Right. Like, uh, au- automatic evals are, are something everybody desires because you don't want, like human beings to sit and do it. Uh, but the options that are, are somewhat limited.

**[05:26](https://www.youtube.com/watch?v=jxrGodnopHo&t=326s)** Typically, for most things, you can lean on AI to do human tasks. For, for some reason, evals tend to be hard for LLMs to do right. Um, so I guess that's, that makes a lot of sense.

**[05:39](https://www.youtube.com/watch?v=jxrGodnopHo&t=339s)** I-- we're not gonna solve all your eval problems here. [laughs]

**[05:43](https://www.youtube.com/watch?v=jxrGodnopHo&t=343s)** I think this is a, on a very hard research area that we would probably continue working on in the next few months. Um, but David and I were, were at Google for, for over a decade, and, uh, we have been doing evals for, for a long time.

**[05:59](https://www.youtube.com/watch?v=jxrGodnopHo&t=359s)** Uh, we, we've dealt with stochastic application. We built Search. We were building search. Search was also similarly stochastic, and most of, uh, the core effort in Google was to do a good job of evaluating where we are and improving it.

**[06:14](https://www.youtube.com/watch?v=jxrGodnopHo&t=374s)** Um- And some of the techniques we learned at Google, we are bringing in here. Um, so we, we built a product around it, a bunch of technology around it, but really the biggest takeaway I want people to have is the methodology and the stuff that we have learnt, uh, whatever manifestation it takes, right?

**[06:32](https://www.youtube.com/watch?v=jxrGodnopHo&t=392s)** So I'm hoping that you get to play with some of our stuff, but also to learn some, some good ideas. Um, David, do you wanna add?

**[06:42](https://www.youtube.com/watch?v=jxrGodnopHo&t=402s)** Yeah, uh, I mean, one, one thing I would add is at, at Google we used to call this quality and evals was part of it, and there was this constant, uh, idea like benchmarking and, you know, exhausting a benchmark and then moving on to the next benchmark.

**[06:53](https://www.youtube.com/watch?v=jxrGodnopHo&t=413s)** Whenever we work with clients right now, we, we take a similar approach. So like Achin meant to- mentioned, so much of evals is just good methodology, setting up benchmarks, trying to figure out the metrics that work, calibrating metrics with humans, calibrating metrics with user data.

**[07:05](https://www.youtube.com/watch?v=jxrGodnopHo&t=425s)** Uh, what I'm trying to say is that it can get arbitrarily complex. Like evals is not like, oh, there's one way to do it and then you're done. It's, it's just part of how you do development, uh, which, you know, everybody's been struggling with because we've all been trying to learn what it means to develop on top

**[07:16](https://www.youtube.com/watch?v=jxrGodnopHo&t=436s)** of this new stack. But again, today, in today's session, we're just hoping to bring you some of these ideas where like methodologies that make sense, like how to think about your metrics.

**[07:24](https://www.youtube.com/watch?v=jxrGodnopHo&t=444s)** I mean, people think of like four metrics. So I would challenge you, Search had three hundred metrics. So like you start to think about like how can you expand the scope of how you're doing this work?

**[07:31](https://www.youtube.com/watch?v=jxrGodnopHo&t=451s)** Uh, and you know, part of what we're doing is trying to build technologies that make it easy to adopt these, these technologies, how to create benchmarks that are interesting, how to like make it harder, um, and then we can talk about, about this as we go.

**[07:43](https://www.youtube.com/watch?v=jxrGodnopHo&t=463s)** Uh, th- this workshop will be mostly hands-on. Uh, we'll show a few slides and then we'll dive into the code 'cause I think the best way to, to learn about these things is just to, to do them.

**[07:51](https://www.youtube.com/watch?v=jxrGodnopHo&t=471s)** Um, I think as we go, we'd love to just pass it around and, you know, if people have, you know, again, uh, people are at different parts of journeys.

**[07:58](https://www.youtube.com/watch?v=jxrGodnopHo&t=478s)** For some people it's like, "Hey, I don't have metrics and I'll just develop my own metrics." Uh, we worked with clients that have metrics, but they wanna, for example, correlate them to user behavior.

**[08:06](https://www.youtube.com/watch?v=jxrGodnopHo&t=486s)** They have a lot of thumbs up, thumbs down data. Um, so that goes all the way into a feedback loop. So you see like evals is not just one thing related to testing.

**[08:13](https://www.youtube.com/watch?v=jxrGodnopHo&t=493s)** It goes all the way into your online system and your feedback loops and all that. So but hopefully a lot of the mental models today will help you kinda gauge that.

**[08:20](https://www.youtube.com/watch?v=jxrGodnopHo&t=500s)** Um, just two, two ish things. The Slack channel is, uh, workshop-metrics, uh, so you can join there on the Slack and then we'll just be posting things and then we can have discussions and continue the conversations, uh, even after the, the, the workshop.

**[08:33](https://www.youtube.com/watch?v=jxrGodnopHo&t=513s)** And, uh, the second one is, uh, we have a document that will have all the steps, uh, of the workshop, uh, all the places where you can get the code, where you can get the sheet.

**[08:43](https://www.youtube.com/watch?v=jxrGodnopHo&t=523s)** Just go withpi.ai/workshop. You will land in a Google Doc, uh, so there's a lot of links. The Google Doc also has a link to the slide deck we're presenting so you can have it.

**[08:52](https://www.youtube.com/watch?v=jxrGodnopHo&t=532s)** We'll keep it online even after the workshop so you guys can reference it. Um, all right, we'll get started to, to keep you guys on time and maximize sort of coding time.

**[09:01](https://www.youtube.com/watch?v=jxrGodnopHo&t=541s)** Yeah, I, um, there are four of us. A couple o- other people will just walk around if you guys get stuck on any step, if you're having trouble with anything-

**[09:07](https://www.youtube.com/watch?v=jxrGodnopHo&t=547s)** Yeah

**[09:08](https://www.youtube.com/watch?v=jxrGodnopHo&t=548s)** ... just raise your hands and then we'll come and-

**[09:10](https://www.youtube.com/watch?v=jxrGodnopHo&t=550s)** Just raise your hand

**[09:10](https://www.youtube.com/watch?v=jxrGodnopHo&t=550s)** ... come over. Um, all right, I'll give you a very like maybe five-minute, uh, quick blurb, show a quick demo, and then get started. Um,

**[09:21](https://www.youtube.com/watch?v=jxrGodnopHo&t=561s)** so can you guys still hear? Okay. I think we went, we went through this, but basically like most people start with live testing. That's like, you know, try it out, see how it works, change prompts, and honestly for many applications you can go pretty far with just that.

**[09:37](https://www.youtube.com/watch?v=jxrGodnopHo&t=577s)** Like I think AI, AIs have become much quite good. I think agent systems as you, uh, you were saying, agent systems are, are more complex because of multiple steps, things fail more often.

**[09:49](https://www.youtube.com/watch?v=jxrGodnopHo&t=589s)** But live testing gets you pretty far. Human evals are expensive. Typically, most companies don't bother setting up human rater evals. Some do. Some have subject mata- matter experts. Uh, code-based evals is where I think majority of the people are spending time.

**[10:04](https://www.youtube.com/watch?v=jxrGodnopHo&t=604s)** They're writing some sort of a code to test some verifiable things that they can and, and people are moving into natural language, like LLM as a judge type things where it gets...

**[10:16](https://www.youtube.com/watch?v=jxrGodnopHo&t=616s)** This is not a very good task. We'll get into some of it like for, for t- typical decoder models, the AI models, and so you kinda have to fight against, um, the, the, these models are designed to be creative.

**[10:27](https://www.youtube.com/watch?v=jxrGodnopHo&t=627s)** They're designed to be, um, that's not what you want from a judge, uh, typically. The s- the scoring system, uh, the scoring system is this idea that you, you, you're not trying hard to build a comprehensive set of metrics from the beginning.

**[10:43](https://www.youtube.com/watch?v=jxrGodnopHo&t=643s)** You start with some correlated signals. Maybe you start with five, 10 signals that you know for a fact are correlated with goodness. They're very simple signals you can easily derive, and then time you build upon those as you see problems, as you s- as you debug.

**[11:01](https://www.youtube.com/watch?v=jxrGodnopHo&t=661s)** And, and then you test your app, works well or not. You learn from it. You build your application. You measure it again. So that grip makes it a much more of a feedback loop type process.

**[11:13](https://www.youtube.com/watch?v=jxrGodnopHo&t=673s)** Uh, that's the thing that we're trying to introduce in terms of methodology.

**[11:17](https://www.youtube.com/watch?v=jxrGodnopHo&t=677s)** Uh, the thing that David was saying-

**[11:19](https://www.youtube.com/watch?v=jxrGodnopHo&t=679s)** Uh, maybe-

**[11:19](https://www.youtube.com/watch?v=jxrGodnopHo&t=679s)** Go ahead.

**[11:19](https://www.youtube.com/watch?v=jxrGodnopHo&t=679s)** Yeah. One, one thing I will add to that is like there's no right or wrong. Like live testing actually gets you a very long way. Um, sorry, we, we have a lot of feedback.

**[11:27](https://www.youtube.com/watch?v=jxrGodnopHo&t=687s)** Um, maybe you wanna turn that off and then we can switch the mic as well right now. Let's do that. Yeah. So ju- just to say like it, it's, there's no right or wrong.

**[11:35](https://www.youtube.com/watch?v=jxrGodnopHo&t=695s)** I think you should absolutely start with live testing. A lot of people use tracing and they just ma- monitor traces. I think a- as your system scales, you do wanna get a little bit more sophisticated.

**[11:44](https://www.youtube.com/watch?v=jxrGodnopHo&t=704s)** Uh, so you, you start to layer those things in order of complexity. That's a lot of how we talk about quality generally is this idea of like there's complex things, but they give some amount of investment, uh, of some amount of return.

**[11:55](https://www.youtube.com/watch?v=jxrGodnopHo&t=715s)** So it's like a little bit of an ROI. Some things are very cheap to do and then you do them, and as your system scales they become impractical and then you just layer in more techniques.

**[12:02](https://www.youtube.com/watch?v=jxrGodnopHo&t=722s)** So there's not a statement that like any of these things are good or bad. You just need all of them. So think of these things as tools in your toolbox.

**[12:08](https://www.youtube.com/watch?v=jxrGodnopHo&t=728s)** But eventually what you really want is a scoring system. Now how it manifests for you, you should, you should be the judge of it. But like th- this is one thing to get away with, like just keep layering in your tools and with increasing levels of sophistication you get probably to a system that will look like the

**[12:22](https://www.youtube.com/watch?v=jxrGodnopHo&t=742s)** one we'll develop today. Um-

**[12:26](https://www.youtube.com/watch?v=jxrGodnopHo&t=746s)** Yeah, and a-as David was saying, like, um, e-evals are such a, such an investment, so they might, might ask like, "Well, why am I spending so much time on just evals?

**[12:34](https://www.youtube.com/watch?v=jxrGodnopHo&t=754s)** Why am I not building?" And I think one of the things that, that was core to, to Google, and I think we-- this industry is going to adopt this over time, is that evals are actually the only place you're going to spend most of your time because that's where domain knowledge is going to live.

**[12:48](https://www.youtube.com/watch?v=jxrGodnopHo&t=768s)** Everything else will just work off of those evals. And so, um, so for example, if you have really good evals, you don't have to write prompts. You can write...

**[12:58](https://www.youtube.com/watch?v=jxrGodnopHo&t=778s)** Like, you can find problems and use meta prompts or optimizers like DD, DSPy and others to improve your prompts yourself. You can filter out synthetic data and then use that for fine-tuning if you're really interested in fine-tuning or, or reinforcement learning.

**[13:12](https://www.youtube.com/watch?v=jxrGodnopHo&t=792s)** But you can also use these techniques online. Like, one of the things that you're gonna test to try today is a very simple but very effective technique that almost all big labs use, um, Google used it extensively, which is the, the idea that you crank up the temperature, you generate a bunch of responses instead of just one

**[13:29](https://www.youtube.com/watch?v=jxrGodnopHo&t=809s)** response. You can think of this as online reinforcement learning. Generate four or five responses, and then score those responses online and see which one's the best one. And you get a, a pretty decent lift just by doing this, like, without actually doing any changes to your prompts or models and so on.

**[13:44](https://www.youtube.com/watch?v=jxrGodnopHo&t=824s)** So that-- these are the kinds of things you can do, uh, with-- when, when you have a really good scoring system that you can lean on. So you get to try some of these techniques today.

**[13:53](https://www.youtube.com/watch?v=jxrGodnopHo&t=833s)** Um, but, but the key point is, don't think of evals as testing in the classic sense. Think of these as the primary place where domain knowledge lives. Um, and then, and then one of, one of the things like that I, I think, um, one of the attendees was pointing out is that t- right now, at this point

**[14:11](https://www.youtube.com/watch?v=jxrGodnopHo&t=851s)** in the AI industry, we have figured out a handful of standard evals, like you can think of simple helpfulness, harmfulness, hallucinations, and that doesn't really get you far enough.

**[14:23](https://www.youtube.com/watch?v=jxrGodnopHo&t=863s)** That's good enough to just sort of do a guardrail and make sure you're not doing anything wrong. But we're, we're moving into the world where we wanna build really good...

**[14:31](https://www.youtube.com/watch?v=jxrGodnopHo&t=871s)** Like, for example, if you're trying to build a trip plan, you, you, you're curious about like, you know, how, how to make that trip plan really be perfect. Like, one of the things I, I really hate about trip plans, if they're too-- like, not interesting enough.

**[14:43](https://www.youtube.com/watch?v=jxrGodnopHo&t=883s)** I'm looking at a trip plan, I wanna be excited about this place. Typically, when LLMs give me a trip plan, it's a very kinda, a very bland-ish, right? So now you're trying to build these sort of nuances in your applications, and that's the kind of stuff if you wanna evaluate.

**[14:57](https://www.youtube.com/watch?v=jxrGodnopHo&t=897s)** That's where, that's where the industry is gonna go. So how do you build like these much more nuanced evals? Uh, that, that's one of the places where these traditional evals fail.

**[15:06](https://www.youtube.com/watch?v=jxrGodnopHo&t=906s)** So as, as I went over, like start simple, iterate, see what's broken, and then improve, right? And so that's the other thing you get to try today is in a copilot-like setting, start with something, test it out with a handful of examples, maybe s- generate some synthetic examples, test it out with good examples, bad examples, see what's

**[15:27](https://www.youtube.com/watch?v=jxrGodnopHo&t=927s)** working, what's not, and then iterate. We have picked a relatively simple example for today because for workshop purposes, we wanted to keep it simple. But you can absolutely go and try it on fairly complex things, and, and there you can see a lot more of the nuances.

**[15:41](https://www.youtube.com/watch?v=jxrGodnopHo&t=941s)** Um, so yeah. So there are two parts of today's workshop. The first part is, um, setting up your scoring system, and the second part is once you've set up the scoring system and played with it and iterated on it in a copilot, trying to use it in a Colab.

**[15:58](https://www.youtube.com/watch?v=jxrGodnopHo&t=958s)** You would need a Google account and some, some proficiency in working with Colabs py-- and Python code. Um, we'll also introduce a spreadsheet component to this so that you can actually try to play around with this in a spreadsheet, um, so that y-you can easily make changes and test things out.

**[16:18](https://www.youtube.com/watch?v=jxrGodnopHo&t=978s)** Uh, one last thing I wanna hit on before we jump into the, the, the workshop is what, what is the scoring system? What is this idea of scoring system, right?

**[16:28](https://www.youtube.com/watch?v=jxrGodnopHo&t=988s)** Like, so just to give you a mental framing of it, um, s- ranking is scoring is evals, effectively. Um, well, that's one way to think about it. When Google does a search, what it's trying to do is it's scoring every document and seeing whether this is good or not, and then giving you the best document that's the

**[16:47](https://www.youtube.com/watch?v=jxrGodnopHo&t=1007s)** best for you. And that's not that different from ch-checking and scoring an LLM-generated content. And the way Google does it is by breaking this problem down into a ton of signals, right?

**[16:59](https://www.youtube.com/watch?v=jxrGodnopHo&t=1019s)** So you can imagine you're looking at SEO, you can look at document popularity, you're looking at title scores, whether the content is good or not, um, maybe feasibility of things, um, spam, you know, clickbaitiness, stuff like that, and then brings all of these signals together into a single score that combines these, these ideas.

**[17:17](https://www.youtube.com/watch?v=jxrGodnopHo&t=1037s)** Individual signals that you have are very easy to understand. You know what that is. You can inspect it very easily. It's not a complex prompt with some random score.

**[17:25](https://www.youtube.com/watch?v=jxrGodnopHo&t=1045s)** It's something that you can easily understand. But it all comes together into a single score. And that's the idea we are sort of bringing in. That's what we call a scoring system.

**[17:34](https://www.youtube.com/watch?v=jxrGodnopHo&t=1054s)** At the bottom level, things are very objective, tend to be deterministic, sometimes just Python code. But as you bring this up to the top, it becomes fairly subjective, and you can like bring these together into very complex ways.

**[17:47](https://www.youtube.com/watch?v=jxrGodnopHo&t=1067s)** Yeah. And I would just, uh, encourage you to think about like wh-why this, why, why this kinda-- why this could work, and, and we know it does work. Um- Some of what you will be struggling with with evals is just, like, you're not measuring the things you need to be measuring, so you have a little bit of

**[18:01](https://www.youtube.com/watch?v=jxrGodnopHo&t=1081s)** a comprehensive initi-issue. And so, like, the question is, like, how many metrics do you need to add? So I give the example, Google Search uses around three hundred signals.

**[18:08](https://www.youtube.com/watch?v=jxrGodnopHo&t=1088s)** Now, maybe you don't wanna be that sophisticated, but, like, Google does care about all those things. They care about, like, you know, the score of the site, they care about popularity, they care about content relevance, spam, porn seeking.

**[18:17](https://www.youtube.com/watch?v=jxrGodnopHo&t=1097s)** Well, they have all these classifiers, all these ways that they understand the content to then bring it together. What this gives you is, like, really visibility over your application and more and more ways to marry your own judgment into it.

**[18:27](https://www.youtube.com/watch?v=jxrGodnopHo&t=1107s)** So if, if instead you just go and say, "Hey, is this a helpful response?" Mostly what you're doing is delegating that, that eval to the LLM itself, right? Or to a rater who you're asking, like, "Hey, see if this is good."

**[18:38](https://www.youtube.com/watch?v=jxrGodnopHo&t=1118s)** But when you break this all down, you get some really nice properties where, like, your variance goes down a lot just because you're measuring way more objective things, so things are not, like, going back and forth all the time.

**[18:48](https://www.youtube.com/watch?v=jxrGodnopHo&t=1128s)** And it's very precise because, like, you're-- you get all these things and you add them together to a more high-fidelity score. And when you are analyzing the data, then you can, like, slice and dice by way finer grain things.

**[18:59](https://www.youtube.com/watch?v=jxrGodnopHo&t=1139s)** And that's kinda like why the system tends to work much better. And the best part of it is, as you iterate, you just add more signals. Like when... Th-this now doesn't leave you as like, "Oh, I either have evals or I don't have evals."

**[19:09](https://www.youtube.com/watch?v=jxrGodnopHo&t=1149s)** But, like, rather you just have a set of metrics that you keep adding over, over time as you discover what actually matters about your app. Oh.

**[19:26](https://www.youtube.com/watch?v=jxrGodnopHo&t=1166s)** Okay, uh, how do I do this?

**[19:30](https://www.youtube.com/watch?v=jxrGodnopHo&t=1170s)** Here, I'll hold it. [laughs] [laughs]

**[19:33](https://www.youtube.com/watch?v=jxrGodnopHo&t=1173s)** Um, okay, so I'll just quickly show you a demo of where you're gonna start today. Uh, give you some sort of basic ideas of what the kinds of things you would be doing, uh, and then, and then I'll just...

**[19:43](https://www.youtube.com/watch?v=jxrGodnopHo&t=1183s)** we, we, we should just get started, right? And so this is, uh, this is a copilot that helps you put together evalu-evals. That's the idea. Where I'm starting is basically just a system prompt.

**[19:53](https://www.youtube.com/watch?v=jxrGodnopHo&t=1193s)** This is... This application is basically a simple meeting summarizer. It takes, uh, a meeting transcript, talk-talking between multiple people, and then generates some sort of a structured JSON in the end, which is a summary with very specific, um, action items, key, key, uh, key insights, and then a title, right?

**[20:13](https://www.youtube.com/watch?v=jxrGodnopHo&t=1213s)** So it's a relatively simple thing. It's easy for you to inspect and see where things are not going, working and not working well. Um, so typically you would start with something like a system prompt.

**[20:22](https://www.youtube.com/watch?v=jxrGodnopHo&t=1222s)** You can also start with examples if you have a bunch of examples, or you can start with criteria itself. Um, and the, the first step is it would try to use this to build your scoring system.

**[20:36](https://www.youtube.com/watch?v=jxrGodnopHo&t=1236s)** Um...

**[20:39](https://www.youtube.com/watch?v=jxrGodnopHo&t=1239s)** Yeah. And, uh, this is doing exactly what was in that slide, which is trying to say, like, from that coarse-grained subjective thing, what are all the smaller things I can, I can suss out of, out of it?

**[20:49](https://www.youtube.com/watch?v=jxrGodnopHo&t=1249s)** Now, this uses a reasoning model. Like, if you drop this into a ChatGPT or so, uh, we just try to replicate that experience where you get these artifacts on the right-hand side, which are your...

**[20:57](https://www.youtube.com/watch?v=jxrGodnopHo&t=1257s)** is your actual scoring system. But if you think you just wanna do it, like, iteratively through your favorite, like, sort of chat interface, you can also do it. Just say...

**[21:05](https://www.youtube.com/watch?v=jxrGodnopHo&t=1265s)** Oops.

**[21:05](https://www.youtube.com/watch?v=jxrGodnopHo&t=1265s)** Go ahead.

**[21:06](https://www.youtube.com/watch?v=jxrGodnopHo&t=1266s)** Can we do it in reverse where we provide examples of input and output and ask it to score it?

**[21:10](https://www.youtube.com/watch?v=jxrGodnopHo&t=1270s)** Yes, exactly right. So right in front there is an Example button. You can start with example. You can give it actually hundreds of examples if you want, twenty examples.

**[21:20](https://www.youtube.com/watch?v=jxrGodnopHo&t=1280s)** Uh, and then it gets into a much more complex process of, like, figuring out these dimensions based on example. Or you can just copy-paste one or two examples in the prompt itself, and it'll, it'll generate it.

**[21:29](https://www.youtube.com/watch?v=jxrGodnopHo&t=1289s)** Um, the... this is just a starting point, by the way. That's the idea. It, it starts you somewhere, and now you're gonna iterate over it, and that's the exercise you will, you will spend time on.

**[21:38](https://www.youtube.com/watch?v=jxrGodnopHo&t=1298s)** I'll show you few things. Like, this is your scoring system. These are your individual, um, these are individual dimensions, is what we call it, or you can think of these as signals.

**[21:49](https://www.youtube.com/watch?v=jxrGodnopHo&t=1309s)** Uh, they're all questions, um, effectively. For example, this is a-- does the output include any insights from the meeting? That's a natural language question. Um, or you can a-have code, um, just Python code that we have generated.

**[22:04](https://www.youtube.com/watch?v=jxrGodnopHo&t=1324s)** You can edit this code however you want. Uh, y- this, this, uh, this, this is actually as simple as what this, this says. It's... When you, when you look at the actual code, the code is effectively just a bunch of questions, and you're sending these questions to our specialized foundation models that are designed for scoring and evaluation.

**[22:24](https://www.youtube.com/watch?v=jxrGodnopHo&t=1344s)** Um, so you'll get to play with this a bunch in the Colab. You can see what the form of it looks like. There's another thing that you would notice, that there's this idea of critical, major, and minor.

**[22:33](https://www.youtube.com/watch?v=jxrGodnopHo&t=1353s)** These are just weights. These are just ways-- ways for you to control what's important and what's not. The combination of this is done through, uh, a mathematical function that, that you can learn over time.

**[22:42](https://www.youtube.com/watch?v=jxrGodnopHo&t=1362s)** So you actually, eventually you would give it a bunch of examples and it'll learn it. But in this particular exercise, you have a little bit more control. And finally, once you have your scoring system, uh, done, uh, there is a way for you to integrate it into Google Sheets.

**[22:56](https://www.youtube.com/watch?v=jxrGodnopHo&t=1376s)** That's the thing that you're gonna play around with today, which is basically taking this criteria, moving it to a Google Sheet, and testing it against real examples. So here you're gonna work with synthetic examples.

**[23:07](https://www.youtube.com/watch?v=jxrGodnopHo&t=1387s)** You'll develop your scoring system, and then completely blinded to this, we have labeled dataset where users have said thumbs up, thumbs down on the summaries. You're gonna apply this, that scoring system and see how well it aligns with real, real thumbs up, thumbs down.

**[23:21](https://www.youtube.com/watch?v=jxrGodnopHo&t=1401s)** Um, so we don't know. Uh, it depends on you. You, you're, you're building your own scoring system, whether it aligns or not. Um...

**[23:28](https://www.youtube.com/watch?v=jxrGodnopHo&t=1408s)** Yeah. And, and th-this is a really interesting point and w-why evals start to get hard. Like, we, we call this workshop like solving the hardest challenge, which is metrics that actually work.

**[23:36](https://www.youtube.com/watch?v=jxrGodnopHo&t=1416s)** So this idea of, like, correlation ends up being really, really important. Metrics that work are not necessarily good metrics or bad metrics. They're either calibrated metrics or uncalibrated metrics.

**[23:45](https://www.youtube.com/watch?v=jxrGodnopHo&t=1425s)** And this is where, like, uh, at Google, for example, we had a lot of data scientists that we worked with, right? Because they were doing, like, all these correlation analyses and confusion matrices and such.

**[23:54](https://www.youtube.com/watch?v=jxrGodnopHo&t=1434s)** So pa-part of the challenge of, of, of good evals is just getting comfortable with the numerical aspect of these things. And of course, again, having a scoring system that dissects things into much simpler things makes it easier to analyze.

**[24:06](https://www.youtube.com/watch?v=jxrGodnopHo&t=1446s)** But you still have to think about those things, like does this actually correlate with goodness? Like, if it gives a high score, is this an actually a good score?

**[24:12](https://www.youtube.com/watch?v=jxrGodnopHo&t=1452s)** And that's a big part of the methodology. But the good news is, as, as Achin showed in the previous slide, once you have metrics you can trust, uh, like almost all of the rest of your stack gets radically simplified as a result.

**[24:24](https://www.youtube.com/watch?v=jxrGodnopHo&t=1464s)** Okay, so how do you use this copilot? It's created this. Maybe a place to start would be, you know, generate an example. This is a synthetic generation, uh,

**[24:34](https://www.youtube.com/watch?v=jxrGodnopHo&t=1474s)** um, happening behind the scenes. It's taking, uh, your system prompt and other information and trying to generate, uh, some sort of an example. And, and then, and then this example that is generated is scored, and you can see how these individual scores work.

**[24:49](https://www.youtube.com/watch?v=jxrGodnopHo&t=1489s)** Now you can start, uh, kind of testing this a little bit more. You can say, um, "Can you generate a bad example?" Um, and then it will, it will try to generate an example that's broken in some particular way.

**[25:03](https://www.youtube.com/watch?v=jxrGodnopHo&t=1503s)** It-- The, the copilot understands what you've done so far. It has the full context. It's using all of this information to kind of like sort of walk you through this.

**[25:11](https://www.youtube.com/watch?v=jxrGodnopHo&t=1511s)** So in this particular way-- like in this particular case, it created something that is missing a bunch of information. But you can even do things like, you know, specific things like, "Can you create, uh, an example that has broken JSON?"

**[25:27](https://www.youtube.com/watch?v=jxrGodnopHo&t=1527s)** Uh, so this is like basically example generation. That's one, one thing you can do here. The other thing you can do is you can make changes to your scoring system itself through the copilot.

**[25:39](https://www.youtube.com/watch?v=jxrGodnopHo&t=1539s)** So you can either go and ask the copilot to make changes to your, um... Anyway, this is a broken JSON example. You can go to the copilot and either ask it to change the Python code itself.

**[25:50](https://www.youtube.com/watch?v=jxrGodnopHo&t=1550s)** You can say, you know, "Can you update the Python code or-- and, and such of any of these things?" You can also ask it to remove or add dimens-dimensions.

**[25:57](https://www.youtube.com/watch?v=jxrGodnopHo&t=1557s)** Maybe you can say, "Can you generate a dimension that checks for the title to be less than twenty words?" And then the copilot can add these dimensions.

**[26:14](https://www.youtube.com/watch?v=jxrGodnopHo&t=1574s)** Go ahead. So let's say we add a feature to the product, the, the trip planner that also now does bookings for you. Uh-huh. So are you then adding that into the- Exactly ...

**[26:25](https://www.youtube.com/watch?v=jxrGodnopHo&t=1585s)** model as like a higher level? So now it's like more of an agent- Yes ... rather than that. Exactly. And, and what do you do? Do you just add it to your- You just ask the copilot and say, "I've updated.

**[26:34](https://www.youtube.com/watch?v=jxrGodnopHo&t=1594s)** Here's some, like, new examples. Can you add new dimensions to test these new examples?" Or, "We have changed things," and it automatically... I mean- It knows what layer? It knows what layer you're...

**[26:44](https://www.youtube.com/watch?v=jxrGodnopHo&t=1604s)** Exactly. Layer. Yeah. The other thing I would say is the copilot is very helpful if you want this sort of human-in-the-loop type process. Uh, but once you get comfortable with the system, what we see people doing is just use Colab to send large amounts of data and let our system figure things out on its own.

**[27:04](https://www.youtube.com/watch?v=jxrGodnopHo&t=1624s)** Uh, I, I find-- By personally, I find it very good to play with my scoring system here every so often to see if it's like working well, like maybe paste an example from, from a user and see how well it's working, and so on and so forth, so you can kinda go back and forth.

**[27:18](https://www.youtube.com/watch?v=jxrGodnopHo&t=1638s)** Uh, but, but most of our clients actually just fire off these, uh, long, long-running processes. Um. Yeah, I think maybe you wanna- So just- ... spreadsheets. Um, so anyway, so that's, uh...

**[27:31](https://www.youtube.com/watch?v=jxrGodnopHo&t=1651s)** So it just created this new, uh, title length thing for you. So you can like sort of play around with this, um, and it'll-- you can change the questions, you can remove dimensions, so on and so forth, right?

**[27:41](https://www.youtube.com/watch?v=jxrGodnopHo&t=1661s)** The last thing I would show before we get going is, uh, one of the things that you would do is we, we, we have pre-filled a spreadsheet in the, in the, in the workshop directions.

**[27:52](https://www.youtube.com/watch?v=jxrGodnopHo&t=1672s)** You will make a copy of that spreadsheet, and we have a spreadsheet integration where you can run our score inside a spreadsheet itself. You see there are other, other sort of places where you can use it.

**[28:03](https://www.youtube.com/watch?v=jxrGodnopHo&t=1683s)** I'm not gonna get into this, but you can use it for reinforcement learning, for example, using Unsloth integration. But there are other places you can actually integrate, uh, with Pi Scorer, uh, if...

**[28:13](https://www.youtube.com/watch?v=jxrGodnopHo&t=1693s)** Not sure if you're familiar with these. But basically, in the, in the Sheets integration, what you are going to do in this workshop is you can actually just copy this wholesale and put it into a new spreadsheet with the examples that are here.

**[28:26](https://www.youtube.com/watch?v=jxrGodnopHo&t=1706s)** What we are trying to do is just copy the criteria. So you're gonna build a criteria. Here's a copy signal, uh, s-sim, uh, icon. Just click on the copy icon and then go to the spreadsheet that we will-- which, which you have, replace the criteria that exist there with this criteria that you've created.

**[28:43](https://www.youtube.com/watch?v=jxrGodnopHo&t=1723s)** And then under Extensions, these directions are all in the, in the docs. I don't have to remember it. Under Extensions, you can go and call the scorer. The scorer's gonna run across about a hundred and twenty examples, and then you'll see a confusion matrix, which shows you how many times there's alignment on thumbs up, how many times

**[29:00](https://www.youtube.com/watch?v=jxrGodnopHo&t=1740s)** there's alignment on thumbs down, and how many times there's no alignment. And then you can play around in the spreadsheet itself, make changes to the dimensions, and see if you can bring the alignment closer.

**[29:09](https://www.youtube.com/watch?v=jxrGodnopHo&t=1749s)** So this gives you a sense of, um... Yeah, so this is the-- this is what a spreadsheet would look like. This is your criteria, um, which is basically just the English form, uh, the, the spreadsheet form of the English that you saw.

**[29:22](https://www.youtube.com/watch?v=jxrGodnopHo&t=1762s)** Can you zoom in? Oh, sorry. Is that better? Yeah. Okay. So like you can see, this is the label, the question. These are the weights. In the case of Python, there's Python code.

**[29:34](https://www.youtube.com/watch?v=jxrGodnopHo&t=1774s)** So this is what your criteria sheet looks like right now. This is the default one that we put in there for you, but you would replace it with your own.

**[29:41](https://www.youtube.com/watch?v=jxrGodnopHo&t=1781s)** This is the data. This, this basically has actually feedback, which is a thumbs up, thumbs down, which we got from users. Um, some of this is fairly complex, some of this is easy, so it's all kinds of different sort of mix of things.

**[29:52](https://www.youtube.com/watch?v=jxrGodnopHo&t=1792s)** And what you're gonna do is you're gonna select these two rows. This is the input, the output. And then in the extensions, uh, under here, you will have score selected ranges, which is gonna create a score.

**[30:02](https://www.youtube.com/watch?v=jxrGodnopHo&t=1802s)** And then you can look at the confusion matrix and see how it works. So that's sort of how... That's one part of the exercise. But you can easily go and make changes here or even test out by making changes to the data, you know, messing up your like, your JSON and seeing whether how that impacts things, and

**[30:18](https://www.youtube.com/watch?v=jxrGodnopHo&t=1818s)** so on and so forth. So that's, that's the first phase of our copilot, the, as of, of, of our workshop, and we'll talk about the second phase when we get started with that one.

**[30:26](https://www.youtube.com/watch?v=jxrGodnopHo&t=1826s)** Go ahead. Yeah, I'm just-

**[30:34](https://www.youtube.com/watch?v=jxrGodnopHo&t=1834s)** Examples or do teams run this on a subset or just, like, how do you do this at scale?

**[30:41](https://www.youtube.com/watch?v=jxrGodnopHo&t=1841s)** Right. So that, we'll, we'll hit a lot of that in the second part of our workshop. We will directly go into Python Colab code. Uh, we have, um... The, the SDK goes through a bunch of this, um, the details and best practices on how you do it.

**[30:57](https://www.youtube.com/watch?v=jxrGodnopHo&t=1857s)** But you will get to play with this o- uh, in, in this workshop. You, you c- you will... Our, our, our scorers are specifically designed for online workflows. These, like, twenty dimensions that you have, they score them all in sub twenty, like, fifty milliseconds.

**[31:13](https://www.youtube.com/watch?v=jxrGodnopHo&t=1873s)** So you can run on a very large scale. You can run it online, um, fairly easily, and we have batch processes and stuff like that set up for you, so you'll be able to play with that, create sets.

**[31:24](https://www.youtube.com/watch?v=jxrGodnopHo&t=1884s)** Um, typically you want to create eval sets which have a combination of hard, easy, medium, that kind of stuff. We're not gonna get into data generation, synthetic data generation that much, but our...

**[31:36](https://www.youtube.com/watch?v=jxrGodnopHo&t=1896s)** Uh, you'll play with it in the copilot. But the actual data generation stuff there, there's actually, um, documentation that we- you can follow up afterwards on how to create, like, easy, hard, medium sets for your testing purposes.

**[31:49](https://www.youtube.com/watch?v=jxrGodnopHo&t=1909s)** Uh, the best thing is to s- to sample from your logs some number of things and evaluate or just run it online. Majority of this, these kinds of quality checks at Google were run online, whether it's spam detection, whether it's, like, you know, which...

**[32:03](https://www.youtube.com/watch?v=jxrGodnopHo&t=1923s)** what, what decisions to make. That's the ideal place you wanna be. Most people, it's very difficult to kind of like sort of implement at that point. I think the challenge-- one of the biggest challenges with LLM as a judge is it's so expensive you can't run, run online.

**[32:15](https://www.youtube.com/watch?v=jxrGodnopHo&t=1935s)** So that's one of the things that this solves. Um,

**[32:19](https://www.youtube.com/watch?v=jxrGodnopHo&t=1939s)** all right. So... Oh, go ahead.

**[32:21](https://www.youtube.com/watch?v=jxrGodnopHo&t=1941s)** How this is different than LLM as a judge? Are you using additional API models or smaller APIs?

**[32:26](https://www.youtube.com/watch?v=jxrGodnopHo&t=1946s)** Um, so, so we had a bunch of discussion on this. Maybe I'll go very quick- quickly through these slides. Um, so,

**[32:36](https://www.youtube.com/watch?v=jxrGodnopHo&t=1956s)** so the, the, the-- these models are designed for high precision. Like, for example, if you run the same scorer twice on the same thing, it's not gonna give you different scores, exactly the same score.

**[32:44](https://www.youtube.com/watch?v=jxrGodnopHo&t=1964s)** With small variations, keep the same scores, right? It's highly designed for, like, super high precision. It's just the architecture of these, these models is, is desi- is, is, is basically, um, l- very low variance.

**[32:58](https://www.youtube.com/watch?v=jxrGodnopHo&t=1978s)** Um, they... The, the... Part of the reason is that they're using this bidirectional attention instead of, like, the typical decoder models attention. They have a regression head on top instead of, uh...

**[33:07](https://www.youtube.com/watch?v=jxrGodnopHo&t=1987s)** To- token generations, it's not autoregressively generating tokens, which has a lot of, like, weirdness that happens to it. They did a lot of post-hoc, uh, explanation for scores. They'll come up with a score, then they'll try to justify the score.

**[33:18](https://www.youtube.com/watch?v=jxrGodnopHo&t=1998s)** That doesn't happen. The other thing is these models have been, uh, trained on, um, a lot of data, like, you know, billions and billions of tokens, which are only for scoring the different kinds of contents, a coding content, other type of content.

**[33:31](https://www.youtube.com/watch?v=jxrGodnopHo&t=2011s)** So these are-- these generalize really well across, but that also stabilizes them quite a bit. Um, the, the one thing that I would say, which is really nice, is the interface is very nice.

**[33:43](https://www.youtube.com/watch?v=jxrGodnopHo&t=2023s)** It basically just... You ask a question and give it the, the data, and it will answer the question with a score, and then you can inspect the score and understand why, why it gave you that score.

**[33:52](https://www.youtube.com/watch?v=jxrGodnopHo&t=2032s)** So it's a fairly simple interface. There's no, like, prompt tuning and so on and so forth. Because in this particular case, when you're evaluating, prompt tuning doesn't really like...

**[34:00](https://www.youtube.com/watch?v=jxrGodnopHo&t=2040s)** It's not very natural. Like, you know, how do you explain a rubric to, to a model? So these models understand internally why should this score high, why shouldn't they score high.

**[34:10](https://www.youtube.com/watch?v=jxrGodnopHo&t=2050s)** And then these things come together, uh, using, uh, um, a, a fairly sophisticated model which is like a extension of generalized additive model, which brings all of these different signals together, um, by weighting them based on your thumbs up, thumbs down data.

**[34:25](https://www.youtube.com/watch?v=jxrGodnopHo&t=2065s)** So this is a process called calibration, where you give it a bunch of data and it understands what's important, what's not. What should I-- Some-- If something fails, I should fail everything, for example, spam.

**[34:35](https://www.youtube.com/watch?v=jxrGodnopHo&t=2075s)** But if it succeeds, I shouldn't contribute. Those kinds of decisions, it makes those decisions for you based on the data. So that's sort of... It's, it's a much more advanced way of doing evals, and they're sort of ground up built for eval purposes.

**[34:50](https://www.youtube.com/watch?v=jxrGodnopHo&t=2090s)** It gives them that sort of stability that you desire. And the, and the reason they're very fast is because when you use bidirectional attention, you can build much more denser embeddings.

**[34:58](https://www.youtube.com/watch?v=jxrGodnopHo&t=2098s)** So with fewer parameters, you can get fairly high quality scores. Go ahead.

**[35:03](https://www.youtube.com/watch?v=jxrGodnopHo&t=2103s)** Does it work well with other languages?

**[35:06](https://www.youtube.com/watch?v=jxrGodnopHo&t=2106s)** Uh, right now we have trained it with a handful of languages. Uh, we are, we are pretty soon going to release a model, um, with multi-lang- multilingual capabilities. We don't support multimodal yet, but this is in our roadmap, right?

**[35:22](https://www.youtube.com/watch?v=jxrGodnopHo&t=2122s)** So right now it's English and a few languages, and then we're gonna expand it beyond that.

**[35:26](https://www.youtube.com/watch?v=jxrGodnopHo&t=2126s)** Mm-hmm. Um, let- let's kick it... We should kick off the workshop, and then we'll pass it on, and we can just answer all the questions as well. Um, do you just wanna share the doc?

**[35:34](https://www.youtube.com/watch?v=jxrGodnopHo&t=2134s)** I'll just, uh-

**[35:36](https://www.youtube.com/watch?v=jxrGodnopHo&t=2136s)** Again, reminder, it's like withpi.ai/workshop.

**[35:40](https://www.youtube.com/watch?v=jxrGodnopHo&t=2140s)** I'll just share the doc here as well so that you all can see it.

**[35:43](https://www.youtube.com/watch?v=jxrGodnopHo&t=2143s)** Yeah. I'll also put it in the Slack channel for everybody.

**[35:45](https://www.youtube.com/watch?v=jxrGodnopHo&t=2145s)** Um, but please get started and let us know.

**[35:55](https://www.youtube.com/watch?v=jxrGodnopHo&t=2155s)** Um, sorry. Uh, some people maybe have already started working with the Colabs, I've seen. Um, but, uh, if... I'll quickly show others, uh, what,

**[36:07](https://www.youtube.com/watch?v=jxrGodnopHo&t=2167s)** um, what, what the second phase of the exercise is about. Um, but of course, we can continue all of this going forward. Uh, how do I project this?

**[36:19](https://www.youtube.com/watch?v=jxrGodnopHo&t=2179s)** Um, so-

**[36:19](https://www.youtube.com/watch?v=jxrGodnopHo&t=2179s)** Um, so the s- the second part of the exercise... By the way, we, we may not have enough time to wrap it all up here, but the second part of the exercise, feel free to do it on your own.

**[36:29](https://www.youtube.com/watch?v=jxrGodnopHo&t=2189s)** The Colab is available for you, so you can, you can, you can use this. Um, this Colab, um,

**[36:36](https://www.youtube.com/watch?v=jxrGodnopHo&t=2196s)** this, this is a pre-prepared Colab, um, and

**[36:44](https://www.youtube.com/watch?v=jxrGodnopHo&t=2204s)** I don't know if you can see this, but basically this particular Colab will take you through these multiple steps. And a lo- lot of people ask me questions about how to use it in code, so I just wanna quickly go over it.

**[36:55](https://www.youtube.com/watch?v=jxrGodnopHo&t=2215s)** Um, this is some basic installation. This is your scoring spec. This is, this is where all of your intelligence is gonna live. Again, this is a relatively simple example, so it's a relatively simple scoring spec.

**[37:05](https://www.youtube.com/watch?v=jxrGodnopHo&t=2225s)** But the way you get this spec is basically over here, you get into code, you copy it, and you put it into your Colab, right? So this is basically how you get the spec here.

**[37:16](https://www.youtube.com/watch?v=jxrGodnopHo&t=2236s)** It's all in natural language spec, uh, with some Python code in there.

**[37:21](https://www.youtube.com/watch?v=jxrGodnopHo&t=2241s)** This is what you'll change. This is what you'll tweak. This is where everything is going to be. And what you're now doing in this particular Colab, which you can literally click through it, and you don't have to do anything more than that, but or you can play around with it a whole bunch, is...

**[37:36](https://www.youtube.com/watch?v=jxrGodnopHo&t=2256s)** One is we have some datasets, public, public datasets on Hugging Face, which has the thumbs up, thumbs down data. This is the same data if you've seen the sheet.

**[37:43](https://www.youtube.com/watch?v=jxrGodnopHo&t=2263s)** That's the same data over here. You-- it-- you, you-- this Colab is loading that data, running the scorer on it, returning your results, um, and then building a similar confusion matrix that you saw there, which indicates how well, well-aligned your scores are.

**[37:59](https://www.youtube.com/watch?v=jxrGodnopHo&t=2279s)** So just getting you warmed up. Uh, then you can use it to compare models. This is where, like, really interesting stuff starts happening, right? So in this particular case, we are comparing one point five and two point five models.

**[38:11](https://www.youtube.com/watch?v=jxrGodnopHo&t=2291s)** You can see that two point five has a slightly higher score than one point five for this particular task. But because two point five is mostly for reasoning, there's not that much of a delta here.

**[38:21](https://www.youtube.com/watch?v=jxrGodnopHo&t=2301s)** If you go to smaller models, uh, like some of the, the, the, the mini models like the Claude Haiku, you could see a-- you'll see a much bigger delta between the quality based on your own scoring system.

**[38:31](https://www.youtube.com/watch?v=jxrGodnopHo&t=2311s)** So now you can eva-- use your scoring system for evaluating different models. What this is doing is it's taking about, you know, ten examples,

**[38:40](https://www.youtube.com/watch?v=jxrGodnopHo&t=2320s)** calling these five different models, generating responses, and then scoring them using our scoring system, right? So that's a model comparison. The other aspect is to try different prompts. Um, people change their system prompts, but they're worried about, um, when they change it, what would happen.

**[38:57](https://www.youtube.com/watch?v=jxrGodnopHo&t=2337s)** This is the right way to kinda make sure that you're not regressing. You have your scoring spec. You try different system prompts, see if your scores are going down on your, on your test set.

**[39:07](https://www.youtube.com/watch?v=jxrGodnopHo&t=2347s)** So again, taking ten examples just to demonstrate how you compare them. Uh, here's-- like we, we created a bad and a good prompt just to kinda accentuate this. So like bad prompts getting much lower score than good prompts on this particular task.

**[39:21](https://www.youtube.com/watch?v=jxrGodnopHo&t=2361s)** Uh, this is the one that I, uh, that, that I'm very excited about because it brings you into the online world and how to actually do this online, where you're taking this one particular transcript and you are testing it out with different number of samples.

**[39:34](https://www.youtube.com/watch?v=jxrGodnopHo&t=2374s)** So if you're-- if you use just one sample, which is typically what you do, generate one response with a temperature of point seven, you get a particular score. But as you up the, the number of samples, what it's doing behind the scenes is creating three or four, four of those responses.

**[39:52](https://www.youtube.com/watch?v=jxrGodnopHo&t=2392s)** Each one is a different response, and then ranking them using our-- the Pi scoring system that you just built and picking the one that's best. And what you would see is as you increase the number of examples, you'll see the score steadily going up, the response quality going up.

**[40:05](https://www.youtube.com/watch?v=jxrGodnopHo&t=2405s)** So this is, uh, m-- literally, like you can click through this in the Colab and run through it, and you don't-- won't need anything else. But it is a bunch of options for you to play around with this right now, later.

**[40:17](https://www.youtube.com/watch?v=jxrGodnopHo&t=2417s)** Just wanna introduce this to you guys before, um, before you all disappear. [upbeat music]
