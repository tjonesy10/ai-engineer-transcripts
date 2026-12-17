---
title: "How Zapier Builds AI Products and Features with the Help of Braintrust: Ankur Goyal & Olmo Maldonado"
video_id: "fOtTHWeU6B8"
url: "https://www.youtube.com/watch?v=fOtTHWeU6B8"
upload_date: "2024-11-07"
date_precision: "exact"
duration: "14:59"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2704
---

# How Zapier Builds AI Products and Features with the Help of Braintrust: Ankur Goyal & Olmo Maldonado

[Watch on YouTube](https://www.youtube.com/watch?v=fOtTHWeU6B8) · uploaded 2024-11-07 · 14:59 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/fOtTHWeU6B8-zapier-builds-ai-products-features-help-braintrust))

## Transcript

**[00:00](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=0s)** [upbeat music] My name is Olmo Maldonado.

**[00:15](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=15s)** I am from Zapier. Um, I promise I am not an open source LLM. [laughs] My name is Olmo. Um, I've been at Zapier for over seven years. Um, I apologize for all the bugs that I've introduced that may have affected you, and if you happen to have any bugs that you wanna report, I'd be happy to take that

**[00:33](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=33s)** in and start working on them. Uh, you name it, I've been part of the team, so, um, you know, feel, feel free to come by and talk to me about it.

**[00:41](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=41s)** I'm a lucky husband and father, and, uh, I've been playing some golf lately, and I don't know why I'm doing that. [laughs]

**[00:49](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=49s)** Hey, everyone. Um, I'm Ankur. Uh, I, I actually went through Hamel's journey, I think. I built eval tooling at my last startup, Impira, and then when I led the AI team at Figma, and that's what led to Braintrust.

**[01:02](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=62s)** Um, actually, Braintrust started, uh, kind of as a collaboration with our friends at Zapier, uh, who were our first users, um, and it's been a lot of fun since.

**[01:11](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=71s)** Uh, I'm also a husband, um, not yet a father, uh, but a proud older brother, and also a reluctant golf player. Um, I hope to, uh, play against Olmo and beat him someday.

**[01:22](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=82s)** All right, cool. So today it's gonna be a lot of storytelling. I'm not here to prophesize what you should be doing. I'm just gonna share what we've done that has worked for us, and I'm hoping to actually learn a lot from you all as well of what is working for you and something that we should try ourselves.

**[01:41](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=101s)** I know I've already learned a lot from the conference, so I'm hoping that you all learn something from this talk. Um, we'll go over what we're doing at Zapier, the tech that is going on at Braintrust, and a couple of examples of how what they've done has really helped us to make a good product.

**[01:57](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=117s)** So if you're not familiar, or actually just have a quick poll, how many folks here use Zapier?

**[02:05](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=125s)** All right.

**[02:05](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=125s)** Nice.

**[02:05](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=125s)** A good number of folks. Appreciate that. Thank you for your support. If you're not aware, there's actually over 7,000 apps of your favorite ones, um, online. We make it very low-code to no-code to integrate with all of them.

**[02:19](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=139s)** Um, on the right you can kinda see how the workflow works, and we'll do it in a reliable way to make sure it's mission critical and everything. Now, we have a lot of AI integrations.

**[02:30](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=150s)** At this point, I'm happy to say per day we're doing over 10 million tasks. So if you haven't tried us out, please give it a try as well as, uh, use all the integrations with AI.

**[02:43](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=163s)** Uh, here are the apps that we, uh, the products that we have built with AI. I'll only talk about the first two with the AI Zap Builder and Zapier Copilot, but I would strongly encourage for you guys to explore all the other new products that we have available.

**[02:57](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=177s)** Uh, Central in particular, shout out to my colleagues that are here, um, it's a bot framework, so you can make your own bot, connect to over all of your, um, apps that you have online.

**[03:07](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=187s)** So, um, yeah. If you want to learn more, uh, please go to zapier.com/ai.

**[03:15](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=195s)** Really quickly about Braintrust. We'll keep the propaganda brief. Um, Braintrust is the end-to-end developer platform that some of the world's best AI teams use, including Notion, Airtable, Instacart, Zapier, Vercel, uh, and many others.

**[03:30](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=210s)** Um, and basically if you break that down, uh, there are three things that we're really focused on today. One is helping you do evals incredibly well. Um, Olmo's gonna talk about how they do evals, which I think is probably the best way to actually learn about that.

**[03:44](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=224s)** Uh, we also help you with observability, and I think it's really important that you build, uh, your stuff in a way that evals and observability, there's, there's actually kind of, um, a continuum across them.

**[03:56](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=236s)** And so, uh, we are really kinda focused on that problem. Um, and then the last thing is we help you build really, really great prompts. Uh, and there's a bunch of tools, um, around that.

**[04:06](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=246s)** Yeah. Yeah, so this is what it looks like to work at Zapier. Um, we want to get the prototype as early as possible to the user. We take an iterative approach.

**[04:16](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=256s)** Um, we will get some things wrong, and we hope to learn from them and just keep improving the product as fast as possible. Uh, we make adjustments through our evals, and evals are the way that we make decisions.

**[04:29](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=269s)** It didn't used to be that case. So if you haven't played with it, this is the AI Zap Builder. You give us a prompt, as you see there. We'll do our best to make a Zap for you, and when you click Try It, there's your Zap.

**[04:42](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=282s)** Um, it will do, uh, many other things as well, uh, like field mapping and so forth. So what we learn from this experience is, how do we go about knowing how well is this product, you know, delivering Zapier to the customer?

**[04:58](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=298s)** Over 7,000 products, the long tail of integrations is vast, so how well are we doing it? One of the things that we did that has worked for us that I would encourage for you all to do as well is involve the product managers.

**[05:11](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=311s)** Involve the, your product side of things to be part of the conversation. This is an engineering problem as well as a product problem, and you can see here in this, uh, screenshot our P0 priority, the things that we wanted to make sure that our AI Zap Builder was able to produce.

**[05:27](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=327s)** We wanted to make sure the triggers, actions were working as you'd expect. We don't want the re- in, like, the wrong step in the wrong place, and we wanted to make sure the top 25 apps were supported and that they were done in an eloquent way, like, correct way.

**[05:41](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=341s)** Um, and yeah, we have even, uh, internal Zapier, uh, apps, like Paths and, uh, Filters. We want them to work as well. So all of this had to be in our eval suite in some way or form.

**[05:55](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=355s)** This is our, um, framework that we built in-house with the help of Braintrust. Um-

**[06:02](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=362s)** We have synthetic data from our corporate accounts that we use for seeding the evals, and we use that to get going with all of that coverage that you saw before.

**[06:12](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=372s)** Um, what we do is we load that data from Braintrust actually, that is hosting us, and we, we take that and run that on a CI basis as well as a manual basis.

**[06:22](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=382s)** And we have our own little runner that essentially kind of does a load test against all of our AI providers every single time that we run this. Um, so it's been really incredible to take all of this data, run it, report on it, and, uh, start ex- acting on the things that we've seen.

**[06:40](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=400s)** Uh, we also have these custom graders that the previous speaker had mentioned. They're both logic-based as well as, um, LLM-based. Uh, and in general, what we're trying to do is make sure that that criteria that you saw before is being tested um, and that we are actually acting on what we wanted to see.

**[06:58](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=418s)** So here's an example, uh, of all the different runs that we've had. Um, as you can see, it's pretty often that we run it. We want to make sure that if any regressions happen, that we act on them quickly.

**[07:11](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=431s)** Um, I'll actually go over one of those cases in a bit. And, uh, this is really easy for us to act on it. We can see this is, uh, an ex- screenshot of Maggie's project for the, for the Za- uh, Zap AI Builder and, you know, as mentioned earlier, we have observability thanks to Braintrust.

**[07:30](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=450s)** We can see within it, um, what happened, what were the inputs, what were the outputs, as well as compare the pink and green, hopefully you all can see it.

**[07:38](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=458s)** It's actually comparing against previous runs as well and trying to find, huh, what, what went down, what went up, and so forth. Um, and yeah, this is just showing that even further with all of our different graders, the scores, if you will, of, like, the different things that we're looking for.

**[07:53](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=473s)** We wanna make sure that the ones that we care most about are being highlighted and that we do something about it.

**[07:59](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=479s)** So after all this work of creating the eval suite and running them continuously, I can say that before this, we just had seven unit tests. So seven unit tests that were run manually by devs, and now we have over eight hundred of them, and they're all run, um, part of this merge request, as well as on a

**[08:18](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=498s)** continuous basis. And we get alerted on if any regress. So a lot better coverage there. This has led us to improve nearly three hundred percent of our accuracy. I will say that is not saying that we're at a hundred percent.

**[08:32](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=512s)** Um, we still have a lot of work there. Uh, but it is, uh, fortunate that we were able to improve with this process that we created. Now, we're very thankful for our customers.

**[08:42](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=522s)** These are just a few shout-outs of how they have received that product. Um, this is using an older UI, but it's essentially the same product. Now, one thing about that product is a single-shot approach can only take us so far.

**[08:56](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=536s)** So this is the next iteration. As you all might imagine, it's a chat interface. We want to allow the user to interact with the editor as they're happening, so a progressive iterative approach.

**[09:08](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=548s)** Um, you can see in the demo here, the GIF that, um, we're-- we not only did the same prompt that y- that we did before, but we're also testing steps.

**[09:17](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=557s)** We're also configuring fields, um, all as quickly as possible to the user. This is actually not sped up, so we're really happy so far with the performance that we're getting out of this thing.

**[09:28](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=568s)** Um, but yeah. The problem with it though, now that it's in a, kinda like an agent framework with multiple tools that it calls, we couldn't see what was the critical path.

**[09:37](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=577s)** What is the things that we need to improve now to make the accuracy even better, to make the experience better? And this is where, again, Braintrust came in. They, they have tracing capabilities.

**[09:47](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=587s)** This allowed us to break down the request from very granular observability to a very gran-- uh, fine, uh, fine, um, uh, look into the problem. And just as you would expect, you can actually see the inputs and outputs of a chat completion, the tokens, the time to response.

**[10:04](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=604s)** Um, you name it, it's available. And we can quickly iterate on that one as well with a play, with a playground that they have. I'm not showing that, but just wanted to showcase that it's really easy as developers to go into it and really understand what is going on with, uh, with the performance of the, uh, of

**[10:21](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=621s)** the copilot. So one of the things that ended up happening with the copilot is, you know, early on, because we wanted to get to market first, we wanted to, um, just do GPT-3.5 Turbo.

**[10:34](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=634s)** And, you know, we, uh, we started testing different models. And this y- view that you're seeing here was manually made for us so that we can get a better sense of, you know, the performance of different models across different tools and as you change those tools, what is the performance characteristic overall.

**[10:53](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=653s)** And we settled on GPT-4 Turbo for our message router that we call. And unfortunately, that came at a cost of performance. That was a lot slower than before. Uh, but at least we were able to provide some guarantees to our customers on accuracy.

**[11:09](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=669s)** That led us to want to make that better, and we-- our evals started to show a regression. We were wondering what happened, and the reason for that was we switched to 4o.

**[11:22](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=682s)** Now, you might have already heard from the conference that 4o is... You need to be careful with it. And yeah, we actually stumbled on that one. But I can say that with few changes that we had to make and a couple of parameters that we added to the OpenAI, um, calls, we're kind of back to the same

**[11:39](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=699s)** performance that we were before. And that's what I wanna talk to you about right now. So as you know, we can see all the examples or all the different runs that we had with the experiments.

**[11:51](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=711s)** We noticed beforehand that we were eighty percent or better in most of our scores. Um, after the change to the GPT-4o- All of that regressed below s- 80%. So we were really worried that, you know, we wanted the performance benefits and the cost benefits, but we didn't want to lower our scores.

**[12:08](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=728s)** So what should we do? Uh, this is showcasing some of the work that my colleague, uh, Maggie Cody had. So, uh, shout out to her for her hard work in this.

**[12:17](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=737s)** You can kinda see that all of our scores went down, and we can clearly see that there's a pattern to this. Like, what is going on with it? Like, drilling in further, we noticed that, you know, the 22 regressions that happened in here were all related to, uh, the, the OpenAI deciding to, like, forget our system prompt

**[12:37](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=757s)** in some way or, like, to give an, an answer back that we didn't want to see or do. It just... In some ways, we, we had prompts that were too fine-tuned to GPT-3.5 Turbo.

**[12:48](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=768s)** So we had to kinda regress our engineering, if you will, our prompt engineering, and that ended up l- allowing us to actually go back to the numbers that we were at.

**[12:58](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=778s)** So this is the example of that prompt, how we were a lot more elaborate with how we were, uh, asking the GPT-3.5 to, like, respect our wishes, and afterwards, we actually just relaxed it a lot more.

**[13:12](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=792s)** Th- um, and again, trial and error, really quickly iterating on that loop that I mentioned earlier, and that is what led us to make these discoveries. Now, the other thing that I mentioned, just to showcase that, is, you know, we made a change to the tool choices.

**[13:28](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=808s)** We deprecated the functions usage over to the tool_choice. Um, that tool_choice auto is actually an asterisk there because we are also going to experiment with making that required.

**[13:38](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=818s)** So that's coming up next. So yeah, overall, after those changes, we can see immediately that most of our scores went up. Uh, we're really happy that for us it's really easy to compare back and forth with, uh, previous runs.

**[13:52](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=832s)** That's what's going on here on the top.

**[13:55](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=835s)** And, um, since then, we've been able to adopt GPT-4o. We still have more work to do there, like I mentioned, but it's, it's an iterative approach. Um, before this, this adoption, we were around 14 seconds, and now we're at three seconds for a stream-based, um, uh, copilot.

**[14:15](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=855s)** And of course, we had a lot more reduction as we did before or with this. So in conclusion, I just wanted to share some of our stories of how we've worked with Braintrust, um, from the very beginning to make a great product.

**[14:28](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=868s)** Um, really we, we couldn't be happier working with them and, um, I don't know. There's not much mos- more to say to that. High five. Yeah. [laughs]

**[14:38](https://www.youtube.com/watch?v=fOtTHWeU6B8&t=878s)** So yeah. Thank you. [applause] [upbeat music]
