---
title: "Context Graphs for Explainable, Decision-Aware AI Agents — Andreas Kollegger & Zaid Zaim, Neo4j"
video_id: "abvQEhvRI_c"
url: "https://www.youtube.com/watch?v=abvQEhvRI_c"
upload_date: "2026-05-28"
date_precision: "exact"
duration: "16:39"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2972
---

# Context Graphs for Explainable, Decision-Aware AI Agents — Andreas Kollegger & Zaid Zaim, Neo4j

[Watch on YouTube](https://www.youtube.com/watch?v=abvQEhvRI_c) · uploaded 2026-05-28 · 16:39 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/abvQEhvRI_c-context-graphs-explainable-decision-aware-ai))

## Transcript

**[00:00](https://www.youtube.com/watch?v=abvQEhvRI_c&t=0s)** [upbeat music] Hello.

**[00:15](https://www.youtube.com/watch?v=abvQEhvRI_c&t=15s)** Good evening, developers.

**[00:18](https://www.youtube.com/watch?v=abvQEhvRI_c&t=18s)** Good evening.

**[00:18](https://www.youtube.com/watch?v=abvQEhvRI_c&t=18s)** How is everyone doing?

**[00:20](https://www.youtube.com/watch?v=abvQEhvRI_c&t=20s)** Good.

**[00:20](https://www.youtube.com/watch?v=abvQEhvRI_c&t=20s)** Welcome to AI Engineer, and welcome to the Neo4j, uh, Context Graph session number two. Excited to be here together with my peer, uh, ABK, to cha- share with you more about context graphs, how they can help AI a- agents to become, uh, more decision-aware.

**[00:38](https://www.youtube.com/watch?v=abvQEhvRI_c&t=38s)** So, um, one of the big challenges, uh, that we are trying to solve these days in the AI era is basically, um, using knowledge graphs to unlock AI, where we want to use graphs to fill the gap of knowledge, give, give AI agents the right tools, and en- enrich them with the right, uh, con- um, content,

**[01:03](https://www.youtube.com/watch?v=abvQEhvRI_c&t=63s)** uh, to do. To, to, uh, to, to solve certain, uh, challenges. So we all know that AI agents are really good in, in language, reasoning, and creativity, but we want to miss, uh, or fill the, the, the missing puzzle piece of, of knowledge and, um, um, for, for the agents.

**[01:30](https://www.youtube.com/watch?v=abvQEhvRI_c&t=90s)** So... And big, um, topic we have been-- we also saw before at Steve's talk is, is memory. So, uh, to, um... We talk about different types of memory, so short-term, long-term, and reasoning memory.

**[01:45](https://www.youtube.com/watch?v=abvQEhvRI_c&t=105s)** So in a short-term memory, we, um, we try to, to understand and capture the, um, the, the conversations that a user had with, with a AI agent. And in a long-term, uh, memory, uh, we, we capture more, um, contextual, uh, knowledge, in this case, um, things around or- organizations, uh, people,

**[02:10](https://www.youtube.com/watch?v=abvQEhvRI_c&t=130s)** and things, basically. So, uh, that really give us more the generalized overview of, um, um, of the, of the context. And of course, we need here reasoning, helping basically the AI to, to, to, to make the right decisions to, um, achieve a certain task.

**[02:30](https://www.youtube.com/watch?v=abvQEhvRI_c&t=150s)** We saw also that, uh, at the, um...

**[02:36](https://www.youtube.com/watch?v=abvQEhvRI_c&t=156s)** The, the-- For, for the background of this, we need, uh, we, we need a graph. So, um, a graph basically is made out of nodes, uh, and relationships to basically help, um, help you understand the deep and complex, uh, relations and connections between different type of data.

**[02:55](https://www.youtube.com/watch?v=abvQEhvRI_c&t=175s)** So the big question is now why context graphs? So we also have been talking also lately a lot about context engineering, and now basically the big ask again, why, uh, context graphs?

**[03:08](https://www.youtube.com/watch?v=abvQEhvRI_c&t=188s)** So basically, we are still within the sphere of context engineering when we talk about context graph, but context graph is really the shift of having, um, AI agents that already are very good in, in providing knowledge, um, to, uh, to their users, having the right tools and content and context.

**[03:28](https://www.youtube.com/watch?v=abvQEhvRI_c&t=208s)** But with context graphs, we would really like to, um, provide additionally to the knowledge, um, the right rules and policies, um, to the agents to help basically them become more capable to, to, to, to driv- uh, to drive, um, uh, decisions.

**[03:48](https://www.youtube.com/watch?v=abvQEhvRI_c&t=228s)** So not only, only knowledge, but also, um, decisions. So that's why we're moving not only, okay, how an agent or what an agent can do, but also now we want to really capture within a context graph the missing why.

**[04:02](https://www.youtube.com/watch?v=abvQEhvRI_c&t=242s)** So why an agent needs to do something, and this is something we capture with data that focuses on policies and rules.

**[04:14](https://www.youtube.com/watch?v=abvQEhvRI_c&t=254s)** So, uh, when we talk about Neo4j, um, we say also that, uh, graphs are everywhere. So this is a basic, uh, replica of an organization. Um, each organization is basically also reflected here from finance, uh, or department of an organization, from finance to product to suppliers, and so on and so forth.

**[04:35](https://www.youtube.com/watch?v=abvQEhvRI_c&t=275s)** We saw also a good example by Steve before on, um, on financial services. So, um, if someone is ba-- is eligible to, to get a certain amount of money here, so yes or no.

**[04:47](https://www.youtube.com/watch?v=abvQEhvRI_c&t=287s)** So we, um, part of this chapter, we are really going deeper with our customers, uh, and, and verticals to understand their needs and basically how we can help them solve the why question and help them drive better, better agents that can, can be more decision, um, decision-aware.

**[05:07](https://www.youtube.com/watch?v=abvQEhvRI_c&t=307s)** Um, this is also, uh, how a memory graph, uh, would look like. So if we want to, to, um, an agent to also drive the right decisions, we need to also, um, give them memory capabilities.

**[05:23](https://www.youtube.com/watch?v=abvQEhvRI_c&t=323s)** So this is a quick overview how the memory graph would look like. In green, we see the short-term memory, so we are capturing again the, the, the conversations, the, the state history.

**[05:34](https://www.youtube.com/watch?v=abvQEhvRI_c&t=334s)** And then in long-term memory is more like, uh, the generalized overview of, of organizations, people. Um, and then most importantly, also the, the reasoning. So why an AI agent should, should, um, um, do a certain task based on, on, on predefined policies and rules.

**[05:56](https://www.youtube.com/watch?v=abvQEhvRI_c&t=356s)** So, and behind, behind this story is always, uh, our, let's say, the foundation, if we would like to build agentic GraphRAG applications. Um, we always have the, uh- The AI agent, uh, where the user sends, uh, first a u- a query.

**[06:15](https://www.youtube.com/watch?v=abvQEhvRI_c&t=375s)** Um, we-- the agent looks for this knowledge, uh, or for this, um, topic if it's available in its, uh, knowledge source. If not, we, uh, jump to the graph database.

**[06:26](https://www.youtube.com/watch?v=abvQEhvRI_c&t=386s)** We have a certain, um, set of tools like Text to Cypher that translates text, human, human text to our, uh, query language, and then we tra- uh, we, yeah, uh, traverse the, the graph on the right content and hopefully coming back to the user with more, uh, reliable and qualitative content.

**[06:48](https://www.youtube.com/watch?v=abvQEhvRI_c&t=408s)** So, uh, Abhik, you have been building, um, a decision framework in the last couple of days. Let's have a look on that.

**[06:55](https://www.youtube.com/watch?v=abvQEhvRI_c&t=415s)** Sure. Thank you, Zaid.

**[06:56](https://www.youtube.com/watch?v=abvQEhvRI_c&t=416s)** Thank you, Abhik.

**[06:57](https://www.youtube.com/watch?v=abvQEhvRI_c&t=417s)** So we've been hearing a lot about, like, what does the data model look like for how do you store memories? And we're talking about context graphs, and it's all about decision-making.

**[07:06](https://www.youtube.com/watch?v=abvQEhvRI_c&t=426s)** Why do we really care about decision-making? And maybe you noticed the awesome animation. How many people have a claw? Claw owners, some of you. Some of us have claws these days, right?

**[07:16](https://www.youtube.com/watch?v=abvQEhvRI_c&t=436s)** At least you've heard about claws. What's awesome about OpenClaw and all the dif- different claws is they really exaggerate the need for good decision-making, where decision-making is basically when you run into a p-point in the workflow or the life of the agent where it has to do something that it doesn't have in its setup.

**[07:34](https://www.youtube.com/watch?v=abvQEhvRI_c&t=454s)** You haven't given it instructions about what to do in a certain circumstance. Autonomous agents run into this all the time. If you just let them off and go and do stuff for free, give them a credit card, give them access to your Amazon account and say, "Hey, keep my stock f-for completely-- my, my fridge stocked with, like,

**[07:50](https://www.youtube.com/watch?v=abvQEhvRI_c&t=470s)** Red Bull at all times." Okay. If they notice that you need some Red Bull, they're gonna go order some Red Bull. They may not know, like, "Oh yeah, I should order Red Bull unless the rent is coming up, and I don't have enough money for rent."

**[08:02](https://www.youtube.com/watch?v=abvQEhvRI_c&t=482s)** You may not have anticipated that. You can go and fix that with some prompt engineering and keep improving the instructions for the agent. But really there's a meta problem, which is: how do you make good decisions?

**[08:12](https://www.youtube.com/watch?v=abvQEhvRI_c&t=492s)** I'm gonna talk through, given if you have some memory, if you have a graph around, you've got an agent running, what does an agentic workflow look like for actually making good decisions?

**[08:23](https://www.youtube.com/watch?v=abvQEhvRI_c&t=503s)** Because the crab wants help. Help the poor crab.

**[08:28](https://www.youtube.com/watch?v=abvQEhvRI_c&t=508s)** Okay. And actually, it's even worse, of course, if you've gone down this path at all. You start with maybe one agent that's running. That becomes multiple agents that have specialized tasks.

**[08:36](https://www.youtube.com/watch?v=abvQEhvRI_c&t=516s)** They're all off doing things. They all have to collaborate together. They all have to be self-aware of each other and themselves. The problem gets worse and worse at scale.

**[08:45](https://www.youtube.com/watch?v=abvQEhvRI_c&t=525s)** So you need an, a thoughtful framework for how to make decisions. If you have friends who are in MBAs that, that went through some business school, perhaps here in the Judge Business School in, in the UK, they probably have entire courses on how to make good decisions.

**[08:59](https://www.youtube.com/watch?v=abvQEhvRI_c&t=539s)** I'm gonna talk through a framework that you can give to an agent. You can implement yourself and your choice of framework, whether it's LangGraph or if you just wanna write some skills, you can give that a try as well.

**[09:08](https://www.youtube.com/watch?v=abvQEhvRI_c&t=548s)** But this overall workflow is just how you make decisions generally as a human. And as we know for much of the engineering we do these days, transferring our implicit understanding about how to do things in an explicit way to the agents is what helps agents do their job really well.

**[09:24](https://www.youtube.com/watch?v=abvQEhvRI_c&t=564s)** So given a context graph, given some memory, here's a workflow for actually making good decisions. Okay. Starts at the top with just framing the problem, basically. It's the local context that matters.

**[09:35](https://www.youtube.com/watch?v=abvQEhvRI_c&t=575s)** And for the local context, there's how did you get here in the first place? That's the, the causality of the second one, actually. I would probably lead with that.

**[09:44](https://www.youtube.com/watch?v=abvQEhvRI_c&t=584s)** You went through some reasoning chain, you went through some actions, and suddenly you're at a point where, like, you have some amount of uncertainty, and rather than just making a choice about what to do next, you're like, "Hang on, let me go into this sub-process, which is decision-making, and figure out what to do."

**[09:57](https://www.youtube.com/watch?v=abvQEhvRI_c&t=597s)** You've got an objective in mind, something you wanna get out of that process. And the example we had before for finance was, like, actually instigated by somebody who wants to increase their loan or something like that.

**[10:06](https://www.youtube.com/watch?v=abvQEhvRI_c&t=606s)** Fine. Could be that, could be ordering Red Bull, whatever the decision might be. An objective, the causality that led to having that objective be a thing you wanna resolve, and then there's an environment within which that's actually operating, that's purchasing, that's actually perhaps medical decision-making, guidance in that realm.

**[10:24](https://www.youtube.com/watch?v=abvQEhvRI_c&t=624s)** So it goes from, "Hey, can I order Red Bull?" to, "There's a life at stake." Those are very different environments, but those environments matter for, like, what kinds of decisions you end up making.

**[10:34](https://www.youtube.com/watch?v=abvQEhvRI_c&t=634s)** That's the kind of thing that we understand because we experience these things. You have to tell the agent these things so that they understand it as well.

**[10:42](https://www.youtube.com/watch?v=abvQEhvRI_c&t=642s)** Once you've got the framing, that feeds into a larger context, which is the global context around what did you do before in this situation? That's always a good idea.

**[10:50](https://www.youtube.com/watch?v=abvQEhvRI_c&t=650s)** If you can stay consistent, that's really good. But then also there are global rules, both the hard and soft rules of a business. Maybe they're formally described in a business process language or something like that, or they're just informal in some kind of guidance in Slack channels, in Google Docs, whatever.

**[11:05](https://www.youtube.com/watch?v=abvQEhvRI_c&t=665s)** Hard and soft rules come to la- place here for having alignment over the decisions you're making. And it's important to keep both of those things in balance. What did you do before?

**[11:13](https://www.youtube.com/watch?v=abvQEhvRI_c&t=673s)** Could be the right thing to do again. But also, what are the global rules that are applying now that might've been different before? So there might be a reason to overrule what prior decisions were.

**[11:22](https://www.youtube.com/watch?v=abvQEhvRI_c&t=682s)** These are all part of the framework. You've got the inputs. You've got a framework, uh, for the decision-making that is global, and now you've actually gotta go through and do the analysis.

**[11:32](https://www.youtube.com/watch?v=abvQEhvRI_c&t=692s)** And this is, of course, just the classic risk value analysis. And you're gonna figure out for the risk side, that's probably where an agent should spend most of their time.

**[11:40](https://www.youtube.com/watch?v=abvQEhvRI_c&t=700s)** If it's a serious thing, then you spend even more time. And by serious, I would mean things like this first point is called a reference class validation, where a reference class is, uh, rather than assuming what is good and what matters, you have to try to decide for the players involved, what is the most important thing for

**[11:57](https://www.youtube.com/watch?v=abvQEhvRI_c&t=717s)** them? And so what is your reference point for, like, what's important to them? The example I love here is, like, if you have, uh, in, in medical care, this is a very dangerous area to be doing-- letting OpenClaw loose, right?

**[12:10](https://www.youtube.com/watch?v=abvQEhvRI_c&t=730s)** If you're su- prescribing drugs for somebody- And like 99% of the time, you might prescribe drug X for symptom Y, and that's the right thing to do 99% of the time.

**[12:20](https://www.youtube.com/watch?v=abvQEhvRI_c&t=740s)** But for the 1% of the time, if you're in the small 1% of the population, giving that same drug might be fatal. So before deciding what you should do, it's very important to know if you're part of the 99% or the 1%.

**[12:32](https://www.youtube.com/watch?v=abvQEhvRI_c&t=752s)** Statistical, you know, behavior does not really help you there. That's an extreme example, but there's flavors of that in many decision-making circumstances that right now are kind of implicit for us.

**[12:42](https://www.youtube.com/watch?v=abvQEhvRI_c&t=762s)** A lot of our practice as AI engineers is being explicit about the implicit knowledge that we carry with us. So keep that in mind, actually classifying what matters, what doesn't matter, what is the actual risk involved.

**[12:53](https://www.youtube.com/watch?v=abvQEhvRI_c&t=773s)** Is the decision reversible? It-- Can you take it back and be like, "Oh, sorry, that was obv- obviously a bad idea. Let's just back it off and, and do it again"?

**[13:00](https://www.youtube.com/watch?v=abvQEhvRI_c&t=780s)** That changes the dynamics of how you assess things. And then also, what's the cost of being wrong generally? Again, like, is a life at stake, or is it the, "Okay, I'm gonna not have Red Bull in my refrigerator"?

**[13:12](https://www.youtube.com/watch?v=abvQEhvRI_c&t=792s)** Not great, but not the end of the world, so it's okay if that's a bad decision. Then also, of course, on the value side, it isn't obvious what you're maximizing.

**[13:22](https://www.youtube.com/watch?v=abvQEhvRI_c&t=802s)** Are you trying to maximize your saving your budget, so actually don't spend all your money on Red Bull, save some aside because you're saving for a vacation or for buying a house or whatever it might be?

**[13:31](https://www.youtube.com/watch?v=abvQEhvRI_c&t=811s)** What is it-- Are you maximizing some value, or are you trying to minimize some cost? That has to be part of it as well, and it ha- has to be explicit.

**[13:38](https://www.youtube.com/watch?v=abvQEhvRI_c&t=818s)** Without that, an agent is gonna take its general knowledge of conditions and be like, "Okay, well, most of the time this is the right thing to do," but the particulars matter.

**[13:47](https://www.youtube.com/watch?v=abvQEhvRI_c&t=827s)** The particulars always really are important. And then the final thing is that the output of this stage is actually not making a decision. I like to think in terms of multi-agent systems.

**[13:55](https://www.youtube.com/watch?v=abvQEhvRI_c&t=835s)** For me, I love compartmentalized, highly focused agents working together. This agent's job, only thing would be to, like, actually come up with a proposal of some alternatives and to give some pro/cons for those alternatives, not to actually make the choice.

**[14:09](https://www.youtube.com/watch?v=abvQEhvRI_c&t=849s)** The choice then would be handed off to the next agent,

**[14:13](https://www.youtube.com/watch?v=abvQEhvRI_c&t=853s)** which would be actually deciding whether or not it can act. Does it have the authority? And if it does, it can go ahead and, like, rank the, the s- the options that it has available to it and take those actions and have the impact actually be felt.

**[14:25](https://www.youtube.com/watch?v=abvQEhvRI_c&t=865s)** Or it can decide, "Actually, I don't have certainty here," or, "I don't have authority here, so let me escalate this to either another agent or another actor that could be a human that does have the authority, that can make the decision."

**[14:37](https://www.youtube.com/watch?v=abvQEhvRI_c&t=877s)** So this is incredibly important here. Either act or don't act. Let somebody else make the call. And the oversight here is basically the sub-process that would be kicked off for, like, a human in the loop basically to step in or an agent with higher privileges.

**[14:51](https://www.youtube.com/watch?v=abvQEhvRI_c&t=891s)** The final part of this is really an important self-learning part. Once you're done, once the decision has been made, either a decision has been made or there was not enough information or certainty to make the decision.

**[15:02](https://www.youtube.com/watch?v=abvQEhvRI_c&t=902s)** You might defer actually doing anything. That's a possible state as well. Or you make the decision, and if you had, record the entire reasoning process, what you considered, what you didn't consider.

**[15:12](https://www.youtube.com/watch?v=abvQEhvRI_c&t=912s)** This is part of the tracing, the accountability that we talked about in all of the other moments around context graphs. That all gets saved into the graph, along with the decision itself and the actions that were taken.

**[15:23](https://www.youtube.com/watch?v=abvQEhvRI_c&t=923s)** That lets future agents do better at their job because they have this now as precedent that they can refer to.

**[15:29](https://www.youtube.com/watch?v=abvQEhvRI_c&t=929s)** Okay, that was my speed run. This is the full diagram of the workflow. You can implement this again if you want to in LangGraph, in ADK, whatever you've got on hand.

**[15:38](https://www.youtube.com/watch?v=abvQEhvRI_c&t=938s)** Write up some skills doing this. That works well. I will say it's very hard to generalize each of these things. This is a general framework. The particulars of every step end up being very domain specific, so bit of, bit of a caveat there.

**[15:50](https://www.youtube.com/watch?v=abvQEhvRI_c&t=950s)** Um, we're obviously working on, like, lis- lots of different examples in different domains for this stuff. So if you've got a domain that we haven't really talked about yet, I'd love to talk about it so we can add it to our kind of catalog of things.

**[16:00](https://www.youtube.com/watch?v=abvQEhvRI_c&t=960s)** Okay. Very quickly, that was me. Call to action is the same as Steve had as well before. If you wanna learn more about this stuff, we have free online courses at GraphAcademy.

**[16:10](https://www.youtube.com/watch?v=abvQEhvRI_c&t=970s)** You can learn more about context graphs, learn more about graphs. Come talk to us at the booths. Come talk to us after this talk. Uh, we love to talk about this all day long.

**[16:19](https://www.youtube.com/watch?v=abvQEhvRI_c&t=979s)** Thank you. [audience applauding] [upbeat music]
