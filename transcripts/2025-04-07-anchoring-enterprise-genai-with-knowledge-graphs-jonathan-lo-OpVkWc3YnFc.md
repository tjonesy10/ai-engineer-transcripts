---
title: "Anchoring Enterprise GenAI with Knowledge Graphs: Jonathan Lowe (Pfizer), Stephen Chin (Neo4j)"
video_id: "OpVkWc3YnFc"
url: "https://www.youtube.com/watch?v=OpVkWc3YnFc"
upload_date: "2025-04-07"
date_precision: "exact"
duration: "20:59"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3292
---

# Anchoring Enterprise GenAI with Knowledge Graphs: Jonathan Lowe (Pfizer), Stephen Chin (Neo4j)

[Watch on YouTube](https://www.youtube.com/watch?v=OpVkWc3YnFc) · uploaded 2025-04-07 · 20:59 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/OpVkWc3YnFc-anchoring-enterprise-genai-knowledge-graphs))

## Transcript

**[00:00](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=0s)** [upbeat music] Hey, so it's so great to be back in New York City.

**[00:20](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=20s)** Actually, I grew up nearby here, and pleased to be co-speaking with Jonathan

**[00:24](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=24s)** Thank you, Stephen. Good to be here

**[00:27](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=27s)** And, you know, we're here to kind of talk about leadership, talk about how you can actually do a bunch of the things you've been hearing in practice. We're gonna talk about strategy, we're gonna talk about technology.

**[00:38](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=38s)** But let's start with analysts. Who, who here trusts Gartner when Gartner says something? They're predicting the AI wave, they're predict... Okay, nobody does. Nobody, no hands went up in the room, for the record.

**[00:50](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=50s)** But when they are predicting failure and catastrophes, I, I, I try hard to trust that, right? So last year, they predicted 30% of generative AI projects are gonna be abandoned by the end of 2025. [laughs]

**[01:05](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=65s)** Now, anybody in the room, uh, this is a really, real honest check, has anyone been on a failing GenAI project? Okay, now, now brave souls. Amazing. Give th- give those guys a round.

**[01:18](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=78s)** That took a lot of courage. [clapping] Now, to make them feel better, [clears throat] who, who hasn't yet got to production on their GenAI app?

**[01:29](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=89s)** Okay, so the rest of the hands went up, right? So this, this is the challenge. [laughs]

**[01:34](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=94s)** So we all wanna be successful with GenAI. We all want to do amazing things. We're getting asked to do amazing things, but we, we need to have the right way of approaching this in our organizations with leadership to sell this internally, to, to build it on technologies which they can understand.

**[01:50](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=110s)** And the, the vision, it's, it's hard to get a vision that's technically achievable when the guy at the head of the table is, is this, is this guy. He's, he's the executive who's heard about GenAI.

**[02:02](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=122s)** His kids are using it for their school courses, and he's like, "Oh, yeah, yeah, just it solves all the problems. Insert here success. I want it in production in two months."

**[02:13](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=133s)** Now, um, I think the, the great thing about having, having Jonathan as my co-presenter is that he, he's actually done this in a big life sciences company, and he's had to navigate all of this, um, leadership challenges, organizational challenges, silos, to build a system which actually is something we can take to production.

**[02:35](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=155s)** So tell us a little bit more about that, Jonathan.

**[02:37](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=157s)** Thanks, Stephen. Now, as I've been introduced, Jonathan Lowe, you may know me as Jonathan when we're out in the hallway, or when I give you a bit more information about my experience launching GenAI, these capabilities in business, you may think of me as Debbie Downer. [laughs]

**[02:56](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=176s)** AI is so exciting until the singularity. Wah, wah. [laughs]

**[03:04](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=184s)** So that's how I actually approached the problem I'm about to explain to you,

**[03:11](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=191s)** but it, it actually worked. So the business case was technology transfer, which means in biopharma, scaling up from lab bench, think beakers and human scale drug development, to industrial scale, making a million doses a day.

**[03:29](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=209s)** And to get from that lab bench level to multiple factories around the world making lots and lots of product very quickly takes years because the industrial people that build the factories and build the equipment need to sift through hundreds of thousands of documents and notes and test outcomes that were created at the science level.

**[03:53](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=233s)** Another challenge with doing that is, I'll go to a statistic. In 2019, a study said that the average tenure of manufacturing workers, tenure being how many years they had spent in their companies, was about twenty.

**[04:11](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=251s)** Twenty years of average tenure. What do you think the average tenure is in manufacturing companies today?

**[04:20](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=260s)** The study said three years. So we've gone from twenty down to three, and all that expertise has, has or will soon be retiring because the boomers are growing old.

**[04:37](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=277s)** So we really need generative AI. We need a machine to take a lot of the intelligence that's captured in documents or even in tacit people's heads and get it to the new people showing up to do this technology transfer.

**[04:52](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=292s)** So we take all these millions of documents, and we've loaded them into a graph.

**[05:00](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=300s)** Now, we haven't necessarily loaded the document into the graph. We've loaded the chunks into the graph. And one of the things that we really le- liked using the graph to accomplish was we structured the chunks, the document, the block, the paragraph, the line, because we wanted to understand when we searched for those chunks with similarity

**[05:25](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=325s)** search, which ones really returned the results that people wanted the most. We wanted to really refine how we stored and managed the chunks. So at this, at this point, it was, it was a totally new space, and because we were able to structure in the graph that level of chunking, we were able to eventually learn and get

**[05:43](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=343s)** better and better at how we chunked the documents in the first place.

**[05:48](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=348s)** Yeah, so I, I think what's really amazing for me about this is, um, we, we were talking about business challenges and like, like projects failing, and in the study that Gartner did, the, the biggest failure mode was not having a business use case which would actually solve real problems and then be monetizable.

**[06:06](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=366s)** And, um, this is not only, like, a great business use case, but it's also something which potentially is saving lives because you're, you're getting life-saving drugs to folks faster, you're able to accomplish this quicker.

**[06:17](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=377s)** But the problem is always the humans in the middle, right? So the teams you work with

**[06:27](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=387s)** probably have a little bit of GenAI not invented here syndrome.

**[06:31](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=391s)** Mm.

**[06:32](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=392s)** Where you come along with this great solution, like I'm gonna use GraphRAG, I'm gonna load all these documents into the, my, my, you know, my, my big, um, store, and they're like, "No, no, no, I-- we, we've heard-- seen this research paper, we watched this talk.

**[06:44](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=404s)** There's some other platform we wanna use. There's some other framework." Um, or maybe it's, maybe it's too expensive. I mean, compared to classic computing and cloud computing, GenAI architectures have the potential to be much more expensive if they're not well-architected and, in general, are going to re- increase the cost of the organization.

**[07:03](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=423s)** So how do you convince people to go from a system which is, is working, but not working well enough, to a much more expensive system, which is R&D, investment, redevelopment, to go towards a GenAI architecture?

**[07:15](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=435s)** So what are, what are some of the challenges you hit internally, and how did you address that at Pfizer?

**[07:22](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=442s)** Great. So for this one, it's more of an entrepreneurial use case within a big organization. I wonder how many of you have worked in organizations with fifty thousand or more people.

**[07:34](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=454s)** A lot of hands going up. Uh, my current organization has over a hundred thousand people. I've also worked at IBM, Deloitte, big organizations. And

**[07:47](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=467s)** if you are like me in these organizations, you'll be that little red guy going like this with the, with the light bulb over his head saying, "I have an idea that might help the company.

**[08:00](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=480s)** And I have a team of X number of data scientists and developers and SREs, and we can bring that value, that capability to the company."

**[08:13](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=493s)** If you're like me, if you're that red guy,

**[08:16](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=496s)** who's the first group of people on this slide that you're most interested in connecting with?

**[08:24](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=504s)** Well-

**[08:26](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=506s)** CEO. You go for the top.

**[08:30](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=510s)** You go for the top. Y- you're better than I am. I, I, I joined this whole profession because I love building applications that delight the people that use them.

**[08:39](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=519s)** So my instinct has always been to go to the bottom first and say to those users, "Hey, do you really want this tool?" And what are those users gonna tell you?

**[08:50](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=530s)** They'll like your tool if...

**[08:54](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=534s)** It's good.

**[08:55](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=535s)** That's right. What makes it good? It takes away boring stuff that they don't wanna do. But it can't just take away boring stuff, it also has to give them accurate results.

**[09:07](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=547s)** It also has to work in a performant way. They can't push the button, go get coffee, and come back. And I feel like that's the easy part, right? More and more these days, you can build accurate, fast applications quickly.

**[09:22](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=562s)** So where's the real challenge? So somebody said you go to the top first. What's the likelihood in a company of fifty thousand to a hundred thousand people that you're gonna meet the CEO if you're the guy with the idea at the level four of the hierarchy?

**[09:39](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=579s)** The likelihood is pretty small. Did anyone here ever see the movie Dirty Dancing?

**[09:44](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=584s)** Dirty Dancing? [laughs] Maybe? Do you remember the part in Dirty Dancing when Baby, the lead, leading woman in the, in the movie, meets Johnny, the amazing dancer, for the first time?

**[09:55](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=595s)** And she, she's, uh, she's unable to speak. She's so flustered, and finally she blurts out, "I carried a watermelon." And then off he goes, and she goes, "I carried a watermelon?"

**[10:05](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=605s)** Two weeks ago, I stepped into the elevator on the [REDACTED:location] of, of the [REDACTED:location] of, of my company, and there was my CEO in the elevator, and I felt like Baby in Dirty Dancing.

**[10:17](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=617s)** I couldn't think of what to say. I locked up. Fortunately, he's a good guy. He broke the ice. "I'm just back from vacation, rolling up my sleeve. Can't wait to get to work.

**[10:27](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=627s)** What are you up to?" And then, thank God, ding, we got to his floor, the doors opened- [laughs] ... and, and out he went. [laughs] And as he went out the door, I blurted out, not, "I carried a watermelon," but, "I'm working with LLMs." [laughing]

**[10:43](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=643s)** Off he went. So when you're trying to p- promote your work within a big company like this, it would help to know what that executive is trying to accomplish.

**[10:51](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=651s)** And the way that he gets to that point is he talks to consultants who say, "Let us tell you how to be a leader in your industry and not fall behind the competition."

**[11:02](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=662s)** So an example of something that an executive at that level might do is create a purpose blueprint or something like that name, and the number one message has to be a few words and convey something that the whole company can follow.

**[11:16](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=676s)** So an example of that might be change a billion lives a year. In life sciences, a big aspiration. Now why do you have to care about that? In the elevator, maybe you'll reference it.

**[11:28](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=688s)** "I'm changing a billion lives a year with the most amazing AI search engine." Bing, and off he goes. But that, that message that he gives trickles down to the next level, the chief digital officer, the chief scientific officer, the chief supply officer.

**[11:42](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=702s)** What do you think they're gonna say? They're gonna try to take his message and turn it into their specific flavor. So the digital officer will say, "I want to lead the industry in AI."

**[11:53](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=713s)** And the scientific officer will say, "I wanna take on the world's biggest diseases." And the supply officer will say, "I want to accelerate supply." Still very high level, and you probably won't meet these people either.

**[12:07](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=727s)** Who will you meet, though? You'll meet their level twos and their level threes, and what are they gonna say?

**[12:16](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=736s)** At this point, they don't really say taglines. Instead, they say, "I want cost savings, I want cost avoidance, I want earlier realized revenue, or I want more balanced head count."

**[12:35](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=755s)** So when you're talking to these people, your slides have to have numbers and times, and your promises about how your tool or your capability or report or whatever is gonna ma- meet those times and those numbers.

**[12:51](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=771s)** Now, you may not get to meet them either. If your big company has a, a form of, um, a role called the client partner, where your digital people talk to the client partner and the client partner talks to the business, then that's the other person you have to convince.

**[13:10](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=790s)** And the problem with this is that the client partners tend to stay within their particular departments. There might be a client partner who works exclusively in R&D or one who works exclusively in supply.

**[13:20](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=800s)** What would they say? Sometimes they don't say the same thing. One of them might say, "R&D already has five or six or ten search engines. Why build another?"

**[13:32](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=812s)** Or they might say, "Search engine [clears throat] is a great idea. Why don't you incorporate that capability into every tool in the supply organization?" So either your scope goes to nothing or it goes to everything, and you need to be able to negotiate and navigate that.

**[13:49](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=829s)** Are you done? If you can satisfy all those people and cross through all those gauntlets, well, no. Because as you're starting to build, the vendor comes to you and says, "Why build in-house when you can buy our tools?"

**[14:05](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=845s)** And they've been talking to the chief digital officer about build versus buy and which one is more economically realistic and appropriate. Well, maybe you get through that, and then you're done, right?

**[14:17](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=857s)** Who else would possibly stand in the way of your incredible AI search tool?

**[14:24](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=864s)** Friendly fire is the answer. Your own colleagues, either a level above or at the same level, may say, "Dude, I was here first. AI search is my turf." Or they might just say, "Hey, that client partner over in supply is right.

**[14:40](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=880s)** Can you please integrate with the stuff I've built?" So I guess my message is, we've heard a lot of talks about failure and challenge and Gartner not liking this.

**[14:51](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=891s)** It's an incredible time to be in this, in this amazing industry and this amazing change in both, for me, life sciences and more generally for the information technology industry.

**[15:04](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=904s)** And I love that we're hearing all this concern about failure because it just means we're at the beginning of a really exciting time. But as representatives of that, my advice to you is know your audience, personalize for all of them, and get your human wetware chatbot speaking the right language at the right level.

**[15:25](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=925s)** No, that's, that's amazing. Um, we've chatted about a bunch of these challenges, right? So we've chatted about getting a good business use case that can actually provide value to the organization, how to navigate, like, like peoples and, and different failure modes, um, within the organization where the organization has a huge quantity of people who can be your

**[15:46](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=946s)** allies or can work against you, depending upon how you work with them. But it's also a technology problem. You have to have the right technology to solve your use case.

**[15:56](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=956s)** Now, one of the, the biggest challenges I think a lot of us who have been building RAG and enterprise applications has been the LLMs themselves fighting us with, with hallucinations.

**[16:06](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=966s)** This is getting better with newer models. Um, it's getting easier to feed the right sort of information in with vector databases. But I think that [clears throat] you've chosen a rather unique approach using graph databases.

**[16:19](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=979s)** Why did, why did you choose to use a graph database for your implementation at Pfizer?

**[16:25](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=985s)** Well, um, there are a lot of things that graphs are good at, things like genealogic sequences of recipes or social networks or hierarchies or time series, and all of those applications were prevalent opportunities within Pfizer.

**[16:44](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=1004s)** So that was the, that was the original impetus for using a graph. But I also discovered that the more data we consolidated in the graph, the faster my data scientists and engineers and developers and SREs were able to understand the data landscape.

**[17:02](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=1022s)** What used to take three months to consolidate, understand, clean up took three weeks or less for, for a new project. So I know the reason a lot of people take on graph is because traversal becomes so much easier in terms of data search and, uh, and, and performance gets better.

**[17:19](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=1039s)** But I found that team performance also took a really big boost from using that tech.

**[17:24](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=1044s)** Cool. And for folks who aren't familiar with, with knowledge graphs and LLMs or, or GraphRAG, um, this isn't a new idea, although I, I would put you guys on the early adopter, where you're actually in production now with something that uses this.

**[17:38](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=1058s)** But, uh, Microsoft kind of wrote the seminal paper on GraphRAG and used it basically taking existing documents, LLMs, to chunk it into a graph and then showed superior results coming out of it.

**[17:51](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=1071s)** It-- On the spectrum of technologies using LLMs directly, you can get good results, but it lacks that context. It lacks that enterprise knowledge. Using a vector database or, or baseline RAG, you, you can get better results where now it's actually pulling in organizational knowledge, but the answers tend to be a little bit generic.

**[18:11](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=1091s)** There's a lot of hallucinations. Um, GraphRAG kind of pulls us to the end of the spectrum where now you're, you're getting answers From that, that knowledge graph you built, you can evolve over time and much more precise answers, which actually get to the heart of, of real problems in, in life sciences, in manufacturing, in business-critical industries where

**[18:34](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=1114s)** you can't afford to be wrong

**[18:36](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=1116s)** And also where in, in industries that are complicated, if there are a lot of connections that might not appear in a relational database because no one bothered to make the joins permanent, whereas in a graph, those joins are there to begin with.

**[18:49](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=1129s)** So if you search for one thing, suddenly the neighborhood of related stuff becomes available to you to share with an LLM for better contextual knowledge

**[18:58](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=1138s)** Yeah. And, you know, I think just if, if folks are implementing this or folks are thinking about how to, how to think about architectures for GraphRAG, um, this is a really simple way of thinking about it.

**[19:08](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=1148s)** So basically what you're doing is you're taking your GenAI application and you're doing both a vector and a knowledge graph representation of the data. So you're both asking the vector for the answer, you're getting relationally close nodes from the graph database where you're getting additional context and passing that into the LLM, and then this gives you more

**[19:32](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=1172s)** contextually relevant results coming out of your, your expert system. So I think this is a great way to use a knowledge graph, either that you built up over time or that you have the LLM construct to kind of get those superior results where you can do better governance, you can put controls and properties on the graph nodes

**[19:50](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=1190s)** to control who has access to the information.

**[19:54](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=1194s)** You can get better explainability now because when you're getting an answer from the LLM, you're no longer looking at statistical probabilities in the vector space, you're actually looking at graphs and nodes and edges, which we can reason about, and we can start to understand the relationship between, understand like what, what things are related to manufacturing, which things

**[20:15](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=1215s)** are re- unrelated to that. They're just, you know, general terms

**[20:19](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=1219s)** Mm-hmm

**[20:20](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=1220s)** And for the right application, maybe we're saving lives, getting drugs to people more quickly, and using GenAI for a good cause. So thanks so much for joining us for our presentation, AI Engineering Summit, and, um, appreciate everybody.

**[20:38](https://www.youtube.com/watch?v=OpVkWc3YnFc&t=1238s)** Thank you. [clapping] [outro music]
