---
title: "Graph Intelligence: Enhance Reasoning and Retrieval Using Graph Analytics - Alison & Andreas, Neo4j"
video_id: "GGxAQVbwBL4"
url: "https://www.youtube.com/watch?v=GGxAQVbwBL4"
upload_date: "2025-06-27"
date_precision: "exact"
duration: "1:41:16"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 19039
---

# Graph Intelligence: Enhance Reasoning and Retrieval Using Graph Analytics - Alison & Andreas, Neo4j

[Watch on YouTube](https://www.youtube.com/watch?v=GGxAQVbwBL4) · uploaded 2025-06-27 · 1:41:16 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/GGxAQVbwBL4-graph-intelligence-enhance-reasoning-retrieval))

## Transcript

**[00:00](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=0s)** [upbeat music] Hey, y'all.

**[00:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=15s)** How are you doing? How's the day? I'm pretty excited to be here. Um, I was here last year, and then we were at the summit, the Agent Summit, not that long ago.

**[00:25](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=25s)** I've definitely seen some familiar faces in all of those places. So thank you for coming to our conversation today. Um, my name is [REDACTED:email_address] Cossette. I am with the Developer Relations team.

**[00:38](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=38s)** You will likely recognize this face from all of the GraphRAG, um, videos on DeepLearning.AI. Yeah. Chilling with Andrew Ng, like, you know- Yeah ... all the gods of AI.

**[00:47](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=47s)** As you do, hanging out. Yeah. Yeah. You know. It's just, it's just how you roll. Um, so what I'm gonna be talking to you about today... So was anybody in the Neo4j workshop this morning with Zach?

**[00:57](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=57s)** Oh, good question. Oh, this is great. I love it. It's like Neo4j day here. Um,

**[01:03](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=63s)** so yeah, we're gonna do a few things. So that's good. Um, you may have... Well, mm, no. I'm gonna just go like you didn't do that. Okay. Um, so this is our repo that we're gonna be working with today.

**[01:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=75s)** It has a... Yes. So is it- Is it not there? ... public? Because I can see your profile, but if I can't really see your repo. Mm. Yeah. See, I do.

**[01:26](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=86s)** Yeah. Oh, you know, that would not surprise me that I made that mistake. One moment please. Let's see. My settings. Yeah, but probably. I think it defaults to... Da, da, da, da, da.

**[01:40](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=100s)** I know it's in here somewhere. Change visibility. Change to public. Sorry.

**[01:48](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=108s)** All right. Oh, now I gotta... Oh, man. So much security. Ugh.

**[01:58](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=118s)** All right. [humming] Sorry about that, folks. Yes. Confirming access.

**[02:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=135s)** Okay. Is that better? Excellent. All right. Sorry about that. Um,

**[02:22](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=142s)** so yes. Quickly return so we can turn off the front lights so that we see- Oh, so you can actually see. Yeah. I'm always in dark mode. Sorry. Can we do, can we do that?

**[02:33](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=153s)** I don't know. Just these lights along here? Yeah, just the lights in front of the video screen.

**[02:41](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=161s)** We'll work on that. Um, I love that people are raising their hand. This makes me very excited. Like, I love talking to people. I love being in the room with folks.

**[02:50](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=170s)** Um, so this is good. So I'll tell you a little bit about what our goals are for our next, uh, you- you know, 120 minutes together. What we're focusing on, obviously, a lot of you went to the intro to GraphRAG this morning.

**[03:04](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=184s)** How many people have been working on RAG applications already?

**[03:08](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=188s)** Yes, yes, yes. Excellent. How many people have been working on GraphRAG already?

**[03:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=195s)** Oh, good number. Okay. Um, so what I'm gonna be doing today is talking specifically about how you can use graph data science to improve what you're working on in your, um, in your applications.

**[03:29](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=209s)** The reason that we are doing this is because one of the beauties of having a graph is you now get access to new ways of thinking and understanding about the data that you have.

**[03:41](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=221s)** And so my goal today is to have everybody feel comfortable with some of the basics of the algorithms of graph, and, you know, hopefully, while you're working through this, you can see something that's going to be of interest or might be something that you wanna try when you get back to your application.

**[03:59](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=239s)** Um, I do this a lot, and I will say the most successful workshops we have are when people bring their real world scenarios to bear. So we will be going over the code, but a lot of what we're gonna be doing is talking through the, the con- the concepts and around, um, graph as a tool for managing

**[04:21](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=261s)** your RAG, and we're really just going to be talking about graph algorithms. Anybody here come from the data science side of things? Oh, we, oh, all right. We got a few.

**[04:30](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=270s)** We got a few. Um, one of the things that I think is really interesting about the term AI engineer is, you know, somebody said, "Oh, it's just engineering. Like, it's still pipelines."

**[04:42](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=282s)** I'm like, "No, it's not. It's different." Right? I came initially from the AI side, and I can tell you that none of us, none of us look at things the same way that we did, you know, a few years back.

**[04:53](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=293s)** It isn't the data scientists on one side and people putting things into production on the other. You know, we work really closely, and so what my hope now is, like, s- the...

**[05:03](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=303s)** There's this concept that people say all the time that, you know, developers are just building the pipes, and that the data scientists are worried about the quality of the water inside the pipe.

**[05:12](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=312s)** But with AI engineers, we're all worried about the pipes and the water, right? So what I really want is to give you as much as I can about the algorithms and about the data science and get us rolling.

**[05:28](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=328s)** So let me see. Where's my repo? Where's my repo? Okay. Um, yeah, so just clone this repo. You can... You'll have it. We'll, we're gonna walk through it. It's, um, it's, it's really just like a click-through of a number of Jupyter notebooks.

**[05:41](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=341s)** Um, but really, like, it's all mostly about the conversation that we're gonna have today is where we're going. So obviously, everybody here, like, we always start with the basics, right?

**[05:52](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=352s)** I call them the, the GPS moments. So let's review all the things everybody knows first. We know that in our RAG applications, what we're really trying to do is we're really-- we're getting better answers, right?

**[06:03](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=363s)** That's what everybody here is struggling with. Um, like some of the common things I hear people struggle with are, um, am I getting the right data? Do I have the right chunking strategy?

**[06:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=374s)** Um, how do I handle temporal data? How do I handle data quality? Um, what are, what are some of your biggest like RAG challenges? Anybody wanna share?

**[06:25](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=385s)** That-- what just irks you about what you've been working on?

**[06:29](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=389s)** Everybody's so quiet. I should have set up a Slack channel. Yeah.

**[06:32](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=392s)** It's basically a couple of things. One is, uh, how to establish the relationship between the data.

**[06:37](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=397s)** Mm-hmm.

**[06:38](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=398s)** Two is the volume of data, right?

**[06:40](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=400s)** Yes.

**[06:41](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=401s)** Those are the two limitations I see.

**[06:43](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=403s)** Yeah. So we're definitely gonna talk about, we're gonna talk about that today. Um, I think one of the things that we found is that the management is, um-

**[06:52](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=412s)** What was the question?

**[06:52](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=412s)** What?

**[06:52](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=412s)** What was the question?

**[06:52](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=412s)** Oh, sorry. Um, the, the comment was, um, how to handle the volume of the data was a really big one, and the other element was-

**[07:03](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=423s)** Relationships between the data

**[07:03](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=423s)** ... understanding the relationships among the data. So did you go to this morning's workshop?

**[07:07](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=427s)** No.

**[07:08](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=428s)** Oh, okay. Well, you'll-- we have lots of video on it, so we can, we can definitely get that to you. Yes.

**[07:13](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=433s)** I would add like temporal relationships.

**[07:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=435s)** Yes. Yeah. Temporal is a really interesting thing. Um, I don't-- I didn't-- I don't have temporal in the slides, but we can definitely talk about temporal 'cause it's really important, for sure.

**[07:26](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=446s)** Um, one of the things that we find is, you know, I, I w- I will give you my apologies upfront. I get super excited about graphs, so I apologize in advance if I am overly enthusiastic about what I do because [laughs] I love graphs, and there's so many times where something comes up, and you're like, "Oh, well, if

**[07:44](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=464s)** you use graph, you could address it this way." So I just want to, you know, keep bringing these things up, and let's talk through all of them. But what we're really looking at is how do we give this complete and curated response, right?

**[07:58](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=478s)** What are we using for the external data? I mean, initially, everybody drops their stuff into Pinecone or Weaviate. You hit a vector store. Um, is anybody now working with multiple databases feeding into their RAG system?

**[08:12](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=492s)** A little bit. Yeah. Still primarily vectors? Primarily vectors. Yeah. Yeah. I mean, everybody uses vectors 'cause they work, [laughs] right? Um, and that's the starting point. But the thing about the vector is the vector really is-- I-- the analogy I always say is it's like you have a bunch of little index cards.

**[08:30](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=510s)** And so imagine if I'm the-- my first day on the job, and everything there is to know about my-- is about what I have to do is on an index card.

**[08:37](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=517s)** And I say, "Oh, well, what do I know about this?" And then somebody finds the index card with this little blurb. And so, like, I've just got these little things, but I don't understand how it all puts together, right?

**[08:46](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=526s)** We don't understand what is it connected to, right? What is it connected to? What context do we need? And so what I want you to start thinking about is with the projects that you've already been working on, when you're getting those answers back, what are some of the pieces of information that you wish your vector had, right?

**[09:07](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=547s)** Anybody have an idea of something they w-- you don't have to share, but, like, you've thought about, like, oh, if only it could do this, right? If only it knew about that, I would get a much better answer.

**[09:17](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=557s)** If you haven't, then I'm sure, like, the-- your business folks that you're responding to have because they always have an opinion, right? [smacks lips] So one of the things about the knowledge graph is that it's a way for us to bring our structured data and our unstructured data together.

**[09:34](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=574s)** The other thing that it will do is it will actually find knowledge inside of your unstructured documents, right? So one of the things you brought up was how do we create the relationships among these documents or among these pieces of information?

**[09:49](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=589s)** And there's a couple of ways that happens. One is it's really explicit, right? There's a table of information inside this document, and you can pull that out, right? Old school regex, everybody's friend.

**[10:02](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=602s)** Or it's something that is m-- less explicit and more implicit, and that's where the LLMs come in, finding out what is in there. So in th-this morning's one, and if you, um, wanna hit us up, we can definitely show you how we actually extract and build the knowledge graph.

**[10:19](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=619s)** What we're working with today is I have a, a database already set for you folks that is a data dump that we're gonna load into your pro trials. But the thing is, this data comes from lots of different places.

**[10:32](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=632s)** So I guess, uh, most people here are familiar with the graph, but just in case, I do like the-- my little GPS moments, let's talk about all the things we already know.

**[10:42](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=642s)** What is a graph, right? Basically, we start with nodes. Nodes are entities. They're your nouns. They're your items. Some people relate them to the tables in your, you know, relational database.

**[10:53](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=653s)** These are your table names, right? But the important thing is the relationships among those entities. So a customer and a product, a product and a part, a, you know, supplier and a buyer.

**[11:05](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=665s)** It's the relationships in and among these pieces of information that's where our business and where our information lives. In this case, we've got two people. One of them owns a car, one of them drives the car.

**[11:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=675s)** They do know each other. I'm not sure why person one lives with person two, but not the other way around. Who knows? Life is interesting, right? Um, so we have these relationships, and this tells us what is the, the story of the interaction, um, between and among these.

**[11:32](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=692s)** And properties. This is where we get into the nitty-gritty. We get into the details. These are those extra columns within the table, right? Our relationships are our foreign keys, our properties are the columns, the entities are the tables, like, roughly, right?

**[11:49](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=709s)** You know, don't quote me on it, but pretty close, right? As from a conceptual point. Um, these properties can live on the entities. They can also live on the relationships, right?

**[12:00](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=720s)** So we can see that this person has been driving the car since this date. It's a very old car now. Um, and- But one of the other things that we're going to see is we see underneath this car, we see a couple of things.

**[12:12](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=732s)** We've got, uh, the brand, the model, we have a description of the car, and what you'll see underneath is the description embedding. So we're all familiar with the embeddings, right?

**[12:22](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=742s)** The embedding is a way of taking some piece of text, putting it into, you know, h- many, many dimensions and creating a vector in space that represents the semantics of whatever that text is.

**[12:36](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=756s)** One of the things that's really great about a graph is that you have immediately that connection from the embedding to all of the other information. We see it in this microcosm here of the car, the embedding of the car, and you can pretty quickly see, oh, if I did a vector search on, you know, this car, right?

**[12:58](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=778s)** Um, and I wanted to know who are the people that own cars described like X, it's a pretty quick traversal. You're gonna do a vector search, it's gonna take you to that node, that entity, right?

**[13:09](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=789s)** Similar to your chunks, uh, that you've already been working with. But immediately you already have all the relationships built in because they're already in the database, right? We don't have to, we don't have to like, create new tables and views.

**[13:22](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=802s)** Everything's already there and it's connected. So when you go into GraphRAG and you're working with your retrievers, the beauty of the retriever is in this ability to traverse and traverse very quickly and get that immediate context, right?

**[13:38](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=818s)** So these are the basic components of what we're gonna be working with within the database. So we're gonna start at the very beginning, right? How does this, how does this work?

**[13:49](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=829s)** We start with the entity. The first entity is the document, and the document has a chunk, right? Pretty straightforward. It's a row in your vector store, right? But this is the interesting thing.

**[14:02](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=842s)** You also have... Like, anybody here working with agents already? MCP servers? Yeah. The other thing that we get and what we're gonna be talking a lot about today is the application.

**[14:13](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=853s)** I call it the application graph, like they call it a memory graph. For me, it's what is the actual activity that's happening in the system? What is, what is it doing?

**[14:23](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=863s)** What are the messages going in and out? What are the context documents that are being used, right? Everything that we're building is moving quickly, and it's moving at volume.

**[14:34](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=874s)** There's masses amount-- massive amounts of documents and data. There's so, so much volume. How do we actually manage it? What do we do?

**[14:43](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=883s)** This is going to be a key part of what we talk about today, which is the actual understanding of what's happening in the application and how by monitoring and looking at what's going on in the application, you can do things like manage your documents at scale.

**[14:58](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=898s)** You can understand what are the actual important documents, what's influencing outcomes, right? Um, I've got some, some good stories to, to share with you about what people have been working on.

**[15:10](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=910s)** Um, one of the things you mentioned is what other elements are there. So when we look at the entirety of the graph, we have like the memory graph or the application.

**[15:17](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=917s)** It's connected to the chunks, and then those chunks are connected to the domain, the products, the people, uh, basically all the other structured pieces of your business or the structured elements that you've extracted from those unstructured documents.

**[15:30](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=930s)** So what you end up with is you end up with a fully connected network of your data and your system together.

**[15:41](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=941s)** So much of the way that we have approached development prior is you had your data people over here and your building people over there. We're all together now, right?

**[15:50](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=950s)** We all work together, and the way that we have to build is we build from that cohesive point. We build from the data and the application at the same time.

**[15:59](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=959s)** So I'm just gonna show you what becomes possible as you start taking this kind of an approach. Everything that we're looking at today is just this little bit of the graph, right?

**[16:09](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=969s)** So we're gonna be looking at prompts and responses, and we're gonna be looking at the context documents that they're connected to. And then from there we're gonna say, "Okay, let's, let's figure out wh- where we go now and what we can start to understand."

**[16:23](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=983s)** Anybody have any questions so far? All sounds really obvious, like why are you still talking about this? Too slow, too fast? Are we good? You're good. Okay. All right.

**[16:34](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=994s)** Good pacing. Um, if I go too fast, 'cause I'm from New York, I'm a fast talker, let me know. If you're getting bored, just kinda give me one of these and be like, "Okay," like, "Let's go."

**[16:45](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1005s)** Um, so that's fine too. Uh, but the best thing that you can do is like when you have a question, just raise your hand because everybody has the same kinds of questions.

**[16:54](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1014s)** Everybody's struggling with things. And what I love about AI engineer is I get to be with the people who are doing the things that are like... You are the people that are making everything happen right now, right?

**[17:04](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1024s)** I mean, our entire world is in like just this incredible transformation, and y'all are the people that are building it. And so I wanna be here to support you in this moment 'cause it's a pretty exciting time.

**[17:16](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1036s)** So please don't be shy. Questions, comments? Yes.

**[17:21](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1041s)** Can we find the slide decks?

**[17:23](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1043s)** Oh, I will, I will drop it in. It's not in right now, but I will drop it in before, uh, before we leave.

**[17:28](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1048s)** Okay.

**[17:29](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1049s)** Thanks. Yeah. All right. Um-

**[17:32](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1052s)** Just a quick question.

**[17:33](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1053s)** Yeah.

**[17:33](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1053s)** How do you differentiate between the different-- In the previous slide-

**[17:36](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1056s)** Yeah

**[17:36](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1056s)** ... how do you differentiate between-

**[17:37](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1057s)** Oops Yeah. So they're all the same system. They're really just sort of like neighborhoods, right? They're kinda neighborhoods in the system. Um, the reason that we draw it out is because oftentimes people think of them as separate, right?

**[17:55](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1075s)** So, um, this one doesn't have everything. But what we see here is we've got ... This has, uh, this one has the source. So the yellow nodes are things that are coming from your application, the blues came from unstructured data.

**[18:07](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1087s)** Um, we're not doing it today, but if you had structured data that you were also pulling in, like, uh, bringing in a table, bringing in some of ... L- or whether it's, you know, already structured or has been b- brought out of your unstructured data, that would be just a different color.

**[18:22](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1102s)** It's all one system, but the reason that we do this is just so that people conceptually understand where it's coming from, and, like, what does it do? Because the big thing really is understanding the fact that once it's all connected, your application is talking to all of the data, and then your structured and your unstructured are all

**[18:42](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1122s)** working together. And at any time, you have access to understanding across that system. It's like, you know, complex systems and system thinking and all that good juiciness. So they're not separate, they're just neighborhoods.

**[18:56](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1136s)** Yes.

**[18:57](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1137s)** Uh, so, so, um, what you are ... I- I- are you proposing that you have, like, one massive graph?

**[19:04](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1144s)** Yeah.

**[19:05](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1145s)** Okay.

**[19:05](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1145s)** I mean, don't start with a massive graph, right? Like, let's be honest. Let's start with something small. I mean, my first piece of advice is always start small. Um, the other thing to really ...

**[19:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1155s)** As always, we always wanna look at optimization. We wanna make sure that we're building for the latency that we need. There, there's always gonna be context. Yes.

**[19:24](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1164s)** Can you elaborate on that? They mentioned it this morning as well.

**[19:26](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1166s)** Yeah.

**[19:26](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1166s)** To start small.

**[19:27](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1167s)** Yes.

**[19:27](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1167s)** But when you're trying to map, for example, the ontology of, of, of an organization and be able to have an assistant have access to that-

**[19:34](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1174s)** Yeah

**[19:34](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1174s)** ... we've always had to go big.

**[19:35](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1175s)** Yeah.

**[19:36](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1176s)** How do you, how do you, how do you do small? Do you break it apart or?

**[19:40](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1180s)** Yeah. Um, well, I mean, that's probably an ABK question.

**[19:45](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1185s)** Yeah. So some of the complexity, like, for, for really big graphs, part of the bigness of it is not just the number of nodes and relationships you have, but the number of labels and relationship types that you have.

**[19:55](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1195s)** And for, like, a large organization, don't over specify.

**[19:59](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1199s)** Mm.

**[19:59](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1199s)** So you start up with, like, kind of generic terms, see if that works. And if you've got too many, too much volume in the generic terms to segment, then you get more specific.

**[20:09](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1209s)** And so ... And the other part about that, I suppose, is that you start with not all of the data, but, like, some of the data, work with it, do some eval, figure out if it's doing what you want to, and then refine before you suck in everything and create the entire database.

**[20:22](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1222s)** So you kind of iterate on the schema with a subset of the data. It's normal data engineering, I guess, right?

**[20:27](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1227s)** Yeah.

**[20:27](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1227s)** Do just some of the data. Start generic and then get more specific. Yeah.

**[20:32](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1232s)** Quick follow-up. Uh, when you say-

**[20:34](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1234s)** Oh, sorry.

**[20:35](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1235s)** The, um-

**[20:36](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1236s)** Yeah, what did he say?

**[20:37](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1237s)** Thanks.

**[20:37](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1237s)** Yeah.

**[20:38](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1238s)** When you say, um, uh, big versus small, you're talking ontology, not knowledge graph, right?

**[20:42](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1242s)** Correct.

**[20:42](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1242s)** Cool.

**[20:43](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1243s)** Yeah. That's right.

**[20:43](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1243s)** Can we-

**[20:43](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1243s)** So on, so talking about the ontology or the schema-

**[20:46](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1246s)** Okay

**[20:46](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1246s)** ... like the, how the graph is actually laid out rather than the number of each kinds of things, right? So starting there, iterating on that first, and then bring in all the data.

**[20:54](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1254s)** Yeah.

**[20:56](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1256s)** Cool.

**[20:56](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1256s)** Yeah.

**[20:56](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1256s)** What are your thoughts on the RAPTOR indexes, uh, representing indexes in a tree-based structure on, based on some hierarchy versus knowledge graphs? And what performs better in what scenarios?

**[21:08](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1268s)** That's definitely a g- a g-

**[21:10](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1270s)** Uh, the RAPTOR-based indexes, like, if you represent content in more hierarchical tree-based structures, and then you are having summaries in the hierarchical nodes.

**[21:19](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1279s)** Mm.

**[21:20](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1280s)** Searching through those versus knowledge graphs, which scenarios plays out better? Like, we should go with RAPTOR indexes versus knowledge graphs or ...

**[21:29](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1289s)** Yeah. The, the right answer is the annoying answer of it depends. [laughs] And so you should have your eval drive the structure, right? So come up with some eval. What are the, what are you actually trying to do?

**[21:38](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1298s)** What are the questions people are gonna ask? And it's the usual thing. The questions people ... that you're gonna ask or people are gonna ask should drive the data model, here the ontology.

**[21:47](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1307s)** But that also ends up meaning do you put things into summarization over communities, or do you have the knowledge graph representation of it? That's gonna be driven by the questions.

**[21:55](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1315s)** Yeah. Makes sense. Thank you.

**[21:57](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1317s)** Yeah. So if you can find your way to that, uh, workshop Neo4j, I've just pasted in an OpenAI key there. You're gonna end up needing that at some point, um, while we get this repo updated.

**[22:08](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1328s)** Mm-hmm.

**[22:08](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1328s)** And I guess at the meantime as well, I'll just answer any arbitrary questions you have.

**[22:12](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1332s)** I do. Yeah.

**[22:13](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1333s)** Disambiguation.

**[22:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1334s)** Yeah.

**[22:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1334s)** There are two channels. One is Neo4j ... Workshop Neo4j, and the other one Workshop Neo4j 2025.

**[22:20](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1340s)** Yeah. It's neither of those.

**[22:21](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1341s)** Really?

**[22:21](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1341s)** It's the Graph Analytics Workshop.

**[22:23](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1343s)** What? Is it yet another workshop name?

**[22:24](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1344s)** No, I know. I've done so many different workshops lately, like, it's ... Yeah. I'll clean up the repo.

**[22:28](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1348s)** Okay. So we-

**[22:29](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1349s)** The Slack channel

**[22:29](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1349s)** ... The Slack channel, yeah.

**[22:30](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1350s)** Oh.

**[22:31](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1351s)** No. So-

**[22:32](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1352s)** Oh, you have a Slack channel for more than that.

**[22:33](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1353s)** There's a Slack channel in the AI engineer's workspace.

**[22:35](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1355s)** Oh. Oh, sorry.

**[22:35](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1355s)** There's two.

**[22:36](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1356s)** Yeah. One-

**[22:37](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1357s)** Okay. So it should be the workshop neo[REDACTED:generic_id], not the workshop-neo4j2025.

**[22:42](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1362s)** Okay.

**[22:42](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1362s)** I didn't realize there was yet another one. Okay.

**[22:45](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1365s)** All right.

**[22:49](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1369s)** All right.

**[22:51](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1371s)** Yeah. Thank you, Devin, for putting in the, the GitHub link. Where were you?

**[22:54](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1374s)** Oh, I know. Hold on. Hold the phone, because

**[22:59](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1379s)** let me do this.

**[23:04](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1384s)** So one of the things that we're gonna end up exploring here, and we, we touched on this a little bit this morning, um, some of the motivation behind both GraphRAG and then also doing graph analytics on top of the graph.

**[23:13](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1393s)** One of the aspects I, I always like to call out, and it isn't as, as obvious, I think, until you ... gets pointed out, and then it's super obvious, is that part of what we're doing is for the core data you start with, particularly with unstructured data if you're doing chunking of course, that by using GraphRAG and

**[23:31](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1411s)** graph analytics, you're expanding the number of answerable questions for the same base dataset. That if you would say roughly for every chunk you've got, you can answer one question, right?

**[23:42](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1422s)** And it's being linear. Number of chunks equals number of questions you can answer. If you would think for every chunk you've got, you do the... And this is the upper bounds.

**[23:50](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1430s)** Take every pair of chunks, do, do the Cartesian product of all the chunks. Say, what do these two chunks have together, have in common, or how are they different?

**[23:58](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1438s)** Create relationships or don't create relationships in them. In the upper bounds, that is now, you know, N squared number of possible connections. Every time you do that, that's new information that's possible.

**[24:10](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1450s)** So now you've got an order of magnitude more, you know, questions that can be answered. Once you've got everything connected, you can then also do the community detection stuff that they touched on this morning, and we'll get into maybe a little bit today as well, that now that you've got all these chunks connected, it's not just the

**[24:24](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1464s)** pairwise connections that are new information, it's the subsets that are through those connections that also can answer new in- bits of information. So that if you have, if I'm in the graph and you're in the graph and you're in the graph, you know, or you over there, whoever, maybe [REDACTED:email_address], that it's not just us individually, but, like,

**[24:42](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1482s)** how we're related and who we know, the connections between us and the connections across everybody else, all that ends up being slices of the graph that are particular to the individual places that you've started.

**[24:53](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1493s)** That ends up forming all this... It's not the full power set of all the subsets within the set, but it's hugely amount. Like, if you started with, like, 10 chunks, by just going to the pairwise connections, you end up with 100 answerable questions.

**[25:07](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1507s)** Wow.

**[25:07](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1507s)** And once you start doing the, the sub-communities, so the subset of all the sets, at the upper end, it ends up being exponential.

**[25:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1515s)** Mm.

**[25:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1515s)** This is the power of graphs.

**[25:16](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1516s)** Yes.

**[25:17](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1517s)** It's two to the N instead of N squared. [laughs] Right? We do love math.

**[25:21](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1521s)** Thank you, ABK. [laughs] Um, okay. So we have pushed... If you have pulled, you will want to refresh this pull, uh, this fork. So, um, what you're gonna see is a few different things.

**[25:31](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1531s)** One is, uh, I do have a link actually to the slides. And then, um, w- actually, we're not doing Docker. You can ignore that. Um, but when we go down to the bottom in connecting to Neo4j AuraDB, you're gonna see the link to, um, you're gonna see the link to console.neo4j.io.

**[25:50](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1550s)** So we're gonna have everybody go there. When you get in there, um, you're gonna create a new instance. So we sh- oops, sorry.

**[26:00](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1560s)** Yeah, it's console.neo4j.io.

**[26:04](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1564s)** Uh, where do we get the link?

**[26:05](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1565s)** Uh, this is in the README in the repository. Do you not... Let me see. Do, do, do, do, do.

**[26:11](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1571s)** Slack channel.

**[26:11](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1571s)** Is it in the Slack channel?

**[26:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1574s)** Which link [inaudible]

**[26:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1575s)** Which, which Slack are we? Are we 2025?

**[26:19](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1579s)** Not the 2025.

**[26:20](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1580s)** We are not 2025. We're old school. We're not 2025. We're either in the future or deep in the past, but we are not right now. All right. We're the other one.

**[26:31](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1591s)** Um, so when you go in there, you're gonna have a couple of different options for free tiers. One is, um, the Aura Free in- the Aura Free, which is smaller, doesn't work as, it doesn't have as much of the optimization as the Pro trial.

**[26:45](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1605s)** So we're gonna be using the Pro trial today. Um, I believe it's 14 days right now on the Pro trial. But you can, if you wanna work on your own project later, go in and start an Aura Free instance as well.

**[26:55](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1615s)** And, um, that, as long as you're querying it every so often, like, it'll stay open, and it will always stay free. Yes.

**[27:05](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1625s)** Sorry, is there a preference on the cloud provider?

**[27:05](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1625s)** What's that?

**[27:06](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1626s)** Is there a preference on the cloud provider?

**[27:08](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1628s)** Um, no. It's your choice. Your choice.

**[27:12](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1632s)** What was the question?

**[27:13](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1633s)** Oh, sorry. The question was, "Is there a preference for cloud provider?" And I said, no, there is not. The more you spread it out, the easier it is. We move along.

**[27:24](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1644s)** Um, yeah, so you're gonna s- get the free trial up and running. And so, um, what that is gonna look like, when you create the instance, you're gonna see a couple of options.

**[27:35](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1655s)** You're gonna go with the AuraDB Professional. We're not taking your credit card, we're not doing anything. Eventually, it'll turn off. Um, but it just is the most robust version that we have.

**[27:43](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1663s)** So I guess it's seven days. Seven days. So you're just gonna try that for free, and you're gonna get that up and running. Why do we still have an AuraDS button?

**[27:52](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1672s)** No? Okay. All right. Don't worry about that. Yes.

**[27:55](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1675s)** I see, I see on there, like, um, build a graph for an application before you even get to that point you showed.

**[28:02](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1682s)** Oh, yeah. Um, onboarding.

**[28:04](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1684s)** Onboarding.

**[28:05](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1685s)** Sorry. Um-

**[28:06](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1686s)** What was the question?

**[28:06](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1686s)** Yeah, just past... I mean, it's gonna ask you some questions. You can just, like... It does that thing where it makes you make the graph thing.

**[28:12](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1692s)** Oh, yeah.

**[28:13](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1693s)** Sorry.

**[28:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1694s)** It has to make, make a graph of-

**[28:16](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1696s)** Yeah, it does... I mean, anything is fine. Like,

**[28:19](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1699s)** don't tell anybody, it's a marketing thing. Like, just pass through it.

**[28:24](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1704s)** We want to just get you enabled. Um, and then when you go through, you can just use the default. It's gonna default to four gigs. Um, you know, if you wanna name your instance, you may.

**[28:34](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1714s)** One of the things that's going to... You can definitely turn on graph analytics and vector optimization if you want. Um, and then just click Accept, and, and it'll start up your instance, and it'll take a couple of minutes.

**[28:46](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1726s)** Once that instance is up and running, we'll get you to the dump, and we'll get that loaded in. So I'm just gonna give everybody a couple of minutes to work on this.

**[28:54](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1734s)** If you get stuck on this process, just raise your hand, 'cause I've got lots of my people, my Neo4j people, wave.

**[29:02](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1742s)** Alexi, that's you too.

**[29:03](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1743s)** Also Alexi, that's you.

**[29:03](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1743s)** Wave. [laughs] Yeah, yeah. Yes, you're being... He's being called on in class, right? Um. [laughs] He wasn't asleep, so that's good. He was just working. Um, yeah, so if you get stuck on anything, just let us know, okay?

**[29:16](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1756s)** Uh, what I can do while we're, while y'all are getting that up and running is I can show you a little bit about what is inside of our database.

**[29:25](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1765s)** Um, the, the console, it makes it really easy. Not only do you have access to your instances, you have access to graph analytics, but, um, you know, the basic IDE, which is the query, uh, will be connected as well.

**[29:38](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1778s)** So got one of each. Let's see what's in the database. Oh, I... No, that's right, I, I emptied it because I wanted you guys to be able to, like, do the dump with me.

**[29:51](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1791s)** Okay. Oh, no, there it is. Okay. All right. Okay, so we've got the query, and in the query, for those of you who love your Cypher, you know, we can say RETURN n LIMIT 10.

**[30:04](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1804s)** Um, all the Cypher that we're using today, like I've already, I've already got in the notebooks. Um, but what, then what you'll see is when, when you do a query, querying in Cypher is really all about the pattern.

**[30:17](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1817s)** So in this case, I'm just doing a MATCH (n). You prob- probably can't see that.

**[30:20](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1820s)** Yeah, I was gonna ask. Is it-- Can you zoom in, okay, now?

**[30:21](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1821s)** Yeah, let me... Yeah, I'll fix it. Hold on. I gotta make this so people can see all the things. See, oh, oh that, no, that's not gonna work. We gotta zoom in.

**[30:32](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1832s)** Um, sorry.

**[30:34](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1834s)** Sorry.

**[30:34](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1834s)** Yes.

**[30:35](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1835s)** Um, I think I don't see the option to like [inaudible]. I had already an account, so.

**[30:40](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1840s)** Oh, okay, okay. Um, if you already have an account-

**[30:45](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1845s)** Oh, yeah. If it's-

**[30:45](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1845s)** Oh, you know what you can do? Um, if you already have an account, one of the things you can do is you can log back in, and if you change your email to your email plus like workshop before the @ symbol, it'll give you a fresh account.

**[30:59](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1859s)** So like if, if like mine, if I'm like [REDACTED:email_address]@ you know, Google, if I do [REDACTED:email_address]+[REDACTED:email_address], it'll still be your email address. It'll still go to you, but it will be seen as a new account.

**[31:11](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1871s)** So that's another option.

**[31:12](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1872s)** So I just need to create a n- new account?

**[31:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1874s)** Yeah, just create a new account.

**[31:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1875s)** Okay.

**[31:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1875s)** It'll make your life easy. Has anybody been able to get their, theirs up and running?

**[31:24](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1884s)** Ish? No? Yeah? Maybe? It's so interesting 'cause lately I've been noticing like s- people are so interested in engaging in conversation. There's, uh, less of that. But we definitely don't wanna leave anybody behind, so we'll let y'all do that.

**[31:36](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1896s)** So, but just to understand what is actually happening inside Neo4j when you're working with it, um, we run these, we run these patterns, right? So similar to, you know, SQL, like the good news is it's very user-friendly, Cypher.

**[31:50](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1910s)** Um, and we live in the age of like vibe coding and LLM, so like there's plenty of help for all this within our copilots. Um, but w- depending on what you get back, in this case, you can look at it as a graph, you can see the table, um, or you can see, you know, just the raw

**[32:07](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1927s)** values, but the, the graph itself. So, um, in this case, we're looking at a particular document, which is actually, you know, we call it a document, it's really the chunk.

**[32:16](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1936s)** Um, I will tell you that what we have in our-- What we, the data that we're working with is from a project that we actually have live, um, and it's called Agent Neo, and it was built a while ago now with, uh, by some of the guys who were helping build the first RAG application on our graph

**[32:35](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1955s)** data science platform, um, and our knowledge share there. So this has been in play for a while, but when we look at the data model itself, right, what you're gonna see is what I talked about before, right?

**[32:45](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1965s)** That application understanding. So we've got a session. So somebody logs into the application, they start a conversation, they have their first message, right? This is the user prompt. Then that prompt is going to get an answer, right?

**[32:59](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1979s)** There, there's a message that comes back from the assistant, and then that assistant is going to be going out and pulling in context documents, right? So it's gonna do your cosine similarity.

**[33:10](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=1990s)** Who does Euclidean? I don't know. It's a thing, I guess. Um, does your cosine similarity, and it's gonna bring those documents back, and y- we're gonna start to see the chain of what that conversation looks like, right?

**[33:22](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2002s)** So this is that application base, and then these are, these are the chunks. So it's really just what we looked at in that previous view, but just to show you what it actually looks like.

**[33:33](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2013s)** So what's in this? You know, lots of documents from our documentation, developer blogs, support. Um, we, this was early on, our earliest chunking. We had a five-twelve chunk size.

**[33:45](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2025s)** Um, we used a LangChain recursive splitter, so it was pretty early on. Um, let me see. Hold on a second. I wanna show you.

**[33:53](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2033s)** Where are my... Oh, that's not what I wanna show you. Where did it go? Mm-mm-mm-mm. Here we go.

**[34:04](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2044s)** All right. So once the, the system actually starts running, what you see is this is, this is actually one user having two different conversations. This is their first conversation.

**[34:16](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2056s)** This is their second conversation. The first question is, "Can you build graphs for me?" And then the next one was, "What is GDS?" And then you see the beginning of what that response was.

**[34:27](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2067s)** "Yes, I can build for you. GDS stands for..." Um, and so you can, just to give you an idea of how this starts to build out. Now, this might look a little bit frightening, but I'll walk you through what we're actually looking at.

**[34:39](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2079s)** So what does it mean when we start looking in practice? So this is the same user, right, with those initial two conversations. Um, what does graph data science, uh, yeah, what is GDS?

**[34:51](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2091s)** This is also what is GDS, and then can you build graphs for me? And what we're looking at here is these are the conversations, and these are the context documents that are being brought in.

**[35:01](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2101s)** And what's interesting or w- plausible, it makes sense, this person asked the same opening question, so it stands to reason that these same documents are going to be used in both of these first responses, right?

**[35:13](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2113s)** Makes sense. Then what we find is this person's next conversation says, um, "How can I have-- How can I learn m- more about GDS?" is their follow-up question, right?

**[35:26](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2126s)** And that makes sense that it's going to now share things with can you build, because this person is then having their next prompt, which is... Oh, no, that, that one just stopped after one.

**[35:38](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2138s)** But what I wanted to show you is that what we see here is that in this middle conversation, the conversation started out in this area of information, right? It started out in what is GDS, what are some of the basics, but then the conversation went into something similar to someone else.

**[35:56](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2156s)** And the reason that we want you to see this is you wanna be able to see how are the conversations connecting to the data itself. Because what we're gonna start to see is we're gonna start to see that it's not just about a [REDACTED:marital_status] row, it's not just about a vector.

**[36:11](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2171s)** Because the way the documents are used and the way people travel through your data gives you information about what they're using. The reason that becomes helpful is when you're trying to manage at scale, how do I know with all these documents, what are the ones that I should even be looking at?

**[36:26](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2186s)** What is it that people are constantly going back to? What are the areas of knowledge where things are happening? And so what we're seeing here is that these elements right here were in both answers, right?

**[36:38](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2198s)** So you see this first question had... This first response had context, and this had context. So it was in both of those. These are individuals. These over here were only in this one.

**[36:47](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2207s)** Some of those were only in that one. You can imagine, like, how quickly this gets very, very hairy.

**[36:54](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2214s)** Oh, where did it go? Nope. I guess that's it. I didn't have the extra one. Um, so the, the point is, we can, we can start to understand the movement of what's happening.

**[37:04](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2224s)** Is there a question? Someone? No? Okay. Anybody have any questions so far? Ponderings?

**[37:12](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2232s)** Waiting till we get to juicy things. Yes.

**[37:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2235s)** Are the pink ones, uh, chunks of documents?

**[37:17](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2237s)** Yes, yes. The pink ones are the chunks. The orange is the user prompt. The tan is the, um, the, the RAG application's response.

**[37:30](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2250s)** So you can already see how it's starting to connect to the system itself, right?

**[37:35](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2255s)** So let me get back on point here. We got things. We got things, things, things, things, things. Okay.

**[37:42](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2262s)** And sorry, are you storing-

**[37:43](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2263s)** Yeah

**[37:43](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2263s)** ... the entire chunk into the graph? And how performant is that, and when does performance become a concern?

**[37:49](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2269s)** Yeah. So what we're gonna see is we are actually, we do actually have the chunk. Um, our chunks are pretty small. Um, I... The size of the, of the text doesn't really change the performance, does it?

**[38:04](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2284s)** Like, as far as, like, once it's stored in the property. It's really the traversal that is where things get-

**[38:09](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2289s)** For most chunk sizes, it's fine, because most chunks are, like, in the K at most. It's not megabytes of chunk.

**[38:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2294s)** Right.

**[38:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2295s)** If it was megabytes, then it's like, okay, that becomes problematic.

**[38:17](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2297s)** Yeah.

**[38:18](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2298s)** It's-

**[38:18](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2298s)** I mean, but it would be that for any-

**[38:19](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2299s)** It's, yeah

**[38:20](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2300s)** ... database, I would imagine.

**[38:20](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2300s)** It's the same thing. Yep.

**[38:21](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2301s)** Yeah. Um, but what we see is, is, like, you know, we said we had these properties. So for this particular document, um, I've run some of these things already, but we've got the document, we've got the text, and we have the embedding.

**[38:35](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2315s)** The embedding is actually a property of the node itself, and that's one of the things that makes it really easy, is that you don't have to have a separate vector database, right?

**[38:46](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2326s)** The vector is actually stored, and then the vector index is built on top. So once you get all those vectors in, you can run the vector index. And people do really interesting things with vector indexes, for sure.

**[38:55](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2335s)** Um, so this is where... Well, well, that's not what I want. This is where we start.

**[39:01](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2341s)** Yes.

**[39:02](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2342s)** Question, question in the back.

**[39:03](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2343s)** I think, I think I have a question. So, um-

**[39:05](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2345s)** You definitely have a question

**[39:07](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2347s)** ... I don't know. I don't know. [laughs]

**[39:07](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2347s)** Whether I have an answer is the only thing that's up for debate.

**[39:10](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2350s)** So let's assume, right, um, I have very large, let's say, legal documents.

**[39:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2354s)** Mm-hmm.

**[39:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2355s)** Right? Which I'm trying to do something very similar.

**[39:17](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2357s)** Yeah.

**[39:18](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2358s)** Um, and I do these chunkings, you know.

**[39:20](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2360s)** Yeah.

**[39:20](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2360s)** Would I... Are you saying I would store the chunks in Neo4j? I would not store the vectors in a vector database, but I would also store that in Neo4j.

**[39:29](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2369s)** Yeah.

**[39:29](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2369s)** Um, how would that be from a performance standpoint over time? Like, assuming your system continues to grow, um, wouldn't there be a performance impact?

**[39:39](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2379s)** Um, I don't know. What... Would you know what the largest RAG application is that we have in production in clients right now?

**[39:46](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2386s)** It's a good question. I don't know. I know that it's, like, you know, tens of millions, you know, seems fine. Once you start to get into hundreds of millions, you might start to have to worry about, like, what, how to scale past that.

**[39:56](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2396s)** Yes.

**[39:56](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2396s)** And does it still query across for the similarity across all of the embeddings?

**[40:01](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2401s)** Yeah. I mean, so it depends. So it... What it will do is it will look across whatever the vector index is that you have. And there are people who, I said, they do some really interesting things with vector indices.

**[40:11](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2411s)** So, um, I've seen people who, like, have multiple vector indices, depending on what the use case is. So w- when you, when you create the vector index, you actually just do a query, and you say, "Okay, for all of these, create an index on all of these nodes."

**[40:27](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2427s)** And so that's one way that I definitely know people have been doing it. So they'll have multiple indices that already sort of pre-sort or pre-filter what's going to be part of what's coming back from the vector index.

**[40:38](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2438s)** So, um, I know one of the ways I've seen people do it is from a governance perspective. So there's certain data that they want available to everybody, certain data they don't, and they manage that from the vector index.

**[40:49](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2449s)** One more question.

**[40:50](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2450s)** Yes, please. I'll let you go for a third, really. [laughs] [laughs]

**[40:55](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2455s)** Um, the other question is, if we had documents that actually contained images-

**[41:00](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2460s)** Mm

**[41:00](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2460s)** ... and we wanted to somewhat have a relationship between the text and images, how would you do it here? Does that make sense?

**[41:07](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2467s)** Yeah, I mean, normally, multimodal, I think most of the time they keep the images separate, and then there's a, there's an embedding of the image-

**[41:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2474s)** Yeah

**[41:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2474s)** ... on the node.

**[41:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2475s)** That's right. That's right.

**[41:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2475s)** Yeah.

**[41:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2475s)** Yeah, so you, you put the images, like large media files, you would put that in an S3 bucket or something. You still wouldn't... You wouldn't put that into the database.

**[41:22](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2482s)** So you'd have a URL to the S3 bucket, but you can put the embedding into Neo4j, so on the node.

**[41:27](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2487s)** Yeah.

**[41:28](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2488s)** Yeah.

**[41:28](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2488s)** Yeah. We actually have an example of that. Yeah.

**[41:31](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2491s)** Um, I have a question on, uh, for, like, normal vector indices, right? You have, um, like, multilayered, uh, architecture to kind of, um, query faster.

**[41:41](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2501s)** Yeah.

**[41:41](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2501s)** Is this, is there something similar to that happening here that-

**[41:49](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2509s)** Yeah, I mean, it's not n- it's, I mean, it's mostly just be- the way that the database is actually built. Because of the way the queries run, because you're running on a pattern, um, you actually...

**[41:59](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2519s)** Like, I kind of call it a, it's like GPS search, where it's like start here, and then go find what you need to find, right? So, uh, I don't, I don't know if that's the best way to explain that, but, um, when you're running the query, it's going to be very specific.

**[42:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2534s)** So when you're thinking about, um, like, like how you're running the vector retriever itself, or you're talking about, like, when you're actually doing the retrieval from the vectors, yeah.

**[42:22](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2542s)** So there's a whole, um... I don't even know how many, how many retrievers there are right now, like eight different retrievers or something, um, in the, the GraphRAG package.

**[42:32](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2552s)** Okay.

**[42:32](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2552s)** Uh, it's a Python-based package. Um, so there are some... If you go to... Actually, a great place to go is graphrag.com. It's like an open, like, reference point, and it talks about some of the different types of retrievers.

**[42:43](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2563s)** So you can do pre-filtering, you can do post-filtering, um, you can manage it based on the index, which is another, like, easy way to do it. Um, you know, sometimes folks will have them where they have different hierarchies.

**[42:55](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2575s)** So, like, when you think about these large legal documents, right, um, there are ways that you can actually, like, create the chunks, but use the natural structure of the element as well.

**[43:07](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2587s)** So, like, we have a, an example we use with SEC data. Every time somebody files something with the SEC, you know, paragraph one is always this, paragraph seven is that, paragraph nine is that.

**[43:16](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2596s)** And so you'll take whatever that natural architecture is within the documents themselves, and then you can, you can leverage that as well. So one of the other great things about, um, these entities is that you can actually have more than one label.

**[43:32](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2612s)** Um, let me see. Oh, I gotta plug in. [humming]

**[43:41](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2621s)** So one of the things that you'll see is, so for this particular, this particular one, we see that it's a message, but it's also noted that it's the assistant.

**[43:50](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2630s)** So you have some nodes that are, that have more than one label sometimes. So it makes it so that if you wanted to go across all messages... But I know if I'm trying to understand, um, just the prompts from...

**[44:04](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2644s)** They're just the assistant answers or just the prompts, I don't need all of those messages. So by adding on dual labels, you can actually say, "Oh, I just wanna see these," or, "I just wanna see those."

**[44:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2654s)** So it, it, it allows you to get some of that nuance out of that complexity by leveraging multiple labels on a [REDACTED:marital_status] node. One of my favorite tricks, personally, but that's just me.

**[44:26](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2666s)** Sorry.

**[44:27](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2667s)** Yeah, I have a question.

**[44:29](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2669s)** Oh, hi.

**[44:31](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2671s)** So now, like, if you have one vector index-

**[44:33](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2673s)** Mm-hmm

**[44:34](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2674s)** ... but d- don't want to actually search the entire index, right?

**[44:38](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2678s)** Yeah.

**[44:38](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2678s)** So is instead like... Let's take this text, for example, or, like, content, for example.

**[44:42](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2682s)** Uh-huh.

**[44:43](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2683s)** You want to only search the content of few nodes-

**[44:47](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2687s)** Mm

**[44:47](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2687s)** ... via vector embedding. Is that possible?

**[44:50](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2690s)** I mean, there's a number of ways that you can do that. Um, you know, you certainly could... I mean, I, personally, I'm a big fan of multiple indices, just because I find them to be very efficient.

**[45:02](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2702s)** Um, that's one way to do it. Um, there was a question earlier about temporal issues. Um, you can also use, like, multiple vector indices to address that temporal portion as well, right?

**[45:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2715s)** So you can create an index from... Why is this? All right, it's starting up. Um, you can create a vector index so, like,

**[45:25](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2725s)** like, if we wanted to, like, if we wanted to have a vector index just on, you know, version 1.9 or version 2.6 or whatever, you could have that particular vector.

**[45:35](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2735s)** So let's just say I'm building, building a chatbot, and the, I know that the customer is currently running whatever version of something. You can use that as the, as the actual index that you're searching for.

**[45:47](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2747s)** So that's another way that you can, that you can address those kinds of things. Did that answer your question?

**[45:53](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2753s)** So it's just like, so it's just like multiple embeddings, I mean, multiple indices. So not one index, right?

**[45:58](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2758s)** I mean, I don't know. I don't know if engineering would agree with me, but from, like, a purely, like, practical, like, I gotta hack this and get it done, that's my go-to.

**[46:09](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2769s)** I mean, is there-

**[46:11](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2771s)** Yeah. I think that's the right approach right now with Neo4j. I, I, I guess you're asking about metadata filtering within the vector index, right?

**[46:18](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2778s)** Yeah.

**[46:18](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2778s)** Yeah, and so for us, the vector index is just an index. It's not a vector search.

**[46:22](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2782s)** Right.

**[46:22](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2782s)** Um, and so we don't do metadata filtering on the vector itself. We use the property graph itself for doing the filtering.

**[46:29](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2789s)** Right. So you do it before you create the index.

**[46:32](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2792s)** Yeah.

**[46:32](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2792s)** 'Cause the index is only gonna go to what's connected to it, right? Um, so it's just a-

**[46:37](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2797s)** So you'll, you'll still have the index, but then you can do predicates on top of the nodes you've found, and then you filter-

**[46:41](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2801s)** Yeah

**[46:41](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2801s)** ... after that.

**[46:42](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2802s)** Yeah.

**[46:42](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2802s)** Do the post-filtering.

**[46:42](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2802s)** So even within... W- once you get that, you can certainly filter in and around that as well.

**[46:46](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2806s)** Yep.

**[46:47](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2807s)** And if you look at, um, any of our, the vector retriever materials we have, like, we walk you through that. We've got, we got a new e-book coming out-

**[46:55](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2815s)** That's great

**[46:55](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2815s)** ... it's gone to print, it's happening, um, that specifically talks about those retrievers.

**[47:01](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2821s)** All right, multiple labels, multiple indices, all the good things. So let's do this. So for those of you who have... Let's go back to here. Um, the other thing you're gonna see on the README is you're gonna see this Neo4j dump file.

**[47:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2835s)** Um, this is the actual dump file from, from our database from last year, I think. Um, then so we're gonna, we're gonna give that to you. So you can download that file, and I'll show you how you can drop that into your...

**[47:29](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2849s)** Um, let's see. Sorry. [humming] All right, so when we go back to our instances, so you should see instance, instance 01 most likely. If you go on the right-hand side of there, there are three little dots.

**[47:45](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2865s)** What you're gonna see is Backup and Restore. So you're gonna click on Backup and Restore, and you're gonna take that dump file and either browse or just drag and drop it.

**[47:54](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2874s)** And it's gonna drop in, um, our, our version of the Neo4j agent, uh, Agent Neo

**[48:03](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2883s)** GDS- Application data, I guess. Thanks. Um, so yeah, so you just drag and drop it. It, it runs pretty quick. It'll load pretty quick. Um, and then what you'll see is when you go to query, you'll see this will start to populate.

**[48:21](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2901s)** The database information will populate, and it'll show you which nodes you ha- which nodes and entities you have. Um, it'll bring in some of the indices. There is... We did run some of the algorithms already, so I'm gonna show you how to run them so you can run them on your own.

**[48:36](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2916s)** Um, but in the, in the interest of time, we, we have run those already, so you'll see some of that. Some of them we'll, we'll do live here. They won't be there.

**[48:45](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2925s)** Is anybody able to load? Yes.

**[48:47](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2927s)** Can you repeat the file name [laughs]

**[48:49](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2929s)** Oh, yeah. So e- on the README, on the README in the repository, if you go all the way down to the bottom where it says Connect to Neo4j AuraDB, there's a Neo4j dump file that it'll take you to.

**[49:02](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2942s)** What, what do you do then next once you have downloaded it?

**[49:04](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2944s)** Oh, sorry. Yeah, and then you'll just download it from there. What's that?

**[49:10](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2950s)** How do you-

**[49:10](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2950s)** Oh, sorry. So when you're in, when you go to console, right, you should be seeing something like this,

**[49:19](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2959s)** right? And then on the right-hand side for your instance, you'll see three little dots. We're gonna click on those dots and you're gonna go to Backup and Restore.

**[49:30](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2970s)** And my data is yours. I give it to you.

**[49:33](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2973s)** I'm just dumping it right on you. All right.

**[49:38](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2978s)** Um, yeah, it's just easier. Nobody wants to load CSVs today. We have no time for these things. Um, yeah, and then from there you can go straight into the query.

**[49:48](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2988s)** So when you go to query, you should see that it's populated. Is there anybody having trouble loading the data that wants to load the data?

**[49:57](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2997s)** It's still uploading.

**[49:57](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2997s)** It's still uploading. Okay. What's that?

**[49:58](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=2998s)** I couldn't find where in the README the dump file is.

**[50:01](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3001s)** If you, if you... Did you... Y- you might have had to re-pull because I, I... If you re-pull the repo.

**[50:08](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3008s)** Oh.

**[50:08](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3008s)** Yeah, I had to update it 'cause, you know. I'm well-intentioned, but sorry. [laughs] Yes.

**[50:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3015s)** Um, when I've, uh, restored the dump file-

**[50:19](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3019s)** Yeah

**[50:19](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3019s)** ... should I expect that it'll work in, like, a few minutes?

**[50:22](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3022s)** Yeah, it should. Let me see what you got.

**[50:24](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3024s)** Um, it keeps doing the loading and reloading.

**[50:26](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3026s)** It's still loading.

**[50:27](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3027s)** So that's normal. There's, like, a latency of a minute.

**[50:28](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3028s)** It shouldn't be too slo- oh, what is... Oh.

**[50:32](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3032s)** You're probably having network issues.

**[50:34](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3034s)** Yeah. Um, the Wi-Fi is pretty slow before the-

**[50:36](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3036s)** Oh, sorry. Yeah. That's always the, the challenge with these things. Um,

**[50:43](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3043s)** yeah, Wi-Fi. See, this is why we always have it loaded. I also have it loaded on my desktop because that happened to me recently. I was somewhere and I'm like, "There's no Wi-Fi at all, and I have to present."

**[50:54](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3054s)** So I also have Neo4j Desktop, so if anybody ever, you know, you wanna go local, you wanna stay on-prem, you don't want any up in your business, you can also, like, stay off the cloud and go local.

**[51:03](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3063s)** Also an option. Um, let's see. Where are we? So what are we gonna do here? All right, so I'm gonna go into... So within our notebooks, we have three different notebooks.

**[51:18](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3078s)** One is, uh, the Get to know your graph, and we'll start there. Oh, I don't need this. Um, and really it's, like, all this is gonna do is you'll, you'll run it, you'll do your pip install of all your requirements, and then what you'll h- what...

**[51:33](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3093s)** Oh, wait, I need to give you... Is the OpenAI key on here, too? Hold on.

**[51:37](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3097s)** Oh, I put it in the Slack channel.

**[51:39](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3099s)** Oh, it's in the Slack channel. Okay.

**[51:41](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3101s)** So anybody can find it anywhere in the conference. [laughs]

**[51:43](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3103s)** What's that?

**[51:44](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3104s)** Enjoy. [laughs]

**[51:47](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3107s)** Security, you know. So when you, when you set up your database, they should have given you the opportunity to download your credentials.

**[51:54](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3114s)** Yes. I've set that up, but then-

**[51:55](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3115s)** Got it

**[51:56](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3116s)** ... it's giving me probably not found something.

**[51:59](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3119s)** Um, what is this not, not supported, supported. Oh, um, did you drop the... So you have to drop... Uh, d- I, sorry, I skipped a spot. You do need to drop the, those credentials that you downloaded into your en- your .env file.

**[52:12](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3132s)** I did that already.

**[52:13](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3133s)** So you did that. This is your .env?

**[52:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3134s)** Yeah.

**[52:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3134s)** Okay. And then-

**[52:16](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3136s)** I thought I did it. It's just-

**[52:17](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3137s)** Just pasted it. Yeah. That should be...

**[52:20](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3140s)** I mean-

**[52:20](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3140s)** Let me see

**[52:21](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3141s)** ... I'm trying the .env file.

**[52:26](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3146s)** Yeah, there, it's right here. Yeah, you got that. Um, what is it actually? Is the actual error?

**[52:32](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3152s)** Did you do it?

**[52:33](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3153s)** Not yet.

**[52:33](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3153s)** Is it just Wi-Fi?

**[52:35](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3155s)** Yeah.

**[52:36](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3156s)** What does it say down here? Scheme bolt.

**[52:39](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3159s)** I think it's just finding-

**[52:40](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3160s)** Oh. Yeah, um-

**[52:42](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3162s)** The URI. I was just thinking-

**[52:43](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3163s)** Yeah, the URI should be in your credentials.

**[52:44](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3164s)** Exactly. I was just, I was just thinking I'll just-

**[52:47](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3167s)** Yeah

**[52:47](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3167s)** ... copy and paste it inside the-

**[52:49](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3169s)** Sounds like a-

**[52:49](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3169s)** It should be, it should be... It, I would take a peek at it. ABK, can you take a look and see-

**[52:54](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3174s)** Yeah

**[52:54](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3174s)** ... what's happening here? All right. So, um, yeah, so again, the, the API key is there. W- we're not using it actually that much today.

**[53:10](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3190s)** Um, but one of the things that we have, obviously, is we need to ha-... Oh, God, you can't see anything. This thing, oh. You can't see anything. Oh, goodness, well, that's overwhelming.

**[53:22](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3202s)** That's more reasonable. Okay. Is that good? You guys can see? We're good? Okay. Um, yeah. So the basics, obviously, we're importing os. We're bringing in our, our environment variables.

**[53:32](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3212s)** Um, you see the Python driver, right? This is our classic Python driver, and then what I like to do is I like to just do a run query, um, uh, function just because it just makes it easier.

**[53:45](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3225s)** Like, I, I just like it. Um, you don't have to do it this way. You could just do driver.session, but, um, that's just how I like to do it.

**[53:53](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3233s)** And then when you run this, it'll see that, yes, you are actually connected. Oh, let's see. Maybe I should actually run everything. [humming]

**[54:03](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3243s)** Now we're connected. Okay. Um, the first thing that we're gonna do is we're just gonna take a look at what is actually in the database. So in this, um- APOC actually stands for Awesome Procedures on Cypher, which I just think is hilarious.

**[54:19](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3259s)** I think there's a double meaning on APOC too, but we'll have to ask, um... Isn't there an A- another APOC meaning something? I don't know.

**[54:25](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3265s)** It had something to do with Matrix and Neo.

**[54:27](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3267s)** Yeah, some, some Matrix-y thing. Um, but what this is gonna show you is we start out with 17,000 nodes, right? We have 774,000 relationships, um, seven different labels, and 27 different relationship types.

**[54:44](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3284s)** What does this tell us? What it tells us is, obviously, we got a lot of data. It's actually not that much really, um, you know, for something small. Um, but you know, like, almost a, a million relationships.

**[54:55](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3295s)** And so really what you... We're running this just to make sure that everything is loaded. So if, if everybody who has loaded their data, are you seeing these numbers?

**[55:04](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3304s)** Anyone? Anyone? Maybe? Maybe not. No?

**[55:08](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3308s)** Which notebook is this from?

**[55:10](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3310s)** Okay, this is... Let m- I will take you back. One moment please. Hold the phone.

**[55:16](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3316s)** There are three notebooks inside the notebooks folder inside the repository. So... Oh.

**[55:25](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3325s)** You may have to re-pull it. I pulled it up again. Oh, you did? Yeah. Huh. And then this is the only one. Huh. And then- That's all right ...

**[55:33](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3333s)** this is the website, right? Yeah. Yeah, this is not... Can you reload this? Okay. 'Cause it was updated. Yeah, I, um, I didn't re-pull it. That's why- That's so weird

**[55:44](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3344s)** So if you're having trouble getting the connection to Neo4j happening, it could be that it's not loading-

**[55:48](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3348s)** Yeah, the-

**[55:49](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3349s)** ... the .env file. It's easier to just copy the values into the cell where it's loading from the environment.

**[55:54](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3354s)** Yeah, you can do that too. Yeah. Yeah.

**[55:55](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3355s)** That's my advice.

**[55:56](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3356s)** Yep, that's actually really good advice. Um-

**[55:59](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3359s)** Can you send, upload the dump file. I'm not able to download from-

**[56:01](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3361s)** Uh, I'm uploading it to the Slack channel right now.

**[56:04](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3364s)** Okay. Thank you.

**[56:05](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3365s)** Thank you. What's your name?

**[56:06](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3366s)** Caleb.

**[56:06](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3366s)** Caleb to the rescue. Thank you, Caleb. Everybody, round of applause. Round of applause. [clapping] You're that helpful guy at work, aren't you? You're like, "Oh, I can just do this thing.

**[56:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3375s)** It'll make it easy for everybody." Thank you, Caleb.

**[56:18](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3378s)** Naia is also uploading it.

**[56:19](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3379s)** Naia also. Naia, round of applause. We love Naia. You probably see if you're... If you're from San Francisco, Naia is all places, as is Alexi. They're around all the time, so hopefully they're familiar faces for you all.

**[56:32](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3392s)** Um, so yeah. So the first one is just really meant to get you to connect to the graph and make sure that your connection is working, um, and just showing you how you can get some basic summary statistics.

**[56:44](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3404s)** Um, you know, one of the things that we can do is we can preview some of these documents. Um, so again, this is our data model just to get you familiar with what we're looking at.

**[56:54](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3414s)** And then let's move on to our... Notebook number two is where things gets, get more exciting. Um, in notebook number two, what we, what we're looking to do is we're looking to actually start leveraging these algorithms for...

**[57:13](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3433s)** Uh, where am I? Okay, so when we talk about graphs, like, ultimately what we're trying to do is we're trying to help you do these things at scale. We're trying to help you be successful in production, and we're trying to help you get the best possible outcome from the applications that you're building.

**[57:28](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3448s)** And the way that I, that I suggest is my little moniker, which is connect, cluster, curate. To your point of how do we actually manage this at scale, what does that look like, what do we do, um, what we have in these notebooks walks you through this very, this process.

**[57:43](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3463s)** The way that it works is we start out by running KNN on similarity. So we take the embedding for each of those documents, and we create a, we leverage a, a similarity score.

**[57:54](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3474s)** So, um, basically we, we take a K of 25, we run KNN, and we understand, we start making connections among very similar documents, right? You'll see why we do that in a minute.

**[58:07](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3487s)** But what this does is it l- sets us up for the next step, which is community detection, also known as clustering. Um, and what it allows you to do is it allows you to group these like items so that you can manage them together, right?

**[58:24](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3504s)** It's very hard to look at any one and know what's happening, but we can certainly look at all of the things. And then finally, what it leads us to is we curate the grounding dataset via these techniques that work at scale.

**[58:35](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3515s)** So this is a similarity graph of context documents, um, you know, connected to their source URLs, right? So it makes sense that there's a lot of overlap and similarity 'cause they're coming from the same source.

**[58:47](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3527s)** And you may be saying, "Well, if they're all the same, like, why do I need to know that they're similar? How does that help me?" Well, it helps you in a few different ways.

**[58:55](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3535s)** Uh, what with the... Oh, this thing's going crazy. Um, what I first wanna talk about is I wanna ta- w- talk a little bit about the math and the understanding of how community detection works, right?

**[59:06](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3546s)** Um, I promise you there's no calculus and there's no quiz. Um, but when, uh, mm. So, like, if we're looking at this doc- You know, we're looking at a few different friends, a couple of friend groups.

**[59:16](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3556s)** Like, it's pretty clear. Like, there's one clique, there's another clique. It's pretty obvious, right? Like, that seems reasonable. And then when we start getting bigger, like, these are, these are similar, and what we're seeing here, this is actually...

**[59:28](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3568s)** These are actually sized by PageRank, which is an important score. Um, and they're still like, it still seems pretty obvious. Like, yeah, they're clustering together. Like, it's still pretty logical.

**[59:37](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3577s)** Like, I get it. Um, but anybody who has worked with graph knows that it never looks like this. Has anybody ever actually seen anything that looks this tidy? No.

**[59:49](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3589s)** Never. 'Cause it looks like this, right? This is what we're actually looking at, right? In this case, what we've got is we've got all these different nodes. They're sized by PageRank, and then the edges are weight- They're weighted edges, right?

**[1:00:03](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3603s)** It's very, like, the hairball, people call it, um, the bowl of spaghetti, whatever it is. And so, like, it's very complex, so how do we actually find things that work?

**[1:00:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3614s)** How do we actually run commu- Mm. Mm. Oh. Oh, my God, it's so sensitive. My goodness. Um- This is the boring math part, but just so that you understand like what is happening under the hood.

**[1:00:26](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3626s)** So when you're doing clustering in graph, it's based on something called modularity optimization. And a community is high modularity, right? It's modular, makes sense, right? When the items within, or the connections within it are highly interconnected with each other and have a very low connection to things outside, right?

**[1:00:46](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3646s)** That's like the basics of the math. So what it's gonna do is the algorithm's gonna go through and it's gonna say, okay, for every node, is the modularity score gonna go up or is it gonna go down if I put the same label as my neighbor, right?

**[1:00:59](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3659s)** So does it belong with this group, or does it belong with that group? What does it do to the actual numbers, right? Louvain is a particular type of algorithm, and this is where it says it...

**[1:01:11](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3671s)** Yeah. That's exactly what we just talked about. So how does it actually work? So what it will do is it will start by giving a [REDACTED:marital_status] node a label, and then it does the calculation.

**[1:01:19](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3679s)** It says, okay, like let me figure out, does it go up or does it go down? And then it will do the first pass, and it'll say, okay, these are, these are the ones that are most li- most connected to each other.

**[1:01:30](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3690s)** And then it'll say, okay, well let me group and aggregate those and let me look at how many... You, what you see in step two is you see the number of connections between each of those clusters, right?

**[1:01:42](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3702s)** So when we look at it, so you know, it's pretty straightforward. The pinks and the yellows, there's three edges between them, but there's 14 within just pink, and there's two within yellow, and four within green, and 14 within blue, right?

**[1:01:55](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3715s)** So what it shows you is it's showing you that like there's a lot connected within and not so many on the outside, right? Pretty straightforward. That's pretty easy math, right?

**[1:02:05](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3725s)** Um, and then y- it just keeps going through, and then eventually it goes down. One of the things to know, um, there is another algorithm called Leiden. It is similar, but it, um, but if you need to work with unconnected graphs.

**[1:02:17](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3737s)** So depending on whether your graph is completely connected or not, there are different ones. But ultimately what it's doing is it's saying, you know, are, are these thing... Which of these things is not like the other, right?

**[1:02:28](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3748s)** So label propagation is a, is another way of doing clustering, and what label propagation does is it says, okay, I'm gonna assign a random label to something, or I ha- I know these labels and then I'm gonna go to the neighbors and I'm gonna say, "I'm gonna assign what this one is to its neighbors," and then eventually

**[1:02:47](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3767s)** we have these iterations where they converge, label propagation algorithm. Now the nice thing about the label propagation algorithm is it's actually one of the fastest clustering algorithms. So especially if you've got lots and lots of values and you wanna run something very big, it's a very fast way to do it.

**[1:03:04](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3784s)** Um, if you need something that's like highly nuanced, it's worth spending the time and the computation to use one of the other algorithms. But what I wanna do is I just wanted to, to show you what this looks like because label propagation, it's...

**[1:03:17](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3797s)** And modularity does the same thing. It's really looking for density. It's looking for density in those graphs. So when we think about, you know, the, the craziness that we see here, like even in this, like you can see like little pockets of density, right?

**[1:03:31](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3811s)** We see these pockets of density. I always like to take the soft eye when we look at graphs. Um, and so that's what, that's what's happening with the math under the hood, right?

**[1:03:41](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3821s)** So what does this actually mean in our, in our code? So what we've got is... Let me close this out. Da, da, da, da, da. So what we're gonna do is the first thing you do is you're gonna run the KNN.

**[1:03:55](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3835s)** So you run the KNN on similarity. Obviously we connect as always. Um, there is a weird little thing you have to do where you have to create an empty relationship, but don't worry about that, like I gave it to you.

**[1:04:06](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3846s)** Um, but that's a little, little pe- what? Um, that's probably 'cause we don't need that. Um, but then we run the query, and I just wanna walk through how the query is actually built and what it looks like.

**[1:04:17](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3857s)** So the first thing that we have is... Do I have my... I wanna, I wanna see this. Sorry, somebody's got a question over here. Yes. Then, then, then over there.

**[1:04:27](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3867s)** Caleb. All right. There we go. There we go. Did you have a question?

**[1:04:33](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3873s)** Yes.

**[1:04:34](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3874s)** Yeah.

**[1:04:34](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3874s)** Uh, in there that says there's no procedure with gds.graph.project.

**[1:04:39](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3879s)** Mm. [laughs] graph.project. Why? So just to go over like what, what, what the process is when you're, when you're actually, um, running the algorithms. The first thing you need to do is you need to project a graph, 'cause most of the time when you're running the algorithm, you're not running it on the entire graph, right?

**[1:04:59](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3899s)** We're running it on something small. So in our case, we wanna run K nearest neighbors just on the documents, right? So what we need to do is we create this pr- uh, this projection.

**[1:05:10](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3910s)** So here we've got... We're calling the projection, we're calling it docs. So the first thing you'll see is the name of the projection, which is docs. What, then what we look at is we look at which nodes.

**[1:05:21](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3921s)** The next thing you're gonna see is nodes. So for us, we're using documents, right? So we want documents. I want to include the property embedding. So you really wanna make sure you're only bringing in what you need, right?

**[1:05:31](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3931s)** 'Cause it's just gonna make things run faster. Um, and then because it's just... The documents aren't related to each other yet, right? We know that from the data model those documents are related to the responses, but they're not related to each other.

**[1:05:43](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3943s)** We're building this similarity among them. And so it, it happens to be an empty relationship. And then what it will do is it will give us the graph name, the node count, and it'll, it'll let us know that it ran.

**[1:05:55](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3955s)** And what that ends up looking like is... Let me go to my Aura. Where is my Aura?

**[1:06:02](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3962s)** I'm so not Aura as the middle school would say right now. Okay. Um, so let's go into Explore. Anybody here have middle schoolers or like know the whole like brain rot, like rizz, aura, skibidi?

**[1:06:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3974s)** Like it's insanity. All right. Um, so what we're gonna be looking at is when we look at documents- I've run it already. Um, so we're gonna see that there's similarity among them, but right now we're gonna see these documents, and what I wanna look at is...

**[1:06:33](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3993s)** Oh, yeah. So I'm gonna look at documents that are connected

**[1:06:38](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=3998s)** to... [humming] Come on. Uh, similar to documents. Oh, actually, let me...

**[1:06:56](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4016s)** Yeah, that'll work. It takes a second to run. Um, one of the, one of the things that, um, I did is I actually changed what-- the way that we look at it in the graph, just so that you know.

**[1:07:07](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4027s)** I changed it so that it's actually the colors of the nodes are by community. 'Cause what I wanted to see is I wanted to see, like, do we start to see...

**[1:07:16](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4036s)** Let me run this one more time. Let me clear the scene. Do this. [humming]

**[1:07:25](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4045s)** Oh, dear sweet Wi-Fi. Maybe I should open up my Neo4j, like, desktop. Um, yeah. So what we're gonna see is we're going to see the connections in and among the...

**[1:07:39](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4059s)** Oh. Hold on a second. I don't like this. I don't like this at all. What it's eventually gonna show you is it's gonna show you the similarities in and among, and it's gonna be, like, the greatest ever hairball.

**[1:07:53](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4073s)** So in this particular case, like, this is what it might look like. Um, and what we see is, like, we saw with the big one, like, you're gonna see, like, clusters of documents that are very similar.

**[1:08:04](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4084s)** The other thing that we're gonna see is we're going to see what I call the bridge documents, the ones that will often be the, the middleman. We call it, um, betweenness centrality.

**[1:08:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4095s)** And so w- what you, you wanna understand, like I said, it's the soft eye. You wanna understand what is the clustering of your documents. And again, you might be asking yourself, like, "Why is that helpful?"

**[1:08:26](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4106s)** And I promise you the reason that it's helpful is because

**[1:08:32](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4112s)** what we end up being able to do is understand what's happening within the data. So this is a 2D version of, of these embeddings and, and these clusters. And what we see is we see, you know, it looks like a bowl of Froot Loops.

**[1:08:46](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4126s)** Like, how... Again, [REDACTED:email_address], how is this helpful? I'm not a data scientist. Like, what is happening here? Um, but when we zoom in, we see a couple of things.

**[1:08:53](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4133s)** In one case, we have a [REDACTED:marital_status] community document cluster. So what we're seeing is there's a lot of similarity in the embedding, right? They're all in that same community.

**[1:09:01](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4141s)** They're all very similar. And then in this other side, we've got some, they're kinda spread out, like nothing really clear on a perimeter, right? Like, you're like, "Is that good clustering or not?"

**[1:09:12](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4152s)** Um, and so my question to you is which is better?

**[1:09:17](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4157s)** Which of these do you think might say, "Oh, yeah, like, we've got it. We've got what we need. We're good"? Pros and cons. Somebody says some-

**[1:09:26](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4166s)** Uh, [REDACTED:marital_status] community.

**[1:09:28](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4168s)** [REDACTED:marital_status] community. What's the, what's the thought on a [REDACTED:marital_status] community?

**[1:09:31](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4171s)** Figure out there is some relationship between those nodes.

**[1:09:35](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4175s)** Yeah. They're very similar. Mm-hmm. That's awesome. And in traditional clustering, that would be great, right? If we're talking about clustering customers, we're doing customer three sixty, we're like, "Oh, this is a group.

**[1:09:45](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4185s)** This is a thing." But one of the things that we have though is that means we have a lot of very similar documents.

**[1:09:52](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4192s)** So the question is: Do we really want it to look like that? Customers, yes. Documents, no. Right? Because one of the things that we need to understand is we need to really be efficient.

**[1:10:03](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4203s)** So when we talk about what is a high-quality grounding dataset in your retrieval-augmented generation, these are our five basic principles that we, that we go by. Is it relevant?

**[1:10:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4214s)** Is it actually giving an augmenting answer? Is it reliable, right? Like, do you have, do you, do you have, like, a lot of variety that's coming back on something?

**[1:10:22](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4222s)** Like, is it really disparate from these communities because there's a hole in your data, 'cause that we don't know? Right? There's a gap in all this high-dimensional space. There's this, like, big blind spot that you don't know about.

**[1:10:33](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4233s)** And again, is it efficient? How many people here are really worried about their applications being efficient? Everybody. I know, right? It makes you crazy. So h- again, how do we do this at scale?

**[1:10:44](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4244s)** What does that look like? So once we've done this clustering and we've assigned these communities to these nodes, then we can start looking at the data itself, right? In this particular instance, one of the first things we did, and you'll, you'll see it, I left all the, uh...

**[1:10:58](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4258s)** The dump that you have has all the errors in it, so you can play with them. Um, we can see that the median average word length is five hundred and twelve characters, while our chunks are a length of five hundred and twelve.

**[1:11:08](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4268s)** So that's probably not good data for us, right? That's not helpful. Um, and it's clearly very different from everybody else. So what does that look like? Median word count one.

**[1:11:19](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4279s)** So all of these are summary statistics at the, at that cluster level, at that community level. And so when we looked into it, we found this is very, you know...

**[1:11:28](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4288s)** Like, again, we brought our data in from, you know, webpages and all these different places, so clearly this is not going to be helpful to an answer, right? At least not to a human.

**[1:11:38](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4298s)** Right? So this is a way that we can start to clean something out. The basics, right? Like, just the basics.

**[1:11:46](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4306s)** The other thing that's gonna come up in that high density, like that high similarity we saw, is this, highly similar text chunks. In this particular one here, community 4702, our average similarity is point nine eight.

**[1:11:58](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4318s)** We have forty-nine documents, forty-nine chunks that are almost completely identical. If you're doing a retriever that gives, you know, the top ten, that's not gonna give you any context at all.

**[1:12:10](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4330s)** It's just gonna be really confident about this one thing, right? How do you know that it's even the right thing? Right? So one of the things that you wanna start looking at is ways that you can sometimes increase the diversity.

**[1:12:23](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4343s)** Right? Like, I have a, I have a, the talk that I've submitted many, many times that has never been accepted, and it's called The Dark Side of Distance Metrics: How Cosine Similarity Broke America.

**[1:12:35](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4355s)** Right? [laughs] I don't know why it doesn't get accepted. Why is that? Right? Because cosine similarity gives you exactly what you want. It gives you exactly what you want, right?

**[1:12:46](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4366s)** Like, uh, I call it the chicken nuggets and Twinkies. If I had a robot in my house, and I went to San Francisco, and it was responsible for cooking for my kids, when I came back, all it'd be making is chicken nuggets and Twinkies, right?

**[1:12:58](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4378s)** That's the same thing that's happening in our algorithms. And so where this becomes really, really important,

**[1:13:04](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4384s)** where everybody here is working with agents, you are refining signal at every turn. So if you get a signal, it's gonna pick up on it, and it's gonna run with it, and it's gonna go down to the next agent, and the next agent, and the next agent.

**[1:13:21](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4401s)** And whatever that, whatever that path that it got on, it's gonna go, right? 'Cause that's what we programmed it to do. It's doing its job. It's doing exactly what we told it to do.

**[1:13:31](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4411s)** But is that what we want it to do? So one of the ways that, like, this community approach to documentation is really interesting is you can look at what are the variety of documents.

**[1:13:43](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4423s)** You can actually use re-ranking for diversity in your responses. So let's say we do a vector retriever, right? We take the vector retriever, and it comes back with this scoring.

**[1:13:53](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4433s)** These things are all really similar. Okay. Well, most of them are from this com- this community, but then the ones a little further down are from another community, so you can actually do different ways of re-ranking.

**[1:14:07](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4447s)** So you can weight for divers- you can weight for diversity. You can weight for PageRank, right? Like, one of the examples we have in here is using PageRank. Of these vectors, which ones are the most important?

**[1:14:18](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4458s)** Which are the ones that people go to the most? We wanna be feeding that back, right? It's like, it's why Google made billions of dollars, right? PageRank changed the way everybody searched.

**[1:14:29](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4469s)** So what I want you to be thinking about is you need to be thinking about what I call intelligent outcome management. It's not just about, like, you know, AI, artificial intelligence, but what are the outcomes that we're getting, and how do we give really good ones?

**[1:14:45](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4485s)** And I'm here to show you how you can use these algorithms to help you, like, diversify that a little bit.

**[1:14:52](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4492s)** So when we looked at these highly similar text chunks, they're highly similar. It's because it comes from our documentation, [laughs] right? We've got multiple versions, right? Like, we've got a version for 1.5 and a version for 1.6.

**[1:15:04](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4504s)** Well, the algorithm doesn't change, right? The algorithm doesn't change, so that's why we have all these repeats. So the other great thing about graphs, 'cause, you know, every chance I get to love on a graph, I will, um, is you actually can very easily in this one moment APOC nodes collapse.

**[1:15:21](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4521s)** Awesome procedures on Cypher. So what it's gonna do is it's gonna do two things. One, it's going to make your retrieval much more efficient because you now have one version of it instead of many.

**[1:15:32](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4532s)** But what it's also going to do is it's going to maintain the lineage. It's going to maintain the connection. So now we've got a [REDACTED:marital_status] document, but we can see all of those sources.

**[1:15:43](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4543s)** We can see where it came from. So you don't lose the institutional understanding, right? Nobody likes... And who likes dropping rows? Everybody gets worried when you drop a row, right?

**[1:15:53](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4553s)** Like, maybe it's just me. I always get worried. I'm like, "Oh, I'm dropping rows. Is this what I want?" So in this case, you don't have to, and that's what's so great about and flexible about the graph, is that you can do these large-scale management moments and you're, you get more efficient.

**[1:16:08](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4568s)** You get really clear. You don't, or you're not over-bundling something or overpowering something. Question?

**[1:16:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4574s)** What does it mean to collapse here?

**[1:16:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4575s)** Oh, so basically what we're doing here is we're saying these four are all the, basically all the same. The text and the embedding are the same. So we're gonna collapse them into a [REDACTED:marital_status] node, and we're gonna maintain the original relationships.

**[1:16:26](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4586s)** So in this case, when, then when you hit that embedding, you're only hitting it once instead of 19 or 49 times in our case. Yes.

**[1:16:33](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4593s)** So on the documents that are pretty much very similar-

**[1:16:36](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4596s)** Yeah

**[1:16:36](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4596s)** ... if they have various properties-

**[1:16:38](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4598s)** Mm

**[1:16:38](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4598s)** ... that are slightly different, when you do the collapse, does it join all the properties together?

**[1:16:42](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4602s)** It depends on how you wanna do it.

**[1:16:44](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4604s)** Okay.

**[1:16:44](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4604s)** Like, you certainly could. I mean, it may be that you don't, you may only want to, like, adjust what's in the index, right? Like, it could be a different way that you want to manage it, like, depending on what you need to maintain, right?

**[1:16:55](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4615s)** If it's legal, then you probably don't wanna [laughs] lose anything. Um, you know, there's, there's options. Yeah.

**[1:17:04](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4624s)** Would chunking impact it in some way if, like, the s-

**[1:17:09](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4629s)** There's a microphone for you. 'Cause it's a good question. Everybody needs to hear it.

**[1:17:13](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4633s)** So, uh, the documents will be exactly the same-

**[1:17:17](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4637s)** Mm-hmm

**[1:17:17](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4637s)** ... if for each one of the URL pages, the chunking was similar and-

**[1:17:21](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4641s)** Yeah

**[1:17:22](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4642s)** ... the similar kind of things got picked up.

**[1:17:24](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4644s)** Yeah.

**[1:17:25](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4645s)** So will, does chunking impact when, in these kinds of mechanisms-

**[1:17:29](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4649s)** Yeah, I mean, it-

**[1:17:29](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4649s)** ... how the similarity works?

**[1:17:30](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4650s)** Yeah, I mean, uh, 'cause it c- it could be, right? Because if it's the same page, but one has, like, an extra paragraph for that version, then the chunking might split differently, right?

**[1:17:37](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4657s)** So you're not gonna, it's not gonna, uh, it's not like a magic wand, right? It's no magic eraser, but it's definitely an easy way to increase your efficiency and increase the quality of the output in the data itself.

**[1:17:49](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4669s)** Yes.

**[1:17:51](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4671s)** So you did the clustering on documents, or did you do the clustering on all different kinds of nodes which were-

**[1:17:58](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4678s)** I did the clustering just on the document nodes, which in this case are actually chunks.

**[1:18:02](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4682s)** Okay.

**[1:18:02](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4682s)** Right? So it's just on those. So it's takes the embedding, right, for that chunk, and then we run that KNN so that we understand, like, do we have these really high-density places?

**[1:18:13](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4693s)** The other thing it allows you to do is understand, like, do I have the right information, right? So, um, where are we?

**[1:18:24](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4704s)** Right, so again, like what are the most frequently used communities? We've seen this already, right? This is a conversation, you know, these are the original documents, this is the, the next set, some of it, right?

**[1:18:35](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4715s)** Um, like I've been doing more research into understanding like how people travel around the communities in different conversations. Do they, do they all end in one place or do they start in one place?

**[1:18:47](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4727s)** Or how long does it take someone to get to the right area, right? I mean, it's, you know, we're, we're basically tracking human cognition by watching the way people move around their thought process, right?

**[1:19:00](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4740s)** Um, you know, this is like one particular visualization of a [REDACTED:marital_status] conversation, and for each of these we've got, you know, 10 pieces that, 10 context documents that come back.

**[1:19:12](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4752s)** Yeah, we have a K of 10. And so it looked at which communities are they coming from across this conversation. So this person originally was starting out in this area, and then clearly ended up over here, and then when they got to whatever community group number or whatever it is, um, they got to their answer and then

**[1:19:28](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4768s)** they moved on. So whether your conversations are short or long is going to depend what route you want people to take, right? I think about, um, you know, I always go to product analytics, right?

**[1:19:40](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4780s)** So what is it that they... someone might need to know? So, so much becomes available and, you know, again, on the developer side, like maybe these things are important to us, maybe they're not, but as someone who's building agents, it has to be important to you, right?

**[1:19:56](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4796s)** We have to really take accountability for the signals that we're amplifying in our systems and be aware. It's why the data scientists and the developers aren't on the other...

**[1:20:06](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4806s)** aren't on different sides anymore. We're all AI engineers. Question? Someone? Someone? No. Okay. All right.

**[1:20:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4814s)** My soapbox, thank you. I appreciate that. Um, document usage. Uh, we talked about this, we talked about all these things. I don't think there's... Yeah, I think we're good.

**[1:20:23](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4823s)** Yeah. Oh, this is just another, uh, you know, be- the betweenness centrality, right? Like, um, to understand why, why it might be important. Um, again, if you think about what is it that we're delivering.

**[1:20:37](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4837s)** You know, like somebody said like, "Who's the most important person at the company? Is it the person that's connected to any- everybody or is it, you know, the one person that talks to both sides of the, of the business?"

**[1:20:48](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4848s)** Right? Betweenness centrality says it's this person. PageRank says it's somebody else. So that's the other thing too, is when we're trying to figure out what's important, we have a variety of algorithms that do different things that make that available to you.

**[1:21:02](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4862s)** You know, conversation lengths, right? I mean, this is just some of the basics. Um, but this is just another really interesting one is we are looking at, um, good ratings and bad, right?

**[1:21:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4874s)** Let me... Right. So this is just an analysis based on the community, right? How many are in the community, um, and then are the ratings good or bad by community, right?

**[1:21:25](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4885s)** If you find that there's a, that there's a cluster of documents where the ratings are significantly worse than the others, let me go look at that. Let me go look at those documents.

**[1:21:37](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4897s)** Maybe it's, you know, outdated. I had somebody... This is my interesting story. So, um, I do some work with some folks who do like DoD and Fed work, and, um, former Navy SEAL, and he's just like, "Yeah, I couldn't believe it."

**[1:21:51](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4911s)** And I'm like, "What?" He's like, "They... Somebody was doing this proposal and they have like this one thing that they have to put in, like some risk assessment thing, and like it's just like they copy and paste it over and over and over again."

**[1:22:03](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4923s)** And so one day he got really curious and he wanted to actually track where it came from. It was almost word for word something from the Vietnam War that people are still putting into these documents.

**[1:22:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4934s)** Right? Like it's got re- like if we just threw it into a RAG application, it would have really high PageRank. Everybody's using it. But where did it come from?

**[1:22:23](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4943s)** Is that what we want? So looking at the things that are influential, not because they're an anomaly, but because we're amplifying that signal, is that the signal we want to amplify?

**[1:22:34](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4954s)** That's a whole other like AI observability thing, but the reason I bring it up is that our job is to build good, smart applications. We are responsible for the outcomes of these processes, and these are some ways that you can take a new approach to what you're doing, right?

**[1:22:53](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4973s)** Let me go back. Questions, comments, concerns? Yes.

**[1:22:59](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4979s)** Is there a, is there like an out-of-the-box feature to like detecting betweenness centrality? Like I imagine you can make an algorithm for it, but-

**[1:23:07](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4987s)** Yeah

**[1:23:08](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4988s)** ... different ways.

**[1:23:08](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4988s)** Yeah. Um, I don't know that there's... I mean, you have to do the projection and run the, run the algorithm. Um, but we've got it in here, community detection and assignment.

**[1:23:19](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=4999s)** I believe betweenness is in here. Oh, betweenness might be in number three.

**[1:23:24](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5004s)** Ba, ba, ba, da, da, da. Creating secondary relationship. We're not even gonna get to that. Yeah. So there's a betweenness centrality. Um, so when you, when you look at the algorithms, it...

**[1:23:34](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5014s)** they're all gonna be pretty much the same. It's gonna be gds and then the name of the algorithm, and then there's a couple of different options. Stream means run the calculations and let me look at them, just put them here.

**[1:23:45](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5025s)** Mutate will actually change the, the projection. You can also write. So if you do the algorithm.write, it's gonna write back to the node and we'll write that assignment back.

**[1:23:56](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5036s)** So sometimes you just wanna play, you just wanna look at it, right? Sometimes you may want to just change it within the projection and just play around. So you've got a few different ways that you can apply the algorithm once those numbers come out.

**[1:24:07](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5047s)** Um, and the basic is you're always gonna do a call. You're gonna call the algorithm, and then the first thing you're gonna do is say, "Which projection am I running this on?"

**[1:24:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5055s)** Right? In this projection, um, I actually had, um, like a... I, I created a new, a new relationship called co-occurrence-

**[1:24:29](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5069s)** Yeah. So what this did is it says, okay, I'm going to look at the message, and I wanna see the different documents for that s- that are in the same message.

**[1:24:40](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5080s)** And for each of those, where the elements aren't the same, right, so I don't wanna create a connection to itself, I wanna merge. Merge is, um, you can either create or merge a- a relationship.

**[1:24:52](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5092s)** Um, merge just means if it doesn't exist, make it. Um, you're gonna, I'm gonna merge the chunk one or the context one with context two, and I'm gonna create this new relationship co-occurs with.

**[1:25:04](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5104s)** And the reason I wanted to do this is I wanted to see, like, which things come up together a lot. 'Cause sometimes it's not just about the similarity. If I've done a really good job of curating my dataset, and I don't have a lot of that redundancy, I wanna see, like, what are the concepts that are coming

**[1:25:21](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5121s)** together? Like, what are the things that come together? From there, you can then look at the way they travel around each piece from one to another. So what I did is I created this co-occurrence, right?

**[1:25:31](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5131s)** So yeah, so, like, if we went back to our, um, uh, um... So basically co-occurrence just says, a- all of these documents that were pulled in by this question will now have a relationship among them, right?

**[1:25:46](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5146s)** And then we weight that by how often do they come up together, right? Um, you can do the same thing with traversal. So these chunks come first. These chunks come second.

**[1:25:58](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5158s)** So if you know that the conversations usually go in that direction, do you wanna figure what's the probability? Can I predict the next thing? Can I figure out where the conversation is gonna go?

**[1:26:08](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5168s)** So all of this to say that, you know, I love that there's a GraphRAG track. I love that it's just sort of like the way many people are doing things, and what I want you to know is you've done all the hard [laughs] work of building the graph.

**[1:26:21](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5181s)** Now let's use it even more. Let's get even more out of it. There was a question somewhere.

**[1:26:26](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5186s)** Yeah.

**[1:26:26](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5186s)** Yeah, yeah.

**[1:26:27](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5187s)** So co-occurrence is when, like, the, um, you ask a question and then the, the retrieved answer, like, you, you have, like, two answers that are commonly retrieved together, like, to that question.

**[1:26:38](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5198s)** Is that co-occurrence? Am I understanding that correctly?

**[1:26:40](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5200s)** Um, the co-occurrence is all, everything that came into this one. Like, if you're doing a K of 10-

**[1:26:47](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5207s)** Mm

**[1:26:48](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5208s)** ... all those 10 will co-occur, meaning, like, they all were answered together.

**[1:26:53](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5213s)** Okay.

**[1:26:54](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5214s)** They all were fed back at the same time, right? So it's, it's almost like an affinity of, like, these things often come together. Then you can, like I said, you can do the same thing.

**[1:27:03](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5223s)** You can expand it out into, like, follow-on, like these things usually follow those things, right? So then we can start to see, and that's where, you know, things get juicy.

**[1:27:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5234s)** Thank you.

**[1:27:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5234s)** My nerdy, like, data science brain gets super excited. I'm like, oh my God, then we can check this, then we can check that, and maybe somebody cares. Yeah. [laughs]

**[1:27:22](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5242s)** You said what? Uh-

**[1:27:23](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5243s)** Oh, sorry, sorry, sorry. I'll be back.

**[1:27:25](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5245s)** Uh, I, I got a question more, more not a technical question-

**[1:27:28](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5248s)** Yeah

**[1:27:28](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5248s)** ... more general. So you mentioned, uh, DoD and Fed space. So we operate in the DoD space-

**[1:27:34](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5254s)** Oh, nice

**[1:27:34](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5254s)** ... more, more on the industry side.

**[1:27:35](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5255s)** Yeah.

**[1:27:36](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5256s)** So what is the, you know, what, what are your thoughts on the adoption of these technologies within the, within, within the DoD, both on the government side and also on the industry side?

**[1:27:46](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5266s)** Yeah. I have a, I have a lot of opinions on that, Naia will tell you. Um, I think when it, the, the most interesting conversations that I have are around accountability and traceability.

**[1:27:59](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5279s)** There was... I was talking to someone literally this weekend and said, there was an unnamed person who's currently running for Congress, and they said about the military, "Oh, they're just gonna need to learn to trust the AI."

**[1:28:11](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5291s)** I've never been so alarmed in my life. I was just like, "No, no. Trust but verify. Trust but verify, please," right? I mean, like, as someone who's been a data scientist for a long time, like, we do our best, but there are unintended consequences.

**[1:28:26](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5306s)** Like, we didn't know we were building an echo chamber. We just thought we were giving you chicken nuggets and Twinkies, right? Like, we didn't know it was gonna break America, but we did it, right?

**[1:28:34](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5314s)** I, I was one of those people. Like, I built those algorithms. Hello. Thank you. Um, you know. And so, like, I think the best thing that we can all do is to just keep those things in mind.

**[1:28:46](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5326s)** And so that's where the conversations, like, my conversations with them are like, and I'm not, like, saying like, "Oh, you're so dumb. Like, you don't know," like, people don't know,

**[1:28:54](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5334s)** right? Like, like, I've been doing this for years. Like, I've lived in the calculus, right? Like, I've lived in, like, you know, understanding the mathematics of the neural network, right?

**[1:29:04](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5344s)** Like, I've spent a lot of time, like the data scientists, we had rigor, and we had mathematics, and we, like, had, every time we s- released a model, we had model reports and all this stuff, and now it's just like, "Just trust it.

**[1:29:18](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5358s)** It's good. We're fine," right? Um, and a lot of it is, right? Like we do... I mean, it's the world we live in. Like, I'm certainly not, uh, like I'm not a naysayer.

**[1:29:26](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5366s)** Like, I love AI. I love what's possible. Um, but I just think that we just need to be a little bit thoughtful about what we're doing, and, like, that's why these are easy things to do, right?

**[1:29:37](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5377s)** Like, and then once you're aware of it, you're like, "Oh, yeah, I'm gonna get a much better answer. That's awesome. Let's do that." Yes.

**[1:29:44](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5384s)** Um, I have a question. So-

**[1:29:45](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5385s)** Yeah

**[1:29:45](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5385s)** ... um, on the, more on the knowledge graph side of things.

**[1:29:49](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5389s)** Yeah.

**[1:29:50](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5390s)** Is there, like, an easier way to, is there an easier way to automatically create the knowledge graph?

**[1:29:56](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5396s)** Mm.

**[1:29:56](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5396s)** Because, um, you know, things like Graph Lets-

**[1:30:00](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5400s)** Yeah

**[1:30:00](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5400s)** ... have really made things a lot easier for a lot of people.

**[1:30:03](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5403s)** Yeah.

**[1:30:04](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5404s)** Um, versus, like, this is, to me, it's kind of like old school way of creating a graph, which is-

**[1:30:10](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5410s)** Yeah

**[1:30:10](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5410s)** ... you've really gotta be the domain expert and know-

**[1:30:13](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5413s)** Yeah, yeah

**[1:30:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5414s)** ... all the ontologies and all the relationships.

**[1:30:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5415s)** Yep.

**[1:30:16](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5416s)** But what if you wanted to do that automatically many times over for different types of businesses?

**[1:30:20](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5420s)** Yeah. So-

**[1:30:21](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5421s)** How do you do that?

**[1:30:21](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5421s)** Yeah. There, it's a really excellent question, and so hopefully everybody heard the question, is, like, how, how do you, like, build graphs at scale, right? Like, how do you do it without having to be an expert?

**[1:30:31](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5431s)** Um, the, the Knowledge Graph Builder, the KG Builder that Neo4j built, because these are, these are questions that people have, right? Um, there's some really interesting ways, like you can actually use the SimpleKGPipeline and just throw your documents in and just say, "Tell me what's important."

**[1:30:46](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5446s)** Right? It's gonna go through and do basic named entity recognition based on those entities. It'll do another pass and say, how are they related? And what it'll do is it'll look at each document individually, but then what you start to see is you start to see, like, the natural organic, like, what's actually in there, what comes up.

**[1:31:02](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5462s)** Um, so I love that for experimentation and for understanding, 'cause oftentimes as builders, we don't know... We're not the subject matter experts, but we're responsible for building the architecture for them to get the right answer, right?

**[1:31:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5474s)** So how-- what tools do we have to try and surface it? Because then you can run it, and it'll be noisy. Like, it will look like spaghetti, it will be noisy.

**[1:31:23](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5483s)** But then you can say, "Okay, tell me how many of this label, how many of that label? Show me, like, what is the, what is the PageRank? What is the betweenness centrality?"

**[1:31:31](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5491s)** Right? You can run these kinds of algorithms to understand, and then from there you say, "Oh, okay, according to this set of documents, this is the ontology that has risen out of it."

**[1:31:40](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5500s)** So you can take a very organic approach. Um, sometimes people will go in with a very specific data model in mind, and even in those cases, I always encourage people to run, run the KG Builder for experimentation purposes because it could be that there's something in your documents that you didn't even know was valuable, right?

**[1:32:00](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5520s)** Like, let them speak. Like, let them... Like, r- r- let the ontology rise. Yeah.

**[1:32:05](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5525s)** Um, question is, like, I think today our industry has been writing content more for consumption by humans.

**[1:32:12](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5532s)** Mm.

**[1:32:12](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5532s)** Now, this is changing towards consumption by agents.

**[1:32:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5535s)** Yeah.

**[1:32:16](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5536s)** Do you see this playing the graph analytics and-

**[1:32:18](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5538s)** Yes

**[1:32:18](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5538s)** ... what you're showcasing is playing for persona for content writers and whether for completeness, how are they writing and producing more content? It's helping them?

**[1:32:27](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5547s)** I mean-

**[1:32:27](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5547s)** Is that the primary persona we are targeting at?

**[1:32:29](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5549s)** I mean, I, I... Listen, it can go in any direction, right? Like, one of the things that I'm really excited about is, um, the concept of, like, I call it, um...

**[1:32:39](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5559s)** It's not about human in the loop, it's about accountability in the loop, right? Like, like we said, we're going agent to agent to agent, and so what do we then pass to that agent, right?

**[1:32:49](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5569s)** So if we have some of this information, right? Like, if we're concerned about amplifying signal, right, and if we're concerned about, you know, like, a series of agents going in the wrong direction, right?

**[1:33:00](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5580s)** You think of a, a ship. If it's off by one degree now, it's fine. You know, 100 miles later, not so fine. Um, so how do we, how do we keep steering the ship when it's autonomous?

**[1:33:10](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5590s)** And so that's some of the interesting things, too. Like, when we look at this memory graph, right, we can say, uh, like, this application graph, we can say, "Okay, I'm going to pass this to the agent, and I'll pass, uh, like, this context or this particular information about what came before."

**[1:33:25](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5605s)** Or, you know, like, you can look at, like, um, sort of like the velocity of how quickly it's going from one community to another, right? Like, there's so many interesting ways you can do the math to look at it.

**[1:33:36](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5616s)** Um, but yeah, like, I think, like, really understanding, like, how do we drive our agents? How do we drive our agents in chains is super sexy, super exciting for me.

**[1:33:48](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5628s)** Yeah.

**[1:33:51](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5631s)** Question about content hygiene.

**[1:33:53](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5633s)** Yes.

**[1:33:53](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5633s)** So a lot of times we realize that, um, it's garbage in, garbage out.

**[1:34:00](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5640s)** Yeah.

**[1:34:00](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5640s)** And, uh, we ourselves sometimes aren't aware of, like, some issues with our own content-

**[1:34:07](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5647s)** Yeah

**[1:34:07](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5647s)** ... whether one part is contradicting another-

**[1:34:11](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5651s)** Yeah

**[1:34:11](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5651s)** ... or something's just inaccurate.

**[1:34:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5654s)** Yeah.

**[1:34:14](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5654s)** Is there any fancy math with graphs that can help us identify potential issues with content hygiene?

**[1:34:21](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5661s)** I mean, I would, I would wanna give you a more thoughtful answer than something off the top of my head. Like, I don't wanna, I don't wanna throw something out that's just kinda like, "Oh, what is this?"

**[1:34:29](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5669s)** Um, yes. Is it gonna solve everything? No. But again, some of it has to do with what is it connected to, right? So if we think of, um, you know, how fraud detection works, right?

**[1:34:41](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5681s)** Like, like, or... So I worked on the Syr- they did Election Graph for, with Syracuse University last year for the presidential election, and they were tracking advertising, like, across Facebook and Instagram.

**[1:34:54](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5694s)** And, and I... Jenny, who ran the program, she said something really interesting to me, which is, "If you wanna know how someone's going to vote, it's actually not their friends.

**[1:35:04](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5704s)** But if you look at the friends of friends, that second hop out is actually more predictive of how someone's going to vote than their immediate group." Which I just thought was fascinating, right?

**[1:35:15](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5715s)** Like, why is that a thing? But it's the same kind of thing that might be possible, right? So let's look at what is it connected to. Are we finding that there's, like, some sort of, like, density of something, like, in that area potentially?

**[1:35:27](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5727s)** Um, the other thing about me is I love to be available. I love to chat, as you can see. So, uh, feel free to connect with me on LinkedIn and DM me, and if you ever wanna noodle, like, I'm always happy to noodle on, like, all the things, because my hope is that you leave here today and

**[1:35:43](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5743s)** you start thinking about, like, what might be interesting to you. What could you look at a little bit differently? Um,

**[1:35:51](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5751s)** yeah, another question. Yeah, go ahead.

**[1:35:53](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5753s)** Uh, yeah. Thank you, [REDACTED:email_address]. It's a great session, really. Um, I wanted to ask, um, about, uh,

**[1:36:00](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5760s)** the embeddings-

**[1:36:01](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5761s)** Mm

**[1:36:02](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5762s)** ... versus the structure.

**[1:36:03](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5763s)** Yeah.

**[1:36:03](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5763s)** And yes, it's a, it's a research question.

**[1:36:06](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5766s)** Yeah.

**[1:36:06](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5766s)** There is a lot of approaches out there, and of course, it depends upon, uh, depends upon the domain.

**[1:36:13](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5773s)** Mm-hmm.

**[1:36:13](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5773s)** But I wanted to ask you if you or the team has any specific experiences in terms of how to leverage the embedding per node, let's say-

**[1:36:21](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5781s)** Yeah

**[1:36:22](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5782s)** ... versus the structure of the graph. Because, for example, in the morning session, we've seen just simple aggregation of the two.

**[1:36:28](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5788s)** Yeah.

**[1:36:29](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5789s)** Close our eyes, and let's see how we can... You spoke to, a little bit about the ranking. So my question is, how would you start approaching-

**[1:36:36](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5796s)** A given specific domain where we have embedding in the same embedding space for every node-

**[1:36:41](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5801s)** Yeah

**[1:36:41](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5801s)** ... plus the structure.

**[1:36:42](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5802s)** Yeah. Um, there are actually really interesting ways that you can do combinations of, uh, not just the text embedding, but the embedding of the node itself.

**[1:36:50](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5810s)** Yeah.

**[1:36:50](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5810s)** Right? So, so for those of you who don't know, the, the concept that we have of this text embedding, you can also do on the node. And so it's an embedding really of the structure of any given node and which relationships it's connected to.

**[1:37:01](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5821s)** Um, so yeah, there's some really interesting things that you can do there. Um, one of the things that we, like, didn't get to today, but is like, you know, leveraging PageRank and, you know, vector to, like, re-rank.

**[1:37:13](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5833s)** So there's definitely some interesting things that you can do. I don't know if we have content on that specifically, um, but definitely reach out to me, and I will reach out to our people, and we'll get you a really good answer on that for sure.

**[1:37:25](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5845s)** Yes.

**[1:37:25](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5845s)** Thank you.

**[1:37:26](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5846s)** Uh, we're, we're coming up on time.

**[1:37:31](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5851s)** I still don't understand the community detection a little bit.

**[1:37:34](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5854s)** Yeah.

**[1:37:34](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5854s)** So, like...

**[1:37:36](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5856s)** How does it work? What is happening? All right.

**[1:37:41](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5861s)** So... We got a few different ways that we can look at it. This is one example how, how Louvain actually works. So, like I said, what it'll start to do is it'll, it'll assign, it'll assign a label.

**[1:37:55](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5875s)** And then what it says is, "Okay, let me look at its neighbors. And if I give the neighbors the same label, does that modularity, does that interconnectedness number get better or worse?"

**[1:38:06](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5886s)** Right? So different, different clustering algorithms are gonna do things different ways, right? Um, but in this case, this is what we're looking at is, like... And i- if you think about it, it's like, you know how you have some friends and you all know each other, you're all really tight, but then you have this other friend who's

**[1:38:21](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5901s)** got, like, all these different, like, friend groups that they're a part of. They don't have, like, their one little niche. So it's kinda like that. So the more interconnected it is, the more relationships they have among each other, that's what it's looking for in the math.

**[1:38:35](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5915s)** But in terms of, like, Cypher query, like-

**[1:38:37](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5917s)** Mm

**[1:38:38](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5918s)** ... like, how would this be of any use in terms of, like, getting the actual data from the query?

**[1:38:43](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5923s)** Yeah. So when we talk about the community detection, the community detection is really meant to be, like, a production helper. It's going to allow you to curate at scale, it's going to allow you to understand at scale, like, where things are moving.

**[1:38:58](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5938s)** Um, the, the community itself may not necessarily be part of your answer unless, as I mentioned, you want more diversity in an answer. You want to cover a larger domain than just what's really close to the vector, right?

**[1:39:16](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5956s)** So think of, um, if I'm, you know, I don't know, I'm in sales at Amazon. Like, I don't wanna... You just bought luggage. I'm not gonna show you more luggage, right?

**[1:39:24](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5964s)** I wanna show you the things that are often bought with, right? The connected pieces, right? It's sort of like that. So in that case, it could be helpful. Um, but from a content perspective, it's like, do I wanna give you just what you have?

**[1:39:37](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5977s)** Or is there some benefit to spreading the net a little wider in what's being brought back by that vector retriever?

**[1:39:45](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5985s)** Okay. So instead of just getting that one embedding, it gets, like, all the surrounding embeddings as well?

**[1:39:49](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5989s)** Yeah. So depending on how you build your retrievers, right? Depending on what your thresholds are, depending on, you know, lots and lots of different ways to do it.

**[1:39:56](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5996s)** Mm-hmm.

**[1:39:56](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=5996s)** Um, but I've... Again, I'm happy to noodle with anyone anytime. I literally get paid to help people build things. So I love my job. Like, help me keep doing my job by asking me lots of questions and letting me help you.

**[1:40:08](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=6008s)** And one last question.

**[1:40:09](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=6009s)** Yeah. Yeah.

**[1:40:09](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=6009s)** So, like, when it detects what's a community-

**[1:40:12](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=6012s)** Mm-hmm

**[1:40:12](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=6012s)** ... does it only, like, check its surrounding nodes, or even, like, nodes across the entire graph?

**[1:40:17](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=6017s)** You know, let, I'll, uh, the... Why don't you and I, we can talk about more community after, 'cause I don't wanna keep everybody, 'cause I know we're getting close to time, but it's a good question, so thank you for that.

**[1:40:26](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=6026s)** Um, what I do wanna say is if you've been with us this morning and this afternoon, your day with Neo4j is not over because our lovely friend Alexi is here, um, and he's hosting our AI agent meetup this evening.

**[1:40:38](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=6038s)** There we go. Everybody say hi to Alexi. [audience applauding] If you don't know him, you should. Like, he's just one of the most, like, vivacious and passionate people about tech that I've ever met in my life.

**[1:40:47](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=6047s)** Um, so yeah, please join us for the agent protocols tonight on graphs and MCP. Feel free to reach out to me on LinkedIn, and I just wanna thank you all for your attention.

**[1:40:57](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=6057s)** I know that it was a, it was a lot, but please, like, just be curious. Be curious.

**[1:41:05](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=6065s)** That's it.

**[1:41:06](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=6066s)** Thank you, [REDACTED:email_address].

**[1:41:06](https://www.youtube.com/watch?v=GGxAQVbwBL4&t=6066s)** Thank you. [audience applauding] [upbeat music]
