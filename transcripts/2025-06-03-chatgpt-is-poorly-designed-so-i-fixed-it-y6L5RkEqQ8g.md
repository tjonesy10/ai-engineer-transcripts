---
title: "ChatGPT is poorly designed. So I fixed it"
video_id: "y6L5RkEqQ8g"
url: "https://www.youtube.com/watch?v=y6L5RkEqQ8g"
upload_date: "2025-06-03"
date_precision: "exact"
duration: "5:21"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 957
---

# ChatGPT is poorly designed. So I fixed it

[Watch on YouTube](https://www.youtube.com/watch?v=y6L5RkEqQ8g) · uploaded 2025-06-03 · 5:21 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/y6L5RkEqQ8g-chatgpt-is-poorly-designed-so-i-fixed))

## Transcript

**[00:00](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=0s)** ChatGPT is one of the fastest-growing, fastest-growing apps in history. But with hundreds of millions of people using this every day, has no one stopped to ask, "Why is this app so confusing now?" [upbeat music]

**[00:16](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=16s)** Let's demonstrate that with a conversation. I have ChatGPT pulled up, and we actually see two buttons to interact with voice. This is the voice-to-text option, and this is voice-to-voice.

**[00:27](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=27s)** Hey, OpenAI. How's it going?

**[00:30](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=30s)** Hey there. I'm doing great. Thanks for asking. How about you? What's new on your end?

**[00:34](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=34s)** Sounds pretty good, with a little bit of vocal fry. But let's try something a little bit more descriptive. I want you to write a group email just saying I'm super excited for the AI Engineer World's Fair, and I want to meet up for lunch sometime.

**[00:50](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=50s)** Sure thing. How about something like this? "Excited for the AI Engineer World's Fair. Let's meet for lunch. I'm super excited about the upcoming AI Engineer World's Fair."

**[00:59](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=59s)** It does respond with a nicely worded email, but it can only respond through voice. If you want to collaborate on the written email, the best you can do is end the call and look for a voice transcript with the nice formatting at the end.

**[01:13](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=73s)** Ideally, this would be something multimodal with text and voice together, but it really feels like these two apps were built by two different companies. Scott Hanselman called this shipping the org chart, which he explained really well talking about sitting in an EV.

**[01:28](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=88s)** I'm looking at the map, and then I turn, and then I'm looking at the climate thing, and then I'm looking at the speedometer, and they're all different fonts. And then I realized it was three Android tablets chained together, and I could suddenly see the organona- organizational chart of this large international auto company.

**[01:46](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=106s)** And OpenAI is guilty of this as well. You have some whiz kid who ships a technical improvement. It turns out it's exactly what consumers are craving. Marketing's never consulted, and you end up with a science fair full of potential options, like o3, 4o, Xbox 360, One Series S, Pro.

**[02:07](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=127s)** You get the picture. So let's see how to fix it. There's two things I want to change about ChatGPT today: allowing voice and text at the same time and smartly choosing the right model depending on your ask.

**[02:20](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=140s)** And we can do this with off-the-shelf tools. 4o Realtime gives you a live audio chat, and Tool Calls can handle the rest. You can ask it to send a text for longer details, like links and drafts, and maybe a research tool could hand off to a smarter model and come back with an answer.

**[02:39](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=159s)** Let's bring this concept to life. We have our voice button that takes us from our dormant state to voice mode, which works exactly the same, floating orb and all.

**[02:48](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=168s)** You have your mute, your end call, and also a new button for chat. This pulls up a panel that looks like iMessage. It kind of feels like texting a friend while you're on a FaceTime call, with your call controls at the top, a little reminder of what you might have asked if you're looking through history, and then

**[03:05](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=185s)** a text response in case it needs more detail for an email draft. Now, what if we want to ask something that requires more detail? This is something we explore at Warp Terminal, which is a developer tool to write code in any environment.

**[03:19](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=199s)** I have a project pulled up here, and I can ask it for simple things, like undo my last commit. This hands off to a coding agent and decides to help me out by running commands in my terminal.

**[03:30](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=210s)** It can also handle more complex questions, though, like refactor this entire code base to use Flutter instead. It detects that it's complex and decides to write a plan with the reasoning model to make sure the code actually works.

**[03:43](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=223s)** This is a really effective pattern that you can do with some heuristics. If you asked for details and pros and cons, for example, we could hand off to reasoning, tell you how long it's thinking, and hand back a more detailed response.

**[03:56](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=236s)** Now, let's go build it using off-the-shelf APIs. Hey there. How's it going?

**[04:02](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=242s)** Hey there. I'm doing well, thank you. How about you? How's your day going?

**[04:07](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=247s)** Pretty good. I just landed in California. Can you send me a link to a park that I should go visit?

**[04:13](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=253s)** Of course. I'll send you a link to a popular park in California.

**[04:18](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=258s)** Yeah, I've heard about Yosemite. Can you tell me more about its history? Go deep.

**[04:25](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=265s)** Yosemite National Park's history is rich, beginning with its ancient [REDACTED:origin] heritage and leading to its establishment as a national park. Check the chat for more details.

**[04:37](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=277s)** And I'm handling text input just using tool calls. So we have this send chat message tool, where you send details that are easier to explain via text. Didn't even need a system prompt, just added this description, and it was smartly able to send the right stuff with text.

**[04:52](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=292s)** It's honestly amazing how far you can go with very simple prompts these days. And for reasoning models, we have another tool call. This is sending off. Whenever a user wants to go deeper on a topic, you can send some details and then respond back to the model with whatever it needs to say or just dump it straight

**[05:09](https://www.youtube.com/watch?v=y6L5RkEqQ8g&t=309s)** in the client if you're building an app like this. If you want to see the source code, it's available on my GitHub under FixGPT. With that, subscribe and enjoy the rest of the conference.
