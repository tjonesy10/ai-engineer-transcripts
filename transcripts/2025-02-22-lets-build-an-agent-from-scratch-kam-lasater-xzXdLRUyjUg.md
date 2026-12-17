---
title: "Lets Build An Agent from Scratch — Kam Lasater"
video_id: "xzXdLRUyjUg"
url: "https://www.youtube.com/watch?v=xzXdLRUyjUg"
upload_date: "2025-02-22"
date_precision: "exact"
duration: "19:29"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2915
---

# Lets Build An Agent from Scratch — Kam Lasater

[Watch on YouTube](https://www.youtube.com/watch?v=xzXdLRUyjUg) · uploaded 2025-02-22 · 19:29 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/xzXdLRUyjUg-lets-build-agent-from-scratch))

## Transcript

**[00:01](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=1s)** Hi, I'm Kam, and I welcome you to my talk on how to build an agent. So I have three goals for this talk. I want you to experience the simplest version of what an agent could be.

**[00:15](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=15s)** Um, and I want you to feel comfortable in running and breaking the included code. Um, I think the, the running and breaking is a very, very important part to the learning.

**[00:26](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=26s)** Um, and I also want you to take away, uh, an intuition for how agents work or how other frameworks work. If you choose to go with some agent framework, that's great.

**[00:38](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=38s)** Um, I want you to have some understanding of maybe the underlying, the underpinning building blocks that they used to make it work. So with that, let's get to some slides.

**[00:48](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=48s)** Okay, great. This is where you can find me on LinkedIn. This is where you can find the slides for this talk and the code. I really encourage you to go and grab the code, try it, run it, break it, see where this code begins to turn from deterministic outcomes to a feeling that you're starting to, starting to

**[01:09](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=69s)** play with an agent. So what is an agent? Uh, I really like both of these definitions. Uh, agent, LLM, memory, planning, tools, and a while loop. Um, so let's break that down a little bit more.

**[01:19](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=79s)** So mathematically, we could, uh, take memory and say, "Oh, actually, this is a, both a read and a write operation," and also on the while loop, um, it's really a conditional and a looping.

**[01:30](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=90s)** So we can, uh, break those apart, reorder them a little bit, and come up with the plan for what we're gonna do. And so with all of that out of the way, let's jump in and get to the code finally.

**[01:41](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=101s)** Alrighty, so let's jump right in. So s- the first step here is, uh, calling an LLM. This is straight from the OpenAI, uh, Hello World docs, right? Uh, standard chat completion, and we can run it here.

**[01:58](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=118s)** Step zero. Okay. Um, this should be pretty standard for most people so far. Okay, great. Um, then let's jump to the step one, the condition. So, um, here we're gonna have the same completion call, um, checking for the prompt, but then once we get the answer back, we're gonna make another

**[02:23](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=143s)** LLM call that's gonna work as an LLM as judge, right? We are gonna ask, "You're a strict critic. Given the following question, determine if the answer is a full answer to the question."

**[02:35](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=155s)** Question, answer. Okay. Um, and then we give it a forced, um, JSON strict response of, um, whether it's done or not. And you can see the object here is whether it's done, it's gonna be a Boolean.

**[02:50](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=170s)** And the original question is, what is the average wing speed of a swallow? So we can go in, and we can run step one to see how it works with a condition.

**[03:03](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=183s)** So, um, it gives me LLM as judge, gives me a thumbs up. That's great. [clears throat] Here's the answer coming back from the LLM. So, so far, very deterministic, very mechanistic in its, uh, outputs, and then the judgment, and then the response to the, to the user.

**[03:19](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=199s)** So, um, the next step here is tools. Um, and we are incorporating SerpApi. I think I'm pronouncing that correctly. This is a Google Search API, uh, service. Um, and they basically make Google Search API, uh, easy JSON, um, API versus dealing with whatever the, the Google API nonsense is. [clears throat]

**[03:43](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=223s)** So I'm asking about buying a hoodie in New York and, um, near Times Square and the like. Again, gonna have the same conditional. I'm gonna now have this searchGoogle tool, right?

**[03:55](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=235s)** And you can see the Serp, um, getJson call here. Engine is Google, passing in the API key with a query, um, and a location. I'm defaulting to Philadelphia from the location of where to start the query from. [clears throat]

**[04:13](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=253s)** And then I'm gonna print the results. Um, the tool config going into OpenAI looks like this, and so I'm, I'm hand writing out this JSON so that we can inspect it a little bit.

**[04:25](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=265s)** Um, we're defining the name of the function we're gonna call, giving it descriptions, um, strict, whether it, uh, is strictly adheres to the, the schema here, um, and then the parameters into the tool call.

**[04:38](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=278s)** So there's a query and a location, um, and which elements are required, and if there's any additional ones. So this is the JSON that gets generated and passed in, um, when we make our call.

**[04:50](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=290s)** Um, the other thing to note with tool calls

**[04:54](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=294s)** is that we call the LLM, the tool call kicks back and tells our local code what tool to call or which tools to call, and what, uh, parameters are included in there.

**[05:06](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=306s)** So we need to handle that. That's not handled by the OpenAI SDK, um, and we need to look into the tool call. If there are tool calls, in this case, we're only doing a single one.

**[05:16](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=316s)** We'll get to parallel, uh, in a few minutes. Um, and then we go, and we make that tool call, um, off of, uh, an array here on tools, which includes the searchGoogle, um, passing in the args.

**[05:32](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=332s)** And then we, uh, push those, both the tool call and the response from the tool call back to the conversation, and then we can, um, completeWithTools again, meaning in this case, we are recursing through and calling, uh, back to the LLM with those responses passed in as those args, which it'll then make another determination.

**[05:54](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=354s)** So, um, so main loop here. Um, completeWithTools, the prompt searchGoogle tool config, and then, um, it re-responds back, and then it'll see, it'll internally loop on tool calls until it is satisfied and the LLM is satisfied, and then result come back out.

**[06:15](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=375s)** And then here, the critic will come and perform, uh, condition again. So let us go here. Let us run step two on the tool.

**[06:31](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=391s)** Unhandled rejection. Uh-oh. Okay, it looks like we failed there due to, um, validation constraint on the location parameter.

**[06:46](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=406s)** It doesn't take just any string, it takes a specific set of strings. Um, in this case, the LLM-as-judge gave us a thumbs up again. Um, again, this feels very deterministic.

**[06:57](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=417s)** We are, um, asking an LLM to determine that it needs to call a search API, and then we're asking the same LLM to go and evaluate whether that search API returned text that was a reasonable answer to where I could buy a fur-lined hoodie near Times Square.

**[07:16](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=436s)** So, um, of course, still very mechanistic, very, um, deterministic, very, um, straightforward in its, in its outcomes. Um, okay, but then let's take the next step. Let's go to step three.

**[07:30](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=450s)** And in this case, um, a little refactoring is in order. Um, so same prompt around, um, wanting to buy a, a hoodie, fur-lined hoodie. Um, we've pushed the completeWithTools into a other, into a utils folder, so into another file, um, just to get it out of that main.

**[07:52](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=472s)** This still has that same looping, but in this case, we've written this so that it can do the parallel tool calling. Um, these tool calls could come back with multiple, right?

**[08:03](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=483s)** This could be an array of tool calls that the LLM is asking the, the, us to perform, the client to perform. And so we're, uh, Promise.all-ing over the tool calls, and we are, um, passing in the function arguments for each of the tool calls, um, into the tool functions, um, here.

**[08:27](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=507s)** And then we are then pushing the response from this local function that we have called back into, uh, the conversation. And this will have a tool call ID so that the LLM is able to trace, um, I asked for this tool to be called, and here's the ID, and then here's the response of that tool call.

**[08:47](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=527s)** So sometimes it asks for the same tool to be called multiple times with different input parameters, right? So that's how that works. Um, the tools, um, are configured. So for example, in the searchGoogle example,

**[09:02](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=542s)** we're passing in this query, um, as an object, and it's performing the query, and it's returning a string result. Um, in my mental model, uh, the tools are, are best handled by thinking of them as text transformations.

**[09:19](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=559s)** You might have a couple of different parameters going in, but usually string to string is sort of the core of what, uh, these tools are performing. Um, so that was the AI and the, the completions, uh, the, sorry, the completeWithTools on the refactor.

**[09:38](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=578s)** Um, and so that is here. And then we are outputting the result, um, and then we are running the same LLM as judge. So we can run that again.

**[09:51](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=591s)** That'll give us the step three. Um, that'll give us some additional looping and parallel tool calling.

**[10:08](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=608s)** All righty. LLM as judge, thumbs up again. Okay, great. Here are a couple of those sites. Again, though, still feels very deterministic. We just reshuffled things around. Shouldn't have been too big of a difference.

**[10:19](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=619s)** This is where we are gonna really feel an inflection here. So, um, the biggest change on step four for planning is creating a to-do list, and this now solves both the read, the write, and the planning aspect.

**[10:36](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=636s)** Um, the while looping aspect that we talked about is covered by the LLM itself, right? In making a tool call and then having us reply back with the result of that tool call, the LLM is able to keep iterating and keep, um, operating on the code that we are, or the prompt that we gave it, and keep

**[11:01](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=661s)** working through towards a solution. Um, there are cases when that LLM can just iterate forever, calling tools and never converging, as particularly if we keep pruning the context window and we never hit some error or boundary condition.

**[11:18](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=678s)** Um, some guardrails I've seen get put on are the number of, uh, iterative loops that they're able to go through before, um, [chuckles] client code kinda cuts them off and says like, "Okay, LLM, uh, you're drunk.

**[11:31](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=691s)** Go home." Um, so in this case though, we don't have that set up, um, but we have added this to-do list, which has what you would expect from a standard hello world to-do list, right?

**[11:45](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=705s)** You can add things to your to-do list, and in this case, we have the, also the tool config for the to-do list of adding new to-dos. That's an array of to-dos, right?

**[11:54](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=714s)** There'll be an array of to-dos, and we'll have array of done. Um, so you can add new to-dos, and they get pushed onto the to-do list. And then we're just printing it out, and then we're returning the to-dos that were added to the to-do list.

**[12:08](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=728s)** Um. Then we can also mark to-dos as done. Um, and so if a to-do is included in this to-do list,

**[12:18](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=738s)** um, mark it as done and pull it out of the, um, to-dos that are there, um, so that we don't have to do it again. Um, as well as the config for that.

**[12:31](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=751s)** Um, and then the check done. We can see if, uh, we have completed all of the to-dos. Um, if the length is zero, then it'll say, "No tasks have been marked done."

**[12:45](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=765s)** Um, and then the config for that as well, and then check to-dos. So it's able to get all the to-dos that are on the to-do list. So again, sort of standard to-do list.

**[12:56](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=776s)** Um, and now with all of those tools, the, the LLM-as-judge, the searchGoogle, and I guess I should cover this, this browseWeb. Very similar to the searchGoogle, right?

**[13:09](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=789s)** It takes in a URL. Um, it's using Cheerio and Turndown, and we are, uh, requesting that URL here. Um, and if the response comes back, uh, 200, then it's just taking the text

**[13:24](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=804s)** using Turndown to turn it into markdown and returning that markdown, um, out of the tool. So very simple operation given that URL, right? So given that, the planning will then take the to-do list that is generated based on the prompt, right?

**[13:42](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=822s)** So this is where the programming of the agent begins to take over, right? You're a helpful assistant working for a busy executive. Your tone is friendly but direct. They prefer short, clear, and direct writing.

**[13:53](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=833s)** You try to accomplish the specific task you're given. You can use any of the tools available to you. Before you do any of your work, you always make a plan to use your to-do list, right?

**[14:02](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=842s)** So that's driving the planning towards the to-do list. Uh, you can mark to-dos off of your to-do list after they've been complete. You summarize the actions you took by checking the to-do list, then create a report.

**[14:13](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=853s)** You always ask your assistant to check goal done. That drives towards LLM-as-judge. If you say you are done, you send the report to the user. If your assistant has feedback, you add it to your to-do list.

**[14:24](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=864s)** And then I've added today's date because sometimes the LLM doesn't quite know when in time it is, [chuckles] which is quite amusing. And in this case, since we've pushed LLM-as-judge as a tool, right, the condition can be a tool itself.

**[14:38](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=878s)** The loop is handled by the LLM itself. Then this main function is just a single call to this complete with the tools, and then we're gonna respond with our answer.

**[14:48](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=888s)** So, um, oh, and the, the default here is I want to learn about building agents without a framework. So let us try that. We can npm run step four and see how it goes.

**[15:03](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=903s)** I want to learn about building agents without a framework. Okay, it's calling the add to-dos. So here it came up with a plan. These are the new to-dos, right?

**[15:12](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=912s)** Um, search for information about building agents without a framework. Summarize key points from the search results, and then he asks the assistant to check if the expl-explanation is sufficient.

**[15:21](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=921s)** Um, it's calling check to-dos, calling searchGoogle about this. It's browsing this blog post. It's browsing this Pond data, browsing the web, browsing the web. Here's a bunch of markdown from that website.

**[15:39](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=939s)** Um, it's marking done, summarizing key points from the search result. It's checking to-dos. It's checking goal done.

**[15:50](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=950s)** It's giving it, uh, LLM-as-judge gives it a thumbs up. Okay, great. Thumbs up. We're, we are done. Oh, so here is a summary of building an agent without using a framework.

**[15:59](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=959s)** To build an agent without a framework, follow these steps. Understand co-core components. Recognize that an AI agent is a language model capable of tool use and maintaining conversational context.

**[16:08](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=968s)** Define tools. Tools are functions for environmental interaction, um, like database queries, web search. Okay. That's tools. That's memory. Um, a loop, uh, input processing, tool decision, execution, response formulation, prompt engineering, direct API calls.

**[16:27](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=987s)** Uh, this is a good one instead of trying to pass through the LLM, but just directly store state and call it for yourself. Um, so I feel like this is pretty decent.

**[16:35](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=995s)** Um, you know, where I've started to see some, um, real interest in this LLM, uh, or this agent that I built is, uh, doing some things like, uh, I am planning a date with my wife this Saturday,

**[16:57](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=1017s)** um, near [REDACTED:location]. Please help, help me find

**[17:11](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=1031s)** some activities and dinner between 6 PM and 11 PM.

**[17:23](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=1043s)** Um, let's see how it does. Um, so searching for local activities. Here's the plan again. Finding a good dinner option.

**[17:35](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=1055s)** Um, searching Google. Best restaurants. Browsing the web.

**[17:44](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=1064s)** Lots of markdown. Marking things as done. Checking the goal.

**[17:54](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=1074s)** Okay. Here are some of the activities. Here are the, some of the dinner options, and hopes that I have a lovely evening. So it's not that this, uh, this agent is perfect by any means, but hopefully, you can see how adding each of these components from the LLM call, the conditional, the tool use,

**[18:19](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=1099s)** um, adding some planning, some read/write in that to-do list, and how we can really leverage some of those things coming together and start to produce something that's, that's quite interesting.

**[18:30](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=1110s)** You could see how next steps could be adding a vector database or injecting these, um, browsed, um, web pages into, um, you know, a, a Chroma DB in memory or into something, into a more RAG-like system.

**[18:46](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=1126s)** So hopefully, this was really helpful, and, uh, hopefully, this gives you some interest or excitement in how to dive in and, uh,

**[18:56](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=1136s)** do this yourself. Okay, great. Thanks for coming to my talk. Uh, again, I'm Kam Lasater. You can find me on LinkedIn here. The slides are up on my personal site, and the code is up on GitHub.

**[19:09](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=1149s)** I encourage you to take it for a spin. Uh, let me know what you think. Let me know if, uh, there's some improvements you could make or if, uh, something like this is exciting.

**[19:18](https://www.youtube.com/watch?v=xzXdLRUyjUg&t=1158s)** We're always, uh, building and looking for people who are interested to build, uh, agents for, for our customers. So again, see you online. Cheers.
