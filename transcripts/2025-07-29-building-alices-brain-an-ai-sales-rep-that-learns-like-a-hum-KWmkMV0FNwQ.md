---
title: "Building Alice’s Brain: an AI Sales Rep that Learns Like a Human - Sherwood & Satwik, 11x"
video_id: "KWmkMV0FNwQ"
url: "https://www.youtube.com/watch?v=KWmkMV0FNwQ"
upload_date: "2025-07-29"
date_precision: "exact"
duration: "22:18"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4361
---

# Building Alice’s Brain: an AI Sales Rep that Learns Like a Human - Sherwood & Satwik, 11x

[Watch on YouTube](https://www.youtube.com/watch?v=KWmkMV0FNwQ) · uploaded 2025-07-29 · 22:18 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/KWmkMV0FNwQ-building-alices-brain-ai-sales-rep-that))

## Transcript

**[00:00](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=0s)** [upbeat music] Okay.

**[00:15](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=15s)** Thanks everyone for coming today. Uh, so today's talk is called Building Alice's Brain: How We Built an AI Sales Rep That Learns Like a Human.

**[00:25](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=25s)** Uh, my name is Sherwood. I am one of the tech leads here at 11x. I lead engineering for our Alice product, and I'm joined by my colleague, Satwik.

**[00:34](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=34s)** So 11x, for those of you who are unfamiliar, is a company that's building digital workers for the go-to-market organization. We have two digital workers today. We have Alice, who is our AI SDR, and then we also have, uh, Julian, who is our voice agent, and we have more workers on the way.

**[00:49](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=49s)** Today, we're gonna be talking about Alice specifically, and actually, uh, Alice's brain or the knowledge base, which is effectively her brain.

**[00:58](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=58s)** So let's start from the basics. Uh, what i-- what is an SDR? Well, an SDR is, is a sales development representative, if you're not familiar. I know that's a room full of engineers, so I s-- thought I would start with the basics.

**[01:08](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=68s)** And this is essentially an entry-level sales role. This is the kind of job that you might get, uh, right out of school, and your responsibilities, uh, basically boil down to three things.

**[01:17](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=77s)** First, you're sourcing leads. These are people that you'd like to sell to. Then you're contacting them or engaging them across channels. And finally, you're booking meetings with those people.

**[01:26](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=86s)** So your goal here is to generate positive replies and meetings booked. These are the two, uh, key metrics for an SDR.

**[01:34](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=94s)** And a lot of an SDR's job boils down to writing emails like the one that you see in front of you right now. This is actually an email that Alice has written, and, uh, it's an example of the type of, uh, of, the type of work output that Alice has.

**[01:47](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=107s)** Uh, Alice sends about fifty thousand of these emails to, uh, uh, in a given day, and that's in comparison to a human SDR who would send twenty to fifty.

**[01:55](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=115s)** Uh, and Alice is now running campaigns for about three hundred different, uh, business organizations.

**[02:03](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=123s)** So before we go any further, I want to define some terms because, uh, since we work at 11x, we have our customers, but then our customers also have their customers, so things get a little confusing.

**[02:13](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=133s)** Uh, today we'll be using the term seller to refer to the company that is selling something through Alice, that is our customer, and then we'll be using the term lead to refer to the person who's being sold to.

**[02:24](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=144s)** And here's what that looks like as a diagram. You can see the seller is pushing context about their business. These are the, the products that they sell or the, uh, case studies that they have that they can reference in emails.

**[02:34](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=154s)** She-- they're pushing that to Alice, and then Alice is then using that to personalize emails for each of the leads that she contacts.

**[02:42](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=162s)** So there are two requirements that Alice needs to, uh, in order to succeed in her role. The first is that she needs to know the seller, the products, the, the services, the case studies, the pain points, the value props, the ICP.

**[02:54](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=174s)** And the second is that she needs to know the lead, uh, their role, their responsibilities, what they care about, what other solutions they've tried, uh, pain points that they might be experiencing, the company they work for.

**[03:05](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=185s)** And today, we're gonna be really focused on knowing the seller.

**[03:09](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=189s)** So in our-- in the old version of our product, the seller would be responsible for pushing context about her, uh, about their business to Alice, and they did so through a manual experience, uh, called the library.

**[03:22](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=202s)** And here you can see what it looks like there, where the library shows, uh, all of the different products and offers that are available for this business that, uh, Alice can then reference when she writes emails.

**[03:32](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=212s)** The user would have to enter details about all, every individual product and service and all of the pain points and solutions and value props associated with them in our dashboard and including these detailed descriptions.

**[03:43](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=223s)** And those descriptions would, uh, were, were important to get right because these actually get included in the context for the emails or for Alice when she writes the emails.

**[03:52](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=232s)** Then later on, during campaign creation, uh, this is what it looks like to, to create a campaign. And you can see we have a lead in the top left, and the user is selecting the different offers that they've defined from the library in the top right that...

**[04:04](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=244s)** And these are the offers that Alice has access to when she's generating her emails.

**[04:09](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=249s)** We had a lot of problems with this user experience, and the first one was it was just extremely tedious. It was a really bad and, and cumbersome user experience.

**[04:17](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=257s)** The user had to enter a lot of information, and that created this onboarding friction where, uh, users couldn't actually run campaigns until they had filled out their library.

**[04:27](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=267s)** And finally, the emails that we were generating using this approach were just suboptimal. Users would have to either choose between too few ema-- uh, too few offers, uh, which meant that, uh, you'd have irre-irrelevant offers for a given lead or too many offers, which means that you have all of the stuff in the context window, and Alice

**[04:43](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=283s)** just wasn't as smart when she write the, writes those emails.

**[04:47](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=287s)** So how can we address this? Well, we had an idea, which is that instead of the seller being responsible for pushing context about the business to Alice, we could flip things around so that Alice can proactively, uh, pull all of the context about the seller into her system and then use whatever, whatever is most relevant when writing

**[05:05](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=305s)** those emails. And that's effectively what we accomplished with the knowledge base, which we'll tell you more about in just a moment.

**[05:12](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=312s)** So for the rest of the talk, we're going to first do a high-level overview of the knowledge base and how it works. Then we will do a deep dive on the pipeline, the different steps in our, uh, RAG system pipeline.

**[05:24](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=324s)** Then after that, we will talk through the user experience of the knowledge base, and we will wrap up with some lessons from this project and, uh, future plans.

**[05:33](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=333s)** So let's start out with, uh, an overview.

**[05:35](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=335s)** All right. So overview, what is knowledge base, right? It's basically a way for us to kind of get closer to a human experience. Like if a hum-- if you're training a human SDR, you would kind of get them in, and then you will basically dump a bunch of documents on them, and then they ramp up throughout a

**[05:53](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=353s)** period of like weeks or months, um, and you can basically check in on their prog-progress. Um, and similar to that, knowledge base is basically a centralized repository on our platform for the seller info, and then users can kind of come in, dump all their source material, and then we are able to reference that information at the time

**[06:11](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=371s)** of message generation.

**[06:13](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=373s)** Um, now what resources do SDRs care about? Here's a little glimpse into that. Marketing materials, case studies, uh, sales calls, press releases, you know, and a bunch of other stuff.

**[06:23](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=383s)** Um, now how do we bucket these into categories that we're actually going to parse? Uh, well, we created documents and images, websites, and then media, audio, video, and you're gonna see why that's important.

**[06:36](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=396s)** So here's an overview of what the architecture looks like. It starts off with the user uploading something, any document or resource in the client, and then we save it to our S3 bucket and then send it to the back end, um, which then, you know, creates a bunch of resources in our DB and then kicks off a

**[06:53](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=413s)** bunch of jobs depending on the resource type and the vendor selected. Now, the vendors are asynchronously doing the parsing. Once they're done, they send a webhook to us, which we consume via ingest.

**[07:03](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=423s)** And then once we've consumed that webhook, we take that parsed, uh,

**[07:09](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=429s)** uh, artifact that we get back from the ven-vendors, and then we store it in our DB and then at the same time upsert it to Pinecone and embed it.

**[07:17](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=437s)** Um, and then eventually once we store it in the local DB, we have like a UI update, and then eventually our agent can query Pinecone, our vector DB, for that stored information that we just put in.

**[07:31](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=451s)** So now that we have a high level of understanding of how the knowledge base works, let's dig into each individual step in the pipeline. There are five different steps in the pipeline.

**[07:39](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=459s)** The first is parsing, then there's chunking, then there's storage, then there's retrieval, and finally, we have visualization, which will, uh, sounds a little untraditional, but we'll cover it in a, in a moment.

**[07:52](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=472s)** So let's start with parsing. Uh, what is parsing? I think that we probably all take this for granted, but it's worth defining. Parsing is the process of converting a non-text resource into text.

**[08:02](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=482s)** And the reason that this is necessary is because, as we all know, language models, they speak text. So in order to make information that is represented in a different form like a PDF or an MP4 file or a, or an image legible or useful to the LLM, we need to first convert it to text.

**[08:19](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=499s)** And so one way of thinking about parsing is it's the process of making non-text information legible to a large language model. Um, and we do have multimodal models that are one solution to this, but there are lots of restrictions on multimodal models that make it, um, that make parsing still relevant.

**[08:35](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=515s)** So to illustrate that, we have the five different document types or resource types that we mentioned momentarily ago, uh, going through our parsing process and coming out as actually Markdown, which is a type of text that, uh, as we all know, contains, uh, some structural information and, and formatting, which is actually semantically, semantically meaningful and useful.

**[08:53](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=533s)** Let's talk about the process of how we implemented parsing, and the, the short answer is that we did not. We didn't wanna build this from scratch, and we had a few different reasons for doing this.

**[09:02](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=542s)** The first is that w- you just saw that we had five different resource types and a lot of different file types within each of them. We thought it was gonna be too many, and we thought it was gonna be too much work.

**[09:11](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=551s)** We wanted to get to market quickly. Um, the last reason was that we just weren't that confident in the outcome. There are vendors who dedicate their entire company to building an effective parsing system for a specific resource type.

**[09:23](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=563s)** We didn't want our team to, to have to become specialists in, in parsing for each one of these resource types and to build a, a parsing system for that.

**[09:30](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=570s)** We thought that maybe if we tried to do this, the outcome actually just wouldn't be that, that successful. So we chose to work with a vendor, and here are a bunch of the vendors that we, uh, we came across.

**[09:41](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=581s)** You can find ten or twenty or fifty with just a quick Google search, but these are some of the leaders that we evaluated.

**[09:48](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=588s)** And in order to make a decision, we came up with some requir-requirements, and it was three specific requirements. The first was that we needed, uh, support for our necessary resour-resource types.

**[09:57](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=597s)** That goes without saying. We also wanted Markdown output. And then finally, we wanted this vendor to support webhooks. We wanted to be able to receive that output in a convenient manner.

**[10:08](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=608s)** A few things that we didn't consider to start out with. Accuracy. Crazy, we didn't consider accuracy. We didn't consider either accuracy or comprehensiveness. Our assumption here was that most of the vendors that are leaders in the market are gonna be within a reasonable band of accuracy and comprehensiveness.

**[10:25](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=625s)** And accuracy would refer to whether or not the extracted output is-- actually matches the, the original resource. Comprehensiveness, on the other hand, is the amount of extracted information that is, uh, available, um, in the, in the final output.

**[10:39](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=639s)** And the last thing that we didn't really consider was cost, uh, to be honest, and this was because we were-- the system was pre-production. We didn't have real production data yet, and we didn't know, uh, what our usage would be.

**[10:50](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=650s)** And so we, we figured what we would do is we'd come back and optimize cost once we had real usage data.

**[10:56](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=656s)** So onto our final selections. For documents and in-images, we chose to work with LlamaParse, which is a LlamaIndex product. Uh, I think Jerry was up here earlier today. Uh, and the reasons that we chose to work with LlamaParse was, first, it supported the most number of file types out of any document parsing solution we could find, and

**[11:15](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=675s)** second, their support was really great. Jerry and his team were, were, were quick to get in a Slack channel with us, I think within just a couple of hours of us doing an initial evaluation.

**[11:25](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=685s)** And with LlamaParse, we're able to turn documents like this PDF of a s-- uh, 11x sales deck into a Markdown file like the one you see on the right.

**[11:34](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=694s)** For websites, we chose to work with Firecrawl. The other main vendor that we were considering was Tavily, and this is actually not really a m- a major knock on Tavily.

**[11:41](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=701s)** For Firecrawl, we chose to work with them because first we were familiar. We had already worked with them on a previous project. And secondly, Tavily's crawl endpoint, which is the endpoint that we would have needed for this project, was still in development at the time, so it wasn't something we could actually use.

**[11:57](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=717s)** And similar to, uh, LlamaParse with Ta-- with, uh, Firecrawl, we are able to take a website like this Brex homepage that you see here and turn it into another Markdown document.

**[12:07](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=727s)** Then we have audio and video. And for audio and video, we chose to work with a newer, uh, upstart vendor called Cloudglue.

**[12:14](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=734s)** And the reasons that we chose to work with Cloudglue were first, they supported both audio and video, not just audio. And con-- second, they were actually capable of extracting information from the video itself, as opposed to just transcribing the video and giving s- us back, uh, a, a Markdown file that contains the transcript of the audio.

**[12:32](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=752s)** And so with Cloudglue, we're able to turn, uh, YouTube videos and MP4 files and other video formats into Markdown like you see on the right.

**[12:39](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=759s)** So now that everything is Markdown, we move on to the next step, which is chunking.

**[12:43](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=763s)** All right. Markdown, let's go. Now, basically, we have a blob of Markdown, right? And we want to kind of break it down into, like, semantic entities that we can embed and put it in our vector DB.

**[12:56](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=776s)** At the same time, we wanna, uh, protect the structure of the Markdown because it contains some meaning inherently, like something's a title versus something's a paragraph. There is inherent meaning behind that.

**[13:08](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=788s)** Um, so we're splitting these long blobs of text, like 10-page documents, into chunks that we can eventually retrieve, uh, after we've embedded and stored them in a vector DB, right?

**[13:18](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=798s)** And now basically, we can im- like, take all of this and, like, we're thinking about how we can s- you know, split a long document into chunks, right? So chunking strategies.

**[13:30](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=810s)** Um, you have various things that you can do. You can split on tokens, you can split on sentences. You can also split on Markdown headers, right? And then you can do like LLM calls and have an LLM split your [chuckles] document into chunks, you know, or any combination of the above.

**[13:46](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=826s)** Um, now, what you wanna ask yourself when you're deciding on a chunking strategy is like, um, what kind of logical units am I trying to preserve in my data, right?

**[13:55](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=835s)** What do I eventually want to extract during my retrieval, right? What strategy will keep them intact, and at the same time, you're able to successfully embed them and store them in whatever DB you want.

**[14:06](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=846s)** Um, so and then should I s- try a different strategy for different resource types? We have like, we have to deal with PDFs, PowerPoints, videos, right? Um, and then eventually, what kinds of queries or retrieval strategies am I expecting?

**[14:20](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=860s)** Um, and then we ended up with like a combination of all the three, like, all the things that we mentioned. So we split on Markdown headers, and then we kind of a waterfall.

**[14:30](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=870s)** So because we want our, like, records in our vector DB to be a certain token count, so we split on Markdown headers, and then we split on sentences, and then eventually we split on tokens.

**[14:41](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=881s)** And then, yeah, it's like worked well for us, uh, for all types of documents. Um, and it has successfully preserved our Markdown chunks that we can kind of cleanly show in the UI.

**[14:51](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=891s)** Um, and it also prevents super long chunks, which are, you know, diluting the meaning behind your document if you end up with that.

**[14:58](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=898s)** Okay, so we have split all of our Markdown into individual chunks. It's now time to put those chunks somewhere. We're gonna store them. Let's talk about storage technologies. So for storage technologies, I'm sure everyone is, like, here for the RAG section, so they think that we're using a vector database.

**[15:12](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=912s)** We actually are using a vector database. But to be pedantic, RAG is Retrieval-augmented generation, so we all know that, uh, anytime you're retrieving context from an external source, whether it's a graph database or Elasticsearch or, uh, a file in the file system, that also qualifies as RAG.

**[15:29](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=929s)** Um, some of the other options you can use for RAG, uh, I just mentioned a graph database, document databases, uh, relational databases, key-value stores. You could even use object storage like S3.

**[15:41](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=941s)** In our case, we did use a vector database, and that's because we wanted to do simi- similarity search, which is what vector databases are, are built for and optimized for.

**[15:51](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=951s)** Once again, we had a lot of options to choose from. This is, uh, not a complete or an exhaustive list.

**[15:58](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=958s)** In the end, we chose to work with a company called Pinecone, and the reason that we chose to work with Pinecone was first, it was a well-known solution. We were kind of new to the space, and we thought, probably can't go wrong going with the market leader.

**[16:11](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=971s)** It was cloud-hosted, and so our team wouldn't have to spin up any additional infrastructure.

**[16:16](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=976s)** It was really easy to get started. They had great getting started guides and SDKs.

**[16:21](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=981s)** Uh, they had embedding models bundled with the solution. So for a vector database, typically you have to embed the information before it goes into the database. Uh, that would require the use of a third-party or an external vector da- vector, uh, excuse me, embedding model.

**[16:33](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=993s)** And, uh, with Pinecone, we didn't actually have to go find another embedding model provider or host our own embedding model. We just used the one that they provide. And last but not least, their customer support was awesome.

**[16:43](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1003s)** They got on a lot of calls with us, helped us analyze, uh, different vector datas- database options and think through, uh, graph databases and graph RAG, whether that made sense for us.

**[16:54](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1014s)** So retrieval, the RAG part of the RAG workflow that we just built, right? Um, you'll see that there's actually an evolution of different RAG techniques over the last year.

**[17:04](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1024s)** We started off with just traditional RAG, which is kind of a play on you're pulling information and then enriching your system prompt for an LLM API call, right? And then eventually, that turned into an agentic RAG form, where now you have all these tools for getting information retrieval, and then you attach those tools to whatever agentic flow

**[17:24](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1044s)** that you have, and then it calls the tool as a part of its larger flow, right? Now, something we- we're seeing emerge in the last couple of months is deep research RAG, where now you have these deep research agents which are coming up with a plan, and then they execute them, and the plan may contain one or

**[17:41](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1061s)** many steps of retrieval, right? These deep research agents can go broad or deep depending on the context needs, and they can evaluate whether or not they wanna do more retrieval.

**[17:51](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1071s)** Um, we ended up building a deep research agent. Um, we actually used a company called Letta. Letta is a cloud agent provider, and they're really easy to build with.

**[18:02](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1082s)** Um, how it works, basically, we pass in the lead information to our agent, and then it basically comes up with a plan. Plan contains one or many context retrieval steps, and then eventually You know, does the tool call, summarizes the results, and then generates an answer for us in a nice clean Q&A manner, right?

**[18:23](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1103s)** And then this is kind of how it looks like for a system with two questions that we ask. Um,

**[18:30](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1110s)** Vis?

**[18:30](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1110s)** Now on to visualization, the most, uh, mysterious part of the pipeline. So what does visualization have to do with a, a RAG or ETL pipeline? Um, for more context, our customers are trusting Alice to represent their business.

**[18:44](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1124s)** They really want to know that Alice knows her stuff, that she actually knows the products that they sell, and she's not gonna lie about case studies or testimonials or, uh, make things up about the pain points that they address.

**[18:53](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1133s)** So how can we reassure them? In our case, we came up with a solution which is to let Al- let users peek into Alice's brain. Get ready.

**[19:02](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1142s)** This is what that looks like. We have a, an interactive three-D visualization of the knowledge base available in the product. What we've done here is taken all of the vectors, vectors from our, uh, Pinecone vector database and, uh, collapsed, or actually, excuse me, I think the correct term is projected them down to just three dimensions.

**[19:21](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1161s)** So we're gonna render them as nodes in three-dimensional space.

**[19:23](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1163s)** UMAP.

**[19:24](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1164s)** Um, [chuckles] UMAP. With using UMAP. Uh, and once the nodes are visible in this space, you can click on any given node to view the associated chunk. This is one of the ways that, uh, for example, our sales team, our support team will demonstrate Alice's knowledge.

**[19:40](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1180s)** Now how does it look like in the actual UI, right? Basically, you start off with this nice little modal. You know, you drop in your URLs, your web pages, your documents, your videos, and then you click Learn, and then it kinda shows up nicely in the UI.

**[19:53](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1193s)** Um, you have all the resources there, and then you have the ability to interrogate Alice about what she knows of your knowledge base, right? It's a really nice agent that we built, again, using Letta.

**[20:04](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1204s)** And here's how it looks like in the campaign creation flow. You see that on the left-hand side we have the knowledge base content showing up as a nice Q&A where you can click on the questions and it shows you a dropdown of the chunks that we retrieve, and these were used as a part of the messaging flow.

**[20:21](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1221s)** So now with that, we have achieved our goal. Our agent is closer to a human than being an email-a-tron, right? We are now, [laughs]

**[20:30](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1230s)** we are now basically, uh, emulating how you onboard a human SDR. You dump in a bunch of context, and they just know.

**[20:38](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1238s)** So in conclusion, the knowledge base was a pretty revolutionary project for our product and really changed the user experience and also leveled up our team a lot. Uh, we learned a lot of lessons.

**[20:48](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1248s)** It was hard to create this slide, but there are just three that I wanna highlight for you today. The first was that RAG is complex. It was a lot harder than we thought it was gonna be.

**[20:57](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1257s)** There were a lot of micro-decisions made along the way, a lot of different technologies we had to evaluate. Supporting different resource types was hard. Hopefully you all have a better appreciation of how complicated RAG can be.

**[21:08](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1268s)** The second lesson was that you should first get to production before benchmarking, and then you can improve. And the idea here is that with all of those decisions and vendors to evaluate, uh, it can be hard to get started.

**[21:19](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1279s)** So we recommend just getting something in production that satisfies the product requirements and then establishing some real benchmarks which you can use to iterate and improve.

**[21:28](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1288s)** And the last learning here was that you should lean on vendors. You guys are all gonna be buying solutions, and they're gonna be fighting for your business. Make them work for it.

**[21:36](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1296s)** Make them teach you about the different, uh, the different offerings and why their solution is better.

**[21:41](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1301s)** And so our future plans are to first track and address hallucinations in our emails,

**[21:47](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1307s)** evaluate parsing vendors on accuracy and completeness, those, uh, metrics that we, uh, identified earlier, experiment with hybrid RAG, the introduction of a graph database alongside our vector database, and finally to just focus on reducing cost across our entire pipeline.

**[22:03](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1323s)** And if any of this sounds interesting to you, we are hiring, so please reach out to either Satwik or myself.

**[22:07](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1327s)** Join us.

**[22:09](https://www.youtube.com/watch?v=KWmkMV0FNwQ&t=1329s)** And, uh, thank you all for coming today. [audience applauding] [upbeat music]
