---
title: "EyeLevel Launch: Your RAG is Tripping, Here's the Real Reason Why"
video_id: "8RbTZl7bs5U"
url: "https://www.youtube.com/watch?v=8RbTZl7bs5U"
upload_date: "2025-02-06"
date_precision: "exact"
duration: "6:13"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 882
---

# EyeLevel Launch: Your RAG is Tripping, Here's the Real Reason Why

[Watch on YouTube](https://www.youtube.com/watch?v=8RbTZl7bs5U) · uploaded 2025-02-06 · 6:13 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/8RbTZl7bs5U-eyelevel-launch-your-rag-is-tripping-heres))

## Transcript

**[00:00](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=0s)** [upbeat music] Hi, my name's Ben. I'm co-founder of EyeLevel.ai, and I've been building applications powered with AI for the last 15 years.

**[00:22](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=22s)** First at IBM Research, then at IBM Watson, later working with major brands like The Weather Channel, and now at EyeLevel, where we've built the world's most accurate and scalable RAG platform.

**[00:36](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=36s)** Using our no-code tools and APIs, our users can upload documents and receive the most accurate retrievals in minutes. We've been developing our solution for the last four years, and we're among the first early users that were admitted to the GPT-3 beta program.

**[00:53](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=53s)** We found it easy to get started with RAG and very difficult to master. In our own experience, RAG applications can have error or hallucination rates as high as thirty-five percent, especially when the knowledge base consists of the kinds of complicated documents that are commonly found in the enter- enterprise.

**[01:14](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=74s)** The source of these errors is rarely the LLMs or the prompts. Instead, it's typically RAG itself, or more specifically, the quality and relevance of retrieved content. And the problems with content generally fall into one of three categories: bad or improperly extracted text, missing information from the surrounding parts of the document that's lost during

**[01:39](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=99s)** chunking, or visual elements that are not extracted at all.

**[01:44](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=104s)** Most commonly, the problems with RAG are content ingestion problems, and advanced RAG techniques that help you solve these problems can take hundreds of hours to implement. We've spent the last four years tackling these difficult data engineering problems and have built the solutions to them into our ingestion pipeline.

**[02:05](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=125s)** As a result, our users are able to build the most accurate RAG applications in just minutes, and our customers, such as Air France and Dartmouth, tell us that their RAG applications respond correctly more than ninety-five percent of the time.

**[02:19](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=139s)** In a recent study, our app-- our platform achieved ninety-eight percent accuracy against complicated real-world documents and outperformed some of the most popular solutions in market by as much as a hundred twenty percent.

**[02:33](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=153s)** I'm gonna quickly, quickly walk you through the unique approach we take to achieve this high level of accuracy, and I'll start by telling you that we don't use vector databases at all, and in fact, we think they may not be the best technology solution for a lot of RAG applications.

**[02:49](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=169s)** Instead, what we do is we create what we call semantic objects, and we do a multifield search across the attributes of this object. I'll show you what that means with a real example from Air France.

**[03:01](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=181s)** Air France has been using our platform for the last year to build a ChatGPT-like copilot for their call center agents.

**[03:10](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=190s)** They wanted to understand their knowledge base, which consists of hundreds of thousands of documents just like this one, filled with tables, figures, and text sca- uh, scattered across the pages.

**[03:22](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=202s)** In our ingestion pipeline, the first thing we do is run a vision model that we fine-tune with millions of documents to identify where the images, the tables, and the text are.

**[03:32](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=212s)** Then we run them through dedicated multimodal processing pipelines to extract the visual and written information.

**[03:40](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=220s)** When you do RAG, you have to break apart this document into smaller chunks. When you do that, you quite often lose information from around the chunks, things like what section of the document it came from or even which document it came from.

**[03:55](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=235s)** If you were to ask questions about a book and receive random paragraphs from the book, chances aren't great you'd get good answers, and that's kind of what's happening with chunking and the loss of the context.

**[04:08](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=248s)** That's why we created semantic objects. It consists of the original chunk text as well as auto-generated metadata that preserves the information around the text, and then we re- rewrite the text into two ideal formats, one for search and one for completion.

**[04:30](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=270s)** Thank you. [laughs]

**[04:30](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=270s)** Hope you're networking right now.

**[04:31](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=271s)** Yeah. Let, let me, let me, let me show you what that looks like with an example. So this is a figure from one of Air France's documents. If you were to OCR this and extract the text from it, vectorize it, put it in your vector database, it would look something like this.

**[04:47](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=287s)** Look at how much information is lost in the process, though. Instead, what comes out of our ingestion pipeline is something like this,

**[04:57](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=297s)** and this, this includes both the search version as well as the completion version of the text.

**[05:04](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=304s)** When we receive a search query, we do something similar. We rewrite the query into a format that's compatible with the objects. Then we search the entire object, the original text, the auto-generated metadata, and the search version of the text.

**[05:20](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=320s)** We use a fine-tuned LLM to re-rank the results and improve the accuracy. And in total, in our ingestion and search, there are more than nine models that are fine-tuned

**[05:32](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=332s)** to help deliver this kind of accuracy. The end result is the world's most accurate RAG platform, and our users are able to build enter- enterprise-quality, production-ready applications in minutes, not months.

**[05:46](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=346s)** Uh, I invite you to try it for yourself, though, EyeLevel.ai/XRay. [laughs]

**[05:51](https://www.youtube.com/watch?v=8RbTZl7bs5U&t=351s)** Thank you very much. Thank you, Ben. All right. [upbeat music]
