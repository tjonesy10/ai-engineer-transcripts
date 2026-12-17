---
title: "What if the harness mattered more than the model? - Aditya Bhargava, Etsy"
video_id: "2e9ANoOEn28"
url: "https://www.youtube.com/watch?v=2e9ANoOEn28"
upload_date: "2026-07-07"
date_precision: "exact"
duration: "32:04"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4368
---

# What if the harness mattered more than the model? - Aditya Bhargava, Etsy

[Watch on YouTube](https://www.youtube.com/watch?v=2e9ANoOEn28) · uploaded 2026-07-07 · 32:04 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/2e9ANoOEn28-what-if-harness-mattered-more-than-model))

## Transcript

**[00:01](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1s)** Hi everyone. My name is Aadit, pronounced Aadit like a tax audit, um, and I'm here to talk to you about what if the harness mattered more than the model?

**[00:11](https://www.youtube.com/watch?v=2e9ANoOEn28&t=11s)** A little bit about me first. I'm a staff engineer at Etsy. I'm also Etsy's IC initiative lead for agentic commerce. I wrote Grokking Algorithms, which is an illustrated book on algorithms, uh, and I also do illustrated posts on ducktyped.org.

**[00:27](https://www.youtube.com/watch?v=2e9ANoOEn28&t=27s)** Um, and I wanna talk to you about

**[00:32](https://www.youtube.com/watch?v=2e9ANoOEn28&t=32s)** what if the harness mattered more than the model, by which I mean what if we should be paying more attention to building expertise and harnesses? Um, and my controversial take here is I hear a lot of people say, "Oh, the models are so good that you can just keep the harness simple.

**[00:54](https://www.youtube.com/watch?v=2e9ANoOEn28&t=54s)** Just give the model a few tools and it'll do the rest." And I've been hearing this so often that it has now, uh, started becoming the wisdom of the tech industry.

**[01:06](https://www.youtube.com/watch?v=2e9ANoOEn28&t=66s)** Uh, to which my answer is yes, but that's moving in the wrong direction because that is making us reliant on fancy proprietary models that can't be run locally. So what if we instead talked about the other direction?

**[01:23](https://www.youtube.com/watch?v=2e9ANoOEn28&t=83s)** What if we focused on open-source models that can be run locally? What if we focused on building a harness that is so good that we can get the performance of a cutting-edge model through a local open-source model?

**[01:37](https://www.youtube.com/watch?v=2e9ANoOEn28&t=97s)** So what if the harness mattered more than the model? What if our focus should be on the harness?

**[01:45](https://www.youtube.com/watch?v=2e9ANoOEn28&t=105s)** Um, how much does the harness matter, right? This is something I have been researching a lot in my spare time. Um, there's a really interesting paper that talks about HarnessBench, which is a benchmark for harnesses, which is something we haven't seen a lot of yet.

**[02:02](https://www.youtube.com/watch?v=2e9ANoOEn28&t=122s)** Um, it's got 106 tasks. Um, it's testing these different models and different harnesses. Uh, but the point is that it's running the same setup, it's doing the same evaluation, same model, but testing different harnesses.

**[02:22](https://www.youtube.com/watch?v=2e9ANoOEn28&t=142s)** Um, and the results are pretty interesting. So scores range from fifty-two point four percent to seventy-six point two percent, so more than a twenty-point difference, and only the harness changed.

**[02:36](https://www.youtube.com/watch?v=2e9ANoOEn28&t=156s)** Um, and the really interesting thing is that for weaker models, the harness matters more.

**[02:44](https://www.youtube.com/watch?v=2e9ANoOEn28&t=164s)** Um, if the harness matters more than the model, that's great news, uh, because if the model matters more, then we're dependent on a handful of companies who are able to build and train these models.

**[02:58](https://www.youtube.com/watch?v=2e9ANoOEn28&t=178s)** But if the, if a good harness can compensate and can make a weaker model perform better, then we can build our own harnesses, and that's something that any of us can do, and we don't have to depend on paid models.

**[03:13](https://www.youtube.com/watch?v=2e9ANoOEn28&t=193s)** Um, so I have been spending a lot of time and doing a lot of research specifically into what would it take to build a really good harness. Um, and

**[03:29](https://www.youtube.com/watch?v=2e9ANoOEn28&t=209s)** I realized early on that none of the existing tools or frameworks, uh, were able to do what I wanted, and I realized that what was actually needed was a language-level solution.

**[03:43](https://www.youtube.com/watch?v=2e9ANoOEn28&t=223s)** So this is my other controversial take in this talk is I think building a good harness actually requires language-level support. Um, and this is kind of where my research has gone in the last six months, and I've spent a good part of that six months building a new language called Agency, which is a language for

**[04:07](https://www.youtube.com/watch?v=2e9ANoOEn28&t=247s)** building agents. Um, and just to talk about the terminology there real quick, because the terms agent and harness aren't super crisp in the industry yet. They're not super well defined.

**[04:24](https://www.youtube.com/watch?v=2e9ANoOEn28&t=264s)** Um, but in this talk I'll kind of use them interchangeably. But when I talk about the agent, I really mean the harness and the model. So if you take Claude Code, for example, Claude Code is an agent.

**[04:38](https://www.youtube.com/watch?v=2e9ANoOEn28&t=278s)** It uses Opus, which is the model, and then everything else is the harness. Um, but you know, when we talk about Agency, it's really for building agents, but the thing it's providing is the harness.

**[04:55](https://www.youtube.com/watch?v=2e9ANoOEn28&t=295s)** Um, Agency is really good. Uh, you know, it's still new. Building a language is a lot of work, and it's only six months in. Uh, but I love this quote by Alan Kay, "Simple things should be simple.

**[05:10](https://www.youtube.com/watch?v=2e9ANoOEn28&t=310s)** Complex things should be possible." And that's something I love about Agency is that I think, you know, when people build agents, there are a lot of primitives, a lot of things that every agent

**[05:26](https://www.youtube.com/watch?v=2e9ANoOEn28&t=326s)** will need to be able to do, and those things should be simple to do. Um, and there's a lot of complex things that we want to be able to do with agents, and it should be possible to do those things in the framework of your choice, and with Agency it is possible.

**[05:46](https://www.youtube.com/watch?v=2e9ANoOEn28&t=346s)** Um, so now we have a clear goal, which is try to build the best possible harness, and we have a great tool to do it, which is Agency. Uh, so the rest of this talk I'm going to talk about building a coding agent in Agency.

**[06:02](https://www.youtube.com/watch?v=2e9ANoOEn28&t=362s)** And we'll see the same agent evolve over seven different examples. We'll see the same model, the same task, but the harness will improve each time, and we'll see the harness improve the agent's performance each time.

**[06:19](https://www.youtube.com/watch?v=2e9ANoOEn28&t=379s)** Um, so you know, like I said, I've been doing a ton of research on this. My goals with this talk are to give you, like, the basics of building a harness.

**[06:29](https://www.youtube.com/watch?v=2e9ANoOEn28&t=389s)** When we talk about building a good harness, what does that mean? You know, if you're starting from zero, what are the basics? Um, I'll cover a good bit about agent safety because, you know, when we talk about building agents, what we really want them to be able to do is take action on our behalf.

**[06:50](https://www.youtube.com/watch?v=2e9ANoOEn28&t=410s)** Um, but the big problem with that is how do you get-- how do you give agent capabilities, so they can take actions,

**[07:01](https://www.youtube.com/watch?v=2e9ANoOEn28&t=421s)** but not so much capability that they do something unsafe? So when we talk about agent quality and capability, agent safety goes hand in hand with that.

**[07:14](https://www.youtube.com/watch?v=2e9ANoOEn28&t=434s)** Um, at the end, I'll do an introduction to some of the more advanced concepts like subagents and self-optimization. I think that's where, you know, more interesting things come in, and we really start to talk about, like, what are all the possibilities, you know, because when you talk about building a good harness, there are so many things to

**[07:34](https://www.youtube.com/watch?v=2e9ANoOEn28&t=454s)** explore. And so I hope you stick with me till the end there, because that's where we get into some really interesting stuff.

**[07:45](https://www.youtube.com/watch?v=2e9ANoOEn28&t=465s)** Um, so this is the code we're going to ask our coding agent to edit. This is a code to calculate the median of an ordered

**[07:57](https://www.youtube.com/watch?v=2e9ANoOEn28&t=477s)** list of numbers. Um, and if it's an odd length list, you just take the middle element. If it's an even length list, you need to take the middle two elements and take the mean of those two elements.

**[08:13](https://www.youtube.com/watch?v=2e9ANoOEn28&t=493s)** But right now, this function doesn't do that. So there's a bug in this function. There's a test that shows the failure, um, and we're going to ask our agent to fix this code.

**[08:30](https://www.youtube.com/watch?v=2e9ANoOEn28&t=510s)** So let's go ahead and start. Let's just dive in. Um, this is the first example. This is Agency code now, and you'll notice that Agency looks a lot like TypeScript.

**[08:42](https://www.youtube.com/watch?v=2e9ANoOEn28&t=522s)** It's heavily inspired with T-- by TypeScript with some Python syntax thrown in. Um, so the entry point is this node main. I have a simple prompt, the Python function median in demo/median.py has a bug.

**[08:58](https://www.youtube.com/watch?v=2e9ANoOEn28&t=538s)** Please fix the bug. And I just pass that prompt into the LLM function, and I get the result, and I print the result. Um, and of course, this isn't going to work because it can't read or write to this file.

**[09:13](https://www.youtube.com/watch?v=2e9ANoOEn28&t=553s)** So let's run this example real quick. Great. So of course, as expected, it says, you know, "In order to help you fix the bug, I'll need to see the existing code."

**[09:32](https://www.youtube.com/watch?v=2e9ANoOEn28&t=572s)** Um, so this is just a model, very little harness, and of course, it can't do anything. So the most obvious improvement to any harness is give it some tools.

**[09:45](https://www.youtube.com/watch?v=2e9ANoOEn28&t=585s)** So real quick, let's talk about how tools work in Agency, because it's very simple. Um, I'll define a function. In this case, just for an example, I'm going to define a greet function that greets a user, and then I'll make an LLM call that says, "Use your greet tool to greet Aadit," and then I pass in that

**[10:08](https://www.youtube.com/watch?v=2e9ANoOEn28&t=608s)** tool. Um, and every function can automatically be used as a tool in Agency, so there is nothing else to do. Uh, Agency creates a JSON Schema out of this function and sends it to the LLM call.

**[10:24](https://www.youtube.com/watch?v=2e9ANoOEn28&t=624s)** The docstring here will get used as a tool description. So let's go ahead and run the second example.

**[10:32](https://www.youtube.com/watch?v=2e9ANoOEn28&t=632s)** So npx agency... Oops. Actually, npx agency example, and it's actually zero one B, because we're gonna talk about tools first.

**[10:47](https://www.youtube.com/watch?v=2e9ANoOEn28&t=647s)** So howdy, Aadit. And how can we know that it ran that tool and didn't just generate an example, right? So I'll just also show real quick,

**[11:00](https://www.youtube.com/watch?v=2e9ANoOEn28&t=660s)** um, Agency writes out logs, and it has this great log viewer built in. So I'll just expand this last run, and you can see here it's making this tool call to the greet function with these parameters.

**[11:16](https://www.youtube.com/watch?v=2e9ANoOEn28&t=676s)** The tool responds by returning howdy, Aadit, and the assistant just passes that straight back to us. Um,

**[11:26](https://www.youtube.com/watch?v=2e9ANoOEn28&t=686s)** so that's tools. Now let's look at using the tools in Agency. So again, this is, you know, the next step of our agent, which is give it tools. Um, here is an example where we're giving the agent read and write tools.

**[11:48](https://www.youtube.com/watch?v=2e9ANoOEn28&t=708s)** Again, read and write are just functions that are built into Agency, and because every function can be used as a tool, I can just pass this straight to the LLM.

**[11:58](https://www.youtube.com/watch?v=2e9ANoOEn28&t=718s)** Uh, except giving the agent the ability to read and write arbitrary files on our file system is really unsafe. So by default, Agency won't allow you to do this.

**[12:12](https://www.youtube.com/watch?v=2e9ANoOEn28&t=732s)** Agency has a human-in-the-loop feature that will require some sort of approval. We're not providing it anywhere, so this code will crash and print an error. So let me show you what that looks like.

**[12:33](https://www.youtube.com/watch?v=2e9ANoOEn28&t=753s)** Great. So interrupt standard read was not handled. Here's the interrupt message. "Are you sure you want to read this file?" You can see the file name it's trying to read, and it's basically telling us that we didn't approve this interrupt, and it's giving us a pointer to the guide where it tells us how to use handlers.

**[12:54](https://www.youtube.com/watch?v=2e9ANoOEn28&t=774s)** Um, so we started with just the model. We tried tools. Now the next step is to make the tools safe. So we're going to do exactly what that message asks us to do and use a handler.

**[13:12](https://www.youtube.com/watch?v=2e9ANoOEn28&t=792s)** So now here's the same code, you know, passing through that read and write, uh, those read and write functions as tools, um, but now it's wrapped in a handle block.

**[13:25](https://www.youtube.com/watch?v=2e9ANoOEn28&t=805s)** Uh, and it has a handler function down here. So now when those tools call or raise an interrupt,

**[13:34](https://www.youtube.com/watch?v=2e9ANoOEn28&t=814s)** this code is going to execute. So it'll print the information about that interrupt. Um, it'll ask the user for input using the built-in input function, and if the user approves, the tool call is approved.

**[13:52](https://www.youtube.com/watch?v=2e9ANoOEn28&t=832s)** And I know I'm saying interrupt, and I'm not really defining what that means, um, and I can get to that a little bit later, but it's essentially a way to pause execution at some point, um, and ask for human input.

**[14:08](https://www.youtube.com/watch?v=2e9ANoOEn28&t=848s)** And so interrupts are a great feature in Agency, and all the functions in the Agency standard library that mutate code or mutate something or have some sort of destructive action or read sensitive data, data all throw an interrupt first.

**[14:29](https://www.youtube.com/watch?v=2e9ANoOEn28&t=869s)** So here is the safe version of our agent, where the tools

**[14:38](https://www.youtube.com/watch?v=2e9ANoOEn28&t=878s)** will raise an interrupt by default, and now this code is going to ask the user, "Do you approve?" So let's run this example.

**[14:53](https://www.youtube.com/watch?v=2e9ANoOEn28&t=893s)** Great. "Are you sure you want to read this file?" I'll just say yes.

**[14:58](https://www.youtube.com/watch?v=2e9ANoOEn28&t=898s)** You can see it's reading. Now it's trying to write to that file. So, you know, that's an example of us

**[15:08](https://www.youtube.com/watch?v=2e9ANoOEn28&t=908s)** making the agent safer by asking for user input. And this is better, and it is safe, but it's also very slow. So the next thing we want to do is make the agent autonomous

**[15:22](https://www.youtube.com/watch?v=2e9ANoOEn28&t=922s)** while still keeping it safe, and that's the tricky part, right? How do you give it just enough capability so that you don't have to manually approve every single action without giving it, without giving it so much capability that it's, like, able to do something destructive with your file system?

**[15:44](https://www.youtube.com/watch?v=2e9ANoOEn28&t=944s)** Um, so Agency has a really cool feature to handle this. It, that's called partial function application. Um, it's a concept borrowed from functional programming. It's a really fancy term for a pretty simple concept.

**[16:02](https://www.youtube.com/watch?v=2e9ANoOEn28&t=962s)** So here's a signature of the read tool, right? It takes a file name and a directory, um, and when you read a file, it's going to look inside that directory for that file name.

**[16:15](https://www.youtube.com/watch?v=2e9ANoOEn28&t=975s)** And with partial function application, what we do is we take that read function and call .partial on it

**[16:22](https://www.youtube.com/watch?v=2e9ANoOEn28&t=982s)** and give it a directory. And what we're doing here is we're locking the directory argument to demo. Um, the LLM isn't going to be able to change that argument.

**[16:34](https://www.youtube.com/watch?v=2e9ANoOEn28&t=994s)** It's not even going to know that that argument exists. When we pass in the read tool now, it's just going to see one parameter, which is file name. It's going to pass in the file name, and it will read that file from this directory.

**[16:49](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1009s)** So we've locked the directory parameter. Now the agent can only read files from and write files to this directory. Uh, partial function application is a really great way to constrain the capabilities of your agent.

**[17:07](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1027s)** Now, no human input is needed, but it's still safe. So let's see that in action. So again, we run npx agency examples. PFA is partial function application. So here

**[17:23](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1043s)** it's thinking, and you can see it read the file, didn't need to ask us for permission, and now it said, you know, to fix this issue, it's kind of giving us a new code, but it's not updating the code.

**[17:38](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1058s)** It asks, "Would you like me to update the file with this corrected function?" But it didn't do that itself. So, you know, this version of this agent is the best one we've seen so far because it does give us the correct solution without any human input needed, but it hasn't actually fixed the code.

**[18:01](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1081s)** So the next step is to get it to actually fix the code. Um, and that's where the feedback loop comes in. Um, so there's a very popular agent pattern called ReAct, and ReAct stands for reason and act.

**[18:18](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1098s)** And essentially, you're asking the agent to work in this loop where you reason, act, observe the consequences of your action, and then decide what to do next. So in this case, reason, read the two files, act, run the tests,

**[18:40](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1120s)** observe if the tests fail, read the error, and then reason again. So look at that test failure and think about what you want to do next, and just do this in a loop until the tests pass.

**[19:00](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1140s)** So this is a really key pattern to making the agent better. And so now let's see the same agent. The only thing we're changing is the prompt and giving it the ability to run these tests, and now the agent should work better.

**[19:24](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1164s)** In this case, I'm gonna also print all the tool calls just so you can see what's happening. Um...

**[19:47](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1187s)** Well, shoot. Maybe... [laughs] All right. Hang on. There's always where... Uh-huh.

**[20:02](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1202s)** There we go. Okay. Now let's see it in action. Um, so now you can see it's calling the tools. It's reading those two files, like we said. It's running the tests.

**[20:16](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1216s)** The tests fail. It's writing to the file. It's running the tests again and confirming success. So this is a really important

**[20:27](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1227s)** stage in the harness development because now we finally have an agent that successfully

**[20:37](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1237s)** figures out the task, checks that the code is failing,

**[20:43](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1243s)** modifies the code, and checks that the code now passes. Um, so let's talk about how we have improved the harness so far. So we started with just the model, couldn't do anything.

**[20:57](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1257s)** Then we added tools, but the agent wasn't safe. Then we added handlers, which added safety but needed human input. Then we added partial function application, which was safety without requiring human input.

**[21:14](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1274s)** And finally, the last one that we just looked at was the feedback loop, which added reasoning. So the agent made the change and confirmed that the change worked.

**[21:29](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1289s)** So I have two more examples. This one, we're going to go in a slightly different direction, and this is where we're getting into some of the more advanced concepts.

**[21:38](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1298s)** So this one is subagents. Um, everything so far we've done has made the same task better. But with subagents, we're asking, how do you make the agent do more things?

**[21:49](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1309s)** Um, and let me show you what this code looks like real quick.

**[22:02](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1322s)** Okay, so this program, I'll start by just showing you the prompt we're giving because it's slightly different. So fix the failing test in test_median.py, then research Jenso-Jensen's inequality for medians with the Wikipedia agent and explain it to me in limerick form.

**[22:22](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1342s)** So here is a case where we're actually asking the agent to do a little more, right? And this one is interesting because this is our main agent, but for tools, we're not giving it r-the read and write functions.

**[22:38](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1358s)** Instead, we're giving it two subagents as tools. And I really like this pattern in Agency because I've seen a lot of frameworks make subagents their own concept and make them kind of hard to grasp.

**[22:55](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1375s)** Um, in Agency, a subagent is just another function, and you just call it, use it like a tool, just like you would anywhere else. And that consistency has a lot of benefits, makes it really easy to write and reason about.

**[23:09](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1389s)** So here's the coding agent subagent. Um, same one as before, you know, there's a system message.

**[23:19](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1399s)** This subagent has its own LLM call, gets its own set of tools. Similarly, you have the Wikipedia agent. That has its own tool, which is the search tool, uh, which is a tool built into this Agency standard library that lets you search Wikipedia.

**[23:36](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1416s)** Uh, so Agency has a big standard library that lets you do all kinds of things, including this Wikipedia search tool. I'm also using the callback feature to print the tool call information.

**[23:49](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1429s)** And now let's see this example in action, and this is an example where we're actually asking the agent to do a little bit more, and we're giving it two subagents to accomplish its task.

**[24:04](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1444s)** So here you can see it's calling those two subagents. Uh, it's calling them in parallel, so the Wikipedia agent is doing the search, the coding agent is modifying the file, and That fixed the error, and now here is a limerick.

**[24:21](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1461s)** So subagents are cool because they let you add new capabilities without bloating context. Um, and this is a good pattern because it allows your agent, when it has a lot of different tools at its disposal, it allows your agent to do the right

**[24:46](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1486s)** thing more consistently. Often when agents get confused and fail, it's because they have too much context bloat, but also because they have too many unrelated concepts in their context, and they have too many tools that are unrelated, and so they have a hard time picking the right tool to use.

**[25:06](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1506s)** In this case, we make that problem a lot cleaner. For the top-level agent, we just say, "Pick the subagent you want to call," and then the subagents have those tools that are kind of grouped in a way that makes sense.

**[25:21](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1521s)** Um, so now let's look at the last example, which is self-optimization.

**[25:28](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1528s)** Uh, Agency has a GEPA optimizer built in. It actually has a few optimizers built in, but the GEPA one, uh, is a really interesting one. And the way the optimization feature works is you mark any variables that you want the optimizer to optimize.

**[25:49](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1549s)** You can just use this optimize modifier, and then you run the optimizer and give it a goal. So, you know, in this case, you can see that the two initial prompts I have are very basic.

**[26:03](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1563s)** I'm giving it hardly any information. And then the goal I give it is fix the bug in median.py using TDD. And the reason this is such a great step for our harness is we're no longer doing trial and error.

**[26:22](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1582s)** We're no longer just trying stuff to see what works. Instead, now we have a way to systematically measure and improve performance. So I'm just gonna go ahead and run this code, um, and I'm actually gonna also reset.

**[26:42](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1602s)** Here, I'm gonna modify this code. Cool. So now... [clears throat]

**[26:59](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1619s)** And I won't show the full run here because the optimizer takes a while, but you can see first it's, like,

**[27:09](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1629s)** checking what prompts it has that it needs to optimize. It's going to run the agent to establish a baseline. So the baseline objective is zero point two, and it's going to try to improve upon that.

**[27:25](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1645s)** So in this case, I did run the optimizer earlier just so I could show you what a full run looked like. Um, and so here is one where you can see

**[27:37](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1657s)** it achieved the objective in the first iterations. It was actually quite quick in this case, um, and you can see that it's rewritten this prompt. Um,

**[27:51](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1671s)** so the reason this self-optimization is so great is because we're not guessing and checking. We're systematically measuring and improving, which is a big leap forward.

**[28:04](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1684s)** So this is the ladder we just went through for improving the harness. Um, you know, first step was nothing, just the model, can't even read the file. Then we added tools, but in a way that was unsafe and not allowed in Agency.

**[28:19](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1699s)** Next, we added handlers, which added safety but made things slower because they required human input. Then we added partial function application, which was safe and fast. Then we added reasoning, which gave us higher confidence in the output of the agent.

**[28:39](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1719s)** Uh, and then we switched tracks to subagents, added more capabilities, and finally, we did self-optimization, so we got measured improvement and not guess and check. So, you know, I hope this gives you an idea of how you can build harnesses and then slowly improve those harnesses.

**[29:03](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1743s)** And I hope, you know, you try doing that and come along on this, you know, experimentation with me to see if we can build a better harness, um, because what if the harness matters more than the model?

**[29:17](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1757s)** You know, what if we can build a harness that's good enough that we can now start using local models and still get the performance we need for the tasks we wanna do.

**[29:30](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1770s)** So what language level support does Agency provide? You know, we used Agency for all these examples. How did it help?

**[29:36](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1776s)** Um, simple syntax for defining tools. Again, you know, the simple things should be simple. Every agent is going to need tools. Let's make it easy to use them. Tools for safety, very important for agents, so interrupts, handlers, PFA.

**[29:52](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1792s)** True pause and resume execution. I didn't cover this a ton 'cause I didn't wanna make this talk too long, um, but one of the really killer features of Agency is that when you raise that interrupt, it's actually going to pause execution and return control back to the user, but in a way where you can resume execution later.

**[30:15](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1815s)** Uh, and as far as I know, very few languages allow you to do something like this. And so typically, most frameworks you'll use, if they have a human-in-the-loop feature, it has a lot of restrictions.

**[30:29](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1829s)** There's a lot of things you need to do to work around it. Agency is completely different. If you wanted, you could, you know, raise interrupts inside of a for loop, inside of a tool call, inside of a subagent, um, and it would correctly pause execution, go back to the user, and then resume execution at that exact point

**[30:52](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1852s)** inside that subagent, inside that tool call, at that exact point in that for loop, um, which is really cool. You can serialize the execution. You can come back to it a week later, and you don't need to change anything about all the code we have been looking at.

**[31:08](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1868s)** It just works, which is really cool. Uh, it also has these built-in optimizers, which are great, you know, which kind of get you to a more analytical, mathematical way of doing the improvements.

**[31:20](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1880s)** So if you wanna try it out, please do. pnpm install agency lang. All you need is the package and a API key, and you're set. Um, again, takeaways, you know, an agent is a model plus a harness for this talk, at least.

**[31:37](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1897s)** Uh, better harness equals better performance, especially for weaker models. And then how do you build a better harness? Give it tools, make it safe, make it autonomous, make it reason, give it subagents, and have it self-optimize.

**[31:52](https://www.youtube.com/watch?v=2e9ANoOEn28&t=1912s)** Thank you so much. Again, my name is Aadit Bhargava. Check out Agency, agencylang.com, uh, and then please follow me on Bluesky if you wish. Thank you. Take care.
