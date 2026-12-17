---
title: "How agents broke app-level infrastructure - Evan Boyle"
video_id: "_-oIuRH4oGA"
url: "https://www.youtube.com/watch?v=_-oIuRH4oGA"
upload_date: "2025-06-03"
date_precision: "exact"
duration: "13:32"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2483
---

# How agents broke app-level infrastructure - Evan Boyle

[Watch on YouTube](https://www.youtube.com/watch?v=_-oIuRH4oGA) · uploaded 2025-06-03 · 13:32 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/_-oIuRH4oGA-agents-broke-app-level-infrastructure))

## Transcript

**[00:00](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=0s)** [notification sound] How agents broke infrastructure. Particularly, we're going to focus on the compute layer today. [mouse clicking]

**[00:11](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=11s)** My name's Evan Boyle. I'm the founder and CEO in GenSX. I was an early employee at Pulumi, and I've spent my entire career working on cloud and developer tools. [keyboard clicking]

**[00:20](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=20s)** Typo warning. In the spirit of embracing AI for this talk, all diagrams are AI-generated, but 4o still has some spelling issues, so thank you for your patience. We all know this journey.

**[00:31](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=31s)** We start off as AI engineers with a simple prompt and a couple of tool calls, and typically, this is enough to raise our ten million dollar seed round. But from there, when rubber re-meets the road, we end up building workflows, right?

**[00:43](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=43s)** We take that fully non-deterministic code and make as much of it deterministic as possible. That might mean chaining a couple of very specific tailored prompts together that we've written evals against, uh, and more carefully controlling the context.

**[00:57](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=57s)** This takes the runtime of our workflows from thirty seconds to a couple of minutes, but eventually, we all end up becoming data engineers because the most challenging part of the problem is getting the right context into the prompts.

**[01:12](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=72s)** And that means that we might have to crawl a user's inbox, ingest code from GitHub, or many other artifacts that require lots and lots of LLM processing.

**[01:22](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=82s)** But our assumptions around infra have changed. In Web 2.0, you would build a simple web service where you'd make an API request, maybe talk to a database to fetch some data, and return all that back in a few tens of milliseconds.

**[01:38](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=98s)** In AI applications, our P1 is a couple of seconds at best, and that's only if you're using a fast model or if you hit a prompt cache. In the previous era of infrastructure, if you had a request that took a couple of seconds, your on-call was getting paged.

**[01:54](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=114s)** Um, and so the infrastructure that was designed for the last ten years of the web is not really designed for the applications that we're building today.

**[02:04](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=124s)** LLM applications are really built on shoddy, uh, foundations. It's really hard to build reliable apps today. And if you're like us and you run a tight ship, you might have a Slack channel that looks like this, where you subscribe to, you know, issues and outages from your dependencies.

**[02:19](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=139s)** But luckily, this one only lasts, you know, an hour. By ten PM, it's resolved. [keyboard clicking]

**[02:24](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=144s)** But oh, at one twenty AM, we're back at it, and four AM, it's still going on. But surely, you know, ChatGPT and OpenAI have, have better availability, right? Well, I wouldn't really trust this ninety-nine point nine percent uptime number, and no, it's not.

**[02:40](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=160s)** Lots of yellow and red in this graph. But maybe we could have failed over to, you know, Gemini during this time period. Nope, we have an outage during the exact same time period.

**[02:51](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=171s)** And even if you don't hit an outage, you still have rate limits to contend with. A lot of these traffic patterns are gonna be extremely bursty as you batch process documents from a user or you onboard new customers, and not everybody has tier five rate limits that require spending thousands of dollars just to get to that point

**[03:09](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=189s)** that you can start experimenting with high levels of traffic.

**[03:14](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=194s)** So we start off nice and happy with our prototype. Maybe we built something on top of the Next.js chatbot template. That's easy, right? But as our workflows start running for minutes and hours, us full stack AI engineers accidentally become data engineers. [keyboard clicking]

**[03:30](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=210s)** So how do people solve this today? You know, there-- this used to be something that was rather niche, ro-long-running workflows, data engineering. So there is an existing set of tools.

**[03:40](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=220s)** People build these Rube Goldberg machines on top of queues like SQS. They might use batch processing data engineering tools like Airflow or durable execution engines like Temporal. But me personally, I'm a TypeScript developer.

**[03:52](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=232s)** I'm a full stack engineer, and frankly, I don't wanna use anything that was designed by a Java engineer. No offense. [keyboard clicking]

**[04:00](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=240s)** I'd much rather use serverless. What about existing serverless providers? They aren't really well suited for these kinds of long-running workflows. Uh, most of them time out after five minutes, and some of them even limit outgoing HTTP requests.

**[04:14](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=254s)** And for all of them, they don't really have native streaming support. Streaming is something that you have to bolt on at the application layer and not something that's a native part of the infrastructure that you're building on top of.

**[04:27](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=267s)** Something that's really important when you're building an application that might run for multiple minutes, users might refresh the page, so you want resumability.

**[04:35](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=275s)** And so let's look at some of these common product experiences. We're gonna look at both onboarding, where we might ingest a bunch of data from the user with an LLM up front, and then also a product experience where we're gonna run an agent that's gonna take multiple minutes, and we have to keep the user engaged during that

**[04:51](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=291s)** time period. So during this onboarding experience, the user puts in their URL, right? And we use a single LLM call to grab some information from that web page and then detect all the pages that we're gonna scrape, right?

**[05:04](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=304s)** And now we've kicked off that scraping job in the background, and it's gonna take multiple minutes. Uh, and we're gonna be making hundreds of LLM calls to extract content from those web pages and enrich them.

**[05:14](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=314s)** And we want the user to be able to start using the product right away. So this ingestion can take, you know, a varying amount of time, but we want users to use the app immediately.

**[05:25](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=325s)** If we wait ten minutes, that means we're gonna have increased fall off in the funnel, so we have to run this in the background, right? And we wanna show users the status of this ingestion as they're using the product.

**[05:35](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=335s)** We want them to know, "Hey, as time goes on, we're gonna enrich more data, and your experience is gonna get better." [keyboard clicking]

**[05:42](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=342s)** Next, this is an example of building a content generation app, right? We're gonna write a blog post, uh, about building high-performance web apps with Vercel and Next.js. And this agent, we tell the user up front, "Sit back and relax.

**[05:56](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=356s)** This is gonna take a couple of minutes." And on the right, we're showing them all of the different steps, right? We're running research. We're writing an outline. And we're writing each section step by step.

**[06:07](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=367s)** Since this takes multiple minutes, it's really important that if the user leaves the page or navigates away, that they don't lose this context, right?

**[06:16](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=376s)** And so that workflow that we built when working on a previous product took three to four minutes, and we really felt a lot of friction experimenting with longer workflows.

**[06:26](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=386s)** Like, we were deterred from making our workflows longer than five-plus minutes because that meant that we would have to make deep infra changes due to limitations from our serverless provider.

**[06:37](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=397s)** Eventually, we did rip it out, and it was a bunch of work, but it took us much longer than we should have to run those experiments, uh, because of the amount of work that was required to m-migrate off of, you know, our easy-to-use serverless offering.

**[06:52](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=412s)** Also, we need to stream both the final content as well as the intermediate status, and if the user refreshes the page and comes back, we want them to see that same thing, just like you get with deep research, right?

**[07:04](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=424s)** And if there's an intermediate error, users are gonna be way more frustrated if it takes them five minutes to get back to that same point, uh, versus if it's just, you know, a simple webpage that you have to refresh or a form that you have to resubmit.

**[07:18](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=438s)** So we built a lot to make this easy in our core product, uh, when we were working on, you know, agentic workflows, uh, and we ended up turning a lot of this into an open source library.

**[07:30](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=450s)** So we built a simple component model that's infra-infrastructure aware, right? Uh, the, the framework itself is very aware of the infrastructure it's running on, and the infrastructure is aware of the framework.

**[07:42](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=462s)** And that's so that we can provide things like resumable streams for intermediate status, uh, and final output, and we call this a bit of an anti-framework. It's unopinionated and focused on building blocks.

**[07:54](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=474s)** Uh, it's-- it takes inspiration from React's component model and applies it to the back end 'cause we know that abstraction is bad when building agents. You don't want to abstract.

**[08:03](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=483s)** You want to share. You want to compose. You want to reuse code. So we have components that are reusable, idempotent, independently testable steps, and then workflows that are collections of components that run together.

**[08:16](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=496s)** So this is a simple component that uses a wrapped version of the OpenAI SDK. It's wrapped so that we can get a bunch of other tooling for retries and tracing and things like that, but it's sa- the same exact OpenAI surface area that you would expect.

**[08:29](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=509s)** We give you full access to the model, so it's just a prompt, a little bit of context that's injects-ingested, and it returns a response. So a simple function that takes in some prompts and returns some output, and it can be independently run or tested.

**[08:43](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=523s)** We can also combine it together into what we call a workflow. This workflow fetches the front page of Hacker News, analyzes those posts, generates reports, writes a tweet, and then edits the report.

**[08:55](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=535s)** And with this, every single step, we're gonna get a retry boundary, an error boundary off each component, and we're gonna get traces, both at the top level of the workflow, but also all of the components that run within it.

**[09:09](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=549s)** Each workflow can be turned into a set of REST APIs automatically by the framework that support synchronous invocation as well as asynchronous invocation and the relevant API so that we can retrieve the intermediate stream and the final output stream if needed.

**[09:27](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=567s)** When we run this workflow, we see that we get a trace. This trace shows us all of the nested components that run inside the workflow, including all the tokens, all the details on the OpenAI call, user messages, system messages, so it makes it super easy to debug.

**[09:42](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=582s)** And we have built-in retries. Every component has a fluent API hung off of it that allows you to configure a component with things like retries and a cache. So if I have one component that's particularly problematic, I can add an exponential retry policy, uh, with...

**[09:57](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=597s)** and, and configure the number of retries that run.

**[10:01](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=601s)** And so this all gets deployed to a serverless platform that we built that's tailor-made for long-running workflows and building agentic UIs, uh, for processes that run in the background.

**[10:14](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=614s)** So we have an API layer and a compute layer that are completely separate, and this is really important for a lot of reasons. The API, the API layer invokes the compute layer and passes it in a Redis Stream ID.

**[10:27](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=627s)** That's the last time that the API layer is gonna have to talk to the compute layer. The rest of it is going to happen via communication with this Redis Stream.

**[10:34](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=634s)** Status is gonna come from the Redis Stream. The output is gonna come from the Redis Stream. And as the sandbox program executes, it's gonna emit heartbeats so that the background processes within the system can monitor and make sure that a workflow runs to completion and doesn't die or doesn't crash.

**[10:51](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=651s)** And if it does, we can automatically restart it or notify a user.

**[10:57](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=657s)** So key architectural points of this is this separation between the API and the compute layer. It allows us to scale things independently, scale the API layer independent of the compute layer.

**[11:07](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=667s)** It also allows us to plug that compute layer, so we can provide, uh, a compute layer by default on top of ECS, but we can allow users to bring their own compute layer as well since it's completely stateless and just talks to the API layer and the Redis Streams to store output.

**[11:23](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=683s)** All that output goes to the Redis Stream, both for sync and async workflows, which means that we get resumability, right? The API layer only reads from the Redis Stream, not the compute layer directly, so that means that we can build UIs that allow users to refresh the page, navigate away, transparently handle errors, uh, and they still get

**[11:41](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=701s)** the full history of status messages and all of the output, um, something that you wouldn't get from a typical serverless like infra platform.

**[11:52](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=712s)** Like we said, key point here is being able to refresh the page, resume directly from the Redis Stream, and get all of your intermediate status messages. None of the work is lost if the new user navigates away or if the web browser terminates the connection to the API server.

**[12:07](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=727s)** So things and lessons to consider when you're building your own infrastructure for agentic workflows. Always start simple. You're not gonna write a workflow that runs for an hour on day one, so don't build for it.

**[12:19](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=739s)** But do plan for a future that's long-running. In my opinion, this is where agents are going, and I think that we can see this with all of the recent coding agents that have come around, experiences like deep research.

**[12:30](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=750s)** Like, the future is giving your agent instructions and letting it go off and do work for you and communicate with you when you need it. And to make that happen, think about keeping your compute and API plane separate and lean on Redis Streams for resumability.

**[12:45](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=765s)** Make it easy to u- for users to navigate away from the page, not lose progress, and handle errors transparently. All this is also to say you gotta take care when deploying.

**[12:55](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=775s)** If you're gonna let your workflows run for sixty minutes, you have to be very, very careful about how you drain workers and how you, uh, do kind of a blue-green deployment pattern.

**[13:04](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=784s)** And overall, the devil is really in the details. Easy to get started, but very hard to get this right.

**[13:11](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=791s)** Now, it's really, really fun to build all of this infrastructure yourself. But if you don't wanna build it yourself, I'd encourage you to check out GenSX on GitHub, where we've implemented a lot of this for you.

**[13:23](https://www.youtube.com/watch?v=_-oIuRH4oGA&t=803s)** Again, my name's Evan. Thanks for having me at this talk, uh, and happy building.
