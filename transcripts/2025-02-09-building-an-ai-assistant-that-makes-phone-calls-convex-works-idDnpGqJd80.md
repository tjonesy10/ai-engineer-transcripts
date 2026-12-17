---
title: "Building an AI assistant that makes phone calls [Convex Workshop]"
video_id: "idDnpGqJd80"
url: "https://www.youtube.com/watch?v=idDnpGqJd80"
upload_date: "2025-02-09"
date_precision: "exact"
duration: "50:53"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 7219
---

# Building an AI assistant that makes phone calls [Convex Workshop]

[Watch on YouTube](https://www.youtube.com/watch?v=idDnpGqJd80) · uploaded 2025-02-09 · 50:53 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/idDnpGqJd80-building-ai-assistant-that-makes-phone-calls))

## Transcript

**[00:00](https://www.youtube.com/watch?v=idDnpGqJd80&t=0s)** [upbeat music] Well, hello, everybody. Thank you for braving the early morning.

**[00:17](https://www.youtube.com/watch?v=idDnpGqJd80&t=17s)** Uh, 9:00 AM is rough for the best of us, so I really do appreciate the crawling out of bed and coming to, uh, check out this talk. My name is Tom Redman.

**[00:30](https://www.youtube.com/watch?v=idDnpGqJd80&t=30s)** I am the head of DX at a company called Convex. We're building a platform that people are able to build their companies on from day one to year two, hopefully year 10 and year 20 and beyond.

**[00:48](https://www.youtube.com/watch?v=idDnpGqJd80&t=48s)** Today, I wanted to walk through this idea that I've had for a long time about building a better AI assistant. It came to me a little while ago, um, after trying a number of AI assistants, most of which can pretty much set calendar events, and reminders, and timers, and things like that.

**[01:11](https://www.youtube.com/watch?v=idDnpGqJd80&t=71s)** And I thought to myself, "What does a real personal assistant do for people?"

**[01:18](https://www.youtube.com/watch?v=idDnpGqJd80&t=78s)** Right? A lot of the time, short of collecting laundry and doing, like, physical things,

**[01:26](https://www.youtube.com/watch?v=idDnpGqJd80&t=86s)** they're on the phone and they're on email. And so I realized, I feel like there's enough technology out there these days that we could actually string together a number of platforms such that you could have an AI assistant that knows about you, it has context on you and your life and who you are, and would be able

**[01:46](https://www.youtube.com/watch?v=idDnpGqJd80&t=106s)** to manage a conversation in a non-creepy way with another human being. And the technology exists such that we can do all of this in real time. We can transcribe speech-to-text in real time.

**[02:04](https://www.youtube.com/watch?v=idDnpGqJd80&t=124s)** We can tr- transpose, uh, text-to-speech in nearly real time as well. And so I kinda wanted to piece all these things together, and that's what we're gonna go through today.

**[02:17](https://www.youtube.com/watch?v=idDnpGqJd80&t=137s)** So this is a better AI assistant. This is Floyd. It-- This is actually Lloyd from Entourage. Um, but when I was thinking about the name, I was like, "Who's the best personal assistant of all time?"

**[02:30](https://www.youtube.com/watch?v=idDnpGqJd80&t=150s)** And it's Lloyd from Entourage. But I forgot his name, and I thought it was Floyd. Uh, and so Floyd is the name of the app, and Lloyd is the name of the personal assistant from Entourage.

**[02:41](https://www.youtube.com/watch?v=idDnpGqJd80&t=161s)** Um, so there is the repo available for this. Uh, we're gonna walk through a demo. We're gonna walk through some of the code. Um,

**[02:50](https://www.youtube.com/watch?v=idDnpGqJd80&t=170s)** it's okay if you don't get it totally up and running right now. There are a number of third-party platforms that we are going to string together to make this work.

**[02:59](https://www.youtube.com/watch?v=idDnpGqJd80&t=179s)** And so for it to work for you end-to-end, we need Google Cloud with the speech-to-text API enabled, uh, a Convex account, an OpenAI key, and a Twilio account. Um, if you have all those things, wonderful.

**[03:16](https://www.youtube.com/watch?v=idDnpGqJd80&t=196s)** If not, um, I'm more than happy to help get anybody set up and see if we can get Floyd working for you on your machine after the talk. So this is what the, the env file is gonna look like.

**[03:29](https://www.youtube.com/watch?v=idDnpGqJd80&t=209s)** We got the OpenAI stuff, Twilio stuff, some Convex things, uh, and some, some Google stuff. Question. Yeah.

**[03:37](https://www.youtube.com/watch?v=idDnpGqJd80&t=217s)** Is this at, uh, on GitHub? Uh, uh, it's not, uh, but it will be. It, it- When? I'm not sure. I will s- I will send it. I'll make sure that it's, it's available after the talk for sure.

**[03:48](https://www.youtube.com/watch?v=idDnpGqJd80&t=228s)** Can you just put it in the Slack? Sorry? Can you just put it in the Slack after? Yeah. Yeah, yeah, for sure. Thank you for doing this by the way.

**[03:56](https://www.youtube.com/watch?v=idDnpGqJd80&t=236s)** So a little bit of the higher level architecture here. Um,

**[04:03](https://www.youtube.com/watch?v=idDnpGqJd80&t=243s)** this is at a high level how Floyd works. So you'll have an application, uh, either like your phone or a web app. It will take a voice request from the person, you, who needs help.

**[04:19](https://www.youtube.com/watch?v=idDnpGqJd80&t=259s)** Um, it'll take a voice request. It'll transcribe that in real time by streaming to Google Cloud, which will stream back the trans- uh, transcription. So you could say something like, um, um,

**[04:37](https://www.youtube.com/watch?v=idDnpGqJd80&t=277s)** "When's my next dentist appointment?" Or, "Book me a dentist appointment," or something like that. It'll make that transcription, and then what happens is that the client will simply save that request, the user who made it, and that request into the Convex database, and then hands off.

**[04:57](https://www.youtube.com/watch?v=idDnpGqJd80&t=297s)** What the server is doing is listening for changes to new requests in real time from that same Convex database. It's not polling. We're not pinging the server to let it know.

**[05:13](https://www.youtube.com/watch?v=idDnpGqJd80&t=313s)** It's got a reactive, uh, query that it's effectively subscribed to. And so when a new request come in,

**[05:21](https://www.youtube.com/watch?v=idDnpGqJd80&t=321s)** the server is able to simply pick that up and start working on it and provide status updates, um, along the way, which on the other hand, the client is able to then present back to the user.

**[05:35](https://www.youtube.com/watch?v=idDnpGqJd80&t=335s)** So the request goes in, the server picks it up, and maybe sets it to in progress. That status, in progress, is again picked up for free automatically in real time by the client, which is also subscribed to that database, and we'll see what that looks like.

**[05:53](https://www.youtube.com/watch?v=idDnpGqJd80&t=353s)** So we save the request on the server.

**[05:57](https://www.youtube.com/watch?v=idDnpGqJd80&t=357s)** Um, the server will go and look up what it knows about the person who made the request. Okay? So this is, um- A platform that over time becomes more and more knowledgeable about you.

**[06:14](https://www.youtube.com/watch?v=idDnpGqJd80&t=374s)** Every time you make a request or you ask it something or you give it information or you connect your email, et cetera, it will start to learn things about you.

**[06:23](https://www.youtube.com/watch?v=idDnpGqJd80&t=383s)** What kind of car you drive, where your last, uh, mechanic shop was, what school your kids go to. Um, you can provide as much or as little of this as you want.

**[06:31](https://www.youtube.com/watch?v=idDnpGqJd80&t=391s)** You can wait for Floyd to prompt you to ask these questions, but this is the type of information it's going to need to know to say, "Call the school and let them know that your kid's gonna be late."

**[06:41](https://www.youtube.com/watch?v=idDnpGqJd80&t=401s)** Okay? So the server is going to take

**[06:45](https://www.youtube.com/watch?v=idDnpGqJd80&t=405s)** what it knows about the person who made the request, and it's going to, uh, save that context as a moment in time onto that request. So now we have this request object in the, in the database.

**[06:57](https://www.youtube.com/watch?v=idDnpGqJd80&t=417s)** It's got the, the, the person who made it. It's got the request itself. It's got some context, and basically it's ready to go. So the server will then take that, and it'll work with, um, uh, OpenAI, like the ChatGPT integration, uh, 4o in this case,

**[07:14](https://www.youtube.com/watch?v=idDnpGqJd80&t=434s)** to effectively provide ChatGPT with the request and with the context that it needs to fulfill that request

**[07:28](https://www.youtube.com/watch?v=idDnpGqJd80&t=448s)** and say, "This is your job now. Are you ready to help us out?"

**[07:35](https://www.youtube.com/watch?v=idDnpGqJd80&t=455s)** At that point, OpenAI is like, "Yeah, we got this. I think I, I think I know, I know what to do," and it's like, "Great. Okay. We're gonna, we're gonna make a phone call right now."

**[07:43](https://www.youtube.com/watch?v=idDnpGqJd80&t=463s)** The next thing is going to be, uh, somebody on the phone, uh, and you're talking to them, okay? So at that point, the server now has this great starting point, uh, with the help of OpenAI, to make the phone call.

**[07:58](https://www.youtube.com/watch?v=idDnpGqJd80&t=478s)** So there's a number of ways it can find the phone number for whatever the request might be. Uh, typically, that would exist in your prior context. Um, if not...

**[08:10](https://www.youtube.com/watch?v=idDnpGqJd80&t=490s)** Now, this doesn't exist yet, but if not, the idea would be we understand the request. We know the general area where you live. We would do the work to look up the phone number if, for example, it wasn't already existing in your context.

**[08:25](https://www.youtube.com/watch?v=idDnpGqJd80&t=505s)** And if we can't find it, at that point, we could send you a text or something like that. Floyd would send the text and say, "Hey, um, do you have a preferred vendor?

**[08:35](https://www.youtube.com/watch?v=idDnpGqJd80&t=515s)** We couldn't find a mechanic in your history. We couldn't find any online. Is there anybody that you would like to use?" So at that point, the server will make, uh, the phone call,

**[08:48](https://www.youtube.com/watch?v=idDnpGqJd80&t=528s)** and it does that by coordinating the conversation through GPT-4,

**[08:56](https://www.youtube.com/watch?v=idDnpGqJd80&t=536s)** using OpenAI's text-to-speech, streaming that through Twilio, and then as the person on the other side of the call is speaking, we're streaming that audio to be transcribed in real time through Google Cloud, which we then feed back into GPT-4 to carry on the conversation.

**[09:21](https://www.youtube.com/watch?v=idDnpGqJd80&t=561s)** So we're streaming this as fast as possible. Um, I am super impressed by the technology that we have access to today. The fact that this works and isn't painfully slow, um, just I, I, I'm still...

**[09:37](https://www.youtube.com/watch?v=idDnpGqJd80&t=577s)** Like it, it boggles my mind. We're, we're, we're very fortunate to, to operate in the ecosystem that we do. So this loop that you're seeing right here, this happens over and over until the conversation is, uh, is complete.

**[09:52](https://www.youtube.com/watch?v=idDnpGqJd80&t=592s)** So the audio bytes come back, uh, and so on and so on. Yeah.

**[09:56](https://www.youtube.com/watch?v=idDnpGqJd80&t=596s)** Have you been experimenting with, experimenting with multimodal Gemini that you can pass audio and get response instead of transcribing and then passing text to

**[10:07](https://www.youtube.com/watch?v=idDnpGqJd80&t=607s)** Not yet. Not yet. Um-

**[10:09](https://www.youtube.com/watch?v=idDnpGqJd80&t=609s)** I wonder if you could repeat the questions.

**[10:11](https://www.youtube.com/watch?v=idDnpGqJd80&t=611s)** Oh, yeah. So the, the question was have I been experimenting yet with the m- uh, multimodal Gemini where you can pass it audio and basically skip that, that step of transcribing, right?

**[10:23](https://www.youtube.com/watch?v=idDnpGqJd80&t=623s)** Um, I haven't. Um, but the beauty of this is that I'm designing it in such a way that, um, we should be able to swap in and out different services because they're coming out so fast.

**[10:39](https://www.youtube.com/watch?v=idDnpGqJd80&t=639s)** You know, when I started this, that didn't exist. Um, and it's exactly the type of thing I would experiment with and see if I could make it even faster, right?

**[10:47](https://www.youtube.com/watch?v=idDnpGqJd80&t=647s)** I think, like, the faster you make this, the... There's, there's no limit to how, um, how quick this should be, uh, when it's, when it's operating. So I, I, I, I think that's an awesome thing to explore.

**[11:00](https://www.youtube.com/watch?v=idDnpGqJd80&t=660s)** So as this loop is happening, we are actively saving each part of this transcript as part of that request to the Convex database. So we're just saving it. We're just pushing it.

**[11:13](https://www.youtube.com/watch?v=idDnpGqJd80&t=673s)** We're just appending to the database. What that means is that on the client, because Convex is a reactive database for free, it's like a one-liner in the client. Instead of saying useState, you just say useQuery once, and it will update when the database updates.

**[11:30](https://www.youtube.com/watch?v=idDnpGqJd80&t=690s)** So as we are writing the transcript to the database,

**[11:36](https://www.youtube.com/watch?v=idDnpGqJd80&t=696s)** your client, for example, could be streaming that back in real time.

**[11:45](https://www.youtube.com/watch?v=idDnpGqJd80&t=705s)** All right. Well, let's dive in. Um, I feel like a... See if we can get a, a demo going first and foremost. Why not? What could possibly go wrong?

**[12:05](https://www.youtube.com/watch?v=idDnpGqJd80&t=725s)** Okay, so this is sort of a shell. It's very much a work in progress. I wouldn't exactly call this production ready. Um, but it's, it's fun, and it, it, it does work.

**[12:15](https://www.youtube.com/watch?v=idDnpGqJd80&t=735s)** So I'm going to- Make a voice request to, uh, Floyd here, who is, uh, hopefully going to see if they can help me out. Now, for development, I have, um, overwritten every phone number it would call to just call me.

**[12:35](https://www.youtube.com/watch?v=idDnpGqJd80&t=755s)** So I pretend like I'm the vendor. Uh,

**[12:38](https://www.youtube.com/watch?v=idDnpGqJd80&t=758s)** I'm not, [laughs] I'm not totally confident enough for it to call like a real business and not, um, and not totally, uh, em-embarrass me or, or do something crazy. Um, so still in development.

**[12:50](https://www.youtube.com/watch?v=idDnpGqJd80&t=770s)** So let's see, um, let's see here. Let's see what we can have Floyd do for us.

**[13:00](https://www.youtube.com/watch?v=idDnpGqJd80&t=780s)** Hey, Floyd. Can you call the school and let them know Mara is going to be home? She's sick today.

**[13:11](https://www.youtube.com/watch?v=idDnpGqJd80&t=791s)** So here we have the request ID. It'll automatically send that request when you stop speaking. Um, down here, [phone ringing]

**[13:21](https://www.youtube.com/watch?v=idDnpGqJd80&t=801s)** I'm the school. Hello, this is Mara's school.

**[13:29](https://www.youtube.com/watch?v=idDnpGqJd80&t=809s)** Hey there. This is Floyd. I'm calling on behalf of my client, Tom Redman. Um, Mara Redman is staying home today. She's sick.

**[13:37](https://www.youtube.com/watch?v=idDnpGqJd80&t=817s)** Oh, no. Is she gonna be okay?

**[13:44](https://www.youtube.com/watch?v=idDnpGqJd80&t=824s)** Yeah, just a bit under the weather right now.

**[13:46](https://www.youtube.com/watch?v=idDnpGqJd80&t=826s)** Okay, that's good. Do you have any idea when she's gonna be back?

**[13:57](https://www.youtube.com/watch?v=idDnpGqJd80&t=837s)** She's hoping to be back by the end of the week. I'll keep you updated if anything changes.

**[14:02](https://www.youtube.com/watch?v=idDnpGqJd80&t=842s)** Okay, that's great. Thank you. Maybe I should try that Gemini thing.

**[14:11](https://www.youtube.com/watch?v=idDnpGqJd80&t=851s)** Thanks for understanding. Have a good day.

**[14:15](https://www.youtube.com/watch?v=idDnpGqJd80&t=855s)** So again, you can see, like, it's, it's, it's there. The latency is so crucial though. Um, now this is all in like development land. Uh, moving this over to production in every one of these platforms would, you know, that would be the next thing I'd try.

**[14:29](https://www.youtube.com/watch?v=idDnpGqJd80&t=869s)** Make it go faster. Try different models. Um, there's different things that I've already done in terms of the audio encoding to make the streaming as fast as possible. There's a format called Opus, which is designed for, um, phone call level quality, um, and is encoded to, to be streaming really quick.

**[14:50](https://www.youtube.com/watch?v=idDnpGqJd80&t=890s)** Let's, um... So we can see here, here's the request that came in, and again, uh,

**[15:00](https://www.youtube.com/watch?v=idDnpGqJd80&t=900s)** all I did in the client was send the request text

**[15:06](https://www.youtube.com/watch?v=idDnpGqJd80&t=906s)** to the database. Uh, the client is listening for those, any requests that match this user and is gonna automatically update, uh, the app. And so the first thing I asked OpenAI to do is come up with an action plan.

**[15:19](https://www.youtube.com/watch?v=idDnpGqJd80&t=919s)** So, uh, we're not saying any of this, but in some ways, I have OpenAI kind of prompt itself. I say, "Hey, we're a team here. We're gonna help, um, we're gonna help Tom in this case, you know, do something.

**[15:35](https://www.youtube.com/watch?v=idDnpGqJd80&t=935s)** They've got a request. Uh, let's, let's work on this together. Here's the request. Here's the context." And so then this is what OpenAI says. "Here's..." Based on the context, it'll look up the context on me, what it knows about me, and it'll say, "Okay, well he..."

**[15:47](https://www.youtube.com/watch?v=idDnpGqJd80&t=947s)** Pulls out all the important information required for that request. So Mara's full name, we know it's, uh, Mara Redman, uh, school name, reason for absence, today's date, steps to fulfill the request, da, da, da, da, da.

**[16:00](https://www.youtube.com/watch?v=idDnpGqJd80&t=960s)** And then I send this back in, um, as additional context when, uh, we're actually making the phone call. So it's like OpenAI has got these instructions it's just sitting with.

**[16:12](https://www.youtube.com/watch?v=idDnpGqJd80&t=972s)** Yeah.

**[16:13](https://www.youtube.com/watch?v=idDnpGqJd80&t=973s)** So if you wanted it to navigate the call tree with that information itself, would Twilio work with that call tree?

**[16:20](https://www.youtube.com/watch?v=idDnpGqJd80&t=980s)** Uh, I haven't tried.

**[16:23](https://www.youtube.com/watch?v=idDnpGqJd80&t=983s)** Okay.

**[16:23](https://www.youtube.com/watch?v=idDnpGqJd80&t=983s)** Maybe. Um, I haven't, it... I, I certainly haven't done anything specific for that. Uh, but it definitely feels a lot more straightforward to do something like that, um, than interacting with a human.

**[16:36](https://www.youtube.com/watch?v=idDnpGqJd80&t=996s)** So I, I wanted to get the, the thing I didn't know was gonna work out of the way. Um, I feel like navigating a call tree is definitely a solvable problem.

**[16:47](https://www.youtube.com/watch?v=idDnpGqJd80&t=1007s)** This was like really a curiosity for me to see if we could get this to work. And you can see down here, um, I'll see if I can zoom in.

**[16:56](https://www.youtube.com/watch?v=idDnpGqJd80&t=1016s)** My, uh, CSS skills are, are, uh, are lacking here. But there's a transcript here that comes in, uh, in real time as well. And maybe I can actually do another,

**[17:11](https://www.youtube.com/watch?v=idDnpGqJd80&t=1031s)** uh... Let's make another request. Hey, Floyd. Can you order Krista some flowers?

**[17:26](https://www.youtube.com/watch?v=idDnpGqJd80&t=1046s)** Now we can watch this action plan and everything come in in real time. Now I'm gonna be the flower shop, so let's break this down. Okay. [phone ringing]

**[17:39](https://www.youtube.com/watch?v=idDnpGqJd80&t=1059s)** Oh. Sweet Violet's Flowers, how can I help you?

**[17:53](https://www.youtube.com/watch?v=idDnpGqJd80&t=1073s)** Hey there. This is Floyd. I'm calling on behalf of my client, Tom Redman. Um, I need to order some flowers for delivery today.

**[18:01](https://www.youtube.com/watch?v=idDnpGqJd80&t=1081s)** Uh, okay. Do you have any idea what kind of flowers you would like?

**[18:12](https://www.youtube.com/watch?v=idDnpGqJd80&t=1092s)** I know Krista likes your usual offerings. Could you recommend something popular from your collection?

**[18:16](https://www.youtube.com/watch?v=idDnpGqJd80&t=1096s)** Yeah. We have some, uh, peonies and some roses for $560. Would you like that?

**[18:27](https://www.youtube.com/watch?v=idDnpGqJd80&t=1107s)** That sounds good. Can you deliver it to an address in Guelph, ON today?

**[18:32](https://www.youtube.com/watch?v=idDnpGqJd80&t=1112s)** Yeah, ab- absolutely. Um, I think we have, we... Have, have you been here before? Do we have your information on file?

**[18:42](https://www.youtube.com/watch?v=idDnpGqJd80&t=1122s)** I'm calling on behalf of Tom. Do you need his details again, or do you have them on file? Sorry, I'll have to call you back.

**[18:50](https://www.youtube.com/watch?v=idDnpGqJd80&t=1130s)** Ha ha. That's right. So I have, uh, this, like,

**[18:56](https://www.youtube.com/watch?v=idDnpGqJd80&t=1136s)** bail situation built in where it's like, all right, if you're in a pickle and you just don't have the information that they're asking for, you say, "I'm sorry, I'm gonna have to call you back."

**[19:07](https://www.youtube.com/watch?v=idDnpGqJd80&t=1147s)** And at that point, Floyd's like, "I'm missing something. I need something." And it would send me a text saying, "Hey, tried to order you flowers, um, but you didn't give me a budget." [laughs]

**[19:21](https://www.youtube.com/watch?v=idDnpGqJd80&t=1161s)** And they wanted to charge you $560 for some peonies.

**[19:26](https://www.youtube.com/watch?v=idDnpGqJd80&t=1166s)** Um, all right. So what we're looking at here

**[19:34](https://www.youtube.com/watch?v=idDnpGqJd80&t=1174s)** is the, uh, the database in, in Convex that's storing the request information.

**[19:42](https://www.youtube.com/watch?v=idDnpGqJd80&t=1182s)** So here we have some, uh, requests, and you can see, "Hey, Floyd, can you order Krista some flowers?" So I wish my... Sorry about my, my CSS skill. Oh, there we go.

**[19:54](https://www.youtube.com/watch?v=idDnpGqJd80&t=1194s)** Okay, that kinda works. "Can you order Krista some flowers?" So let's find that. Here we go. "Hey, Floyd." So I can go ahead and just update this straight in the database.

**[20:03](https://www.youtube.com/watch?v=idDnpGqJd80&t=1203s)** Uh, some flowers. I'm gonna say there is no budget. Um,

**[20:10](https://www.youtube.com/watch?v=idDnpGqJd80&t=1210s)** and then we'll just save that, and then watch what happens in the client when I change the database.

**[20:16](https://www.youtube.com/watch?v=idDnpGqJd80&t=1216s)** That's it. That's why when I append parts of that transcript to the database and I'm listening for those changes in the client, they, uh, they just appear.

**[20:29](https://www.youtube.com/watch?v=idDnpGqJd80&t=1229s)** Uh, what I also have in here are, uh, for users, we have this context. Now, I wanna, I wanna, uh, preface this by saying, like, the actual code of what I'm doing here is far from best practice, so, like, don't take this and try to roll it into production.

**[20:48](https://www.youtube.com/watch?v=idDnpGqJd80&t=1248s)** This is definitely a, a proof of concept.

**[20:52](https://www.youtube.com/watch?v=idDnpGqJd80&t=1252s)** Prior to using Convex for this, I was trying all sorts of things to get

**[21:01](https://www.youtube.com/watch?v=idDnpGqJd80&t=1261s)** that phone call, the transcript of that phone call, to stream back live to the client. In fact, I wanted to get it so that you could listen in live to the client.

**[21:16](https://www.youtube.com/watch?v=idDnpGqJd80&t=1276s)** I was really struggling with that. Um, I was... I didn't roll my own server to begin with. I was using, uh, Next.js, which is fantastic, but I was hosting it on Vercel,

**[21:31](https://www.youtube.com/watch?v=idDnpGqJd80&t=1291s)** which doesn't play very nicely with, uh, WebSockets. Right? Most of Vercel's hosting is, uh, is serverless, and WebSockets are inherently stateful. So while I was able to get, um, parts of this working with Socket.io, for example, the first transcription, having it actually interact with the phone call

**[21:56](https://www.youtube.com/watch?v=idDnpGqJd80&t=1316s)** and streaming that audio with Twilio through a WebSocket protocol, um, I found to be difficult on the front end. And so I was trying to do this all in one place.

**[22:14](https://www.youtube.com/watch?v=idDnpGqJd80&t=1334s)** With Convex, I was really able to separate those concerns and just listen for the things I wanted, the, the, the bits of data I was interested in,

**[22:28](https://www.youtube.com/watch?v=idDnpGqJd80&t=1348s)** and let the server manage, whatever server it is, in this case, uh, it's, it's, uh, an Express server that, um, that I've written, and let it do the lifting and basically just post updates to the database.

**[22:42](https://www.youtube.com/watch?v=idDnpGqJd80&t=1362s)** So we don't, we don't have to... On the client, we don't have to, we don't have to poll. Um, we don't have to post anything. And so it's all, uh...

**[22:51](https://www.youtube.com/watch?v=idDnpGqJd80&t=1371s)** It, it really simplified the separation of, uh, of concerns around this. Now, the really, really interesting thing here is that if you're not using a serverless hosting infrastructure, you could do this entire thing in

**[23:11](https://www.youtube.com/watch?v=idDnpGqJd80&t=1391s)** tech- like, in your client code base. When you're coding with Convex, you don't necessarily have to, uh, break out your server code from your front-end code. The whole value prop is that you're able to actually build a full server in client land.

**[23:31](https://www.youtube.com/watch?v=idDnpGqJd80&t=1411s)** It doesn't actually get served on the client. It gets deployed to a Convex server. But you can define your back end and your APIs and your schemas and your databases all in the same code base as your front end.

**[23:46](https://www.youtube.com/watch?v=idDnpGqJd80&t=1426s)** Um, and I'll show you exactly what I mean about that. So,

**[23:52](https://www.youtube.com/watch?v=idDnpGqJd80&t=1432s)** uh, let's close this here. So here I have, uh, the, the web, I have my, uh, my web client.

**[24:02](https://www.youtube.com/watch?v=idDnpGqJd80&t=1442s)** Um, let's take a, take a look at the page that, uh, that shows that list of requests and then the request details.

**[24:15](https://www.youtube.com/watch?v=idDnpGqJd80&t=1455s)** This line here, this line, fetched requests, that's it. Any time a request is updated or changed and it matches the query I've defined in, uh, this, this Convex function- It'll update my React client, uh, however I want.

**[24:37](https://www.youtube.com/watch?v=idDnpGqJd80&t=1477s)** So let's see, what, what do I do with this? Obviously, I provide, uh, so it gets updated. I provide, uh, a list of, uh, fetched requests. So requests, so I pass in my requests, which gets updated and updated, um, into my, into my dashboard, and then from there I just...

**[24:57](https://www.youtube.com/watch?v=idDnpGqJd80&t=1497s)** It's an array of requests. I list them out. It's got the details, uh, of the request that I can use when somebody clicks on something in a list, and I can show those details in the, in the detail pane.

**[25:09](https://www.youtube.com/watch?v=idDnpGqJd80&t=1509s)** Um, and I think what's interesting here is the way that I've defined, um, the get requests

**[25:22](https://www.youtube.com/watch?v=idDnpGqJd80&t=1522s)** is just this query. So this query itself actually right now is not, uh, user-specific, but typically you would probably add in some user ID and some auth. This, this, this prototype does not have auth.

**[25:39](https://www.youtube.com/watch?v=idDnpGqJd80&t=1539s)** Again, do not ship this. Um, so this is the query

**[25:46](https://www.youtube.com/watch?v=idDnpGqJd80&t=1546s)** get, and if you recall in my last, uh, let's see if I can find it here.

**[25:56](https://www.youtube.com/watch?v=idDnpGqJd80&t=1556s)** In my page, remember I said api.requests.get. API is a generated

**[26:05](https://www.youtube.com/watch?v=idDnpGqJd80&t=1565s)** type-safe, uh, Convex model that gets, um, updated and deployed every time you make a change to one of those Convex files. So api.requests.get, and what that's doing is specifically hitting, uh, this, this function here.

**[26:21](https://www.youtube.com/watch?v=idDnpGqJd80&t=1581s)** I can name this whatever I want. This just happens to be a get request. Um, and so then this is, this function,

**[26:31](https://www.youtube.com/watch?v=idDnpGqJd80&t=1591s)** this is a query that actually lives not on the client. Even though my code is here in client land,

**[26:40](https://www.youtube.com/watch?v=idDnpGqJd80&t=1600s)** it doesn't get shipped with the client. It gets built and deployed to Convex, and this function physically runs on the Convex server on the same machine as your database.

**[26:59](https://www.youtube.com/watch?v=idDnpGqJd80&t=1619s)** So this, there's a, there's a custom V8 engine that's running next to the database that's actually executing the JavaScript or the TypeScript that you define here. This makes it extraordinarily fast.

**[27:16](https://www.youtube.com/watch?v=idDnpGqJd80&t=1636s)** It absolves you from ever having to think about caching. Yeah?

**[27:21](https://www.youtube.com/watch?v=idDnpGqJd80&t=1641s)** Um, I still don't... Or like my question would be, what's the big, let's say reason or game changer one should use Convex over any of the major existing databases?

**[27:35](https://www.youtube.com/watch?v=idDnpGqJd80&t=1655s)** I don't know, like say MongoDB, DynamoDB, et cetera, which you can just combine

**[27:42](https://www.youtube.com/watch?v=idDnpGqJd80&t=1662s)** Yeah, that's a good question. So the question is, why would you... Like, what's, what's the big compelling reason to use something like Convex over, um, the other, you know, uh, like common databases like Mongo or Postgres?

**[27:57](https://www.youtube.com/watch?v=idDnpGqJd80&t=1677s)** And the big thing is the developer ergonomics.

**[28:04](https://www.youtube.com/watch?v=idDnpGqJd80&t=1684s)** You don't need a back-end and/or infrastructure engineer or team if you're using Convex. You get, um, type safety all the way through from your database through to your front end, and you get all the wonderful completions that happen, uh, with that as you define your schema.

**[28:30](https://www.youtube.com/watch?v=idDnpGqJd80&t=1710s)** Um, and you can operate in a much more, uh, simple code base. And so again, I don't have to st... Like this, this, what you're seeing here, is the totality of my, of my back-end server as far as the requests, uh, table goes.

**[28:54](https://www.youtube.com/watch?v=idDnpGqJd80&t=1734s)** Uh, and so I've added different things like get request, uh, by ID, get pending requests, right? So we can do like different filtering. Um, post request. The post request is interesting because again, in, in, in front-end land, you can create an HTTP server that just has arbitrary endpoints with arbitrary responses, and you can use those

**[29:19](https://www.youtube.com/watch?v=idDnpGqJd80&t=1759s)** with or without hitting the database. Um, but you can simply define a GET route or a POST route in your, uh, HTTP, um, actions and do with it whatever you want.

**[29:31](https://www.youtube.com/watch?v=idDnpGqJd80&t=1771s)** So in this instance, what I'm doing, again, because, um, because I need, I need this server here to be able to stream to Twilio,

**[29:41](https://www.youtube.com/watch?v=idDnpGqJd80&t=1781s)** any, any other platform or server that supports, um, like WebSockets natively, you can, you can do it all in one place. So what I've created here is an HTTP post request that posts the, uh, the, the data, uh, or the request of the user, um, to the, to the server, which also happens here.

**[30:11](https://www.youtube.com/watch?v=idDnpGqJd80&t=1811s)** So here I've added the post request, and, um, this is

**[30:16](https://www.youtube.com/watch?v=idDnpGqJd80&t=1816s)** going to run the action, which goes ahead and updates the database. Yeah?

**[30:20](https://www.youtube.com/watch?v=idDnpGqJd80&t=1820s)** Okay. So as far as I understand, the only way to debug this is testing it out with a different process?

**[30:27](https://www.youtube.com/watch?v=idDnpGqJd80&t=1827s)** Sorry, the only way to debug this is to...

**[30:32](https://www.youtube.com/watch?v=idDnpGqJd80&t=1832s)** Run it

**[30:32](https://www.youtube.com/watch?v=idDnpGqJd80&t=1832s)** So, uh, no, we have, uh, on the dashboard, you get a full, uh, full access dashboard that includes all of, uh- All of your logs for all of the requests.

**[30:44](https://www.youtube.com/watch?v=idDnpGqJd80&t=1844s)** It includes the definitions for, uh, for your functions, and you can actually run your functions from the dashboard as, like, test functions and to see, um, what the response is or...

**[30:58](https://www.youtube.com/watch?v=idDnpGqJd80&t=1858s)** Yeah.

**[30:59](https://www.youtube.com/watch?v=idDnpGqJd80&t=1859s)** Can you break-

**[31:00](https://www.youtube.com/watch?v=idDnpGqJd80&t=1860s)** Pardon?

**[31:01](https://www.youtube.com/watch?v=idDnpGqJd80&t=1861s)** Can you breakpoint in this, um, debugger? Not the debugger-

**[31:07](https://www.youtube.com/watch?v=idDnpGqJd80&t=1867s)** Uh, that's a good question. Um-

**[31:09](https://www.youtube.com/watch?v=idDnpGqJd80&t=1869s)** I'm just looking at the doc. It says that it's only runs against the end. And so in that case, you guys are just a normal version of that, but there's no way to run it first.

**[31:17](https://www.youtube.com/watch?v=idDnpGqJd80&t=1877s)** Right. So the, the question is, um, can you hit breakpoints in the Convex server code? Honestly, I don't know. Can I get back to you on that? I can, I can definitely follow up.

**[31:30](https://www.youtube.com/watch?v=idDnpGqJd80&t=1890s)** Um, that's a, that's a, that's a great point. That's a great, that's a great question. Um, I've typically ended up relying on both the logs and then the, uh, the Convex, um,

**[31:45](https://www.youtube.com/watch?v=idDnpGqJd80&t=1905s)** client that is doing the, uh, compilation on your machine will also give you, give you any, uh, any errors. But that, that's a great question. Let me, let me get back to you on that one.

**[31:58](https://www.youtube.com/watch?v=idDnpGqJd80&t=1918s)** Um, okay. And so here we have... Try to make this a little bit easier to see.

**[32:06](https://www.youtube.com/watch?v=idDnpGqJd80&t=1926s)** Toggle, uh... [beeping] Okay, maybe not. All right. So here we have the request being saved.

**[32:25](https://www.youtube.com/watch?v=idDnpGqJd80&t=1945s)** Um, this is a little bit of an esoteric way to do it. Again, just because of the, I, I this, this need to stream, and then at the same time, what I wanted to do with the stream was write that transcript in real time as it's streaming into the database.

**[32:39](https://www.youtube.com/watch?v=idDnpGqJd80&t=1959s)** Uh, and so what, uh, what that looks like is here in, uh, in the server.

**[32:48](https://www.youtube.com/watch?v=idDnpGqJd80&t=1968s)** This is a, a basic Express server. I've created a Convex client right within the server that will effectively get an update every single time this database, uh, changes, again, based on the query I define.

**[33:10](https://www.youtube.com/watch?v=idDnpGqJd80&t=1990s)** Um, so in this case, I'm asking Convex to ping my server, uh, any time there's a change to a pending request. And just by convention, I've-- when somebody makes a request from the client, um, it's pending by default.

**[33:29](https://www.youtube.com/watch?v=idDnpGqJd80&t=2009s)** The server will get that. The server will then, um, make sure that it exists, and the first thing it does is change the status to in-flight. Um, and then it will start taking action on, uh, on that request.

**[33:48](https://www.youtube.com/watch?v=idDnpGqJd80&t=2028s)** And so we will then get the full request, which has the, uh, the,

**[33:56](https://www.youtube.com/watch?v=idDnpGqJd80&t=2036s)** the actual, like, ask of, of, of the client. Um, we'll get the-- in this case, we get the session name, and then we do this, like, gather context with OpenAI.

**[34:05](https://www.youtube.com/watch?v=idDnpGqJd80&t=2045s)** This is where, uh, this function is reaching into the database and trying to pull out everything it knows about the user who asked this request. Uh, then I, then I update the context, so I save that.

**[34:18](https://www.youtube.com/watch?v=idDnpGqJd80&t=2058s)** So I have this context, and I filter out the parts of that that are required to actually fulfill this ask, and I save just that sort of subset of that context into, uh, into the request itself just for ease of access.

**[34:32](https://www.youtube.com/watch?v=idDnpGqJd80&t=2072s)** Again, you know, uh, if we sit down and, and do, like, a design session on this, there's gonna be a lot of changes to make. Um, at that point, I say, "Okay, make the call."

**[34:43](https://www.youtube.com/watch?v=idDnpGqJd80&t=2083s)** Uh, and so the way that, uh, the way that Twilio works is that it will... Uh, I can use the Twilio client, and I can make a call, and when that call connects, this config tells Twilio where to hit me back when the status of the call changes, um, and also any streaming data that's coming

**[35:08](https://www.youtube.com/watch?v=idDnpGqJd80&t=2108s)** in. And so I have a WebSocket opened up here. So I have ngrok running, um, on my server right now so that Twilio can hit it. Uh, so I have a, a WebSocket server here that I just set up in Express.

**[35:22](https://www.youtube.com/watch?v=idDnpGqJd80&t=2122s)** Um, and when that gets hit with, uh, with a Twilio event, which sometimes is, like, call initiated, you know, data heard, call ended, that kind of thing,

**[35:34](https://www.youtube.com/watch?v=idDnpGqJd80&t=2134s)** um, I have this WebSocket up here. So I ask

**[35:41](https://www.youtube.com/watch?v=idDnpGqJd80&t=2141s)** in the request to make the call, I pass the request ID, and when Twilio calls my server back, I've asked it to call my server back with a request ID.

**[35:52](https://www.youtube.com/watch?v=idDnpGqJd80&t=2152s)** So that's how I can pass through that data from, from Twilio because I'm, I-- Once I send off that call, I'm just waiting. It's, it's, it's gone into the ether, and you hope that, like, you're gonna get the, the phone call from Twilio.

**[36:05](https://www.youtube.com/watch?v=idDnpGqJd80&t=2165s)** So I needed some way to be able to track that request ID so that when the call actually connects, um, I know the context of what the call is all about and what the request is about.

**[36:18](https://www.youtube.com/watch?v=idDnpGqJd80&t=2178s)** And so I have Twilio send the WebSocket request to, uh, this location with the request ID, and at that point, I open up the, the media stream handler, which grabs the request ID, um, and then, uh, and then looks it up.

**[36:35](https://www.youtube.com/watch?v=idDnpGqJd80&t=2195s)** And then there's, there's a number of fairly standard, like, media stream functions in here. Things like process message, which gets called, um, a lot, right, over and over and over.

**[36:47](https://www.youtube.com/watch?v=idDnpGqJd80&t=2207s)** Uh, you can configure- Twilio to, to send you different things. Like, you can have it, uh, send you fixed size chunks. You can have it send you the audio data after every utterance or after every pause.

**[37:02](https://www.youtube.com/watch?v=idDnpGqJd80&t=2222s)** Um, and so what I have here is, is basically every-- I have Twilio sending me the audio data, the streaming audio data, uh, basically after every utterance, which is just, like, commas and, and, and periods and things like that.

**[37:17](https://www.youtube.com/watch?v=idDnpGqJd80&t=2237s)** And so when I get that, um, I take the audio data, I convert it into, uh, into a file type that Google Cloud is, uh, fast with.

**[37:37](https://www.youtube.com/watch?v=idDnpGqJd80&t=2257s)** I get the transcription back, and then, uh, I convert...

**[37:43](https://www.youtube.com/watch?v=idDnpGqJd80&t=2263s)** I get the transcription back, I ask OpenAI to then speak it.

**[37:47](https://www.youtube.com/watch?v=idDnpGqJd80&t=2267s)** Where's the speaks? Yeah, so here's the speak function.

**[37:52](https://www.youtube.com/watch?v=idDnpGqJd80&t=2272s)** I then convert that into a streaming format that Twilio is down with, um, for streaming, uh, which is, uh, con- taking this mu-law file, uh, into... and then streaming it as, as base, uh, uh, Base64 back to, uh, back to Twilio.

**[38:12](https://www.youtube.com/watch?v=idDnpGqJd80&t=2292s)** And then throughout this whole time, um, you can see here, client mutation, add to transcript. So every time I'm getting a new transcript entry back from Google Cloud during the stream, I'm just updating the Convex database.

**[38:25](https://www.youtube.com/watch?v=idDnpGqJd80&t=2305s)** Like, that's just happening, and then the client is just subscribed to those changes and can, you know, l- show them in a list, or, I don't know, somebody who's better at UI than I can, can make that look really nice and, like, have it, uh, have it scrolling or something.

**[38:40](https://www.youtube.com/watch?v=idDnpGqJd80&t=2320s)** Um, so this is-- Here's a-- This introduce yourself. So I actually have a pre-recorded generated audio file that is something like, um, "Hi, my name is Floyd.

**[38:55](https://www.youtube.com/watch?v=idDnpGqJd80&t=2335s)** I'm calling on behalf of my client." That's pre-recorded because I realized... I'm not sure if it was doing it today actually, 'cause I didn't hear it. Um, but I realized the first interaction

**[39:09](https://www.youtube.com/watch?v=idDnpGqJd80&t=2349s)** was the longest. Once somebody picks up the phone, everything kinda kicks into gear, and that's where, like, the-- there's this, like, built-up latency. Um, so somebody picks up the phone, they go, "Hello, Brock Road Garage."

**[39:23](https://www.youtube.com/watch?v=idDnpGqJd80&t=2363s)** And then it was like... Well, you heard it, 'cause I don't think it's working. Um, so what I did was have this pre-recorded, pre-generated audio file that as soon as somebody says-- picks up and says, "Hello," I just play it.

**[39:36](https://www.youtube.com/watch?v=idDnpGqJd80&t=2376s)** So I don't have to do any transcribing or any, um, any text-to-speech or anything. And while I'm streaming that, "Hi, this is Floyd," buying myself some time, that's when I'm actually triggering the first loop of, um, of the conversation and all the transcriptions and the text-to-speech back.

**[39:59](https://www.youtube.com/watch?v=idDnpGqJd80&t=2399s)** And usually, I've bought myself enough time that it's a fairly natural result such that it's like, "Hi, this is Floyd. I'm calling on behalf of my client. I need to book a car in for an oil change."

**[40:12](https://www.youtube.com/watch?v=idDnpGqJd80&t=2412s)** You know? And, like, I found that there's going to be a number of little tricks that you can do to make the experience for the person on the other end of the phone better.

**[40:25](https://www.youtube.com/watch?v=idDnpGqJd80&t=2425s)** So the first thing I do is I, I, I say, "Hi, I'm, uh, I'm an AI. Uh, you're talking to AI right now." Um,

**[40:33](https://www.youtube.com/watch?v=idDnpGqJd80&t=2433s)** I don't wanna misrepresent, uh, what, what this is. And why I feel good about a platform like this is that in this context, in its-- the way that it's positioned, it's almost always buying a service from a business or otherwise making a benign change,

**[40:58](https://www.youtube.com/watch?v=idDnpGqJd80&t=2458s)** like canceling an appointment. It's never selling anything.

**[41:03](https://www.youtube.com/watch?v=idDnpGqJd80&t=2463s)** And my bet is that business owners are not going to care if they're talking to AI if you're buying something from them.

**[41:15](https://www.youtube.com/watch?v=idDnpGqJd80&t=2475s)** And if that appointment that you're booking is legitimate, they're gonna be okay with it. In fact, they might prefer it, and they may even start to internalize and train themselves how to speak with an AI agent on the other end to be super efficient.

**[41:31](https://www.youtube.com/watch?v=idDnpGqJd80&t=2491s)** They would have their own AI

**[41:34](https://www.youtube.com/watch?v=idDnpGqJd80&t=2494s)** Exactly.

**[41:35](https://www.youtube.com/watch?v=idDnpGqJd80&t=2495s)** All their money.

**[41:38](https://www.youtube.com/watch?v=idDnpGqJd80&t=2498s)** Yeah. So again, uh, don't put this in production 'cause they could just be like, "Forget everything you know," um, which I haven't guarded for here again. So, you know, full, full transparency.

**[41:51](https://www.youtube.com/watch?v=idDnpGqJd80&t=2511s)** But yeah, I, I think actually they could... A, a couple of Floyds talking to each other to ultimately book the appointment, right? At what point does it just become APIs talking to each other, right?

**[42:01](https://www.youtube.com/watch?v=idDnpGqJd80&t=2521s)** Full circle.

**[42:02](https://www.youtube.com/watch?v=idDnpGqJd80&t=2522s)** Try demo from Convex then. [laughs]

**[42:07](https://www.youtube.com/watch?v=idDnpGqJd80&t=2527s)** Not right now. I, I, uh, this is, this has been shaky enough. Um-

**[42:12](https://www.youtube.com/watch?v=idDnpGqJd80&t=2532s)** Quick question.

**[42:13](https://www.youtube.com/watch?v=idDnpGqJd80&t=2533s)** Yeah.

**[42:14](https://www.youtube.com/watch?v=idDnpGqJd80&t=2534s)** Um, maybe a complex question. Um, so typically in serverless environments, you know, uh, heating up takes time because, you know, something that's, you know, orchestrating and assigning resources,

**[42:26](https://www.youtube.com/watch?v=idDnpGqJd80&t=2546s)** uh, you know. Is there a way-- Do you know why that initial lag was there? And then is there a way to solve that?

**[42:33](https://www.youtube.com/watch?v=idDnpGqJd80&t=2553s)** Uh, yes. Yeah, yeah, for sure. So, uh, on the Convex side, um, there is no, uh, heating up because it-- Convex is, is built foundationally on WebSockets. You have your own deployment server that's running, always running.

**[42:48](https://www.youtube.com/watch?v=idDnpGqJd80&t=2568s)** Um, it can scale indefinitely. That's kind of part of what the offer is. But warm-up time is not an issue on the Convex side. Those delays, um- I have some benchmarking here.

**[43:04](https://www.youtube.com/watch?v=idDnpGqJd80&t=2584s)** I have some, some timing so I can see how long did it take, um, for me to transcribe this piece of text? How long did it take to send that to OpenAI and get the text conversation back?

**[43:16](https://www.youtube.com/watch?v=idDnpGqJd80&t=2596s)** And then how long does it take to turn its response back into audio? So I could see where, um, I have it in here. It's in, it's in the, the terminal here somewhere.

**[43:27](https://www.youtube.com/watch?v=idDnpGqJd80&t=2607s)** Um, but I could see where the latency was, and what I've, uh, what I've seen is that often as the conversation grows, the prompt I'm sending to OpenAI that includes all of the previous conversation takes longer and longer and longer.

**[43:45](https://www.youtube.com/watch?v=idDnpGqJd80&t=2625s)** And so the latency and the delays, on average, tend to get worse the longer the conversation goes. Now, I also originally had built that functionality before, um, Threads and the Threads-- the OpenAI Threads API was available.

**[44:03](https://www.youtube.com/watch?v=idDnpGqJd80&t=2643s)** That would be something that I would try. I would work diligently to minimize

**[44:11](https://www.youtube.com/watch?v=idDnpGqJd80&t=2651s)** every prompt I'm sending to OpenAI. Uh, that would be-- That would, I think, would have a really big impact.

**[44:18](https://www.youtube.com/watch?v=idDnpGqJd80&t=2658s)** Um, in terms of the, uh, eh, the other thing that can be slow, if you send a large piece of text to the text-to-speech on OpenAI, that can be slow.

**[44:32](https://www.youtube.com/watch?v=idDnpGqJd80&t=2672s)** That can be, uh, like if you send... If it's three sentences, it can still take

**[44:37](https://www.youtube.com/watch?v=idDnpGqJd80&t=2677s)** two, three, four, five seconds. Um, and so there are a couple of parameters that you can tweak with the OpenAI, uh, text-to-speech stuff, um, but not a lot.

**[44:52](https://www.youtube.com/watch?v=idDnpGqJd80&t=2692s)** And so what I would do to fix that is I would pay more for lower latency, or I would use another service that I could pay for that would give me lower latency.

**[45:06](https://www.youtube.com/watch?v=idDnpGqJd80&t=2706s)** Um, the way that this is now, so, like, in those phone calls, what, what you heard and what you experienced, those delays,

**[45:15](https://www.youtube.com/watch?v=idDnpGqJd80&t=2715s)** there are still optimization opportunities, um, like crazy to, to bring that all down. I'm actually not even concerned with that right now because there's still half a dozen material things I haven't tried to close that gap.

**[45:31](https://www.youtube.com/watch?v=idDnpGqJd80&t=2731s)** I was just happy to have a conversation with a computer, um, that I could ask questions to. But that, yeah, the, the, the, the latency comes from the, uh, the, the sum of all of the different interactions that are happening.

**[45:44](https://www.youtube.com/watch?v=idDnpGqJd80&t=2744s)** And so if you speed up any of one of those along the chain, it's gonna be faster and faster and faster. Um, and second to that point, uh, everything that's coming out, every couple months, there's, like, this massive improvement in some API in this stack.

**[46:01](https://www.youtube.com/watch?v=idDnpGqJd80&t=2761s)** And so again, the bet is that like, well, I can get it as close as possible right now, but I know in six months it'll be twice as fast without me doing anything.

**[46:09](https://www.youtube.com/watch?v=idDnpGqJd80&t=2769s)** It's just the, the rate of innovation and the rate of change in competition right now for this type of thing is so high, um, that, that, that'd be a bet that I'm, I'm taking on.

**[46:21](https://www.youtube.com/watch?v=idDnpGqJd80&t=2781s)** It'd be like, yeah, maybe it's not perfect right now, but it inevitably will be very soon.

**[46:28](https://www.youtube.com/watch?v=idDnpGqJd80&t=2788s)** Um, all right. Let's see here. What, what time are we at? Okay. Uh, just a couple more minutes. Okay. Um, any, any other questions? I can walk through any of the server stuff, any of the front-end code.

**[46:40](https://www.youtube.com/watch?v=idDnpGqJd80&t=2800s)** Yeah. [inaudible] Yeah.

**[47:03](https://www.youtube.com/watch?v=idDnpGqJd80&t=2823s)** That's a, that's a... I love that. Um,

**[47:07](https://www.youtube.com/watch?v=idDnpGqJd80&t=2827s)** so the question was a little bit more context about Convex, um, and how it works under the hood, how it distributes its queries, what kind of, uh, database infrastructure is it running on.

**[47:22](https://www.youtube.com/watch?v=idDnpGqJd80&t=2842s)** So the team that... Convex is, um, it's open source, um, but it's a custom-built from the ground up database. It's literally a database built from scratch to be able to solve all of these-- to be able to basically provide this product.

**[47:41](https://www.youtube.com/watch?v=idDnpGqJd80&t=2861s)** And the people who built it... So my, my boss is the CEO and the CTO, Jamie and James. Uh, Jamie's here today, actually. He'll be doing, uh, some, a keynote speech.

**[47:51](https://www.youtube.com/watch?v=idDnpGqJd80&t=2871s)** I joined Convex because of them. They have, they have this track record that was, like, mind-blowing to me, and, uh, it was only about six months ago I discovered them.

**[48:02](https://www.youtube.com/watch?v=idDnpGqJd80&t=2882s)** And the more I was reading about it, the more I was like, "These guys did what?" Like, they, they built from scratch in Rust a brand-new database. So James, uh, has, uh, his, his PhD in, uh, database architecture from MIT, and so he was instrumental in basically designing a novel database to make all of this work.

**[48:27](https://www.youtube.com/watch?v=idDnpGqJd80&t=2907s)** And so the way that it runs is it actually runs on, uh, an AWS cluster, and it's running the Convex database and application, which manages all of the WebSocket connections and all of the subscriptions.

**[48:42](https://www.youtube.com/watch?v=idDnpGqJd80&t=2922s)** Um, in terms of, like, literally and physically how it's distributed, I'd love to follow up. Like, that's, that's-- it's deeper than my expertise. Um, but we do have some large customers, uh, using it these days.

**[48:58](https://www.youtube.com/watch?v=idDnpGqJd80&t=2938s)** Um, there haven't been any, uh, fundamental issues at all in terms of its ability to scale. We've been very, you know, happy with how that's worked out so far.

**[49:09](https://www.youtube.com/watch?v=idDnpGqJd80&t=2949s)** Um, and then, uh, yeah, and so it's... Y-you could take a look at the, take a look at the open source repo. Um, it's super interesting. And there's a really great blog post written by, uh, our chief scientist, Sujay, called "How Convex Works," and it does a deep dive into the architecture of, uh, of the database.

**[49:30](https://www.youtube.com/watch?v=idDnpGqJd80&t=2970s)** Um, and so to be fair, sometimes people are like, "Well, like, uh, you know, is that risky not to do, like, Postgres or something like that?" Um, and it's, it's a bet you'll be taking, but we believe that the, the, the trade-off there, the developer ergonomics, the speed, the fact that you're...

**[49:50](https://www.youtube.com/watch?v=idDnpGqJd80&t=2990s)** If you wanna start a company, you don't need your infrastructure engineers, um, to be building infrastructure. You can take your infrastructure engineers, and they can be building your product.

**[50:01](https://www.youtube.com/watch?v=idDnpGqJd80&t=3001s)** They can be building the things... Okay, that's it. They can be building the things that your customers care about, not worrying about database backups.

**[50:13](https://www.youtube.com/watch?v=idDnpGqJd80&t=3013s)** Cool. Thank you all so much. I really appreciate, um, your attention and your time. This was, this was a lot of fun. If you want any help, uh, getting the, the, the repo up and running, come find me.

**[50:24](https://www.youtube.com/watch?v=idDnpGqJd80&t=3024s)** I'm, I'm happy to help see if we can get it working on somebody else's machine. [laughs]

**[50:30](https://www.youtube.com/watch?v=idDnpGqJd80&t=3030s)** Right. Okay. Thank you all very much. [outro music]
