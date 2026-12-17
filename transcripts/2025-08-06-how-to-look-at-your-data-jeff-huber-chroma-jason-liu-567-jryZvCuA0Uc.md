---
title: "How to look at your data — Jeff Huber (Chroma) + Jason Liu (567)"
video_id: "jryZvCuA0Uc"
url: "https://www.youtube.com/watch?v=jryZvCuA0Uc"
upload_date: "2025-08-06"
date_precision: "exact"
duration: "19:23"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4015
---

# How to look at your data — Jeff Huber (Chroma) + Jason Liu (567)

[Watch on YouTube](https://www.youtube.com/watch?v=jryZvCuA0Uc) · uploaded 2025-08-06 · 19:23 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/jryZvCuA0Uc-look-at-your-data-what-look-measure))

## Transcript

**[00:00](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=0s)** [upbeat music] All right.

**[00:15](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=15s)** Welcome, everybody. Um, I'm Jeff Huber, the co-founder and CEO of Chroma, and I'm joined by Jason. We're gonna do a two-parter here. We're really gonna pack in the content.

**[00:23](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=23s)** It's the last session of the day, and so we thought we'd give you a lot. Um, everything in this presentation today is open source and code available, so we're also not selling you any tools.

**[00:34](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=34s)** Um, and so there'll be QR codes and stuff throughout to grab the code. So let's talk about how to look at your data. Um, all of you are AI practitioners.

**[00:43](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=43s)** Um, you're all building stuff, and, uh, this probably-- these questions probably resonate quite deeply with you. Uh, what chunking strategy should I use? Is my embedding model the best betting- embedding model for my data, um, and more.

**[00:56](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=56s)** And our contention is that you can really only manage what you measure. Again, I think Peter Drucker is the original who coined that, so I can't take too much credit, um, but it certainly is still true today.

**[01:06](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=66s)** So we have a very simple hypothesis here, which is you should look at your data. Um, the goal is to say, look at your data, I think at least fifteen times this presentation, so that's two.

**[01:15](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=75s)** Um, and great measurement ultimately is what makes systematic improvement easy, and it really can be easy. It doesn't have to be super complicated. So I'm gonna talk about part one, how to look at your inputs, and then Jason's gonna talk about part two, how to look at your outputs.

**[01:30](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=90s)** So let's get into it. All right. Looking at your inputs, how do you know whether or not your retrieval system is good? And how do you know how to make it better?

**[01:40](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=100s)** Um, there are a few options. Um, there is guess and cross your fingers. That's certainly one option. Um, another option is to use LLM as a judge. You're using, you know, some of these frameworks where you're checking factuality and other metrics like this, and they cost six hundred dollars and take three hours to run.

**[01:57](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=117s)** If that is your preference, you certainly can do that. Um, you can use public benchmarks. So you can look at things like MTEB to figure out, oh, which embedding model is the best on English.

**[02:06](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=126s)** Uh, that's another option. Um, but our contention is you should use fast evals, and I will tell you exactly what fast evals are. All right, so what is a fast eval?

**[02:16](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=136s)** Um, a fast eval is simply a set of query and document pairs. So the first step is, if this query is put in, this document should come out. Uh, a set of those is called a golden dataset.

**[02:30](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=150s)** And then the way that you measure your system is you put all the queries in, and then you see, do those documents come out? Um, and obviously, you can retrieve five or retrieve ten or retrieve twenty.

**[02:41](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=161s)** It kind of depends on your application. Um, it's very fast and very inexpensive to run, and this is very important because it enables you to run a lot of experiments quickly and cheaply.

**[02:50](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=170s)** Um, you know, I'm sure all of you know that, like, experimentation time and your energy to do experimentation goes down significantly when you have to click go and then come back six hours later.

**[03:01](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=181s)** Um, all of these metrics should run extremely quickly for pennies.

**[03:06](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=186s)** So maybe you don't have yet-- You have your documents, you have your chunks, you know, you have your stuff in your retrieval system, uh, but you don't have queries yet.

**[03:13](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=193s)** That's okay. Um, we found that you can actually use an LLM to write questions, and write good questions. Um, you know, I think just doing naive, like, "Hey, LLM, write me a question for this document," not a great strategy.

**[03:27](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=207s)** However, we found that you can actually teach LLMs how to write queries.

**[03:32](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=212s)** Um, these slides are getting a little bit cropped. I'm not sure why, but we'll make the most of it. Um, to give you an example, so this is actually a, um, example from one of the MTEB da-- uh, kind of the golden datasets around, uh, embedding models or the benchmark datasets.

**[03:46](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=226s)** Um, this also points to the fact that, like many of these benchmark datasets are overly clean, right? What is a pergola used for in a garden? And then the beginning of that sentence is a pergola in a garden, dot, dot, dot, dot, dot.

**[03:57](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=237s)** Um, real world data is never this clean. Um, so what we did in this report, um, the link is in a few slides, um, we did a huge deep dive into how can we actually align queries that are representative of real world queries.

**[04:11](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=251s)** It's too easy to trick yourself into thinking that your system's working really well with synthetic queries that are overly specific to your data. Um, and so what these graphs show is that we're actually able to semantically align the specificity of queries synthetically generated to real queries that users might ask of your system.

**[04:29](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=269s)** So what this enables is, you know, if a new, cool, sexy embedding model comes out, and it's doing really well in the MTEB score, and everybody on Twitter is talking about it, instead of just, you know, going into your code and changing it and guessing and checking and hoping that it's gonna work, um, you now can empirically

**[04:44](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=284s)** say whether it's good, better or not for your data. Um, and you know, the kind of example here is quite contrived and simple, um, you know, but you can actually look at the actual success rate.

**[04:53](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=293s)** Okay, great. These are the queries that I care about. Do I get back more documents than I did before? If so, maybe you should consider changing. Now, of course, you need to re-embed your data.

**[05:02](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=302s)** That service could be more expensive. It could be slower. The API for that service could be flaky. There's a lot of considerations, obviously, when making very good engineering decisions.

**[05:10](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=310s)** Um, but clearly the North Star of, like, success rate of how many documents did I get for my queries, super fast and super useful, and makes your improvement of your system much more systematic and deterministic.

**[05:22](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=322s)** All right. So we actually, uh, worked with Weights & Biases, um, looking at their chatbot, um, to kind of ground a lot of this work. So what you see here is for the Weights & Biases chatbot, um, you can see four different embedding models, and you can see the recall at ten across those four different embedding models.

**[05:40](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=340s)** And then I'll point out that, uh, blue is ground truth, so these are actual queries that were logged, um, in Weave and then sent over. And then there's generated.

**[05:48](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=348s)** These are the ones that are synthetically generated. And what we want to see is a few things. We want to see that those are pretty close, and we want to see that they are always the same kind of in order of accuracy, right?

**[05:57](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=357s)** We don't want to see any, like, big flips between, um, ground truth and generated. And, uh, we're really happy to see that we found, uh, that answer. Now, there are a few fun findings here, which is-- And of course, they're gonna get cropped out, but that's okay.

**[06:11](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=371s)** Um, number one, uh, the original embedding model used for this application was actually text-embedding-3-small. Um, this actually performed the worst out of all the embedding models that we evaluated just for, in this case, um, and so probably wasn't the best choice.

**[06:25](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=385s)** Um, the second one was that actually, if you look at MTEB, jina-embeddings-v3 does very well in English. It's like, you know, way better than anything else. But for this application, uh, it d- didn't actually perform that well.

**[06:36](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=396s)** Uh, it was actually the voyage-3-large model which performed the best, and that was empirically determined by actually running this fast eval and looking at your data. That's number three.

**[06:47](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=407s)** All right, so if you'd like access to the full report, um, you can scan this QR code. It's at research.szystro.com. There's also an adjoining video, which is kind of screenshotted here, which goes into much more detail.

**[06:56](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=416s)** There are full notebooks with all the code. It's all open source. You can run it on your own data and, um, hopefully this is helpful for you all thinking about how, again, you can systematically and deterministically improve your retrieval systems.

**[07:08](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=428s)** And with that, I'll hand it over to Jason.

**[07:10](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=430s)** Thank you. So, you know, if you're working with some kind of system, there's always going to be the inputs that we look at. And so we talked about maybe thinking about things like retrieval, how does the embeddings work?

**[07:20](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=440s)** But ultimately, we also have to look at the outputs, right? And the outputs of many systems might be the outputs of a conversation that has happened, a, you know, ex- an agent execution that has happened.

**[07:29](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=449s)** And the idea is that if we can look at these outputs, maybe we can do some kind of analysis that figures out, you know, what kind of product should we build?

**[07:36](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=456s)** What kind of, uh, portfolio of tools should we develop for our agents, and so forth. And so the idea is, you know, if you have a bunch of queries that users are putting in, or even, even a couple of hundred of conversations, it's pretty good to just look at everything manually, right?

**[07:50](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=470s)** Think very carefully about each interaction, and then only use these models, uh, when they make sense. And then oftentimes when I say this, they can say, "You know what?

**[07:58](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=478s)** Why don't we just put everything in o3?" And then here, generally only use the language models if you think you're not smarter than the language model.

**[08:06](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=486s)** Then when you have a lot of users and a, a, a actual good product, you might get thousands of queries or tens of thousands of conversations, and now you run into an issue where there's too much volume to manually review.

**[08:17](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=497s)** There's too much detail in the conversations, and you're not really gonna be the expert that can actually figure out what is useful and what is good. And ultimately, with these long conversations with tool calls and chains and reasoning steps, these outputs are now really hard to scan and really hard to understand.

**[08:32](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=512s)** But there's still a lot of value in these conversations, right? If you've used a chatbot, whether it's in Cursor or any kind of like Claude Code system, oftentimes you do say things like, "Try again.

**[08:42](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=522s)** This is not really what I meant." You know, "Be less lazy next time." It turns out a lot of the feedback you give is in those conversations, right? We could build things like feedback widgets or thumbs up or thumbs down, but a lot of the information exists in those conversations, and the frustration and the retry patterns that

**[08:58](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=538s)** exist can be extracted from those conversations. And the idea is that the data really already exists in this conversation. If we think of a simple example outside-- in a different industry, you know, we, we can imagine the analogy of marketing, right?

**[09:12](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=552s)** Maybe we run our evals and the number is .5. Um, I don't really know what that means. Factuality is .6. I don't know if that's good or bad. Is .5 the average?

**[09:20](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=560s)** Who knows? But imagine we r- run a marketing campaign and our, you know, ad metric or our KPI is .5. There's not much we can do. But if we realize that eighty percent of our users are under [REDACTED:age] and twenty percent are over, and we realize that the younger audience performs well and the older audience performs poorly,

**[09:38](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=578s)** what we've done is we've just drawn a line in the sand on who our users are. And now we can make a decision. Do we want to double down on marketing to a younger audience, or do we want to figure out why we aren't, uh, successfully marketing to, to the older population, right?

**[09:52](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=592s)** Do I find more pod- podcasts to market to? You know, should I run a Super Bowl ad? Now, just by drawing a line in the sand and deciding which segment to target, we can now make decisions on what to improve.

**[10:02](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=602s)** Whereas just making the ads better is a sort of very generic set sentiment that people can have.

**[10:08](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=608s)** And so one of the best ways of doing that is effectively just d- extracting some kind of data out of these conversations in some structured way and just doing very traditional data analysis.

**[10:17](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=617s)** And so here we have a kind of object that says, "I want to extract a summary of what has happened," maybe some tool that it's used, maybe the errors that we've noticed, the conversations that ha- that happened, maybe some metric for, for satisfaction, maybe some metric for frustration.

**[10:30](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=630s)** The idea is that we can build this portfolio of metadata that we can extract, and then what we can do is we can embed this, find clusters, identify segments, and then start testing our hypotheses.

**[10:42](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=642s)** And so what we, what we might wanna do is sort of build this extraction, put it into an LLM, get this data back out, and just start doing very traditional data analysis.

**[10:50](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=650s)** No different than any kind of, uh, product engineer or any kind of data scientist. And this tends to work quite well. You know, if you look at some of the things that Anthropic Clio did, they basically found that, you know, uh, code use was forty x more represented by Claude, Claude users than by, you know, uh, GDP

**[11:07](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=667s)** value creation. They go, "Okay, maybe code is like a good avenue." And, and, and obviously that's not the really case, but the idea is that by understanding how your users develop a product, you can now figure out where to invest your time.

**[11:19](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=679s)** And so this is why we built a library called Kura that allows us to summarize conversations, cluster them, build hierarchies of these clusters, and ultimately allow us to compare our evals across different KPIs.

**[11:30](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=690s)** Again, so now, you know, if we have factuality is .6, that's really hard. But if it turns out that factuality is really low for queries that require time filters, right?

**[11:39](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=699s)** Or factuality is really high when queries revolve on, you know, contract search, now we know something's happening in one area, something's happening in another, and then we can make a decision on what to do and how to invest our time.

**[11:50](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=710s)** And the pipeline is pretty simple. We have models to do summarization, models to do clustering, and models that do this aggregation step.

**[11:59](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=719s)** And so what you might wanna do is just load in some conversations, and here we've made some, a fake dataset, maybe conversations, fake conversations from Gemini. And the idea is that first, we can extract some kind of summary model where there's topics that we discuss, frustrations, errors, et cetera.

**[12:16](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=736s)** We can then cluster them to find cohesive groups, and here we can find maybe, you know, some of the conversations are around data visualization, SEO content requests, and authentication errors.

**[12:26](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=746s)** And now we get some idea of how people are using the software. And then as we grouped them together, we realized, okay, really there are some themes around technical support.

**[12:33](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=753s)** Does the agent have tools that can do this well? Do we have tools to debug these database issues? Do we have tools to debug authentication? Do we have tools to do data visualization?

**[12:42](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=762s)** Um, that's something that's gonna be very useful. And at the end of this pipeline, we're sort of presented with these l-- printouts of clusters, right? We know what the tools are-- how the chatbot is being used at a higher level, you know, SEO content, data analysis, and a lower level.

**[12:57](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=777s)** You know, maybe it's blog posts and marketing. And just by looking at this, we might have some hypothesis as to what kind of tool we should build, how sh- we should, you know, develop, you know, even our marketing, or how we can think about changing our prompts.

**[13:08](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=788s)** We can do a ton of these kinds of things. And this is because the ultimate goal is to understand what to do next, right? You do the segmentation to figure out what kind of new hypotheses that you can have, and then you can make these targeted investments within these certain segments.

**[13:22](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=802s)** If it turns out that, you know, eighty percent of the conversations that I'm having with the chatbot is around SEO optimization, maybe I should have some integrations that do that.

**[13:30](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=810s)** Maybe I should reevaluate the prompts or have other workflows to make that use case more powerful for them. And again, the goal really is to just make a portfolio of tools, of metadata filters, of data sources that allows the agent to do its job.

**[13:44](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=824s)** And oftentimes, the solution isn't really making the AI better. It's really just providing the right infrastructure, right? A lot of times, if you find that a lot of queries use time filters and you just didn't add a time filter, that can probably improve your evals by quite a bit, right?

**[13:58](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=838s)** We have situations where we wanted to figure out if contracts were signed, and if we just extracted one more step in the OCR process, now we can do these large scale filters and figure out, you know, what data exists.

**[14:10](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=850s)** And generally, the practice of improving applications is pretty straightforward, right? We all know to define evals, but not everyone that I work with has really been thinking about something like finding clusters and comparing KPIs across clusters.

**[14:22](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=862s)** But once you do, then you can start making decisions on what to build, what to fix, and what to ignore. Maybe you have a two set of q- uh, quadrants, right?

**[14:30](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=870s)** Maybe we have low usage and high usage, and you have high-performing evals and low-performing evals, right? If a large portion of your population are using tools that you are bad at, that is clearly the thing you have to fix.

**[14:43](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=883s)** But if a large proportion of people are using tools that you're good at, that's totally fine. If a small proportion of people use something that-- do something that you're good at, maybe there's some product changes you didn't make.

**[14:54](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=894s)** Maybe it's about educating the user. Maybe it's adding some, you know, pre-filler or automated questions to show them that we can do these kind of capabilities. And if there are things that nobody does, but when we do them, they're bad, maybe that's a one-line change in the prompt that says, "Sorry, I can't help you.

**[15:07](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=907s)** Go talk to your manager," right? These are now decisions that we can make just by looking at, you know, what proportion of our conversations are of a certain category and whether or not we can do well in that category.

**[15:18](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=918s)** And as you understand this, then you can go out, you can build these classifiers to identify these specific intents. Maybe you build routers, maybe you build more tools, and then you can start doing things like monitoring and having the ability to do these group-bys, right?

**[15:30](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=930s)** So now you have different categories of query types over time, and you can just see what the performance looks like, right? Where point five doesn't really mean anything, but whether or not a metric changes over time across a certain category can determine a lot about how y- your product is being used.

**[15:44](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=944s)** By doing this, we've figured out that, you know, some customers, when we onboard them, they, they use our applications very differently than our historical customers, and we can now then make other investments in how to improve these systems.

**[15:53](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=953s)** And ultimately, the goal is to create a data-driven way of defining the product ro- roadmap. Oftentimes, it is research that leads to better products now rather than products justifying some research that we don't know is possible.

**[16:07](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=967s)** And again, the real marker of progress is your ability to have a high-quality hypothesis and your ability to test a lot of these hypotheses. And if you segment, you can make clearer hypotheses.

**[16:19](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=979s)** If you use faster evals, you can run more experiments. And by having this continuous feedback through monitoring, this is how you actually build a product, right? This is-- Regardless of being an AI product, this is just how you build a product.

**[16:32](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=992s)** And so if you look at the takeaways, really when you think about measuring the inputs, we really wanna think about not using public benchmarks, building evals on your data, and focusing first on retrieval, because that is the only thing a LLM improvement won't fix, right?

**[16:47](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=1007s)** If the retrieval is bad, the LLM will still get better over time, but you need to earn the right to sort of twi- tinker with the LLM by having good retrieval.

**[16:56](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=1016s)** And then lastly, if you don't have any customers or any users, you can start thinking about synthetic data as a way of augmenting that. And once you have users, look at your data as well.

**[17:04](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=1024s)** Look at the outputs, right? Extract structure from these conversations. Understand, you know, how many conversations are happening, how often are tools being misused, what are the errors, and how are people frustrated.

**[17:15](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=1035s)** And by doing that, you can do this population-level data analysis, find these similar clusters, and have some kind of impact-weighted understanding of what the tools are, right? It's one thing to say, you know, "Maybe we should build more tools for data visualization."

**[17:29](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=1049s)** It's another thing to say, "Hey, boss, forty percent of our conversations are around data visualization, and the, you know, the code engine or the code execution can't really do that well.

**[17:38](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=1058s)** Maybe we should build two more tools for plotting and then see if that's worth it." And you can justify that because we know there's a forty percent of the population is using data visualization, and we do that, you know, maybe only ten percent of the time, right?

**[17:49](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=1069s)** This is impact weighted. And ultimately, as you compare these KPIs across these clusters, you can just make better decisions across your entire product development process. So again, start small, look for structure, understand that structure, and start comparing your KPIs.

**[18:05](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=1085s)** And once you can do that, you can make decisions on what to fix, what to build, and what to ignore.

**[18:11](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=1091s)** If you wanna find more resources, feel free to check out these QR codes. Uh, the first one is to Chroma Cloud to understand a little bit more about their research, and the second one is actually a set of notebooks that we've built out that go through this process.

**[18:22](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=1102s)** So we load the Weights & Biases conversations, we do this cluster analysis, and we show you how we can use that to make better product decisions. So there's three Jupyter notebooks in that repo.

**[18:31](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=1111s)** Check them out on your own time, and, uh, thank you for listening. [audience applauding] We do have time for--

**[18:38](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=1118s)** We do have time for, like, one quick question and of course as well, outside as well. Perfect. So. Thank you. If anybody wants to grab the mic there and over there.

**[18:49](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=1129s)** So Jason. Yep. Uh, you're famous for spicy takes. What's the spicy take today?

**[18:58](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=1138s)** It's not KPI, by the way. That's not the spicy take. I think, I think more agent businesses should try to price and, like, s- price their services on the work done than the tokens used.

**[19:09](https://www.youtube.com/watch?v=jryZvCuA0Uc&t=1149s)** Yeah. Price on success. Price on value. Very unrelated to this talk, but- Mm-hmm. [outro music]
