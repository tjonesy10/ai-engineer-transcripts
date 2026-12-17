---
title: "Structuring the Unstructured - Cedric Clyburn, Red Hat"
video_id: "-x5GEVnkuRw"
url: "https://www.youtube.com/watch?v=-x5GEVnkuRw"
upload_date: "2026-06-28"
date_precision: "exact"
duration: "20:41"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3957
---

# Structuring the Unstructured - Cedric Clyburn, Red Hat

[Watch on YouTube](https://www.youtube.com/watch?v=-x5GEVnkuRw) · uploaded 2026-06-28 · 20:41 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/-x5GEVnkuRw-structuring-unstructured-advanced-document-parsing))

## Transcript

**[00:00](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=0s)** Hey, hey. Welcome. My name is Cedric Clyburn. I'm an open source engineer here at Red Hat, and I think we can all agree that context is the most important aspect to building an AI application or an agent, right?

**[00:11](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=11s)** It's the reason that harnesses have become so popular in order to manage the LLM's context. But the thing is, no matter what model or agent that you're using, there is so much data that we're not able to use properly because it's in unstructured formats.

**[00:25](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=25s)** I'm talking everything from PDFs to presentations to contracts and technical docs, even meeting notes, scanned documents, diagrams, tables, images and more. And sorry, I know that's a lot, but you understand what I mean, right?

**[00:38](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=38s)** All this data needs to be transformed into something that an LLM can actually understand. And that's why by the end of this session, you'll understand how to extract structure from raw enterprise documents and use it to power better downstream AI systems like RAG and agents.

**[00:54](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=54s)** So let's get started. Now, I think Jensen from NVIDIA made this point super clear at his keynote, that unstructured data is becoming this new context layer for AI. And the reality, though, for many teams, and I know this personally working at Red Hat, that PDFs and data are spread across dozens of different systems.

**[01:12](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=72s)** So we've got a lot to cover today. As you might know, a large majority of the world's data is unstructured, and so no matter what model you're using, if you're working with data like PDFs and unstructured types of formats, this is a bit tricky to work with because there are solutions out there, but they might be proprietary

**[01:29](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=89s)** or require you to send your private data to someone else's server. And for not just text, how do we take documents and their graphs or tables and images to formats that LLMs can understand, like Markdown or JSON?

**[01:42](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=102s)** And I'm going to show you how in the session today, because we're going to be using an open source tool, part of the Linux Foundation that is called Docling, and learn about extraction, parsing, chunking and much more.

**[01:53](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=113s)** And I've got some live demos for you, so we're going to have some fun. And just in case you'd like it, we have the session slides here on the right and a little overview of the specifics I'll be showing you in today's session.

**[02:04](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=124s)** But without further ado, let's get started. So why is there a need for advanced document processing? As I briefly mentioned before, you might have a lot of technical documentation or meeting minutes or different types of documents and invoices that you need to use in maybe RAG or different type of applications where the, uh, context is provided to

**[02:25](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=145s)** an LLM. So whether it's RAG or retrieval-augmented generation to answer questions based on this data, or you're using this to fine-tune a new specialized model, well, data is this key ingredient behind those applications.

**[02:39](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=159s)** And it doesn't matter if you're using, you know, NVIDIA acceleration or, uh, an open source or proprietary model. That data and the way you process it is the key determining factor in whether your answer is going to be correct or incorrect for the user or customer at the end of the day.

**[02:56](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=176s)** And that's what's most important. And how important is it? Well, I have this viral tweet from earlier where twenty scientific papers now feature a new nonsensical term that doesn't exist because AI misinterpreted a very old article that was scanned and taken to a PDF, merging two different words from two different columns in this PDF.

**[03:17](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=197s)** And because researchers are using these models in order to help them, right, now we have different types of scientific papers that all feature this word and are even being cited by other people.

**[03:28](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=208s)** And so that's how important it is to make sure that the data that we're processing is processed in a way that's accurate and not hallucinated and able to be used confidently in our applications that we're delivering to users and customers.

**[03:42](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=222s)** So it's quite important. Now, if we were to use a tool like Docling that I can run on my own machine, you could see that these two words are quite far away from each other and shouldn't have been combined in the first place.

**[03:54](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=234s)** But that's how we're going to learn about extracting this text here in a second. Now, if we were to try a simple PDF parser for a PDF like this that includes, um, a table here, it has an image, there's captions, and there's regular sections of text.

**[04:08](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=248s)** Well, we might get an answer like this here on the right in Markdown. You know, this might be very fast and cheap to run even on CPU. But the issue is, is that a lot of this text has been truncated, has been merged, and isn't decipherable even by me as a human.

**[04:25](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=265s)** And if I sent this to a model, I don't think I could trust that the model could extract specifics from, say, for example, this table, because the table has been kind of just spit out linearly.

**[04:35](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=275s)** And this information isn't fit for most use cases where I need to ask questions or have an agent do validation and extraction on this s-source data. So this isn't going to cut it, right?

**[04:48](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=288s)** There's undesired page headers. We don't understand the table. And where's the content from the image, right? It's not even there. When we are using frontier models, this is, um, kind of not bad, right?

**[04:59](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=299s)** But quite expensive. If I'm sending this to a model that's maybe thirty dollars per million output tokens, you can see how this can get quite expensive as I scale this up to dozens or hundreds or in a lot of cases, thousands of PDFs that organizations have to work through to use in an AI application.

**[05:16](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=316s)** And the differences between maybe a five point one of a model that was deprecated and the five point two version of a model make it tricky to have structured output that's consistent every single time.

**[05:27](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=327s)** And so while it might be good quality, and I can see that most of this looks accurate in the exported Markdown, we might be susceptible to hallucinations because models are non-deterministic, and this is really tricky at scale.

**[05:40](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=340s)** And so what is the middle ground? Well, that's where Docling comes in. It's a fast and cheap and most importantly, local CLI and library that I can use to take various types of input sources and convert this to Markdown, JSON and a Pydantic data type that I can use in my applications and that I can scale up

**[06:00](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=360s)** if I have thousands of different types of formats that need to be used or translated to something like Markdown. And so we re-rendered this as HTML, but you can see here we've got this export of the specific table that we had here previously, because as a PDF This data type is spread out and it's proprietary, so it's

**[06:22](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=382s)** hard to extract this type of data from the source PDF here. And I'll show you how Docling does it by using a combination of OCR and specific vision models that extract the format and allow me to do things like structured output if I only, say, for example, want a specific column to be outputted from a content source.

**[06:43](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=403s)** So it's really cool. And I've been using it at Red Hat. My team uses it because we have thousands of PDFs that we need to work with, specifically from product documentation.

**[06:52](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=412s)** But also we have content like images that we want to extract using vision models. And what Docling does with a pip install docling is allow me to convert single documents or websites or anything else to Markdown or whatever file type I want and be able to work with the page layout, so I don't lose the consistency and

**[07:10](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=430s)** the structure of the source document. And there's a lot of other integrations and for situations where maybe you need to run this locally, or you don't want to pay for a service, or you have an air-gapped environment.

**[07:23](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=443s)** So you're able to do this using this open source project that is part of the Linux Foundation. So before I show you the quick demo that I want to highlight the project, I want to talk a little bit about scale and cost.

**[07:36](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=456s)** As I just mentioned it there earlier, but there is a public use case I want to show you from Leandro at Hugging Face, where he compared a source of Common Crawl PDFs and where he did a little bit of pre-work on them and actually extracted the structure using OCR and using Docling in order to remove certain parts

**[07:55](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=475s)** and clean this up for the FinePDFs export, which is thousands of tokens from PDFs around the web that you could use for training a model, et cetera. But the two comparisons he did using GPU and using CPU for Docling allow him to do this at fifty times of a cost savings compared to VLMs and OCR naively.

**[08:19](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=499s)** And so this is what's really cool is that you can really scale this up, and he did this on CPU and not needing GPU, which is really cool. And it's not just document conversion, right?

**[08:29](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=509s)** So his example was getting things ready from PDFs, but let's say we have images, right? This image with a vision language model was able to be described and annotated right from this specific image right here.

**[08:42](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=522s)** Now we have all of this really important context that can be used in a RAG application as an example, but also just for the end user to be able to understand what's happening in this image.

**[08:53](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=533s)** And say, for example, the SME doesn't work there anymore at the organization, now we have a way to understand what this is with the help of an LLM, whether proprietary or local.

**[09:04](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=544s)** And then finally, it's not just document conversion and annotation, but also structured output. Say, for example, I have this invoice and I need to extract specifically the bill number, the total invoice price, uh, the name of the sender.

**[09:17](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=557s)** We're able to get that in a format that is structured, so I don't have to worry about, hey, it's going to pull in like the headings and titles. No, I just want the, you know, total invoice price and the bill number, and I can get that in a format that's Pydantic, but also just, uh, super simple if

**[09:34](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=574s)** I'm just trying to get a couple things out of a huge document. So let's hop over to the demo. Let me show you what I'm talking about. And by the way, we're going to be using this Docling workshop repository for the demos today, so feel free to check it out.

**[09:45](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=585s)** In this first example, we're going to be using Docling to convert a popular file type like a PDF because remember that data is the foundation for all AI systems, and in order to leverage that data, we have to properly ingest different file formats with accuracy.

**[09:58](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=598s)** And without doing that, we can lose information or information can become unreadable from tables and diagrams and images. So with Docling, what we're able to do with a simple pip install down here is start processing some of these different file types.

**[10:12](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=612s)** So I'll show you how we do that. First off, we're going to be importing essential components like the document converter, as well as some other dependencies. And I'll show you the simplest way, which is to just start out with a PDF that we have online, which is Docling's own research paper.

**[10:28](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=628s)** And here you can see we have different titles and subtitles. We have components such as images and captions that we have here. And at the bottom of this PDF, we also have something like a table here that we need to extract, as well as images that might be helpful for our AI application or agent.

**[10:44](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=644s)** So let me come back to the notebook here, and I'll show you how we do this simple conversion by using the Docling's document converter and exporting this to Markdown.

**[10:54](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=654s)** So here you can see is a rough example of how fast this can be for a eight-page PDF to be able to export this in a way that an LLM can start using, right?

**[11:04](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=664s)** But at the same time, this is a Pydantic data type. So you can see we can explore this PDF, the number of pages and tables, and see what is on which page of this PDF and export this into a variety of different formats like Markdown, HTML, dictionary and much more.

**[11:20](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=680s)** But the real value here is not just with basic text and columns, but working with tables. So this PDF here has a variety of different tables that we want to be able to extract, and so by doing a converter for this specific document, we can then extract these tables here and be able to export this to a

**[11:38](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=698s)** data frame so we can render this out in our Jupyter notebook here. So as I run this cell, you can see that we've exported eight different tables from that source PDF, and we can list these but also be able to get these in a format ready to use in a RAG application or just to query with our

**[11:54](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=714s)** LLM. So we've taken a look at how to pull text and tables from a PDF, but what about visualizing and extracting images from that source document as well? Now, for this specific example, what we'll do is set up a PDF pipeline that will allow us to scale up the images and push this into a document converter.

**[12:13](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=733s)** So now when I go to inspect the images and picture content in the cells-

**[12:18](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=738s)** We can see this nicely mapped out where we have the picture, so the source image, the caption of that, and all of the embedded text elements that we could use in some type of retrieval-augmented generation application to ask questions about, hey, what's happening in these different photos in our source PDF?

**[12:35](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=755s)** I think what would help here is also to be able to visualize the document layout by using the bounding boxes provided by the layout visualizer here. So here what we're going to do is visualize all of the different elements and components that can be extracted from, say, for example, that source PDF.

**[12:52](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=772s)** So section headers or text or subtitles or different components such as that photo that we just pulled and extracted from the PDF. So this is one of the models that Docling provides, which can be used for situations where you might have personally identifiable information from a customer that you want to remove from a source document type before

**[13:11](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=791s)** you extract that into your application. We can also use vision language models in order to enrich the source images and diagrams that might be in these document types using something like Ollama or a third-party LLM.

**[13:24](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=804s)** So what we're going to do here is set up a PDF pipeline that's going to use a local running Granite model and say, "Hey, give us a detailed description of what's happening in this image."

**[13:34](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=814s)** And with that document converter, we're going to go ahead and display that enriched document by calling the OpenAI endpoint with Ollama that we have running locally at the completions endpoint.

**[13:45](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=825s)** And so here we have an annotated caption of what's happening with that Docling pipeline image that we were taking a look at earlier, where originally we were just pulling the caption, but now we can use a vision language model to describe what's happening in these photos.

**[13:57](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=837s)** And with all this additional information, this can help us to build a really solid RAG pipeline to where we can do questioning and answering over our source data. And for this example, I want to show you what's known as chunkless RAG or agentic RAG using Docling.

**[14:13](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=853s)** And now by starting off with our document outline, so processing a PDF with Docling like we just did, we can allow an LLM to be able to pick the most relevant part of the document that is related to the user's question and pull that full text from the Docling document itself to try to answer that question for

**[14:33](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=873s)** the user. And this can run in an agentic loop. And what's really important here is that we're doing RAG, but without having to use a chunker or embedding model or vector database, et cetera, et cetera.

**[14:44](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=884s)** So the index ends up being the Markdown outline of the document. Now, when the user asks a question, the entire retrieval index typically would be thousands of vectors in a database where we would do semantic similarity to make sure, hey, these sections are similar to the user's question.

**[14:59](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=899s)** But for us, what we're going to do is be able to see a Markdown outline of the document with each section summary outline. So if the LLM is looking for something about getting started with Docling, well, it can just pull from this reference of text to see that Docling can be installed from PyPI, and that's the entire

**[15:16](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=916s)** retrieval index. So let's say we have a query, "What are the main AI models used in Docling?" Well, we're setting up a RAG agent here to be able to iterate on that specific question about five times.

**[15:29](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=929s)** So we see that there are twenty sections available when the user's asked the question, and we're going to search for that specific part of text that talks about the AI models and be able to determine, hey, is this relevant to answering the question?

**[15:43](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=943s)** And you can see here the final answer in one iteration was pulled from that source material without having to go in a vector database, but instead search that Docling document structure for the specific text.

**[15:55](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=955s)** So it's a quite interesting way to be able to answer users' questions through this chunkless retrieval-augmented generation pattern. And while this first example might have been simple, what we can do is also pull the IBM twenty twenty-five annual report into the context here, which has four hundred and eighteen sections, so it's much larger, and ask a question

**[16:15](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=975s)** like, "Hey, what was Red Hat's revenue growth in twenty twenty-five, and how did it contribute to an overall software segment?" And so here we're going to be iterating multiple times to figure out, hey, is this section relevant to the user's question?

**[16:29](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=989s)** And if not, we need to pull in more information. And so that is how chunkless RAG can work in a situation where you're using a tool like Docling. But what happens when we have hundreds or hundreds of thousands of PDFs that we want to have processed?

**[16:43](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=1003s)** Well, this is where we can deploy Docling as a REST API service using something that's known as Docling Serve. This allows us to scale things up and to run this as a microservice, as a container, or through Kubernetes.

**[16:55](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=1015s)** So when we set things up here, we're going to do a pip install docling-serve, and we're going to be able to serve this from a CLI with Docling Serve on a specific port.

**[17:05](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=1025s)** Or once we have that server started, be able to send things to that specific endpoint with different types of options and arguments like, hey, do we want OCR? Do we want a specific back end, or do we want images annotated?

**[17:18](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=1038s)** And so that's how we can scale things up and allow this API endpoint to be able to handle hundreds or thousands of different document types at a time. And let's say, for example, that you're trying to build an AI agent, you can also use the Docling MCP server.

**[17:32](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=1052s)** So this allows us to automate things with our AI agent and give it the capabilities that Docling has through that Model Context Protocol and allow us to standardize the communication between, say, for example, Claude Code or Continue in our developer CLI to the MCP server, which can handle the document processing for us without us having to know

**[17:53](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=1073s)** all of those different arguments and commands. So it makes it quite easy. And the example I show here is by using one of the Qwen models on my own Mac itself and connecting this to my VS Code instance.

**[18:05](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=1085s)** So let's understand the tools that are available. For the MCP server, we have conversion tools, generation tools, say, for example, if I want to process a specific part of a PDF, and manipulation tools, and this is all provided to the LLM and the agent that we're going to be using with the MCP server.

**[18:23](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=1103s)** So here I'm just checking that my local MLX server to run an LLM is running, and it looks like we've got Qwen three point six here. And we're going to verify that the Docling MCP server is also running, which would be done using uvx here.

**[18:37](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=1117s)** And so we'll do that in this cell here to make sure that the MCP server is available. Now, in Claude Code or Codex or another type of AI application, we're going to install the extension.

**[18:49](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=1129s)** So for us, this means adding an MCP server in the config.yaml. And now, at this point, we can use a model and an MCP server to do things such as, hey, convert this document and give me a summary, or create a document with a section of action items and pull in a list from another PDF and export

**[19:09](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=1149s)** that as Markdown. So we can use all of those Docling components through the MCP server in order to agentically process and parse these documents using an AI agent like Cursor or Claude Code or one of the many open source options that are out there.

**[19:26](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=1166s)** Now let's head back to the slides and wrap things up. So let's put it all together. With Docling, we've seen that we can take a PDF into a format like Markdown or JSON with a fully local operation from our own machine without even needing a GPU.

**[19:39](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=1179s)** It's fast, it's cheap, and most importantly, it's open source. So I encourage you to check it all out. Behind the scenes, there's different pipelines that use a combination of OCR and layout analysis to structure everything together, put it together as a Pydantic Docling document that then you can use to export to different types of formats, create datasets,

**[20:00](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=1200s)** chunk that using the hybrid chunker, and do so much more. It integrates with a lot of different RAG frameworks and agentic systems and harnesses, so feel free to try it out.

**[20:09](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=1209s)** And I want to give a big thank you to the AI engineering team for having me on. This is something that I'm really passionate about with processing documents, but also doing this in an open source way because, you know, we're here at Red Hat, and we love open source.

**[20:22](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=1222s)** So feel free to check out the slides. Connect with me on LinkedIn. I appreciate the opportunity. Enjoy the conference and keep up with the AI engineering ecosystem. Things are looking super bright right now for the open source world and for AI engineers in general.

**[20:37](https://www.youtube.com/watch?v=-x5GEVnkuRw&t=1237s)** So see you next time, and thanks for watching.
