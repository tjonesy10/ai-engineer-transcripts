---
title: "Letting AI Interface with your App with MCP — Kent C Dodds"
video_id: "EyZiAp0pelw"
url: "https://www.youtube.com/watch?v=EyZiAp0pelw"
upload_date: "2025-06-03"
date_precision: "exact"
duration: "19:54"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3630
---

# Letting AI Interface with your App with MCP — Kent C Dodds

[Watch on YouTube](https://www.youtube.com/watch?v=EyZiAp0pelw) · uploaded 2025-06-03 · 19:54 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/EyZiAp0pelw-letting-ai-interface-your-app-mcp))

## Transcript

**[00:00](https://www.youtube.com/watch?v=EyZiAp0pelw&t=0s)** Hello, my name is Kent C. Dodds, and I teach people how to build excellent user experiences wherever they are. I've taught people how to build excellent user experiences on the web, and now guess what?

**[00:11](https://www.youtube.com/watch?v=EyZiAp0pelw&t=11s)** We're all moving over to AI because that's where our users are going. And so now I teach people how to build excellent user experiences with EpicAI.pro as my course platform.

**[00:22](https://www.youtube.com/watch?v=EyZiAp0pelw&t=22s)** Go take a look at it. Today, I wanna talk with you about how user interaction is changing, how Model Context Protocol and things like it are, uh, helping make that change possible, and what your role in this is as a product developer or as somebody who's trying to reach users where they want to be.

**[00:42](https://www.youtube.com/watch?v=EyZiAp0pelw&t=42s)** And where they want to be is inside of AI assistants. So let's talk about that. My talk is Letting AI Interf-Interface with your app with MCPs, or Model Context Protocol services.

**[00:55](https://www.youtube.com/watch?v=EyZiAp0pelw&t=55s)** Uh, and normally, when I start my talk, I actually invite people to stand up because... or, or at least get their body moving because our bodies need blood to flow for our brain to operate properly.

**[01:06](https://www.youtube.com/watch?v=EyZiAp0pelw&t=66s)** Um, this is kind of a-an awkward thing to do in a remote setting, so we're not gonna do that. But if you've been just sitting around for a while, I invite you to move your body, stand up if you can, and, uh, get blood flow because your brain does need that.

**[01:19](https://www.youtube.com/watch?v=EyZiAp0pelw&t=79s)** So make sure you're taking care of your body. [laughs] All right, so let's just get right into it. I'm going to show you a video of Tony Stark interacting with his AI assistant, Jarvis.

**[01:29](https://www.youtube.com/watch?v=EyZiAp0pelw&t=89s)** So if you're not familiar with Tony Stark, he's Iron Man, and, um, this is from one of the Iron Man movies. So, um, as we're watching this, I want you to, uh, consider what are the things that Tony is having his AI assistant, Jarvis, do that we are not able to do with the technology that we have

**[01:48](https://www.youtube.com/watch?v=EyZiAp0pelw&t=108s)** right now. And then we'll talk about it once the video is done. Here we go.

**[01:53](https://www.youtube.com/watch?v=EyZiAp0pelw&t=113s)** I've compiled a Mandarin database for you, sir, drawn from SHIELD, FBI, and CIA intercepts. Initiating virtual crime scene reconstruction.

**[02:05](https://www.youtube.com/watch?v=EyZiAp0pelw&t=125s)** Okay. What do we got here? Close.

**[02:08](https://www.youtube.com/watch?v=EyZiAp0pelw&t=128s)** The heat from the blast was in excess of three thousand degrees Celsius. Any subjects within twelve point five yards were vaporized instantly.

**[02:16](https://www.youtube.com/watch?v=EyZiAp0pelw&t=136s)** No bomb parts found in a three-mile radius of the Chinese Theater.

**[02:19](https://www.youtube.com/watch?v=EyZiAp0pelw&t=139s)** No, sir.

**[02:21](https://www.youtube.com/watch?v=EyZiAp0pelw&t=141s)** Any military victims?

**[02:23](https://www.youtube.com/watch?v=EyZiAp0pelw&t=143s)** Not according to public records, sir.

**[02:25](https://www.youtube.com/watch?v=EyZiAp0pelw&t=145s)** Bring up the thermogenic signatures again. Factor in three thousand degrees.

**[02:29](https://www.youtube.com/watch?v=EyZiAp0pelw&t=149s)** The Oracle Cloud has completed analysis. Accessing satellites and plotting the last twelve months of thermogenic occurrences now.

**[02:38](https://www.youtube.com/watch?v=EyZiAp0pelw&t=158s)** Take away everywhere that there's been a Mandarin attack.

**[02:47](https://www.youtube.com/watch?v=EyZiAp0pelw&t=167s)** That's two military guys. You ever been to Tennessee, Jarvis?

**[02:51](https://www.youtube.com/watch?v=EyZiAp0pelw&t=171s)** Creating a flight plan for Tennessee.

**[02:59](https://www.youtube.com/watch?v=EyZiAp0pelw&t=179s)** All right. Well, that's pretty cool. I would, I would like to have a Jarvis like that that can help me. Can you imagine Tony doing all of that research and everything without an AI assistant?

**[03:08](https://www.youtube.com/watch?v=EyZiAp0pelw&t=188s)** Uh, it would take longer. [laughs] Let's just put it that way. So what did Jarvis do? Compiled database, a generated UI on demand, accessed public records, brought up thermogenic signatures.

**[03:19](https://www.youtube.com/watch?v=EyZiAp0pelw&t=199s)** I, I think I know what that is. Uh, and Tony said, "Take away everywhere there's been a Mandarin attack," so, uh, joins across, uh, different datasets, uh, showed related news articles, uh, created a flight plan for Tennessee, and answered the doorbell, or at least showed Tony, um, the...

**[03:35](https://www.youtube.com/watch?v=EyZiAp0pelw&t=215s)** who was at the door with, like, all their... You know, don't go to Tony's house if, if you want your privacy. [laughs] But, uh, yeah, so this is really exciting, uh, exciting stuff, the, to think that, like, we could maybe have some of this.

**[03:48](https://www.youtube.com/watch?v=EyZiAp0pelw&t=228s)** And so the question is, can we? Like, what, what did Jarvis do that we can't do? Okay, so there were actually, uh, a couple of things. It's not just nothing.

**[03:58](https://www.youtube.com/watch?v=EyZiAp0pelw&t=238s)** Uh, we probably, uh, couldn't, uh, uh, create a database based off of feel, uh, FBI and, and CIA, and, uh, SHIELD database stuff, but not for technical reasons. And the holographic stuff, I think we're, we're still working out.

**[04:13](https://www.youtube.com/watch?v=EyZiAp0pelw&t=253s)** Uh, but generating UI, we absolutely can do that, and people do that all the time. Uh, so we have the technology to do this stuff. So my question is, why don't we each have our own Jarvis already?

**[04:25](https://www.youtube.com/watch?v=EyZiAp0pelw&t=265s)** Like, what, what's stopping us? And the, the interesting thing is that we've actually tried this. We've been trying this forever, and it's just not, it's not quite there. And so why is it not quite there?

**[04:37](https://www.youtube.com/watch?v=EyZiAp0pelw&t=277s)** What's, what's holding us back from being able to have Jarvis? Like, isn't that just the most amazing experience? And, and Jarvis isn't just like a... like something that you talk with.

**[04:49](https://www.youtube.com/watch?v=EyZiAp0pelw&t=289s)** You know, you know, if you're in the office with a bunch of other, other people, you probably don't wanna have a talking interface. It's also, like, he uses, uh, typing, and he also uses gestures and, and everything too.

**[04:59](https://www.youtube.com/watch?v=EyZiAp0pelw&t=299s)** And he te-- uh, generates dynamic UIs, and then he can interact with those as well. So, like, it's a really, really awesome user experience. So why don't we have a Jarvis, even though we've been working on it?

**[05:10](https://www.youtube.com/watch?v=EyZiAp0pelw&t=310s)** What, what is holding these different assistants back? And the answer is integrations. It's just really, really hard to build all the integrations for all the possible things. Here are a bunch of logos for things that you might recognize, s-some things that you don't.

**[05:24](https://www.youtube.com/watch?v=EyZiAp0pelw&t=324s)** Some are technical, some are, like, normal people things, and I want to have a robot that can interface with all of them. And, like, here's the, the real kicker: I wanna have a robot that interfaces with everything.

**[05:39](https://www.youtube.com/watch?v=EyZiAp0pelw&t=339s)** And the, uh, challenge of building an integration for every one of those things just means that Google is not going to build an integration for your local city's government website for reserving pavilions at the park, and I want that.

**[05:52](https://www.youtube.com/watch?v=EyZiAp0pelw&t=352s)** I want my robot to be able to do all of those things. And if it can't do everything, then why spend the time wiring everything up together so that it can do some things?

**[06:03](https://www.youtube.com/watch?v=EyZiAp0pelw&t=363s)** And there are some activities that we take or some activities that we do, some things that we do that don't really, um, like don't make it worth it to spend all the time wiring things up.

**[06:16](https://www.youtube.com/watch?v=EyZiAp0pelw&t=376s)** Like, we just don't do it enough. But it would be really cool if there was some standard mechanism for my AI assistant to interface with something that I've never used before and I won't ever use again, but I don't wanna have to like, click around the website and figure it out.

**[06:31](https://www.youtube.com/watch?v=EyZiAp0pelw&t=391s)** I want my LLM to figure that out. And that is what Mo- Model Context Protocol enables for us, is a standard mechanism whereby our AI assistants can communicate with these, uh, various, uh, tools and services.

**[06:47](https://www.youtube.com/watch?v=EyZiAp0pelw&t=407s)** So let's talk a little bit about the history and architecture of MCP, Model Context Protocol, and, and just like tool calling and that sort of thing in general.

**[06:57](https://www.youtube.com/watch?v=EyZiAp0pelw&t=417s)** So phase one, about three years ago, ChatGPT comes out, and, uh, this is a really, really exciting time because it answers our questions. It can... Like, we can say, like, tell it something and ask it something, and it can answer the questions.

**[07:12](https://www.youtube.com/watch?v=EyZiAp0pelw&t=432s)** And maybe the answer isn't always right because it's not intelligent, it's just generating tokens, but like lots of the times it is, and it's gotten may- way better. And so this is really exciting.

**[07:22](https://www.youtube.com/watch?v=EyZiAp0pelw&t=442s)** And what made it so pivotal is the fact, not, not the fact that we had an LLM. We've had LLMs for a long time. What made ChatGPT so awesome is the host application layer around the LLM, ChatGPT itself, not the LLM, but the application around it that brought a good user experience to interfacing with an LLM.

**[07:47](https://www.youtube.com/watch?v=EyZiAp0pelw&t=467s)** And then once that happened, a lot of investment went into LLMs, and they got better, better and better and better, much faster because we started to see a lot of value.

**[07:56](https://www.youtube.com/watch?v=EyZiAp0pelw&t=476s)** The problem was that you would have to provide the context yourself. You'd copy-paste your code and say, "Hey, what's wrong with this? Please refactor it," whatever. And then you'd have to copy and paste its result back into your code base, and then you find out it wasn't working for, uh, some other reason. [laughs]

**[08:11](https://www.youtube.com/watch?v=EyZiAp0pelw&t=491s)** Um, but you're-- there was a lot of context, like manual context, bring it in in the form of text, and then we added images, but, uh, having to manually bring in that stuff and then manually take it out, and then of course, you've got your context window and all that stuff.

**[08:25](https://www.youtube.com/watch?v=EyZiAp0pelw&t=505s)** So it, it couldn't do anything. It could answer questions, but like couldn't do anything, and, uh, managing context ourselves was kind of a pain.

**[08:35](https://www.youtube.com/watch?v=EyZiAp0pelw&t=515s)** So then we get into phase two, where the host application's like, "Hey, I'm like regular code. I, I interface with this LLM. I could tell the LLM, 'Hey, I need you to let me know if you need more context, and I can go get it for you.'" So now we have search engines, and, "Hey, if they want

**[08:50](https://www.youtube.com/watch?v=EyZiAp0pelw&t=530s)** to schedule a, a time to meet with somebody, I have a, a calendar integration," and, uh, "Oh, if you want to summarize your Slack messages or your notifications or something, I have a Slack integration," whatever.

**[09:02](https://www.youtube.com/watch?v=EyZiAp0pelw&t=542s)** So the host application is now enabling it to do stuff. I can tell it, "Hey, do this thing," and now it will do that thing. And, uh, the, the problem here is that you're kind of limited with the, the things that it can do and also the sources where it can get its, um, its context.

**[09:21](https://www.youtube.com/watch?v=EyZiAp0pelw&t=561s)** You're limited by the, uh, developer's time, uh, at OpenAI or Anthropic. How much time do they have to dedicate to building out these integrations? And this is really the same problem that we have with our existing assistants and the existing efforts that we've put into building integrations with all these different services.

**[09:40](https://www.youtube.com/watch?v=EyZiAp0pelw&t=580s)** You're not going to convince OpenAI or Anthropic developers to build an integration for your city government website or anything like that. That's just not going to work. And granted, OpenAI has their, uh, own GPT plugin system, but it's proprietary, and so it's, uh, difficult.

**[09:57](https://www.youtube.com/watch?v=EyZiAp0pelw&t=597s)** Even though ChatGPT has a lot of, uh, buy-in from, uh, the users that you have, um, it's difficult to justify building something special for ChatGPT and then something special for Anthropic and then some- something special for Google and whatever.

**[10:11](https://www.youtube.com/watch?v=EyZiAp0pelw&t=611s)** Uh, it'd be much better if we had some, like, standard mechanism. So yes, it can do stuff, and, and for a lot of people who couldn't get buy-in from the, um, the company to build a built-in integration, they would just build a wrapper, their own host application with their own tools.

**[10:26](https://www.youtube.com/watch?v=EyZiAp0pelw&t=626s)** And the thing is, users don't want to do that. Users want one Jarvis, just one, just one Jarvis that is able to augment itself with any capability in the world, any possible capability.

**[10:39](https://www.youtube.com/watch?v=EyZiAp0pelw&t=639s)** They don't want to have to load up your, uh, LLM wrapper with the context necessary and then grab that context and put it into the next tool and whatever.

**[10:48](https://www.youtube.com/watch?v=EyZiAp0pelw&t=648s)** They want one thing that can interface with all of them. And so, yeah, it can do stuff, but it can't do enough, and that is a big pain, and that's what pushes us into phase three, MCP.

**[11:00](https://www.youtube.com/watch?v=EyZiAp0pelw&t=660s)** Now, with MCP, it can do anything because MCP is a standard protocol that all of the, uh, different assistants support or will very soon support, and, um, now you can build to the MCP spec, and you're usable by any of these AI as- assistants because it's a standard.

**[11:20](https://www.youtube.com/watch?v=EyZiAp0pelw&t=680s)** So we can do anything. The clients aren't quite ready at the time of this recording just yet, but soon they will be, and it's going to be phenomenal. We are just one really good user experience application away from Jarvis for everybody, and that's very exciting.

**[11:37](https://www.youtube.com/watch?v=EyZiAp0pelw&t=697s)** So to expand out on this a little bit, uh, as far as the architecture is concerned, the host application is communicating with the LLM, and the host application tells the LLM what services are available to it, and those services can be dynamically added.

**[11:54](https://www.youtube.com/watch?v=EyZiAp0pelw&t=714s)** Uh, they, uh, can be, um, added and removed. So, like this context can be managed by the host application, and the LLM just knows what's available now and the user's query, and then it can select And the most appropriate tool.

**[12:08](https://www.youtube.com/watch?v=EyZiAp0pelw&t=728s)** The host application, uh, creates a client for every, uh, service that it wants to integra-- in-interface with, and this client is a standard, uh, client, so it doesn't need to have any special, uh, integration with anything.

**[12:20](https://www.youtube.com/watch?v=EyZiAp0pelw&t=740s)** There's a standard interface for this. And then the service provider creates the MCP servers, and, uh, those servers interface with tools, resources, prompts, sampling, uh, like lots of really, uh, cool features on that end of the spectrum.

**[12:35](https://www.youtube.com/watch?v=EyZiAp0pelw&t=755s)** And this is what makes it so great is that the service provider is in control of this stuff. This is the stuff that's gonna be unique to every, uh, service.

**[12:45](https://www.youtube.com/watch?v=EyZiAp0pelw&t=765s)** Uh, everything else like the, the server and the client, that interface, that communication is standard, and that's why this works. That's why it's so cool. This is how, uh, the way I say it is this is how we give Jarvis hands to be able to actually do stuff.

**[12:58](https://www.youtube.com/watch?v=EyZiAp0pelw&t=778s)** It's very exciting. So I wanna show you a little demo of, um, a, a couple of MCP servers that I put together, uh, to kind of explore what's possible here.

**[13:09](https://www.youtube.com/watch?v=EyZiAp0pelw&t=789s)** Like I said, the clients aren't quite ready, so the experience is not the, uh, what the Jarvis experience was, but I, I don't see any reason why we can't get there.

**[13:19](https://www.youtube.com/watch?v=EyZiAp0pelw&t=799s)** So let's get into that. So first, um, I made this, uh, in London, so it's gonna find out my current location here in a second [chuckles]. But, uh, here's the prompt.

**[13:29](https://www.youtube.com/watch?v=EyZiAp0pelw&t=809s)** This is in, in Claude Desktop, whic-which has been configured with my MCP servers, three of them. "Please write a journal entry for me." So one of the MCP servers is a, a journaling, uh, server.

**[13:41](https://www.youtube.com/watch?v=EyZiAp0pelw&t=821s)** Uh, "Here's my email address. About my trip with my daughter, I would like you to derive my location and weather conditions from my device location and make up a creative story with relevant tags.

**[13:50](https://www.youtube.com/watch?v=EyZiAp0pelw&t=830s)** Thanks." So [clears throat] we execute this, and as part of the context, um, it, uh, has an MCP server called Locationator, which will determine the current location. And so with this, I'm going to allow it for this chat.

**[14:05](https://www.youtube.com/watch?v=EyZiAp0pelw&t=845s)** Now, you notice Tony didn't have to approve different tool calls and stuff for Jarvis because Tony has a lot of trust built up with Jarvis. We don't quite have that trust built up yet and-- or that, uh, capability, and so that's why we're not quite there yet, um, and we have to approve every tool call and stuff.

**[14:21](https://www.youtube.com/watch?v=EyZiAp0pelw&t=861s)** But we'll get there eventually once, uh, things get more reliable. So here it gets my current location. That was my location at the London hotel, so don't worry, this isn't my home [laughs].

**[14:31](https://www.youtube.com/watch?v=EyZiAp0pelw&t=871s)** Uh, and then I check the weather. This is from another tool, uh, another server, uh, Get Weather, for getting the current weather at, um, uh, given, uh, coordinates. And now it's gonna run another tool from Epic Me.

**[14:44](https://www.youtube.com/watch?v=EyZiAp0pelw&t=884s)** This is the authenticate tool because I haven't logged in yet. And so I'm going to provide my email address to the Epic Me server. And at the time of, uh, this demo, um, I didn't wanna actually open up my email and, uh, as part of this recording.

**[15:01](https://www.youtube.com/watch?v=EyZiAp0pelw&t=901s)** And so, um, I was just running it locally, and I logged it to the, uh, console. So let me just grab that token, and I provide that auth token.

**[15:10](https://www.youtube.com/watch?v=EyZiAp0pelw&t=910s)** And so now my MCP client has been authen-- or it's going to be authenticated with this validation token. So the MCP server has authentication built in. It's based on OAuth 2.1, and so it's, uh, as secure as anything else that you're using O-O-OAuth with.

**[15:27](https://www.youtube.com/watch?v=EyZiAp0pelw&t=927s)** And, um, my, uh, Jarvis client or, or Claude Desktop has been authenticated so I can perform authenticated tasks, which, uh, one of which is to create a journal entry.

**[15:38](https://www.youtube.com/watch?v=EyZiAp0pelw&t=938s)** Now, of course, the LLM's gonna write the journal entry for me. I didn't wanna take the time to do that, but you could write your own journal entry, uh, of course, and, uh, have it just insert that yourself.

**[15:49](https://www.youtube.com/watch?v=EyZiAp0pelw&t=949s)** And with the right kind of interface, you could, uh, speak your journal entry, and it could format it nicely for you and everything. That's what makes these LLMs so cool, and especially when we're talking about multi- multimodal stuff.

**[16:03](https://www.youtube.com/watch?v=EyZiAp0pelw&t=963s)** So, um, we're going to create a journal entry, um, with that information. Um, my MCP server configured the inputs and things, and now it's going to check, okay, what tags do you have available?

**[16:15](https://www.youtube.com/watch?v=EyZiAp0pelw&t=975s)** Okay, great. So you've got a travel tag. Uh, let's... Or let's create a travel tag because you don't have one for that, and that makes sense for this journal entry.

**[16:23](https://www.youtube.com/watch?v=EyZiAp0pelw&t=983s)** We'll add that, uh, tag to the entry and, uh, and then, like, it continues, uh, in this manner. And here's, uh, another really cool and interesting thing about MCP and the fact that it wor- working with an LLM, um, is I, I can actually ask it, "Hey,

**[16:41](https://www.youtube.com/watch?v=EyZiAp0pelw&t=1001s)** could you show me that journal entry?" And remember, that journal entry, it had a title, and it had contents. Um, but here it's going to, uh, retrieve that journal entry, and then it decides based off of what it retrieves that there's a, a good way to format that that's better than just the JSON format that is provided.

**[16:59](https://www.youtube.com/watch?v=EyZiAp0pelw&t=1019s)** So the server can communicate in a way that makes a lot of sense for the server, um, and then the client can take that as context to display whatever it wants to the user.

**[17:10](https://www.youtube.com/watch?v=EyZiAp0pelw&t=1030s)** Right now, we don't have, um, very many, uh, clients that support any s- mechanism for displaying, like, a dynamic UI or, like, a card or, or something like that, but you can imagine that we could totally do that.

**[17:23](https://www.youtube.com/watch?v=EyZiAp0pelw&t=1043s)** There's nothing stopping us from doing that. And I think it's actually also interesting that it rendered this as kind of markdown with a title and everything too, uh, which I think is pretty cool.

**[17:31](https://www.youtube.com/watch?v=EyZiAp0pelw&t=1051s)** And additionally, uh, I could actually ask it to translate this into any language, and it would do a pretty good job of that too. So maybe the MCP server is, uh, sending responses in English, but you're talking to your LLM in Japanese, and the LLM can convert that English response into Japanese, which I just think is very,

**[17:51](https://www.youtube.com/watch?v=EyZiAp0pelw&t=1071s)** very, uh, cool and interesting. So here now I'm telling it to delete the post and log me out because it's fake. And, um, again, all of the authentication stuff that you would expect, uh, all works here.

**[18:03](https://www.youtube.com/watch?v=EyZiAp0pelw&t=1083s)** The Epic Me MCP server is completely only accessible via, uh, MCP a- and, uh, clients like this. You can't actually access it as a web application. And I think that is the transition that we're going to be experiencing very soon.

**[18:19](https://www.youtube.com/watch?v=EyZiAp0pelw&t=1099s)** Users don't want to use a browser. They don't want to Google and have to figure out the right way to phrase their question. When I was teaching my parents how to Google, um, they just typed out a full-on question, and their results were not very good.

**[18:32](https://www.youtube.com/watch?v=EyZiAp0pelw&t=1112s)** So we had to train them, "No, no, no. You have to write it in this special format, and then you'll find, like, with these keywords and stuff, and then you'll find what you're looking for."

**[18:41](https://www.youtube.com/watch?v=EyZiAp0pelw&t=1121s)** Well, now we're going back to what's more natural. Just speak your question, and the AI will be able to figure out what you're trying to accomplish, and not just what you're trying to search for, but what you're actually trying to do, and it'll actually be able to do that thing for you.

**[18:55](https://www.youtube.com/watch?v=EyZiAp0pelw&t=1135s)** That is what MCP enables, and that's why I'm so excited about it. So just to wrap this up, I've got a bunch of resources for you. There's the specification mo- for Model Context Protocol.

**[19:06](https://www.youtube.com/watch?v=EyZiAp0pelw&t=1146s)** It's very good. You should definitely take a look at that. I am very active on Epic AI, and so you can go check out EpicAI.pro and learn all about not just MCP, but AI in general.

**[19:19](https://www.youtube.com/watch?v=EyZiAp0pelw&t=1159s)** I've got a whole bunch of, uh, posts that you can take a look at, uh, all about, um, the, the future of user interaction and how AI is changing the game for us.

**[19:29](https://www.youtube.com/watch?v=EyZiAp0pelw&t=1169s)** It's very exciting, and I hope that you join me there. I also have workshops and cohorts and things that you can go through, uh, join me on in the, the...

**[19:39](https://www.youtube.com/watch?v=EyZiAp0pelw&t=1179s)** At whatever time you're watching this, there will be, uh, something to, to go and learn there. So go check out EpicAI.pro. With that, I just wanna say you're great.

**[19:49](https://www.youtube.com/watch?v=EyZiAp0pelw&t=1189s)** Thank you so much for watching my talk.
