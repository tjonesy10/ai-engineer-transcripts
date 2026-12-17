---
title: "From Text to Vision to Voice Exploring Multimodality with Open AI: Romain Huet"
video_id: "yJHw33cVeHo"
url: "https://www.youtube.com/watch?v=yJHw33cVeHo"
upload_date: "2024-07-10"
date_precision: "exact"
duration: "23:39"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4133
---

# From Text to Vision to Voice Exploring Multimodality with Open AI: Romain Huet

[Watch on YouTube](https://www.youtube.com/watch?v=yJHw33cVeHo) · uploaded 2024-07-10 · 23:39 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/yJHw33cVeHo-from-text-vision-voice-exploring-multimodality))

## Transcript

**[00:00](https://www.youtube.com/watch?v=yJHw33cVeHo&t=0s)** [upbeat music] Wow. Good afternoon, everyone.

**[00:16](https://www.youtube.com/watch?v=yJHw33cVeHo&t=16s)** Super excited to see you all here today. Such an incredible energy here at the event. I'm Romain. I lead developer experience at OpenAI, and before joining OpenAI, I was also a founder.

**[00:27](https://www.youtube.com/watch?v=yJHw33cVeHo&t=27s)** And like many of you in this room, I actually experienced firsthand the magic of building with the frontier models. Now, I'm working on making sure we offer the most delightful experience for all of you builders in this room.

**[00:39](https://www.youtube.com/watch?v=yJHw33cVeHo&t=39s)** And what I love the most about this role is also showing, uh, the art of the possible with our AI models and technologies. And so, uh, today we're gonna go through a few things, uh, that, uh, that the great capabilities that the OpenAI team has built recently, and we'll show some live demos to really bring them to

**[00:56](https://www.youtube.com/watch?v=yJHw33cVeHo&t=56s)** life. But first, I'd like to start with a quick, um, zoom out on how we've gotten to where we are today.

**[01:05](https://www.youtube.com/watch?v=yJHw33cVeHo&t=65s)** OpenAI is a research company, and we're working on building AGI in a way that benefits all of humanity. And to achieve this mission, we believe in iterative deployment. We really wanna make the technology enter contact with reality as early and often as possible.

**[01:19](https://www.youtube.com/watch?v=yJHw33cVeHo&t=79s)** And for that, a top focus for us at OpenAI is really all of you, like the best builders in the world. We really believe strongly that the best developers and startups are integral to the G in this like AGI mission.

**[01:31](https://www.youtube.com/watch?v=yJHw33cVeHo&t=91s)** You guys are the ones that are gonna build the native AI products in the future. So today, we have three million developers around the world building on the, uh, OpenAI platform, and we are very fortunate, uh, to, to have so much innovation.

**[01:45](https://www.youtube.com/watch?v=yJHw33cVeHo&t=105s)** But I'd like to rewind a little bit and, you know, today outside of this room, when people think of OpenAI, they often think of ChatGPT first because that's become like the, the product that has taken the world by storm a little bit.

**[01:57](https://www.youtube.com/watch?v=yJHw33cVeHo&t=117s)** But the first product was actually not ChatGPT. The first product we put out there was the developer platform. So back in twenty-twenty, at the time, we had GPT-3, and that's when we first started launching it to the public behind an API.

**[02:12](https://www.youtube.com/watch?v=yJHw33cVeHo&t=132s)** Uh, maybe a quick show of hands actually, who in this room have played, uh, with the API at the time of GPT-3 already?

**[02:19](https://www.youtube.com/watch?v=yJHw33cVeHo&t=139s)** Wow. [chuckles] That's like more than half of you. You, you guys are really my crowd here. Uh, that's awesome. And, you know, at the time, we kinda got a taste for what AI would be capable of doing, like basic coding assistance, copy editing, maybe some very simple translation.

**[02:35](https://www.youtube.com/watch?v=yJHw33cVeHo&t=155s)** But to really put things in perspective, at the time, this was the most or one of the most popular use cases on the platform, AI Dungeon. This was like a role-playing game purely based on text, and it kind of was generating open-ended stories, and you could navigate, uh, the world and, you know, at, at each scenery when

**[02:54](https://www.youtube.com/watch?v=yJHw33cVeHo&t=174s)** you were trying to look around, it would generate new text. So that was kind of the state-of-the-art at the time. [chuckles] Obviously, in twenty-twenty-three, GPT-4 changed the game. It completely, um, changed the way we thought about AI.

**[03:06](https://www.youtube.com/watch?v=yJHw33cVeHo&t=186s)** It got better at reasoning. It get more creative, more specific. It could start being better at coding and reasoning about complex problems, and it could use tools also, interpret data, and kind of that dramatically expanded the aperture of the possibilities with the platform.

**[03:23](https://www.youtube.com/watch?v=yJHw33cVeHo&t=203s)** We've had the great fortune of working with many, many developers and companies like integrating GPT-4 in their own apps and services, and this is just one example among many.

**[03:33](https://www.youtube.com/watch?v=yJHw33cVeHo&t=213s)** Uh, Spotify, when they took, um, our models to kind of generate, uh, playlists on the fly based on your music taste and history.

**[03:42](https://www.youtube.com/watch?v=yJHw33cVeHo&t=222s)** But the one thing I wanna highlight today in this talk is that GPT-4 was also the beginning of our multimodality journey. This is the very first time where we introduced like vision capabilities, and suddenly GPT-4 could analyze and interpret data, um, such as images, photos, et cetera, not just purely text.

**[04:01](https://www.youtube.com/watch?v=yJHw33cVeHo&t=241s)** And then with GPT-4 Turbo, for the first time, we brought vision capabilities into the same model right inside so that you can have the exact same model that does the, the two modalities at the same time.

**[04:14](https://www.youtube.com/watch?v=yJHw33cVeHo&t=254s)** And of course, last month, we kinda took a step further with multimodality, and that brings us to GPT-4o. So GPT-4o is our new flagship model that, that can reason across audio, video, and text all in real time.

**[04:29](https://www.youtube.com/watch?v=yJHw33cVeHo&t=269s)** And thanks to its native image and audio capabilities, we really think that you can now build, uh, very natural human-computer interactions in a way that we've never seen before.

**[04:40](https://www.youtube.com/watch?v=yJHw33cVeHo&t=280s)** And so the reason we call it GPT-4o is because O is for omni, omnimodel, if you will. And that mean-- that's because we brought all of these modalities into one single model for you to interact with.

**[04:51](https://www.youtube.com/watch?v=yJHw33cVeHo&t=291s)** And there are like many things that are very unique and interesting about GPT-4o, but I'd like to call out a couple, uh, step function changes here. The first one is that it's really a big step towards like this like, you know, multimodality future with like ultra-fast latency.

**[05:07](https://www.youtube.com/watch?v=yJHw33cVeHo&t=307s)** For the first time, like I'm not sure if many of you have played with ChatGPT with voice mode before or if you've tried to build your own voice assistants, but you kinda had to stitch kinda three models together.

**[05:18](https://www.youtube.com/watch?v=yJHw33cVeHo&t=318s)** First, like Whisper for transcription, then GPT-4 for reasoning, and then ultimately text-to-speech. But of course, that kind of added a loss of context and some latency along the way.

**[05:28](https://www.youtube.com/watch?v=yJHw33cVeHo&t=328s)** Now, we have all of that into a single model. And for all of you developers, what's really exciting too is that for the same kinda state-of-the-art reasoning capabilities that we offer with GPT-4, we also ship massive efficiency improvements, and that means that in turn, we've been able to turn those efficiency, uh, gains back to you.

**[05:48](https://www.youtube.com/watch?v=yJHw33cVeHo&t=348s)** So as a result, um, GPT-4o is twice as fast as GPT-4 Turbo. It's also half the price, and we also increased drastically the rate limits. I ac- I actually have like five X higher rate limits on this slide, but we are kind of like always pushing them higher, and we really wanna live in a world where there's

**[06:05](https://www.youtube.com/watch?v=yJHw33cVeHo&t=365s)** not even any rate limits, so you can build with no limits. But with all that said, I'd like to give you a glimpse into GPT-4o, uh, and so we're gonna switch over to my Mac here.

**[06:17](https://www.youtube.com/watch?v=yJHw33cVeHo&t=377s)** So for this first live demo, I'm gonna bring up, uh, ChatGPT for desktop, and all I have to do is click Option, uh, Space, and I'm gonna bring the voice mode right here.

**[06:30](https://www.youtube.com/watch?v=yJHw33cVeHo&t=390s)** Hey, ChatGPT, how are you?

**[06:31](https://www.youtube.com/watch?v=yJHw33cVeHo&t=391s)** Hey, I'm doing great. Thanks for asking. How about you?

**[06:35](https://www.youtube.com/watch?v=yJHw33cVeHo&t=395s)** I'm great. I'm actually on stage at the AI Engineer World's Fair in San Francisco. Uh, could you greet the audience? We have some amazing developers here in the room.

**[06:44](https://www.youtube.com/watch?v=yJHw33cVeHo&t=404s)** Hey, everyone. It's awesome to be virtually here at the AI Engineer World's Fair in San Francisco. A big shout-out-

**[06:50](https://www.youtube.com/watch?v=yJHw33cVeHo&t=410s)** So, ChatGPT, I, I kinda like how you started, but I really want you to bring the energy. Like, people are very excited here, so make this more alive. And also, don't forget, people are also tuning in from the live stream, so don't forget about them.

**[07:03](https://www.youtube.com/watch?v=yJHw33cVeHo&t=423s)** Hello, San Francisco, and to everyone joining us on the live stream. Welcome to the AI Engineer World's Fair. We've got an incredible lineup and a ton of energy here today.

**[07:17](https://www.youtube.com/watch?v=yJHw33cVeHo&t=437s)** Let's dive into all the exciting tech and innovation.

**[07:21](https://www.youtube.com/watch?v=yJHw33cVeHo&t=441s)** That's much better. Thank you, ChatGPT. I think they really enjoyed that.

**[07:25](https://www.youtube.com/watch?v=yJHw33cVeHo&t=445s)** Here. If you need anything else, just let me know. Hope the event goes fantastically.

**[07:31](https://www.youtube.com/watch?v=yJHw33cVeHo&t=451s)** Yeah, maybe one thing you could do, like, since we have a crowd of the best builders out there, can you whisper one secret that's really precious but has them building the future of their AI-native products?

**[07:41](https://www.youtube.com/watch?v=yJHw33cVeHo&t=461s)** What should they know?

**[07:43](https://www.youtube.com/watch?v=yJHw33cVeHo&t=463s)** All right. Just between us, remember, the key to building great AI-native products is focusing on responsible and ethical AI.

**[07:55](https://www.youtube.com/watch?v=yJHw33cVeHo&t=475s)** Awesome.

**[07:55](https://www.youtube.com/watch?v=yJHw33cVeHo&t=475s)** Transparency and pro- Glad you liked it. Anything else I can-

**[07:58](https://www.youtube.com/watch?v=yJHw33cVeHo&t=478s)** Can you whisper another one, but even lower? Like, very, very, very slow.

**[08:06](https://www.youtube.com/watch?v=yJHw33cVeHo&t=486s)** Sure. Here's one more. It's crucial to keep your AI adaptable and scalable. Technology evolves fast. Your products should too.

**[08:18](https://www.youtube.com/watch?v=yJHw33cVeHo&t=498s)** Cool. So one-- [audience applauding] Thank you. A couple things to call out here, but first of all, like, you can see the latency is pretty im- impressive. Like, it's very much, like, natural in a conversation and, and there's literally no difference with talking to humans.

**[08:35](https://www.youtube.com/watch?v=yJHw33cVeHo&t=515s)** It's almost too fast at times, I would say. Um, the second thing that's really cool is, like, it understands emotion and can generate tones. You know, it could whisper, it could bring the energy, it could be more alive.

**[08:45](https://www.youtube.com/watch?v=yJHw33cVeHo&t=525s)** But also, I can jump back in the conversation at any time. I can interrupt the model and I don't ha- I don't have to wait for the kinda audio output to finish, and that's really cool to have something much more natural, uh, versus what we, what we knew before.

**[08:58](https://www.youtube.com/watch?v=yJHw33cVeHo&t=538s)** So the next thing I'd like to, to show you, of course, we're talking of modalities, so let's bring the second modality. I'd like to turn on camera here.

**[09:07](https://www.youtube.com/watch?v=yJHw33cVeHo&t=547s)** Anytime. Happy to be there.

**[09:09](https://www.youtube.com/watch?v=yJHw33cVeHo&t=549s)** Hey, ChatGPT, can you now see me?

**[09:11](https://www.youtube.com/watch?v=yJHw33cVeHo&t=551s)** Yes, I can see you.

**[09:14](https://www.youtube.com/watch?v=yJHw33cVeHo&t=554s)** Yeah. You know, you don't have to whisper anymore. You can talk normally now.

**[09:18](https://www.youtube.com/watch?v=yJHw33cVeHo&t=558s)** Got it. How's the event going?

**[09:20](https://www.youtube.com/watch?v=yJHw33cVeHo&t=560s)** It's good. Um, do I look good, actually? 'Cause I'm in front of a lot of people here.

**[09:26](https://www.youtube.com/watch?v=yJHw33cVeHo&t=566s)** You look great. Ready for the spotlight.

**[09:29](https://www.youtube.com/watch?v=yJHw33cVeHo&t=569s)** Awesome. Okay, so give me a second. I'm gonna try s- I'm gonna try to draw something for you and, and I'll, I'll, I'll show it to you.

**[09:37](https://www.youtube.com/watch?v=yJHw33cVeHo&t=577s)** Sounds good. I'm curious to see what you come up with.

**[09:43](https://www.youtube.com/watch?v=yJHw33cVeHo&t=583s)** Just give me a few more seconds, you know?

**[09:47](https://www.youtube.com/watch?v=yJHw33cVeHo&t=587s)** Take your time. I'm here whenever you're ready.

**[09:52](https://www.youtube.com/watch?v=yJHw33cVeHo&t=592s)** Luckily, ChatGPT's pretty patient, so that's good.

**[09:55](https://www.youtube.com/watch?v=yJHw33cVeHo&t=595s)** No rush. I'm always here when you're ready to.

**[09:58](https://www.youtube.com/watch?v=yJHw33cVeHo&t=598s)** Okay. So based on what I drew here, can you take a guess at where I am? And also, can you translate what I wrote?

**[10:06](https://www.youtube.com/watch?v=yJHw33cVeHo&t=606s)** Yes. That's the Golden Gate Bridge, so you must be in San Francisco. And you wrote, "Bonjour, développeurs," which means, "Hello, developers," in French.

**[10:18](https://www.youtube.com/watch?v=yJHw33cVeHo&t=618s)** Really cool. All right. Um, [audience applauding] it was a pretty poor bridge-

**[10:23](https://www.youtube.com/watch?v=yJHw33cVeHo&t=623s)** Nailed it

**[10:23](https://www.youtube.com/watch?v=yJHw33cVeHo&t=623s)** ... uh, but ChatGPT is pretty clever. Um, next, I have this book. Can you take a look, ChatGPT? What is this?

**[10:31](https://www.youtube.com/watch?v=yJHw33cVeHo&t=631s)** Yeah. That's Poor Charlie's Almanack by Charlie Munger. It's a collection of his speeches, talks, and life philosophy. Munger is known for his wisdom on investing and decision-making.

**[10:43](https://www.youtube.com/watch?v=yJHw33cVeHo&t=643s)** Yeah. Can you, uh, can you just give me a random number between one and four hundred?

**[10:47](https://www.youtube.com/watch?v=yJHw33cVeHo&t=647s)** Sure. How about one hundred twenty-six?

**[10:51](https://www.youtube.com/watch?v=yJHw33cVeHo&t=651s)** One twenty-six. Here we go. Okay, page one twenty-six. Can you g- re- give me, like, a brief overview of what's happening on this page?

**[10:59](https://www.youtube.com/watch?v=yJHw33cVeHo&t=659s)** It looks like this page talks about Coco Chanel's rule for success. It mentions that Chanel focused on identifying the qualities her customers wanted and made sure to offer them.

**[11:10](https://www.youtube.com/watch?v=yJHw33cVeHo&t=670s)** Essentially, understanding your audience desires is key to success. Would you like a bit more detail from the page?

**[11:17](https://www.youtube.com/watch?v=yJHw33cVeHo&t=677s)** No, I think I'm good. This is pretty amazing. You, you read faster than I could read just one line, so it's pretty amazing. All right. Um, cool. Next, I'd like to show you something else.

**[11:25](https://www.youtube.com/watch?v=yJHw33cVeHo&t=685s)** So instead of camera, I'll go real quick here and, uh, instead of sharing camera, I'll share my screen. So I'm gonna bring up ChatGPT one more time here with audio capabilities.

**[11:35](https://www.youtube.com/watch?v=yJHw33cVeHo&t=695s)** I'm gonna reduce this window a little bit.

**[11:39](https://www.youtube.com/watch?v=yJHw33cVeHo&t=699s)** Can you clarify?

**[11:40](https://www.youtube.com/watch?v=yJHw33cVeHo&t=700s)** Okay, ChatGPT, I'm gonna share my screen with you. Can you see what I see?

**[11:46](https://www.youtube.com/watch?v=yJHw33cVeHo&t=706s)** Yes, I can see your screen. What are we looking at here?

**[11:50](https://www.youtube.com/watch?v=yJHw33cVeHo&t=710s)** Uh, well, I'm bui- I'm currently working on this app. Uh, you know, it's a travel app, and I'd like to make it a little better. Um, but there's one thing that I'm not quite sure about doing, and I'd like your help.

**[12:01](https://www.youtube.com/watch?v=yJHw33cVeHo&t=721s)** So if I go to this tab here, and if I try to put the final touches on it, feels like the responsiveness is not really good. Like, what do you think?

**[12:11](https://www.youtube.com/watch?v=yJHw33cVeHo&t=731s)** I see what you mean. Uh, when you switch to the mobile view, the layout looks a bit cramped and the images seem squished. Have you considered using media queries to adjust the layout for smaller screens?

**[12:22](https://www.youtube.com/watch?v=yJHw33cVeHo&t=742s)** It might help-

**[12:23](https://www.youtube.com/watch?v=yJHw33cVeHo&t=743s)** So let's, let's take a look at the code here. Uh, maybe you could help me. I'm gonna send you first, like, this whole component. Um, I'm gonna copy the code over to you if you can take a look.

**[12:32](https://www.youtube.com/watch?v=yJHw33cVeHo&t=752s)** Uh, can you give me like a one-line overview of what's going on in that one?

**[12:38](https://www.youtube.com/watch?v=yJHw33cVeHo&t=758s)** This code defines a React hook, useAssistant, that manages interactions with an AI assistant. It handles sending and receiving messages, file uploads, and streaming responses from a server using-

**[12:49](https://www.youtube.com/watch?v=yJHw33cVeHo&t=769s)** Okay, cool. I don't think that's where we need to change some stuff. I think it might be over here in the Discover component. What do you think?

**[12:57](https://www.youtube.com/watch?v=yJHw33cVeHo&t=777s)** Yeah, it does look like this is where the layout is being set for those items and descriptions. Um-

**[13:03](https://www.youtube.com/watch?v=yJHw33cVeHo&t=783s)** So I, I'm using Tailwind CSS. Um, what should I do exactly to kinda change it and make it responsive here?

**[13:11](https://www.youtube.com/watch?v=yJHw33cVeHo&t=791s)** You could adjust the grid column attributes on mobile sizes-

**[13:15](https://www.youtube.com/watch?v=yJHw33cVeHo&t=795s)** Okay

**[13:15](https://www.youtube.com/watch?v=yJHw33cVeHo&t=795s)** ... by using mobile grid.

**[13:17](https://www.youtube.com/watch?v=yJHw33cVeHo&t=797s)** What's the, what's the kinda prefix I should use for mobile screens then?

**[13:22](https://www.youtube.com/watch?v=yJHw33cVeHo&t=802s)** You can use the sm: prefix for small screens.

**[13:26](https://www.youtube.com/watch?v=yJHw33cVeHo&t=806s)** Hmm. Okay. Try that.

**[13:30](https://www.youtube.com/watch?v=yJHw33cVeHo&t=810s)** Yeah, give it a try.

**[13:31](https://www.youtube.com/watch?v=yJHw33cVeHo&t=811s)** If I say this, and maybe for, uh, other-- Should that-- Is that looking right? Like medium screen maybe two, and then we keep the three for large screens, something like that?

**[13:41](https://www.youtube.com/watch?v=yJHw33cVeHo&t=821s)** Yeah, that looks good.

**[13:43](https://www.youtube.com/watch?v=yJHw33cVeHo&t=823s)** Okay.

**[13:43](https://www.youtube.com/watch?v=yJHw33cVeHo&t=823s)** Adjusting the column-

**[13:45](https://www.youtube.com/watch?v=yJHw33cVeHo&t=825s)** Oh, take a look now. What do you think?

**[13:49](https://www.youtube.com/watch?v=yJHw33cVeHo&t=829s)** It looks much better.

**[13:51](https://www.youtube.com/watch?v=yJHw33cVeHo&t=831s)** Awesome.

**[13:51](https://www.youtube.com/watch?v=yJHw33cVeHo&t=831s)** The images and layout. Great job solving that. Anything else you wanna tweak?

**[13:59](https://www.youtube.com/watch?v=yJHw33cVeHo&t=839s)** So I really like using ChatGPT on desktop as a coding assistant, but of course, this was a very trivial use case. But what's also even more interesting is when you start reasoning out loud with ChatGPT to build something, but you also tell like, "Hey, actually I'm gonna get Cursor to do it, but what should I prompt Cursor?"

**[14:15](https://www.youtube.com/watch?v=yJHw33cVeHo&t=855s)** And I've done that many times. It's also pretty amazing to see how both of them can interact across modalities. But let's go back to my presentation, please.

**[14:24](https://www.youtube.com/watch?v=yJHw33cVeHo&t=864s)** I'd like to give you a little bit of a sneak peek of what's on our mind. What are we working on next at OpenAI as we think about these modalities and the future of models?

**[14:32](https://www.youtube.com/watch?v=yJHw33cVeHo&t=872s)** So there are four things that we're currently top of-- that are currently top of mind for us, especially for all of you developers building on the platform. The first thing is textual intelligence.

**[14:41](https://www.youtube.com/watch?v=yJHw33cVeHo&t=881s)** Of course, as you can tell, we are extremely excited about modalities, but we also think that increasing textual intelligence is still very key, uh, to unlock the transformational value of AI.

**[14:52](https://www.youtube.com/watch?v=yJHw33cVeHo&t=892s)** And we expect the potential, uh, of LLMs intelligence, that it-- we, we expect that potential to be, like, still very huge in the future. Those models today, they're pretty good, you know.

**[15:03](https://www.youtube.com/watch?v=yJHw33cVeHo&t=903s)** As we can tell, we're, we're building things with them. But at the same time, what's really cool to realize that they-- is that they, they're the dumbest they'll ever be.

**[15:10](https://www.youtube.com/watch?v=yJHw33cVeHo&t=910s)** We'll always have better models coming up. And if you will, like, it's almost like we have first graders working alongside us. They still make mistakes every now and then, but we expect that in a year from now, they might be, like, completely different and unrecognizable from what we have today.

**[15:24](https://www.youtube.com/watch?v=yJHw33cVeHo&t=924s)** They could become master students in the blink of an eye in multiple disciplines, like medical research or scientific reasoning. So we really expect the next frontier model will have such a, a step function change in reasoning improvements again.

**[15:38](https://www.youtube.com/watch?v=yJHw33cVeHo&t=938s)** The second area of focus that we're excited about is, like, faster and cheaper models. And we know that not every use case requires, like, the highest intelligence. Of course, GPT-4's pricing has decreased significantly, uh, eighty percent, in fact, over a year, but we also wanna inc- in- introduce, like, more models over time.

**[15:56](https://www.youtube.com/watch?v=yJHw33cVeHo&t=956s)** So we want these models to be cheaper for you all to build. We want to have models of different sizes. We don't really have timelines to share today, but that's something we're, we're very excited about as well.

**[16:06](https://www.youtube.com/watch?v=yJHw33cVeHo&t=966s)** And finally, we wanna help you run, uh, async workloads. We launched a couple months ago the Batch API, and we're seeing, like, tremendous success already, especially for those modalities.

**[16:15](https://www.youtube.com/watch?v=yJHw33cVeHo&t=975s)** Say you have, like, documents to analyze with vision, with-- or photos or images, all that can be batched for another fifty percent, uh, discount on pricing. Third, we also believe in model customization.

**[16:27](https://www.youtube.com/watch?v=yJHw33cVeHo&t=987s)** We really believe that every company, every organization will have a customized model, and we have, like, a wide range of offering here. I'm sure many of you here have tried our fine-tuning API.

**[16:37](https://www.youtube.com/watch?v=yJHw33cVeHo&t=997s)** It's completely available for, for anyone to build with. But we also assist companies all the way, like Harvey, for instance, uh, a startup that's building a product, uh, for law firms, and they were able to kind of customize GPT-4 entirely on US case law, and they've seen, like, amazing results in doing so.

**[16:56](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1016s)** And last, we'll continue to invest in enabling agents. We're extremely excited about the future of agents, and we shared a little bit about that vision back in November at DevDay.

**[17:05](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1025s)** And agents will be able to perceive and interact with the world using all of these modalities just like human beings. And once again, that's where the multimodality story comes into play.

**[17:15](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1035s)** Imagine an agent being able to kinda coordinate with multiple AI systems but also, uh, securely access your data and, and even, yes, manage your calendar and things like that.

**[17:24](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1044s)** We're, we're very excited about agents. Devin, of course, is an amazing example of what agents can become. Like, Cognition Labs has built this awesome, uh, uh, this aw- awesome, like, uh, software engineer that can code alongside you, but he's able to break down complex task and actually, um, you know, browse the documentation online, submit pull requests, and

**[17:46](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1066s)** so on and so forth. It's really a glimpse into, uh, what we can expect for the future of agents. And with all that, of that, it's no surprise that, in fact, Paul Graham realized, um, a few months ago that, like, often [REDACTED:age], uh, [REDACTED:age] [REDACTED:age], sorry, programmers are often as good, if not better, than [REDACTED:age] programmers, and

**[18:05](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1085s)** that's because they have these amazing AI tools at their fingertips. So with that, I'd like to switch to, uh, another demo to kinda show you this time not ChatGPT, but rather, like, what we can build with these modalities

**[18:20](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1100s)** So in the title of this talk, I did not mention video, but I'm sure most of you have seen Sora, the preview of our kind of diffusion model that's able to generate videos from a very simple, uh, prompt, and this is one of them.

**[18:32](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1112s)** So, uh, in the interest of time, I've already sent this prompt to Sora describing a documentary with a tree frog, very precise on what I'm expecting, and if I click here, this is what came out of Sora. [upbeat music]

**[18:49](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1129s)** It's pretty cool. But next, what I'd like to do is gonna bring this video to life. You know? And, and here what I'm doing is, like, I simply sliced frames out of the video of Sora, and what I'm gonna do next is very simple.

**[19:06](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1146s)** I'm gonna send these six frames over to, um, to GPT-4o with Vision with this prompt, if you're curious, and I'm gonna tell it to narrate what it sees, uh, as if it was a narrator.

**[19:18](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1158s)** So going back here, I'm gonna click Analyze and Narrate. Again, this is all happening in real time, so every single time the story's unique and I'm just discovering it like all of you.

**[19:28](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1168s)** And boom, that's it. So that's what GPT-4o with Vision was able to create based on what it saw in those frames, so it's pretty magical.

**[19:37](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1177s)** But last but not least, I wanted to show you one thing that we also previewed recently, uh, and it's our Voice Engine model. The Voice Engine model is the ability for us to create custom voices based on very short clips.

**[19:51](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1191s)** And of course, we take safety very responsibly, so this is not a model that's broadly available just yet. Uh, but I wanted to give you a sneak peek today of how it works, and also the Voice Engine is what we use internally with actors to bring the voices you know in the API or in ChatGPT.

**[20:09](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1209s)** So here I'm gonna go ahead and show you a quick demo. Hey, so I'm on stage at the, uh, AI Engineer World's Fair. I just, uh, need to record a few sec-seconds of my voice.

**[20:19](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1219s)** I'm super excited to see the audience that's really captivated by these modalities and what we can now build, uh, on the OpenAI platform. All right. Hey, so I'm on stage at the, uh- Sounds, sounds like- ...

**[20:32](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1232s)** AI Engineer World's Fair. I just, uh- Yeah. Sounds like it's perfect. Uh, that's all we need. So now to bring us all, bring us all together here, what I'm gonna do is I'm gonna take this clip, I'm gonna take the script that we just generated, and I'm sending all of it back to, um, the Voice Engine, and

**[20:49](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1249s)** we'll see what happens. [upbeat music] In the heart of the dense, misty forest, a vibrant frog makes its careful way along a moss-covered branch. Its bright green body adorned with- It's pretty cool ...

**[21:02](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1262s)** striking black and yellow patterns stands out amidst the lush foliage. And I can also have it translate in multiple languages, so let's try French. [upbeat music]

**[21:13](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1273s)** And for those who know me, that's actually how I sound when I speak French. [laughs]

**[21:26](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1286s)** Maybe one last one with Japanese. All right.

**[21:47](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1307s)** Um, thank you. Let's go back real quick to the, to the slides. [audience applauding]

**[21:55](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1315s)** And of course, this is one very specific examples of bringing modalities together with, you know, Sora videos, GPT-4o and Vision, the Voice Engine that we have not, uh, released yet.

**[22:06](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1326s)** But I hope this inspires you to see how you can kinda picture the future with these modalities combined together. So to wrap up, we're focused on these four things: textual intelligence to drive it up, uh, making our models faster and, and more affordable so you all can scale.

**[22:21](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1341s)** We're thinking about customizable, uh, models for your needs. And finally, making sure you can build for this multimodal future and agents. And if there's one thing I wanna leave you off with today, it's that our goal is not for you guys to spend more with OpenAI, but our goal is for you to build more with OpenAI.

**[22:39](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1359s)** 'Cause let's remember, we're still in the very early innings of that transition, and it's a fundamental shift in how we think and build software every day, so we really wanna help you in that transition.

**[22:50](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1370s)** We're dedicated to supporting developers, startups. We love feedback, so z- if there's anything we could do better, please come find me after this talk. And, you know, this is really, like, the most exciting time to be building an AI-native company, so we want you to bet on the future of AI, and, and we know that bold builders

**[23:07](https://www.youtube.com/watch?v=yJHw33cVeHo&t=1387s)** like all of you are gonna come up with the future and, and invent it before anyone else. So with that, thank you so much, and we can't wait to see what you're gonna build with those new modalities and reinvent software 2.0. [upbeat music]
