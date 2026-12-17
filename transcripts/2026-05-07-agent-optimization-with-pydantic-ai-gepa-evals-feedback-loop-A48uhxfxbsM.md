---
title: "Agent Optimization with Pydantic AI: GEPA, Evals, Feedback Loops — Samuel Colvin, Pydantic"
video_id: "A48uhxfxbsM"
url: "https://www.youtube.com/watch?v=A48uhxfxbsM"
upload_date: "2026-05-07"
date_precision: "exact"
duration: "1:20:40"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 14104
---

# Agent Optimization with Pydantic AI: GEPA, Evals, Feedback Loops — Samuel Colvin, Pydantic

[Watch on YouTube](https://www.youtube.com/watch?v=A48uhxfxbsM) · uploaded 2026-05-07 · 1:20:40 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/A48uhxfxbsM-playground-in-prod-optimising-agents-in-production))

## Transcript

**[00:00](https://www.youtube.com/watch?v=A48uhxfxbsM&t=0s)** [upbeat music] I'm Samuel.

**[00:15](https://www.youtube.com/watch?v=A48uhxfxbsM&t=15s)** I'm probably best known as the creator of Pydantic, the, the open source library. Now I run Pydantic, the company. We do a bunch of stuff. Um, Pydantic, we still maintain Pydantic Validation, of course.

**[00:26](https://www.youtube.com/watch?v=A48uhxfxbsM&t=26s)** We have Pydantic AI, the agent framework, and then we have Pydantic Logfire, our observability platform. How many people coming into this know, have heard the word Pydantic? Just, just to...

**[00:35](https://www.youtube.com/watch?v=A48uhxfxbsM&t=35s)** Okay, that's reassuring. Um, and how many people have at some point played with Pydantic AI? Yeah, Pydantic AI, and Logfire? Okay. So most people. Um, Logfire is fundamentally under the hood, a general observability platform, OpenTelemetry, logs, metrics, traces.

**[00:52](https://www.youtube.com/watch?v=A48uhxfxbsM&t=52s)** I don't really believe in AI observability. I think it's a feature, not a category, and it will get eaten by either observability or AI at some point. But today we sell as AI observability because that is understandably the thing that people want.

**[01:05](https://www.youtube.com/watch?v=A48uhxfxbsM&t=65s)** Um, one of... So we go beyond, like, the standard observability of logs, metrics, traces. We do stuff like evals, which I'll talk about a bit today, and managed variables is one of the, one of the newer features.

**[01:17](https://www.youtube.com/watch?v=A48uhxfxbsM&t=77s)** Um, and then the step beyond managed fe- managed variables, which we're working on at the moment, is then optimizing your agent, uh, autonomously, effectively from the platform. That's not what I'm gonna demonstrate today.

**[01:28](https://www.youtube.com/watch?v=A48uhxfxbsM&t=88s)** I'm gonna talk about GEPA and how you can use it with managed variables, kind of in a somewhat Heath Robinson way until we have the full end-to-end all singing, all dancing, you give us, uh, your money, and we magically optimize your agent.

**[01:41](https://www.youtube.com/watch?v=A48uhxfxbsM&t=101s)** Probably also more interesting than the, like, magically we make your agent better argument anyway. Um, so yeah, there are two, there are two, um, core subjects I'm gonna talk about, and then I'm gonna try and put them together at the end.

**[01:55](https://www.youtube.com/watch?v=A48uhxfxbsM&t=115s)** So GEPA, um, is a library. How many people here have heard of, have heard of GEPA and, and kind of feel like they understand what it does? Okay. Well, that, that, that probably includes me to an extent.

**[02:05](https://www.youtube.com/watch?v=A48uhxfxbsM&t=125s)** Um, so it, it... The name comes from, uh, genetic Pareto. So it's a genetic algorithm in the sense that it, uh, looks for the best, um, value of some kind.

**[02:17](https://www.youtube.com/watch?v=A48uhxfxbsM&t=137s)** Um, and then once it's found a good value, it kind of mixes it with some other values that appear to be good and produces a new, um, candidate a-and tries to, uh, optimize that.

**[02:27](https://www.youtube.com/watch?v=A48uhxfxbsM&t=147s)** So it's ultimately an optimization library. It optimizes a string. Now, that string can be a simple text prompt, or it can be some JSON data, which ultimately contains whatever you want.

**[02:37](https://www.youtube.com/watch?v=A48uhxfxbsM&t=157s)** Um, and the Pareto bit comes from, it basically takes candidate from the kind of Pareto frontier of the best, uh, examples it has. So it is effectively, if you imagine you're breeding racehorses, you take the best racehorses, and you breed them each time.

**[02:51](https://www.youtube.com/watch?v=A48uhxfxbsM&t=171s)** You don't, for the most part, go and take some really slow horse and, like, add it into the mix to see what happens. You take all of the, like, best racehorses and breed them and hope to get to, to better, better racehorses, and it does a similar thing.

**[03:02](https://www.youtube.com/watch?v=A48uhxfxbsM&t=182s)** And then the second is managed variables. So

**[03:06](https://www.youtube.com/watch?v=A48uhxfxbsM&t=186s)** lots of platforms, including ours, have prompt management. So basically the idea that you can have, uh, your text prompt i-in the platform, and you can edit it from there.

**[03:14](https://www.youtube.com/watch?v=A48uhxfxbsM&t=194s)** We take, uh, managed variables one step further. Uh, sorry. We take pro-, um, uh, prompt management one step further, and we have managed variables. So they don't have to be just text.

**[03:23](https://www.youtube.com/watch?v=A48uhxfxbsM&t=203s)** They can be effectively any object that you can define with a Pydantic model can be, uh, managed inside, inside Logfire. And so we're gonna, we're gonna kind of try and com-combine those two things today.

**[03:35](https://www.youtube.com/watch?v=A48uhxfxbsM&t=215s)** I will say a-a-at the beginning of this, due to some family situations, I wrote most of this talk overnight. So, uh, maybe in keeping with the rest of this conference, it may be slightly, uh, chaotic.

**[03:47](https://www.youtube.com/watch?v=A48uhxfxbsM&t=227s)** If I... If what I'm saying doesn't make sense or I go to sleep at any point in this talk, please throw something at me, and I will endeavor to make more sense.

**[03:55](https://www.youtube.com/watch?v=A48uhxfxbsM&t=235s)** Um, so I'm gonna talk quickly about the subject that we're gonna go and optimize. It has to do with politics. Don't worry, it's not particularly controversial politics relative to what's going on at the moment.

**[04:08](https://www.youtube.com/watch?v=A48uhxfxbsM&t=248s)** But, um, how many people... Actually, I wo- I won't do the how many people. There's a, there's a, um, podcast called, um, The Rest is Politics, which I'm a big, big fan of and a big listener to.

**[04:17](https://www.youtube.com/watch?v=A48uhxfxbsM&t=257s)** They were having a conversation back in April last year, almost exactly a year ago, in fact, about how many politicians basically come from, like, political, um, dynasties, families of, of politicians.

**[04:29](https://www.youtube.com/watch?v=A48uhxfxbsM&t=269s)** And there was a lot of, like, bluster about what the answer might be, and I used Pydantic AI to go and analyze the Wikipedia article for each MP to basically look for references to, um, their relations who were also politicians, and therefore was able to come up with some percentage.

**[04:44](https://www.youtube.com/watch?v=A48uhxfxbsM&t=284s)** I think it might have been twenty-four percent of MPs have, uh, some kind of, uh, ancestor who is a, who is a politician. But at the time, I basically just ran it with whatever model I could get, got an answer, submitted my question to The Rest is Politics.

**[04:57](https://www.youtube.com/watch?v=A48uhxfxbsM&t=297s)** They read it out. That was very nice. But, like, I didn't actually go and check how well it had done. And so here we're gonna take, um, that challenge and try to optimize it to improve the prompt that we use.

**[05:09](https://www.youtube.com/watch?v=A48uhxfxbsM&t=309s)** Uh, the, the subtlety... Let me, let me go into some code here and, and talk through the task. So hopefully this is a scale you can read.

**[05:20](https://www.youtube.com/watch?v=A48uhxfxbsM&t=320s)** Um, there's a bunch of, uh, fluff here. In particular, there's a, there's a, um, a archive file here that will be automatically downloaded if you run the script, so you don't have to go and do all the scraping from Wikipedia, which just contains the, the basically the raw HTML of the Wikipedia pages.

**[05:36](https://www.youtube.com/watch?v=A48uhxfxbsM&t=336s)** Um, we then have some schema for, for the, for the MP's data, and then we have schema for their relations. So in particular, so this is obviously the name, the role they might have had, in particular their relations.

**[05:48](https://www.youtube.com/watch?v=A48uhxfxbsM&t=348s)** So whether they're a, like, sibling or a spouse or a grandparent. And in particular, with regard to the question that we're trying to answer about, uh, kind of, um, political dynasties, it isn't really relevant if someone has a child or a spouse or a sibling who is also a politician.

**[06:06](https://www.youtube.com/watch?v=A48uhxfxbsM&t=366s)** It's to do with their, like, parents' generation or parents, parents... basically ancestors. And this is something that I found really hard to get models to, um, to respect. Once you said relations, it just couldn't help but add spouse or children or, uh, sister-in-law into the, into the mix.

**[06:25](https://www.youtube.com/watch?v=A48uhxfxbsM&t=385s)** And so the way I actually went and solved this last year was I basically said, "Include the relation, whatever it is," and then afterwards I went through and scanned and removed the ones which were obviously, um, the same generation or beneath, as it were.

**[06:37](https://www.youtube.com/watch?v=A48uhxfxbsM&t=397s)** So here, one of the things we're trying to optimize is finding a prompt which will get the agent to efficiently discount, uh, yeah, non- non-ancestors.

**[06:49](https://www.youtube.com/watch?v=A48uhxfxbsM&t=409s)** Um, so this is a schema we have. Um, we've got a task input which is, which is relevant. We have some, some very basic, um, initial instructions, uh, for the agent.

**[06:58](https://www.youtube.com/watch?v=A48uhxfxbsM&t=418s)** We have some slightly more advanced instructions, so we can kind of see how the two perform, and then ultimately we're gonna try to optimize to find an even better prompt.

**[07:10](https://www.youtube.com/watch?v=A48uhxfxbsM&t=430s)** So, uh, the, the core of this is this, this Pydantic AI agent. Uh, it's actually just using a hard-coded model. It's a variable because in theory you can substitute it with the command line, but I don't think we need to today.

**[07:23](https://www.youtube.com/watch?v=A48uhxfxbsM&t=443s)** Um, the most interesting bit is that the, the way that we're doing this is effectively a structured output question. So this could be... This is equivalent to any other structured output.

**[07:32](https://www.youtube.com/watch?v=A48uhxfxbsM&t=452s)** Find the address in this email, um, find the invoice lines in this PDF, whatever it might be. But we're using the same idea of structured outputs to go and find this, this political relation.

**[07:44](https://www.youtube.com/watch?v=A48uhxfxbsM&t=464s)** So we're just, we're just substituting in, uh... Yeah, so we're just, we're just setting the output type to be list of, uh, political relations. Um,

**[07:54](https://www.youtube.com/watch?v=A48uhxfxbsM&t=474s)** we set the instructions from above, um, and then ultimately when we go and run the agent, all we're doing is taking the HTML, doing a little bit of processing with Beautiful Soup to strip-- to get out the text, so we don't have to take all of the, like, other crap going on in the HTML page, and then

**[08:09](https://www.youtube.com/watch?v=A48uhxfxbsM&t=489s)** we're passing it to the agent. And this works surprisingly, surprisingly well. If you go and, if you go and read through the, the cases, you will see that it is pretty damn accurate at finding all political relations.

**[08:19](https://www.youtube.com/watch?v=A48uhxfxbsM&t=499s)** Even the relatively dumb models do a pretty good job. The main place where they get confused is, are their relations political versus, like, otherwise, uh, like public figures and this idea of a relation being an ancestor seem to really confuse the models.

**[08:37](https://www.youtube.com/watch?v=A48uhxfxbsM&t=517s)** Um, you will see if you look in the rest of, uh, the files here, I'm sorry if the, if the file explorer is small, but, um, once you run it once, you'll have this MPs directory which contains, uh, a JSON file with, um, the MPs and the URLs and the, the re- the raw data, um, and most

**[08:58](https://www.youtube.com/watch?v=A48uhxfxbsM&t=538s)** importantly of all the pages, which is the, the HTML pages, as I say. That will just be downloaded and put into that directory the first time you run it.

**[09:05](https://www.youtube.com/watch?v=A48uhxfxbsM&t=545s)** Um, yeah. And then there's also this golden relations. So this is supposedly the exactly correct answer for each politician. So, um, uh, Stephen Kinnock has, uh, I mean, for anyone who's [REDACTED:origin] will know a, like, reasonably famous political name.

**[09:24](https://www.youtube.com/watch?v=A48uhxfxbsM&t=564s)** He has a bunch of political relations. Um, uh, you see here that again, it's included his wife, who was the Prime Minister of Denmark, even though, um... I, I'm seeing some question, questions there.

**[09:37](https://www.youtube.com/watch?v=A48uhxfxbsM&t=577s)** I believe that's true. Um, even though we, we said don't include relations. That's why I've used this technique of basically including those relations and then stripping them out based on what the relation is.

**[09:48](https://www.youtube.com/watch?v=A48uhxfxbsM&t=588s)** Um, et cetera, et cetera. And this, um, I believe this is pretty accurate. Truth is, we ran it, we just ran a similar script with the, with the, like, with Opus four point six to get that data, but I've, I've checked it quite a lot, and it appears to be pretty much correct.

**[10:03](https://www.youtube.com/watch?v=A48uhxfxbsM&t=603s)** And so in terms of the, the first step here is to run some evals against this and, um,

**[10:11](https://www.youtube.com/watch?v=A48uhxfxbsM&t=611s)** uh, demonstrate that it's the, the, like, performance relative to the golden dataset. But before we do that, I'm just gonna run it, um,

**[10:21](https://www.youtube.com/watch?v=A48uhxfxbsM&t=621s)** run a single te- case in the terminal and show what's going on, just so that you have some feeling for what we're doing here. So I think if I look in task here,

**[10:33](https://www.youtube.com/watch?v=A48uhxfxbsM&t=633s)** uh, yeah, if I go, um, uv run task, uh, two is the ID of the, the first politician for some reason, Stephen Kinnock. We'll go and run the model and successfully find the two relations.

**[10:49](https://www.youtube.com/watch?v=A48uhxfxbsM&t=649s)** And in this case, we've prompted it and said, uh, "Don't include... Only include ancestors," so it's done that correctly, and it's excluded his wife. Um,

**[10:58](https://www.youtube.com/watch?v=A48uhxfxbsM&t=658s)** d- I mean, I guess people want to ki- w-would prefer to, to, like, run along with this and, and try this themselves. Is that, is that true? Okay. So you will-- To do that, you will need...

**[11:09](https://www.youtube.com/watch?v=A48uhxfxbsM&t=669s)** And, um, you-- Ideally, you'd have a Logfire account. That would allow you to do the managed variable stuff. You can use a free Logfire account. The, the free tier is extremely generous, so everything you're doing there is free.

**[11:21](https://www.youtube.com/watch?v=A48uhxfxbsM&t=681s)** The other thing you need is obviously an API key to connect to the models. You have two choices there. Either in the code, we will basically be using,

**[11:30](https://www.youtube.com/watch?v=A48uhxfxbsM&t=690s)** uh, Pydantic AI Gateway as a simple way of being able to access all of the models. So you just see gateway prefix in front of the model name. Uh, if you have your own OpenAI or Anthropic key and you wanna use that, just remove the gateway prefix and it will work.

**[11:43](https://www.youtube.com/watch?v=A48uhxfxbsM&t=703s)** Um, if you want to use Pydantic AI Gateway so that everything just works, I'm just gonna generate an API key in Logfire and share it with you all, hence that channel, and put a, put a limit on it and hope you don't-- no one goes and uses it all up before we finish the lesson, finish the, finish

**[11:58](https://www.youtube.com/watch?v=A48uhxfxbsM&t=718s)** the workshop. So, um, I'm in, in Logfire here. I'm gonna go into gateway. Um, if I had set this up more formally, we could basically invite you all, and you could all go and generate your own keys, and you'd all have your own limits.

**[12:13](https://www.youtube.com/watch?v=A48uhxfxbsM&t=733s)** I have not prepped that, and so I'm just gonna re- generate one key. Uh, with a thousand dollar limit and hope we-- that does the, does the job today.

**[12:20](https://www.youtube.com/watch?v=A48uhxfxbsM&t=740s)** Uh, and then delete it after, after the workshop. Um,

**[12:32](https://www.youtube.com/watch?v=A48uhxfxbsM&t=752s)** so I'm just gonna copy that into this channel here.

**[12:39](https://www.youtube.com/watch?v=A48uhxfxbsM&t=759s)** Um, so you should just be able to s- uh, export that environment variable, um, and then when you run your code, for example, this, this task here, uv run task 2, um, you should get, get an output there.

**[12:53](https://www.youtube.com/watch?v=A48uhxfxbsM&t=773s)** Um, shall I wait a couple of minutes for everyone to... The other thing you'll need to do is set up Logfire for when you run, um, the evals and the, the simplest way of doing that is once you've run uv sync in this di- So you'll be in this directory, you'll run uv sync.

**[13:11](https://www.youtube.com/watch?v=A48uhxfxbsM&t=791s)** So note we're in the, we're in the sub-directory for this, this talk. We'll run uv sync,

**[13:17](https://www.youtube.com/watch?v=A48uhxfxbsM&t=797s)** um, and then to connect it to your, your project, you'll see here my project is called, uh, demo. So I'm gonna run uv, uh, run logfire projects use demo.

**[13:32](https://www.youtube.com/watch?v=A48uhxfxbsM&t=812s)** Demo being the name of the project that I wanna connect it to, and that will go and connect Logfire in this directory to the demo. So when I go and run stuff, it will output, uh, w- record, uh, traces to Logfire and use the managed variables from there.

**[13:45](https://www.youtube.com/watch?v=A48uhxfxbsM&t=825s)** Um, I'll wait a couple of minutes 'cause I'm sure people wanna get a bit set up and get that kind of, like, very simple hello world thing, thing working, um, and then we can move on.

**[13:55](https://www.youtube.com/watch?v=A48uhxfxbsM&t=835s)** Anyone got any, any questions while we're just getting that set up?

**[13:59](https://www.youtube.com/watch?v=A48uhxfxbsM&t=839s)** Yeah. What, what does gateway mean in the model?

**[14:03](https://www.youtube.com/watch?v=A48uhxfxbsM&t=843s)** Uh, so AI gateways, we have one, but we're by no means the only ones. Uh, the idea is, uh, you can basically make requests to most models through, through our gateway with one API key.

**[14:15](https://www.youtube.com/watch?v=A48uhxfxbsM&t=855s)** And in particular, we, we have observability. So if you're, if you're using the, the production version, you can see requests that your team are making or that your agents are making.

**[14:24](https://www.youtube.com/watch?v=A48uhxfxbsM&t=864s)** Um, we have things like caching and fallback, so if one model fails, we can fall back to another one, uh, et cetera, et cetera. But in this context, it just means you can have one API key and connect to Anthropic or OpenAI or Groq with a Q or, uh, Gemini models.

**[14:41](https://www.youtube.com/watch?v=A48uhxfxbsM&t=881s)** So gateway is your own product or something?

**[14:43](https://www.youtube.com/watch?v=A48uhxfxbsM&t=883s)** Yes. But as I say, you don't have to use it here, but it might just make things easier to, to get all of the models working.

**[14:57](https://www.youtube.com/watch?v=A48uhxfxbsM&t=897s)** I'll wait a couple of minutes, but any, any questions or should I go on?

**[15:01](https://www.youtube.com/watch?v=A48uhxfxbsM&t=901s)** What was the directory name? What was the directory name?

**[15:03](https://www.youtube.com/watch?v=A48uhxfxbsM&t=903s)** Sorry.

**[15:04](https://www.youtube.com/watch?v=A48uhxfxbsM&t=904s)** Directory name.

**[15:06](https://www.youtube.com/watch?v=A48uhxfxbsM&t=906s)** Uh, so it's, it's, uh, the, the repo itself, uh,

**[15:11](https://www.youtube.com/watch?v=A48uhxfxbsM&t=911s)** is, um, uh, GitHub Pydantic slash talks, and then the directory is twenty twenty-six oh four AI engineer.

**[15:34](https://www.youtube.com/watch?v=A48uhxfxbsM&t=934s)** It wants me to log-- to authenticate through, through a browser even though-

**[15:38](https://www.youtube.com/watch?v=A48uhxfxbsM&t=938s)** Have you logged in with Logfire before?

**[15:40](https://www.youtube.com/watch?v=A48uhxfxbsM&t=940s)** No.

**[15:41](https://www.youtube.com/watch?v=A48uhxfxbsM&t=941s)** Okay. So you'll need to do that so that you have the, um, machine key.

**[15:49](https://www.youtube.com/watch?v=A48uhxfxbsM&t=949s)** So I think it's uv run logfire auth. Sorry, I, I've done that.

**[16:51](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1011s)** So I'm gonna keep going just to, to keep things moving, but like, unless anyone has any, any questions. So we now have the, the very basic case working. What we wanna do is run an eval to see how, um, uh, our model with this-- with our prompt is per-per-performing relative to our golden dataset.

**[17:11](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1031s)** So you will see if we go into evals here, we have, um,

**[17:17](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1037s)** uh... Where's the dataset defined? Sorry. Um, you'll see at the top, um, we have the load dataset, which is gonna basically create our, um, our dataset, which is the, the object that we can then call eval on.

**[17:34](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1054s)** Um, this is gonna load, um, the, the, um, the cases which, um-- and, and basically create one case for each of the, each of the MPs that we're, that we're gonna run.

**[17:49](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1069s)** Um, and then it's gonna create, yeah, g-go through and, uh, generate these cases and ultimately return this dataset, dataset object. And we're gonna register one custom evaluator here, which, um, in turn actually generates a whole bunch of metrics or assertions for, like, how accurate this, um, uh, this run is.

**[18:10](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1090s)** Um, I don't think... I mean, you can go and read through the logic. I'm not gonna go through each individual bit. I'm not claiming here that these are the perfect set of evals in terms of the actual evaluators.

**[18:20](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1100s)** But they're, they're a useful start. Um, the point is, if you go, if... I can-- you can look through the docs, but we have a bunch of pre-built evaluators like LLM as a Judge.

**[18:30](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1110s)** Um, and then we allow you to j- uh, define your own. And generally, defining your own is far better than LLM as a Judge, 'cause the LLM as a Judge is effectively the kind of, you know...

**[18:39](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1119s)** I don't know if it's politically acceptable, but the kind of lunatics running the asylum, and it can lead to, lead to slight issues. So, if you can have a like deterministic eval like this where we're comparing what the result is versus a golden dataset, that's much better.

**[18:52](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1132s)** Um, uh, and so if you look in main where we're gonna go and run this, ultimately main is really just a CLI. So we set up a bunch of CLI cases, and then in the case of eval, we run the run evaluation function.

**[19:08](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1148s)** If you look in here, ultimately what we're doing, print out a bit of stuff, and then we're just gonna call this evaluate function. We're using Pydantic AI's override functionality to override, uh, the prompt that is set by default with, um, with the custom prompt that we're using for that particular that we're evaluating, and a model that we're

**[19:26](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1166s)** evaluating. We're not actually gonna change model in this case. Um,

**[19:32](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1172s)** and so we're... Yeah, we're gonna... And we'll then go and call... So ultimately, we're calling dataset.evaluate, which takes a function, which is the actual function we're gonna go and, um, perform the evaluation on.

**[19:44](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1184s)** And that will in parallel with a, uh, max concurrency of five, go and run, uh, all of our cases, um, which we will, you will see in a minute.

**[19:55](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1195s)** Um, and then we're gonna give it some name, um, so that we can look at it in Logfire.

**[20:01](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1201s)** Now, w- you will also see here we've set up Logfire at the, at the top here. if-token-present just means it would run without causing an error if you don't have the, the token set.

**[20:10](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1210s)** Um, we set an environment service name. We're not gonna print to the console because, uh, in these complex cases, it's actually very quite tricky to see what's going on in the terminal.

**[20:19](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1219s)** It doesn't really help to have Logfire kind of printing to the terminal. And then we've switched off scrubbing because occasionally something like the word password or auth or something will appear in an output, and we- we're happy to-- for that to go to Logfire.

**[20:31](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1231s)** And then we're gonna instrument Pydantic AI. We don't actually need it now, uh, so I won't instrument prints. But when we get to j- using GEPA instrument prints, just as a nice way of getting the output from GEPA into Logfire as well.

**[20:43](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1243s)** Um, and so if I look the... And the, the... As you may have realized, the help file has... help.md has some useful examples of what we're gonna run. So we're gonna go and run, um, this script

**[20:56](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1256s)** here. So we're gonna uv run, uh, main.py. We're gonna call with the arguments eval. We'll split. So we're, we're splitting it based on just the test k- k- set that we're running, and then the prompt is the, the initial one, so the very simple prompt, um,

**[21:12](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1272s)** kind of one-liner description of what the agent, uh, should do rather than the more complex prompt.

**[21:19](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1279s)** And if we go and run this eval, you won't see that much in the terminal because we, we, uh, uh, switched off terminal, but you will see it running through the cases.

**[21:29](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1289s)** And if we go and look in Logfire, you can see, um, those cases running and their, their costs, et cetera. We can dive into what an individual case looks like.

**[21:38](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1298s)** So if you look here, we're running, um,

**[21:42](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1302s)** uh, the agent, and I guess that's probably quite small, but I will try and zoom in to let you see what's happening here. We have the system input. Again, that's the very...

**[21:51](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1311s)** the, um, simple instructions that we talked about. And then we have the input, which is the, the contents of the Wikipedia page as text. And then we have the final output, and in this particular case, it found no, no relations.

**[22:03](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1323s)** Um, that has now finished. And so as well as this view of the individual cases here, we can go into evals in Logfire, and you will see, um, this case here, and you will...

**[22:19](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1339s)** Sorry, this dataset, and then within the dataset, you will see that most recent case from one minute ago. And if we go in and look at that,

**[22:28](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1348s)** we should get a view of what's going on. So again, this is pretty small on the big screen, I guess, but it'll look much clearer on your screen. We can see, um, where, um, the cases of...

**[22:39](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1359s)** The mo- most, most relevant metric is, um, accuracy, where you'll see there are ones where it's correct and zeros where it's incorrect, and you'll see a f- a few values where it's lower, where the output from the golden dataset is slightly different to the output from, um, the, from the model that we're running here.

**[23:00](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1380s)** So you see here, this [REDACTED:gender] has a father who is a, um, something to do with UKIP, and it's, it's got it correctly his name, but it, there's a slight difference in the description.

**[23:10](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1390s)** Hence, it's like got a point nine score.

**[23:14](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1394s)** And you can see the overall performance of eighty-five percent. So eighty-five percent of the time, it got, it got all of the stuff, uh, right. That's not particularly good, but it's also not particularly interesting in its, um...

**[23:27](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1407s)** until we go and compare it to running with a, with a better prompt. So, um, how many people are up to kind of being able to run that, run that eval?

**[23:36](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1416s)** A few people. Okay. I'll wait a couple of minutes 'cause I think it's probably, uh, slightly more entertaining for us to... We, we... Yeah, we're twenty minutes in. We've got quite a lot of time.

**[23:44](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1424s)** I'm gonna wait a couple of minutes.

**[23:46](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1426s)** Can you show the command again, please?

**[23:48](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1428s)** Yeah. So it's, it's this command. It's, if you look in, um, help.md, we're basically running the, the eval command.

**[23:57](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1437s)** Can you move, please? Yeah. It's, it's taking some time.

**[24:03](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1443s)** Yeah.

**[24:04](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1444s)** How long does it take this eval? About seven minutes.

**[24:07](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1447s)** Running eval?

**[24:08](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1448s)** Yeah.

**[24:09](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1449s)** It took-

**[24:10](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1450s)** I think it's calculating relations nine percent, uh, seven minutes ago.

**[24:15](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1455s)** It w- ran really quickly for me. Um-

**[24:17](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1457s)** Me too. Yeah, it took thirty seconds.

**[24:20](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1460s)** I think it should take about thirty seconds, so I don't know whether

**[24:24](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1464s)** you're on a different internet or- Changed, uh, changed the model. Um-

**[24:33](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1473s)** Do you think

**[24:34](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1474s)** Ah, yeah, that will be much slower than I think we're using... Well, A, Anthropic was down this morning when I was trying to use it a lot, so it's being really, really slow.

**[24:43](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1483s)** And-

**[24:44](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1484s)** Yeah

**[24:45](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1485s)** ... GPT 4.1 is flying because not many people are using it, and it's doing a reasonable job. That's why I'm using one of those models. It's partly to, like, show the eval performance, but also bluntly to get the answers more quickly.

**[24:55](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1495s)** Yeah.

**[25:16](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1516s)** While people are, are getting there, I'm just gonna run the s- the, the next one, which is compare. If you go and look at what this is doing, it's basically just running the eval twice with the, with the, like, bad prompt and the good prompt.

**[25:26](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1526s)** And then we'll be able to, uh, compare those outputs in, in Logfire and kind of see where the differences are coming from. Um, and then we can go on to the full GEPA optimization step.

**[25:38](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1538s)** I'll just run the compare, which should be... take a little bit more time, but still, still hopefully relatively quick here with these models.

**[25:47](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1547s)** You see, we're just running the sixty-five, uh, test cases here rather than the full six hundred and fifty MPs as we'll use when we get to the full, um, optimization.

**[26:03](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1563s)** If you, if you accidentally run the same prompt twice, you'll just create a new

**[26:08](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1568s)** You'll create a new... Obviously, you'll have more spans in Logfire, and you'll get another, um, run in the Logfire Evals view. You can archive them when you've, when you've got confused by how many different ones you've got.

**[26:19](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1579s)** So if you come over here to Evals, come into that most recent case, you'll see I've now got a bunch. Uh, I could go and archive,

**[26:27](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1587s)** uh, so yeah, archive the older ones. Well, the other way around, just to keep things, uh, clear.

**[26:35](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1595s)** But if I take the, those... So I've now got two new, new runs here, uh, two new experiments, and I'm gonna select them and, um,

**[26:46](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1606s)** compare. And now we have a bunch of different, uh, metrics, um, uh, in particular. And you will see that, like, ultimately accuracy being kind of the most important one here, slightly higher, ninety-two percent versus eighty-seven percent for the, like, expert prompt versus the initial prompt.

**[27:06](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1626s)** And we have the, like, possibly slightly useless graph of different metrics and how they've performed. Um, with, with fewer, um, metrics or assertions, this can be more useful. Um, and again, what- what's probably most interesting, though, is to look into individual cases where the performance differs.

**[27:24](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1644s)** So you see here, um, with this MP,

**[27:29](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1649s)** uh, Jo White, that the initial prompt, um, found one match, um,

**[27:37](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1657s)** relation spouse, which obviously it should not have found because we're not looking for spouses, whereas the expert prompt correctly ignored that one. Um, and then if you look in this case, Laura Kyle, um, you will see that the, the expected output is no matches at all.

**[27:54](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1674s)** Both, um, of the, these most recent runs, they found a match, um, because they had some four-times great-grandfather who was the governor of Hudson Bay, which is not a politician, but is a, like, public figure.

**[28:08](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1688s)** So you can kind of start to see where, where the differences are coming from and the kinds of things you might want to do in the prompt to, to improve the performance.

**[28:16](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1696s)** That's ultimately the kind of data that GEPA is gonna use to, like, um, inform it, uh, generating a next, the next, like, Pareto frontier prompt for it to go and try.

**[28:36](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1716s)** I didn't manage to see the graphs

**[28:39](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1719s)** You, you will see the graphs only if you're comparing two cases. So if you open a single case, it doesn't show the graphs.

**[28:46](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1726s)** Two cases.

**[28:48](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1728s)** So I've run compare. Once I had run eval, I then ran compare with this c- uh, command here.

**[28:53](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1733s)** Yeah.

**[28:55](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1735s)** And then, um, here I've taken two cases.

**[29:00](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1740s)** Oh, that you selected there. Sorry. Okay. Perfect.

**[29:03](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1743s)** And then you hit compare, and then you see, uh, see the graphs, um, comparing the performance.

**[29:09](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1749s)** Oh, cool. It wasn't quite clear what you compared it to. Is that the expert one?

**[29:23](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1763s)** So there were... If you look in the, um, task.py, there are two prompts, uh, as a kind of starting point. So one is a very simple one-liner, and then the second is a bit more detailed description of the kinds of things you should be looking for.

**[29:38](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1778s)** Still not kind of optimized, but, like, what you might get if you, as a human, wrote out a decent prompt to ask the model, like, "Write me a better prompt."

**[29:45](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1785s)** So you can see we've, like, improved the performance from eighty-seven to, like, ninety-two percent with this model through doing that approximately. And we should, with GEPA, be able to get better.

**[29:55](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1795s)** We-- I think I got ninety-six percent when I was running it earlier. Um, by no means perfect, but this is, you know. But you... I, you know. There were examples of using GEPA to, like...

**[30:05](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1805s)** I suppose what, what people generally do is they either hold one variable constant, like we need the following quality, and now we wanna reduce time or reduce cost, or we need to, like, drive up the quality.

**[30:14](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1814s)** So there was an example from Shopify using GEPA. They were using-- They were basically looking at, um, Shopify sites and looking for things like whether they were fraudulent or wh- which tax category they fell into.

**[30:27](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1827s)** And they switched from basically just giving the entire website to GPT 5 and saying, "What is this?" To using an agent and using a Qwen model and GEPA to optimize the prompt.

**[30:39](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1839s)** And they got the price down from five million dollars a year to sixty, sixty, seventy-three thousand dollars a year. Um, and improve performance over time. So that's obviously also...

**[30:50](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1850s)** That's not just optimizing the prompt. That's like some mixture of optimizing the prompt and moving to agentic and yada yada.

**[30:58](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1858s)** But in this case, we're just trying to kind of improve performance whilst using the same relatively fast model for the sake of, for the sake of, uh, the demo.

**[31:08](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1868s)** Um, so now we've done the comparison, I guess it's time to look into... Well, anyone want me to wait a bit longer, or should I keep going?

**[31:16](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1876s)** I'll take the no one asking me to wait as a signal to keep going. So we now get to the kind of GEPA, GEPA phase of this. So I'm gonna re-enable that while I remember.

**[31:27](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1887s)** And then ultimately, if you look here where we are gonna run the, uh, optimize, um, case, you'll see we have this runOptimization function. runOptimization here.

**[31:40](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1900s)** It's gonna load in the, the, the, the training and the validation datasets, um, error if it's not there. We're then gonna go and create this GEPA adapter. So the GEPA adapter is, is effectively like...

**[31:54](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1914s)** GEPA is not... I- it's an amazing... It's a kind of, I guess, the state of the art now in agent optimization. Lakshya, who created it, is a first-year PhD student at Berkeley.

**[32:04](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1924s)** He is not perhaps the most experienced kind of engineering Python developer, and so GEPA doesn't do async that nicely. It's not as type safe as I would like it to be.

**[32:13](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1933s)** I'm, like, itching to go and either fix it for him or fork it bluntly, but I have so far, uh, not done so. But, um,

**[32:22](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1942s)** yeah. So, so GEPA has this concept of adapters, which are basically how you define the agent that is going to propose the next case. And so we have a, we have this function here to create the adapter, um, which in turn generates one of th- this adapter here, which, which we've defined, which subclasses, um, their adapter type.

**[32:46](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1966s)** It's a data, data class, so it takes a bunch of arguments. But ultimately, the bit that matters is build_proposer_agent, um, which is obviously their, their method name. And what we're gonna, what we're gonna do here is return a Pydantic AI agent, uh, in turn.

**[33:02](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1982s)** So we're using a, we're using a Pydantic AI agent to propose new cases to optimize a Pydantic AI agent. Um, and we're gonna, uh, use again GPT 4.1 for the sake of speed in this case.

**[33:16](https://www.youtube.com/watch?v=A48uhxfxbsM&t=1996s)** There is a slightly annoying characteristic where GEPA is sync, not async. And so if you try and run, each time it runs the proposer agent, it runs it in a new, um,

**[33:29](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2009s)** async context. And so we have to go and make sure we create a new HTTP connection, HTTPX connection. Otherwise, we get a bunch of errors, hence this, like, slightly weird formulation here.

**[33:38](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2018s)** We have, again, a prompt. Obviously, you can get a bit, uh, going round in circles on optimizing the prompt of optimizing the prompt, but we're basically saying, uh, "You're an expert prompt engineer.

**[33:48](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2028s)** Improve the, um, system prompt of this agent," yada, yada, yada. "Here are the things to consider." Um, and then we're gonna, um, call the ultimate evaluate function, which is going to, um, generate this bunch of cases, generate a Pydantic AI eval, run that eval, and that is what we're gonna use to basically test the performance of our

**[34:10](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2050s)** new proposed prompt. This will probably make some more sense when I actually go and run it. Um, yeah. And then we,

**[34:20](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2060s)** uh, a-apply scores for the, for the failures, and then we, um, return this EvaluationBatch, which kind of is a summary of how it's performed, which is what GEPA will then use as to whether or not this is a new Pareto frontier or whether to, to propose a new, a new prompt.

**[34:35](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2075s)** Um, uh, and so I think the simplest thing to do is just go and run this. It will take a little bit longer, um, and it will cost a little bit more, but that's fine.

**[34:45](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2085s)** I'm gonna run it. If you run it at fifty, it basically dies before it gets anywhere. But if I, um,

**[34:53](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2093s)** run this with four hundred calls, um, you will see, um, GEPA starts to... has a s- has a similar kind of progress bar. And I've-- as I said, I've switched off, um, Logfire printing so that you don't see what's going on in the background here because it basically just becomes impossible to view.

**[35:15](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2115s)** But if you look inside Logfire, you will see already this optimization is going on. So you can see that we, um, evaluate, um, the, the agent, and then we call the proposer agent here.

**[35:28](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2128s)** So the proposer agent, if you look at this step here, this is what we just had, the system prompt I set for the proposer agent.

**[35:35](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2135s)** Um, and then the input, which is basically GEPA's description of the context for the proposer agent to enable it to come up with a new prompt. And then from there, the proposer agent is gonna propose a new system prompt.

**[35:51](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2151s)** Um, and we're gonna then evaluate that, see how it performs, and iterate towards, towards finding a better solution. So that's what's going on here. You see why I did the instrument print, um, is so that, um, we can get the, the print output from GEPA, um, nicely viewable inside Logfire.

**[36:13](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2173s)** There may be a neater way of doing this, but this worked for me this morning. Um, and it's gonna work through. You can see it's a little bit more expensive.

**[36:21](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2181s)** We've already spent two dollars. Um, uh, so I guess if everyone runs it, we will spend a few hundred dollars. Uh, OpenAI will no doubt appreciate it. Um, uh, and that's gonna work through.

**[36:34](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2194s)** But you see we're already, like, um, fifty percent of the way through the optimization, and it is proposing these new prompts and then, um, uh,

**[36:44](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2204s)** evaluating them and, and using the, the feedback from the evaluation to decide where to go next. And I would encourage you, if you have some time- To go and have a read through how the, these traces because they're quite interesting, they're quite illuminating in terms of how the, how the optimization is working.

**[37:01](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2221s)** I think one of the things to note is people love to say that anything to do with AI is incredibly sophisticated and, and complicated and advanced. This optimization technique, whilst the state-of-the-art, is not actually comp-- that groundbreaking.

**[37:13](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2233s)** Relative to the complexity of the model itself, it's a, like, relatively crude sense of, like, ask an agent to generate a new prompt. If it does better, take bits of that, put it into a new prompt, keep doing that until you either run out of time or get to some prescribed score.

**[37:29](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2249s)** Yeah.

**[37:30](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2250s)** A couple of questions. How big the batches are, and do you have a agent skill for doing that?

**[37:37](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2257s)** Uh-

**[37:38](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2258s)** Thanks

**[37:38](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2258s)** ... how big the batches are. So we have-

**[37:41](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2261s)** Does, does the agent process, um, the prompt that is in user prompt of the agent, how, how many evals does it run? How many prompts?

**[37:53](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2273s)** So I think you can see it here where it's running the evals. So it's running... I think it is running all of the cases in the test dataset.

**[38:00](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2280s)** All of them.

**[38:01](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2281s)** Um, but I th- I think I've seen it run fewer. So I think GEPA is clever enough to, like, alter the number of cases based on how they performed, but I honestly not, not, not that sure.

**[38:11](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2291s)** Not one different.

**[38:12](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2292s)** Yeah. It-- So i-in terms of skill, what was the, what was the question?

**[38:16](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2296s)** Just, I was thinking how to reproduce that to optimize some prompts in my agent workflows. I was thinking whether you had a synthesized premade skill that it, you know, just-

**[38:28](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2308s)** I mean, I, I think we w- we will make this much easier with open source. We will also make it something where you just plug in Logfire and it just happens in the background.

**[38:37](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2317s)** Um, but we also wanna make it super easy to do it locally or open source as well as, like, we don't just wanna say, "Oh, you must plug it into Logfire to get optimization."

**[38:47](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2327s)** Thank you.

**[38:49](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2329s)** Yeah.

**[38:50](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2330s)** Um, now you just set the max calls, right? Which is, I think, max calls of AI or-

**[38:54](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2334s)** Yeah.

**[38:55](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2335s)** Uh, is there a smarter way to do this? Like, if you don't improve for ten iterations, just stop or-

**[39:00](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2340s)** I'm sure there is. I, I haven't lo-looked into it. Like I say, I did this in a bit of a hurry. I, I, totally, and all, like, presumably, for the most part, you're saying reach this threshold or, as you say, like, run out of optimization or whatever it might be.

**[39:13](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2353s)** I, I don't quite understand how you see the, the prompt optimization.

**[39:19](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2359s)** So if you look here in the proposer agent run, uh, you will see

**[39:26](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2366s)** effectively what, um, what input-- This is the, this is the input to the agent that is, that is, um,

**[39:35](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2375s)** uh, proposing a new prompt, and it is being told, based on this information, propose a new prompt. And then if you, if you look, the, the, the principle of the, like, Pareto frontier is this con-contains components of previous prompts that have done well.

**[39:49](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2389s)** Uh, and effect-- You know, it's a bit like the-

**[39:51](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2391s)** It's not like a diff. It's a whole new-

**[39:54](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2394s)** Yes. It is prope- proposing a whole new, new div.

**[39:59](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2399s)** Thank you.

**[40:01](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2401s)** So, so I think if you have multiple... So, so I think GEPA operates on the idea of a kind of object or dict of, of known keys. And so here we only have basically one-- a dict with one key value pair, eg, like system prompt value.

**[40:15](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2415s)** If you have multiple different keys, then you can optimize by basically combining the best values from multiple different keys. So you could have, like, you could imagine e- you could have, imagine model and system prompt or model and some set of tools or even, like, different lines from a system prompt that you're basically, uh, allowing it to...

**[40:37](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2437s)** The, the proposal would just be choosing different values from your set of different lines. That's the kind of standard way of doing this in, in DSPy, is like basically take all of my different examples and choose which ones to include in the prompt.

**[40:50](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2450s)** What is DSPy?

**[40:52](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2452s)** So DSPy is another agent framework, uh, somewhat similar to Pydantic AI. Um, it comes from a very, um, machine learning background. I find it hideous to use because it's not type safe, but the caliber of people using it is generally very high.

**[41:07](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2467s)** Um, and it, it has, it has had this concept of optimization for a long time. For a long time, it was basically the only agent framework that had this idea.

**[41:14](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2474s)** Now GEPA has come along and is, like, available within DSPy, but is not only available within DSPy.

**[41:22](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2482s)** Yeah. Uh, what's your personal take on GEPA and this type of algorithm? Like, uh, from your personal experience, have, have they worked well in practice? Have you whole, like, used more home builds, uh, optimizers?

**[41:37](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2497s)** Yeah, curious on, on this informal take.

**[41:40](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2500s)** So I think that in the case where you're trying to basically get a dumber model or a faster model or a cheaper model to be able to do some task, they make a lot of sense.

**[41:51](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2511s)** If you go and take the state-of-the-art models are like Opus Four point six and you ask it most questions, it will just... If it has all the information it needs, it will just go and get it right for the most part, and so the optimization is slightly less relevant.

**[42:04](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2524s)** I think one of the subtleties here is that the statistic is that ninety-eight percent of data is private. I don't know if that number is, is correct or not, but, like, let's say even if it's off by miles and it's fifty-fifty data.

**[42:15](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2535s)** When you have a private set of data where the models have not been trained on it, you have some massive internal spec for how you're supposed to operate as a bank, let's say.

**[42:24](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2544s)** Adding the right bits of context into the system prompt or into the instructions is incredibly valuable, and the optimization really matters. The problem we have when we're trying to give demos like this is by definition, there isn't private data that we can use.

**[42:37](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2557s)** Because if someone lets us use their private data, they're not like, "Oh, yeah, and can we go and talk about it at AI Engineering?" So I've got this, like, slightly weird example of MPs, but actually you'll see in cases, stuff I'm gonna show you in the middle in a, in a minute, the model actually just goes and,

**[42:51](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2571s)** like, figures out who the MP for some, some borough is, even if it hasn't looked at the data, because actually this is all public data that it knows. So I think that one of the subtleties is that optimization matters way more where you have large amounts of private data.

**[43:04](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2584s)** And honestly, we're still trying to figure this out as a company. One option for us is to use stuff that is public but new enough that it's not in the training data.

**[43:11](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2591s)** So one option would be like news, but then that could get slightly politically dicey if we were using current news as our, like, source of stuff to optimize on.

**[43:21](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2601s)** So another option is to use, like, what's going on in sports because whether you find it interesting or not, at least it's not controversial, and we would, you know, ask it which footballer has done well in the Premier League season over the last five matches, and that might be public data, but equivalent to private in the sense

**[43:37](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2617s)** that it does not exist within the model, but it's not a really good example. It's something we're trying to figure out.

**[43:43](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2623s)** Uh, yes. I have a question regarding, uh, GEPA. Does it,

**[43:48](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2628s)** um...

**[43:51](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2631s)** I think it's not working, your mic. But c- if you just speak up, I think we can keep going.

**[43:55](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2635s)** Yeah. I, I'm just trying to understand if there is a, um, a way where it prioritizes kind of optimizing and adjusting the system prompt rather than kind of append into it because I feel like that's a recurrent issue.

**[44:07](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2647s)** Yeah.

**[44:07](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2647s)** You find new edge cases, and you're, like, appending and adding more information.

**[44:11](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2651s)** Yep.

**[44:11](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2651s)** So does it strike that balance of, okay, this we append and this we adjust?

**[44:15](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2655s)** So I was using GPT 5 Mini this morning, and one of the problem... A, it was slower in general, but also it was just producing this enormous system prompt, which then meant that the agent was slower.

**[44:25](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2665s)** I don't know if it did better or not. I think it, it did roughly similarly well. Um, so that definitely is a problem. I think the solution to that is the thing I was talking about earlier where ultimately GEPA wants a key value store, key va- a, a dict of keys and, and values, and then instead of

**[44:40](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2680s)** basically saying, the, instead of the proposer agent being like, "Go just generate me a new system prompt," you're basically saying, "Choose a new subset of our list of different inputs available for like..."

**[44:50](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2690s)** You would go and basically split your system prompt up into like 200 sentences and say which is the best 20 sentences to use, and now by definition, if it can only choose 20 sentences, it's not gonna get verbose.

**[45:01](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2701s)** In this case, we're using a Pydantic AI agent to basically summon up a whole new system prompt, which is probably better at finding the edge cases but, but does result in a verbose prompt.

**[45:15](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2715s)** Um, so in fact, on that very point, it has now finished. It has given us this optimal prompt. It has achieved a performance score of 96.7%, so significantly above the 92 we got from our, like, best case before, um, and at the expense of a relatively verbose prompt.

**[45:34](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2734s)** Um, uh, so you can see where it's gone through in relative detail and a- in particular, it's banged on about, like, what relation to use, when to, when to include a relation, what sort of things count as a relation.

**[45:47](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2747s)** Um, uh, yeah. Um, okay. So, so that, that, that is, is GEPA working. Uh, the other bit I was gonna talk about is the managed variables. So I will now switch onto the managed variables, but before we go onto that, any other questions on this bit of, of the, the talk or on GEPA?

**[46:10](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2770s)** Yep.

**[46:11](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2771s)** This is just probably me hard of hearing, but like, you, you got the validation scores compared to like a golden set, right?

**[46:17](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2777s)** Do you want to take that?

**[46:19](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2779s)** The, the validation scores comparing to like a golden set, right?

**[46:22](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2782s)** Yep.

**[46:23](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2783s)** Um, the golden set in this repository. It is, it is here, right?

**[46:29](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2789s)** Yep.

**[46:29](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2789s)** Oh, okay. Okay. So-

**[46:30](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2790s)** Yeah. So if you look in, um, if you look in the, uh, cases directory, you will see golden relations, and there's a ya... there's a JSON file with the, the supposedly golden set.

**[46:42](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2802s)** Now, I'm sure it's not a hundred percent perfect. As I say, we generated it with Opus 4.6 using a similar, similar script. But like, um...

**[46:51](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2811s)** I just had a silly thought. Like, if you didn't have that golden set, then things get quite difficult, doesn't it?

**[46:58](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2818s)** Yeah. Yeah. So evals are much easier if you have some, like, golden reference against what it's supposed to be doing. Uh,

**[47:04](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2824s)** in general, what people end up doing is they have some subset of data that's been, like, human annotated that works. But you can also have cases where, for example, if you have an agent that's writing code, you go run the code and check whether or not the code fails, for example.

**[47:19](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2839s)** Um, or if you can have a, like, feedback... If you can have a, a full loop of like, uh, basically returning that data to the original source and seeing how accurate it is, something like that.

**[47:30](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2850s)** Working out what your, what your judge is, is always, is the hard bit of evals.

**[47:34](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2854s)** But like, just for the, your example where the, where if you're running the code, that would be like a, like, like it either runs or doesn't, right? It's not like a...

**[47:45](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2865s)** How do you do a percentage then? I, I'm a little bit confused there.

**[47:48](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2868s)** Uh, well, you could check, for example, whether or not it was gonna generate invalid code or use libraries that weren't available. That would be a, like, first step of, like, how performance is going.

**[47:58](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2878s)** But yes. I mean, this is the, what this is the hard bit of evals is like what is, what is right? And, and as models get more intelligent, figuring out what right looks like is harder and harder.

**[48:09](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2889s)** If you... I mean, the ultimate case, right, is like you have an agent whose job it is to persuade people to stop smoking. The ultimate eval is wait forty years and see when they died.

**[48:17](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2897s)** But obviously you can't have an eval where you wait forty years to see if they died. So your eval is probably like does it include the, like, the correct words?

**[48:24](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2904s)** Does it not include some bad words that you definitely don't want it to suggest? Um, like, you know, take up a cigar instead, right? So text does not include cigar would be one of your evals perhaps.

**[48:34](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2914s)** And not... Like, that sounds dumb, but that is what an awful lot of evals end up being.

**[48:44](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2924s)** Can I ask a question?

**[48:44](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2924s)** Go ahead.

**[48:44](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2924s)** Can I... Yeah, sorry. Um, two, two, two questions. Uh, one is a very short one. Um, with Pydantic AI, you, you kind of break up the structure a lot of the time in the prompt.

**[48:53](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2933s)** Does this just jam everything together and you just get one prompt at the back at the end?

**[48:58](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2938s)** So you always have one, one set of instructions.

**[49:01](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2941s)** Yeah.

**[49:01](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2941s)** Um, so it is building one set of instructions.

**[49:04](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2944s)** Right. Okay. That's fine. Um, so the, the, the real question was, uh, you know, variance is huge with this. I mean, you showed your results. I ran it.

**[49:13](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2953s)** Yep.

**[49:13](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2953s)** I got different results. Is there a way of like having this, having the variance be part of the actual optimization?

**[49:20](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2960s)** Uh, I wouldn't say that. So, so there's a... When you run evals, I'm just looking for where we call run, you can basically set the number of times you run each case, and the best way of reducing variance is to run them lots and lots of times.

**[49:32](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2972s)** W- I know there's a bunch of hedge funds who are spending about $20,000 a night running their whole set of evals, uh, to see if they can improve over time, and if you have your own GPUs, you're like, "Well, it's sort of free to go and run them, so we should run them more and more times.

**[49:45](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2985s)** We should run everything a hun- hundred times and look in the morning." It's definitely one of the challenges.

**[49:49](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2989s)** And then do you like create a cost function or do you have like you can point it at like, "I want you to optimize like both accuracy and minimize variance."

**[49:59](https://www.youtube.com/watch?v=A48uhxfxbsM&t=2999s)** Like, do you write out your own cost function then within-

**[50:01](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3001s)** Yeah. So, so if you look in the, in the adapter code here, you will see... I mean, have a look through it, but like where am I looking? Um, evaluate is returning this like, um, EvaluationBatch type, which where you can basically include whatever score, uh, scores is, uh, a list of floats, right?

**[50:22](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3022s)** So ultimately, you can return whatever floats you, you know, you want in there.

**[50:27](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3027s)** Okay.

**[50:29](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3029s)** And just, just in case people are, are wondering, trajectories is effectively similar to traces. It is the like sequence of different steps that agents went through to get to a particular point.

**[50:40](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3040s)** Um, so, um, how do you handle systematic errors? Like I ran the optimization and it got a high value of accuracy, 96%, but it got wrong aunts and uncles.

**[50:54](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3054s)** So the final prompt excludes explicitly aunts and uncles, even though they are in the golden relation. So do you suggest running... And like Claude Code spotted this immediately.

**[51:07](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3067s)** Yeah.

**[51:08](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3068s)** So maybe one could have a harness where there is another check at the end.

**[51:12](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3072s)** I, I think what it's doing is it's using a small set of test cases and then a bigger set of evaluation cases and so the, the subset of cases that

**[51:21](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3081s)** the optimizer agent has ex- gets exposed to maybe doesn't include aun- uncle and aunt, and so it just made it simpler to exclude it. So one of the other things you end up needing is like a kind of, uh, at least two x the, the amount of data that covers all of the different space so that you

**[51:37](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3097s)** can have one full set of data that you train on and one set of full data that you evaluate on. This is like classic problems of machine learning of like how do we go about like we need an awful lot of data to build something that's really reliably, you know, but, yeah, really reliable because ultimately, you know,

**[51:55](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3115s)** you're already getting to the point with the agent where you're kind of encouraging it to overfit, and I suspect the uncle and aunt thing is it overfitting.

**[52:01](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3121s)** Okay, thanks.

**[52:04](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3124s)** There's a question behind you.

**[52:06](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3126s)** This is probably a very silly question, but, but surely the, the prompts are... Can I assume that the prompt only works with the particular model that you tr- you would-

**[52:17](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3137s)** That is, that is people's take is that you would need to run this all over again if you changed your model.

**[52:22](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3142s)** That's gonna happen all the time, isn't it?

**[52:24](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3144s)** Yep, and that's one of the reasons that evals are hard, and that's one of the reasons that most people don't run evals or-- and don't run optimization. They write out a decent prompt.

**[52:32](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3152s)** They ask their coding agent of choice, "Does this prompt look good?" If it says yes, they kind of eyeball it, and then they put it into prod, and they worry about other things because probably the model that comes out in a month's time is gonna go and supersede whatever optimization you did in some cases.

**[52:47](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3167s)** Now, if you are a private equity firm who have, uh, two hundred million invoices from across your portfolio that you wanna go and analyze, it's worth going and optimizing for a particular version of Qwen 3.5 Light Mini to go and do that job instead of just throwing GPT 5 at it because the difference is like ten million

**[53:06](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3186s)** dollars and it costs you... You have your one analyst who earns half a million dollars, and you put them on it for three weeks, and you've solved it. So it like depends on the question that you're, that you're trying to solve.

**[53:15](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3195s)** But the ultimate example of this is the coding agents where they're like the trajectories are extremely sparse, as in there's an extremely wide range of things that they're doing, and for the most part, we are told that those companies don't have very many evals or don't have any evals at all.

**[53:31](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3211s)** If you go and ask Boris Cherny how does he work on, uh, Claude Code, he says, "Mostly vibes. Mostly we just like see what works and tweak it a bit."

**[53:41](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3221s)** So this is not a like-

**[53:42](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3222s)** Mm.

**[53:42](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3222s)** I'm not claiming this is a panacea in all cases, but there are definitely situations where being able to optimize your prompt or your agent choice is valuable. The other thing that we, we don't have a demo of here, but there's an awful lot more than just the prompt you can go and optimize.

**[53:56](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3236s)** So there's the model. There's things like the compaction strategy. There is how you register tools. There is things like including code mode in this, and the next step of what we want to allow is basically for you to go and optimize across the full range of things you can do within your agent to find the optimal choice,

**[54:10](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3250s)** where perhaps the particular model choice doesn't, doesn't matter so much.

**[54:16](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3256s)** A- a- and it just makes me think that w- we eval- you evaluate the prompt tip, but could we just switcheroo a bit and start evaluating different models or-

**[54:26](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3266s)** Yeah

**[54:26](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3266s)** ... that would be silly?

**[54:27](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3267s)** Yeah, so that would, that, that would be something you could totally go and do is try different models. I mean, given that there are... maybe you have ten models you wanna try, you probably just run all those ten models and see which one performs best and, and pick that one or which one optimizes for your particular subset

**[54:40](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3280s)** of like performance, price, time, et cetera. I think there's... There was another question behind you.

**[54:45](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3285s)** Yeah. Uh, thanks. I already got the mic. Um, so what you've shown is a task which was relatively narrow in what should be achieved, and I'm wondering, uh, how you would approach it if the task is more open-ended.

**[54:58](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3298s)** Uh, I think that my suspicion is that

**[55:02](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3302s)** that is a case where this optimization technique is harder to do because ba- ba-- like I say, the coding agent cha- case, you could imagine you end up with- Five thousand distinct tests for a coding agent, and you go and optimize as much as possible in those five thousand cases, and it turns out that they are like

**[55:21](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3321s)** drop in the ocean of different things people do, and now your agent is over-optimized for your thousand cases or five thousand cases. I think the bigger the, the breadth of the task your agent is performing, the harder it is to do this and the more you end up just having a, like,

**[55:36](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3336s)** clever agent.

**[55:38](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3338s)** Thanks.

**[55:40](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3340s)** Uh, the other thing to say is that my point earlier about where you have large amounts of private data, and so you have to put masses of context into the system prompt for like, u-understanding our specific domain, then choosing the right examples from that to put in, which basically cover the full data set is more and more

**[55:58](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3358s)** re-relevant. Did you have another question?

**[56:05](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3365s)** Thank you. So if I understand correctly, um, if you're a company and y-you would use this GEPA tech optimization technique, and if you had more money and maybe more expertise, you could decide to fine-tune a model, so they are kind of competing-

**[56:24](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3384s)** Yeah

**[56:24](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3384s)** ... uh, strategies, correct?

**[56:27](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3387s)** Yeah. And in answer to your pre-- the, the previous question about, oh, but isn't it, isn't it made obsolete by the next model? The main reason that the big model labs say don't bother fine-tuning is that there you really are spending tens of thousands of dollars to go and fine-tune a model, and actually, for the most part,

**[56:42](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3402s)** improve the harness, wait for the next model, like show a nicer loading icon to your users is probably better than fine-tuning. But that misses the cases, in particular in places like finance, where they have enormous numbers of runs, where they really do care about that optimization, and fine-tuning applies.

**[56:58](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3418s)** Thanks.

**[57:01](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3421s)** So I'm gonna go on to talk about, um, managed variables. Uh, as I say-- said earlier, this is a, this is a somewhat, um, uh, it's not gonna be a particularly sophisticated answer I've got here, but I, I'm gonna kind of show the example just, just to, to explain how it works.

**[57:17](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3437s)** So we have here a very simple FastAPI web server. Um, you will see that it has ultimately two endpoints. One returns some HTML, um, and the other one is a form submission, um, endpoint.

**[57:32](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3452s)** And if I go and run this, um, um...

**[57:39](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3459s)** Where have I had it running before? Here we are. It was in fact running. So if I-- If you wanna run it, you'll probably wanna use this command here to run it.

**[57:49](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3469s)** I, I'll put that into Slack as well in case anyone wants to run it.

**[57:56](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3476s)** And if you run this web server, you will-- Oh, not-- You'll see Logfire, which is not so interesting yet, but you will also see the server running locally. And this is just a very simple, basically form where you can ask questions about the same bunch of MP data.

**[58:12](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3492s)** Um, and, um, I can go and ask a question like,

**[58:18](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3498s)** we'll see how well this perf-performs. [REDACTED:location], where I live.

**[58:27](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3507s)** It will run for quite a long time because what it, what it's got in the background is basically one tool which lets it grep through, through the mark-- the, the, the HTML pages.

**[58:35](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3515s)** And it has replied relatively quickly on this occasion. And, uh, if I load this here, you will see the HTTP request coming in in Logfire, and then you will see the agent run, and it, um, it ran a rather, the, the, you know, a good, good SQL-- sorry, good regex.

**[58:55](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3535s)** F-got back the, the data and was able to correctly identify Andy Slaughter as the MP for [REDACTED:location], where I live. Um, all very well. But if you look in how this code is defined,

**[59:08](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3548s)** we have here this Logfire variable. And so this allows us to basically go and change the behavior of this agent without redeploying. Um, now, obviously, redeploying in this particular case where I'm running locally is very, very simple, but where I've got some big production CI stack to go and run and deployment takes hours, being able to go

**[59:28](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3568s)** and change variables in production or in staging very quickly is extremely valuable. So the way that, that Logfire variables work is that we have, have a type, here a Pydantic model, um, which takes, uh, has in turn three strings, the instructions, the model, um, and, um, the max tokens, which is an integer.

**[59:47](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3587s)** And then we've given it a default value, um, here, um, some very simple prompt, and then we've given it, we've, we've chosen the model, and we've chosen the temperature.

**[59:56](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3596s)** And what I have run here is I've run uv run web, and then there's a, there's a, basically there's a, like, CLI command for this, which just pushes the variable.

**[1:00:07](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3607s)** Ultimately, we're just calling Logfire push variables in this case. When I run that, I'll get asked, do I wanna overwrite this variable, which I don't. But if you, if you're running it for the first time, you, you won't be asked, and you'll, you'll create a new variable.

**[1:00:20](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3620s)** Now, it's worth saying to do this, we need to make the, the, the experience of using these variables slightly easier in Logfire. At the moment, they're not configured with the logfire, um, projects use command that you did before.

**[1:00:33](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3633s)** So you need to go and set, uh, a separate, um, API key to use variables. That will be solved soon, but if you wanna do it today, the way to do that is to go into Settings, uh, API keys within Logfire.

**[1:00:46](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3646s)** You see I've created, uh, I can create-- I could show you the form. I can create a new API key, and I just need to give it the, the three variables permissions.

**[1:00:55](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3655s)** Well, or, or whichever ones you want. And now you can go and, like, u-- and we're ultimately using that API key to push the variables, uh, from local development, uh, fro-from the code definition through into Logfire and then pulling them to, to update the values.

**[1:01:10](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3670s)** And so because I have pushed that, if I go into, uh, managed variables here, you will see I have two variables set up. Um, this MP search config is the one we were looking at.

**[1:01:22](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3682s)** You see we have those three fields that we've set, um, and we have, um, some history of some updates.

**[1:01:31](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3691s)** But we can... In particular, what we can do in targeting is we can basically define what percentage of calls are using which of our different values. So this is very much like, uh, A/B testing.

**[1:01:42](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3702s)** In fact, under the hood, our managed variables use the OpenFeature, open standard for, for doing this. So in theory, you can connect to, to Logfire with anything that speaks OpenFeature.

**[1:01:54](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3714s)** Um, but yeah, so at the moment we're using the code default. So you saw when I ran this now, uh, I got back this answer, answer of Andy Slaughter.

**[1:02:03](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3723s)** But now let's go and update the value here. Um, I wanna go and edit,

**[1:02:10](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3730s)** and I'm gonna leave those values the same, and I'm gonna say, uh, reply in French to make it very clear what's happened. Save that.

**[1:02:21](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3741s)** And I'm gonna go into targeting, and I'm gonna dial up what u- the use of latest to a hundred percent. So it should now use,

**[1:02:31](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3751s)** uh, that latest value. And now if I, um, come in here and I ask, for example, the same question again, uh, and I stop the server, which was silly.

**[1:02:43](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3763s)** Um, but you can imagine the server is still running, and it's gonna pull the new variable each time that, that, that function is called. And if the demo gods are with me, and everything is hooked up correctly,

**[1:02:58](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3778s)** uh, it has indeed gone and replied in French. So we've managed to... We've updated the server without redeploying. Obviously, I did in fact restart the server, but I could, I could change it to not.

**[1:03:07](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3787s)** So just to prove that that works, let me come back over here, edit this again, and say reply in German.

**[1:03:17](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3797s)** And oh, that's very annoying. Uh. And now if I ask the same question again,

**[1:03:28](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3808s)** that variable defines the system prompt. It should be updated.

**[1:03:37](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3817s)** It's taking its sweet time, but it is indeed replying in German. But the nice thing here is, coming back to your point about, like, is it just a system prompt, we can set up our variables to not just be simple text values but be, for example, a Pydantic model, which allows us to edit multiple different fields.

**[1:03:52](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3832s)** So I can switch here from Gateway Anthropic, uh, Sonnet four point five to OpenAI, uh, GPT

**[1:04:01](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3841s)** four point one. I'll get rid of that 'cause that's gonna confuse me.

**[1:04:10](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3850s)** Uh, save that. Four point one. And the point is that we, we can update multiple different values. So if I instead ask y- ask it, uh...

**[1:04:23](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3863s)** Hopefully, it won't bother going off and running. It said it's now ChatGPT rather than Anthropic. So we can use this to, to change variables and ultimately go and, like, experiment with what new prompts or what new models or temperature or whatever it might be, uh, how they behave in production.

**[1:04:38](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3878s)** Now, of course, the ultimate aim here is to be able to take this whole system, wire it up, and instead of us having to, to basically

**[1:04:47](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3887s)** tweak, uh, man- uh, the managed variables manually, that we basically get, like, self-driving for managed variables. So given some set of evals, it can basically go and perform, uh, optimize towards, like, a hill climb towards some peak without us having to do anything.

**[1:05:01](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3901s)** That's the feature that we're, that we're working on, but I can kind of prototype what that might look like here. So let me just reload this.

**[1:05:10](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3910s)** You will see in managed variables, I actually have two variables here, and the other one is, uh, MP relations instructions, which is instructions for the, the, the task agent we were running before.

**[1:05:20](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3920s)** Um, and you will see we don't have any values in here yet. But what we have in our code, uh, in the web server here, is we have registered...

**[1:05:32](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3932s)** So we registered with this main agent two different tools. One was the MP search, which it was using before to find out who the MP for [REDACTED:location] was. But it's also got this extract political relations, which is basically running the same extraction logic and then,

**[1:05:49](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3949s)** uh, should be... I'm just looking through it. Yeah. Ultimately, it's calling that same extract relations function that we were optimizing earlier. So we can now use this agent. This agent can be asked, "Who are the political relations of a politician?"

**[1:06:02](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3962s)** And with a bit of luck, it will go and use this tool to go and do the calculation. At the moment, it's gonna use the simple dumb prompt, but the point is we can go and alter that prompt based on the optimized value that we got, um, and thereby basically apply our new state-of-the-art prompt without having to

**[1:06:17](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3977s)** redeploy. So if I come over here, first thing I'm gonna do actually is dial that, that previous variable back down to zero 'cause we don't want... We want it to be told correctly what to do.

**[1:06:31](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3991s)** Um, so I'm gonna put that to zero.

**[1:06:34](https://www.youtube.com/watch?v=A48uhxfxbsM&t=3994s)** Um, and just to prove that something here is working, I'm going to say, um, uh, who are the political relations of...

**[1:06:51](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4011s)** What was he called? Stephen Kinnock, who... 'Cause I know he does have some. I'm gonna go run this case,

**[1:06:59](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4019s)** and we can go and look in Logfire in a minute and see what it's done. But hopefully, it has used that tool, uh, as the correct way of identifying who the, who the relations are.

**[1:07:07](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4027s)** So yeah. So it's found them correctly, but more importantly, if we look in, uh, sorry. If we look in Logfire here,

**[1:07:15](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4035s)** um, you'll see that most recent call here. Um, and you can see that the, that the search, uh, agent run Uh, called the extract political relations tool with the input Stephen Kinnock, which is correct.

**[1:07:33](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4053s)** Um, and so it's then, uh, gone and correctly output the value. But if you look inside the tool call, we then ran the other agent, uh, nested. Um, so it ran, and it correctly extracted the right data.

**[1:07:46](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4066s)** And so we're, we're now using our agent, and we can now basically, uh, click the value and improve the prompt now. And so I can come over here, and to be fair, I'm not gonna have a particularly good way of showing you that it's working better because it seems to be working pretty well, unless I can find

**[1:08:00](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4080s)** an example where it, where it wasn't. So let me actually try... I've got a bit of time. Let me try and see if I can find a, an eval case where the dumb prompt was doing badly.

**[1:08:11](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4091s)** Oh, we've got loads of runs now. Um,

**[1:08:18](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4098s)** sorry, let me... Okay, I want this case here, and I want

**[1:08:23](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4103s)** to compare these two. And so if you look,

**[1:08:33](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4113s)** so for example, this person here, uh, Paul Maskey, it was perha- like, getting it wrong. The, the dumb prompt was, um... No, wrong way around.

**[1:08:47](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4127s)** Um, I wanna find a case where it's done badly where I can get it to do better. Okay, let's use Andrew Gwynne, where the correct answer is no, um, political relations, but, but the other, but the two, uh, prompts both returned suggested that they did have relations, and I'm sure that's because if we look, it'll be because,

**[1:09:08](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4148s)** yeah, they're a sports commentator, their, their father, which the, the dumb prompt wrongly in- suggested was a political relation. And so if I go and run

**[1:09:19](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4159s)** this, now with a bit of luck, this is using the dumb or the, the poor prompt, and so it should, um, find those relations. And then conversely, if I update it to the correct prompt, it should find...

**[1:09:31](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4171s)** Yeah, so it's, it's i- identified the sports commentator as a political relation. And now without redeploying, I can come over to managed variables, update the prompt that we're using.

**[1:09:42](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4182s)** I think I may have a mistake here. Let me... You didn't see me just go and tweak the code.

**[1:09:49](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4189s)** Um, it's gonna tweak the pro... tweak the code to use this version of the task where we are using the instructions managed variable. Um,

**[1:10:00](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4200s)** let me restart the server. Um, and now without redeploying, I promise you, uh, I'm gonna go and create a new case here, and instead of the, the simple prompt, I'm gonna put in the best one we got back from, uh,

**[1:10:17](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4217s)** running GEPA. Uh, save that. Uh, um, and without further ado, without redeploying, I promise, we go and run that again, and it'll almost certainly go wrong 'cause that's what things do, but we can hope.

**[1:10:42](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4242s)** And it's gone wrong. It's again identified it, unfortunately. Um, but, uh, hopefully you get the, you get the principle here. Yes, there's a question.

**[1:10:52](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4252s)** This web interface where you, where you search and get a response from the, uh, the model, the... What do, what do you call this?

**[1:11:00](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4260s)** Yeah.

**[1:11:00](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4260s)** This, this thing that you submitted to. Is there a name for it?

**[1:11:02](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4262s)** Uh, well, the form and then the agent who, that I'm submitting it.

**[1:11:04](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4264s)** Yeah. Um, do, uh, do you have any thoughts about, about, like, collecting feedback from, from users themselves? Like, like NPS and, and like what's good or bad?

**[1:11:13](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4273s)** Yeah.

**[1:11:14](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4274s)** Like, what's-

**[1:11:15](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4275s)** And my number one piece of feedback is no one collects them, and so there's a, there's a, there's a... Well, maybe there's Mike, but...

**[1:11:21](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4281s)** You ready? Uh, sure.

**[1:11:25](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4285s)** Um, um, so-

**[1:11:28](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4288s)** Or so, or, or you could be like nefarious like myself and just click n- bad even though-

**[1:11:33](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4293s)** So, so I'm, uh-

**[1:11:34](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4294s)** I wouldn't do that

**[1:11:35](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4295s)** ... my, my experience is that if you're gonna do it, you do only thumbs up, thumbs down. Um, we have an annotation system that I'm, I'm not demoing today where you can basically record annotations against prompts.

**[1:11:44](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4304s)** That is another place to build your golden dataset from or at least a starting point for your golden dataset. Um, the, the best thing you can possibly do is something which is implicit in the user's exper-- the user's interaction.

**[1:11:59](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4319s)** So if you have something more advanced than this simple, um, text prompt, but you have a, you have a chat, the single best way of getting, o- of evaluating the performance of a given question-response pair is to look at what the user did next.

**[1:12:13](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4333s)** 'Cause if the user says, "You idiot, try again," you can get pretty strong evidence that they've, the, the, the, that the agent behaved badly. And if the user was like, "Thanks, that's great," or goes away, you assume it's right.

**[1:12:22](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4342s)** And if they, they probably don't... It's probably not as extreme as, "You idiot, try again," but it's probably like, "No, I mean X." And so I mean, that's, that's how Google works, right?

**[1:12:30](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4350s)** Like, the way they identify how good a website is back in the old days when we used, uh, Google, was to see how long you spent on a site.

**[1:12:37](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4357s)** If you came straight back and searched for, clicked on another link, they assumed the page was bad.

**[1:12:41](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4361s)** And this form here, is it a chat, or is it... If you, if you-

**[1:12:44](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4364s)** This is just... I honestly just asked Claude, "Go build me a, go build me a single-

**[1:12:48](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4368s)** Okay

**[1:12:48](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4368s)** ..." page chat."

**[1:12:48](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4368s)** Like-

**[1:12:49](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4369s)** We have, um, we have, uh, an integration with Vercel AI pro- AI protocol so that you can basically build a full chat interface on a Pydantic AI agent in, in, like, a few lines of code, supposedly, that I would try and demo if I had a few bit more time.

**[1:13:05](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4385s)** But you, this is just me trying to have, like, the simplest example to run.

**[1:13:10](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4390s)** In fact, go on, I'll have one try at doing it now-

**[1:13:12](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4392s)** And, and, and-

**[1:13:12](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4392s)** ... since that one didn't work

**[1:13:13](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4393s)** ... just... And a, a chat would mean j- s- it, it, that it kept its context somewhat, right?

**[1:13:18](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4398s)** Yeah. Yeah, so if I do, if I, um, get rid of this single run, and instead I do, uh... What, what's the agent called?

**[1:13:31](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4411s)** Uh, relations agent dot, uh, to_web. Um, and then I go and run, uh, let me kill that web server to avoid confusion. Um.

**[1:13:50](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4430s)** Why is that not running? Uh, maybe I do need to call .run.

**[1:14:01](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4441s)** Uh, maybe I'm forgetting exactly how to call it, but, like, the, the principle is that with basically one line of code here, if I remember what it is, you can basically turn that into a proper chat interface.

**[1:14:09](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4449s)** Um. Uh, let me just see if the docs will tell me what it is quickly.

**[1:14:17](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4457s)** Um. Uh. So I, I define the app, which gives you a Starlette app, and then I run, uh, uv run uvicorn task,

**[1:14:42](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4482s)** uh, app. And there's a typo. And that should give me a, like, nice interface now to go and ask questions where I can, where I can inter- where I can say, like, um...

**[1:15:03](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4503s)** Uh, maybe I... I don't know if that's gonna work, but we will try it.

**[1:15:11](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4511s)** But the point is now I would, um, uh, you would get back a final result of it, would, it would go and, like, you could use it like an agent, and then you could ask follow-up questions.

**[1:15:19](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4519s)** I mean, this agent is designed to always reply with structured data, so it's not very chatty, but you get the idea. Um, I'm gonna stop there. Um, thank you very much.

**[1:15:28](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4528s)** Happy to answer any questions afterwards. [audience applauding] Sorry, did you have a question?

**[1:15:40](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4540s)** Yeah.

**[1:15:41](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4541s)** Go on.

**[1:15:42](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4542s)** Thank you. Can you hear me? Yeah.

**[1:15:44](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4544s)** Yep.

**[1:15:44](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4544s)** Uh, do you have, um, core use cases internally where you use your stack, but, like, agents that you've built? Because I hear, like, a lot of, uh, "Look how many tokens are we burning," and, "Look my evals."

**[1:15:56](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4556s)** But have you seen some, like you mentioned the private equity firms earlier, like, these are classic old problems classifiers. Do you have use cases that internally you're really impressed by agents or what the team is using internally to ship faster or create more value for either you or your clients?

**[1:16:16](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4576s)** So we have the-- there's a, there's an agent inside Logfire to basically do your free text search, and it converts to SQL, and we optimize that agent a fair bit.

**[1:16:25](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4585s)** Um, we don't care particularly about token count in that case because it's not high enough volume. We do care about generating good SQL. The reason we can't use it is that it very often ends up with, like, private data within the SQL.

**[1:16:36](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4596s)** As in, someone will say, "Find me results for invoice one, two, three, four, five," and we don't wanna go and show people that. It's one of the reasons we can't use that example in, in demos.

**[1:16:44](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4604s)** Um, I think there was another question. Does that answer the question?

**[1:16:47](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4607s)** Yeah.

**[1:16:51](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4611s)** Right. So in Logfire, is it possible to kind of obfuscate or encrypt the input and the output and just evaluate against a golden set? Let's say if you have set up an application to work in a field with sensitive information like medical or...

**[1:17:08](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4628s)** So you can choose not to send the system prompt or anything to the agent and just basically record the... The output could be, for example, the, the performance, like good or bad, and then you have the metrics.

**[1:17:19](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4639s)** You can choose not to send the, the raw data. It's obviously less valuable. My somewhat biased answer would be you can obviously enterprise self-host Logfire, and then you can have it inside your VPC.

**[1:17:29](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4649s)** Um, that's probably what people do. But yes, you can do it without, without recording the, like, actual input and output.

**[1:17:36](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4656s)** Great.

**[1:17:36](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4656s)** What, what people do in those cases, so for example, the big, like, Legora and Harvey, they're like legal tech companies where they are very strictly not allowed to exfiltrate the, the data because it is their clients', clients' very private data, is they record categorical performance.

**[1:17:53](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4673s)** So like good, bad, whatever. Like, you could have like fifty grades of how it performed, but, like, and you can exfiltrate, exfiltrate that data without actually exfiltrating, like, any, um, generated content where you might include private data.

**[1:18:08](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4688s)** Great.

**[1:18:09](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4689s)** Any other questions? Yeah, there's one here.

**[1:18:21](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4701s)** Thank you. This is, uh, a tiny bit of an internal question. I noticed that, uh, you're using data classes throughout.

**[1:18:27](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4707s)** Yep.

**[1:18:28](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4708s)** Uh, is that for speed reasons or any other reasons?

**[1:18:31](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4711s)** I think they're just the canonical thing in, in Python, and so they're like... If you're not trying to perform validation, I think that they're generally the kind of, yeah, the canonical choice over Pydantic models.

**[1:18:41](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4721s)** Uh, and it doesn't make any difference. The performance of any of, any of these cases, the Pydantic validation or the data class construction time will be shrinking, you know, point zero, zero, zero one percent of the performance.

**[1:18:52](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4732s)** Thank you.

**[1:18:58](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4738s)** Thanks for the presentation. I had a quick question. So with the, um, prompt optimization, obviously that's like a type of context engineering, right?

**[1:19:06](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4746s)** Yeah.

**[1:19:07](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4747s)** So I was wondering, have you done evals where you've combined that with, um, essentially summary? 'Cause obviously when you, you-- there's con-context degradation even though the context windows are so big.

**[1:19:16](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4756s)** Obviously after like five or so it'll still be less than, or after twenty, you know, calls it'll be less than very quickly. So combining prompt optimization with just spinning up new, um, uh, LLM calls and, uh, n-new context, uh, restarts as opposed to, say-

**[1:19:32](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4772s)** Yeah, the-

**[1:19:32](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4772s)** ... uh, compaction, which still reduces as well.

**[1:19:34](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4774s)** The compaction strategy is definitely one of the things you wanna go and optimize in a more complex case.

**[1:19:38](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4778s)** Yep.

**[1:19:39](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4779s)** I think here we optimize for something that everyone can grok in a, in a, in a session rather than the most complex use cases. But yes, definitely that's, that's relevant.

**[1:19:47](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4787s)** So for example, the, the Shopify example of like, uh, how they were analyzing these sites. GPT 5 you could just give it the entire content of the website and be like, "Hey, go figure out whether this is fraudulent."

**[1:20:00](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4800s)** Using a Qwen model, you couldn't do that. You needed to do something more agentic where it, like, performed a bunch of, like, queries to look for certain terms. And so that is a, like, variation on context engineering to basically allow a smaller model to perform the same task and be more deterministic.

**[1:20:16](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4816s)** Great. Thank you.

**[1:20:19](https://www.youtube.com/watch?v=A48uhxfxbsM&t=4819s)** I have to stop. Apparently, I have to stop. Thank you everyone. [audience applauding] [upbeat music]
