---
title: "Bending a Public MCP Server Without Breaking It — Nimrod Hauser, Baz"
video_id: "U00AOI1eJUE"
url: "https://www.youtube.com/watch?v=U00AOI1eJUE"
upload_date: "2026-04-07"
date_precision: "exact"
duration: "40:50"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 6613
---

# Bending a Public MCP Server Without Breaking It — Nimrod Hauser, Baz

[Watch on YouTube](https://www.youtube.com/watch?v=U00AOI1eJUE) · uploaded 2026-04-07 · 40:50 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/U00AOI1eJUE-bending-public-mcp-server-without-breaking-it))

## Transcript

**[00:00](https://www.youtube.com/watch?v=U00AOI1eJUE&t=0s)** Hi, everyone, and welcome to our talk today about bending a public MCP server without breaking it. But today we may have just broken it because our MCP server seems to have caught on fire.

**[00:11](https://www.youtube.com/watch?v=U00AOI1eJUE&t=11s)** We're glad you're here. We need all the help we can get. Let's go through our talk and see how we can improve whatever is going on right here. I'm Hauser.

**[00:21](https://www.youtube.com/watch?v=U00AOI1eJUE&t=21s)** I work at Baz. We've been building AI-powered code reviewers for the past few years now, as well as a bunch of other features, anything that can, can make the lives of people at R&D easier and better, whether they're devs, PMs, anything else.

**[00:33](https://www.youtube.com/watch?v=U00AOI1eJUE&t=33s)** If it's agentic, we're probably tinkering with it. But let's jump right in and start looking at what's going on with our MCP server. I suspect it's the tools. Uh, we're gonna talk about third-party tools and why they might blow up our applications.

**[00:50](https://www.youtube.com/watch?v=U00AOI1eJUE&t=50s)** First of all, it's me. As I said, Nimrod Hauser, a founding engineer at Baz. I've been with the company since it was founded in twenty twenty-three. I've been at backend and data for the past twenty years or so.

**[01:02](https://www.youtube.com/watch?v=U00AOI1eJUE&t=62s)** Had a-- in my career, had a brief stint in Salesforce, and ever since, mostly startups, um, cyber, crypto, and now developer tools. Nowadays, I mostly want to talk to you guys about agentic tools.

**[01:17](https://www.youtube.com/watch?v=U00AOI1eJUE&t=77s)** All right. Agentic tools, and specifically third-party tools, they can be a great force, a great addition to our application, but they don't always work out of the box. We expect them to make our application better.

**[01:32](https://www.youtube.com/watch?v=U00AOI1eJUE&t=92s)** Sometimes we'll see degradation, and we'll try to understand why that happens. After that, we'll explore a framework of five best practices that we can follow in order to turn this around and make our application kick ass.

**[01:47](https://www.youtube.com/watch?v=U00AOI1eJUE&t=107s)** Along the way, hopefully, we'll fix the busted MCP server that we just saw, put out that fire, make it work, and make our agents behave the way we want them to.

**[01:58](https://www.youtube.com/watch?v=U00AOI1eJUE&t=118s)** Yeah, this is looking kinda bad. I think we should dive in.

**[02:04](https://www.youtube.com/watch?v=U00AOI1eJUE&t=124s)** So we're gonna talk about agentic tools. When we use MCP servers, we get tools from-- coming from the MCP server. So as long as we're talking about third-party tools, I don't care if they're coming from an MCP server, from a library, maybe we copy and pasted them from somewhere else.

**[02:22](https://www.youtube.com/watch?v=U00AOI1eJUE&t=142s)** If they're agentic tools, they were written by a different team, they're relevant for this discussion. So what are these tools? Essentially, tools are just callable functions wrapped with a nice description.

**[02:34](https://www.youtube.com/watch?v=U00AOI1eJUE&t=154s)** The description is important because it lets the agents know when to use the code and how to use the code, and we'll dive deep into these aspects of the description.

**[02:45](https://www.youtube.com/watch?v=U00AOI1eJUE&t=165s)** But again, it's kind of like glorified integration code written by a third party. In today's talk, we're gonna take Playwright's MCP server as an example. So essentially, we're looking at integration code written by the good people at the team of Playwright wrapped with their descriptions, and we'll see how we can make these tools work better, kind of

**[03:07](https://www.youtube.com/watch?v=U00AOI1eJUE&t=187s)** tail-tailor them for our use case. Yeah. So [chuckles] third-party tools have their challenges. Uh, first and foremost, they might cause our agents to behave unexpectedly. You know, agents are already non-deterministic, unpredictable things.

**[03:24](https://www.youtube.com/watch?v=U00AOI1eJUE&t=204s)** You give them tools, and you get unpredictability at scale. But also, they can just degradate performance. You might want the agent to do a certain thing and you get subpar results, wrong results, or maybe it just does it, but in a way that's not optimal.

**[03:41](https://www.youtube.com/watch?v=U00AOI1eJUE&t=221s)** And through today's best practices, hopefully, we can see how we can make the implementation of third-party tools in our agentic workflows much, much better. Last and foremost, these bad performances, that unexpected behavior, that can also mean full-blown security issues.

**[03:59](https://www.youtube.com/watch?v=U00AOI1eJUE&t=239s)** I mean, just imagine a scenario, pretty classic scenario, uh, like a multi-tenant architecture, and your agent might not know all there is to know about your architecture and the division into folders or databases and schemas.

**[04:13](https://www.youtube.com/watch?v=U00AOI1eJUE&t=253s)** Uh, it just does-doesn't have the proper guardrails, and it might leak client data to another clie-to another client, things of that nature. You really want to guardrail your agents, and, and this is becomes even more important when dealing with third-party tools who are not aware of your architecture.

**[04:30](https://www.youtube.com/watch?v=U00AOI1eJUE&t=270s)** So we'll cover that as well. All right. I think, I think we're gonna-- we're about ready to look at a use case. To look at some code, actually. But we'll need a use case.

**[04:46](https://www.youtube.com/watch?v=U00AOI1eJUE&t=286s)** And with your permission, I'll-- we'll choose one of ours.

**[04:51](https://www.youtube.com/watch?v=U00AOI1eJUE&t=291s)** So today, our use case will be Baz's Spec Reviewer. So what is the Spec Reviewer? It's one of our products, which is essentially an agentic reviewer that knows how to compare requirements with implementation.

**[05:05](https://www.youtube.com/watch?v=U00AOI1eJUE&t=305s)** So as a first step, it needs to kind of collect requirements. It will go to your ticketing systems like your Jiras or Linear or anything of that nature and read a ticket.

**[05:17](https://www.youtube.com/watch?v=U00AOI1eJUE&t=317s)** And it can also go to Figma and look at visual designs, uh, in kind of a multimodal, uh, way of operation. It will actually see the design that is intended, and that part is the requirements.

**[05:29](https://www.youtube.com/watch?v=U00AOI1eJUE&t=329s)** Once, once it understands what a developer was tasked with, that's when it will spin up Playwright's MCP server to actually open up a browser, go into your system, check the branch, see the implementation, and it will need to assess whether the implementation meets the requirement.

**[05:49](https://www.youtube.com/watch?v=U00AOI1eJUE&t=349s)** It will give us kind of a verdict. It will take a snapshot as evidence whether this was fulfilled or wasn't fulfilled, and it does all this automatically and can save, uh, people, mostly PMs, a lot and lot of time doing menial validation work.

**[06:06](https://www.youtube.com/watch?v=U00AOI1eJUE&t=366s)** So we've built a toy example of our spec reviewer, and we're going to see how we handle the tools to get the most of it. I hope this makes sense

**[06:17](https://www.youtube.com/watch?v=U00AOI1eJUE&t=377s)** at a high level. I think it's time to look at some code, and hopefully everything will be much, much clearer.

**[06:25](https://www.youtube.com/watch?v=U00AOI1eJUE&t=385s)** All right, so we have a toy example of our spec reviewer. We'll go through it kind of quickly. We don't need to dive into every aspect of it. It's, it's a pretty small project, and we'll see what's going on and focus on the parts that we care about.

**[06:43](https://www.youtube.com/watch?v=U00AOI1eJUE&t=403s)** So we start here with our main function,

**[06:46](https://www.youtube.com/watch?v=U00AOI1eJUE&t=406s)** and, uh, w- we have, uh, s-some, uh, a directory where, where we want to save snapshots. We'll get to that later. But right off the bat, we have our MCP server configuration.

**[06:58](https://www.youtube.com/watch?v=U00AOI1eJUE&t=418s)** We have just the one. We're using only Playwright's MCP server. This is pretty standard. So we have the one MCP.

**[07:07](https://www.youtube.com/watch?v=U00AOI1eJUE&t=427s)** As we go into our main function, you can see that we're,

**[07:12](https://www.youtube.com/watch?v=U00AOI1eJUE&t=432s)** uh, defining our MCP client, and we're gonna use that in just a little bit. We'll put it in our agent, but I want to focus on this. This is where the magic of this talk happens.

**[07:23](https://www.youtube.com/watch?v=U00AOI1eJUE&t=443s)** We have built a base class for getting the tools, and all it does, it has one function called get_tools. As we will go through the talk, we will go in increasing complexity and improve the way we handle the tools that are coming from our third-party MCP server.

**[07:47](https://www.youtube.com/watch?v=U00AOI1eJUE&t=467s)** So here it is. We're starting with a baseline. We'll look at it in just a second. And as we start our session, this is, this is where this inheritance is gonna take place.

**[08:01](https://www.youtube.com/watch?v=U00AOI1eJUE&t=481s)** Every time we run this, we will, uh, the get_tools will do something a little bit more advanced. So we start... We, we want to start the, our flow. We have this function called login_to_baz because for this talk, our example is going to be logging into our system, and we will talk about why we need this towards the

**[08:22](https://www.youtube.com/watch?v=U00AOI1eJUE&t=502s)** end. There's actually an interesting point here. We will define an LLM. We'll create an agent. Uh, we will, uh, give it a system message and a human message to start to kick, to kick it off.

**[08:36](https://www.youtube.com/watch?v=U00AOI1eJUE&t=516s)** These are the messages it's gonna get, and we will invoke it.

**[08:42](https://www.youtube.com/watch?v=U00AOI1eJUE&t=522s)** Um, um, you're probably kind of wondering, maybe you want to see a little bit more under the hood, maybe look at the prompts.

**[08:49](https://www.youtube.com/watch?v=U00AOI1eJUE&t=529s)** So this should be, uh, relatively, um, straightforward, you know. System prompt, this is m-mostly AI generated, saying things like, "You are a meticulous QA agent. You need to review requirements from the ticket as well as visual verification."

**[09:04](https://www.youtube.com/watch?v=U00AOI1eJUE&t=544s)** Everything we talked about at high level is right here. Some guidelines. First, read the ticket, understand it, navigate through the system. Uh, and then at the end, like we said, it needs to give us a pass or fail verdict, um, specific observations, and reference everything with a screenshot for evidence.

**[09:24](https://www.youtube.com/watch?v=U00AOI1eJUE&t=564s)** A human prompt is very similar. It does have a multimodal aspect to it, where we take images and we embed them in the human prompt. But these days, it's very straightforward, and y- any coding agent can just whip that out for you if you need it.

**[09:39](https://www.youtube.com/watch?v=U00AOI1eJUE&t=579s)** Speaking of images, we have two images here.

**[09:44](https://www.youtube.com/watch?v=U00AOI1eJUE&t=584s)** We have a ticket that we took a snapshot of. Our real product doesn't take tickets as snapshots. We were just lazy. But, um, the agent can definitely read this, understand the requirement.

**[09:57](https://www.youtube.com/watch?v=U00AOI1eJUE&t=597s)** There is a, an accompanying design, which is this one. So the ticket states that we want to have a configuration drawer for our spec reviewer in our system, in Baz.

**[10:10](https://www.youtube.com/watch?v=U00AOI1eJUE&t=610s)** It explains how it should look, and a design is given. So the agent should understand that it's looking for a drawer inside our agent's tab for spec reviewer, and it should look roughly like this.

**[10:26](https://www.youtube.com/watch?v=U00AOI1eJUE&t=626s)** Amazing. I think we-- It's about time we just fire this up and, uh, hopefully it'll make everything so much clearer. We have a breakpoint here right after we get the tools.

**[10:38](https://www.youtube.com/watch?v=U00AOI1eJUE&t=638s)** Almost forgot. Our first run is gonna be with this, v0, the benchmark. What is our benchmark? If we go to our get_tools, we see that what we do for v0 is classic out of the box.

**[10:53](https://www.youtube.com/watch?v=U00AOI1eJUE&t=653s)** We just use LangChain's load_mcp_tools, uh, method. That is it. For the first round, we're not tinkering with tools at all. Let's see how it behaves vanilla.

**[11:08](https://www.youtube.com/watch?v=U00AOI1eJUE&t=668s)** All right. Okay, so this is starting up, and we have our tools.

**[11:20](https://www.youtube.com/watch?v=U00AOI1eJUE&t=680s)** Let's see what we have here. So right off the bat, the good people at the Play- at Playwright have given us 21 tools, and everything that has to do with manipulating the browser.

**[11:31](https://www.youtube.com/watch?v=U00AOI1eJUE&t=691s)** browser_close, browser_resize, console messages, handle dialog, file upload, fill form, install, all the... Press key. And then we can look at the descriptions. What is the description for a tool called press key?

**[11:44](https://www.youtube.com/watch?v=U00AOI1eJUE&t=704s)** Press a key on the keyboard. What is the description for something like resize? Resize the browser window. browser_close? Close the page. These seem very shallow and very generic, but we don't blame them.

**[11:57](https://www.youtube.com/watch?v=U00AOI1eJUE&t=717s)** The people at Playwright don't know what our specific use case is. This MCP server will need to cater to I don't know how many different use cases. It has to be generic.

**[12:08](https://www.youtube.com/watch?v=U00AOI1eJUE&t=728s)** But for us using this, we, and we'll see this- Going forward, we might want to put in our own descriptions that really are tailored to our use case, but we're not there yet.

**[12:20](https://www.youtube.com/watch?v=U00AOI1eJUE&t=740s)** We're still at the baseline. So let's just continue, and we will see that this is running.

**[12:30](https://www.youtube.com/watch?v=U00AOI1eJUE&t=750s)** Okay. So Playwright is running. It's spinning up a browser,

**[12:37](https://www.youtube.com/watch?v=U00AOI1eJUE&t=757s)** and, and now it's going to log in,

**[12:41](https://www.youtube.com/watch?v=U00AOI1eJUE&t=761s)** and once it's logged in, the agent is gonna take over and start running according to the prompt.

**[12:51](https://www.youtube.com/watch?v=U00AOI1eJUE&t=771s)** And there, it's off to the races. It's opening our... It's, it's logged in. This is our homepage, which is the changes screen, and now it's going to need to find the relevant, um, page, which is the agents tab.

**[13:06](https://www.youtube.com/watch?v=U00AOI1eJUE&t=786s)** So it's going to need to explore the system a little bit,

**[13:10](https://www.youtube.com/watch?v=U00AOI1eJUE&t=790s)** and it might work, it might not work. Remember, the tools are not optimized at this point. And it's done. Let's see how it did. So looking at the results, it tells me that the requirement is not implemented, that the status is fai- it's a failed verdict.

**[13:29](https://www.youtube.com/watch?v=U00AOI1eJUE&t=809s)** It gives me an observation, and it tells me that the require- requirement is not met because it couldn't navigate to a seemingly made-up page called Baz.co/spec-reviewer. This might be an hallucination, a lapse in judgment on the agent's part, a bunch of other things.

**[13:47](https://www.youtube.com/watch?v=U00AOI1eJUE&t=827s)** And it gives an evidence of a 404 screenshot, which probably took, and we can probably check out in our screenshots folder. It did- didn't even manage to take the screenshot properly.

**[13:57](https://www.youtube.com/watch?v=U00AOI1eJUE&t=837s)** So a lot of things went wrong, and this is actually a great outcome for the beginning of a talk whose whole concept is optimizing our use of agentic tools.

**[14:08](https://www.youtube.com/watch?v=U00AOI1eJUE&t=848s)** So let's see what we can do to improve our tools, and we'll run this again and see if we can turn this upside down.

**[14:17](https://www.youtube.com/watch?v=U00AOI1eJUE&t=857s)** All right. Cool. Our MCP server is already starting to look a little bit better. The fire is put out. It's just this spark now, and this is probably because we've gone through some code.

**[14:27](https://www.youtube.com/watch?v=U00AOI1eJUE&t=867s)** We're starting to understand the problem, but we still need to start actually implementing our improvements and see what can be done to really make the system better. So time to introduce our five concepts that we're gonna go over.

**[14:41](https://www.youtube.com/watch?v=U00AOI1eJUE&t=881s)** We're gonna look at how we can curate third-party tools; wrap third-party tools with our own descriptions and perhaps some additional things;

**[14:50](https://www.youtube.com/watch?v=U00AOI1eJUE&t=890s)** adding deterministic guardrails whenever we feel it's necessary, and we'll give an example; creating new tools out of the existing tools, actually using the existing tools as building blocks; and lastly, there's always the option to treat tools as simple functions, just calling them, using them as that integration code we spoke about written to us by the good people

**[15:12](https://www.youtube.com/watch?v=U00AOI1eJUE&t=912s)** at the team of Playwright. Um, you know, taking some parts of the workflow outside of the agentic flow whenever we feel it's necessary. We'll talk about this towards the end.

**[15:23](https://www.youtube.com/watch?v=U00AOI1eJUE&t=923s)** So it's also a tool in our arsenal. I did kind of split these into two buckets. One is more in the realm of context engineering, the other deterministic guardrails.

**[15:31](https://www.youtube.com/watch?v=U00AOI1eJUE&t=931s)** It doesn't really matter. At the end of the day, whatever gets our application, um, to work as we want it, that's what we need to use.

**[15:40](https://www.youtube.com/watch?v=U00AOI1eJUE&t=940s)** So now we'll go over them one by one, looking at code, see how we can im- improve our toy example that we just saw, starting with our first point, curating third-party tools.

**[15:52](https://www.youtube.com/watch?v=U00AOI1eJUE&t=952s)** All right, let's see how this one looks.

**[15:55](https://www.youtube.com/watch?v=U00AOI1eJUE&t=955s)** All right, we're back here at our familiar project, and through the magic of video editing, we have now imported v1. It used to be v0 original. It's now v1 curated.

**[16:08](https://www.youtube.com/watch?v=U00AOI1eJUE&t=968s)** The only difference, like we s- we've seen, is that now we have this as v1 and this, as we said, it's that class that inherits from the base class.

**[16:17](https://www.youtube.com/watch?v=U00AOI1eJUE&t=977s)** It used to have just get_tools vanilla using LangChain's function. Now we can see what we have implemented here. So we go in, and we used to return this, right?

**[16:29](https://www.youtube.com/watch?v=U00AOI1eJUE&t=989s)** But now we have this big list of all the tool names that we get from our, uh, Playwright MCP and this small list. This is pretty, you know, standard stuff in Python, um, list comprehension.

**[16:43](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1003s)** So we just created this list of tools that we want to exclude. We just went over them, and we, we know the tools. We've been using the, this MCP server for a while, and we decided that for our use case, we might not need resizing the browser.

**[16:57](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1017s)** We don't want our agent to drag things. We don't want to run code inside the browser on its own. These are just not things that our spec reviewer needs to do as part of its operations.

**[17:08](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1028s)** Maybe for your use case, this is needed, but for ours, not so much. So all we do is we get all the tools, and instead of just returning them, we simply exclude the ones that we don't want.

**[17:19](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1039s)** So there are a bunch, there are six here, that we're going to simply not use. We fire this up. We have our breakpoint, and instead of 21 tools, which we used to have, I expect to see less.

**[17:33](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1053s)** And so we have 16. Amazing. Um, so this means our context window already has less tools in it. Our agent has less to choose from, so everything might become simpler.

**[17:49](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1069s)** We'll see that not all the guidelines that we're gonna go through will necessarily, um, reduce stuff from our context window. Some will actually add to it, but this is all part of this trade-off, this juggling act that we're gonna talk about.

**[18:06](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1086s)** Moving on to our next point, the practice of wrapping third-party tools. This is amazing. We talked about how the descriptions specifically coming from the Playwright MCP are super shallow and very, very generic, and that it's totally understandable because they need to cater to every possible use case in the world that might want to use the browser.

**[18:30](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1110s)** But if you really want to optimize, you might want to start tailoring stuff for your own use case. Let's see how this happens.

**[18:39](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1119s)** Okay, this is becoming familiar territory by now, and as always, through the magic of video editing, we have, uh, V2 imported wrapped. So we're wrapping tools this time. Going down, we see that we're calling the V2, uh, class, which will implement get_tools, and we'll see what's going on here.

**[18:59](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1139s)** If I go to V2 wrapped, I see that we, as before, we get all the tools, but now we have this new class called ToolWrapper, which has a method that we're calling wrap_playwright_tools.

**[19:10](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1150s)** Let's see what's going on here. As before, we still have this list of all the tool names. We'll do the filtering a little bit further, but instead of just the tool names, we also have all these descriptions.

**[19:22](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1162s)** And so for every tool, we, we want to specify what needs to happen. And from experience, we have our own kind of little emphasis that we want to give our agent.

**[19:35](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1175s)** We might tell it, "You know, before calling the browser tool, first call this other tool." This tool we found to be especially helpful. It's, uh, it has kind of a misleading name.

**[19:45](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1185s)** It's called the snapshot tool. It's actually not a visual snapshot. It's the accessibility snapshot that kind of shows you all the different buttons and all the different menu items in text, and we feel that the agent re- the agent really gets a good understanding of what is in a page when it calls that tool.

**[20:04](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1204s)** So we tell it for a bunch of tools, you know, instead... Before calling hover, before calling click, please use this tool before, so we can kind of really affect its behavior.

**[20:14](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1214s)** We can, uh, make it more eager to choose one tool over the other. We can do a bunch of things. Um, for instance, this is the tool I just talked about, the accessibility snapshot.

**[20:24](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1224s)** We will tell it, "Always prefer this over taking an actual snapshot," which is this tool. So you can really give a lot of gu-guidance from your own experience for your own particular use case, and this is very, very powerful.

**[20:41](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1241s)** In here, we have this dictionary which just maps tool names with their new enhanced descriptions. Still, we have our tools to filter. At the end, we have the function that we called, called wrap_playwright_tools, and it just goes through all the tools that we get from Playwright out of the box.

**[20:59](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1259s)** We filter what needs to be filtered, and for, for other tools, we get our enhanced description based on the tool name, and we create this tool, and we append it to the list of wrapped tools.

**[21:14](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1274s)** So we get enhanced tools. What is this method that creates an enhanced tool? Well, it's a method that gets the original tool and the enhanced description, creates a new tool, and returns it.

**[21:29](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1289s)** And so what does this amazing new tool... What, what does it do? Exactly what the old tool did. It just invokes the original tool. It just has an enhanced description.

**[21:41](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1301s)** So if we run this, going back to main, and we run this,

**[21:49](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1309s)** and we still have our breakpoint, we can see that we still have less tools like we wanted to from before. Even less, we filtered a bunch more. But when we look at the descriptions, you see that they're much longer, and they are, they are the ones that we wanted.

**[22:07](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1327s)** For example, here is the tool we spoke about, browser_snapshot. Capture an accessibility snapshot of the current page, yada, yada, yada. All the things we said. If we look at another one, browser_click.

**[22:17](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1337s)** Here's our guideline for first call the other tool and then call this one. Now our agent knows how we want it to behave.

**[22:29](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1349s)** All right, onto the next one. First of all, our MCP server, I don't know if you can notice, but things are looking even better. Some of the interfaces seem to work, lights blinking, things firing, but we're still far from the home stretch.

**[22:47](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1367s)** We'll move on to point number three and keep making this better.

**[22:53](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1373s)** Now we're moving into the realm of deterministic guardrails, and this is putting in deterministic guardrails, taking control of sensitive or mission-critical aspects of our tasks with deterministic logic that is not up to agentic decision-making.

**[23:09](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1389s)** Sometimes there are aspects of your tasks that are just too sensitive to leave at the hands of the agents. We talked before about scenarios like multi-tenant architecture and may...

**[23:22](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1402s)** And scenarios where the agent might not be fully aware of your architecture, things of that nature. And of course, you need to specify everything you can in the tool descriptions and the prompts, but sometimes you really want to enforce that it is not doing anything funky.

**[23:36](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1416s)** You know, agents are non-deterministic things, and sometimes they will ignore you. We know of all these phenomenons such as needle in the haystack and lost in the middle, and a lot of instances where agents will just not work as you intend them-- intended them to.

**[23:53](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1433s)** This is where you want to put some deterministic enforcement. We did this around the tool that takes actual visual snapshots. Not the accessibility snapshot we talked about before, but the actual visual snapshots.

**[24:05](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1445s)** We had a folder that we defined, and we said, "This is the output folder. This is where we want you to put images," but there is a possibility that the agents will go rogue and just store images in other places.

**[24:18](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1458s)** So that's where we want to draw the line and make sure this never happens.

**[24:25](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1465s)** Okay. So as always, we have V3 now, which is the one we want to look at. So going the, back to main, we see we have this here, V3 guardrailed.

**[24:38](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1478s)** We dive in, and we see Uh, that we have again our wrap_playwright_tools. Obviously, this time it's gonna do something a little bit different as we increment every time.

**[24:49](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1489s)** So we still have the names, we still have the descriptions, and, uh, going down, down, down, down. By the way, we can already see that apart from the v3 that we al-always have, which looks like this, and the ToolWrapper, which we had before, we now have another class called PathValidation.

**[25:05](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1505s)** Let's see where we use it. So we're going down, down, down. We're going past the dictionary, past the tools to filter. We're in the, um, the method, that method that we're always importing, wrap_playwright_tools, and wrap_playwright_tools, as before, it goes over all the original tools we got from our Playwright MCP, filters what needs to

**[25:25](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1525s)** be filtered, uh, gives the enhanced description for each of the tools if we find it, and then, as before, we have the same helper function, create_playwright_tool_wrapper.

**[25:34](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1534s)** That function that takes a tool, gives it the enhanced description, and creates a new tool out of it. Same functionality, new description. Let's see what's changed now. So when we want to create the new tool, right?

**[25:48](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1548s)** So this is the tool we're creating. As we said, a tool is just a, a callable function with some description. We give the new description, and before we had this part, because we said, what does the new tool do?

**[26:02](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1562s)** Exactly what the old one did, but we added this part. We're saying, if the tool that is now being activated, if it is the take screenshot tool, and we've kind of researched the tool, and we know that it uses under the hood, it will use either the path or file name as keywords, at least the relevant keywords

**[26:21](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1581s)** for us. So if, if you're trying to invoke the tool, and it is this tool, then find the, these keywords and validate them. And we have some helper functions.

**[26:34](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1594s)** This PathValidation, these are just helper functions. We don't need to go too mu-too much into them, but they're just deterministic logic where we take the path that the tool chose, and we take our path where we want to enforce things being stored.

**[26:49](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1609s)** We call it the screenshots root, and we just use this method. We want to know if that path is relative to the scree-- the chosen path is relative to the screenshot path.

**[27:01](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1621s)** So it is a deterministic way. Once we understand where the tool intends of sto-- to store the image, we know if it is inside the right folder.

**[27:13](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1633s)** So going back to our helper, helper function, every time the tool is invoked, before it actually gets invoked, we, we kind of extract the path it intends to save to, to invoke it with.

**[27:27](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1647s)** We try to validate, and if it is not a valid path, it will not reach invocation. It will raise an error. So this is a deterministic way where we can stop the tool right in its tracks with a deterministic guardrail.

**[27:41](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1661s)** Now, another nice thing to note is that we might raise an except-exception. We don't return an exception. We don't want the whole agentic process to fail. Instead, we handle this nicely by creating a very nice agent-facing explanation, and w- and what the error, what the agent will get back is this nice mes-message saying, "Listen, access is denied.

**[28:01](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1681s)** You can't save it there. You need to save it here. Please provide a proper file name and proper path." An agent that gets this message is most likely to just try again, eh, but aligned.

**[28:14](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1694s)** This is our way of aligning it, and it will try again, give a correct path, eh, manage to traverse this, get here, and save the image. So that's exactly what we want to happen in these very mission-sensitive, um, security-related, eh, scenarios.

**[28:33](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1713s)** So that is amazing. Okay. Personally, I love this point. I think it is so common and a, a tool everybody must have in their arsenal. But it is time to go forward.

**[28:45](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1725s)** We have two more. This might be a little bit more niche, more on the advanced side, but it is worth kind of checking out, knowing that it is a possibility.

**[28:54](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1734s)** This talks about composing new tools from existing tools, and the place where we did that was interesting. It was actually... It also had to do with the same take snapshot tool.

**[29:05](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1745s)** We felt that sometimes we want to take snapshots in general. It's kind of a generic thing. But when we take screenshots, uh, in the context of evidence at the end of the flow, we felt that maybe having a separate tool for that was, uh, was in order.

**[29:27](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1767s)** Why? We can create a new tool whose functionality is essentially, eh, pretty much the same as take regular snapshot. But because it will have separate descriptions, the agent can choose either this or that, and we can also tell it to behave slightly differently in both cases.

**[29:48](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1788s)** And we can also give some additional, uh, additional actions to do, maybe even deterministic actions, just before invoking the original tool. So we created a new agent called the evidence tool, and let's take a look what we did there.

**[30:08](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1808s)** All right. This time around, we have v4 imported, as we would expect by this point. So we can take a look at v4, see how it implements get_tools.

**[30:19](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1819s)** We go in, this opens up. This looks very similar to before. Actually, everything looks similar. We have ToolWrapper, we have PathValidation. Very, very similar. What's the difference?

**[30:30](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1830s)** Well, we inject a new tool. So we have our, you know, inside ToolWrapper, what we would have come to expect by now. We have the, the tool names, the tool descriptions, the dictionary We have our tools to filter.

**[30:43](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1843s)** Everything's the same. And then we have the same old, same old wrap_playwright_tools, which iterates over all the tools, filters what needs to be filtered, and creates any tools that we need to create with enhanced descriptions.

**[30:55](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1855s)** But so this is what we used to have. We finished the loop, and we have this. We have this part injecting a brand-new tool. We chose, and you don't have to go the same route, but we said because this is building on the screenshot tool, then only create this new tool if the screenshot tool has not been

**[31:13](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1873s)** filtered out. Totally optional, just what we chose to do in this particular use case. And so we have our new, um, description for this new tool, and we create a new tool.

**[31:24](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1884s)** Let's take a look at the, at the screenshot.

**[31:28](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1888s)** Uh, sorry, the description. So it's a description as you might expect from a description of this kind of tool. Take a screenshot specifically for the purposes of evidence, and because the prompt, when it describes the flow, tells it that th- this ends with taking snapshots for evidence, the agent would probably know to choose this tool over the

**[31:51](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1911s)** regular screenshot-taking tool. Uh, we tell it to use this only when capturing things for evidence, and we also specify how to go about doing evidence. We say, for example, that when it creates an image and it wants to store it, we want it to identify the relevant ticket and put, include the ticket number in the file name

**[32:12](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1932s)** being saved. And so you can see a nice example of how we're gonna have two tools. The agent will know to differentiate when to use this one or whether to use the other one, specifically in the context of evidence-taking.

**[32:24](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1944s)** And when it chooses that tool in the context of evidence-taking, it will... This will cause it to, uh, have different considerations when choosing the image name, for example. And you can do a bunch of other things.

**[32:35](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1955s)** You can add, uh, guardrails or deterministic actions that are specific to this tool, for example. So really, the sky's the limit. The world is your oyster, and knock yourselves out.

**[32:47](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1967s)** So this was this. Moving on to our final, fifth and final point.

**[32:53](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1973s)** Look at this. Our server, uh, all the fire's out. It, the system is booting. Looks mwah. And still, we have one final point, which we actually tou- touched on in the beginning of the talk.

**[33:06](https://www.youtube.com/watch?v=U00AOI1eJUE&t=1986s)** This is c- treating tools as deterministic functions or callable functions. Sometimes we get all these wonderful functions, all this code from the people at these third-party teams. In our case, the team of Playwright, they gave us all this really nice code, and we can just call this code,

**[33:26](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2006s)** um, outside of the agentic flow. Just, just call it. Just g- uh, g- just disregard the description and just use the function they gave us. Where do we use that?

**[33:35](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2015s)** I don't know if you remember, but when we first looked at the code, we had this function called login_to_baz, and we said we'll get back to that. This is us, uh, kind of closing that loop.

**[33:46](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2026s)** Let's take a look. Okay, back to the top of our main.py file. We go down, down, down, down, down, down, down, down, down. Here is the imported v4, but today we're interested in som- but now we're interested in something else, which is this part.

**[34:04](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2044s)** When we just, when we just start out, we kind of define the MCP client. We define this, uh, a class that i- implements get_tools. We get our tools, and the first thing we do is we have this deterministic function called login_to_baz.

**[34:21](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2061s)** Only after we log into Baz do we actually create an agent, and then, and, and then we give it all the messages it needs, and we invoke it. So why is the login deterministic here?

**[34:32](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2072s)** Well, it seems that login is kinda tricky because this is a toy example again, but in a real product, we need to log into our system. We need to log into c- client systems.

**[34:45](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2085s)** So, and each client might have a different login mechanism, and they can be tricky, and they can have secrets, and they can a lot, can, a, a lot of things can make this kind of complicated.

**[34:55](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2095s)** So on the one hand, it's complicated, and on the other hand, it is a, an action that we will always want to take. There is no agentic flow for Spec Reviewer that does not begin with a login.

**[35:08](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2108s)** And so we, and so we do use tools we got from MCP Server, uh, in order to, uh, achieve this. We're just not letting the agent try to do it because it's...

**[35:21](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2121s)** We saw it gave us subpar results. So for these very specific niche, uh, use cases, sometimes you might want to take matters into your own hand. Here, if we go into the function, not much going on.

**[35:36](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2136s)** I... The, again, toy example, the real product behaves very differently, but here I just hid some JWT tokens as environment variables, and I, you know, this function accepts all the tools from the MCP server.

**[35:50](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2150s)** We kind of pluck the th- the ones we want, and we, uh, and the gist of it is that we are going to inject these JWT tokens into the browser's local storage, and then when we click, click the Login button, we will just log in like magic.

**[36:09](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2169s)** So we just do this deterministically. Once we have logged in, we take the reins and give it to the agent. We say, "You're logged in. You're off to the races."

**[36:19](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2179s)** And that's how we just unburden the agent from this somewhat clunky action it needs to take, which we can just take off its hands, not bother it, it, and its context with it.

**[36:32](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2192s)** Um, cool. So that simplifies things, at least for us.

**[36:38](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2198s)** Oh, I almost forgot. I still owe you one last thing. I think we should fire this thing up now with all the improvements and see where we land. We failed on the previous run, didn't we?

**[36:50](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2210s)** Okay. Let's, let's see how it works. So going back to the familiar code base, our main. Nope. And we run this. We no longer need the bre- the breakpoint.

**[37:04](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2224s)** I think I took it out. Yep. And this is just running.

**[37:10](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2230s)** Okay. So this is gonna start by doing all the JWT magic in the back, which we now know how it works, and let's see how it goes.

**[37:19](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2239s)** I'll take the time to remind you that we gave it a ticket and a, uh, a design, and it needs to see this drawer. That's what it's actually doing now.

**[37:30](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2250s)** Okay. So it kind of reloaded. I think maybe the JWT tokens have kicked in. It go... It's going into our homepage called Changes, and it's probably gonna do a little bit of reasoning, and it's gonna need to find the way to navigate itself through the system to the Agents tab.

**[37:48](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2268s)** It doesn't always show it. It has a lot of lat- latency and lag, at least from our experience, but it does take a screenshot as evidence. It finished. Let's see what it did.

**[37:57](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2277s)** So it says that this passed. It sa- It claims that the configuration drawer is present and includes the sections that, uh, are... need to be there. It has a screenshot.

**[38:09](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2289s)** The screenshot has a file name that includes the ticket. Like we said, it has reasoning. Let's take a look at the screenshot. So you see the, the image we gave it was a ni- a dark mode, and it lo- it was navigating in, in, uh, light mode, and it took it, and it looks, it looks great.

**[38:28](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2308s)** It looks like it's, it's done, and it's correct. Now, I will say that, um, uh, it did see a configuration, a drawer. It did see everything that's supposed to be in it.

**[38:38](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2318s)** It might not be pixel perfect, but pixel perfect, uh, verification is something that we worked very hard on in our real product. So outside of this toy example, pixel perfect does work because it is super important for front-end validations, making sure the padding and the margins and all the, uh, style is just as it needs to be.

**[39:00](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2340s)** Amazing. So with that done, I think we're... It's sad. It, uh, it's almost goodbye time. So I think it's, we're all, we're starting to get ready to wrap up.

**[39:11](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2351s)** Look at our server. Look at it. It's amazing. It's beautiful. It's working. Green lights are blinking, engines roaring, GPUs churning, um, millions of spec reviewer being, being executed, and a great acceptance rate.

**[39:25](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2365s)** Thank you for all your help. Let's just, uh, do this one final, uh, summary before, uh, we each go our separate ways. So as we said, we looked at agentic tools today, whether they comes, whether they come from libraries, MCP servers, or any other place.

**[39:43](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2383s)** We saw that sometimes they will fail out of the box. They might be very generic. They might be not tailored enough for our use case, and tailoring them is what's gonna make our agents pop.

**[39:55](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2395s)** Now, sometimes we wanted to curate the tools and kind of ease the load on the, on the context window. Sometimes we wanted longer descriptions and more verbose tools. So there's no one size fits all.

**[40:07](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2407s)** It's mainly a question of, how do I kind of mold the tools to best fit my use case? Sometimes they'll be deterministic. Sometimes they'll be flexible. It depends, and you're gonna need to tinker with it and make it your own and, and, and, and strive for the best possible setup that you can do to achieve your goals.

**[40:27](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2427s)** I hope this has given you a few pointers, uh, things that you can try out. This has been amazing and great fun. Uh, I'm, I'm gonna move up here now because I have a shameless plug after I thank you for listening.

**[40:40](https://www.youtube.com/watch?v=U00AOI1eJUE&t=2440s)** And so always feel free to reach out. I will see you guys in the next one. Cheers.
