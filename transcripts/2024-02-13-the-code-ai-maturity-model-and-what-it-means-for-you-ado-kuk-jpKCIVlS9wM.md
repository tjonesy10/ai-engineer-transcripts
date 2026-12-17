---
title: "The Code AI Maturity Model and What It Means For You: Ado Kukic"
video_id: "jpKCIVlS9wM"
url: "https://www.youtube.com/watch?v=jpKCIVlS9wM"
upload_date: "2024-02-13"
date_precision: "exact"
duration: "7:58"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1122
---

# The Code AI Maturity Model and What It Means For You: Ado Kukic

[Watch on YouTube](https://www.youtube.com/watch?v=jpKCIVlS9wM) · uploaded 2024-02-13 · 7:58 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/jpKCIVlS9wM-code-ai-maturity-model-what-it-means))

## Transcript

**[00:00](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=0s)** [on hold music] Hello, and welcome to my talk on how we're thinking about the Levels of Code AI.

**[00:20](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=20s)** My name is Ado Kukic, and I am the director of DevRel at Sourcegraph. At Sourcegraph, we're building Cody, the only AI coding assistant that knows your entire codebase. To help educate our customers and users, as well as shape our thinking of Code AI, we've been using a concept that we call Levels of Code AI internally.

**[00:44](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=44s)** These levels have really resonated with our community, so we wanted to publicize them and start a conversation with the broader developer community, and where better to do it than at the AI Engineer Summit.

**[00:56](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=56s)** When we talk about Code AI, we refer to software that builds software. Today, ninety-two percent of developers are using Code AI tools, whereas this number was just one percent a year ago.

**[01:11](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=71s)** Our founder and CEO, Quinn Slack, has shared a bold prediction that in five years, ninety-nine percent of code will be written by AI. While we await that future, let's talk about how we see the Levels of Code AI today.

**[01:27](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=87s)** We see six distinct levels across three different categories. Human-initiated, where humans are the primary coders; AI-initiated, where AI starts to take a proactive role in software development; and AI-led code, where AI has full autonomy over a codebase.

**[01:47](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=107s)** We'll contrast these levels of code with the SAE levels of autonomy for vehicles. Let's dive in.

**[01:54](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=114s)** At level zero, the developer writes all code manually without any AI assistance. The developer is responsible for writing, testing, and debugging a codebase. AI does not generate or modify any part of the codebase, but IDE features like symbol name completion can provide a bit of assistance.

**[02:15](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=135s)** This level reflects the traditional software development process before introducing any AI assistance into the development workflow.

**[02:25](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=145s)** A vehicle operating at level zero is fully reliant on the human driver for acceleration, steering, braking, and everything in between. At level one, the developer begins to use AI that can generate single lines or whole blocks of code based on developer intent.

**[02:42](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=162s)** For example, a developer might write the signature of a function, and the AI will infer the context and generate the implementation details for said function. At level one, the AI assistant has been trained on millions of lines of open source code and can leverage this to provide superior completions based on the developer's guidance.

**[03:05](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=185s)** SAE level one vehicles still require the full attention of the human driver, but offer features such as cruise control or lane centering that make driving an easier, safer, and more comfortable experience.

**[03:20](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=200s)** At level two, the AI coding assistant has superior understanding and context of the codebase it is interacting with. Where at level one the context is broad and general, a level two AI coding assistant has specific context about the codebase that it is working in.

**[03:38](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=218s)** This allows the AI assistant to make better suggestions for code completions. For example, if you were working in a Node.js codebase and were using the Axios library to handle HTTP requests, a level two AI assistant would provide autocomplete suggestions based on the Axios library, as opposed to a different node HTTP library like Fetch or SuperAgent.

**[04:02](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=242s)** At SAE level two, we get partial automation. The human driver is still in control and can override anything the car does at any time, but features such as traffic-aware cruise control or automatic lane changes can make driving a much smoother experience.

**[04:18](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=258s)** At level three, the developer provides high-level requirements, and the AI assistant delivers a code-based solution. The AI coding assistant goes beyond generating singular snippets of code to building out full components and even integrations with other pieces of software.

**[04:36](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=276s)** Rather than writing the code themselves, a developer could instruct a level three code AI assistant to add a user authentication to an application that they are building, and the coding assistant would generate all of the code required.

**[04:50](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=290s)** The coding assistant could then explain to the developer the code it wrote, how it works, and how it integrates with the rest of the application. SAE level three is also the first level where the vehicle itself takes on the primary role of driving, with the human driver being a fallback in case the vehicle cannot drive itself safely.

**[05:09](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=309s)** The vehicle can perform most of the driving tasks, but may encounter situations where it cannot adequately perform these tasks, so it's forced to give control back to the human driver.

**[05:20](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=320s)** At level four, the code AI assistant can proactively handle coding tasks without developer oversight. Let's imagine a few scenarios where a level four code AI assistant would play a role.

**[05:33](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=333s)** A level four capable code AI assistant could continuously monitor your code changes and autonomously submit PRs to ensure your documentation stays up to date. Even better, the coding assistant could monitor bug reports from customers and submit PRs to fix the issues.

**[05:51](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=351s)** The human developer could then simply review the pull requests and merge them.

**[05:57](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=357s)** Level four SAE vehicles can perform virtually all driving tasks under specific conditions. For example, Waymo operates a fleet of fully automated self-driving taxis in cities where they have high-quality mapping data and can provide a safe driving experience for passengers without human drivers.

**[06:17](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=377s)** A customer simply hails a Waymo taxi using a mobile app, provides a destination, and the vehicle is responsible for taking the passenger to their final destination without any additional human input.

**[06:31](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=391s)** At level five, the AI assistant requires minimal human guidance on code generation and is capable of handling the entire software development life cycle. The developer provides high-level requirements and specifications.

**[06:45](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=405s)** The AI then designs the architecture, writes production quality code, handles deployment, and continuously improves the codebase.

**[06:55](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=415s)** The developer's role is to validate that the end product meets the stated requirements, but the developer does not necessarily look at the generated code.

**[07:04](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=424s)** The code AI assistant has complete autonomy to take code from concept to production.

**[07:11](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=431s)** A self-driving car capable of level five driving automation can perform all driving tasks under all conditions, humans optional. The car is responsible for making all the decisions. At this level, a steering wheel or any ability for a human to override the car is unnecessary.

**[07:31](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=451s)** So there you have it. The six levels of Code AI, or at least how we're thinking about them at Sourcegraph. Do you agree? Disagree? We'd love to hear your thoughts.

**[07:41](https://www.youtube.com/watch?v=jpKCIVlS9wM&t=461s)** Find us at Booth G5 and let's chat. And if you'd like to try Cody for yourself, get it for your IDE of choice at cody.dev. Thank you, and I'll see you on the show floor. [outro music]
