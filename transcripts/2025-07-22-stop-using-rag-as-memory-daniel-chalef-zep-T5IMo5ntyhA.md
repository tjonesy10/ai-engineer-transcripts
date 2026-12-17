---
title: "Stop Using RAG as Memory — Daniel Chalef, Zep"
video_id: "T5IMo5ntyhA"
url: "https://www.youtube.com/watch?v=T5IMo5ntyhA"
upload_date: "2025-07-22"
date_precision: "exact"
duration: "7:02"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 920
---

# Stop Using RAG as Memory — Daniel Chalef, Zep

[Watch on YouTube](https://www.youtube.com/watch?v=T5IMo5ntyhA) · uploaded 2025-07-22 · 7:02 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/T5IMo5ntyhA-stop-using-rag-as-memory))

## Transcript

**[00:00](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=0s)** [upbeat music] I'm here today to tell you that there's w- no one-size-fits-all memory. [coughs]

**[00:20](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=20s)** Um, and why you need to model your memory after your business domain. So if you saw me a little bit earlier and I was talking about Graphiti, Zep's open source temporal graph framework,

**[00:36](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=36s)** um, you might have seen me just speak to how you can build custom entities and edges in the Graphiti graph for your particular business domain. So business objects from your business domain. [coughs]

**[00:51](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=51s)** What I'm gonna demo today is actually how Zep implements that and how e- easy it is to use from Python, TypeScript or Go.

**[01:00](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=60s)** And what we've done here is we've solved a fundamental problem plaguing memory,

**[01:05](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=65s)** and we're enabling developers to build out memory that is far more cogent and capable for many different use cases. So I'm gonna just show you a quick example of

**[01:22](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=82s)** where things go really wrong. So many of you might have used ChatGPT before. It generates facts about you in memory, and you might have noticed that it really struggles with relevance.

**[01:34](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=94s)** Sometimes it just pulls out all sorts of arbitrary facts about you. And unfortunately, when you store arbitrary facts and retrieve them as memory, you get inaccurate responses or hallucinations.

**[01:47](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=107s)** And the same problem happens when you're building your own agents. So here we go. We have an ex-example media assistant, and it should remember things about jazz music, NPR podcasts, The Daily, et cetera.

**[02:01](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=121s)** All the things that I like to listen to. But unfortunately, because I'm in conversation with the agent, or it's picking up my voice when I'm, you know, it's a voice agent, um, it's learning all sorts of irrelevant things.

**[02:13](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=133s)** Like, I wake up at seven AM, my dog's name is Melody, et cetera. And the point here is that irrelevant facts pollute memory. They're not specific to the media player business domain.

**[02:28](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=148s)** And so the technical reality here is as well that many frameworks take this really simplistic approach, approach to generating facts. If you're using a framework that has memory capabilities, agent framework, it's generating facts and throwing it into a vector database.

**[02:45](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=165s)** And unfortunately, the facts dumped into the vector database or Redis mean that when you're recalling that memory, it's difficult to differentiate what should be returned. We're gonna return what is semantically similar.

**[02:58](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=178s)** And here we have, um, a bunch of facts that are semantically similar to my request for my favorite tunes. Um, we have some good things, and unfortunately, Melody is there as well because Melody is a dog named Melody, and that might be something to do with tunes.

**[03:16](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=196s)** Um, and so bl- bunch of irrelevant stuff.

**[03:23](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=203s)** So basically, semantic similarity is not business relevance,

**[03:29](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=209s)** and this is not un-unexpected. I was speaking a little bit earlier about how vectors and are just basically projections into an embedding space. There's no causal or relational, uh, relations between them.

**[03:44](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=224s)** And so we need a solution. We need domain-aware memory, not better semantic search.

**[03:52](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=232s)** So with that, I am going to unfortunately be showing you a video because the wifi has been absolutely terrible. Um- [laughs]

**[04:04](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=244s)** And let me bring up the video. [clears throat] Okay. So

**[04:13](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=253s)** I built a little application here, and it is a finance coach. And I've told it I wanna buy a house. [clears throat]

**[04:23](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=263s)** And it's asking me, well, how much do I earn a year? It's asking me about what student loan debt I might have. And we'll see that on the right-hand side, what is stored in Zep's memory are some very explicit c-

**[04:44](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=284s)** business objects. We have financial goals, debts, income sources, et cetera. These are defined by the developer, and they're defined in a way which is really simple to understand.

**[04:59](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=299s)** We can use Pydantic or Zod or Go structs, and we can apply business rules. So let's go take a look at some of the code here. We have a TypeScript financial goal schema using Zep's underlying SDK.

**[05:15](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=315s)** We can define these entity types. We can give a description to the entity type. Uh, we can even define fields, the business rules for those fields, so the values that they take on.

**[05:27](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=327s)** And then we can bu-build tools for our agent to retrieve a financial snapshot, which runs multiple Zep searches at the same time concurrently and filters by specific node types.

**[05:43](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=343s)** And when we start our Zep application, what we're gonna do is we're gonna register these particular goals, uh, sorry, objects, with, uh, Zep, so it knows to build this ontology in the graph.

**[05:58](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=358s)** So let's do a quick little addition here.

**[06:03](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=363s)** I'm gonna say that I have five thousand dollar a month rent.

**[06:08](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=368s)** I think it's rent. And in a few seconds, we see that Zep's already parsed that new message and has captured that five thousand dollars. And we can go look at the chart, the graph.

**[06:21](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=381s)** This is the, the Zep front end. And we can see the knowledge graph for this user has got a debt account entity. It's got fields on it, um, that we've defined as a developer.

**[06:35](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=395s)** And so again, we can really get really tight about what we retrieve from Zep by filtering. Okay, so we're at time. So just very quickly, we wrote a paper about how this, all of this works.

**[06:47](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=407s)** You can get to it, uh, by that link below, and appreciate your time today.

**[06:54](https://www.youtube.com/watch?v=T5IMo5ntyhA&t=414s)** You can look me up afterwards. [upbeat music]
