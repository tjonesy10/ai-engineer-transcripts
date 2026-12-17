---
title: "Agentic GraphRAG: Simplifying Retrieval Across Structured & Unstructured Data — Zach Blumenfeld"
video_id: "CzM3cW6FdBs"
url: "https://www.youtube.com/watch?v=CzM3cW6FdBs"
upload_date: "2025-06-27"
date_precision: "exact"
duration: "15:25"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2981
---

# Agentic GraphRAG: Simplifying Retrieval Across Structured & Unstructured Data — Zach Blumenfeld

[Watch on YouTube](https://www.youtube.com/watch?v=CzM3cW6FdBs) · uploaded 2025-06-27 · 15:25 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/CzM3cW6FdBs-agentic-graphrag-simplifying-retrieval-across))

## Transcript

**[00:00](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=0s)** [upbeat music] I'm gonna go over today GraphRAG, particularly dealing with multiple data sources, uh, so both unstructured and structured data sources and kind of why you would wanna ever do that in the first place even.

**[00:25](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=25s)** So I prepared, uh, some notebooks here. I was gonna make slides, but then I thought it would just be easier to walk through some of what this looks like in practice.

**[00:34](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=34s)** Um, so there's a link here, and I can share it with you at the booth later, um, if you have follow-up questions. But basically, uh, what I wanted to show you first is just what a general GraphRAG architecture looks like.

**[00:46](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=46s)** Right? And so basically what we do is we have our agents, right, we have our tools, just like you normally would, but then in the middle here, you see off to the side, we have this knowledge graph.

**[00:56](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=56s)** And this knowledge graph you can ig- both extract data from documents and unstructured places and also have standard ETLs for structured data. And so there's a big question of why in the hell you would want this knowledge graph thing sticking in the middle there.

**[01:10](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=70s)** And I could talk about accuracy and explainability, but I think what's really valuable to talk about is kind of what this means going forward with agents and how it's valuable for agentic workflows.

**[01:20](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=80s)** And as we think about some of what agents can do with reasoning and decomposing questions, a lot of the retrieval that we're seeing is not so much just a straight shot vector search anymore.

**[01:32](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=92s)** A lot of what we're seeing is a question being broken down and being handed multiple queries, right, to go and pull the data that you need. And the great thing about having a knowledge graph is that you can express a very simple data model to get started to your agent, which can help it do that decomposition, pull

**[01:48](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=108s)** information accurately, and then as you sort of expand, you can keep adding more and more data. The example that I'm gonna show you here inside of these notebooks is gonna be for a, uh, employee graph.

**[02:00](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=120s)** So basically, think about a knowledge assistant that's responsible for helping pull information around skills analysis, um, look for similarities or substitutions in a team and try to figure out who's collaborating, where skill gaps are, all that sort of stuff.

**[02:14](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=134s)** And the data that we're gonna start with today is just gonna be in resumes. I just have these PDFs, just like a folder of resumes, um, that are pretty standard.

**[02:22](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=142s)** It just lists people's professional experience and descriptions. Um, it's for a company called, uh, what did we have here? Cyberdyne Systems, if anyone's familiar with them.

**[02:35](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=155s)** A little Terminator reference. All right. Um, so anyway, the first thing that I'm going to do to just show you what this looks like is I'm going to load documents into the Neo4j Graph database, but just sort of as, like, basically documents.

**[02:50](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=170s)** Chunk, basically take every resume, put an embedding on it. What it looks like here if I was to, if I was to scroll here, is kinda like this. So basically, you know, I have these different nodes, but you'll see the nodes are basically just gonna have some metadata, some text, which is the resume, and then an embedding.

**[03:08](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=188s)** And basically what I'm going to do is I'm just gonna create an agent inside of ADK, so Google's framework, and I'm gonna start asking it some of those questions.

**[03:17](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=197s)** And so basically what you're gonna see here, and I don't have time, unfortunately, to walk through all of the code, but basically if you look at this agent that's been constructed, right, I have my agent, I have some instructions to pull data, and then I give it one tool, which is a tool to go search documents, right?

**[03:34](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=214s)** And so I'm gonna ask it a question: How many Python developers do I have? You can imagine, right, this is probably not gonna work out very well if all I have is just documents.

**[03:44](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=224s)** Because basically it's gonna tell me I have five Python developers. And that's because I set K equal to five, right, when I went to go pull my documents. So obviously that's gonna be wrong, and I'm telling you that that answer, that answer is wrong.

**[03:56](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=236s)** So you could probably solve that with doing some entity extraction and putting more metadata, right, on your nodes. So that's, so that's fine. So then I'm gonna ask who is most similar to a particular person in terms of just their skill set or what they've done.

**[04:09](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=249s)** Um, and again, here what you'll see, and I've told it in the bottom to kind of explain what it's doing, um, if I go down to the display here, um, it, it'll tell me basically here that what it's doing is it's just gonna be using search terms to go pull information.

**[04:26](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=266s)** So this might help you find similarity to a certain extent. Like, it knows, you know, Lucas is, is a full stack AI engineer and he does, you know, Python, JavaScript, and some machine learning stuff, I guess.

**[04:37](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=277s)** Um, so you can search for that and you can find some similar people, but the logic is still a little bit hard to control. It's just sort of, you know, plain semantic similarity search.

**[04:46](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=286s)** Um, and as I start to go down, I can ask questions like, summarize my technical talent and skills distribution. It's not gonna be able to answer that, right? 'Cause it needs to be able to do an aggregation to answer a question like that.

**[04:57](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=297s)** So if I was to go up and look at the logic again, or I'll go down here, um, it could say I search, you know, employee's resumes using certain search terms and stuff, right?

**[05:06](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=306s)** And so it's basically if I go down and ask these questions, it's just gonna be using search terms to find things. And so that's not really good enough for our use case because we wanna do analytics, we wanna do aggregations, and we wanna try to find relationships between people.

**[05:20](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=320s)** Um, and again, like in the last question, I basically asked it to find who's collaborating on lots of projects, and alls it can do is search for collaborators, which is not really what I want.

**[05:29](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=329s)** Like, what I want is to find who's been collaborating with who on different projects, right? And the resume data, you know, might have that, but it's all, you know, sunk inside of the text and stuff, so, so it can't really do that.

**[05:40](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=340s)** So the question is now, well, how do I think about basically explaining my data to my agent and then also making sure, right, that I have a data model that makes sense?

**[05:51](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=351s)** So if you think about it, you can do this at the data layer. You can think about, how do I wanna model my data just to start for some of these beginning questions?

**[06:00](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=360s)** And here it's basically like I wanna know what a person is, so I need that. I want some concept of a person knowing skills, and then the only other thing that I really care about is what do people do?

**[06:13](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=373s)** Like, what things do they do, right? Very simple. That's just the data model that I want to express. So I'm gonna do entity extraction of these documents to basically create this graph.

**[06:24](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=384s)** And really, it's gonna be just slightly more complicated than that because basically what I need to do here is I actually need to create a graph where, right, I have instead of just doing things, I have publish, built, won, led, managed, optimized, shipped things, and then those things are gonna belong to different domains and work types, um,

**[06:46](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=406s)** which is gonna allow me to kinda connect similar things together inside of the graph. So it's, it's a little bit more complicated, but it's, it's the same exact concept.

**[06:56](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=416s)** Um, and basically the entity extraction workflows we use, um, are pretty, um, self-explanatory. They use, um... If I was to go here, I use Pydantic classes to do that.

**[07:08](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=428s)** So I have concept of enumerations on the types of accomplishments and domains that I want and work types as well. I define my things. I define how someone does a thing through an accomplishment.

**[07:19](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=439s)** Um, and then basically I put that through, um, another workflow. Um, I think I use LangChain in this case, uh, to basically decompose those documents and spit out a bunch of JSON.

**[07:31](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=451s)** And inside of that JSON, for example, for this person, I have their skills, right, that I get in here, and I also have their accomplishments that I get inside of here.

**[07:40](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=460s)** Um, so I can go ahead and load that as well into my graph, and now I have a much more expressive data model. So if I go back to here and scroll up

**[07:54](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=474s)** and look at this guy, this is now kind of what my data model looks like, right? I have my people, but now you see how they're connected by all of these different skills that they have, as well as the things that they're actually working on and how those things connect to higher level concepts like whether it's, you

**[08:10](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=490s)** know, um, building something for a system or shipping code, doing all those sorts of things. And now, because I have that expressive data model, I'm able to start having a lot more precision around the way that I get my questions, uh, basically answered.

**[08:27](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=507s)** So what I do here, after all this graph construction, which I already talked through,

**[08:32](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=512s)** is I create this other agent, give it a similar set of instructions. I tell it a little bit about my data model in here, and then I'm actually gonna be using this MCP server that allows it to read the schema and also generate Cypher statements.

**[08:48](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=528s)** Um, so this is an MCP tool that we just have, you know, out on GitHub that you can pull. Now, when I ask how many developers I have, now I can actually do a query that's gonna match on person node skill Python.

**[09:01](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=541s)** And because of that, I get an answer that's much closer to correct, which is twenty developers, right? That's very simple. That's just aggregation. But now I can ask a similarity question, right, like I did before.

**[09:12](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=552s)** Who is most similar to Lucas Martinez, and why? So this is the same exact question. And when I went to go, uh, calculate that, I got an answer that it's Sarah.

**[09:23](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=563s)** And it will explain the reasoning that it did. It searched for people w-- who knew, um, the same skill sets. Sometimes when I ask this, it will also search for people who have similar accomplishments as well.

**[09:34](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=574s)** Um, and it will explain exactly like, "Hey, like I did an overlap calculation in the graph to figure out basically, you know, given the number of skill sets they had and the number of overlap, this is the person that I think is the closest."

**[09:47](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=587s)** So the benefit of doing this is that you have much more control, and you can go in and filter exactly what skills people have. So, for example, if I knew someone actually didn't have a certain skill or did have a certain skill, I can audit that.

**[09:59](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=599s)** I can adjust the graph to be able to make that work. Um, and then similarly, as we go down, to summarize a technical talent distribution, um, again, I can match on those skills, and I can start to answer these questions and actually get numbers between how many people know different skills.

**[10:16](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=616s)** Um, and it can also break down different accomplishments and other things of that nature. So you just get much more refinement in the types of answers, uh, that you get for your questions.

**[10:25](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=625s)** Um, I can also add additional tools. Uh, so instead of just generating, uh, Cypher kind of, um, on the fly with the language model, I can also-- and I'll show you what some of these look like in, uh, my bigger screen here.

**[10:42](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=642s)** I can go ahead and, uh, move this up.

**[10:48](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=648s)** So this is an example of finding people with similar skills here that I'm about to show you. And basically, right, I can do these very flexible queries in a graph database where I can say, "Hey, go from person ID to this other person ID."

**[11:04](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=664s)** And as I do that, basically what I'm saying in that top syntax there is go out some, you know, zero to three hops, basically. And so what that allows me to do is I can traverse over both the skills, over the common systems, over the common domains they work at and all of their accomplishments.

**[11:21](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=681s)** Um, and if I wanted to add something else to that data model, maybe there's a collaboration link or another project link, that would all get picked up inside of that query.

**[11:29](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=689s)** So there's a lot of flexibility and also higher performance, um, in a graph database when you start wanting to do those types of complex traversals. Um, and that allows me then, when I go to find similar people again.

**[11:42](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=702s)** So if I was just to scroll down to my, uh, question where I define my agent again, I give it more tools, and then I can actually look at who is most similar to Lucas Martinez and why, and it will start doing these queries.

**[11:56](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=716s)** So what you see it get back is, like, all of the results of what I was just showing you earlier. And what that will help with, if I scroll down to the response, is now what will help me get all of these specific numbers around the skills and then also the domains now, um, between the different AI

**[12:12](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=732s)** and analytics and data engineering and things that they were working on. So there's more explainability with the way that these questions are being, uh, answered. The last part that I wanted to show you, and I only have a few minutes left, so I'm gonna go very quick, is what happens now when you wanna add more data to

**[12:27](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=747s)** your graph, right? So basically, say that we had this resume data, but now we have this internal data that comes from a human resource intelligence system, and this tells me different projects that people are working on together and collaborating on.

**[12:41](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=761s)** So I have basically the same people that came from, uh, resumes earlier, but now I can see different projects that they were working on together. And the great thing about graph is that ll- it allows you to add these things very flexibly.

**[12:54](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=774s)** So if I go back to my, um, to my notebook here, when you expand a data model with something like if you're, if you're in sort of RDBMS or tables, one of the assumptions that I made when I was ingesting the resumes initially was it was one person...

**[13:10](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=790s)** an accomplishment only had one person. It was sort of this one-to-one relationship, or really it was one to many, but an accomplishment only had one person because it was just listed on the resume.

**[13:20](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=800s)** But now that I, um, am doing this thing with this internal system, I can actually see people who are, uh, co-collaborating, and what that would mean in a tabular environment is I would have to create another join table, right?

**[13:32](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=812s)** So I'd have to do some sort of data model refactor. But the great thing about graph is that I don't have to do that at all. I can just sort of create new relationships.

**[13:42](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=822s)** So this is very useful when you're going from one to many to many to many, or when you're introducing completely new node and relationship types. It's very easy to do that, which is super important as we move very, very fast, right, with our agents, and we wanna ingest new data quickly and kind of build out our systems

**[13:57](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=837s)** and pivot and all that sort of stuff. Um, and once I have that information, right, I can start asking questions about who's collaborating with each other. Um, so what I'm gonna do is I'm gonna create...

**[14:10](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=850s)** This is sort of what the tool creation looks like. This is a lot of the same tools that I had before. Um, but the tool that I can create here to find collaborators will basically do this match, um...

**[14:22](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=862s)** It's all the way down here. It will do this match to find people who are working on the same thing, um, within a certain set of domains. Uh, so that's kind of what the graph looks like that I get returned.

**[14:32](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=872s)** And when I-- Now, when-- Since I've added that tool, basically what it means is that when I ask a question, like which individuals have collaborated with each other to, and this says, "Deliver the most AI things," right, it can go ahead and leverage that tool, um, and then it can now return an answer that's much more, um,

**[14:52](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=892s)** you know, exact and based on my data. So now I know that Sarah and Amanda have accompl-- have collaborated on very specific, um, projects, and as well as I have other collaborators here with supply chain and such.

**[15:06](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=906s)** Uh, so that was my short presentation. I hope it was helpful. Uh, if you have any more questions, I would be happy to meet you at the booth, and we can talk more.

**[15:14](https://www.youtube.com/watch?v=CzM3cW6FdBs&t=914s)** Um, but that's it for me today. Thank you, everyone. [clapping] [outro jingle]
