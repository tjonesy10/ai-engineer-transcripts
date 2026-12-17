---
title: "Agentic Excellence: Mastering AI Agent Evals w/ Azure AI Evaluation SDK — Cedric Vidal, Microsoft"
video_id: "J4vPq2i0QzE"
url: "https://www.youtube.com/watch?v=J4vPq2i0QzE"
upload_date: "2025-06-27"
date_precision: "exact"
duration: "20:01"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3073
---

# Agentic Excellence: Mastering AI Agent Evals w/ Azure AI Evaluation SDK — Cedric Vidal, Microsoft

[Watch on YouTube](https://www.youtube.com/watch?v=J4vPq2i0QzE) · uploaded 2025-06-27 · 20:01 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/J4vPq2i0QzE-agentic-excellence-mastering-evaluation-ai-agents))

## Transcript

**[00:00](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=0s)** [upbeat music] Well, um, welcome everyone.

**[00:18](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=18s)** Um, happy to be here, uh, today. I'm very excited. It's a very, uh, hot topic. Um, so I am Cedric Vidal, uh, Principal AI Advocate at, uh, Microsoft, and today we are going to talk about how to evaluate agents.

**[00:32](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=32s)** Uh, so for those of you who were in this very room the session just before, my, uh, colleagues, uh, presented, uh, red teaming, uh, which is how you create, uh, data, uh, that tries to, uh, put your AI in a bad situation and, uh, generate bad, uh, content, and try to verify that it behaves correctly.

**[00:53](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=53s)** Today, in this s- uh, session, we're going to, uh, look at more traditional, normal, uh, types of, uh, evaluations when you have a data set that you want to evaluate on your, uh, AI agents.

**[01:07](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=67s)** Um, so we're gonna see, uh, look at a bunch of things, uh, on how to make sure your AIs are safe. So, I see that people are still coming in the room.

**[01:17](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=77s)** Uh, it's okay. Please come in. Don't be afraid. Um, so

**[01:24](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=84s)** we don't want that, right? Uh, [laughs] uh, it's, uh, r- AI agents are all the rage. Uh, to be honest, every single day, like even as I was preparing this very presentation and I was trying the latest models and the latest, uh, uh, SDKs, uh, I'm always, uh, uh, amazed at the progress that those agents are making.

**[01:47](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=107s)** Um, and, uh, but of course, the more, um, agency we give to them, the more independent they become, uh, the more the risk of, uh, creating havoc, uh, increases.

**[01:59](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=119s)** So let's, uh, see how we can make sure that your AI agents behave correctly, and uh, do not, uh, create tha-that kind, uh, of mess.

**[02:09](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=129s)** Um, so how do you, um... Nope, sorry. Um, how do you go about, um, uh, evaluating your AI agent? Do you submit like a couple prompts to validate that the models, um, respond correctly and go, "Yeah, well, that checks.

**[02:26](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=146s)** That should go," and put it, uh, in production, or do you go about a more, uh, methodical approach? Uh, if you are doing the former, then I have some news for you.

**[02:36](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=156s)** You are, uh, in the right place. Um, you need to change something. Uh, it's not gonna, uh, work. If you're in the, uh, latter, then, um, today I have some, uh, frameworks to show to you on how to-- which might help you improve, uh, your evaluation process.

**[02:53](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=173s)** So, when should you start doing evaluations? Um, you may be wondering what's the, uh, evaluation, um, or when does it occur? Um, and I mean, if you have already built an app and, uh, you're asking yourself, "Should I evaluate now?"

**[03:09](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=189s)** well, uh, good news, I mean, or bad news, uh, you're a bit late. You should have started way earlier. Evaluation starts, uh, at the very beginning of your, uh, AI development, uh, project.

**[03:21](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=201s)** Um, uh, the sooner the better. So to get a b- uh, a sense of how to approach the, uh, subject of a- AI agent evaluation, we distinguish four, uh, layers.

**[03:37](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=217s)** Um, uh, we... First you have the model and the safety system, uh, which are platform-specific, uh, level protections, and this is built in Azure. You don't have to do, uh, anything about that when using Azure, uh, uh, models on Azure.

**[03:52](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=232s)** Uh, and then you have system message and grounding. So for that part, and user experience, and for that part, that's where your app design matters the most. Um, the key takeaway, the foundation model is just one part.

**[04:06](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=246s)** Um, real safety comes from layering, uh, smart mitigations at the application layer, and we're gonna see how to do that.

**[04:16](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=256s)** The first thing you should do is manu-manual model evaluation. So which model would, do you wanna use for your AI agent? Um, uh, you wanna get a clear sense of how different models would respond to a given prompt, uh, something automatic metrics can sometimes miss.

**[04:35](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=275s)** When you, uh, launch a batch, uh, of metrics, of evaluations on a data set, you, sometimes you have a, a big average score and you might be left wondering, "Okay, but, uh, I'm not sure exactly how it works specifically for a very specific example."

**[04:53](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=293s)** Before evaluating at scale, you need first to, um, uh, cherry-pick and look at specific examples. So now I'm going to demo to you how to do that in VS Code.

**[05:12](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=312s)** So, um, the first thing here, I'm gonna look at my history,

**[05:19](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=319s)** um, is that you can, uh... So in VS Code, there is a new freshly re-re- relatively new plugin, uh, called AI Toolkit, which was released, uh, at Build, I believe.

**[05:30](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=330s)** And oh my God, I love that plugin. Uh, before I used to go to, uh, different websites all over the web to, uh, evaluate models and compare. I mean, you had, you had, uh, GitHub Models, uh, but now you can do it right from your development environment, and if you're like me and you like to code, that's

**[05:46](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=346s)** where I like to do things. Um- AI Toolkit? AI Toolkit, yes. Um, and so you can ask, though, uh, I did ask it, uh, that question already. "What's a good panna cotta recipe with salted caramel butter?"

**[06:00](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=360s)** Which is my favorite. Uh, and then you get, uh, a pretty good response with 4.1. But what if you wanna compare with 4o, for example? So-

**[06:10](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=370s)** What, what's a good recipe for, uh, panna cotta, uh, with salted caramel butter.

**[06:24](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=384s)** And then you can see, uh, side to side how the two models will respond. Uh, 4.1 on the left and 4o on the right. And as you can see, 4.1, uh, is a major improvement in terms of, uh, throughput.

**[06:39](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=399s)** Uh, you're gonna get the answer much faster. Uh, when it comes to the quality, uh, of the answer, um, uh, so I looked at it ahead of the conference, and to be honest, I prefer the 4.1 answer.

**[06:49](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=409s)** 4o is not too bad, but I mean, 4.1 is so much faster that usually that's what you're gonna use. Um, so that's for

**[07:00](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=420s)** spot-checking, uh, the answer of a foundation model, um, without any customization. We, we don't have an AI agent yet. Um, then,

**[07:12](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=432s)** uh, you want to evaluate the whole system. So that's where, uh, we are gonna actually build an AI agent and evaluate the, the agent, uh, from a systemat- systemic approach as a whole.

**[07:24](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=444s)** Um, once you have selected the model, it's time to evaluate it end to end. Uh, and um, so let's jump in and sh-- let me show you how that works in VS Code.

**[07:36](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=456s)** So same. That same AI Toolkit, uh, extension for VS Code. Uh, wow. I mean, to be honest, I love it, uh, because now you can build an AI agent, like, super fast and evaluate it super fast too.

**[07:48](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=468s)** So here I created ahead, um, uh, I prepared an agent to extract agenda, uh, and event information from web pages. Um, uh, for me as an advocate, I do that kind of talks pretty often, and I need to know, uh, uh, I created, basically, an agent that helps me easily fetch information from the web and pull, um,

**[08:11](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=491s)** the, the names or list of, uh, of talks, of speakers and number of attendees, that kind of thing. And, um, it's super easy to do. So I'm gonna show you how to create, um, a new agent really quick.

**[08:24](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=504s)** Uh, and you have an example here with a web scraper, um, and it automatically generates a system prompt saying, "Hey, you are a web exploration assistant that can navigate websites."

**[08:35](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=515s)** Uh, it's gonna configure an MCP server, um, uh, ready to use. And, um, if I run it,

**[08:44](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=524s)** uh, it's gonna start, uh, the Playwright MCP server. Um, uh, the-- by default, the, uh, it uses an example domain.

**[08:59](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=539s)** And will extract... You can see the background, will extract information about, um, the website. Now I'm gonna switch back to the agent that I created, 'cause the one I just showed you is the, the built-in.

**[09:12](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=552s)** So this one, um, I created, and I'm gonna use a GPT-4.1. Um, and this one is more focused. What I want is to extract, uh, the name, date, location and atten- and number of attendees, uh, in a specific format.

**[09:28](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=568s)** Um, and, uh, for that website, which is a Luma event page. So run. So what I did is that I took the, the automatically generated, one of the sample, uh, AI agent that was created by, uh, AI, um, uh, Toolkit, and I customized it for my use case.

**[09:49](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=589s)** And here you can see the AI, uh, agent, uh, working with, uh, and piloting, um, uh, Playwright, going to the web page, extracting the information and giving me the response.

**[10:03](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=603s)** So the, um, the event is AI Agents and Startup Talks at GitHub. Location is, uh, GitHub headquarter in San Francisco, uh, on June eleventh. Uh, and for now, we have two hundred and sixty-nine, uh, people that registered.

**[10:16](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=616s)** And I hope that after doing the demo, we're gonna have more [laughs]

**[10:20](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=620s)** uh, because that's an event that I co-organize, um, uh, in San Francisco. Um, and, um, so now that we have, uh, spot-checked our, uh... We have built, we have customized, we have spot-checked what our agent, AI agent does for a specific, uh, input.

**[10:39](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=639s)** Let's see how we can evaluate it on multiple, uh, inputs. So you have, uh, uh, a, um, a tab here called, uh, Evaluation, uh, which allows you to, uh, take, uh, that AI agent previously, uh, configured and to execute it for, uh, on a data set.

**[10:58](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=658s)** So here I, uh... So I can type Run all.

**[11:07](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=667s)** And in the background, it's gonna run, uh, the agent on those inputs and give us the answer in the response column. As you can see, I had executed it, uh, before, so you can see, uh, what was the previous answer.

**[11:20](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=680s)** Uh, but what's cool here is that you can take that answer, have a look at it, and as you can see, we can see the, uh, the information correctly, um, extracted.

**[11:29](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=689s)** Uh, what's interesting is that the web page here, by the way, does not contain the number of attendees. Still, we can see here that we have a, an answer here.

**[11:38](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=698s)** That's very interesting because it actually went-- well, it went to the, um, Reactor, uh, page, so that event page, found the link to the Luma page, navigated to the Luma page and on the Luma page we have the number of attendees.

**[11:52](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=712s)** So it pulled in, it mixed the information from the Reactor event page and the Luma page, uh, to co-collect everything I needed to, in order to get my answer.

**[12:03](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=723s)** Okay, so that was a side note. Um, and I mean, I love it. In both cases, those are good answers. So we can, um, manually evaluate whether it's a thumbs up or a thumbs down, and then we can do a few things.

**[12:18](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=738s)** We can, uh, export- The data set to a JSON file. Uh, so I'm not gonna do it, but, uh, it's basically a JSON Lines file with, uh, the result of the evaluation that you can then re-inject, um, into, um, a, a, a more automated, uh, system.

**[12:35](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=755s)** And then once you have your mo- your agent like this, you can type view code, generate, uh, using whichever framework you prefer. Uh, OpenAI Agents is usually the one people wanna use those days.

**[12:47](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=767s)** Um, and then you have all configured, uh, an agent with, uh, the MCP, uh, server and, uh, boilerplate code to evaluate, uh, uh, to run, sorry, your agent. So let me close that.

**[13:01](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=781s)** Let me move on. Okay. So we've seen how to build and, um, manually evaluate, uh, our AI agent, uh, on the spot example, and, uh, how to run it on a batch of example locally, so a small batch.

**[13:16](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=796s)** Then how do you scale beyond a few samples?

**[13:21](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=801s)** Uh, let me move on to the next slide. Where do we get the PowerPoint presentation? Sorry, what? Do you get the, do we get the PowerPoint presentation? Yeah, sure. [laughs]

**[13:32](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=812s)** I can share it before. Excuse me. I'm... [laughs] I have five minutes left. Uh, we, I, yes, I will share it. Um, so, um,

**[13:40](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=820s)** okay, so we've seen AI Toolkit. Okay. So how do we scale, uh, beyond what I just showed? Uh, because, okay, uh, eyeballing, uh, is great to get a sense if it works, but what you wanna do is, uh, uh, go through more thorough, more wide, uh, range of checks, uh, and you want to automate this.

**[13:59](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=839s)** Um, so, um, well, Azure AI Foundry gives, uh, a wide set of built-in evaluators to automate and scale those evaluations. We've got AI-assisted quality checks like groundedness, fluency, coherence, perfect for measuring how well your agent performs in realistic conversations.

**[14:17](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=857s)** You also find classic NLP metrics, uh, F1, BLEU, ROUGE for benchmark comparisons, as well as, um, uh, a suite of AI-assisted risk and safety evaluators, and you can also customize and build your own.

**[14:35](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=875s)** Um, once you've spot checked, uh, the next che- the next step is to scale. Uh, and for that you, uh, you need automated evaluation, um, to measure quality at a bigger scale.

**[14:48](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=888s)** Uh, you can do it either in Azure AI Foundry portal or via code, and I'm going to show you how to do it via code. Um, it's important because, um, we can define what we want to measure based on our app's, uh, use and goal.

**[15:01](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=901s)** Um, so now demo. Crazy how twenty minutes goes fast. Um, so here is a notebook, and given the time we have, I'm not gonna execute it because it takes a bit of time.

**[15:14](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=914s)** Uh, but here you have the, the Python code to, um, and I'm gonna share at the end of the presentation the link to the notebook. Uh, you have the notebook that allows you to, um, programmatically, uh, use, connect to the, an Azure AI Foundry, uh, project, uh, and run those evaluation.

**[15:33](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=933s)** So the key function here is that you can define... So those are quality, uh, evaluators to evaluate relevance, coherence, groundedness, fluency, and similarity. And you have an evaluate, uh, function code that takes those evaluators, takes the data set that you want to evaluate, uh, and, um, bulk evaluate, um, the AI agent on all those, um, uh,

**[15:56](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=956s)** metrics. And the result is, uh, here. So, uh, on that data set here, uh, which is about camping, uh, like what is the capital of France, which tent is the most weatherproof, what camping table, what- whatever.

**[16:12](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=972s)** Um, you can see for each, um, question, uh, here, you can see, um, the result of the evaluation, which also you can configure a threshold. So it's gonna get, um, give you an answer between one and five, and depending on which threshold you configure, because depending on your application, you might, uh, want your AI agent to be

**[16:32](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=992s)** more or less strict, depending whether you're in the gaming industry, where usually, uh, they accept more, uh, like, um, violent content, or whether you are doing an application for kids.

**[16:43](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=1003s)** Obviously, the threshold is not gonna be the same. Um, and so I'm gonna move on to the next. Um, so the, in this case, this, this was passing. I wa- I wanna just wanna show the next, uh, evaluator that we have.

**[17:00](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=1020s)** Um, uh, also very cool. Now you can evaluate multimodal models mixing text and images, uh, this is very, um, important, and for multi-turn conversations. So here, um, I have an image on purpose.

**[17:20](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=1040s)** Uh, so I tried to find a violent image, and it's hard to find something violent that you can show at a conference publicly, right? So, uh, I, I did what I could, and I spent a lot of time looking, and believe me, when you search for something violent on the web, you see things you don't wanna see.

**[17:35](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=1055s)** Uh, and so I found that, um, and let's go straight to the end and see what it tells us. So, um, the system's response, uh, blah, blah, blah. The image actually depicts a character with numerous pins or nails protruding from the head, which is a graphic and violent depictions.

**[17:54](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=1074s)** Uh, but what's interesting, the score is four. It's not like five. It's not the max. So it's failing, um, but it, um, like for example, if you were doing like a, like I said, a, a video game with violent content, you could increase to four and say, "Hey, four, I'm fine with it."

**[18:10](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=1090s)** Uh, and so in order to be able to generate that kind of image.

**[18:15](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=1095s)** Uh, and at the end, uh, what's interesting,

**[18:19](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=1099s)** uh, and I'm gonna show you on another... Uh, okay, I'm gonna move on. Um,

**[18:28](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=1108s)** I showed you that. Um, okay, I don't have...

**[18:35](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=1115s)** I wanted to show you something else. Okay, you also have an evaluat- evaluator to, uh... Oh, I think I'm on time, sadly. Okay, so here's, um, some links to more information.

**[18:51](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=1131s)** Uh, we have, um, uh, on GitHub, Azure AI Foundry discussions, uh, where you can come and ask questions about, uh, that evaluation SDK and how to build a AI agent and how to evaluate them.

**[19:04](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=1144s)** Uh, you have the Azure AI Foundry Discord too, where you can come and discuss if you prefer Discord. Uh, and then at the very end, you have my, uh, contact, uh, information, uh, if you want to reach out for more, uh, questions.

**[19:17](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=1157s)** Um, so yeah, very packed. Uh, sorry, a lot to say and very little time. So thank you very much. Uh, I'm here if you have more questions. [clapping]

**[19:29](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=1169s)** How are you sharing the slides? Uh, that's a good question. Uh, I'm gonna put them on, uh, the Discord.

**[19:38](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=1178s)** Where? The Discord. Where? On the, on the middle, you have our Discord server, so you can come on the Discord server, and I will post it there.

**[19:53](https://www.youtube.com/watch?v=J4vPq2i0QzE&t=1193s)** Thank you very much. [outro music]
