---
title: "7 Habits of Highly Effective Generative AI Evaluations - Justin Muller"
video_id: "wHhlvcQgi9M"
url: "https://www.youtube.com/watch?v=wHhlvcQgi9M"
upload_date: "2025-06-03"
date_precision: "exact"
duration: "25:39"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4956
---

# 7 Habits of Highly Effective Generative AI Evaluations - Justin Muller

[Watch on YouTube](https://www.youtube.com/watch?v=wHhlvcQgi9M) · uploaded 2025-06-03 · 25:39 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/wHhlvcQgi9M-7-habits-highly-effective-generative-ai))

## Transcript

**[00:05](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=5s)** Hello. Welcome to my talk on the seven habits of highly effective generative AI evaluations.

**[00:13](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=13s)** I'm Justin Muller. I'm a principal applied AI architect at AWS. I have degrees in physics, math, law, and business. I've been working in natural language processing for about fifteen years on and off, and generative AI for the last four years.

**[00:28](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=28s)** Uh, inside of AWS, my team is a small specialist team that helps customers scale GenAI workloads. So I've had the opportunity to work on many, many workloads across all different industries, all different sizes of customers.

**[00:40](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=40s)** Some small workloads, some of the largest in North America. Um, I'll also mention that because of that experience, I've seen a lot of workloads fail, and I've seen a lot of workloads succeed.

**[00:51](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=51s)** And so one of the things my team does now is that we've gathered up a lot of the best practices we've seen across the successful workloads, as well as some of the common failure points we've seen on the failed workloads and share them as best practices in talks like this one.

**[01:06](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=66s)** All right, so let's get going. The first question is, uh, what is the biggest challenge in scaling generative AI? You may, you may be able to guess the solution here, as this is what the talk's all about.

**[01:18](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=78s)** Um, but I, I would argue that it's evaluations.

**[01:23](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=83s)** I- in, in my experience, having been called in to help many different customers scale their GenAI workloads, there's lots of concerns that come up. And when I ask this question with a live audience, there's things like cost, hallucinations, accuracy, capacity, uh, all these different types of, um, concerns come up.

**[01:42](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=102s)** But the number one thing that I see across all workloads is a lack of evaluations. And in particular, I call it the missing piece to scaling GenAI because a lot of times when a customer has, uh, successfully built a, a POC and they have a, uh, a workload that they like or chatbot that seems cool, and they're

**[01:59](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=119s)** figuring out how to scale it, um, this is the piece that I come in, and most often it's missing. And when we add evaluations, it unlocks the ability to scale, and we're gonna look at how that happens.

**[02:13](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=133s)** But it's by far the most common way to unlock scale.

**[02:17](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=137s)** All right, I'll give you a quick customer example. Um, in, uh, July 2024, I was called in to-- as a, as like an escalation on a workload where a customer was doing document processing, and they'd been working on this document processing workload for about, I think six months, twelve months, maybe.

**[02:34](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=154s)** Um, and they had six or eight engineers working on it. So it was a pretty big project at that point. And the, uh, the, uh, the VP of technology that was in charge of the project called me in.

**[02:45](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=165s)** He asked everyone else to leave the room, and he was like: "Look, this project, we spent a bunch of money on it. Accuracy is at twenty-two percent.

**[02:53](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=173s)** We're thinking about just cutting the project. We're not getting the results we need. So I need you to tell me if we can save this thing." And, uh, essentially, I spent a couple of weeks doing discovery and understanding what was going on in the workload.

**[03:06](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=186s)** And the number one thing that I realized was they had zero evaluations, right? They had this big process, and end to end, they had a single number coming out the end that said, well, it's twenty-two percent accurate.

**[03:16](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=196s)** So what I did is design a evaluations framework, and the results were almost funny because once the evaluation framework was in place and you could see exactly where the problems were, fixing them were trivial, right?

**[03:28](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=208s)** Fixing the problems wasn't really the challenge. Increasing accuracy wasn't really the challenge. It was knowing where the problems were and what was causing them. So over the course of the next six months, they built the evaluation framework.

**[03:39](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=219s)** They fixed, uh, many of the issues that came up. They were able to achieve ninety-two accurate-- percent accuracy by January, uh, when, uh, which ninety percent was their threshold for launching to, to production at scale.

**[03:52](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=232s)** And they launched and became the single largest document processing workload, uh, on A-AWS in North America at the time.

**[04:01](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=241s)** All right, so evaluations are really, really important. What are they? How do we actually build these things? The-- this is the place I like to start with evaluations because m-many times, especially if you're coming from a traditional AI/ML back- uh, background, you look at evaluations as a way to measure quality

**[04:21](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=261s)** because you're, you're familiar with things like, well, what's your F1 score? What's your precision and recall? And you get a score, and it just tells you how well you're doing.

**[04:30](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=270s)** And while, uh, generative AI evaluations do produce a score, if anything, it's a, it's a far third of the top reasons why we do evaluations with GenAI workloads.

**[04:41](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=281s)** The main goal with any evaluation framework should be to discover problems. Similar to the workload example that I just shared, if your evaluation framework tells you where the problems are and perhaps even suggests solutions because it includes an element of generative AI reasoning, now we can improve our workloads.

**[04:57](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=297s)** And of course, yes, we need to measure quality. That's very important. But I, I start this way because when you think about designing an evaluation framework, if you come in with the mindset that it's gonna find errors, you design it in a very different way than if you come in and, and with the mindset that it's just

**[05:14](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=314s)** gonna measure how well you're doing. All right? So let's double-click on what that looks like.

**[05:21](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=321s)** Um, and, and before we do that, though, I do wanna, I would-- I do wanna add a second aside on why I think evaluations are so por- important. Um,

**[05:31](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=331s)** my team within AWS is a very small specialist team, and so we have to have very, very strict filters on which projects we say yes to and which ones we support.

**[05:40](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=340s)** And my experience has been evaluations are the number one filter that separates a science project from a successful project. When I talk to a team and the team says, "Can you teach me about multi-agent collaboration?"

**[05:55](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=355s)** And I say, "Great. Let's sit down and spend two hours putting together a gold standard set for our evaluations so that your multi-agent collaboration framework project is successful." If the team comes back and says, "Oh gosh Two hours on eval sounds boring.

**[06:10](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=370s)** Can you just give me the toys to play with? I, I know right away that's a science project, and it's not gonna go anywhere. And, and science projects are important.

**[06:18](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=378s)** They're a fun way to learn. They're just not what goes to scale. On the other hand, for my projects that have been wildly successful, where customers have had a hundred x return on investment or maybe cut their costs by ten thousand percent or something like that, those customers, when I say, "Hey, can we spend two hours, uh,

**[06:34](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=394s)** building an eval framework?" They say, "Why don't we spend, spend four?" Right? Evals are so important, and we recognize that, and this project is so important that we're gonna invest the time.

**[06:44](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=404s)** So I, as an aside, I'll just mention it as my number one filter for deciding which projects are gonna be successful and which are worth spending time on.

**[06:52](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=412s)** All right. So evals in the generative AI world come with baggage, right? And especially if you have a traditional AI/ML background, it can be a little scary, right? You, you look at evals and it's free text coming out, and you're like, "Oh my gosh, it's not gonna be a specific number.

**[07:07](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=427s)** I can't mathematically calculate an exact number every time. Let's panic."

**[07:12](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=432s)** Right? And it turns out that the human race has been grading and evaluating, uh, free text workloads for, uh, hundreds of years, if not thousands, right? Um, can you imagine if my professor in English assigns me an essay and says, uh, "Write me a three-page essay on the, on the emotional meaning of sunshine."

**[07:37](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=457s)** And I, I spend an, I spend my hours and I write my essay and I turn it in. The professor says, "Well, I can't calculate an exact answer to this.

**[07:44](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=464s)** I can't calculate your exact score, so I give up. I'm just not gonna score it." No, of course not. The professor's gonna give it a score. And we can evaluate generative AI in the same way that we've been evaluating free text for, for decades and generations, right?

**[07:59](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=479s)** But the key understanding is if you have a bad professor, they just give you a score. Maybe you've had this experience like me, you've turned in an essay and got an F, right?

**[08:07](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=487s)** If you just get a score, you're like, "Well, that, that stinks, but what do I do with it?" Right? With generative AI, we can go a bit deeper. We can do what the good professors do, which is point out what you did wrong, point out where you can improve, right?

**[08:21](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=501s)** This is why evaluations in the term, in the, in the context of grade school are very, very valuable because you can improve. This is the same for generative AI.

**[08:32](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=512s)** All right. Let me give you another example, a-another, um, unique complexity to the evaluation of generative AI. This is a two by four, and I gave myself the task of drilling a one-inch hole into the two by four all the way through it.

**[08:50](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=530s)** And when I talk, uh, to a live audience, I ask for a thumbs up, thumbs down, how did I do on this task? Right? Very similar to the types of feedback we often have for generative AI, uh, workloads.

**[09:01](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=541s)** And often I get mostly thumbs up. There's always that one guy that gives me a thumbs down. Um,

**[09:07](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=547s)** and what you've done, what you've done is evaluated my output. But if the methodology I used to, to create this hole looks like this,

**[09:17](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=557s)** right? Suddenly, maybe I didn't do such a good job. Maybe how I got there matters. And the reason is, even though I managed to make a good hole this time, if this is my setup, if this is the methodology I used to, to achieve it, or in the context of generative AI, if this is the reasoning I

**[09:34](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=574s)** took to create the hole, then maybe I need to, I need to rethink my system. So let me give you another example in the context of a real customer use case.

**[09:43](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=583s)** This is a meteorology company that was creating, um, summaries of local weather based on sensor data. So I've summarized what their prompt looked, just so it's easy to read here.

**[09:54](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=594s)** But essentially, they have a prompt that gives sensor data like it's raining and it's forty degrees and it's windy, and it's asking for a summary. And if the summary says res-- uh, today it's sunny and bright outside, all of a sudden it's like, hmm, something has gone wrong, right?

**[10:11](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=611s)** If we evaluate this, the score is zero. You know, this prompt gets an F, but we don't know why. Right? But what if we ask the model to explain its reasoning?

**[10:19](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=619s)** And its reasoning is, it's important to mental health to be happy, so I decided not to talk about the rain. Now that we've looked behind the scenes and we've seen kind of what the model, how the model got there, we suddenly have a lot more insight into how to fix the problem, right?

**[10:32](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=632s)** And you can imagine this in the context and why this is such a big problem in the context of evals. Let's look at the, uh, at the oppid-- opposite example.

**[10:40](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=640s)** If we give it data and it says it's sunny and then the response comes out and sunny, well, we'll say response is a hundr-- uh, ten out of ten.

**[10:48](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=648s)** Awesome. I've built a, a brilliant prompt and I can go to scale. And this is a danger because what happens is if you didn't eval the reasoning and this was the reasoning,

**[10:59](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=659s)** all of a sudden you're like, "Oh, okay, maybe my prompt isn't working right, because even though I got the right answer, I drilled the hole correctly in this one case," right?

**[11:07](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=667s)** The reasoning is, is, uh, not getting me where I need to be.

**[11:12](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=672s)** Okay. The last, um, the last step before I get into my t- my seven habits of generative AI, uh, evaluations is what I call, uh, prompt decomposition. And although this, uh, this technique is not specific to evaluations, it's often done in the context of evaluations.

**[11:31](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=691s)** Because when it comes to GenAI, you only can attach an eval to one prompt. It's difficult to evaluate the first half of a prompt versus the second half of a, of a prompt, right?

**[11:44](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=704s)** I think of it like a multimeter for my electrical engineers out there. You've got your two sensors. You put one sensor at the beginning of prompt, one sensor at the end of the prompt, and you're sensing what went on in the whole prompt.

**[11:54](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=714s)** Many times, if the prompt is very large and it does a lot of complicated things, it's difficult to understand where the error is because you just kind of get like, well, there's something going wrong in this big pile of code or big pile of prompting.

**[12:07](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=727s)** And so, um, this is, uh, that same weather company. This is an example from them where they were having to write a summary of today's weather. Inside their prompt, they did a lot of different instructions based on what the sensor data was.

**[12:20](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=740s)** And one of the things they noticed is that for a portion of their prompt, they actually had it say, okay, well, if the wind speed is like less than five, then it's not very windy, but if it's more than five, then it's windy.

**[12:31](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=751s)** And what was happening is in a, in the, at the POC stage, that worked great. When they tried to scale out, maybe two to three percent of the time, Claude was coming back and saying, "Oh, uh, the wind speed is seven.

**[12:44](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=764s)** Seven is less than five, so it's not windy." Right? And just completely messing up the math.

**[12:50](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=770s)** So what we did here is a series of prompt decompositions, and if you're interested in it, I've got a blog here you can check out. Um,

**[12:58](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=778s)** the basic idea is take the big prompt and break it into a se-- a chaining series of prompts. From an eval standpoint, that means that you can attach evals to each section of the prompt.

**[13:11](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=791s)** And what that allows you to do is decide, okay, well, this section's working great, this section isn't, so now I know where to focus my efforts. The other thing it does is allows you to decide, is generative AI even the right tool for that section of the prompt, right?

**[13:25](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=805s)** So in the case of this weather prompt, um, doing a s- a, a mathematical comparison, is seven larger than five? You don't need GenAI for that. Python is perfect at that.

**[13:35](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=815s)** It gets it accurate, perfectly accurate. And so in this series of chaining steps, one step was a Python mathematical comparison. When they made this change, the accuracy went to one hundred percent,

**[13:46](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=826s)** and they could tell the accuracy of each step. All right.

**[13:51](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=831s)** I will briefly mention, uh, as well in the context of that, uh, prompt decomposition, it's a very, very common pattern, and so I wanted to talk about its impact on evaluations.

**[14:01](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=841s)** One of the most common patterns we see is semantic routing. Some kind of query comes in or an input to a workload, and the first step is, well, what kind of task is this?

**[14:11](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=851s)** If it's a, it's an easy task, go to a small model. If it's a hard task, go to a large model. And by doing this, um, what I'm doing is using the right model for the job, not de- depending on the prompt itself, but depending on the input from the user and, and the complicatedness, the complication level

**[14:30](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=870s)** of the task from the user. And the interesting piece here is, again, attaching evals to each step. And so that means for, for an eval and a semantic router, often the input that you're evaluating is a query and the output is just the number one or the number two in this case.

**[14:47](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=887s)** And what you'll see when you run the evals is often even breaking this down significantly increases your accuracy because you're removing what I call dead space or dead tokens, right?

**[14:57](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=897s)** If this was all one big prompt, what you'd see is your instructions, your instructions for your easy stuff, your instructions for your hard stuff, right? And if an easy query comes in, it only needed those easy instructions.

**[15:10](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=910s)** Those hard instructions are basically dead space. They weren't necessary, but what they are is extra cost and an opportunity for the model to get confused. So often by breaking it down this way, we see, we see the evaluation showing the accuracy popping up because you're only sending the necessary information for the task.

**[15:28](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=928s)** All right, so let's jum- jump into the good stuff. I di- I didn't mean to keep you waiting, but here we are. These are the seven most common trends I see across all generative AI, uh, workloads that have successfully scaled.

**[15:42](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=942s)** I will say I have never seen a workload go to scale without evaluations, and most of them also include these, uh, seven habits. The first one is fast.

**[15:51](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=951s)** It is the case that I have seen evaluations built with the mindset that getting results within a week is okay.

**[16:00](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=960s)** What happens is I, I make a prompt, I push it to some kind of test site, I email a team to go test it, they test it whenever they feel like, they email me back whenever they feel like, and a week later, I get to make one more change to my prompt.

**[16:12](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=972s)** And you can imagine a team that's working on that mindset, that they get to have like four changes or eight changes a month versus a team that's managed to build an evaluation framework that operates in seconds, and they can make hundreds of changes every day and hundreds of tests every day, right?

**[16:27](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=987s)** The pace of innovation and the pace of increasing your accuracy is gonna be much, much faster, uh, to the point where I don't think I've ever seen a workload scale unless it's gone through many, many iterations.

**[16:37](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=997s)** And so sometimes just knowing that at the outset is helpful for teams, um,

**[16:41](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1001s)** rather than somehow you're gonna craft this beautiful, perfect prompt your first try and never change it again. Uh, I will say, and this is what we're gonna see a f- example of in, in just a minute, um, often, uh, my, my rule of thumb target is thirty seconds to run your evaluation framework.

**[16:57](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1017s)** And you do that by using generative AI as a judge to evaluate. Or if the, if the output's numeric, like from a semantic router where it's one, two, three, you're using Python to say, "Is this...

**[17:08](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1028s)** Did it output a one? Yes or no? Is one equal one? Yes. Okay, great. Good job." Um, the reason I say thirty seconds is often what it means is you spend ten seconds in parallel sending a hundred test cases for generation.

**[17:21](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1041s)** I've created a test. I've created a prompt template I wanna test. I run it across my hundred test cases and get results, ten seconds. Then I take those results, and in a hundred more parallel calls, I judge them.

**[17:34](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1054s)** So I take my results, compare them against my gold standard, and I, and I get a hundred judges going for ten seconds. And in the final ten seconds, I take my output from my hundred judges, and I summarize it.

**[17:46](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1066s)** Often that means breaking it down by categories and by what's right and what's wrong. And so what I see in my output is not a hundred generated responses that now I have to go read through and figure junk out.

**[17:57](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1077s)** What I see in that last ten seconds is a summary where it says, "Hey, you know what? For all of your questions, all of your queries that had to do with taxes, when you got it right, here's what the trends were.

**[18:06](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1086s)** When you got it wrong, here's what the trends were." And again, it's going from that pers- from that mindset of how do I figure out what's going wrong and where the errors are and how to fix

**[18:18](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1098s)** Quantifiable, uh, is my second one. All, all effective frameworks also produce numbers, right? And I-- sometimes, depending on the teams, I get a lot of pushback on this because you're right that they're not always the exact same number every time you run the test, right?

**[18:33](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1113s)** If I turn in an essay, maybe I turned it in on Thursday and I get a score, or I turn it in on Friday. Friday, my professor has a few cups of, uh, uh, glasses of wine before grading, and so my score is a little better, right?

**[18:45](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1125s)** This happens in real life. It happens with GenAI evals. The way that we deal with it is the same in real life as it is with GenAI evals, which is we, we make it numerous, right?

**[18:56](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1136s)** Even if one-- if there's a little bit of jitter in the score, in the quantifiable score that we ask for, uh, if we have enough test cases and we average across those test cases, that jitter goes out.

**[19:06](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1146s)** Just like in grade school, hopefully you didn't turn in one assignment ever. Uh, you turned in a bunch of assignments and your sc-- your final score was the average of all of those.

**[19:15](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1155s)** The other reason why numerous is so important is that we wanna cover all of our-- we wanna be diverse and cover all of our, uh, test cases, uh, right?

**[19:25](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1165s)** So, um, oftentimes when I'm running this as an exercise with customers, even the, the, the exercise of building a hundred test cases is very valuable for the team to figure out what the scope of the project is.

**[19:37](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1177s)** Because inevitably someone will say, "Hey, when someone asks about taxes, we can, we can direct them to this site where they can get their W-2s." And then someone else will say, "No, no, no, if they ask about taxes, we can't respond at all because we're not allowed to," right?

**[19:49](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1189s)** And the team is debating the product design, nothing to do with GenAI, but it's a good exercise to understand what is the scope of what you wanna answer and, and make sure you have questions outside of what you wanna answer so that you can, you can measure that the, that the model is, is, uh, redirecting those that

**[20:05](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1205s)** are outside of scope. The next habit is explainable. This is that insight where it's like, don't just look at the outputs, look at how you got there, right? Look at how the model is reasoning.

**[20:16](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1216s)** And in particularly, uh, I said reasoning for generation and scoring, look at how your judge is reasoning as well for, for-- in, in some cases where you're asking the judge to do a lot of reasoning, because just like you're doing prompt engineering for your, for your, for your prompt for your users, you also need to eng-engineer the,

**[20:33](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1233s)** the judge prompt and make sure the judge is, is scoring correctly. Um, I'll s- I'll show a small example of that in just a minute, but the general idea is just like a, a professor grading a paper, right?

**[20:44](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1244s)** It's not necessarily that you just say, "Hey, give me a score," right? But the professor has a rubric. The professor says, "Okay, well, you need to be three pages long.

**[20:53](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1253s)** If it's not three pages long, 100% off. It needed to have five different sources cited. You didn't do that. If you only cited three, well, that's, uh, 20% off.

**[21:01](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1261s)** Uh, you needed a professional tone. Every time your tone slips out of professional, uh, I take 3% off your score." Right? And so you can see that the rules start building up, and you give really clear instructions on how the, how the, the output should be judged.

**[21:16](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1276s)** And asking your judge to explain its reasoning is often a good way to, uh, do prompt engineering for the judge.

**[21:23](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1283s)** The next is segmented. This is why I showed those slides on prompt decomposition. In practice, almost all scaled workloads are multiple steps, right? There's very, very few workloads I've ever seen that are a single prompt, right?

**[21:35](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1295s)** And what that means is you need to evaluate each step individually. And this actually is, is, uh, powerful for a number of reasons, not the least of which is that it's very rare for a workload to be a single model.

**[21:47](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1307s)** It's much more appropriate for each step. Because they're evaluated individually, we evaluate which model is appropriate. Many times as semantic router, you wanna use something like Nova Micro that's gonna give you an instant response.

**[21:58](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1318s)** It's very simple and easy. It's gonna give you one, two, three. Um, and so you can, you can, with an evaluation framework, prove to yourself the smallest model that's appropriate to use on each step.

**[22:09](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1329s)** Diverse is what I was mentioning earlier. You wanna cover all of your use cases. So sometimes I'll start by listing out what are the use cases in scope, and then make sure we have questions applying to all of them.

**[22:18](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1338s)** I will say the hundred is a rule of thumb. Sometimes if they're use cases that are like edge cases we don't really care about, I'll put in like three or four examples for that.

**[22:25](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1345s)** But the core use cases we want a lot of examples for. And then the last one I'll mention is traditional. Um, and I put this in there because there is a tendency to, uh, throw the baby out with the bathwater and say, "Hey, this is GenAI.

**[22:38](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1358s)** We're all gonna use GenAI. We're gonna GenAI everything." You know, the output of your semantic router is one. I'll use GenAI to see if that one is really the number one, right?

**[22:47](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1367s)** And, uh, the answer is no. There are a lot of traditional techniques that are very, very powerful. Um, obviously, if the output is numeric, just, just use a nu-numeric evaluation.

**[22:57](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1377s)** Uh, for things like RAG Architecture is one of the most common. Um, there's many, many types of, uh, database accuracy evaluations, retrieval and precision and F1 scores, and all of those kinds of things for question answering.

**[23:09](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1389s)** Um, simple things like measuring cost and latency are still traditional tooling. So, uh, I just wanna-- I, I put that there to highlight the fact that traditional tooling is still very, very powerful and very important, uh, in the context of GenAI evaluations.

**[23:23](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1403s)** All right. I'm gonna give a quick example of what this looks like, uh, and, uh, just, uh, visually. We start with that gold standard set. Again, this is where I think the most important, uh, use of your time is, is, is building this.

**[23:38](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1418s)** Your whole system is gonna be pointed towards and designed towards this gold standard set. So if your gold standard set has a bunch of errors, what you've done is designed a whole system that does-- that creates errors, right?

**[23:49](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1429s)** Um, so, so invest. It's always worth the time investing in building a good gold standard set.

**[23:57](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1437s)** I will, uh, as a brief aside, mention this is a, a terrible place to use GenAI. If you use GenAI to create your gold standard set, if the GenAI set creates errors, you've built, you built a system that generates the same errors that the GenAI system has, uh, and it can lead to a lot of problems.

**[24:14](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1454s)** It can be helpful to generate a, what I w- I would call a silver standard set, which is the GenAI system taking a guess at a gold standard, but it still needs to be reviewed by a human to confirm its accuracy.

**[24:25](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1465s)** All right. We take an input from that gold standard set, one of those. We put it into our prompt template, put it into our LLM in order to generate an output.

**[24:35](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1475s)** We include the answer and the reasoning. Then we take the, uh, the, the matching answer from that gold standard input, uh, and we compare it with that generated output into a judge prompt, and the judge generates a number and the reasoning behind that number.

**[24:54](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1494s)** Um, and then we pull the category. Often I'll, I'll include the category in the gold standard set so that, um, we can then, as that final step, uh, break things down by category and, um, and generate a summary for the right and wrong answers, uh, for each category.

**[25:17](https://www.youtube.com/watch?v=wHhlvcQgi9M&t=1517s)** All right. That's it. Thank you so much. I hope this was helpful. Uh, please feel free to reach out with questions and comments, and enjoy your day.
