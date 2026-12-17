---
title: "Five hard earned lessons about Evals — Ankur Goyal, Braintrust"
video_id: "a4BV0gGmXgA"
url: "https://www.youtube.com/watch?v=a4BV0gGmXgA"
upload_date: "2025-08-23"
date_precision: "exact"
duration: "19:46"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3538
---

# Five hard earned lessons about Evals — Ankur Goyal, Braintrust

[Watch on YouTube](https://www.youtube.com/watch?v=a4BV0gGmXgA) · uploaded 2025-08-23 · 19:46 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/a4BV0gGmXgA-five-hard-earned-lessons-about-evals))

## Transcript

**[00:00](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=0s)** [on-hold music] Uh, let's talk about some of the interesting things we've learned, uh, over time.

**[00:19](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=19s)** Um, so the first thing is, I think it's super important for you to, uh, understand and define, um, whether evals are actually providing value, uh, for your organization or not.

**[00:30](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=30s)** Um, and I tried to come up with three signs that you should look for, um, that, that are good. Uh, so the first is, um, if a new model comes out, uh, you should be prepared, um, uh, via your evals to be able to launch an update to your product within 24 hours that incorporates the new model.

**[00:49](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=49s)** Uh, Sarah from Notion, um, she talked yesterday, she talked about this, um, specifically, but, um, for the past several model releases, every time something comes out, Notion's able to incorporate, um, the new model within 24 hours, and I think that's a really good sign of success.

**[01:04](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=64s)** If you can't do that, um, then it means that, uh, you have some work to do on your evals.

**[01:10](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=70s)** Um, another sign of success is if a user complains about something, do you have a very clear and straightforward path to take their complaint and add it into your evals?

**[01:21](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=81s)** Um, if you do, then you have a shot at actually, um, incorporating user feedback, pulling it into your evals, and ultimately doing it better. If you don't, then you're gonna lose a lot of valuable information into the ether.

**[01:32](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=92s)** Uh, so again, I think this is a really important kind of threshold or milestone to hit.

**[01:38](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=98s)** Um, and the last one, which I'm actually gonna talk about a little bit more throughout the presentation, is, um, you should really start using evals to play offense and understand which use cases you can solve, um, and how well you can solve them before you actually ship things.

**[01:53](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=113s)** Not like unit tests, which allow you to just test for regressions. Um, and so if you, if you really adopt evals, then I think, uh, before you launch a new product, you have a really good idea of how well the product might work, uh, given what your evals say.

**[02:10](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=130s)** Um, the second lesson is that great evals, uh, they have to be engineered. You... They don't just come for free with, uh, synthetic datasets and random LLM-as-a-judge scorers that you read about online.

**[02:24](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=144s)** Um, and I think there's maybe two ways of thinking about this. Um, there's no dataset that is perfectly aligned with reality. Uh, I think in the cases that there are, there's like basically nothing to do, and the use cases already work, which there are a few that, that are kind of like that, like solving competition math problems,

**[02:41](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=161s)** for example. But for most real-world use cases, any dataset that you can come up with ahead of time is not going to represent what users are actually experiencing, and I think, um, the best datasets are those that you can continuously reconcile, um, as you actually experience what happens in reality, and doing that well requires quite a bit

**[03:00](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=180s)** of engineering. Um, of course, Braintrust can help you with that, but I think the, the point is, you have to think about, uh, a dataset as an engineering problem, not just something that's given to you.

**[03:11](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=191s)** And the same is true with scorers. I think, um, a lot of people we talk to ask, "Hey, what scorers does Braintrust come with, and, and how can we use those, uh, so that we don't need to think about scoring?"

**[03:22](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=202s)** And we actually have a really, uh, powerful, um, open source library called AutoEvals, but it's very open source and, uh, uh, flexible for a reason, which is that, um, every company that we work with that's sufficiently advanced is writing their own scoring functions, um, and modifying them, uh, constantly.

**[03:38](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=218s)** And I think, uh, one way to think about scorers is they're like a spec or like a PRD for your AI application. And if you think about them that way, um, one, it, it actually justifies making an investment in scoring beyond just using something off the shelf, and two, hopefully it's fairly obvious that if you just use,

**[03:56](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=236s)** you know, an open source or generic scorer, that's a spec for someone else's project, not yours.

**[04:05](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=245s)** Um, there's been a, a real shift towards context in prompts that's not just the system prompt that you write, and I actually think that, um, just traditional prompt engineering, pe-people say this in different ways, but I think traditional prompt engineering is evolving quite a bit, and it's very important to think about context, not just a prompt.

**[04:23](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=263s)** Um, so th-this, um, is an example of what kind of a modern prompt looks like for an agent. Usually, you have a system prompt and then a for loop which, you know, uh, runs LLM calls, uh, issues tool calls, incorporates the tool calls into the prompt, and then iterates and iterates.

**[04:41](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=281s)** Um, and I, I actually took a few, uh, um, uh, uh, trajectories from agents that, that we see in the wild and summarized these numbers. And as you can see, a vast majority of the tokens in the average prompt, um, are not from the system prompt.

**[04:56](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=296s)** And so yes, it's very important to write a good system prompt and continue to improve it, but if you're not very precise about, uh, how you define tools and how you define their outputs, uh, then you're leaving a lot on the table.

**[05:08](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=308s)** And I think one of the most important things we've learned, uh, together with some customers is that, um,

**[05:15](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=315s)** uh, you can't just take tools as a reflection of your APIs or your product as it exists today. You have to think about tools in terms of what the LLM wants to see, um, and how you can use, you know, exactly what you, uh, present to the LLM to make it work really well.

**[05:32](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=332s)** And I, I think that in most projects, um, it's actually very disruptive when you write good tools. Um, it's not something that's just like an API layer on top of the stuff that you already have.

**[05:43](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=343s)** And the same is true with their outputs. Um, there's one example that we, uh, worked on recently for an internal project where, um, shifting the output of a tool from JSON to YAML actually made a significant difference.

**[05:57](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=357s)** And I know that's a little bit of a, a meme in the AI universe, but it's just so much more token efficient and easy for an LLM to look at, um, a, uh, YAML-shaped data while doing analysis than extremely verbose JSON.

**[06:11](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=371s)** Um, now if you're writing code and you're plugging something into, uh, you know, a charting library, it makes no difference because to JavaScript, YAML and JSON are both structured data.

**[06:22](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=382s)** Um, but to an LLM, they're very different. And so I think you have to be very, very thoughtful about, um, you know, how you actually construct the definition of a tool and how you construct its output for the LLM to maximally benefit from it.

**[06:38](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=398s)** So I think one of the most important things we've learned, um, uh, and actually I th- I would credit some of the folks at Replit, uh, for really, uh, pioneering this pattern.

**[06:47](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=407s)** Um, but, you know, every time a new model comes out, uh, everything might change. Um, and I think you need to engineer your product, engineer your team, um, engineer your, you know, mindset so that when a new model comes out, if it changes everything for you, you can jump on that opportunity and, and ship something that maybe

**[07:06](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=426s)** wasn't possible before. Um, and I'm gonna show you some numbers, uh, for a product, uh, feature that we're actually launching, and I'm gonna show you a little bit of it today.

**[07:16](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=436s)** Um, but, uh, we, we've had an eval for a while that tells us how well this feature might work, and we run it every few months. And you can see, you know, it wasn't, uh, that long ago that GPT-4o was the best model out there.

**[07:30](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=450s)** Um, but, but things have changed. Uh, and, uh, you know, progressively, uh, GPT-4.1 did a little bit better, uh, 3.7 Sonnet is much better, and, and 4 Sonnet is actually even more remarkably better.

**[07:43](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=463s)** Um, and, uh, what, what that's meant for us is that this feature that, um, you know, at 10% would, would really not be viable for our users to use suddenly becomes viable.

**[07:54](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=474s)** Um, and so, you know, Claude 4 Sonnet actually came out two weeks ago, um, and we're shipping the first version of this feature today, which is just two weeks later.

**[08:03](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=483s)** But we were able to jump on that opportunity because we ran this eval, um, we were ready to do it, and we, we saw that, okay, great, we've actually finally crossed, uh, this threshold.

**[08:13](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=493s)** Um, so everyone that I personally work with or talk to I encourage to create evals that are very, very ambitious and, um, likely not, uh, uh, viable with today's models.

**[08:25](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=505s)** And construct them in a way that when a new model comes out, you can just plug the new model in and try it. Um, in Braintrust we have this tool called the Braintrust Proxy.

**[08:35](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=515s)** Um, there's a lot of, of similar tools. You could use ours or you could use something else. Uh, but really the point is that you don't need to change any code to work across model providers.

**[08:45](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=525s)** And so, um, you know, Google just launched the newest version of, of, uh, Gemini. Um, a- actually Gemini 2.5 Pro 0520 scores 1% on this benchmark, uh, so we didn't even put it on here.

**[08:58](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=538s)** Um, but maybe the thing they launched today actually s- uh, does a lot better. We can find out, you know, with, with just a few keystrokes maybe right after this talk.

**[09:09](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=549s)** Um, and the last thing is it's super important if you, uh, think about, um, optimizing your prompts to optimize the entire system. Um, so that means, uh, thinking holistically about your, um, uh, AI system as the data that you use for your evals, the task which is, you know, the prompt, the agentic system tools, et cetera, and

**[09:32](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=572s)** the scoring functions. And, and every time you think about making, um, you know, your, your app better, you need to think about improving this overall system. Um, we actually ran a benchmark, uh, which is, uh, the same benchmark that I w- I showed previously.

**[09:48](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=588s)** Um, it auto-optimizes prompts, uh, using, um, uh, an LLM. And, uh, we ran it, uh, once by just giving it the prompt and saying like, "Hey, please optimize the prompt."

**[10:00](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=600s)** And a second time giving it the prompt, the dataset, and the scores and said, "Please optimize this whole system." Um, and you can see there's a very dramatic difference.

**[10:07](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=607s)** So again, um, it-- something goes from unviable to viable, um, but it's just super important to optimize the entire system, not, not just the prompt.

**[10:21](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=621s)** And actually, uh, this is, uh, a new product feature that we are starting to launch today. Um, if you're a Braintrust user, uh, you can go to the feature flag section of Braintrust and turn on a new feature flag called Loop.

**[10:34](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=634s)** Um, and, uh, th- Loop is this amazing, cool new feature that actually auto-optimizes, uh, your evals, um, directly within Braintrust. Uh, so, uh, you can work in our playground and, um, give it a, a, you know, a prompt, uh, a dataset, um, and some scores, and it can actually create prompts, datasets, and scores too.

**[10:56](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=656s)** Um, and just, you know, work with it. Uh, the kinds of things that we've seen work really well are, "Optimize this prompt," or, uh, "What am I missing from this dataset that would be really good to test for this use case?"

**[11:09](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=669s)** Um, "Why is my score so low?" Um, or, "Why is my score so high? Can you please help me write a score that is, uh, you know, harsher than the one that I have right now?"

**[11:19](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=679s)** Um, you can also try it out with different models. So, uh, as you can see from this, uh, we've definitely seen the best performance with Claude 4 Sonnet, and Claude 4 Opus performs a couple of percentage points better.

**[11:32](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=692s)** Um, but we encourage you to try it out with different models. You can use o3, you can use o4-mini, you can use Gemini. Maybe you're building your own, uh, LLM or fine-tuned model, you can try that as well.

**[11:44](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=704s)** Um, and yeah, we're very excited, uh, for this. I think, uh, I'm gonna talk about this a little bit later, um, and I'm happy to do it with some Q&A as well.

**[11:52](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=712s)** But, um, I actually, I really think that the workflow around evals is going to dramatically change now that LLMs are capable of looking at prompts and looking at data and actually making, um, you know, constructive improvements automatically.

**[12:08](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=728s)** A lot of the manual labor that went into iterating with evals, um, doesn't need to be there anymore, so it's, it's really exciting. Uh, we're excited, uh, to ship this and, and to start to get some feedback.

**[12:21](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=741s)** Uh, so just to recap, um, five lessons that I think are really important. Um, effective evals speak for themselves. It's, it's important to understand whether you've kind of reached a point of eval competence in your organization or not.

**[12:34](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=754s)** It's okay if you haven't. Um, it's not easy, but it's important to be honest about that and work towards it. Um, when you're working on evals, it's very important to engineer the entire system.

**[12:45](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=765s)** So don't just think about the prompt. Don't just think about improving the prompt. Please don't just use synthetic data or Hugging Face datasets. I know they're awesome, but please use more than just that.

**[12:56](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=776s)** Please don't use off-the-shelf scores only. Write your own. Think very deliberately about, um, how you can craft the spec of what you're working on into your scoring functions. Um, think very carefully about context, and I think in particular, um, what helps me personally is to think about writing tools, uh, like I would think about writing a prompt.

**[13:18](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=798s)** It's my opportunity to communicate with an LLM and set it up for success, and how I define the API interface of the tool and I define its output has a very dramatic impact on that.

**[13:31](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=811s)** Make sure that you're ready for new models to come out and to just change everything. Um, so if an, if a new model comes out, you wanna be prepared to know that immediately, ideally the day that it comes out, um, and also be prepared to, like, rip out everything and replace it with a fundamentally new architecture that

**[13:49](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=829s)** takes advantage of that new model. And I think part of that is obviously having the right evals. Part of it is engineering your product in a way that actually allows you to do that.

**[14:00](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=840s)** And then finally, when you think about optimizing or improving, uh, your eval performance, um, you have to think about optimizing the whole system, the data and how you get that data, the task itself, um, which, you know, the prompt tools, et cetera, and the scoring functions.

**[14:19](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=859s)** Um, and with that, uh, we have some time for Q&A.

**[14:23](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=863s)** Yeah, there's, uh, two microphones up here, one on the left side, one on the right side. Uh, feel free to stand up and ask your questions.

**[14:36](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=876s)** Hi, this is Jyoti. Um, one of your slides said take feedback and turn it into an eval.

**[14:44](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=884s)** Are you concerned about overfitting evals at that point where every feedback then turns into an eval?

**[14:50](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=890s)** Oh, that's a great question. Um, also nice to see you. Um, so, uh, the question was, um, one of the slides was about taking feedback, uh, from, you know, real data and adding it to a dataset and incorporating it in an eval.

**[15:04](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=904s)** Are you worried about overfitting? Um, and I think the answer is, I'm actually way more worried about overfitting to the dataset without the user's feedback than I am to, um, adjusting the fit to incorporate the user's feedback.

**[15:17](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=917s)** Like, the most important thing about a dataset is not the state of the dataset at any point in time. It is how well you are equipped to reconcile the dataset with the reality that you want.

**[15:30](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=930s)** Um, and I actually think one of the things that we discourage, uh, in the product, and some people complain to us about this, I get it, uh, if you're one of those people, um, but we don't automatically take user feedback and add it to datasets right now.

**[15:42](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=942s)** We actually want a human who has some taste and maybe, uh, can build some intuition about the problem to find the, uh, data points from users that are interesting and add them to the dataset.

**[15:54](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=954s)** And I think that is your opportunity as a user to apply some judgment about like, oh, okay, this user is trying to do something that should obviously work. It's really sad that it doesn't work in my product.

**[16:05](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=965s)** Let me add it to the dataset so I can make sure it does. Excuse me.

**[16:10](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=970s)** Yes. You had a slide, I think, in the tool descriptions about like with, with some percentages on it. Yeah. Yeah, this one. What, what is that? Yeah, so, um, we took a few agents, um, like we, you know, have a lot of traces, uh, and we analyzed the relative, um, number of tokens for different message types.

**[16:30](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=990s)** So the system prompt is one message type. Tool definitions, um, are, you know, the spec of what, uh, tools the model can call. User and assistant, um, uh, are, um, tokens from user and assistant, just text interactions.

**[16:46](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=1006s)** And then tool responses are, um, tokens from the, the, you know, the, the, the tool generates itself. Oh, and this is the percentage of tokens? Correct, and this is the relative percentage of those tokens, yeah.

**[16:57](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=1017s)** Yeah. Yeah, so the, the, the, the point that we're trying to make here is that, um, I, I think in modern agentic systems, uh, tools actually like very, very significantly dominate the, uh, token budget of the LLM, and I think that it's very important to, um, think about how you define the definition of tools and how you

**[17:19](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=1039s)** define their outputs so that you, um, you know, engineer the LLM for success, uh, not just sort of take, you know, your GraphQL API and give it as a bunch of, uh, you know, uh, tool calls to, to the LLM.

**[17:33](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=1053s)** Um, first off, that point about the thumbs down is such a good point. I'm working with the government, and people don't like the answer they got, for example, about taxes, and they give it a thumbs down.

**[17:46](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=1066s)** Yeah.

**[17:46](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=1066s)** Right? So like adding that human aspect is a really good idea. We actually even added a little thing that said, "The answer is right, but I just don't like it." [laughs]

**[17:56](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=1076s)** That's awesome.

**[17:57](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=1077s)** Um, but my question is about your point that the new model changes everything. We've updated our models several times and, and used Claude and OpenAI, and we haven't found huge differences other than recently someone really cheap wanted to use 4.1 mini and like it seemed to ignore every in...

**[18:20](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=1100s)** It-- I swear it ignored the system prompt completely.

**[18:23](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=1103s)** Yeah.

**[18:23](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=1103s)** But what kind of things, when you say it changes everything, can you tell me a little more about what kind of changes you're seeing?

**[18:29](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=1109s)** For sure. I think, um, the use case that we just shipped with Loop is a really good example of that. So this is a very ambitious, uh, agent. It's looking at prompts and, uh, datasets and scores and automatically optimizing the prompts based on the datasets and scores.

**[18:46](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=1126s)** And this is something that, um, you know, we wrote a benchmark for a while ago and we ran with every consecutive model launch and the numbers looked more like what you see for GPT-4o for a very long time.

**[18:59](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=1139s)** This isn't true for every benchmark. So, um, as part of this exercise, we actually have a bunch of, uh, evals that Loop optimizes. That's our eval set and there are some evals like, uh, classifying g- taking movie quotes and figuring out what movie they're coming from that have worked really well since GPT-3.5.

**[19:19](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=1159s)** Um, and so there are certain use cases where it just doesn't matter. There are other use cases where, um, they're so ambitious that they just don't work today, and I think you wanna create evals, uh, so that if there's something ambitious that you wanna do in the future, you are very well prepared when a new model comes

**[19:35](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=1175s)** out to just push a button and find that out.

**[19:38](https://www.youtube.com/watch?v=a4BV0gGmXgA&t=1178s)** Okay. Thank you. [upbeat music]
