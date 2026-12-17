---
title: "Understanding AI Stakes to Break Production Code: Philip Rathle"
video_id: "gWLVu9OGvBg"
url: "https://www.youtube.com/watch?v=gWLVu9OGvBg"
upload_date: "2024-12-31"
date_precision: "exact"
duration: "23:24"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4510
---

# Understanding AI Stakes to Break Production Code: Philip Rathle

[Watch on YouTube](https://www.youtube.com/watch?v=gWLVu9OGvBg) · uploaded 2024-12-31 · 23:24 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/gWLVu9OGvBg-understanding-ai-stakes-break-production-code))

## Transcript

**[00:00](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=0s)** [upbeat music] So the idea here is a lot of you are solving some of the most leading-edge AI, GenAI problems in the world in, in, in this room, and then a lot of you are trying ambitious things.

**[00:23](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=23s)** So main goal was to get folks, um, learning from each other. So think of this as a logical roundtable, uh, not, not very round physically. Um, so come away with insights about specifically your getting to production challenges by learning from each other.

**[00:40](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=40s)** So two rules of this AI roundtable. One is we're all-- we'll all be stronger if we figure this out together. Number two is Chatham House Rules. Um, that's for Peter's benefit.

**[00:51](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=51s)** Um, for us [REDACTED:origin] in the room, what happens in Nob Hill stays in Nob Hill.

**[00:57](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=57s)** Um, so l-let me actually kick it off by sharing some of my personal learnings. I'll go through maybe f- uh, five, five minutes or so of what I've learned in relation to getting to production, but specifically around the topic of stakes.

**[01:11](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=71s)** Um, and by stakes I mean, like, how high stakes is the problem that you're trying to solve. And I found there's a relationship between the bars and the obstacles that you run into as the stakes increase.

**[01:21](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=81s)** So I'll just share my own journey, and hopefully this is useful and food for thought. But as I'm going through it, think about what you're experiencing and the hurdles, 'cause what I'm gonna ask after I go through my own section is what, uh, what are some of the hurdles you are running into?

**[01:38](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=98s)** What are some of the ones that you haven't solved? What are some of the ones you have solved? So that we can learn from each other.

**[01:45](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=105s)** All right, so it all started like this. GenAI is a h-- GenAI is a hockey stick, right? Um, and then we kind of ended up with actual project experience where you can do, and I think Lucas said this earlier, lots of amazing prototypes.

**[01:58](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=118s)** It's so easy to build an amazing prototype, but then getting to production is harder. You have a higher bar. And so what a lot of folks have figured out is you can use RAG with vectors and all right, now it looks like a hockey stick.

**[02:12](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=132s)** And in some cases it does. In some cases you can get to production with this. But then there's still a class of use cases where that's not enough. And so what, you know, you'll hear from the Neo4j folks here, and if you go to the booth and attend Emil's talk and some of the other ones later, is

**[02:28](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=148s)** there's another unlock here with knowledge graphs and with GraphRAG. Um, again, like, will this be a hockey stick? I think the world moves in S curves, so this is probably more realistic and there's probably gonna be some other thing.

**[02:40](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=160s)** I don't know what that looks like. Um, but why this pattern? Um, so I-I've come to see a spectrum of application stakes, and it's a whole spectrum, right? But to kind of paint opposite ends and maybe something in the middle, if something is low stakes, then maybe it's more business peripheral.

**[02:59](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=179s)** Um, it's things like summarizing text. Here I have someone, you know, a children's bedtime story. Um, there's no single right answer. Uh, the stakes are a bit lower. Um, and then on the high end of things, like a wrong answer can have significant impact in terms of dollar value, brand or reputational impact, health and human safety, regulation,

**[03:23](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=203s)** fines, bias, all that stuff. And then, um, and then there's this in-between zone where, you know, it might be higher business stakes, but I've got some mitigations. Like, I've got a human in the loop.

**[03:35](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=215s)** Um, so, uh, so here you have a difference between at the far right, um, uh, pilot and in the middle, co-pilot. Uh, so there's kind of an interesting relationship between pilot, co-pilot, and, and stakes.

**[03:51](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=231s)** And, you know, the problem with high-stakes use cases is you bump into the meme, right? Which you've all seen. Um, and specifically it's things like needing enterprise domain knowledge, up-to-the-moment knowledge.

**[04:02](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=242s)** This is what RAG solves. Um, solving for h-hallucinations. Again, RAG solve this and depending on how you solve it, you're, you're loading the dice, loading the dice, loading the dice.

**[04:13](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=253s)** And then for-- depending on the stakes, your intolerance for error, you know, could be, you know, potentially gets very high, right? How t-- how tight should I tighten my bolts on my 737 MAX 9?

**[04:24](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=264s)** Like, let's not have a 0.001% chance of error, 'cause that's not good enough. Um, cool. So let's look at how we're representing data. So here's an apple, and think about how we conceptualize an apple as a human.

**[04:39](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=279s)** It's, you know, it's this multidimensional, multisensory kinda thing. Um, now let's look at a vector view of an apple. It looks something like this. [chuckles] Um, so I can find other fruit by doing a, you know, cosine similarity or spatial distance, um, operation with, uh,

**[05:01](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=301s)** w-with this representation of an apple. It's useful. Again, good for certain things, good-- not, not as good for other things. And if I characterize the behavior that you get with LLMs generally and with vector-based RAG, it's this, you know, kinda world of statistically computing, uh, the real world based on, um, word proximity statistics and word frequency statistics.

**[05:25](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=325s)** So you get this behavior that's kind of a little bit like the right brain. You know, it's creative, it's mostly right, sometimes really, really wrong. I don't really know why it's wrong, it just does its thing.

**[05:35](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=335s)** Uh, a bit of a black box. Enter knowledge graphs as a way to bump up the, the stakes on things. So this gives you a, um, more structured representation that is understandable by humans, can be reasoned upon by machines, and this gives you a bit more of left brain behavior.

**[05:54](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=354s)** So it can't do all the things that LLMs can by any means, but when you combine it with an LLM, you, you-- being able to bring in facts, reasoning, discernment, long-term memory, um, can create a better together.

**[06:08](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=368s)** So that's my quick- Um, sharing around stakes and unlocking things in different levels. So let me turn it over to folks in the room, and Peter will be coming around with a microphone.

**[06:21](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=381s)** So let me start with the question: Does anyone have... What's one learning that would've saved you a lot of time if you'd known it sooner?

**[06:33](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=393s)** Come on, all at once.

**[06:34](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=394s)** Anyone, just raise your hand.

**[06:36](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=396s)** Yeah.

**[06:36](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=396s)** Blurt it out if you're-

**[06:37](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=397s)** Well, maybe if, if no one's got one-

**[06:39](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=399s)** Yeah

**[06:39](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=399s)** ... maybe you have one, like, just off the cuff. It might inspire other people to have a story-

**[06:45](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=405s)** Um-

**[06:45](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=405s)** ... get us going.

**[06:46](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=406s)** I mean, it, it comes back to stakes and, you know, un- understanding what those are upfront, um, for different applications. So w- we've heard a lot today about iteration and how important that is.

**[06:58](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=418s)** So definitely iterate. You know, don't overthink things initially. But, you know, to also think and, think and plan ahead, and that can, that can guide things like what tools you use.

**[07:09](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=429s)** Also locus of reasoning is, is something I think about, is if, if there's something-- if there's a question that has an exact answer and it's a der- deterministic question, then, you know, maybe you can use the LLM, which is inherently non-deterministic, to complement some other technology that can give you a deterministic answer, which you have.

**[07:28](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=448s)** You've got databases, um, and, and other kinds of reasoning engines. And then use the LLM to do what's, it's exceptionally good at, which is maybe take the question, uh, turn it into, um, a query.

**[07:41](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=461s)** Take that query, formulate it back into some text, and then maybe modulate that text depending on who the audience is. If it's going to regulator, then very serious. No jokes.

**[07:50](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=470s)** If it's going to, you know, a, an outbound marketing email, then it can, uh, maybe go to, uh, be phrased differently depending on who the target audience is. Is it someone in high school?

**[08:01](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=481s)** Is it a retiree? Um, yes, I see a hand, though-

**[08:04](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=484s)** Oh

**[08:04](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=484s)** ... though over there.

**[08:04](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=484s)** Cool. Let's go. [laughs] Here we go.

**[08:07](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=487s)** Going around.

**[08:08](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=488s)** Ah, so I'll go here.

**[08:10](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=490s)** Um, I've, uh... One, one learning that I wish I had had before is instead of asking the LLM to solve a problem, right, like paste in Excel and say which one's the outlier, just ask it to write the code to solve that problem, which it can easily do, and then you can leave the LLM out of the

**[08:27](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=507s)** loop. Um, right. You say, "Find the outlier." It will do some Python outlier machine learning thing, and then you have the answer.

**[08:35](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=515s)** Cool. Yeah. So the LLM might not be good at certain kinds of reasoning, but it can write code that will do the reasoning, which is a pretty amazing hack, actually.

**[08:43](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=523s)** Thanks. Um, I think you were-

**[08:45](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=525s)** Oh, everyone's getting involved now

**[08:46](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=526s)** ... I know. I'll, you, you, you work out who's next.

**[08:48](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=528s)** I'll... Wait, I'm sorry. Who had their hands up? Oh, let's go here.

**[08:52](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=532s)** Yeah. So one of the things we learned was, um, when we were kind of getting excited about the RAG and indexing and doing the semantic search, and when we put it to production, that our customers were not used to doing queries like this.

**[09:07](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=547s)** They always resorted back to keywords. It's almost like they were-

**[09:11](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=551s)** Mm-hmm

**[09:12](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=552s)** ... like-

**[09:12](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=552s)** Like search

**[09:12](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=552s)** ... trained to do this.

**[09:14](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=554s)** Yeah.

**[09:14](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=554s)** And so getting them along, uh, and so we had to write, rewrite, like is this question actually a query for keywords or is it like the, like a query they ask like a, a question?

**[09:26](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=566s)** So that was a learning that, you know, we, we made, uh, while putting it into production. And, uh, we put a lot of effort in making the search well, [laughs] but we, we, we didn't ask upfront like, well, is this actually how you wanna use it?

**[09:39](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=579s)** And so that was one learning there.

**[09:41](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=581s)** And so did you have a sort of curriculum to help people understand how to ask questions and that they can do more than just keywords?

**[09:49](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=589s)** Uh, so yeah, we, we didn't put attention to this. We were just-

**[09:52](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=592s)** Yeah

**[09:52](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=592s)** ... assuming like, yeah, everybody's now gonna use like-

**[09:54](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=594s)** Yeah. Yeah

**[09:54](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=594s)** ... putting questions in. So that was, you know, the surprise and the learning there, like-

**[09:58](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=598s)** Yeah, that's cool. Yeah

**[09:58](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=598s)** ... we needed to ease them in.

**[09:59](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=599s)** You need to understand what the technology's capable of, and they can do more than just-

**[10:02](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=602s)** Yeah. But it's like the-

**[10:03](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=603s)** ... what you're used to. Like it's not a Google search box

**[10:03](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=603s)** ... adapt the user to how the new thing is supposed to work, uh-

**[10:07](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=607s)** Yeah

**[10:07](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=607s)** ... in a way. Like that was a learning.

**[10:09](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=609s)** Cool.

**[10:10](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=610s)** Thanks.

**[10:13](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=613s)** Um, I think the lesson is kill more projects in experimentation. So right now, I think one of the big lessons we learned is we did a lot more experimentation, and r- if I have to look back, I will focus on few that will go all the way to production.

**[10:29](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=629s)** Yeah.

**[10:30](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=630s)** Because a lot of these experimentation, even with the best effort, will never meet the user expectation on accuracy. So if we can kill and... a lot of projects, but focus on one or two that can, we can take all the way to production is probably where I will focus a lot more.

**[10:46](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=646s)** And people spend too much time, uh, on not being focused.

**[10:50](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=650s)** And when, when deciding what project to focus on, I imagine there's an element of how achievable is it and how valuable is it. H-how, how do you-

**[10:57](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=657s)** The thing is for us, like it, it... Can we get to the level of accuracy that the user is expecting?

**[11:03](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=663s)** Yeah.

**[11:03](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=663s)** Commercialization is expensive, but we can do it to 90, 95. That's not good enough. Why are we spending time on it now? But work on the use cases that will go to them, where 90% is good enough.

**[11:15](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=675s)** Yeah. So matching up with user expectation of accuracy, and then those projects are bound to succeed and go with those. Cool. Thanks.

**[11:23](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=683s)** Okay.

**[11:23](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=683s)** My learning is, uh, expect less and use more common sense.

**[11:28](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=688s)** Yes.

**[11:28](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=688s)** It's a funny one.

**[11:29](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=689s)** Yeah. I like that.

**[11:37](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=697s)** Thank you.

**[11:38](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=698s)** One learning that I've experienced from our customers when they're building deployments is, you know, it's really easy to walk in and say, "I want the best model, and I want it to run as fast as possible."

**[11:50](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=710s)** But when you're making, you know, actual cost to quality trade-offs and cost to speed trade-offs, you know, you can, you can really overspend versus what you really need if you don't have a great understanding of what you're actually trying to build, how fast it actually needs to run, that kind of stuff.

**[12:08](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=728s)** Yeah. Yeah. That in, in a lab with a small number of questions, you're naturally gonna go for ... the best accuracy, but then enter production if it, you know, if, if, if you're burning a year's budget within a day, which is very possible with this stuff, then maybe you need smaller models or multiple...

**[12:24](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=744s)** Yeah. Gr- great one.

**[12:26](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=746s)** Actually, I just had one pop up in my own mind, um, that I remember seeing, which was when Bloomberg were, uh, training, I think it was Llama 2 at the time-

**[12:36](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=756s)** Mm

**[12:36](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=756s)** ... to handle a lot of the financial data that they had, and it passed really well on all the evals and everything. And then [laughs] they found out when Llama 3 came out, it actually outperformed their fine-tuned model they'd spent all this time producing.

**[12:47](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=767s)** Um, and so I'm not entirely sure what the takeaway from that is, but it's almost this idea that if you just wait for the models to get better, then you kind of save work.

**[12:56](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=776s)** But then I guess that's not necessarily gonna fly in the enterprise where [laughs] it's like, "We want something working today."

**[13:00](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=780s)** Well, th- this is a great... I'd love to hear what people in the room are experiencing, 'cause there's this real tension of, all right, if I just wait a couple years, like, this stuff is all gonna figure itself out and it'll be way better, but who wants to wait a couple year?

**[13:12](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=792s)** Like, we, we wanna get out and get competitive advantage. [laughs]

**[13:16](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=796s)** Not a couple years, right? Like, we're seeing crazy advances.

**[13:18](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=798s)** Yeah, yeah. You wait, you wait a few [laughs] weeks.

**[13:20](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=800s)** So like, we're, we're just focused on, like, the full path and getting it end to end, and then, like, in parallel tracks, optimizing every part of that, that journey, right?

**[13:29](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=809s)** Yeah.

**[13:29](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=809s)** So trying to end-to-end ship customer value, and then, oh, our data engineering part of that was like a kludge and that's not gonna scale, so let's get people working on that.

**[13:37](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=817s)** And it's like an interface between every step of this chain that we're putting together. And so, like, if I encounter an issue where my LLMs aren't performing and it's like, "Oh, no, we gotta use, like, 3.5 Sonnet and it's gonna cost us a lot," well, just wait, you know?

**[13:50](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=830s)** It's gonna come down a little bit.

**[13:52](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=832s)** Yeah.

**[13:52](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=832s)** And then kind of just keep optimizing as these improvements happen across that stack.

**[13:56](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=836s)** Yeah, yeah. The, the, the bars I was showing earlier are naturally all rising, like, across all those dimensions, and if you understand what the pipeline looks like, then you can just drop stuff in, right?

**[14:08](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=848s)** Figure out your pipeline first-

**[14:09](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=849s)** Yeah

**[14:09](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=849s)** ... and then you can just iterate on each one of those components.

**[14:12](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=852s)** Yeah.

**[14:12](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=852s)** That's, that's what's been working really well for us.

**[14:14](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=854s)** Cool. I like... So o- o- o- one question to drill into that is, I can see pipelines getting more complex with more agentic stuff and so on. Like, how do you rec- like, that one is a moving target too.

**[14:26](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=866s)** How do you see handling-

**[14:27](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=867s)** It's, it's-

**[14:27](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=867s)** How are you handling that?

**[14:28](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=868s)** It's not something we've figured out yet. Um, obviously looking for tool, better tools to help orchestrate that.

**[14:34](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=874s)** Yeah.

**[14:34](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=874s)** We know we are making improvements on various parts of this thing, but, like, I've had to slow down the team. Like, we're making too many changes at once now across the different things.

**[14:42](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=882s)** Mm-hmm.

**[14:43](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=883s)** So it sounds like we have to slow down a little bit with interfaces and contracts between the layers so that we can iterate on one side and not affect the downstream on another.

**[14:50](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=890s)** So I don't know that yet.

**[14:52](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=892s)** Cool. Great. Anyone else on this question?

**[14:54](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=894s)** Just, just to piggyback.

**[14:55](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=895s)** Yes.

**[14:55](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=895s)** Um, when you're thinking of the latency improvements you can get if you have a solution that might take you months to implement, you have to evaluate that with the trade-off and say, "By the time we finish this, will a new model have come out?"

**[15:08](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=908s)** Yes.

**[15:08](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=908s)** So I think the time it takes to implement new solutions, there should be, like, a max, like a ceiling. Like, if it takes more than however many months, you're just wasting your time because it's gonna be throwaway.

**[15:18](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=918s)** I love that. Yeah. If it's a two-year project, then you're-

**[15:21](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=921s)** Yeah

**[15:21](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=921s)** ... w- why bother? Like anything-

**[15:22](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=922s)** Basically-

**[15:23](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=923s)** ... you do now is gonna be irrelevant.

**[15:24](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=924s)** Right. I need another solution.

**[15:25](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=925s)** Yeah.

**[15:25](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=925s)** Basically.

**[15:26](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=926s)** Yeah. Love it.

**[15:30](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=930s)** I'm gonna dash over here.

**[15:31](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=931s)** I could also just shout.

**[15:32](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=932s)** Yeah. It sometimes works. But, um- [laughs]

**[15:35](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=935s)** Thank you. Yeah, one, I've-- all of that I really resonate with, and one thing that we've seen is companies that have succeeded have avoided premature optimization. So obviously you want to be sort of aware of latency in production and, you know, make something that'll be realistic.

**[15:50](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=950s)** But the teams that have sort of started with that and gone, "We're gonna use a small fine-tune model," often incorrectly conclude that a task isn't possible. And also there...

**[15:59](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=959s)** people are often able to take data from a larger model and fine-tune it later. And so I always think of, like, moving down the model size stack or fine-tuning as optimizations, and you want to validate the product need and whether it works, whether it's possible, usually with a better model first.

**[16:14](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=974s)** At least we've seen that be much more successful.

**[16:16](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=976s)** That's a great... I, I've, I've heard that too, like start with GPT-4o or I guess the, now, now maybe Claude 3.5 and, um, if that can't do it, then the smaller models probably won't.

**[16:28](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=988s)** And, and I guess you have an exception for data that's highly proprietary, and that's, that's where fine-tuning and RAG come in.

**[16:34](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=994s)** Yeah. We do the same thing. Just optimize the best out of the box, and then we kind of slowly bring it down-

**[16:40](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1000s)** Yeah

**[16:40](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1000s)** ... to more performant, cheaper models, hopefully trying to get the same accuracy out.

**[16:46](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1006s)** Cool.

**[16:46](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1006s)** I think building up on, on something that you mentioned as well earlier when, for example, you're using a, a, a large language model to turn unstructured data to structured data to then feed it into, like, traditional machine learning models.

**[16:56](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1016s)** Mm-hmm.

**[16:57](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1017s)** One of the key learnings for us was if we're, um, if we're building our eval pipeline from the get-go, which, uh, is really starting to be echoed, you know, trying to figure out what your eval should be, start, get it, get it ready from the start, is to understand do you have the right data to build your

**[17:12](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1032s)** eval pipeline? And if not, start from day zero to make sure that you generate that data for your eval pipeline. Because if you leave it to stay too long and then realize, oh, we've, we've built an LLM model and it's in our app, but we cannot evaluate whether, uh, the fine-tuning on the prompts makes it better or

**[17:31](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1051s)** worse, you're then spending a lot of sort of long lag time on, on figuring out what your eval pipeline should be. So our key learning was really start, as, as you start building your app, also start with your eval pipeline.

**[17:43](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1063s)** Make sure that you have the data that's there.

**[17:45](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1065s)** Cool. That, that's maybe a corollary of the, okay, you, you need your DevOps kind of framework, but then you need your eval framework, and then your data framework is closely related to that, is making sure you have the right data.

**[17:59](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1079s)** Yeah, and the quality's there.

**[18:06](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1086s)** Um, one of the things we learned is not hiding AI from the end user. So we're- Like explicitly, for example, generating the responses slowly, so as a hint for the user-

**[18:19](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1099s)** Hmm

**[18:19](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1099s)** ... that they, they should be more vili- vigilant. We're using specific colors in the UI to make it clear, uh, the icons that they click on. So kind of make sure that they understand that there's a special thing they need to do.

**[18:32](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1112s)** And then when they wanna check, we give them as much tools for them to validate the answer that was generated to see what, what went wrong, what were the sources, what kind of, uh, went in there.

**[18:43](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1123s)** So that's one of the lessons that, uh, not to abstract this away and kind of hope for the best. But, uh-

**[18:48](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1128s)** This is related to your moderate expectations point.

**[18:50](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1130s)** Yeah.

**[18:50](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1130s)** If the user can actually see the thing coming out, then that's a trigger that, um, all right, it's not instant, it's coming from some machine, I need to consider-

**[18:59](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1139s)** Yeah

**[18:59](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1139s)** ... things. Cool. I have, um, I wanna ask if anyone,

**[19:05](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1145s)** um, dealing with regulation or something where explainability is a big issue, and if so, how are you solving that?

**[19:17](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1157s)** What sort of industry are we talking? Like, it, like a medical something or-

**[19:19](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1159s)** Um, yeah, I, I could think about medical, like if you're trying to pre- if, if the end game is prescribe something or provide some treatment.

**[19:26](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1166s)** Yeah.

**[19:26](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1166s)** I can think about, um, equipment maintenance is another one.

**[19:29](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1169s)** We work in the behavioral health space, um, and a lot of their... There's a lot of regula- regulation, and the one way we've determined to solve it as a kind of a core principle is just always human in the loop right now.

**[19:42](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1182s)** Yeah.

**[19:42](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1182s)** Like, we're only in the copilot stage. In fact, I tell people we'll never get to the pilot stage, but that's just to not scare them. But, uh-

**[19:49](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1189s)** Yeah

**[19:49](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1189s)** ... we're, we're, we're very focused on copilot right now, uh, and making sure there's a human in the loop. Um, but as part of that we have to give transparency to the inputs that generated the outputs, so they can kinda see things side by side.

**[20:01](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1201s)** Um, if we make recommendations or we pick some data out that we think is interesting, uh, for the particular case, uh, that they're working with, um, they can, they can trace it back to the, the root data.

**[20:13](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1213s)** And so do you find the inputs are sufficient for getting the humans in the loop to trust the answer enough? 'Cause I, I... So you've got inputs. Another way to do it is here are the references that, you know-

**[20:27](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1227s)** Yeah

**[20:27](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1227s)** ... but then they're not gonna read the three 50-page papers maybe.

**[20:30](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1230s)** We, we, we... So if it's, if it's doing a, a lookup, a knowledge lookup, we're showing the source documentation that we find based on their query, uh, so they can see it kinda side by side-

**[20:41](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1241s)** Yeah

**[20:41](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1241s)** ... um, with those citations. Um, if it's doing a generation, uh, so let's say we're summarizing data that was collected in a therapy session, um, we show the data side by side with the actual summarization of that.

**[20:51](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1251s)** Uh, it's kinda like on a paragraph by paragraph basis so that the users have complete control of the, the resultant summary. They can change it, edit it. It's theirs at that point.

**[21:02](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1262s)** And then are you... Last question. Are you using the, um, judgment of the human in the loop as like [REDACTED:username] to improve the producer?

**[21:12](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1272s)** Uh, yeah, we run our own eval on any of our output with a separate, um, stage just to make sure that, like, did the input... Does the, does the output match kinda the inputs?

**[21:21](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1281s)** And that's just a quick one. It's also for a, a safety perspective. But then we use the, whether or not the user edited or, and/or just gave us thumbs up, thumbs down.

**[21:29](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1289s)** Yeah.

**[21:30](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1290s)** Uh, and then we do our own clinical evaluation at the end, uh, on our own, with our own team, just making sure, like we're just... Everywhere we need to, we're putting in that eval stage to make sure that we, we know what, uh...

**[21:43](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1303s)** we're comfortable with what's coming out.

**[21:45](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1305s)** Cool.

**[21:46](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1306s)** Uh, I'm just gonna go over here. Just one thing affects, uh, whether we can do one more or multiple more is, is our next speaker here? 'Cause I've not-

**[21:54](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1314s)** Yes.

**[21:55](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1315s)** Oh, fantastic. Cool. [laughs] Okay. Right, unfortunately this will have to be the last one then for now, but, uh, I assume this, this discussion-

**[22:01](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1321s)** Yeah

**[22:01](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1321s)** ... can continue at lunchtime as well, 'cause it seems everyone, there's so many shared concerns, um, and stories that people have got in the room, so it would be a great thing for people to discuss at lunch.

**[22:11](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1331s)** Yeah.

**[22:11](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1331s)** Absolutely. Here we go.

**[22:13](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1333s)** I'll keep this short. So a hu- human in the loop is clearly a solution, but that's not always possible. So what we do is give options. So this is, uh, uh, in a, one of our use cases is personal loan recommendation.

**[22:27](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1347s)** Hmm.

**[22:27](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1347s)** It's regulated.

**[22:28](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1348s)** Yeah.

**[22:28](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1348s)** And then so we give, rather than, um, ever say, "This is the best loan for you," we give three options and give explanation for these, and so it becomes less deterministic and less, uh, and, and that, that's how we take care of the regulation.

**[22:42](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1362s)** That helps.

**[22:42](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1362s)** Okay, cool. Yeah. So g- give a few options, and then do you do that, do that directly to the end user or to the human in the loop?

**[22:47](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1367s)** It's end user because we cannot have human in the loop.

**[22:49](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1369s)** Right. Right.

**[22:49](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1369s)** But I think the-

**[22:50](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1370s)** Yeah

**[22:50](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1370s)** ... the three options that we se- select are clearly t- show some more logic to it than just coming, that's coming out of the LLM.

**[22:58](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1378s)** Cool. Thanks. Well, let's definitely keep this one alive throughout the day as you're-

**[23:03](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1383s)** Thank you

**[23:03](https://www.youtube.com/watch?v=gWLVu9OGvBg&t=1383s)** ... mingling with each other and lunch and so on. But, uh, thanks. I appreciate the participation. [upbeat music]
