---
title: "\"Software engineering is not about writing code\" — Benoit Schillings, Google DeepMind VP of Research"
video_id: "1P1hJ36rxM0"
url: "https://www.youtube.com/watch?v=1P1hJ36rxM0"
upload_date: "2026-07-17"
date_precision: "exact"
duration: "20:26"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3247
---

# "Software engineering is not about writing code" — Benoit Schillings, Google DeepMind VP of Research

[Watch on YouTube](https://www.youtube.com/watch?v=1P1hJ36rxM0) · uploaded 2026-07-17 · 20:26 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/1P1hJ36rxM0-research-reality-google-deepmind))

## Transcript

**[00:00](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=0s)** [on-hold jingle] Please welcome to the stage the Vice President of Research at Google DeepMind, Benoit Schillings. [upbeat music]

**[00:49](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=49s)** All right. Good morning. Uh, this is really quite exciting to be here and have a chance to, to speak with all of you. Uh, my name is Benoit Schillings.

**[00:57](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=57s)** I'm actually a bit of a noob when it comes to, to machine learning. Uh, till a year and a half ago, uh, I was working for Google X, which some of you may know.

**[01:08](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=68s)** We've done things like Waymo, which seems to be at every street corner now. Uh, we also do things like Glass. So, you know, we had, we had a mix of, uh, hits and misses.

**[01:19](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=79s)** Uh, but in many ways, this was, for me, an interesting formative experience on how to run a, a research team in a place like DeepMind. I do have an incredible team.

**[01:29](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=89s)** Uh, my team goal in DeepMind is basically to develop whatever technology will be needed to make Gemini incredible between one month and one year from now. So one month, because if you start to work on what is needed in one week, that's a very different type of job.

**[01:49](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=109s)** And one year because I don't think anybody can really predict anything that far. So, uh, that's already pretty ambitious, in my opinion, to think about things that would happen, uh, one year in the future.

**[02:02](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=122s)** We do many things, uh, under that, uh, uh, uh role. Uh, a lot of it is related to code, which will be the main subject of my talk today.

**[02:11](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=131s)** Uh, but we also do a lot of research on what is the evolution of reasoning for models, for instance. Or we do topology research. What are new type of network that might bring better performance?

**[02:24](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=144s)** Uh, we do fundamental work in the science of reinforcement learning, which is so fundamental to what we're doing today, uh, with ML.

**[02:35](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=155s)** Let's do a bit of an origin story. Um,

**[02:41](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=161s)** we started the project at X named Pitchfork, uh, in two thousand eighteen, uh, which was aimed at looking at how ML could really improve the way code is being written.

**[02:54](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=174s)** And this was very interesting because in two thousand eighteen when we presented that at Google, honestly, nobody would give us the time of day. Uh, there was that point like, "Why would you ever need ML to, to write code?"

**[03:09](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=189s)** Um, at the same time, I think that we totally underestimated how fast this could go. When we did that project originally, the idea was to look at how we could speed up the evolution of a piece of code.

**[03:22](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=202s)** How could we make many of those small changes which slows down code development speed? You know, the small edit which requires a review that takes three days and how we could compress that cycle.

**[03:35](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=215s)** Some people were talking about vibe coding, writing code in English. And at the time, honestly, I totally dismissed that. I was, "That's why we have programming language. English is not a programming language."

**[03:45](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=225s)** Well, I, I, I guess I was pretty wrong on that front. But the resistance we felt at the time reminded me of how my own career was pretty resistive to, to change.

**[03:58](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=238s)** Um, I've been writing code for forty-five years. Uh, I started by writing video game for Apple II and Commodore 64. So, uh, my formation was to write assembly language.

**[04:12](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=252s)** And when you spend a long time writing assembly language, you look at compilers with a lot of suspicion, right? Are those things really working correctly? And then when you switch to C++ and use compiler, you lose-- you look at garbage collected languages as this.

**[04:27](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=267s)** "Hmm, that's not real programming. You need to manage your memory." Well, today I use Python and vibe coding. So, uh, even old dogs can learn new tricks. So, uh, but, but I, I do understand what happened there.

**[04:43](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=283s)** I think that we have a number of eras in what happened with software and, and the first one was, you know, the one where I started writing code, where the fundamental limit was really the machine.

**[04:55](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=295s)** And there was a lot of work to go and extract the last ounce of power out of those machine. And that was the days of, uh, um, assembly language, where you really needed to be incredibly accurate in the way you were writing code.

**[05:11](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=311s)** Computing became much cheaper, and we switched to the modern cloud era, where getting the best performance is not the most critical aspect. You can actually brute force many problems.

**[05:24](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=324s)** But really what became the limiting factor was the ability for us to design, uh, in a modular way. You know, this was the era where software was write it only once, and this was this whole idea of: How are you going to build libraries?

**[05:40](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=340s)** How are you going to write functions? How are you going to break down that problem into something that is long-term manageable? The limitation there, uh, and that determined a lot of how our software process are working, were actually the human brain.

**[05:55](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=355s)** Uh, a traditional human, typical human is able to get the context between seven and nine tokens. I mean, we, we have very rich tokens, but you compare that to modern ML, where the context is basically going to be infinite pretty soon.

**[06:11](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=371s)** Uh, that fundamental limitation of human determine a lot of how software was being written. This is over, and we're switching now to that AI frontier, where really writing the code is not the challenge anymore.

**[06:26](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=386s)** Uh, I'll speak some more about it, but the bottlenecks are really how do you ensure that that code is what you really wanted? Because writing the code is easy, but getting what is needed for a specific problem can be much harder to, to specify.

**[06:41](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=401s)** So humans, at least in the near future, will be that role of architecture or thinking of what are really the implication of that piece of code I'm getting the ML to, to design.

**[06:53](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=413s)** Inductive thinking is another category where I think humans still have a, a very clear edge, uh, which is to look at a system in a much wider context and to be able to detect patterns and from those pattern take some decision.

**[07:09](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=429s)** So where are we today? Uh, superhuman syntax generation.

**[07:15](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=435s)** When is the last time I got Gemini to write a function for me and I looked at the function and I was like, "I can do that better"?

**[07:23](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=443s)** It's over. Uh, I think that the minutia of code writing, I mean, you can fight, you can argue, you can find counter example, but that time is, is gone.

**[07:34](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=454s)** Where we still have a lot of work to do is multi-step code base. Uh, software engineering is not about writing code. Software engineering is the first time you join a company and you realize that there are thirty-five million lines of PHP in the code base and that you need to make some changes.

**[07:53](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=473s)** That, that's the day you understand what software engineering is. And that's a place where, where models today or frontier models are progressing, but this ability to manage that extreme complexity and break it down into mana-manageable pieces is a place where the frontier is still moving.

**[08:11](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=491s)** Um, it goes all the way to architecture. Uh, you look at, I don't know, the Google architecture. Thanks God, we have Jeff Dean, which was, you know, the, the key architect there.

**[08:23](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=503s)** But that's the level of thinking which has many implication, which can go from how do you do hardware optimization? How do you manage security? How do you build a system so that ten years later you're not full of regrets?

**[08:36](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=516s)** And I, I think this is really the, the range of progress, uh, we are working on today. So code is over, but there's plenty to do. There's plenty of progress to be made.

**[08:48](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=528s)** Now, code is a very unique problem, and in some way, that's the reason we, we did Pitchfork on this. Um,

**[08:57](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=537s)** first of all, code is a lot of data. There are other domains where you can find a lot of data to train your model, but code was so incredible.

**[09:05](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=545s)** You could go and go on GitHub and start to, to scrape GitHub. So th-this was one of those problem where the amount of training data was a very unique situation.

**[09:16](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=556s)** It is also a domain where doing verification is reasonable. You can run a piece of code, you can compile it, you can have unit test. So the ability to figure out is the model generating something correct was something that was pretty reasonable to do.

**[09:33](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=573s)** That brought us where we are today. But today, what happened is that we ran out of training data. Uh, I think that eighty percent of the new code added to GitHub today is machine-generated.

**[09:45](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=585s)** So the notion of human bringing some knowledge that can be used for mining and to train model is reaching an end. But the good news is that we can do self-play, and self-play is something we always liked a lot at DeepMind.

**[10:01](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=601s)** I suppose all know AlphaZero. AlphaZero became a superhuman Go and chess player without any human knowledge, just by playing against itself. We are now at that stage where frontier model for code are able to do the same, where they can create their own challenge, they can judge the validity of the answer.

**[10:22](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=622s)** They can even, to some extent, judge the architecture. So that ability to do those hundreds of millions of hours of self-play writing code is the thing that will bring us to the, to the next layer.

**[10:36](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=636s)** You know, it's interesting. Um, do the experiment. Take a, a brilliant software engineer, lock him in a room, lock him or her in a room for two years and feed pizza, and give the mission you need to become a better software engineer.

**[10:51](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=651s)** Uh, what do you do as a person? You, you give yourself some challenges, challenges that you can verify, and you keep working and coding on those challenges. We can do the same here.

**[11:00](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=660s)** So this is an issue of how much compute, how much self-play time we can have, but that will bring the horizon of how far we go in superhuman coding.

**[11:13](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=673s)** So the economics of code are, are changing dramatically. You know, as I say, we developed a whole software engineering culture and infrastructure and set of companies based on the assumption that writing code was the hard part, that this was the expensive part.

**[11:29](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=689s)** We're now in a world where writing code is free, uh, or nearly free. That's why I've got the tilde there.

**[11:37](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=697s)** That means that the amount of code that we're going to see produced is going to explode. A-and there are some hard implications to that. First is the question of design and adequacy.

**[11:49](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=709s)** How in front of that mountain of code which will be written or written dynamically, how do we keep systems which works and are reliable at the macroscopic level? Great role for human.

**[12:01](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=721s)** It is also the issue that, you know, we're writing code, and we're not reading it very much anymore. I mean, I, I know we still have code review, but, uh, I would predict that in one year we'll let Gemini or other model generate the code, and nobody will actually look at it.

**[12:19](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=739s)** Um, you know, it's similar to compilers. Who still check the assembly output of their compiler? I am-- May-maybe, uh, someone there. But, um, that, that's probably the end of it.

**[12:30](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=750s)** So the, the same thing is going to happen to code, and that brings some question of what are the new process that we need to put in place to keep that manageable.

**[12:40](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=760s)** And that's where I've got a [clears throat] a bit of a list. Active guardrails. I mean, you've all seen the news of Mythos looking at a piece of code and detecting a unreasonable number of vulnerability in that code.

**[12:56](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=776s)** Um, there is a rush to go and patch those vulnerability, but I think that's going to be a never-ending process. You know, we're going to get a certain layer of vulnerability discovered by models.

**[13:09](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=789s)** We're going to fix those. Models will get smarter. They will go a bit deeper and find even more subtle vulnerability. So I think that the first aspect is that we need to think at least as much about code security and the implication of a piece of code than on the code writing itself.

**[13:27](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=807s)** A-and the grail, and, you know, something my team is working actively on, is instead of detecting the vulnerability and then suggesting some fix, how about teaching model to write correct thing from the start?

**[13:43](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=823s)** And that is very, very hard to do because it is very context-dependent.

**[13:48](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=828s)** The other aspect is that, you know, that's what I call inductive architecture. Uh, I think that models today are still not very good at transferring knowledge, of taking knowledge from one domain and applying it to another one or taking two concepts and finding the intersection of those concepts to be-- tho-those concepts to be able to do deductive

**[14:11](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=851s)** thinking. If we really want to write those very complex software system using ML, that is a skill that we need to teach. And, you know, one aspect of that is to really teach models how to do correct planning in front of a problem.

**[14:25](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=865s)** How do you look at a very complex problem and decide what is the right decomposition of that problem that will bring the best clarity or correctness to the, to the problem?

**[14:36](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=876s)** We also need to change the way we do evaluation. I mean, uh, SWE-bench is infamous in, in my book because SWE-bench verifies if a piece of code runs and produce the right output.

**[14:51](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=891s)** That's only a small part of, as I mentioned earlier, of code engineering. So for instance, I think that we need some problems much more in those benchmark that we use which are open-ended problem.

**[15:04](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=904s)** Uh, I'll, I'll give an example. Uh, I love the question of text compression. How many bits per character do you need, and how far can you go? So that's a very simple eval to, to write.

**[15:15](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=915s)** You just take a piece of ten megabyte of code, and you tell the model, "Write the best compressor you can that is lossless." And the loss function in that case will be, you know, the size of the compressed file plus the size of the source code.

**[15:29](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=929s)** That's never-ending. I mean, those problems are, I think, what's going to force those model to do novel things like creating totally new algorithmic, for instance. And I, I think we're now getting to that stage.

**[15:45](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=945s)** Writing code or doing software engineering is not thinking as a chain of tokens.

**[15:51](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=951s)** Thinking and reasoning today is chain of thought which has been, you know, very successful and improve models a lot. But humans, of course, are much more complex in the way they, they think about problems.

**[16:03](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=963s)** I, I always think that code writing is a very visual activity, and that can be, I don't know, the block diagram of what you're doing or the flow of data through your code.

**[16:14](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=974s)** Uh, but saying that code will be just a set of token that you emit that are going to be the code, I think goes only up to a certain point.

**[16:24](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=984s)** That's a very interesting aspect to what we do at Google. Gemini, we made a choice from the onset that this would be a multimodal model that, you know, text was only one of the modality that Gemini would be able to apply.

**[16:38](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=998s)** And we're starting to see, you know, how can a model start to think in term of spatial or dynamic representation to, to solve problem. And I think that's going to become a, a must-have.

**[16:52](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=1012s)** Another interesting question is: Is this time to create a new language for models?

**[16:58](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=1018s)** Python, you name it, have been invented for humans, and those language are not very good to write safe or reliable code. I mean, they are, they are great to write code, but they are certainly not the, the best thing.

**[17:13](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=1033s)** I think we're getting to the point where since the pain of writing the code does not exist anymore, how about we make writing the code much harder by having, you know, very strongly typed languages or, you know, some inspiration from Lean on how to write code that by design it's not going to be perfect.

**[17:32](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=1052s)** I mean, program proof is something which has some limits, but at least putting the burden of correctness, uh, on the model. So I don't know if we have some language designers here, but I, I, I think there's something really to be done there.

**[17:45](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=1065s)** And it doesn't need to be human readable. I, I don't think that that will matter anymore.

**[17:51](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=1071s)** So beyond code, um, code is a universal language to solve problems. Uh, I think that what we're starting to see is this ability to experiment very quickly in code is impacting other domain very quickly because doing experiment becomes basically free.

**[18:10](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=1090s)** So I think that looking at that intersection of code writing and atoms or science is another big front that we are opening. That is the place where true novelty is going to appear.

**[18:24](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=1104s)** Two which are especially exciting for me is chemistry. Um, you know, as humans, we do not understand chemistry, or we understand a very, very s- small sliver of chemistry.

**[18:36](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=1116s)** Once you have more than twenty atoms in your molecule, it's like, well, we don't know what that thing is going to do. Uh, I think we're going to see incredible things emerging out of that.

**[18:45](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=1125s)** I mean, once you are able to put ten thousand atom together, that starts to look like life. So what are all the other things you can do with ten thousand atoms?

**[18:54](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=1134s)** Biology, you probably heard plenty about it, but you know, biology is the case of nature did an incredible engineering job and terrible job at documentation. Um, but we can crack through that now.

**[19:08](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=1148s)** Models are able to find those relationship that might be elusive for us. So I think that that is something that will open incredible door.

**[19:17](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=1157s)** And then there is what I call the gold we cannot see. Humans are incredibly biased in what we feel is the correct solution. I mean, we're the result of an evolutionary training that help us survive in the jungle, right?

**[19:31](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=1171s)** Not doing quantum computing. So I think that even though we can be brilliant and innovative, there are a whole bunch of progress and breakthrough that can be done, which we just cannot see or perceive.

**[19:45](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=1185s)** If I had more time, I would give some examples, but I think that's one of the thing where ML is such a different viewpoint on many of those problems that we're going to get the, "Oh my God, this was in front of us the whole time, and we could not see it."

**[19:59](https://www.youtube.com/watch?v=1P1hJ36rxM0&t=1199s)** So exciting times ahead. Thank you very much. [audience applauding] [upbeat music]
