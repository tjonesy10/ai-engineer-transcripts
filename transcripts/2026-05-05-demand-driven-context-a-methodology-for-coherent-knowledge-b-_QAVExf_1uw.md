---
title: "Demand-Driven Context: A Methodology for Coherent Knowledge Bases Through Agent Failure"
video_id: "_QAVExf_1uw"
url: "https://www.youtube.com/watch?v=_QAVExf_1uw"
upload_date: "2026-05-05"
date_precision: "exact"
duration: "1:08:15"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 11732
---

# Demand-Driven Context: A Methodology for Coherent Knowledge Bases Through Agent Failure

[Watch on YouTube](https://www.youtube.com/watch?v=_QAVExf_1uw) · uploaded 2026-05-05 · 1:08:15 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/_QAVExf_1uw-build-your-first-demand-driven-context-base))

## Transcript

**[00:00](https://www.youtube.com/watch?v=_QAVExf_1uw&t=0s)** [upbeat music] Uh, thank you.

**[00:16](https://www.youtube.com/watch?v=_QAVExf_1uw&t=16s)** Maybe let, we can get started. Uh, first of all, thank you so much for coming for the workshop, especially ones who didn't get the seat. Uh,

**[00:26](https://www.youtube.com/watch?v=_QAVExf_1uw&t=26s)** I, I promise you, I'll do my best to make it entertaining, especially for you who are sitting. [laughs] Uh, thank you so much.

**[00:33](https://www.youtube.com/watch?v=_QAVExf_1uw&t=33s)** We are the volunteers, right?

**[00:34](https://www.youtube.com/watch?v=_QAVExf_1uw&t=34s)** Yeah. [laughing] Uh, actually it, it, it makes sense, so now I know like why the tickets got sold out, right? Uh, which workshop actually sold out the tickets. [laughing]

**[00:45](https://www.youtube.com/watch?v=_QAVExf_1uw&t=45s)** So, uh, s- let's start with, uh, my introduction. So I'm Raj. Uh, I work as a staff software engineer, uh, at IKEA. Uh, I work for a domain called Delivery and Services.

**[00:57](https://www.youtube.com/watch?v=_QAVExf_1uw&t=57s)** Uh, basically we are like almost, um, more than 100 engineers and six product teams altogether. It's like a mini company within the company itself. Uh, I'm very interested with architecture, neuroscience and linguistics, and now AI.

**[01:11](https://www.youtube.com/watch?v=_QAVExf_1uw&t=71s)** So if anyone has some cool projects, because everybody is building cool projects these days, please find me after this meeting.

**[01:20](https://www.youtube.com/watch?v=_QAVExf_1uw&t=80s)** So quick pulse check, uh, with the, uh, audience. Uh, who is visiting London for the first time?

**[01:28](https://www.youtube.com/watch?v=_QAVExf_1uw&t=88s)** Okay, cool. Welcome to London. Uh, who is here, uh, from the engineering background?

**[01:36](https://www.youtube.com/watch?v=_QAVExf_1uw&t=96s)** Also with vibe coding and, uh, prototyping.

**[01:38](https://www.youtube.com/watch?v=_QAVExf_1uw&t=98s)** Mm-hmm.

**[01:38](https://www.youtube.com/watch?v=_QAVExf_1uw&t=98s)** No all of... Okay. So, uh, who actively uses agents like Copilot or... Okay, this is going to be tough for me then.

**[01:47](https://www.youtube.com/watch?v=_QAVExf_1uw&t=107s)** Yeah. [laughs]

**[01:48](https://www.youtube.com/watch?v=_QAVExf_1uw&t=108s)** So extensions? Okay, so everybody's pro. Okay, fine.

**[01:52](https://www.youtube.com/watch?v=_QAVExf_1uw&t=112s)** Not so much as I wanted to.

**[01:53](https://www.youtube.com/watch?v=_QAVExf_1uw&t=113s)** Okay. So much tension now. Uh, so you're gonna sit here in this hot room for more than an hour. So first I will, uh, give a bit of introduction of what I'm gonna present today.

**[02:07](https://www.youtube.com/watch?v=_QAVExf_1uw&t=127s)** Uh, it's basically on agent and the context management. Uh, I, I divide it into three parts. Uh, one is the situation which all of you already know, so I'll keep it tight and short, like five minutes.

**[02:18](https://www.youtube.com/watch?v=_QAVExf_1uw&t=138s)** Uh, then I will talk about the problem. This is where I'll spend a bit more time on the slides because I think like, uh, nobody is actually seriously looking into the problem, uh, and I want to bring it up.

**[02:32](https://www.youtube.com/watch?v=_QAVExf_1uw&t=152s)** Then less slides and more into some kind of a hands-on, uh, how the, uh, actual demand-driven context actually works. All good?

**[02:45](https://www.youtube.com/watch?v=_QAVExf_1uw&t=165s)** Yes.

**[02:45](https://www.youtube.com/watch?v=_QAVExf_1uw&t=165s)** Okay. So let's start with the first one.

**[02:49](https://www.youtube.com/watch?v=_QAVExf_1uw&t=169s)** How many have seen this movie? Memento.

**[02:53](https://www.youtube.com/watch?v=_QAVExf_1uw&t=173s)** Oh, yeah.

**[02:53](https://www.youtube.com/watch?v=_QAVExf_1uw&t=173s)** Okay. Okay. Okay, cool. So I'll, I'll give the gist of the movie. So this guy is very skilled, uh, very talented. The only problem he has is, uh, he can't hold memory more than 15 minutes.

**[03:05](https://www.youtube.com/watch?v=_QAVExf_1uw&t=185s)** So every 15 minutes he has to take his notebook, uh, watch his [REDACTED:physical_attribute] that he put it on his one and figure out, "Okay, what I was doing before the 15 minutes?"

**[03:14](https://www.youtube.com/watch?v=_QAVExf_1uw&t=194s)** And he does it again and again. If you relate to the AI and AI agents things and all, it actually fits exactly how the movie is and how the agents are right now.

**[03:23](https://www.youtube.com/watch?v=_QAVExf_1uw&t=203s)** If you go and watch this movie, you don't need to y- watch YouTube or blogs to understand agents and MCP. This movie actually tells you ab- about everything, literally.

**[03:32](https://www.youtube.com/watch?v=_QAVExf_1uw&t=212s)** Uh, and as this guy has a memory problem, uh, in the same way, the AI, uh, that we got introduced couple of years ago, uh, is very good with reasoning, computation, uh, code generation.

**[03:44](https://www.youtube.com/watch?v=_QAVExf_1uw&t=224s)** It's, it's benchmark as like, uh, above the par. The only problem is the institutional knowledge, right? The domain knowledge that you have, that, that's the only thing we have to be, uh, a, a bit problematic.

**[03:55](https://www.youtube.com/watch?v=_QAVExf_1uw&t=235s)** So from AI to agent, if you look at the eva- uh, evolution, uh, it exploded. So it started from prompt engineering, first of all. Uh, then there was RAGs, uh, now MCPs, then multi-agent.

**[04:09](https://www.youtube.com/watch?v=_QAVExf_1uw&t=249s)** Now it is deep agents. Uh, I recently found out like, uh, using Replit, actually, you can build a full stack app in 10 minutes. That means the... By the time you make the instant noodles, you already have a million-dollar, uh, app already working on your laptop.

**[04:24](https://www.youtube.com/watch?v=_QAVExf_1uw&t=264s)** So we, we got it to this point, uh, like it's extraordinarily good.

**[04:31](https://www.youtube.com/watch?v=_QAVExf_1uw&t=271s)** Now, that's AI and agents. So let's talk about enterprise AI.

**[04:36](https://www.youtube.com/watch?v=_QAVExf_1uw&t=276s)** Okay. Uh, I don't know how, how many have you have this question, but most of the enterprises I see the question is, okay, AI is pretty smart. It's doing, uh, code generation, full stack apps, reviewing your PRs, uh, doing incident management, all those things, uh, right?

**[04:53](https://www.youtube.com/watch?v=_QAVExf_1uw&t=293s)** So if AI was doing that much, why is the Jira tickets or epics are not moving on the dashboard, right? Why do I don't see the delivery actually? So everybody is speaking about look at like three minutes, everything is ready.

**[05:05](https://www.youtube.com/watch?v=_QAVExf_1uw&t=305s)** Yeah, okay, fine. Why are my Jira epics are not moving? Because that defines the business delivery and that defines the return of investment, right? Uh, and as you see, like, uh, it's, it's from the McKinsey this year, like 88% of all companies use AI, but they only see like, uh, 6% of value creation.

**[05:33](https://www.youtube.com/watch?v=_QAVExf_1uw&t=333s)** Okay. So I think this is the problem, uh, that we have. Uh, I have four Jira tickets, different ones, uh, sample ones, and you can see the green ones that I have, uh, marked is basically which LLMs are already trained on, like API standards or like, uh, uh, things very, uh, they already know it's a general knowledge,

**[05:54](https://www.youtube.com/watch?v=_QAVExf_1uw&t=354s)** right? That's fine. Those tasks from the ticket it can pick up and it can do it. Now, there are second part orange ones, which we have to teach them actually.

**[06:02](https://www.youtube.com/watch?v=_QAVExf_1uw&t=362s)** So you have... You know this, but do this in this way. So all this kind of an orange color things will fit into, you know, your agent extension like skills or like, uh, [audio cuts out]

**[06:16](https://www.youtube.com/watch?v=_QAVExf_1uw&t=376s)** But red ones, that's what the institutional knowledge is, which sits within the company and within the people. So unless if it picks a task, uh, if it picks a ticket, it has to fulfill all of them.

**[06:31](https://www.youtube.com/watch?v=_QAVExf_1uw&t=391s)** It is so good at with, uh, green ones and orange ones, but it struggles with the red one, with the institutional knowledge. And, uh, what I believe is, uh, right now the coding agents are getting so, so better.

**[06:45](https://www.youtube.com/watch?v=_QAVExf_1uw&t=405s)** I, I feel like if there is an AGI coming, the first AGI will be a coding agent for sure. Uh,

**[06:56](https://www.youtube.com/watch?v=_QAVExf_1uw&t=416s)** so to fix the, uh, giving the institutional knowledge to, uh, the agents, so we have an industry solution already. So this is basically your return of investment on AI pipeline will look like, right?

**[07:10](https://www.youtube.com/watch?v=_QAVExf_1uw&t=430s)** So you have a LLM model quality, uh, you have agents, and you have a agent harness, and your, uh, your institutional knowledge sits under Confluence, Jira, SharePoint, GitHub, all those things.

**[07:22](https://www.youtube.com/watch?v=_QAVExf_1uw&t=442s)** And basically, retrieval layer is what industry is telling us will fix that issue. So you build that retrieval layer, and then it will fetch all those things and give it to an agent, and the agent should be able to do it, right?

**[07:33](https://www.youtube.com/watch?v=_QAVExf_1uw&t=453s)** So basically, uh, so forty percent, uh, actu- factual accuracy can be achieved through RAG or like knowledge graphs, actually, uh, but with a documented, uh, knowledge base.

**[07:52](https://www.youtube.com/watch?v=_QAVExf_1uw&t=472s)** Now, basically, if you build a retrieval layer, it has to work, right? Now, let me ask you a question. How many have you built a retrieval layer things like RAGs and MCPs?

**[08:02](https://www.youtube.com/watch?v=_QAVExf_1uw&t=482s)** Okay, cool. All of them. Okay. Now the question is, how many did you build? How many M-MCPs did you build? How many have you built more than twenty MCP servers?

**[08:13](https://www.youtube.com/watch?v=_QAVExf_1uw&t=493s)** Okay. Okay. So nobody beats my record then. Uh, so what I see is, uh, mostly in the enterprise organizations and all, people are building like ten to fifteen or like twenty MCP servers or like RAGs, uh, knowledge graphs on top of their institutional knowledge and to the agent, right?

**[08:33](https://www.youtube.com/watch?v=_QAVExf_1uw&t=513s)** So the assumption is if we, if I can build all these MCP servers and give that agent, I don't need to work anything like it will do. But the thing is, uh, when you plugging this MCP servers, basically all this data coming out is mostly undeterministic, it's unreliable, and it's untested, right?

**[08:54](https://www.youtube.com/watch?v=_QAVExf_1uw&t=534s)** So especially in engineering, nobody does evals. Actually, it's, it's more like a data, uh, machine learning concept, but we don't do eval. So for me, if you pl-- Sorry.

**[09:04](https://www.youtube.com/watch?v=_QAVExf_1uw&t=544s)** Uh, uh, uh, if you plug, uh, an MCP or like a RAG and all, we see whether the output is coming or not, rather than is it really valuable actually?

**[09:15](https://www.youtube.com/watch?v=_QAVExf_1uw&t=555s)** Is it really solving the problem or not? Uh, that's the main problem that I see. B- I'm not saying pointing other people because I was that person. I was like, "Okay, let me build all MCP servers, plug in my institutional knowledge.

**[09:27](https://www.youtube.com/watch?v=_QAVExf_1uw&t=567s)** I'm gonna prove that point that agents can s- semi-autonomously can continue and f- uh, fill those Jira tickets and finish it," right? But every time when I build those MCP servers, ten percent, twenty percent, thirty percent of time it was accurate, but the rest of the time I was doing the data entry job for them, actually.

**[09:46](https://www.youtube.com/watch?v=_QAVExf_1uw&t=586s)** So I was filling the gaps, asking the questions. So basically, I'm doing more work than actually doing less work. Uh, so I think this is the main problem, and I, I actually was in this fourth stage where I literally started to write the domain context with handwritten, actually.

**[10:04](https://www.youtube.com/watch?v=_QAVExf_1uw&t=604s)** So okay, let me write everything and prove the point, but I got really exhausted, uh, of doing it.

**[10:11](https://www.youtube.com/watch?v=_QAVExf_1uw&t=611s)** Okay. So how-- I don't know how many can you relate, uh, with this pie chart. Uh, but most of the enterprise, uh, the institutional knowledge is kind of something like this.

**[10:23](https://www.youtube.com/watch?v=_QAVExf_1uw&t=623s)** So twenty percent if you see it's outdated, twenty percent it's unreliable, uh, twenty percent i-- uh, ten percent is al- always duplicated with different places. And the major problem is forty percent of the knowledge is always, uh, tribal knowledge, which means people know how things work.

**[10:41](https://www.youtube.com/watch?v=_QAVExf_1uw&t=641s)** So it's, it's never documented, actually. So in this situation of an enterprise and you build like a hundred MCP servers and plug into that monolith, it doesn't matter how many you build, it won't work because basically your whole institutional knowledge is a, is a monolith.

**[10:58](https://www.youtube.com/watch?v=_QAVExf_1uw&t=658s)** Uh, I think like, because you're all from an engineering background, so you already know, uh, the transformation of monolith legacy system to microservices, right? So in the same way, unless we break down that monolith knowledge base into some kind of a context blocks which are useful for agents, then only we can actually make it useful for them,

**[11:19](https://www.youtube.com/watch?v=_QAVExf_1uw&t=679s)** uh, for the agents, and actually make them semi-autonomously can actually do the tasks.

**[11:24](https://www.youtube.com/watch?v=_QAVExf_1uw&t=684s)** So that said, uh, uh, we are going to talk in this workshop mostly on that monolith, how to break it, uh, what is the approach to break it, and how it is useful, uh, when once we break it.

**[11:36](https://www.youtube.com/watch?v=_QAVExf_1uw&t=696s)** And this is a job we need to do because, uh, uh, the LLM providers will, uh, focus on the, uh, LLM, uh, model quality. The agents will focus on the harness things, and there is a big re- uh, uh, retrieval market of nine billion.

**[11:52](https://www.youtube.com/watch?v=_QAVExf_1uw&t=712s)** They're focusing on retrieval. But nobody is going to come to your company and fix your knowledge base. You have to fix it yourself, right? So how can we do it?

**[11:59](https://www.youtube.com/watch?v=_QAVExf_1uw&t=719s)** Uh, okay. So the demand-driven context, uh, is what the other solution, uh, I was trying to propose, right? So basically, if I have to give an abstract of it, what it is, uh, like we have mic-- uh, monolith Uh, services, and we have this process of breaking them into microservices.

**[12:20](https://www.youtube.com/watch?v=_QAVExf_1uw&t=740s)** We have waterfall model, which we transform into agile. In the same way, when you have a monolith of institutional knowledge, how do you transform into a context blocks using an approach?

**[12:30](https://www.youtube.com/watch?v=_QAVExf_1uw&t=750s)** So this is an approach of how we can do it.

**[12:34](https://www.youtube.com/watch?v=_QAVExf_1uw&t=754s)** Uh, before starting, uh, just not an idea. So, uh, we already tried with some datasets and tried to prove this approach works. And, uh, in the March we have published a preprint, uh, uh, in arXiv.

**[12:47](https://www.youtube.com/watch?v=_QAVExf_1uw&t=767s)** So if anyone interested in reading a academic papers, uh, you can find it, uh, with the Demand-Driven Context, or like I can also give you a link after the, uh, workshop.

**[12:59](https://www.youtube.com/watch?v=_QAVExf_1uw&t=779s)** Okay. So how does it work actually? Uh,

**[13:06](https://www.youtube.com/watch?v=_QAVExf_1uw&t=786s)** when we are giving institutional knowledge to agents, basically what we are trying to do is we are trying to do a push strategy, right? So we build everything and we push it to, uh, to it.

**[13:16](https://www.youtube.com/watch?v=_QAVExf_1uw&t=796s)** So in, in this approach, it's more pull approach, uh, which means, for example, let's say, uh, a new joinee has joined your company, right? How do you onboard a person?

**[13:26](https://www.youtube.com/watch?v=_QAVExf_1uw&t=806s)** So you onboard them, uh, for, uh, one, two days. You give some initial orientation, and then you tell them like, "Okay, these are the Confluence links. This is the GitHub.

**[13:34](https://www.youtube.com/watch?v=_QAVExf_1uw&t=814s)** This is the some, some kind of a documentation. You have to follow things and all." Then you just assign a task to the person. So but you're not gonna tell, "Okay, go and gr- get graduated on, on this knowledge and come back, then I will give you work," right?

**[13:48](https://www.youtube.com/watch?v=_QAVExf_1uw&t=828s)** So you'll just assign the work item. And when you assign the work item, the person will start asking questions, fill the gaps. If the person is very much into documentation, he will also fill the documentation for you.

**[14:00](https://www.youtube.com/watch?v=_QAVExf_1uw&t=840s)** Uh, he gradually, uh, get his knowledge of, of the institutional knowledge, right? In the same way, we don't push all the knowledge to the agent. Rather than we start giving problems to agents, like work items, and let them actually pull the information from us.

**[14:17](https://www.youtube.com/watch?v=_QAVExf_1uw&t=857s)** And once, uh, pull the information, also ask them to document it,

**[14:24](https://www.youtube.com/watch?v=_QAVExf_1uw&t=864s)** uh, in, in a, in a better way, rather than in a monolithic structure. So if you s-- So that's the four layers. So you have a monolith, uh, a framework, and it actually pulls and actually creates a good better context, uh, blocks.

**[14:38](https://www.youtube.com/watch?v=_QAVExf_1uw&t=878s)** You can actually relate it to more into a, a legacy monolith to microservices directly if you have to have an, a knowledge of it. So this is how it works.

**[14:48](https://www.youtube.com/watch?v=_QAVExf_1uw&t=888s)** So this is one cycle of, uh, how...

**[14:55](https://www.youtube.com/watch?v=_QAVExf_1uw&t=895s)** The problem to an agent, and the, in the first attempt, the agent will fail to do it. So it will say, "You know what? You gave me a problem, but most of the, uh, documentation, I couldn't able to find anything.

**[15:07](https://www.youtube.com/watch?v=_QAVExf_1uw&t=907s)** I couldn't able to do it. Then these are the things I need to do [coughs] to finish this task," and it gives a checklist of things. So we fulfill the checklist, like we, uh, fulfill the checklist.

**[15:19](https://www.youtube.com/watch?v=_QAVExf_1uw&t=919s)** So once it is, uh, given, the problem is solved, it will take that knowledge, and also it will update. That means curate the knowledge in a particular place so that it can reuse or like other agents can also reuse.

**[15:32](https://www.youtube.com/watch?v=_QAVExf_1uw&t=932s)** This is one cycle. So the idea is if we can do it in multiple, uh, sessions with multiple problems, so it will gradually, uh, curate your knowledge, monolithic knowledge base, uh, and also document it for you.

**[15:49](https://www.youtube.com/watch?v=_QAVExf_1uw&t=949s)** Uh, you can also relate it to TDD. So how many are g- uh, do TDD? Or like... Nobody hates TDD, right? Before, before I, uh- [inaudible] Yeah. [chuckles] Okay. Okay. So, uh, in, in the same way, right?

**[16:03](https://www.youtube.com/watch?v=_QAVExf_1uw&t=963s)** In, in a TDD approach, what we do, we just write the fail test cases. We don't build the product, first of all. We just write the fail test cases.

**[16:10](https://www.youtube.com/watch?v=_QAVExf_1uw&t=970s)** Uh, we see what is the code that is missing, uh, for the fail test case to pass, and we just give that code. And we gradually build a, a product based on the fail test cases.

**[16:20](https://www.youtube.com/watch?v=_QAVExf_1uw&t=980s)** In the same way, we give problems that agent will definitely fail, and we gradually, uh, fill those gaps. And at a certain point, it becomes semi-autonomous with a good, uh, institutional knowledge already.

**[16:35](https://www.youtube.com/watch?v=_QAVExf_1uw&t=995s)** Okay. So I think I can jump into, uh, some kind of a, a demo already. Uh, so I will use terminal, so don't hate me. Uh, I, I think like all of you are from engineering background, so I think like you will like terminal.

**[16:54](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1014s)** Uh, let me switch to terminal. Okay. Okay.

**[17:11](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1031s)** So on the, on the far left, what, uh, right, what you see is how, uh, under the hood it works actually. So when you have given a problem, uh, how does the agent will fail?

**[17:23](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1043s)** How does it demand for the knowledge, uh, that the problem has to be solved? And a human, like a domain expert and all, f- uh, fills those gaps. And then it will curate, uh, a new knowledge base for you, which is, which is much better.

**[17:38](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1058s)** And then the agent succeeds, and you repeat on the next problems. So that is how one cycle, uh, uh, things are done. So how I-- it can be implemented, it can be implemented, uh, using any agent.

**[17:49](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1069s)** There is no, uh, it can be implemented on Claude or Copilot because it's an approach. You can, uh, do, uh, in any way you want. At work, I use Copilot, uh, so I implemented this way using Copilot.

**[18:01](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1081s)** Uh, but because everybody, I, I believe, loves more Claude Code, so, uh, I created this demo with Claude Code. Uh, and you can see it's just a combination of skills, rules, uh, agents, and hooks, and some kind of a, a place to save the knowledge base.

**[18:17](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1097s)** On the middle pane, what you're seeing on the top is your monolith, basically. Uh, this is a representation of your Confluence, Slack, GitHub, and all, but just for the sake of demo, I just put some flat files that look like them.

**[18:32](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1112s)** Uh, so that is how your monolith, uh, knowledge base will look like. On the down, what you're seeing is on a live. So when it's solving a problem, how it is actually adding the new knowledge, uh, to it.

**[18:43](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1123s)** So this is how, uh, uh... So let me...

**[18:49](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1129s)** So what I'm gonna do is I'm going to go to an agent.

**[18:55](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1135s)** Okay.

**[19:12](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1152s)** I'm gonna basically give an incident problem to do the root cause analysis, right? So, okay, what I did is... Uh, you remember in the previous slide, there is a Jira ticket samples that I showed, right?

**[19:22](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1162s)** It's a combination of, uh, uh, knowledge that is documented, not documented things and all. So this incident also represent the same kind of, uh, combination. So there is some knowledge that is documented already on your monolith.

**[19:35](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1175s)** Some it is not there or outdated or things like that. And most of it, it doesn't, couldn't, uh, wouldn't able to find because it's never written down actually. So when I gave this problem, so it uses those skills that I have developed using this approach, and it will try to actually first go to your, uh, monolith actually

**[19:56](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1196s)** on the knowledge base and try to find information on what is, uh, there. So,

**[20:02](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1202s)** uh, think about it like this. So, uh, first part is retrieval. That means it's already doing what RAG and MCP is doing, first part. But what else it is doing is, after it fetches the data, what it will do with the data actually.

**[20:16](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1216s)** So that is a missing part. For example, when you give, uh, new Confluence links to a new employee, the employee goes there, looks into it, but doesn't find information.

**[20:25](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1225s)** But it-- he doesn't stop there actually. He continue asking questions so-- uh, to solving the problem then, then just adding more knowledge and things and all, right? Those are the next steps missing right now.

**[20:37](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1237s)** It's-- We just stop at retrieval. So this is the next three steps it does actually. So you can see the confidence score is almost 1.5 because it says

**[20:50](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1250s)** these are the particular terminologies. I don't understand actually these terminologies and these business logics, uh, is not needed. So one thing you need to look at here is whatever it has said, this is the undocumented information.

**[21:04](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1264s)** That means it was never written down. So unless you don't do this way, you will never know w-what is not documented. For example, if somebody says like, "Okay, there is documentation missing, we need to write."

**[21:15](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1275s)** Okay, what do you want me to write actually? So tho-- there is so much in the people's head, I can't write so much, right? So-somehow it has to surface.

**[21:23](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1283s)** So when you give a problem, it actually surfaces what is not documented. And it tells me, "Okay, this is missing. I need to have a new information there." Uh, so what I will do is, so it does all the three steps.

**[21:36](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1296s)** So then what I will do is, I already have a pre-prepared answer.

**[21:49](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1309s)** Very high level prepare, uh, answer I gave it, to it, uh, of like what is the missing information. So, okay, this is the missing information you asked me, uh, to solve this problem.

**[21:59](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1319s)** Can you solve this problem now? Uh, I didn't expected this one. Okay. Uh, notifications is... Yes. I'll just say yes.

**[22:14](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1334s)** It asked also what fictional name should I use for it.

**[22:17](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1337s)** Ah, okay. I didn't see. See, when I did the test run, it didn't ask me the questions.

**[22:21](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1341s)** Yeah.

**[22:21](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1341s)** Yeah. Let's see. It knows it is a demo and-

**[22:23](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1343s)** It's smart for- [laughs]

**[22:25](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1345s)** You know, to... I trained it too well, I guess. Okay.

**[22:30](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1350s)** No, it is already-- What it is doing is already...

**[22:36](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1356s)** So you can see on the live, it is a-already adding the entities that, uh, the new knowledge base has been come into the place.

**[22:48](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1368s)** So the knowledge base is, uh, managed as a file system, right? As a, as a system files.

**[22:53](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1373s)** For the demo, I'm just showing it as a file system, but it's basically your MCP servers, uh, uh, the data will stay in Confluence, Slack, or things. Uh, you can just plug in and use the same MCP servers or RAG and all.

**[23:08](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1388s)** So it no need to be a f- uh, flat file.

**[23:10](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1390s)** So you treat this as your persistence layer for, for this agent, right?

**[23:15](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1395s)** Uh-

**[23:15](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1395s)** Just like a mem... Do, do you use any like a memory tool for, for this?

**[23:20](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1400s)** Yeah. I, I will show you on the next slide like how I'm going to save, uh...

**[23:29](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1409s)** Okay. So it started from fifty-six entities or something with the, uh, this one, right? Now, one problem actually surfaced six entities that are never been documented, and when I gave that information to it, it is able to actually discover, curate another five or six, uh, new entities that were never documented.

**[23:49](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1429s)** So it does discovery of the gaps. It also gets information from me and also stores information, new information and all.

**[23:59](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1439s)** Uh, this is one. Okay. S- Next, let's see.

**[24:05](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1445s)** This is a busy window. I tried to actually do things, but, uh, it didn't worked out. Okay. So what you are seeing on the, on the window is like fourteen incidents.

**[24:15](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1455s)** You have seen one problem that I solved with an agent, right? The communication. What if I took like fourteen incidents, uh, and I just go and have fourteen cycles of this thing, and how it does?

**[24:26](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1466s)** So if you see on the left side, it was the first incident, right? So right now it has- 1.5 confidence and everything is critical. Every-- So basically, nothing is documented.

**[24:38](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1478s)** So everything is critical, high, uh, the data is missing. So I started giving answers to-- on the first incident, then I repeated for the same second and third and continuously for, like, 14 incidents.

**[24:49](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1489s)** But on the 14 incidents, it basically actually able to go to a confidence level of 4.4 because first it discovered on every incident, it got the list of answers for me, and also it documented everything for me.

**[25:03](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1503s)** So it gradually, from 1.4 to almost like five range of knowledge, uh, it improved. Uh, so if you look at the traditional way, in traditional way, what we do is we solve all the context problem, right?

**[25:16](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1516s)** We have to deal with it first, then I have to give it to agent. In this one, we are moving agent from a consumer to a knowledge manager. So you just don't consume from me.

**[25:26](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1526s)** I'm gonna tell you, but the whole knowledge management is also your job and you have to, uh, do it for me.

**[25:41](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1541s)** Okay. I think we can get back to the slides a bit. Okay. So what we have seen is, uh, we have-- I have run one cycle and also have s- shown w- how it, uh, look like when I run in like 15 or 16 different cycles, right?

**[25:58](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1558s)** But if you ha- want to do it manually, it would be really painful because [chuckles] I tried it after 15 cycles. Like, uh, nobody would like to actually sit with an agent and, uh, you know, you have an incident, but you won't be sit with your agent and keep actually asking questions and telling you about your problems, right?

**[26:14](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1574s)** So, uh, that is super painful. Uh, so but the thing is, we can automate this process. So this is where actually it's, it's really good and gets interesting. So here is the thing.

**[26:27](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1587s)** You all-- We already have all the work items, right? We have Jira, we have incidents, uh, we have, uh, customer support tickets like that. All those kind of a work items already there, right?

**[26:39](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1599s)** Sitting in the archive. So why can't we take, uh, them and actually use the framework, uh, and, uh, validate across your monolith database, run an automation, and see actually what is the state of your content actually right now?

**[27:02](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1622s)** Okay. Let me see. Let me show you how it looks like. So

**[27:07](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1627s)** rather than actually doing it manually, at a scale, if we do this approach, so how does it look like? So the demo that you're seeing is almost like everything is preset.

**[27:17](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1637s)** Uh, for example, I have the demo. I have like a platform operations agent and, uh, I'm saying, okay, these are the recent incidents. Let's say I have 20 recent past incidents I have, uh, like an MD file or a JSON file, right?

**[27:31](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1651s)** It has all the details of description of it, things and all, uh, comments and everything. And the rest of the files are your knowledge base. So it's, it's a file system, but you can also actually connect with the same way, the Confluence and things and all.

**[27:44](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1664s)** Just for a demo purpose, I'm just showing it as a flat files. Now, what I'm trying to do is, I'm gonna take all those incidents and validate each incident across my knowledge base and ask the agent, "Okay, tell me, uh, how much of the document is good, how much of the documentation is I can't trust it or

**[28:04](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1684s)** like old or outdated, and how much is actually missing, not documented as per these incidents?" So let me

**[28:13](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1693s)** run it. Okay, it will take some time. So it will take three steps actually. So one is, uh, it generates probes, which means a basic test it will write to actually test your knowledge.

**[28:25](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1705s)** Uh, then it will run those tests and then analyze the gaps actually.

**[28:36](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1716s)** Okay. It's a little bit hot in the room actually. [sighs]

**[28:47](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1727s)** Before identifying the gaps, it's just like a clever prompt, I imagine. [lip smack]

**[28:53](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1733s)** Uh, okay. For example, let's, let's say you have an incident called the notification service is not sending, uh, customer, uh, messages to,

**[29:03](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1743s)** uh, the SMS service, right? So the notification service then you mention that the agent sees, is there a documentation related to notification service?

**[29:11](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1751s)** Mm-hmm.

**[29:11](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1751s)** So it doesn't find, that means you never wrote a documentation on notification service. I do understand what is a customer, uh, SMSs things and all. The customer notification service when you mention, it's a gap because it's never documented.

**[29:24](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1764s)** Or it takes the customer notification service, goes to Confluence and sees like the documentation, how old it is. If it is, say, it's like, uh, it's like [REDACTED:age], it will tell you, "Look, I looked into it, it's like [REDACTED:age].

**[29:37](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1777s)** I don't know whether I need to trust this documentation or not," or like incomplete, uh, documentation. So if you see, it scored each incident it took it, and it looked at all the knowledge, uh, base that you have connected and have a consolidated list of like scoring of like, okay, partially the agents can handle, uh, the basic

**[29:58](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1798s)** edge cases of the incidents that you give, uh, because your knowledge base is not complete and it will show you how much of the tribal knowledge is missing. System information, business process, what are actually are missing from your, uh, uh, institutional knowledge when whatever is not documented.

**[30:14](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1814s)** Uh, these are the probes. And it will also identify, uh, what is critical and what is high. This is really important because let's say there is some kind of an, um, example of notification service which I mentioned, right?

**[30:34](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1834s)** It is repeatedly, uh, appearing in like 20 incidents and you don't have-

**[30:41](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1841s)** This is the first that you need, you need to fix as per your documentation. So, uh, it will also help us actually understand when you're, uh, uh, breaking down your, uh, knowledge base, you need to understand what is critical actually, what I need to focus on first, what makes value for me.

**[30:59](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1859s)** So we'll organize into critical, high, medium. So this is what, like, uh, I showed the flat files, but you can also connect it to the various data sources that we have.

**[31:15](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1875s)** So the step one is basically what it does is demand extraction. That means every incident, it will extract, uh, the checklist of information, what is missing.

**[31:26](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1886s)** On the second step is what it will consolidate everything what is missing. So it will create like systems and APIs and all, and how many are clean, how many are stale, uh, which is incomplete, what is entirely missing, uh, something is tribal.

**[31:42](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1902s)** Uh, those kind of a classification it will also do.

**[31:47](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1907s)** And it will create a Kanban board for you. So what happens is, so if you want to fix your institutional knowledge base, basically, you just, just like Jira tickets, we finish it.

**[31:56](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1916s)** We actually has to document these missing pieces and all. And the, the moment you started to-- So it also saves in the context lake, so it also has to build its own, uh, uh, knowledge base.

**[32:08](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1928s)** And you can see the performance. So once you're fixing those tickets on the Kanban, uh,

**[32:22](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1942s)** the institutional knowledge. So that how-- So what we've seen is, one is the approach, first of all, which means not the pull, push approach, but the pull approach, how to do it.

**[32:40](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1960s)** One cycle or multiple cycle, how it look like. But if you put it in a scale of automation, then how much valuable it, uh, would be. [object clattering]

**[32:55](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1975s)** Okay. Now, uh, uh, the important question is-

**[32:59](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1979s)** Let's have another mic on you. Sorry about this.

**[33:03](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1983s)** Sure.

**[33:04](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1984s)** Double mic. Yeah, it's cutting out a bit, so I'm just gonna put that one on as well.

**[33:09](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1989s)** Should I do a voiceover later, actually?

**[33:12](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1992s)** Can you hear? Working well.

**[33:13](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1993s)** I think you need to repeat that from, [laughing] from the beginning.

**[33:17](https://www.youtube.com/watch?v=_QAVExf_1uw&t=1997s)** I have the patience. Who has the patience for a second round? [laughs]

**[33:22](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2002s)** So the question is, so I was all, uh, all the time I was talking about, okay, it, uh, receives the context, we give the information, it will store it.

**[33:32](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2012s)** But the question is: Where does it actually store it? So I have a very opinionated opinion, uh, hear me out. Uh, I prefer, uh, it has to go to a GitHub repository, uh, because eventually somebody will actually come up with a, you know, 20 million seed funded, uh, SaaS solution for you.

**[33:49](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2029s)** Uh, but before that, I prefer, uh, to actually put it in GitHub as a repository. Why? Because if you look at it a scale, if you want to do this, there will be multiple agents, multiple teams actually contributing to the same knowledge base, and there will be conflicts and resolutions, right?

**[34:06](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2046s)** So the, uh, the easiest way to do is using GitHub because it actually comes with inbuilt, uh, uh, PR processes, uh, review processes, things and all. So if multiple domain expert are sitting and uploading the files or like agents are contributing to it, the most efficient way to manage is in a GitHub, something like a structure like

**[34:27](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2067s)** this. And the other advantage is also if you put it on GitHub, you can also publish it to Confluence later or like Slack la- uh, wherever you want to publish it to under the, uh, solution that you want to use.

**[34:39](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2079s)** Uh, so I prefer to have it on GitHub, but if you want to directly integrate it to Confluence and all, you can also and so do it.

**[34:47](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2087s)** Next is, uh, a meta-model. Uh, how many are aware of the word meta-model and the... Okay, maybe I can quickly show you how does it look like.

**[35:01](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2101s)** So meta-model is basically something like this, right? So, and, uh, how does your, uh, uh, domain actually structured around? Like, uh, is a business process or, uh, how it is related to systems?

**[35:14](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2114s)** How systems are related to, uh, an APIs? And how is this, uh, business jargon or like tech jargons are actually linked to which one? So these kind of a relationship, uh, meta-model is really important.

**[35:27](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2127s)** It's not necessary, uh, for the approach that I have proposed, but it's an add-on. And why, uh, you need to have this one is right now, think of it as like a map.

**[35:38](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2138s)** Right now, your agents doesn't have any map actually to navigate with your, uh, knowledge base. Basically, what you're doing is you're dumping like, uh, these many number of files, and it need to figure out which file I need to need, right?

**[35:49](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2149s)** But your file structure is actually a representation of your meta-model. It actually knows how to navigate. For example, let's say, can you fix this system? It will understand if I ch- make changes, which business processes will be affected and which APIs I need to change or like touch thing, these kind of things.

**[36:07](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2167s)** So it's also important to have a meta-model. If you have it,

**[36:12](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2172s)** uh, then it will produce more value. So I strongly prefer to have a meta-model along with this approach.

**[36:26](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2186s)** Okay. So the last part, uh, is what is the value it created? So, uh, there's a lot of slides that you have seen, a lot of demos that you've seen.

**[36:36](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2196s)** So personally, I need to also share like what is the value that I see when we, uh, I was using it or like, uh, the other people who I shared with already were using it, uh, came back with the feed- uh, feedback and told me.

**[36:48](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2208s)** Uh, first, the most valuable thing is Knowing the unknown. So what is never documented is something can be surfaced only by this approach actually. Uh, otherwise, you will just end up in, um, an endless Miro board of like, uh, putting tickets on, okay, this is missing, this is missing, I need to add it, I need to add

**[37:07](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2227s)** it, and, uh, keep on doing it. So this is the fastest and better way to discover, uh, with your previous work items and all, what is never documented, uh, things and all.

**[37:16](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2236s)** Uh, second is, uh, basically, I can now give work to agents rather than I do all those things. Like, uh, rather than I becom-- I give the agents all this information, let it manage my knowledge management.

**[37:32](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2252s)** I don't want to be the knowledge manager of it, so let, let it do it. So those are the two big values that I have seen. If you want to u-use it, I think like you will also see the-- those two as the most valuable.

**[37:44](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2264s)** Uh, but these are the other things, uh, what I seen.

**[37:51](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2271s)** Now, okay, so I also need to, uh, tell you like what is the, uh, drawbacks of also using it, right? First of all, if you are coming from a small team or like if you say like, "No, no, no, my documentation, my knowledge base is really good," I'm like super happy for you.

**[38:07](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2287s)** Uh, you are the lucky ones in this world right now with agents. Uh, for you, it might not be really relevant unless you have a very, uh, very complicated, uh, uh, documentation that you have.

**[38:20](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2300s)** Uh, second is, I already mentioned, the manual-- manually doing is, it's very painful. I don't prefer anyone to do it. If you want to just try it for testing purposes, you can also do it.

**[38:31](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2311s)** But, uh, automation is the most best way to actually use this one.

**[38:36](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2316s)** Uh, this is very early, this approach, so by tomorrow morning on YouTube, somebody would have already posted something differently, uh, better than me [chuckles]. So, uh, in the A-- uh, in the, uh, era of AI, nobody knows like, uh, how long a thesis or an approach or an app or product going to survive.

**[38:54](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2334s)** So for now, I see this is the best approach.

**[38:59](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2339s)** Okay, so the whole workshop, so we started with, uh, o-one pipeline, right, on the ROI. And so the demand-driven context actually sits between this monolith and also the retrieval layer actually.

**[39:15](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2355s)** And what it does is, uh, it actually helps you build curated context blocks for you. You can also think of it like a, uh, cache database that you have.

**[39:26](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2366s)** So every time your agent doesn't need to go and, you know, s-boil the ocean for, uh, fixing an issue, rather than if you have a good context block of information, most of the time, eighty percent of the time that can be usable.

**[39:39](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2379s)** Because what I also believe is, it's always the eighty/twenty percent rule. So twenty percent of your documentation is most useful, eighty percent is some corner cases you have to look into it.

**[39:50](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2390s)** So rather than giving hundred percent of, uh, things, you need to figure out what is my twenty percent of that, uh, that is super helpful for agent and have it like a cache database, uh, the context block of it using it.

**[40:02](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2402s)** And rest of it, you can leave it like, uh, links. So whenever agent feels I need more information, then only it can go and check the, the whole, uh, monolithical, uh, institutional knowledge.

**[40:15](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2415s)** Okay. So from here, what you can take from this workshop is three things. One, uh, I hope, uh, I makes-- I made sense of this approach. So, uh, there is a GitHub repo, uh, uh, which I detailed it out and also a starter guide on it one, if you want to go home and try with it, you

**[40:34](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2434s)** can, you can try it. Uh, you already have know how the framework works, so you want to go home and just remix the whole approach, you can do it and let me also know.

**[40:43](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2443s)** Uh, I'll leave this one and I'll join with you for contribution. Uh, you have a context ga-gap scanner that I showed you, which is live already with presets. Uh, I think I added like twenty dollars on it, so hit it as much as possible as well.

**[40:57](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2457s)** Two hundred, right? Okay. Okay. So after twenty dollars, so, uh, first come, first served [chuckles].

**[41:04](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2464s)** Uh, so all these three you can use, uh, you can take away from this workshop.

**[41:11](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2471s)** Okay. So because this is a workshop, so I also would like to

**[41:17](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2477s)** want you to try something. Uh, what you can try is three things. One is either, uh, if, if you say like, "You know what? I'm so, so tired already.

**[41:28](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2488s)** It's almost like four, uh, it's almost about to go for a party. I don't wanna do it." So you can just go to the context gap scanner. Uh, everything is a preset here.

**[41:37](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2497s)** You can just try it out, hit it, and see how it works. If you think it can be done better, let me know so that we can work together.

**[41:46](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2506s)** Uh, or otherwise, uh, let's say, "No, I've-- I'm very technical, I want to know how it works under the hood." Uh, this is a GitHub repository. Uh, it's, it's under, uh, maybe I'll just take this out.

**[42:05](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2525s)** Uh, this is a GitHub repository, and it has all the information. Uh, plus there is a starter guide also if you wanna, if you wanna try it out. But, uh, if you still feel like, "No, I want much more simpler,"

**[42:30](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2550s)** you can also try this one. So you don't need to do anything. Basically, take this prompt, uh, take one of your Jira ticket or incident that you have right now.

**[42:40](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2560s)** If you already built MCP servers, uh, or like, uh, any other kind of a things, you just use that, uh, prompt, give it to your agent, uh, uh, with the incident or a Jira ticket and ask it Uh, give me the quality of the knowledge base that I have as per this incident or, uh, Jira ticket in

**[42:59](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2579s)** this way, and see how man- how much of it comes in the red, which is never documented. So you can, you can try also the simple one.

**[43:09](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2589s)** I'll just leave it like this. Maybe you can take a picture. Maybe I can switch to the slide if any- any- anyone want to.

**[43:23](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2603s)** Cool.

**[43:29](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2609s)** So while there's time for the hands-on with scanner, yeah.

**[43:33](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2613s)** This is yours line. You can-

**[43:35](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2615s)** Yeah. So I see some drawbacks in this approach.

**[43:38](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2618s)** All right.

**[43:39](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2619s)** And I find it very interesting. So my f- my first question is, have you already used this way of working at scale? Or... Because we've seen mostly toy examples, right?

**[43:47](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2627s)** Yep, yep.

**[43:48](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2628s)** In your, uh, slides so far.

**[43:49](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2629s)** Uh, I used it, uh, not at a scale. Uh, I started a bit simpler because you also need to see what is the scope of it. Let's say I have an enterprise, and I try it an enterprise level, I can't do it because it's multiple domains things and all.

**[44:04](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2644s)** Even if I do it at domain level, I need to understand. I tried it at domain level. Then even at a domain level, there is so much of a domain expertise I need to fill it up and, uh, uh, fill those gaps.

**[44:16](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2656s)** So again, cut down into maybe what is the smallest team that I have and the smallest teams Jira tickets, the smallest teams incidents, and the teams Confluence page, uh, with a bit of a scope.

**[44:29](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2669s)** Then if I s- drill down the scope, then I feel like it's more, uh, fast, more useful.

**[44:35](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2675s)** Mm-hmm.

**[44:35](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2675s)** But if I do it at a bigger scope, what happens is not one person has the whole, uh, domain expertise. So basically it again becomes like, uh, somebody has to come and, uh, you know, five or six people has to sit down and, uh, start doing these things.

**[44:50](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2690s)** Yeah. I'm, I'm a bit concerned that this might, uh, denial of service attack your, your team members-

**[44:55](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2695s)** Mm-hmm

**[44:55](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2695s)** ... in a certain way because our LLMs are fine-tuned to, uh, keep eliciting information, to keep, uh, getting more information out of us to ask follow-up questions.

**[45:05](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2705s)** Uh-huh. Okay.

**[45:06](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2706s)** Um, so I think it will be hard on the engineers that have to do the question answering. Um, and secondly, the, the scanner is nice, but that still builds on, uh, the assumption that all of your team members and the rest of the enterprise-

**[45:18](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2718s)** Mm-hmm

**[45:19](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2719s)** ... are still using your enterprise IT, well, as planned, that they're actually filling in their tickets with all the details and-

**[45:26](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2726s)** Yep

**[45:26](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2726s)** ... et cetera. And I know from practice that it is most of the time not the case.

**[45:31](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2731s)** Uh, that is true. That is true. I agree with you. Uh, even if I go-- My, my assumption is also even if I go to a leadership to buy in, like, "Hey, can you give me a bandwidth?"

**[45:40](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2740s)** Or like, uh, you know, I need these people to actually sit and fix the context. I don't think right at this point of time nobody will do. But I think it will happen because, uh, slowly, I think we are slowly moving towards an agent managers where, uh, agents are becoming semi-autonomous or autonomous, and we manage them.

**[46:00](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2760s)** But at that certain point of time, somebody has to fix that knowledge because it's not gonna come from anywhere. You have to. So then the enterprise focus will shift towards the gap.

**[46:10](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2770s)** Uh, that's what I started saying. I don't think nobody is looking into the problem yet. Uh, everybody is very focused with agent, how good the agent is, how good the retrieval is, but how good the context is, uh, y- y- you're not solving.

**[46:26](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2786s)** It to-- I think like in, down the line in a year or so, I think people will realize the importance of it and, uh, the Kanban board will definitely come into reality actually very soon.

**[46:37](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2797s)** Thank you.

**[46:38](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2798s)** Yep. Thanks. Yep.

**[46:39](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2799s)** Yeah. I think actually building on the same points, I think when we look at large enterprise, actually the s- source of truth is not actually the documentation, it's actually the code.

**[46:48](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2808s)** Just wondering, have you applied it to the code base?

**[46:51](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2811s)** Um, I did. Uh, I also applied the code base, uh, but I got a mixed result when I, uh... So, so the-- here is the thing. What happened is when I only use code base, uh, it is particularly good, or when I only use Confluence or like textual data, uh, like, uh, uh, it gives good results.

**[47:11](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2831s)** But when I combine it, somehow actually, uh, it conflicts because it, it creates a theory out of the GitHub repository, but the same GitHub repository documentation is also on Confluence.

**[47:24](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2844s)** So there it gets a conflict of, okay, what is the source of truth? Code says this. Should I implement it this way as per the documentation? So then aga- again, I need to create an additional skill or rules like, okay, what is the ranking that you need to give?

**[47:37](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2857s)** If you see it in GitHub, that means that is the source of truth. Or if you see it-- If you don't see it, then you have to, uh, look the information in Confluence things and all.

**[47:48](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2868s)** But those are still... I'm trying to fix those things actually. So seeing the gaps and fix those things. But I definitely see, uh, that issue combining those two.

**[47:57](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2877s)** And the second question is, um, quite interestingly, has actually applied the same approach with skills. Because what we find out is actually like you have your, um, kind of like your, um, like the, the process starts like by running agents, which is bring in a context and identify the right skills that need to be used, right?

**[48:15](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2895s)** Mm-hmm.

**[48:15](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2895s)** Then you go do the task and you fail-

**[48:17](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2897s)** Mm-hmm

**[48:17](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2897s)** ... I think, right? The moment you fail, you identify what it you need to solve.

**[48:20](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2900s)** Mm-hmm.

**[48:21](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2901s)** You go back, you curate, you, you fix, and then you're fixing the knowledge kind of base. Once we find out actually if we go back and fix the skill-

**[48:30](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2910s)** Okay

**[48:31](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2911s)** ... that increments kind of the, the next iteration. Sorry. So I'm not sure if skill-- 'cause I saw you had some skill, but-

**[48:37](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2917s)** Yep

**[48:37](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2917s)** ... is skills part of the, uh, the iteration loop or how's it-

**[48:41](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2921s)** Uh, I think right now skill that I have built is static, but what you are more proposing, if I'm not wrong, it's like se- evolving skill, right? If the skill fails, it has to evolve, right.

**[48:51](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2931s)** Uh, I agree with you. I never tried it, but I think like it has to be, uh, like that because I'm also more concentrating on, um, how to do it at scale.

**[48:59](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2939s)** Uh, the reason is also Uh, I, I want, I want the context to be fixed before retrieval itself,

**[49:08](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2948s)** not during operational. So first, when I started with it, I, I started doing with when operational, which means, oh, I have a work item, I will assign to it, it will fail, then I'll start giving context and all.

**[49:20](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2960s)** But it takes a lot of time, it takes a lot of patience for me. So rather than doing it, you know what? I'm gonna fix the context, but before retrieval.

**[49:28](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2968s)** So if I can, uh, uh, uh, while I was, uh, answering her question, if you take a team, the, the context that you need to fix is very small.

**[49:37](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2977s)** So you can use a, uh, context gap scanner, uh, kind of a thing. And maybe if you're good, have a good domain expert, I think like couple of weeks you can actually fix your documentation.

**[49:49](https://www.youtube.com/watch?v=_QAVExf_1uw&t=2989s)** Not like 100%, at least like 60, 70, 80% of a good quality that you can al-already build it. So my proposal would always be don't do it at an operational level, uh, at an, a real-time level, but do it before retrieval, uh, itself.

**[50:04](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3004s)** That is much better than this approach. Uh, yep.

**[50:08](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3008s)** I, I have a question. The retrieval part, like, especially at scale, if you have a lot of documentation and that documentation sitting in a GitHub repo. You may have situations where you ask questions that may need, I don't know, like five or six different docs.

**[50:22](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3022s)** So you will have like LLM going there, reading all the docs. Like, this takes time for retrieval of information, and that takes a lot of context also for the-

**[50:33](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3033s)** Uh-

**[50:33](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3033s)** ... LLM to get the right information

**[50:35](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3035s)** ... right now, after Claude Code announced one million of, uh, tokens in the context window, I don't... No, I don't have any problem. So I calculated it. Uh, at an average, it's like, uh, 96K tokens, because I tried with different domains actually.

**[50:49](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3049s)** Per domain, I see like around 96K tokens, uh, if I consolidate everything like Confluence things and all. Uh, so easily fits in the context window actually. Uh, I tried to do some experimentation around, you know, a graph RAG, put them there, rather than just take all the files, use a graph RAG, understand the intent.

**[51:07](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3067s)** But for me, just putting the whole context right now in the window, uh, gives you more results than actually doing, uh, uh, RAG. Unless you have a very big, uh, almost around a million tokens of a context that you want to fit in, maybe then you have to use a bit more, uh, retrieval mechanisms between it.

**[51:28](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3088s)** But otherwise, I think like, uh, it should be fine.

**[51:32](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3092s)** I, I have a question. Uh, I opened your paper, and could you explain this graph, like, uh, comparison between different techniques like domain knowledge, strategy knowledge, axis, um...

**[51:47](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3107s)** Uh, which one? Yep, sure.

**[51:49](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3109s)** This one.

**[51:51](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3111s)** Okay. So, uh, I also did the citations from other papers.

**[51:55](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3115s)** Okay.

**[51:55](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3115s)** Uh, so not directly related, but, uh, you have the paper of ACE, uh, uh, which is also, uh, does a similar thing. So, uh, but ACE is not exactly into, uh,

**[52:10](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3130s)** uh, how do you say, uh, discovery and curation actually. Uh, if I remember it correctly, uh, maybe I need to refresh my memory.

**[52:18](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3138s)** What do you, what do you mean between, uh... The difference between domain knowledge and strategy knowledge in here?

**[52:24](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3144s)** Okay. So s-strategic knowledge... Okay, so what ACE and all, uh, are doing is, when you are trying to have a conversation with, uh, AI, uh, you can see in the Claude Code and all, it updates its, uh, memory or like the relationship with you or things like that, right?

**[52:42](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3162s)** Mm-hmm.

**[52:42](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3162s)** So, and also from the chat history, it understands what is the most important context I need to remember, those kind of things. So when you are in communication with it, that operational conversations with AI improvement, they propose.

**[52:55](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3175s)** So what I, I, um, my proposal is not based upon your conversation with an AI, but rather your domain knowledge which is documented actually.

**[53:08](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3188s)** Mm-hmm. Okay.

**[53:10](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3190s)** Uh, somebody else has a question. Sorry.

**[53:14](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3194s)** Um, when, uh, relating to remote knowledge, uh, things on Confluence-

**[53:17](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3197s)** Mm-hmm

**[53:18](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3198s)** ... and other stuff, um, how do you ensure that your agent only points to the updated or like the, the, the relevant documentation as-

**[53:28](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3208s)** O-

**[53:28](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3208s)** ... because in your local file system, you, you have tags like outdated-

**[53:31](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3211s)** Mm-hmm

**[53:31](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3211s)** ... or piece of that, but remotely that's harder to tag, I guess. Right? So...

**[53:35](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3215s)** Okay. So when I wrote a pipeline for extracting from Confluence, it also allows actually to give you a date and also last updated, who created kind of an analytics on, on the space.

**[53:45](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3225s)** So you can use it, uh, to actually put a threshold of like, okay, on this particular date, w-whatever is, is old, consider it as an outdated one. And let me know.

**[53:56](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3236s)** Don't just consider it as an outdated one. You let me know, because sometimes the document can be stale for so long, but it could be an important document actually.

**[54:04](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3244s)** So it lets you know, but not like take decisions actually right now on this one. So you decide, uh, which one is stale and which one is not.

**[54:11](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3251s)** You, you don't have like an intermediate layer where you... In the repo you store this is still available.

**[54:17](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3257s)** Okay. So, uh, when it is curating the context, uh, also it updates with the, uh, date and also the state of the document, like stale, active, and clean. So it also looks into, okay, this is stale, I know I'm not gonna touch it, and I'll just go to just look for any other new other documents are there,

**[54:33](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3273s)** uh, in this one.

**[54:34](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3274s)** Great. Thanks.

**[54:36](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3276s)** Uh, did you think about, uh, how to manage access or permissions later to this knowledge? Like if you have some-

**[54:42](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3282s)** Mm-hmm

**[54:42](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3282s)** ... knowledge in the company that's sensitive and on- and only specific people can get access to it. Because currently I guess you just have all the knowledge and everything is accessible, but, uh...

**[54:50](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3290s)** Okay. So because it's not a product or a SaaS solution, it's just basically GitHub- For me right now, permissions and things are not difficult to implement because GitHub, uh, out of the box gives me who I can give the permission to as GitHub, who can have write, read access things and all, who can merge, uh, those things

**[55:09](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3309s)** and all. But in case if it evolves into a product, and for example, context, uh, gap scanner as a product, and I want you to test it because the, the reason why I was using presets, uh, for this, uh, workshop, not actually asking you to upload the files is because I don't want to take your IP data

**[55:25](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3325s)** on this one, right? So unless it becomes a product, you don't have any problem, uh, GitHub and all. But if you have a SaaS solution for this one, uh, then it's between how the SaaS solution will manage it ri- right now.

**[55:39](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3339s)** But the approach has nothing to do with the, uh, access things and all. How you implement those access on, on the knowledge base is up, up to you.

**[55:48](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3348s)** You have a question.

**[55:50](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3350s)** Yes. So this is of course about documentation, but did you give any consideration about using it on some like central tooling that a company would use? Like let's say that you have a platform team and you have a CLI that the different teams are using-

**[56:05](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3365s)** Mm-hmm

**[56:05](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3365s)** ... and so now it's used by different agents, right?

**[56:08](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3368s)** Okay.

**[56:08](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3368s)** And so the agents can also be like, "Well, this action is available for a resource, but I don't want to do five hundred calls just because I have a list of five hundred resource."

**[56:16](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3376s)** Okay.

**[56:16](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3376s)** It would be nice if the tool could do that. Uh, I don't know if, if you've given any consideration to this.

**[56:21](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3381s)** Uh, I think that is how it has to work. Uh, in an organization, you need to have a central solution for it. Uh, but how you want to do the solution is up to the organization.

**[56:31](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3391s)** For example, we are doing agile, right? So agile can do by Scrum, Kanban, or like Lean or something, and also you can do different apps to do it. The, the process is the same, but how you do it, which method you will choose, and which app that will you choose in your organization is different.

**[56:47](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3407s)** In the same way, what we have discussed is the approach. If you want to put it in the organization, you can use the approach, and you do-- you can do it in whichever way you want.

**[56:59](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3419s)** My point is more like, so with this you can identify gaps in your documentation-

**[57:02](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3422s)** Uh-huh

**[57:03](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3423s)** ... right? Could you use it to identify gaps on your tooling, so to say?

**[57:09](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3429s)** Okay. Uh, when you say tooling, it's the agentic-

**[57:12](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3432s)** Internal tools that, I don't know, maybe a team is building for the rest of the company.

**[57:17](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3437s)** Just infrastructure in general, right?

**[57:18](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3438s)** Maybe, yeah.

**[57:20](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3440s)** Uh, can you give me an example of, uh, like, uh, how it could-

**[57:23](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3443s)** Let's say that, uh, I don't know, you build some sort of abstraction on top of Kubernetes.

**[57:27](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3447s)** Uh-huh. Okay.

**[57:28](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3448s)** You don't want your developers to necessarily know what to do with that.

**[57:31](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3451s)** Okay.

**[57:31](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3451s)** And then you have a different CLI, or you, you have something, right? Um, but then like I say, I don't know, maybe you thought that they would list one of your custom applications or corporate applications-

**[57:43](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3463s)** Mm-hmm

**[57:43](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3463s)** ... one by one, but a team has grown into using more of that, and suddenly they have a lot, and they don't want to do that many calls, or perhaps even the agent is like, "Well, this is inefficient.

**[57:53](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3473s)** I would like this internal tool to work in a different way."

**[57:56](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3476s)** Okay.

**[57:57](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3477s)** And, and in that way, you would identify like gap in the tool or, or a performance improvement, kind of like these tasks for documentation.

**[58:04](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3484s)** Could be extended actually.

**[58:06](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3486s)** Mm.

**[58:07](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3487s)** So, uh, because, uh, we have seen the business processes also, right? So it can also document business process. Well, business process is nothing but how, uh, the process in the application it actually runs and does things, right?

**[58:19](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3499s)** So you can extend it to also find out the gaps in the business process or like how it works. It could be an extension to it.

**[58:26](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3506s)** Yeah. Okay. Yeah. Thank you.

**[58:29](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3509s)** How would you ensure that maintenance won't kill you?

**[58:33](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3513s)** Uh, sorry?

**[58:34](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3514s)** How would you ensure that maintenance won't kill you? Because the knowledge, the knowledge of a company changes with time.

**[58:41](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3521s)** Yeah.

**[58:41](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3521s)** So if the answer for a question today is B, tomorrow B1, on Friday it could be C, right?

**[58:48](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3528s)** Mm-hmm.

**[58:49](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3529s)** You have to-- at C, you have, you, you have to identify B1 and B and overwrite them. If it's stored as text, that's a problem.

**[58:59](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3539s)** Okay. So, uh, when I showed the context gap scanner, you also saw like an indicator of duplication, right? So if today you have a document, tomorrow you have version two point zero and something else, actually, it will find out the same information is having in three different...

**[59:15](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3555s)** It al- it also will find it. If you have only one, it is changed, it will take the latest updated one, because as a human, you changed it. So it will take it as a source of truth, right?

**[59:25](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3565s)** But if you have three versions of the same document, that's a duplication, and it will flag it as duplicate.

**[59:33](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3573s)** Right. But it, it's a search problem. How, how do you ensure it, it performs well? Let's say you have a document of one hundred thousand words.

**[59:42](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3582s)** Uh-huh.

**[59:43](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3583s)** You just say you just change a, a word like, uh, passport, let's say. It won't be there, but for example, right, it has changed.

**[59:49](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3589s)** Okay.

**[59:50](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3590s)** So you have to find the specific word, compare those three, in three documents-

**[59:56](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3596s)** Mm-hmm

**[59:56](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3596s)** ... check them and re-replace them, sort of, right? How it's feasible. Which tools would you use ma- to ensure it will, it will, it will not kill you cost-wise?

**[1:00:08](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3608s)** Um, I didn't quite get your question, actually. Uh, is it like the token usage you're worried about? Like, uh, the, that many tokens that we used? Uh, how, how is-- what is the cost saving, uh-

**[1:00:20](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3620s)** Yeah. Uh, uh, precisely. It, it, it will, it will grow-

**[1:00:24](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3624s)** Mm-hmm

**[1:00:24](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3624s)** ... presumably be, be big. And if there are a lot of changes, you would have to maintain, ma-maintain that whole database, right? So it has to be-

**[1:00:31](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3631s)** Mm, okay

**[1:00:32](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3632s)** ... some sort of structure. I don't know, maybe Graph or Ivy-

**[1:00:35](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3635s)** Okay

**[1:00:35](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3635s)** ... or whatever, right? Um, my question is, well, 'cause what you presented is sort of a happy path where you have a gap-

**[1:00:45](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3645s)** Mm-hmm

**[1:00:45](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3645s)** ... you fill it, and then you reuse it. But in a while, you will have a bigger problem where you pretend to have that gap filled, but actually it doesn't contain up-to-date information

**[1:00:59](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3659s)** and contains wrong information, right? So you want to prevent that

**[1:01:03](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3663s)** Ah, okay. Okay. Uh, so it can flag as per when it is created or the last updated. You can set such kind of a filters. But let's say you have a latest document which has a wrong information,

**[1:01:19](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3679s)** right?

**[1:01:19](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3679s)** But you don't know that, right?

**[1:01:20](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3680s)** No, that, that's true. Uh, but as, for example, as a human being, right? So you go and look into documentation. You told somebody to look into documentation, and the person looked into the documentation, and as per the documentation, this is being implemented in this way.

**[1:01:33](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3693s)** The person will do it, right? It's not an agent or a human issue.

**[1:01:36](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3696s)** But that's way too late, right? I mean-

**[1:01:38](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3698s)** Okay

**[1:01:38](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3698s)** ... you solved one ticket, one Jira ticket-

**[1:01:40](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3700s)** Mm-hmm

**[1:01:40](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3700s)** ... and the agent is trying to solve the second one. The assumption is the knowledge is pristine.

**[1:01:46](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3706s)** Okay.

**[1:01:46](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3706s)** So it's solving it, but the solution is wrong. So that's too late, right?

**[1:01:52](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3712s)** Okay.

**[1:01:52](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3712s)** So you say there is a scanner. Fine. Do you run it daily? How much will it cost you?

**[1:01:58](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3718s)** You, you, you can have another process spawned that would try to see, like, last updated-

**[1:02:03](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3723s)** Yeah

**[1:02:04](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3724s)** ... uh, try to see on some cadence, try to run a process that will up-update the knowledge.

**[1:02:08](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3728s)** Fantastic. How much will it cost you? Yeah.

**[1:02:11](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3731s)** Uh, for ex- for example, uh... Sorry, you were saying?

**[1:02:14](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3734s)** Less than, than doing s- more meetings, uh, every day to onboard someone or-

**[1:02:19](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3739s)** How, how-

**[1:02:20](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3740s)** ... update the knowledge

**[1:02:20](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3740s)** ... that's a strong claim.

**[1:02:22](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3742s)** But I don't think it will cost that much as is-

**[1:02:24](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3744s)** It's one premise of AI.

**[1:02:25](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3745s)** Yep. As I said, like, uh, when I tested it, uh, there is none of the domains which cross more than 100K tokens actually. So I don't think we will, for example, context gap scanner, right?

**[1:02:37](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3757s)** You-- I don't think, like, you have to do it, like, on a daily basis or anything. Even if you run daily basis, like, 100K tokens and do one scan.

**[1:02:46](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3766s)** For example, right, if you try to start hitting all of them, uh, all of you, the context gap scanner, I think you can't even burn, like, one, $1. I think so, if I'm not wrong.

**[1:02:56](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3776s)** It, it already had like... Oh, you're ready. Okay. Uh, okay. I'll, I'll cancel the subscription now. [laughs]

**[1:03:03](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3783s)** But I-

**[1:03:03](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3783s)** Because then I go back and depend two things. One is the complexity of organization you're trying to solve. Like a good example, like say airline-

**[1:03:10](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3790s)** Mm-hmm

**[1:03:11](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3791s)** ... industry. We're talking about like hundreds if not thousands of like repository system documentation third parties. So I agree with you. If you're in a s-specific domain-

**[1:03:20](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3800s)** Mm-hmm

**[1:03:20](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3800s)** ... solvable. The moment you scale, you will have to solve this, uh, cost question.

**[1:03:24](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3804s)** Okay.

**[1:03:25](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3805s)** Which is, which is gonna be depend also how fast the, um... To, to his point, like how fast the, the, the data change-

**[1:03:32](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3812s)** Mm-hmm

**[1:03:32](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3812s)** ... which I think most of the time not that much. So the moment you get to like 80%, ninety percent, you just continue kind of evolving the-

**[1:03:38](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3818s)** Yep

**[1:03:38](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3818s)** ... last one. Uh, I see it's different use case, different use case.

**[1:03:42](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3822s)** Yep, use case by use case. Yep. Yeah. Uh, any other questions?

**[1:03:46](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3826s)** Yeah. I was curious, so I, I ran the scanner for like finances domain, right?

**[1:03:50](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3830s)** Okay.

**[1:03:51](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3831s)** It has a bunch of recommendations. How do I know that that's enough?

**[1:03:56](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3836s)** Uh-

**[1:03:56](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3836s)** It actually makes it even better.

**[1:03:58](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3838s)** It, it-

**[1:03:58](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3838s)** How did you assess that?

**[1:04:00](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3840s)** It actually tries to detail out as much as possible. Right now, I haven't actually exposed everything what it did just for the UI purpose. Uh, but the, all the per ticket, what it actually found, like, uh, it writes like 100 or like 150 lines of, uh, Markdown files and save it somewhere.

**[1:04:18](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3858s)** So, uh, that gives you more details in case if you want to know actually. So for, for the demo, I just put the, you know, nice UX stuff on, on top of it, but you also have a detailed information at, uh, test.

**[1:04:31](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3871s)** Anyone else has any questions?

**[1:04:33](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3873s)** Can I have another one?

**[1:04:34](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3874s)** Yeah, sure. Go on.

**[1:04:35](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3875s)** Right. So you-

**[1:04:36](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3876s)** Easy one, huh? [laughs] At least try. [laughs]

**[1:04:41](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3881s)** Yeah. You had a chart where claims or red line, that's forty percent-

**[1:04:46](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3886s)** Yeah

**[1:04:46](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3886s)** ... that's the gap, right? And if I got the presentation right, your claim is with a finite amount of Jira tickets you can fill that gap.

**[1:04:56](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3896s)** Not just-

**[1:04:57](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3897s)** You said a couple of weeks, right? Couple of weeks and you will have filled that knowledge base.

**[1:05:01](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3901s)** Not fill the gaps, uh, but discover. But if you scope down to a team, uh, within weeks you can do it.

**[1:05:08](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3908s)** Right. Because, I mean, if you wouldn't fill it and would have to keep asking those questions, then solution doesn't make sense, right? So at some point you have the knowledge base that's created, available, and delivered by-

**[1:05:21](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3921s)** Yeah. So you do it one time, uh, first of all, or like m-multiple times at first. See the whole picture first of all. What is the state of your knowledge base?

**[1:05:31](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3931s)** First, fix it, uh, at that level. Then you go into operations, right? You still can actually, uh, also-

**[1:05:37](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3937s)** Sure. Having the-

**[1:05:38](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3938s)** You, you can still continue doing it, uh, with the agent, with skills.

**[1:05:42](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3942s)** But at some point you will, you will, you will kind of squeeze that, that forty percent gap, right?

**[1:05:46](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3946s)** Yep.

**[1:05:46](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3946s)** And, um, I think the same process of kind of providing that knowledge, because that knowledge you say is in people's heads, right?

**[1:05:55](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3955s)** Uh-huh.

**[1:05:56](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3956s)** It's not documented.

**[1:05:56](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3956s)** Oh, okay. Yeah, yeah.

**[1:05:57](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3957s)** That filling happens pretty frequently when a new member joins the organization.

**[1:06:03](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3963s)** Mm-hmm.

**[1:06:03](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3963s)** So wouldn't a replacement that be just get Zoom calls, transcribe them, and use them as a source, assuming all the calls or all the knowledge transfers or maybe introductions happen over Zoom?

**[1:06:19](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3979s)** Mm.

**[1:06:20](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3980s)** Or Teams or whatever the communication. Like if there's a new member joining-

**[1:06:24](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3984s)** Mm-hmm

**[1:06:24](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3984s)** ... asking questions and you have access to that-

**[1:06:27](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3987s)** You also have access to Zoom also

**[1:06:29](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3989s)** ... that's also a solution.

**[1:06:31](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3991s)** Okay. So you mean like, uh, you can also give all the transcripts rather than, uh, uh, doing the cycle, you mean?

**[1:06:38](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3998s)** Yeah.

**[1:06:38](https://www.youtube.com/watch?v=_QAVExf_1uw&t=3998s)** Uh, that can also be done, uh, if you're only have the... All the time you have a discussion in the meeting, everything is documented in meetings transcript itself. But I don't think like that's the same case for everyone at least.

**[1:06:51](https://www.youtube.com/watch?v=_QAVExf_1uw&t=4011s)** Uh, uh, for-

**[1:06:53](https://www.youtube.com/watch?v=_QAVExf_1uw&t=4013s)** Sure. But that should be easier to solve, right? If, if, if... 'Cause if I come across a Jira ticket that I don't know or I'm unsure about, I will call someone or chat with someone.

**[1:07:04](https://www.youtube.com/watch?v=_QAVExf_1uw&t=4024s)** I think the amount of time people spending in Teams-

**[1:07:07](https://www.youtube.com/watch?v=_QAVExf_1uw&t=4027s)** Absolutely

**[1:07:07](https://www.youtube.com/watch?v=_QAVExf_1uw&t=4027s)** ... if you do use the transcripts, actually, those are the ones actually who, which, uh, have more tokens actually. There are so many useless meetings, uh, s- that transcripts actually, uh-

**[1:07:20](https://www.youtube.com/watch?v=_QAVExf_1uw&t=4040s)** Totally agree. But the compression happens only once, and then that's part of the database.

**[1:07:25](https://www.youtube.com/watch?v=_QAVExf_1uw&t=4045s)** Could be. Uh, again, it depends upon institution to institution, right? So are you like more into meetings, have solving problems within the conversations, and those conversation has the data?

**[1:07:35](https://www.youtube.com/watch?v=_QAVExf_1uw&t=4055s)** Or like your Confluence or things has the data. If you have it, use th-those transcripts as your kn- knowledge base. And the, at the same time, like, yeah, the compression actually, that works actually.

**[1:07:44](https://www.youtube.com/watch?v=_QAVExf_1uw&t=4064s)** That, that is more useful. Yep. Anyone else? Any questions? No. All good.

**[1:07:54](https://www.youtube.com/watch?v=_QAVExf_1uw&t=4074s)** Uh, then, uh, thank you so much, uh, for attending the session. [upbeat music]
