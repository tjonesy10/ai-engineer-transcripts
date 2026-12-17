---
title: "Building Interactive UIs in VS Code with MCP Apps — Marlene Mhangami & Liam Hampton, GitHub"
video_id: "_xIwFcnHqp4"
url: "https://www.youtube.com/watch?v=_xIwFcnHqp4"
upload_date: "2026-06-06"
date_precision: "exact"
duration: "16:06"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2874
---

# Building Interactive UIs in VS Code with MCP Apps — Marlene Mhangami & Liam Hampton, GitHub

[Watch on YouTube](https://www.youtube.com/watch?v=_xIwFcnHqp4) · uploaded 2026-06-06 · 16:06 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/_xIwFcnHqp4-building-interactive-uis-in-vs-code-mcp))

## Transcript

**[00:00](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=0s)** [upbeat music] Hi, everyone.

**[00:15](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=15s)** Uh, we'll introduce ourselves. My name's Marlene, and I'm a senior developer advocate at Microsoft and GitHub.

**[00:22](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=22s)** And likewise, I'm Liam Hampton, and I also am working at Microsoft and GitHub on the developer tools advocacy team for Visual Studio Code and GitHub Copilot.

**[00:31](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=31s)** Yes. I do similar things, but probably Liam is more on the VS Code side as well. Um, so just to get started, a bit of an agenda of what we're gonna cover today in this session.

**[00:42](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=42s)** We're gonna talk about what MCP is, and then we're gonna talk about why we need MCP Apps and what they are. And then Liam is gonna do some live demos of how to use MCP Apps, how to build them and use them in VS Code.

**[00:58](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=58s)** So just to get started, maybe I can ask, uh, the question of how many of us know what MCP is. Okay, that's a good, that's a good amount of the room.

**[01:08](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=68s)** Okay, good. That means that we are up to date. I will do a quick then summary, uh, to talk about what it is. But MCP, of course, is an open protocol that standardizes how applications provide context to LLM.

**[01:23](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=83s)** So it was created by Anthropic. Uh, it is open, uh, it's an open protocol, so hope- thankfully the community can use it. And it allows us to access context, or LLMs to access context like tools or prompts or resources, um, in different ways.

**[01:42](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=102s)** So just so you get, uh, a bit of an overview of which parts of MCP we will be looking at with MCP tools, the first thing is that we have MCP hosts.

**[01:55](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=115s)** And hosts are pro- uh, are programs like VS Code that want to access data from your MCP servers. So you can have different types of hosts, um, and, uh, they will come with different clients as well.

**[02:09](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=129s)** So the second thing is that we have clients, and these are sometimes going to be the same as the host, but not all of the time, and these will maintain the one-to-one connection with the servers.

**[02:23](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=143s)** So in our case, in VS Code, we usually encourage people to use the client, uh, GitHub Copilot, and that's what we'll be looking at today. And then the final thing would be the servers.

**[02:33](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=153s)** And with servers, these are going to actually lightweight programs that expose specific capabilities through MCP to provide that context. And you can build your own servers, or you can use any of the many servers that are available out there.

**[02:50](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=170s)** So in VS Code, if you actually go to the extensions tab and you type in @mcp, you'll get a list of different servers that are available. We definitely encourage you to use the server list that is in VS Code just because sometimes you can have some security issues if you just go on the internet and pick a

**[03:10](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=190s)** random server. It can have malicious stuff in it. So we recommend using, um, what's there in, in VS Code or, or GitHub. So when MCP was first released, one of the downsides was that you would pretty much only have it return text.

**[03:28](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=208s)** So if someone was going to ask a question, like in this case, I would ask a question asking it to draw an image, a diagram explaining what MCP is.

**[03:39](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=219s)** And so a lot of the times in the early days of MCP or in general of LLMs, you can go to a GitHub repository and most of the readmes have ASCII art or they have a lot of emojis.

**[03:52](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=232s)** I feel like we were overcompensating with emojis because we actually couldn't generate diagrams or interesting rich texts with MCPs or the tools that we had available to us.

**[04:05](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=245s)** So a good question to ask is: How can we create rich UI experiences in chat? So this is exactly where MCP Apps comes into play. So MCP Apps let server tools return rich interactive components that render directly in the chat, so you're able to have the server actually return these nice UI elements

**[04:30](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=270s)** so that you can be able to interact with them directly in the chat, and also just improves the general visual element of things as well. So I showed earlier that ASCII art example where it was text return.

**[04:45](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=285s)** I asked the same question using the Excalidraw MCP server, which now uses an MCP App to generate a diagram that explains MCP, and you can see that it generates...

**[04:57](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=297s)** This is, uh, just a screenshot of, of what it looks like. But there, another really cool thing is that you can actually interact with that diagram. You can go ahead and move it around, um, even update the text and so on, because this is a live element that's actually available in the chat.

**[05:15](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=315s)** So how do, how do MCP Apps actually work? A good example is that maybe we have a user. We start by the user asking a question. So they'll send a prompt.

**[05:26](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=326s)** Maybe they'll say, "Show me analytics," and the agent or the LLM is going to decide which tools to call using the MCP server. It'll connect and then decide on a tool.

**[05:36](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=336s)** And the server is going to return the tool results with a UI, a resource reference. So MCP has MCP resources, and this reference will point to an HTML element that is stored that the, uh, server has generated.

**[05:54](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=354s)** Then the host, so not the client, it wouldn't be GitHub Copilot, but the host, which is VS Code- Is going to fetch the HTML from that UI reference that was referenced from the server, and then the host is going to render the app inside a sandboxed iframe.

**[06:12](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=372s)** So the user at that point is able to interact with the iframe in the host, and there's really a nice separation there between the two, and then the app can call back to the server, back and forth, so that you have this live interaction experience.

**[06:27](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=387s)** And then the us- the server can return fresh data, and the app will, uh, update as well.

**[06:34](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=394s)** Some different use cases for MCP Apps. One, for example, is data exploration. You can think of if you are... Imagine if we were just typing into a chat all the time, and we wanted to understand more about a data set.

**[06:49](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=409s)** It would be difficult, or interact with a database. It'd be difficult to always type in and ask new questions. Oh, you know, maybe you found out information about a trend in, uh, um, with the bar chart, and then you wanted to find more information about, um, maybe some specific numbers in another chart.

**[07:09](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=429s)** And actually typing in that information is going to be tiring for the user when they can just click different buttons in the UI in that way. Another thing is e-commerce.

**[07:19](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=439s)** I think this is a really great example, where a user maybe in one case would want to be able to actually buy something in the chat UI. So maybe not as much in VS Code, but in other chat UIs, like in OpenAI or something like that.

**[07:34](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=454s)** The user should be able to, in the chat, actually go ahead and buy and go through the entire checkout experiences in the chat instead of just typing out. In the past, what would happen is maybe you type, uh, uh...

**[07:48](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=468s)** You can ask your, uh, client, "Can I buy something online?" And then it would just return links to you, and then you'd have to navigate over to the browser.

**[07:58](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=478s)** What we want is to keep the user inside the chat, and then have them interact and have that experience there.

**[08:06](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=486s)** Who is currently building MCP Apps? I think this is a good question to ask. Spotify is, uh, not Spotify. Shopify. [laughs] Shopify is an example of a company that's currently building with MCP Apps, and I listened to a really good talk about how they're also focusing on keeping the brand experience of a company the same

**[08:32](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=512s)** as if you were on the company's website. If the user is in the chat, the elements that are rendered should be the same, and it should give the same brand feel.

**[08:40](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=520s)** So they're really working on the UI elements that are returned so that the user can literally go through the full checkout experience, like I was mentioning, um, to be able to actually buy in the chat.

**[08:51](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=531s)** Another group that are using MCP Apps, like I mentioned before, is Excalidraw. That is really popular right now for maybe generating architecture diagrams or having interactive diagrams. If you go, go to Quip Code, for example, they have really nice MCP Apps that use Excalidraw to just generate, um, an image visualizing things.

**[09:14](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=554s)** Figma is another, uh, company that's using MCP Apps. I couldn't find a picture of [laughs] a nice Figma MCP App rendered, but generally speaking, they have, uh, components that you can generate on the fly with MCP Apps.

**[09:29](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=569s)** So I think that's all I'm going to cover, and now Liam is going to go ahead and do our live demo.

**[09:35](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=575s)** Yeah, nice one. Thank you. So everybody put their hand up when Marlene asked who's using MCP or who knows what MCP is. Who's using MCP Apps already?

**[09:46](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=586s)** Okay, there's like... All right, perfect. Uh, shout out at the back if you can't see this. Um, but essentially an MCP App is gonna allow us to really interact or stay within one context, such as VS Code.

**[09:57](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=597s)** So the way that I do this is I actually borrowed, "borrowed" a skill which is on the Model Context Protocol repository online, so it's from Anthropic. I edited it a little bit, and I ran it through GitHub Copilot CLI.

**[10:09](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=609s)** That allows me to spit out a number of different MCP Apps. So in this repository here, I've got a FlameGraph one. That's the one we're gonna be showing today.

**[10:17](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=617s)** Uh, but I've got a Markdown viewer, flight status, um, color picker, et cetera. Just the gen- generic ones that you just go through when you're starting to build these projects.

**[10:25](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=625s)** So starting with this, uh, readme, you can see that there is three main parts to an MCP App. You've got the tool, which is the LLM itself, and the host, i.e.

**[10:34](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=634s)** at the moment, VS Code. You've got the resource, which is then the bundled HTML, HTML UI, which we're gonna be putting together. That could be in React, that could be in Vue, whatever, however you wanna render your UI.

**[10:45](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=645s)** Uh, and then you've got the link between the two. So the host and the MCP itself or the server are going to recognize there's a link between having the actual data response and a UI being available to render.

**[10:58](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=658s)** So there's a good ways you can do this. Like I said, you've got React, you've got Vanilla JS, you've got Vue, Svelte, et cetera. So you can just go through this whole skill.

**[11:04](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=664s)** This is gonna basically tell Copilot CLI or Claude or whatever AI tool that you're using how to run this or what to do when it comes to running this skill.

**[11:12](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=672s)** Uh, it's gonna set it up in a certain way, uh, and it's going to tell you exactly how to run it as well and how it should be run with code examples, such as handlers, tool visibility.

**[11:22](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=682s)** Um, so whether it's just the model that can call the application, whether it's the model and the app, or whether it's just the app. So that's who invokes the tool at any given point.

**[11:31](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=691s)** So for this example, I'm gonna be using a Go file. I'm a Go engineer. I write a lot of Go code. But all that I really care about in here is a bubble sort algorithm, so just comparing an array of values together.

**[11:41](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=701s)** Pretty standard in any coding interview. Uh, and then we've got the Fibonacci sequence as well, so N plus one. This is like big O, so essentially just adding to the next one before it.

**[11:51](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=711s)** What I'm doing there is I'm gonna use an MCP server to profile the application code over five seconds to see where's the time being spent most in this application.

**[12:00](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=720s)** As any profiling would do, this is using, uh, Go pprof, so the underlying profiler that you get in Go. But essentially, the MCP server is running on localhost.

**[12:09](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=729s)** This is the entry point in here. It's just a server that I'm running locally. That then calls out to the server TypeScript. This is all written in TypeScript, uh, as per the skill that was, uh, enabled.

**[12:21](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=741s)** Of this entire file, this is the one that really matters the most, where the MCP is going to bundle up my Go program, run it, profile it, and spit out some data.

**[12:30](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=750s)** And it's at that point that the UI is then linked to the MCP server itself to render the front end. I... Over here, we have the React app, Flame App, which is using hooks in React, and in here we can see that we are going to look at the receiving the tool input.

**[12:47](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=767s)** We've got the results. We've got the, um, uh, where it's spending basically most of its time and the flame graph itself. So who here, who here has used flame graphs or touched them or kind of know?

**[12:58](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=778s)** Basically, it's a very nasty bit of data you get out at the end, and it's all jumbled up. Um, this is a really nice way to profile and see how it's working.

**[13:06](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=786s)** So I'm gonna open up GitHub Copilot and my, make sure my MCP server is running. I have it installed here, and there is one tool for it, so Profile the App.

**[13:15](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=795s)** Hopefully, if I go and ask GitHub Copilot, and it should still be working, it should recognize that it needs to call the tool itself. So we just give this just a moment to run.

**[13:25](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=805s)** There we go. It's noticed I've got the Flame, uh, Flame Graph Profiler installed. Should be using this. Loading the MCP App.

**[13:35](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=815s)** Give it just one second to load. There we go. We can close this. Here, this is what an MCP App is really looking like inside the chat window. So it's rendered out a UI in an iframe.

**[13:46](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=826s)** We can look at the top functions and the summary of how this is running. This can be edited and then run down and sort of massaged as you want to make it fit your chat window.

**[13:55](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=835s)** I know it's pretty big. Uh, but this gives a ge- a general overview of exactly what they're looking like and how you can measure them. Typically, what I would be doing with this data is asking my AI models, uh, is this good?

**[14:06](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=846s)** Is this bad? Where am I spending my time? There's a lot of back and forth. With a UI app that we have inside an iframe, you are just eliminating that.

**[14:13](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=853s)** You're absolutely getting rid of it. You just have it all available to you in here, so you can see where it's spending most of its time in the functions, et cetera, et cetera.

**[14:21](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=861s)** So that's a really good way to use it. Now, I wrote a very rudimentary drawing, which was a little bit better, um, on Marlene's slide here. But essentially what I've done is I said, profile my application.

**[14:32](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=872s)** That has been sent to the LLM model, which has then said, "Oh, I need to call this tool." The MCP server's run, gives me back some JSON data, passed it to the host.

**[14:41](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=881s)** The host has recognized that there's a resource to link, and therefore it has been rendered in an iframe in the chat window. The reason we're doing this in an iframe or why the iframe is the same reason that you put a hamster in a cage, right?

**[14:54](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=894s)** It, you don't let it loose in a room. It's just gonna chew things up. You don't want this application to interact with your VS Code settings, any APIs, anything external, all of that kind of stuff, so you want to keep it all contained inside the chat window.

**[15:06](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=906s)** That's the reason why it's in an iframe. And I believe that is actually at time now. So I guess, Marlene, anything else?

**[15:15](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=915s)** Uh, nope. Uh, we are, Microsoft is here. GitHub has a booth on the fourth floor, on the third floor. So, oh, [laughs]

**[15:25](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=925s)** Adebek, you need to be in the camera. But, uh, GitHub has a booth, uh, available. We also have Microsoft Build this year that's really gonna be focusing on, uh, code, and we'll have a bunch of workshops.

**[15:36](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=936s)** It's gonna be on the 3rd to the 6th, I think, of June. Um, and so we'd invite you to come by either our booth at GitHub or to check out Microsoft Build as well online.

**[15:46](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=946s)** But yeah, thanks for joining us.

**[15:48](https://www.youtube.com/watch?v=_xIwFcnHqp4&t=948s)** Thanks a lot. Thank you. [audience applauds] [upbeat electronic music]
