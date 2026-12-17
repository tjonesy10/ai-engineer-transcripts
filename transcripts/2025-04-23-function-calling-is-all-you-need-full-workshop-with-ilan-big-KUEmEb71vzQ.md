---
title: "Function Calling is All You Need — Full Workshop, with Ilan Bigio of OpenAI"
video_id: "KUEmEb71vzQ"
url: "https://www.youtube.com/watch?v=KUEmEb71vzQ"
upload_date: "2025-04-23"
date_precision: "exact"
duration: "1:42:54"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 14270
---

# Function Calling is All You Need — Full Workshop, with Ilan Bigio of OpenAI

[Watch on YouTube](https://www.youtube.com/watch?v=KUEmEb71vzQ) · uploaded 2025-04-23 · 1:42:54 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/KUEmEb71vzQ-function-calling-is-all-you-need))

## Transcript

**[00:00](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=0s)** Cool. Okay, let's get on with it. So hi, everyone. My name is Ilan. Uh, I'm on the developer experience team at OpenAI. Um, unfortunately, I can't be there in person, as much as I would love to.

**[00:12](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=12s)** I'm in a wedding in Costa Rica, um, which is happening later today, so I just wanted to take this opportunity to just talk through, um, one of my favorite concepts in maybe all of, like, AI and language models.

**[00:25](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=25s)** So, uh, title of this talk is Function Calling is All You Need. It's a talk workshop. There's gonna be, um, a lot of coding. Please save your questions... No, I'm kidding.

**[00:34](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=34s)** Like, just interrupt at any point. Uh, we have a Slack, send them here. Um, yeah, just send them at any point. Uh, and if you wanna, like, unmute yourself and, or raise your hand, I'll call you off, like, as we go.

**[00:46](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=46s)** The idea is to keep this super, super dynamic, um, since we have a bit of time. Um, I'll be fielding a lot of, like, questions and requests and then trying to be coding as much as possible.

**[00:57](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=57s)** So yeah, this talk is gonna be some lecturing, uh, a lot of coding from scratch, and then some debugging, hopefully not a lot. Uh, so this is a little bit of what the, uh, workshop is gonna look like.

**[01:09](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=69s)** We're gonna go over a little brief history of the toolformers, of, of, I'm sorry, of function calling, um, then do a little crash course on function calling, um, talk about just agents, how they're just loops, how RAG workflows and more are just function calls, delegation, and asynchrony, couple random things I've found, and then we are gonna do

**[01:28](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=88s)** a Q&A. Um, if you just wanna see, like, the meat of it, this is pretty much it. We're gonna do, like, this is everything I wanna talk about, uh, and everything that we're gonna implement, so this is, uh, just a little bit upfront.

**[01:45](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=105s)** Great. So a little history. Um, if we look at the abstractions and sort of patterns that we managed to do with language models, it started as text completion, right?

**[01:55](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=115s)** Like, the original GPT, uh, and the GPT-2 and the GPT-3 were all just base models, where you gave them some, some input text, um, and then they would just continue the sentence.

**[02:05](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=125s)** Um, this was, at the time, really, really, like, interesting. This was the first time we were able to do, like, very, like, uh, English-sounding, like, real-sounding language. Um, but getting it to follow instructions was pretty hard.

**[02:16](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=136s)** So if any of you were testing this back then, you might remember how setting up a chatbot was, um, non-trivial, right? You had to, like, get it to answer questions, but if you just say, like, you know, "What is the best way to, uh, get to the, like, park?"

**[02:31](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=151s)** or something, it would continue, like, like, "What is the best way to get to the park? Um, that is what Sally said yesterday," right? And you wouldn't actually get a, a response.

**[02:41](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=161s)** Um, so you had to, like, structure it in a way where you would say, like, "This is a question. This is the answer." Question, answer, few shot, and then give it.

**[02:48](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=168s)** Um, then they introduced, uh, I think this was actually us, we introduced, uh, function ca- um, instruction following with, uh, InstructGPT. Now you could give it some input, uh, and it would actually do what you're asking as opposed to just completing.

**[03:01](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=181s)** Um, finally, we started to introduce this notion of, like, users and assistants and roles, um, and this was all, all done through, through post-training, where you actually gain these personas.

**[03:11](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=191s)** Um, and then finally, uh, we, we eventually landed on this, like, you can give it additional tools, um, in order to do, like, external, um, any, like, interact with external states.

**[03:22](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=202s)** So this is what the previous playground used to look like. But as you can see, there's no chat. This is just, like, a window, and it'll complete. Now, looking over at, like, the original papers, which was pretty interesting, um, one of the first times that we actually started to do this, like, function calling was through this WebGPT,

**[03:41](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=221s)** um, which was this, uh, version of GPT-3 that we trained to be able to-

**[03:45](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=225s)** Okay, um, Ilan, I have to cut in here a little bit. We got the Zoom working. Yay. [laughs]

**[03:51](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=231s)** Sweet.

**[03:52](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=232s)** Um, all right. We're gonna cut over in the audio, so can everyone hear Ilan when he speaks? Uh, Ilan, say something.

**[03:58](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=238s)** Hello. Hi, everyone. Hello, hello. How's it going?

**[04:05](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=245s)** Okay, so, so we're gonna cut over a little bit in terms of, like, um, people having their own personal audio situation going on. So if you mute your machine, you should be able to hear it on the room, uh, audio, whatever you wanna do.

**[04:19](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=259s)** But you can also obviously connect. But, uh, yeah, now we have him on the big screen.

**[04:24](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=264s)** Sweet.

**[04:24](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=264s)** So okay, yeah. Uh, let's, let's keep going for a bit. I'll, I'll cut in again if there's audio issues. [laughs]

**[04:29](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=269s)** Sounds great.

**[04:29](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=269s)** Or maybe you wanna say some test words. [laughs]

**[04:32](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=272s)** Uh, you're all great.

**[04:33](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=273s)** Okay.

**[04:33](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=273s)** Thank you for coming.

**[04:35](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=275s)** Can we bump up the audio? Where is the guy? [laughs]

**[04:43](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=283s)** I think it's not a conference if you don't have AV issues.

**[04:46](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=286s)** Okay. Uh, it's, it's still too soft. We can't, we can't hear you. Um, I'm gonna try and bump up the audio. I'm so sorry. [laughs]

**[04:53](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=293s)** I'll put up a more interesting slide in the meantime. You guys can look at this while we figure this out.

**[04:58](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=298s)** Where's, where's the fucking video guys? Hey, um, Ilan.

**[05:22](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=322s)** So anybody got, uh, good jokes? Maybe.

**[05:30](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=330s)** I always ask OpenAI for my jokes.

**[05:33](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=333s)** It's always the same one. [laughs] I think it's, uh, what was it? Why did the...

**[05:41](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=341s)** No, I had it, I had it here. Wait, wait, wait, wait, wait, wait. There we go.

**[05:45](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=345s)** I don't trust-

**[05:45](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=345s)** Why can't you trust an atom?

**[05:47](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=347s)** Yes.

**[05:47](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=347s)** Yeah, because they make up everything. [laughs] These are all real, by the way. And for, for those who, like, have a keen eye, the first one is, like, actually from the GPT-2 paper.

**[05:57](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=357s)** Um, we, like, gave the model- This, like, description of, like, unicorns in the Andes Mountains, and that was, like, the big, like, first time that it was, like, doing multi-paragraph completion, like continuations that referenced earlier parts of the conversation.

**[06:16](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=376s)** It's cool stuff. It's cool history. Can you guys hear me? [laughs]

**[06:22](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=382s)** I feel like some people are having a great time.

**[06:24](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=384s)** Yes, we can.

**[06:25](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=385s)** Some people don't know what's going on. Can, like ... I don't know. Am I good to k- keep going, or should I keep waiting?

**[06:31](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=391s)** Uh, I think, I think you're good.

**[06:33](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=393s)** Okay. Great. Great, great. I do think this is the vibe of the whole talk, by the way. Th- there's n- it doesn't get more structured from here. Um, okay, so as I was saying, uh, we did, like, this WebGPT paper.

**[06:46](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=406s)** Um, essentially we trained a GPT-3 version of the model, uh, or, like a GPT-3 model to be able to use the, like, this very specific set of functions, um, to do web search, and this was, like, back in 2021, so really we had, like, WebGPT a long time ago.

**[07:01](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=421s)** Um, but this is, like, one of the first times or maybe the first time that, like, we were having, like ... It's not just generating text, but it's generating actions, and then we're parsing those actions and then introducing it back into context so it can use the responses itself.

**[07:14](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=434s)** Um, and how we trained it, there, um, there, there's, like, these, these, like, you know, clever ways of, like, we, we essentially gave people, uh, an interface and let them do the searching.

**[07:25](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=445s)** Um, and then I think we took it, like, Reddit, um, yeah, explain like I'm [REDACTED:age], um, and then just, like, had people complete tasks, and they could use these commands.

**[07:35](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=455s)** And so we taught the model, and this was GPT-3, right, um, how to essentially imitate users' behavior and then produce responses that were preferred. Um, and, and this was pretty cool.

**[07:45](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=465s)** Like, this is how you, you, we, like, start to saw, um, to see, like, this, uh, this use of, like, structured, like, actions essentially. So but this was very specific, right?

**[07:55](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=475s)** We were training, like, very specific, um, tools. So then you might be familiar with this paper. This was from Meta at the time, um, where they essentially had a way to teach the models how to use any tools.

**[08:09](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=489s)** Um, and they taught, uh, like, they, they used a few tools. I think it was, like, QA, calculator, um, what was this? Like, translation. Um, couple other, couple other tools.

**[08:20](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=500s)** But, um, it was actually a pretty clever way where they, like, looked at the log probs at each spot to, like, see where it was, like, best suited to, like, retroactively put in a function call given some, like, completion.

**[08:34](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=514s)** Um, so here we can see a few examples. Like, um, essentially it's like if you have a calculator call, if you insert a calculator call that, like, you know, it'll, it'll insert the, um, the actual call to the calculator, which then, you know, you're pretty familiar at this point, will get the answer.

**[08:51](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=531s)** If you insert it in the right spot in the sentence, it actually reduces the perplexity of the sentence. Um, and so they didn't actually have a lot of human labeled examples, or I think it was just a few, but it was, uh, really cool because it was this way of, like, um, it could learn to use, uh,

**[09:08](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=548s)** any of these tools through this, like, crazy, like, log probs technique. Um, and it was, uh, I was pretty excited when I saw this paper. Now, this is, like, how it learns to use any of these tools.

**[09:21](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=561s)** Um, but then finally, uh, in June of 2023, O- uh, OpenAI launched just general function calling, where we essentially, like, pre-trained it to be able to use these tools, or act- actually post-trained it to be able to use, uh, tools.

**[09:32](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=572s)** So now you don't actually have to, like, give it ... Like, you can give it examples, but, uh, we just showed it, like, this, like, syntax in with functions that we still use today, and it's just able to call functions.

**[09:43](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=583s)** So this is a brief history of, of function calling. Um, and my, I guess, my argument is this is really most of what you need for all the exciting stuff that's happening today.

**[09:55](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=595s)** Um, there's, there's obviously, like, additional, like, systems you can use and, like, um, more post-training you can do, but fundamentally, like, functions are so, so, so powerful, and we're gonna look at a few cases today.

**[10:07](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=607s)** Um, I'm gonna try to keep an eye on questions, but, um,

**[10:13](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=613s)** yeah. Okay.

**[10:15](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=615s)** I think you're good so far.

**[10:17](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=617s)** Cool, cool. So let's do a super quick crash course on function calling. Uh, two main purposes, and I'm ripping a lot of this from the docs. So, um, either fetching data, right?

**[10:28](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=628s)** Reading APIs, retrieval, memory, or taking action. Any APIs you can use to write. Managing application state, which is actually pretty overloaded. That can be, like, UI, front end, back end, whatever you want.

**[10:39](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=639s)** And then workflow actions, which is, um, any, like, multi-step processes or even, like, meta actions, like switching its own prompt, or, like, loading in different tools, or, like, handing off a conversation, right?

**[10:53](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=653s)** Um, so this is a- also a diagram straight from the docs, but, um, I'll quickly brush past this. I'm gonna assume, like, most people have at least seen this, but here it is.

**[11:02](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=662s)** It's, uh, you, you essentially tell the model which functions you, you want it to be able to use. Um, and you also provide, like, whatever the user input is.

**[11:11](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=671s)** Um, the fu- the model tells you what it wants to do with that function, but it doesn't actually do it. This is one of the, like, a big sticking point of function calling.

**[11:18](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=678s)** It doesn't actually use the function itself. It tells you, like, it tells you the intent of what it wants to do with the function. You are then responsible for parsing that, executing the code, doing whatever you want with it, and then providing the result back to the model.

**[11:32](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=692s)** And then the model can use that respo- like, result in a, in the generation. Uh, take a look at a quick question here.

**[11:40](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=700s)** Oh, no. It's just, it's just winks. Okay.

**[11:44](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=704s)** Cool. Um, these are just a few, uh, best practices. This is all taken from the docs as well. Um, you wanna write clear functions. An important one is you gotta apply software engineering best practices when you write these functions.

**[11:56](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=716s)** So, um, you know what? Maybe I'll pull up the docs for this.

**[12:00](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=720s)** Um- So this is a lot of big text, but essentially, um,

**[12:11](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=731s)** th- this is a lot of value here. I tried to pack as much, like, useful information here as, as I could, so I'm gonna quickly go over it, right?

**[12:17](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=737s)** Um, you gotta explain the purpose of each parameter, use a system prompt, and include examples. That's, you know, pretty, pretty, like, n- non-controversial. Um, software engineering best practices is a little bit, uh, more interesting, right?

**[12:31](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=751s)** You gotta make functions obvious and intuitive, and they gotta follow the principle of least surprise. Um, like if you give this to a person and they don't know how to use it, then the model might not either, right?

**[12:42](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=762s)** You know, models are getting smarter than us, but still you gotta make it, uh, gotta make it easy. Um, also you gotta use enums and obj- object structure to make sure that, like, you are not letting the model make invalid calls, right?

**[12:55](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=775s)** Um, like here you, you have this like toggle, like, uh, um, function that takes in like two, two Boolean params and like, obviously, like this is pretty wrong, but, um, there's actually many, many more like subtle cases where, um, like the-- you can, like you're letting it represent invalid states.

**[13:17](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=797s)** Um, [laughs] okay. Still no questions. It sucks. Okay. Um, great. And then this is really, uh-

**[13:27](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=807s)** There actually... Sorry, there are a couple of questions in the Slack.

**[13:30](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=810s)** Okay.

**[13:30](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=810s)** If I saw it rather than

**[13:32](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=812s)** I see. I see. Um, here, maybe let me see if I can pull up the Slack.

**[13:41](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=821s)** Okie dokie. Da, da, da, da, da, da, da.

**[13:45](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=825s)** Between functions and tools in my opinion. Hey, Sam. Yes. Um, I, I think we've all been kind of like gravitating toward functions and tools as like the two main ways.

**[13:57](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=837s)** Originally it was just functions. Tools was like later we renamed it. Um, I think now, uh, and the way that I tried to specify it in the docs is functions are like the, like raw function calling, right?

**[14:10](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=850s)** Like you provide an interface and you are responsible for executing the code. Um, tools, and this is sort of how we treat it in our API, is a super set of functions.

**[14:19](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=859s)** Tools include functions, but it also includes things like, um, code interpreter or file search or any of these like, um, like hosted solutions.

**[14:32](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=872s)** I'd say this is not be like end all be all definition, but this is a definition that we've adopted, right? There's like tools which are like hosted tools, uh, including functions and then functions is a subset.

**[14:42](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=882s)** Cool. Maybe we can just jump into it. Um, if people have questions on this, happy to, happy to field them as well, but I kind of wanna get coding.

**[14:50](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=890s)** Okay. Uh, when you start to approach dozens or hundreds of functions, what techniques should we apply in order to effectively tool call?

**[14:58](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=898s)** Permissions is one technique. Okay. Interesting. And then question two, when you require one tool to provide inputs to another, I have seen tools become layered. How should a reasoner hard code?

**[15:08](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=908s)** Great. Okay. These are actually great questions and, um, I think to, to answer them, I might, I might like do a little hack and like, uh, use some existing, uh, code.

**[15:20](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=920s)** I'm gonna use Swarm for a little bit of this, um, because it does some nice function calling. Actually, no. You know what? I'm gonna get to these func- uh, in a second.

**[15:28](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=928s)** Um, let's just go straight into the, uh, and as always, we should start from the docs.

**[15:38](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=938s)** Uh, cool. So-

**[15:40](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=940s)** Uh, so this is where I always step in. Can you zoom in on your screen?

**[15:45](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=945s)** Yeah.

**[15:45](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=945s)** Every single screen page.

**[15:47](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=947s)** Yeah.

**[15:47](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=947s)** Bigger.

**[15:49](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=949s)** Cool.

**[15:51](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=951s)** Yeah. There. Yep.

**[15:54](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=954s)** Sorry.

**[15:54](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=954s)** This is the thing I always do.

**[15:56](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=956s)** Yeah, no, this, this is a good call out. Uh, and then I think the

**[16:02](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=962s)** terminal here should be good. Okay. Sweet. Uh, we have, we have a function. Great. Um, and then ...

**[16:17](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=977s)** And just run it. And we have, uh, the function call right. Now we're not handling it yet. So this is where like I might skip ahead a little bit, um, and start doing some of the like agentic stuff.

**[16:34](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=994s)** But first, uh, first off, uh, we, we gotta have a loop, right? Like, you know, you, you, I can sort of hear myself. Um, I think Sohum. There we go.

**[16:45](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1005s)** Perfect. Okay. So, um, I think the idea here is like,

**[16:51](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1011s)** let's make a very, very, very simple like, uh, input loop. Like let's do, uh, you know, while-

**[16:58](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1018s)** Can you also switch to light mode?

**[17:01](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1021s)** Light mode?

**[17:02](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1022s)** Yeah.

**[17:04](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1024s)** Jesus. Okay.

**[17:05](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1025s)** Yeah.

**[17:06](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1026s)** Sure.

**[17:07](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1027s)** I'm, I'm just very experienced with this. There we go.

**[17:12](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1032s)** What's the least painful? This is good, right? This works?

**[17:18](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1038s)** Yeah.

**[17:20](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1040s)** Ugh, my poor eyes. Um, actually maybe I, I, I can't quite see the room, but show of hands, like who has used or implemented function calling in the past?

**[17:31](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1051s)** And someone's gonna have to gauge this for me.

**[17:37](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1057s)** Okay. It's everyone. Great. I'm gonna skip ahead a little. Um-

**[17:41](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1061s)** There's like 10, 20 people, 20% that hasn't done it.

**[17:46](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1066s)** Okay. 10, 20%. Um, the important part that you have to know is you can define the function, um, schema, right? Then the tool will specify what you want, and then in this case, you know, if I have like a

**[18:01](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1081s)** get weather tool-- Actually, I'm gonna grab this from the docs as well. When in doubt, just go to the docs, you know? It's always good. So-

**[18:12](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1092s)** Step one. No, this is all node. Yeah, and this will be useful for later too. Um,

**[18:20](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1100s)** step one, call the function. Step two, execute your code,

**[18:27](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1107s)** right? So here what we're doing is we're taking, we're parsing out what the, what the function told us. We're parsing out the args, and then we're calling this get weather function, which we don't have yet.

**[18:36](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1116s)** Um, but conveniently it's up here, right? So have it up here,

**[18:42](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1122s)** get weather requests. And then the last step is we provide the result back to the model. Um,

**[18:53](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1133s)** uh, provide the result back to the model and then ask for our completion, right? So just in order, specify the tools, call it the first time, get the tool calls, parse them out, call the function, append, and do that, right?

**[19:05](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1145s)** So if we do that, and we just add maybe a, like, add... Nah, I'm gonna do this by hand.

**[19:14](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1154s)** Why not? Yeah, so I'll print the completion here, sort it by hand, and then print the last completion.

**[19:24](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1164s)** Then what we can see is we'll get the first one that includes a tool call. It'll call the actual temperature, uh, call the weather API, and then we'll get a response.

**[19:38](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1178s)** And then it says the current temperature in Paris is something. I can't see it because of Zoom. Um, cool. So this is like the very, very basic setup for a function calling.

**[19:49](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1189s)** Let's take a step forward. So this is an agent, a very, very, very basic implementation of an agent, um, that I'm gonna go through really, really quickly because we're gonna start using it.

**[19:58](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1198s)** This is very familiar to what you'll see in Swarm or any of the o- other, like, like, basic frameworks. Um, but the idea here is in-- uh, as you can see, like, in the original one, essentially, like, when it had a tool call, I wanted to provide it back.

**[20:15](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1215s)** So what I do here is while, like, just keep looping, and this is, like, the very famous, like, agents are a loop. This is, this is that loop. Um,

**[20:25](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1225s)** specify the tools, call the model, get the message, print it out, handle the tool calls, append it. And once we have no more tool b- calls, break. This is the whole loop.

**[20:39](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1239s)** I called it run_full_turn in my head. One turn is just like, you let the model do everything. Um, and then we have this, like, execute tool call, yada, yada, whatever.

**[20:49](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1249s)** Um, so now we can use this. So

**[20:59](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1259s)** agents.py. Did I export it? There we go.

**[21:25](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1285s)** I love it. Okay, so now we're just gonna specify one.

**[21:31](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1291s)** Um, you know what? Yeah. We w- we, um-- And we'll, we'll do it, we'll do it with a, with a simple loop.

**[21:42](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1302s)** So we have this, that, and we have this. Okay. So now we can just do agents.run_full_turn. The one other thing that I'm adding here that I didn't show is, um, this simple utils,

**[21:56](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1316s)** uh, that defines this very, very, very useful function. So functions to schema essentially takes in a raw Python object function and then provides it into the, uh, like, correct schema, um, so that you can just define functions directly.

**[22:12](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1332s)** And this is the same thing that we have in Swarm, and there's in a few other frameworks now as well. Um, so as an example, we can do like, you know, get weather, and I'm just going to like, you know, return twenty.

**[22:26](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1346s)** Like, degrees Celsius. Great. I'll do that here.

**[22:40](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1360s)** And then I'll have my messages, and print messages.

**[22:48](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1368s)** Is this emergency reference? I think it is.

**[22:58](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1378s)** What did I call it? Oh, oh, oh, oh, oh.

**[23:07](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1387s)** I see. This is not part of the agent class.

**[23:12](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1392s)** Yeah. Boom. So we called the weather, printed it out, uh, gave us a nice little completion.

**[23:31](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1411s)** Um, this is essentially what we wanna see. If I say, um... And then I can just keep, keep going, right? So we, we, we have this basic, um, basic loop.

**[23:42](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1422s)** Um, now let's get back to the presentation real quick. That was like a very, very immediate crash course. Now let's, let's get interesting. Um, and, and just for convenience, I'm gonna like pivot to the Swarm implementation.

**[23:56](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1436s)** Um, the main reason being it's pretty much the same, um, except we have like some convenient, uh, like looping tools. So, uh,

**[24:06](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1446s)** Swarm, Swarm imports agents, and then There we go.

**[24:23](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1463s)** So now we can do a simple agent and run a demo loop, and let's see this work.

**[24:44](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1484s)** Cool. Um, we have this very basic setup. Let's do everything now. So, um,

**[24:51](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1491s)** another show of hands, how-- who here has implemented, uh, RAG?

**[24:57](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1497s)** Okay. What about memory? Okay, fewer. And then what about like, you know, multi, multi-step things and workflows?

**[25:07](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1507s)** Cool. Um, how about this? There's a lot of stuff we could talk about, but I wanna keep this valuable to you all. Out of this list, can you like just type in the Slack what you wanna, what you wanna see?

**[25:20](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1520s)** And I can just change the order in which we'll cover this, um, because they're pretty, they're pretty interchangeable. We can, we can build up. Um, but essentially there's, there's more interesting things

**[25:30](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1530s)** later on, but I wanna make sure we, we can build up to them. So just, uh, if you can pull up the Slack and just dump in, you know, what you're interested in seeing.

**[25:48](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1548s)** Okay. Lots of memory I see. Um, function generation from the docs, delegation async. Okay.

**[26:00](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1560s)** Good old delegation. [laughs] And random cool stuff. I will get to the random cool stuff. Um,

**[26:10](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1570s)** okey-dokey. Back to light mode. Um, yeah, let's start with like a very, very basic form of memory, right? Um,

**[26:20](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1580s)** how would we-- how do we do this? Let's see.

**[26:24](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1584s)** Honestly, like we can have, um, just a list, right? Memory can just be this list, and I'm gonna implement this similar to how it's done in ChatGPT.

**[26:35](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1595s)** Um, but ju-just to show like I think the whole point of this talk is like-- or th-this workshop is like doing things from first, first principles and just really removing the complexity.

**[26:45](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1605s)** I think there's like a lot of like, not fake complexity, but like added complexity on things that like doesn't really need to be there a lot of the time.

**[26:51](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1611s)** Like concepts are a lot more simple, and it's all about function calling. So, uh, we can do, you know, add like add to memory, [laughs] append it, and then get memory.

**[27:05](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1625s)** Uh, th- like this is super, super simple. Um,

**[27:11](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1631s)** is this, is this good enough? Let's see. Maybe. Maybe. And so what we can do is

**[27:19](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1639s)** give it the tools. Let's see. And then when, when would we wanna use them? Let's say you like-- I can just say, so this comment is gonna be used as the, uh, string, uh, as the, as the description in the function.

**[27:32](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1652s)** So I can say like, you know, like when the user tells you something like factual

**[27:42](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1662s)** about themselves, their life or... Man, I can't see anything. Okay. Or their

**[27:56](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1676s)** preferences, call this function. Um, memory. Um, and we'll add a couple more cool things like expiration, which is one that I've kind of wanted to add for a while.

**[28:15](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1695s)** So, you know, for now, let's say false.

**[28:21](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1701s)** Um, memory.append, uh, bank. And then we have, I guess what we'd call it, uh, you know, memory text.

**[28:41](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1721s)** And we can say, you know, keep the memory text short size. Great. Cursor knows what I want.

**[28:48](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1728s)** And then we can just return maybe like...

**[28:57](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1737s)** Like this is a super, super, super naive implementation. Um, but now, uh, when we start off, I guess we could even start off with a...

**[29:13](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1753s)** I mean, this is gonna be kind of hacky, but I can just like, um, in your first turn, always call get memory. This is not, uh, great. It's just because of the demo loop, but maybe I'll break, I'll break the demo loop out so we can actually do this by hand.

**[29:30](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1770s)** But so how, how could we prove this? Um,

**[29:39](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1779s)** maybe let's say like, you know, write this

**[29:43](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1783s)** memory bank or like keep this memory bank in a local file, JSON file. Read it in at

**[29:56](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1796s)** beginning and write it out at every case.

**[30:08](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1808s)** Cool, cool, cool, cool. Okay, I trust this. Shall we test it out? So, [echoing]

**[30:15](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1815s)** wait, someone mute themselves. Uh, da, da, da, da, da. Okay, we got the memory. Memory. Can any-- Can anyone see any bugs? [laughs]

**[30:26](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1826s)** 'Cause we're about to test this out. So we got the loop. It's gonna call it- Um, and maybe like let's--

**[30:34](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1834s)** memory. Okay. Sure. Yeah, let's try it. Let's try it out, see what happens.

**[30:44](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1844s)** So hi. [laughs] Did I not give it the functions?

**[31:00](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1860s)** Is it hallucinating this? Oh, yes, because I think we called it functions.

**[31:10](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1870s)** Hi. There we go. Okay, so called get memory. There's nothing there. I can just say like, um, I am [REDACTED:physical_attribute] despite what people think.

**[31:26](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1886s)** Uh, cool. Uh, so now let's just check, right? It should have written this out. There we go. So now we have it in the memory bank. So now I can actually, uh, end this, right?

**[31:36](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1896s)** And then be like, you know, uh, how tall am I?

**[31:43](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1903s)** Ta-da, we've implemented memory, right? There's a-- Yes, I'll take a clap. I saw L-L-Luis, you're like my proxy for the-- Luis, uh, Luis Costa. You're my proxy for the audience.

**[31:54](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1914s)** You're like the only person I can really see. So please don't, uh, turn off your camera.

**[31:59](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1919s)** Um, amazing. Now we can do more interesting things, right? We can, uh, if we want, do a little bit of like smart querying, uh, where instead of just like loading in all of the memory, um, we can like do a little bit of like retrieval, uh, to load in the right ones.

**[32:17](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1937s)** Um, and use like semantic similarity or use some kind of search. Um,

**[32:23](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1943s)** I, I could try to implement that. Um, that might take a little bit longer, but not that long. But I do wanna pause here. So like given this, and like this is gonna be the style of things that we do, like what, um, what do we wanna see next?

**[32:36](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1956s)** I could just keep going with this example. I can pivot. Uh, it could be fun just to keep building on this, see how far we can get.

**[32:43](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1963s)** Let's see. Uh, delegation async, have it chat and work in the background. We'll get there. We'll get there. I got that working this morning on Python because I f-- didn't wanna switch to, to Node yet.

**[33:00](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1980s)** Uh, delegation async. Okay. Let's get into delegation then. So there's a few different ways we can do this. I'm actually gonna leave the memory, and we're just gonna keep building th-on this, on this agent.

**[33:14](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=1994s)** Uh, and I am using the Swarm agent just because I didn't wanna debug the one that I implemented. But like if we actually look at what this is, um, like

**[33:23](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2003s)** it is very, very, very simple. And then the like run demo loop itself is like, uh, just printing out messages.

**[33:34](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2014s)** Um, and what it's doing is like appending client.run, whatever. And like if we look at this client.run, um, if it doesn't stream, it essentially does exactly what we did before.

**[33:44](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2024s)** Like keeps looping, get the completion, throw the messages in,

**[33:50](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2030s)** uh, append them, handle responses, et cetera. There's a couple more things around context and handoffs that we like don't, don't really have to look at today. Um, but we can.

**[34:01](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2041s)** So cool, we have memory. Let's do delegation. Um,

**[34:08](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2048s)** so there's a couple ways we can do this, right? Um, there's--

**[34:12](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2052s)** If you think of like functions and agents and, and everything, you can, um-- Maybe I'll skip to this slide.

**[34:20](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2060s)** Skip, skip, skip, skip, skip. These are like a few of the forms of like agents and delegation that people might be familiar with. We have handoffs, which is like the Swarm style.

**[34:28](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2068s)** You take a conversation and fully swap it to a different agent. Um, and what that means is just like replacing the system prompt, replacing the tools. Um, you can have nested calls, which are the easiest to implement and like often somewhat overlooked.

**[34:42](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2082s)** Um, and then you can have manager tasks, that's more async. Uh, we will get to that today. So let's do a very basic one, right? Let's say I wanna do like, um,

**[34:58](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2098s)** maybe let's give it a chance to like call a bigger model to do a harder task, right? So we can say like, you know, uh, it can delegate to smarter model.

**[35:12](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2112s)** Uh, and I'm gonna give like the task description.

**[35:21](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2121s)** Um, [laughs] so I'm laughing because this is saying like, it's just gonna make it smarter by telling it to be smarter. That's not-- Despite how well that would work, usually we're not gonna do that.

**[35:34](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2134s)** So we're-- we can just make an API request directly. Actually, let's just do that. Let's just do that. So, um, let's do from openai client. And here we could do client.chat.completions.create.

**[35:50](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2150s)** Let's call o1. Um, I won't provide a system message. I think that's okay. Content is the description. Look at that. And we did it. So now, um...

**[36:10](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2170s)** Man, I love Cursor. Okay. Did everyone catch all of that, by the way? All we did was like implement this, this function that calls OpenAI API, and then here.

**[36:20](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2180s)** So now I can say like, uh, so now I can add a bit of a description here. I'm like, like, uh, if, you know, if the user asks you to like, um, I don't know, do something

**[36:38](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2198s)** Like, that seems difficult or says it's hard, use this instead of

**[36:47](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2207s)** trying, trying it yourself. Uh, and it infers, you know, how to use this based on, like, the fact that I called it task description. It's, you know. So let's give this a shot.

**[36:58](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2218s)** So hi. Um, let's see. Uh, you know, give me a poem about,

**[37:08](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2228s)** I don't know, dogs and the Earth where each

**[37:15](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2235s)** other word starts with the next letter the alphabet. It might just try it, because I know GPT-4 can do a variation of this, but, um... Oh, it's giving it a shot.

**[37:27](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2247s)** Okay. Let's see if it gets it right.

**[37:34](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2254s)** Okay, I don't have, uh, I don't have the patience. Let's say

**[37:46](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2266s)** answer briefly, one sentence max. Okay, great. And then

**[37:57](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2277s)** to, you know, uh, write a haiku. There we go. It's short. Where each other word starts with the next letter of the alphabet, and ends with the previous letter of the alphabet.

**[38:18](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2298s)** I don't know. You guys want to try this while this does it?

**[38:27](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2307s)** Is it around? Did I lose, did I lose something? Let's see.

**[38:33](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2313s)** Hi. Okay. You there? Cool. Um, did I not copy it? Oh, no.

**[38:48](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2328s)** Okay. Uh, give me a haiku. Now make sure each word starts with

**[39:03](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2343s)** letter of the alphabet starting with A, and each word ends with the previous letter. But this is hard. [laughs]

**[39:22](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2362s)** Okay, so it should be making the function call.

**[39:28](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2368s)** Oh, I see. I see. I see. Okay, so I'm only printing the function call when it returns, so that's probably why we're waiting so long here. Um, but this is actually a really good, uh, example of like, okay, we are doing, um, this like task delegation technically, and like it is happening in the background and I'm gonna

**[39:44](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2384s)** give this a, a sec to figure this out. Um, but like this is obviously a bad experience, right? Like you don't wanna be waiting here. You essentially wanna keep doing other stuff.

**[39:55](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2395s)** So... Wow, it's still not, still not back. We'll, we'll, we'll let, we'll let it figure it out. Um,

**[40:03](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2403s)** so maybe let's skip straight to async. Um, we're actually got like both more and less time than I thought, so [laughs]

**[40:12](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2412s)** I'm gonna let this keep churning away. Um, now let's think about this for a sec, right? If we wanna do something async, it means that like what do we wanna happen?

**[40:21](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2421s)** There we go. So call the model, yada, yada, yada. Buzz breezy whispered. Is this correct? I don't know.

**[40:32](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2432s)** Wow. Yeah, this is sort of correct. What did it say? Note. [laughs]

**[40:42](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2442s)** Great. Great. So it, it did something, right? Um, and it did something that 4o probably could not have, which is great. That's delegation, but we were just sitting there waiting for it.

**[40:52](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2452s)** Um, so let's try doing this async. Now

**[40:58](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2458s)** I, I, I, I actually want everyone to like kind of just stop and think like how would you implement this, um, in terms of like what behavior do you want?

**[41:06](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2466s)** And maybe I, I wanna see people like drop this in the Slack. Just like take a couple minutes, um, and like drop in the Slack like a proposal for how you would wanna do this.

**[41:19](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2479s)** And then I might just pick one or we'll like talk about them.

**[41:32](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2492s)** Let's call o3. Yeah, not, not yet. Not yet. Yes, import asyncio definitely feels like, uh, important. But I guess the questions are like, you know, when we delegate something,

**[41:45](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2505s)** uh, obviously we wanna have this happening in the background. Um, do we want-- like when it finishes, do we want to be... Like do we want it to be injected into the conversation?

**[41:55](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2515s)** Do we want it to give us a response? Um, how many-- like do we wanna be able to like

**[42:01](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2521s)** interact with tasks that are running? Um, like do we wanna be able to batch stuff?

**[42:08](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2528s)** I am not setting up a Kafka cluster. [laughs]

**[42:16](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2536s)** I'm gonna give people maybe a couple more, couple more minutes to just like dump some ideas here. Um, batch calls. Uh, yeah, I guess ba- but how, how would, can batch calls work?

**[42:28](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2548s)** Maybe Stephanie, if you wanna add some like detail there. Just keep working until it generates a stop word.

**[42:34](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2554s)** Right. Okay. Yeah, this is, this is a good idea. JS and setTimeout. Yeah, switching to JS is always a good option because you already have the event loop implemented.

**[42:46](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2566s)** Smaller model, smaller model. Okay, you guys are all suggesting some good ideas. Um,

**[42:52](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2572s)** but we can actually go simpler, right? Like, like, essentially what we would want, and I can implement like the basic interface of this. Where is my code? Um, is like instead of actually doing this, right, I can like

**[43:10](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2590s)** return delegated, right? Response pending. Um, and then later I can say like, you know, check tasks or something.

**[43:31](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2611s)** So this, this pattern is actually one I, I quite like a lot, where you, um, you call a model. It's a, a, a function. It's non-blocking, and then later you can, you can check up on them.

**[43:42](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2622s)** Now, the thing is, Python i- is like single-threaded, and, uh, async is real. Uh, it's just a little bit tricky. Um, but let's, uh, let's give it a shot.

**[43:54](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2634s)** So I do have some async emergency reference. Now, here's the, here's the, um, thing to notice. When something-- like, for this to work correctly,

**[44:06](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2646s)** we have this loop that asks for our input and blocks on our input, um, and like is displaying that on the screen, and we don't wanna have that be displayed while it's also, like, injecting messages.

**[44:18](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2658s)** Um, so we essentially wanna separate out, like, where you give user input and where actually interesting stuff happens. So that's what I've done in this, in the basics of this async folder, so let's take a look at that.

**[44:35](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2675s)** Cool. Um, it looks complicated. It's not that-- really that bad. So, um, I'm using WebSockets. Essentially what I'm doing-- or Socket, sorry. Essentially what I'm doing is, um,

**[44:49](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2689s)** the-- I have a server, and all it does is, like,

**[44:53](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2693s)** has a handle user input function, uh, and a start message processor. Um, th-these aren't super important. We can take a look at them in a second. But essentially it just, like, waits, uh, on a specific, like, uh, port and, and host.

**[45:07](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2707s)** Um, and then I have a client that connects to that, and it just does while true loops and let me, lets me enter in. Right? So if we look at what that looks like,

**[45:17](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2717s)** I have it here. Um, so let's go to async. Let me zoom in here a little bit.

**[45:32](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2732s)** Also, um, while I do this, is there-- are there any questions that I've, that I've missed? Um, and if there are, just feel free to shout them out.

**[45:47](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2747s)** No? Great. Cool. I've covered everything. Everyone is, uh, perfectly up to date with everything said. Okay, um,

**[45:59](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2759s)** server.py. Okay. So I have this, and now I can say like, "Hi."

**[46:14](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2774s)** Let me show you the, the rest of this. I guess that's probably important. Uh, da, da, da, da, da. So we have the server. We have the client. We also have the-- a very, very, very basic agent imple-implementation.

**[46:26](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2786s)** It looks just like the old one, with the main exception that I'm using AsyncOpenAI instead. Um,

**[46:33](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2793s)** handling tool calls is happening in parallel. So for each tool call, grab it, create the task, um,

**[46:43](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2803s)** await for them, and then just, like, await for them all at the same time. Um, and this just lets it, like, create a bunch of tasks that are all gonna run in parallel, and once they're done, like, if they, if they yield back at any point, we can keep doing other stuff.

**[46:56](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2816s)** Um, by the way, if these are just, like, heavy functions that are doing heavy processing, it's not gonna matter. The fact that they're in parallel, like, async, it means that it's still gonna happen one after the other.

**[47:04](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2824s)** But if they're like network calls, so to other models, then it's perfect. Um, the run_full_turn is the same one. You, like, call a model, check to see if there's any function calls.

**[47:14](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2834s)** If not, break, return the response. Um, the only difference here is we're awaiting, uh, the chat completion, right? This is the only difference. And then if we take a look at our agent handler, we've declared, we've declared our agent like normal, right?

**[47:28](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2848s)** Right now it has no instructions. It looks very familiar. And this loop is also pretty familiar. It's like,

**[47:34](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2854s)** get the messages. Um, here, here's the only difference, right? Um, and you'll see why this matters in a sec. I have a message queue. Uh, and this will be useful because we don't want to process multiple messages in the same conversation at the same time.

**[47:51](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2871s)** Like, we want work to happen at the same time, but we don't want, um, like, multiple generations to happen with the same history because then you'll get conflicting. Like, like, if two messages or if two functions return and they both need to be, like, handled, uh, you essentially, while you want them to happen in parallel, the results

**[48:09](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2889s)** should, should only come in one after the other. So we have a queue for that, uh, and it treats user messages as well like that. So this is the handle user input that is being called from the server.

**[48:19](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2899s)** Essentially just throws in a user input message into the message queue. Uh, and all we're doing here is, like, pulling off a queue, run it, like, you know, uh, put, put the messages back in the, in the message array, uh, and then, like, sleep.

**[48:37](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2917s)** Right? This is, like, just a very simple, uh, loop, but it does it with async. So this is what we saw, and, and it feels pretty normal, right? I can say like, you know, "My name is Ilan," and you can say, you know, "What is my name?"

**[48:53](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2933s)** Ilan. Great. Um, now this still doesn't exactly answer how we're gonna do things asynchronously, but it does give us the space to play with it because now things are happening async, and we can do a few more delegations that, that are actually async.

**[49:09](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2949s)** So let's start with a, you know, simple blocking get weather function. I think I required all functions to be async here.

**[49:25](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2965s)** Um... Yeah, sixty-seven and sunny. Uh, and then

**[49:31](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2971s)** let's give it that, and let's test it out.

**[49:34](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2974s)** The only annoying part is we have to, like, restart two things now. So hi, uh, what's the weather?

**[49:46](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2986s)** Great. So we can see it called a function, got the response. So far everything's normal. Now let's do some delegation stuff. So let's say,

**[49:59](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=2999s)** let's say we want to call this function,

**[50:03](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3003s)** uh, three times for different places. So we have location. Um,

**[50:12](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3012s)** yeah. And let's say, you know, like pick a random

**[50:16](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3016s)** number from fifty to eighty to return. Um,

**[50:26](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3026s)** so if we do it in the previous case, do I still have the round? Yeah. Maybe, maybe not.

**[50:42](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3042s)** Okay. Uh, so if we look at... Okay, this is the non-async one. Do we have weather? We don't have weather. Let's give it weather.

**[50:52](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3052s)** Let's give it the same weather function. Cool.

**[50:59](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3059s)** Um, we only need random. We don't need this, and it's not async.

**[51:12](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3072s)** Okay, so now we have this weather function. Let's test th- this out in the non-async case.

**[51:18](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3078s)** Um, I'm gonna get rid of the rest for now.

**[51:22](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3082s)** Um, so if I say, you know, uh, weather in SF.

**[51:40](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3100s)** Cool. Calls it, fantastic. And now it's like weather in SF, New York, uh, you know, and the [REDACTED:age] other cities.

**[51:53](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3113s)** It's, um, it's still gonna do the parallel function calling, and here it's fine because they all return immediately, right? But now let's add like an artificial wait. So let's say time.sleep(1), right?

**[52:18](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3138s)** Um, cool. So now what's gonna happen is we're gonna ask for that again, but it's gonna take so long.

**[52:26](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3146s)** Weather in [REDACTED:age] random cities of your choosing.

**[52:34](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3154s)** So it's gonna take a while. And the reason is each of these is having to run, um, in like o-one after the other. There we go. It took like over [REDACTED:age] seconds.

**[52:47](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3167s)** Now let's do the same thing here. So the equivalent, uh, is, um, there's a, a, asyncio.sleep.

**[53:00](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3180s)** Someone let me know if I'm doing this wrong, but, um, this should emulate like a very, very similar behavior.

**[53:07](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3187s)** So if we instead run it here. Clear that, and that's-- I can say, you know, give me the weather

**[53:22](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3202s)** of [REDACTED:age] random cities of your... Um, we should see it return. Okay, so it called all of them,

**[53:32](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3212s)** and it got back because they all happened in parallel. Um, this is the magic of asyncio, right? Um, anything that can be parallelized or, I guess, scheduled in a way where, where it's non-blocking, uh, like sleeps, these sleeps are non-blocking.

**[53:49](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3229s)** Um, essentially, we can, we can do. And so you can imagine switching this sleep for like an actual API call. Um, so,

**[53:56](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3236s)** uh, we can actually do that right now with o1, right? Like we could call o1 multiple times, and they would all run in parallel. Now, the main problem is that we're still gonna be waiting back, like waiting to, to get all of them together, right?

**[54:12](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3252s)** Like, like the fact that it-- we can run them in parallel means that like we can have [REDACTED:age], ten-second tasks running in parallel, so it'll take ten seconds, but it's still gonna take ten seconds where I can't talk to the model.

**[54:24](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3264s)** So instead, let's have this notion of tasks.

**[54:28](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3268s)** There's many ways to do this. Um, I'm going to do a pattern that I quite like. So let's do this. Um,

**[54:41](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3281s)** let's define a, you know, create task. So I have a create task function that makes a task.

**[54:57](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3297s)** Um, no, and I wanna create like a task ID.

**[55:05](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3305s)** And I wanna keep it short. Okay. So now what I've done is I have this function that makes a random task ID, sets it, creates it, and then calls like, let's say, get weather, something.

**[55:26](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3326s)** Um, and then it's, you know, it's suggesting this check tasks, which is the next thing that I wanna do. So the next one is check tasks. And so

**[55:36](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3336s)** maybe I can just say, like, check task,

**[55:42](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3342s)** you know, do for... Amazing. Um, okay. So let's take a moment to, to look at what just happened. We now create a task with a random ID. We give back the ID to the model, and then later we can call check task, get that task, see what the status is, and see if it's done.

**[56:06](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3366s)** Um, so let's like add, I don't know, [REDACTED:age]-second delay here.

**[56:11](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3371s)** And right now let's just get weather. So description would be maybe create task for, you know...

**[56:22](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3382s)** Let's see. Again, this is all like sort of live coding, so we'll see if it works. But I can say like, you know, create a task,

**[56:34](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3394s)** um, and set the description to the, to be

**[56:42](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3402s)** San Francisco or SF. Let's see what happens.

**[56:51](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3411s)** Oh, I didn't give it th- these functions.

**[56:55](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3415s)** There we go. Um, let me just check. Cool, cool, cool, cool. Okay, let's do it again.

**[57:10](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3430s)** Say, you know, create a task where the location-- where the description is just this.

**[57:21](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3441s)** So now it creates the task, and I can say, "Hi."

**[57:26](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3446s)** And look at that, it... That's not working correctly.

**[57:31](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3451s)** Maybe it was. Maybe it just took a while to respond. Um, here, let's add a longer delay to know for sure.

**[57:38](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3458s)** Ten seconds, let's run it back. So create a task

**[57:51](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3471s)** with description SF. Uh, cool. So I can say, "Hello there."

**[58:00](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3480s)** Cool. So it can still respond to me, right? Um, check the task.

**[58:06](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3486s)** So I can still interact with it, and it, it can check to see if it's not done. Um, I guess we need to keep checking to see if it'll work.

**[58:14](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3494s)** So, you know, how about or, you know, tell me a joke. [laughs]

**[58:22](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3502s)** Who would've thought? Who would've thought? Um, cool. So now, like, check them again.

**[58:31](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3511s)** So it called the task. It is done, and we have seventy-eight and sunny. I will take a clap for that. I wanna see everyone clap. Please clap. Thank you.

**[58:42](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3522s)** Thank you. Thank you. Thank you. So what you just saw [laughs]

**[58:47](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3527s)** was, uh, live asynchronous, uh, programming. Uh, it's very impressive. The models can also, you know, do pretty well. Anyway, here's why this is interesting. We now have a system where we can give it tasks, and it'll queue them up, uh, and then we can check on their progress.

**[59:05](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3545s)** So, so already we have the basis for like a really, really interesting thing, right? Like this, this thing here right, right now is just get weather. But if we say just like, you know, uh, run...

**[59:20](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3560s)** What is it called? Like, um, you know, call model,

**[59:25](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3565s)** and then... No, but we want imports, AsyncOpenAI, get the clients. Um, I guess we could-- Actually, we can just leverage the agents.

**[59:41](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3581s)** They're already async. Let's not deal with that again. Um, or whatever. Let's do, let's do it this way.

**[59:48](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3588s)** I did it all. I did it all. Fantastic. Okay, so now we can switch get weather for call model,

**[59:55](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3595s)** and let's try this again. So let's give it the same task as before,

**[1:00:01](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3601s)** which is, you know, "Hi." Just make sure it's running. Um, you know, write me a,

**[1:00:09](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3609s)** uh, haiku about, [laughs] I don't know, uh, a coup where the theme is so incredible it makes me cry. Make this a task.

**[1:00:27](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3627s)** Okay, so it's created the task. And now I can actually say, you know,

**[1:00:34](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3634s)** now make a second one, but pick a theme yourself.

**[1:00:41](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3641s)** So now I have this interface where I can essentially keep chatting with this, and it can essentially spin off additional tasks. Um, and you check,

**[1:00:51](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3651s)** check all tasks. Um, let's see what the progress is like.

**[1:01:00](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3660s)** Look at that. So we have, we have both. Oh, was this o1? That's pretty fast. Um-

**[1:01:10](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3670s)** But yeah, so now we have this system that you can actually just call, call multiple ones. So I'm gonna pause here, just open it up for questions for a little bit, conversation, like other directions we can take this, other ways we could have done this.

**[1:01:20](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3680s)** Um, but what I wanna look at next is like how can we do this in a way where we don't actually have to check, um, because right now, like we don't need these two terminals.

**[1:01:29](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3689s)** This is just over-complicated. Like, I think the, the, the point of having the second terminal is so that we can push things to the conversation without a user having sent a message first.

**[1:01:39](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3699s)** So I'm gonna pause here, I'm gonna field some questions, and then we can get back to it.

**[1:01:50](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3710s)** Okay. Um, would you not use generators for nested tool calls?

**[1:01:59](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3719s)** Um, Tom, do you wanna... I don't know if there's a mic in the room or like, uh, just get, get it, get it to them.

**[1:02:07](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3727s)** Yeah, there is. Give me one second. Also, they can unmute themselves.

**[1:02:16](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3736s)** Uh, who's... Yes.

**[1:02:39](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3759s)** Uh, sorry. Sohum is the one that was, uh, answering it. Is Sohum in the room?

**[1:02:48](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3768s)** Yeah. Can, can you hear him?

**[1:02:51](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3771s)** No, I can't hear him.

**[1:03:04](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3784s)** Hello. Can you hear me in the Zoom?

**[1:03:07](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3787s)** Yeah, I can hear you now. I can't hear you anymore. [laughs]

**[1:03:21](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3801s)** I don't know if you're saying a question right now.

**[1:03:32](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3812s)** No, I was just wondering if it's possible to treat agents objects as a generator

**[1:03:44](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3824s)** in Python so you can nest, like, you can yield from individual agents and then yield those tool calls.

**[1:03:56](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3836s)** Does that make sense?

**[1:03:58](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3838s)** Yeah. Yeah, that makes sense. This is also very impressive that you have to do this. I think someone needs to mute themselves. I don't know if it's Alon or, uh...

**[1:04:07](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3847s)** Like, someone in the room unmuted and, uh, put, put this man through, through hell. Um-

**[1:04:12](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3852s)** No, it's me. It's me.

**[1:04:14](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3854s)** Oh. Is your laptop un-muted? I can't hear anyone anymore.

**[1:04:26](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3866s)** Maybe just speak into your laptop. Okay, but I'll, I'll answer your original question of like, you know, if you put, um... Can you like, essentially make agents into generators so that you can like yield the results as you go?

**[1:04:41](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3881s)** The answer is yes, and this is actually like, um,

**[1:04:44](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3884s)** the right way to do this. The way I'm doing it now is I'm only exposing the final response, mostly because, um, implementing e- like, the, the generator gets a little bit tricky and I don't wanna have to like debug that.

**[1:04:55](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3895s)** Not too much, but you can essentially just surface each of the steps, each of the function calls, each of the everything. Um, that would, um, that would let you

**[1:05:07](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3907s)** essentially keep track of more agents at the same time, and you could maybe have like a bit of a flat structure where you just have multiple agents going, yielding events, and then you can essentially see like which one's coming from where.

**[1:05:19](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3919s)** Um, but I guess the thing is like there you have to deal with a bit of the complexity of, um, handling all the like, like essentially listening to like all the different events and like, uh, associating them back to like a specific agent and like maybe there is an agent in the front, maybe there isn't.

**[1:05:35](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3935s)** Um, here the idea is just I have one agent that I'm interacting with. I'm always just gonna interact with like that one agent, and it's responsible for spinning off other, other ones a- a- and like dealing with, dealing with that as well.

**[1:05:46](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3946s)** But you can absolutely do it the way that you're saying. And like if you wanted to build this out like more fully, you probably would in order to be able to surface progress.

**[1:05:55](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3955s)** Um, did that answer your question? I'm now scared to get people's talking in the room, but I'll just read them from Slack. Um,

**[1:06:05](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3965s)** is there any, is there any good design patterns to create projects with agents?

**[1:06:12](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3972s)** There's like a million. Um, you know, like I like prototyping with Swarm. Um, I know PydanticAI is also like a really nice one. I think Sam's there in the room or around.

**[1:06:24](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3984s)** Um, there's... Yeah, I don't wanna like... I don't really use, uh, any myself, mostly because like you saw, it's pretty simple to implement your own loop, so that's what I end up doing.

**[1:06:38](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=3998s)** I think usually for every, every project I either write my own like... It's like, I don't know how many, how many lines is this? Like,

**[1:06:48](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4008s)** like 70 lines. And so like depending what you want, you might want more, you might want less, and I'm sure there's good solutions. Um, but like I just ha- like I just copy this around.

**[1:06:57](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4017s)** Um, I don't really like working with too many dependencies, especially for something that's so lightweight. Like I, I want granular control. Um, and like as a for example for Swarm, I ended up having to hop in here and like handling specific kinds of tool calls in certain ways so that I can do handoffs, um, which we can

**[1:07:13](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4033s)** actually look at and we can implement this without too much trouble. Um, but yeah, my answer is like- There's many you can choose from. I don't have many I would recommend personally.

**[1:07:24](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4044s)** Um, but I, I am a, I am a fan of, of PydanticAI. It's pretty cool. I haven't used it too much, but, like, the interface looks nice. Um, it reminds me a lot of Swarm.

**[1:07:34](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4054s)** The one I use the most for prototyping is Swarm. I think it's just because it, it's the one that, like, I'm most familiar with.

**[1:07:41](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4061s)** Um, when you have to start to approach dozens or hundreds of functions, what techniques should we apply in order to effectively tool call? There's, there's a few answers there, right?

**[1:07:52](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4072s)** Um, you can have multiple agents and essentially, like, split up the responsibilities or, like, the, the groupings of the functions, um, and so into, into, yeah, like clusters where you have, like, a set of related functions that are needed for specific tasks, and then you can invoke the correct agent.

**[1:08:16](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4096s)** Uh, and this is where, like, multi-agent patterns start to make sense is, like, specifically when you have tons and tons of functions, like, how do you, uh, go to the right ones?

**[1:08:26](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4106s)** If you, for some reason, need them all at the same time, uh, you could try fine-tuning. Um, in, in projects for OpenAI, I've ended up fine-tuning up to, like, hundreds of func-- like, it was like 120 functions.

**[1:08:38](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4118s)** This was with, uh, GPT-3.5. So the fact that that works gives me, like, pretty high confidence. Like, you can fine-tune, uh, smaller models with a lot of functions and get them to work pretty well.

**[1:08:48](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4128s)** Um, the last one is, like, some kind of dynamic function loading where based on the input or based on the conversation, you load into memory or, like, you load into context, um, the most likely relevant functions.

**[1:09:05](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4145s)** Um, and there's a few different ways to do this. You can do this with embeddings. You can do this with, like, um,

**[1:09:13](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4153s)** having, like, a two-step function call. At that point, you're essentially having agents. Like, if, if you call a function to then load more functions, that's what a handoff is essentially.

**[1:09:21](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4161s)** So a lot of these start to look very similar. Um, it's just like how are you loading multiple different ones? Um, okay. For reasoning models, are there tools being called within the thought text?

**[1:09:33](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4173s)** Um, so because we don't expose the thoughts, like the, the, the chain of thought, um, that's a little bit hard to answer. For, for, for o1 right now in the API, the answer is no.

**[1:09:47](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4187s)** Um, I'm trying to see how much I can say here. Um, it is something that is technically possible, right? Like, you can do anything you want with, with post-training.

**[1:10:01](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4201s)** Um, we do not currently allow you to call functions within the chain of thought. Um, so yeah. Right now, the, the function calls happen at the very end. Uh, do you have any good code examples for router patterns in these lots of functions cases?

**[1:10:19](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4219s)** Yeah. So, so my, like, my answer there is the-- some-- one of these. Like, if you really just wanna route, um, then, like, the, the idea of having, like, multiple agents and handing off to one of them is actually really nice.

**[1:10:31](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4231s)** Um, like, you can just define multiple agents, each of them with, like, multiple functions, um, and then have the first one have like a... We can actually do this quickly.

**[1:10:41](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4241s)** Like, we-- I'll, I'll do this in Swarm, but like I said, you can implement this yourself. Um, I don't actually know who else supports handoffs the same way Swarm does.

**[1:10:48](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4248s)** But, um, essentially here, let's start a new file. Like, uh,

**[1:10:57](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4257s)** routing. So no. Let's see. Swarm repl demo loop. I can say like, you know, triage

**[1:11:14](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4274s)** equals one, and then I can have my other two. It's like, you know, maybe I have like some collection of like, um, you can call them an agent, but I can also just call them, yeah, like, uh, what would it be?

**[1:11:25](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4285s)** Like, you know, uh, email functions agent. And you can have like, you know, like, send email.

**[1:11:40](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4300s)** Check email. I don't know. What else does Cursor want me to write?

**[1:11:45](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4305s)** Not get weather. Um, cool. We have th-these two, and then we can do like maybe we have the emails, and then we have maybe a calendar. I don't know.

**[1:11:54](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4314s)** So make, like, create event. Can do like calendar. Yeah. I'm just gonna say like, you know, finish what I'm doing.

**[1:12:10](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4330s)** Update the prompts and tools, because I'm lazy. So let's see what, uh, let's see what Cursor thinks. Great.

**[1:12:20](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4340s)** So now we have an email functions agent and a calendar agent. Call them whatever you want. Um,

**[1:12:28](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4348s)** now, like, let's pretend that instead of just having three functions, we have 30, and each one of these has 10 or 15. Um, then, like, if you maybe give all 30 to one agent, first of all, try it.

**[1:12:42](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4362s)** Like, if that works, amazing, right? You don't have to deal with the extra complexity. Um, so you don't really wanna do handoffs and stuff until you really, really need to through, through like evals.

**[1:12:52](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4372s)** Um, but, um, yeah. So, so and then the special, like, handler functions here is like, you know, uh, transfer to

**[1:13:05](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4385s)** email agent, and I'll return email agent, and then cool. So now I have my two transfer functions.

**[1:13:22](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4402s)** Oh. Oh, it did it. Okay, cool. So I think this should just work, right? So n- I've defined, like, the actual functions and agents that in your case would be many, many more functions.

**[1:13:34](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4414s)** Um, I've defined the transfer functions, and I've given them to the triage agent. So now if I run this.

**[1:13:45](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4425s)** Say, "Hi." Um, you know, "I want to send an email."

**[1:13:56](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4436s)** Cool. So now I'm talking to the email agent. Now, if you wanna do, like, more, you know, ch- like, transfers.

**[1:14:05](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4445s)** Uh, oop, this is not delegation. Okay, so triage assistant. Um, maybe we can tell the assistant, like,

**[1:14:15](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4455s)** you know, if you already know what the user is asking,

**[1:14:22](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4462s)** just call that function, right? And this is if you wanna have, like, a, a case where, you know, it still routes you, but it's like a faster two-hop. So maybe I can say, like, what are the functions here?

**[1:14:36](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4476s)** Um, what are the parameters? Send email to subject body.

**[1:14:43](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4483s)** So I can say, like, you know, "Send an email to [REDACTED:email_address] about taxes."

**[1:14:55](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4495s)** What was the other one? Body. Um, saying, "Yo, do your taxes."

**[1:15:04](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4504s)** So it should transfer me to the email one, and then there we go. It immediately sends the email. So this felt like an immediate function call, but there was a transfer in the way.

**[1:15:14](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4514s)** So this is kind of an example of, like, triaging does work. It's really convenient to model it with agents and handoffs. Um, I'd say the primary use case for agents and handoffs is just a glorified triage through, uh, multiple functions.

**[1:15:28](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4528s)** Um, yeah. Let's see. Let's go back to questions.

**[1:15:37](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4537s)** Uh-huh. Consider having something like Streamlit Gradio util you-- Oh. Are you considering having something like Streamlit Gradio util that allows porting all interaction functionality with one command to app?

**[1:15:52](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4552s)** Uh, I don't think so. I don't know. Uh, what did people answer? There we go. [laughs] Sam's in with, uh, PydanticAI, so check that out. Um, how many tool calls can you get in one iteration?

**[1:16:06](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4566s)** You-- Like, parallel function calls, I don't think we have hard limits on either the number of functions or the number of parallel function calls. How big a tool library will the models perform well with?

**[1:16:18](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4578s)** Super, super general rule of thumb is, like, ten to twenty you shouldn't really pass over. Um, but like I said, I've gotten-- Like, this was a very specific case where, like, it was extremely latency sensitive, and so, like, we had to have flat, like, flat function calling, and we did a hundred and twenty functions with GPT-3.5.

**[1:16:39](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4599s)** So you can go pretty far, um, with fine-tuning, but, like, I'd say reliably without, without very extensive prompting, yeah, probably, like, ten to twenty. Like, pa-past that point, you really ask yourself, like, what are you trying to do?

**[1:16:54](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4614s)** Right? Like, why are you putting so many functions? Is it super latency sensitive? Can you split it up? Like, yeah. Um, was there a follow-up here?

**[1:17:05](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4625s)** Okay. Um, rather than tool calls, I feel like we're moving to generated code agents. Will I soon be able to supply my tools functions? Ah, okay, that's a good idea.

**[1:17:14](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4634s)** We should try that. Um, so essentially have something write its own function and then use it. Uh, yeah. I feel like it-- we can probably... How would we do that?

**[1:17:24](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4644s)** Yeah, we can try that. We can, we can find a way to do that. Uh, I'll, I'll do that. Actually, let's do it right now. Why not? Let's do it right now.

**[1:17:30](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4650s)** Uh, I've never done this before, but I feel like it shouldn't be too hard. So, um,

**[1:17:37](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4657s)** okay. Uh, you know, what do we call this? Like, bootstraps.

**[1:17:43](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4663s)** Okay, so I'll keep using Swarm because I, I will use, um, handoffs.

**[1:17:50](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4670s)** from swarm import Agent. Cool. So now-- [laughs] It's always weather. So let's see. We want an agent that writes its own functions. So agent

**[1:18:02](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4682s)** was this one. Um, we want it to write its own functions.

**[1:18:12](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4692s)** So maybe we can have it ha-handoff to itself. [laughs]

**[1:18:16](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4696s)** So we can do, you know, like, refresh, you know, autoBE refresh functions.

**[1:18:25](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4705s)** So we can actually return the same agent. Um,

**[1:18:31](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4711s)** and then... Okay. Is it not declared? Is it unhappy?

**[1:18:37](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4717s)** Uh, yeah, it's not defined yet. Okay, so now we can define it down here.

**[1:18:46](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4726s)** Cool. Functions. Okay. Um, bootstrap. Bootstraps, bootstraps. Okay, so we have this, and we want it to write its own functions. So how are we gonna do this?

**[1:19:02](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4742s)** We want it to produce Python. Does anyone have any ideas? Uh, if you wanna shout them out, like, make-- just pass around the mic while I code. Just feel free to...

**[1:19:12](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4752s)** I can't, I can't read while you're, uh, what, what you write, but we can, we can try this. So, um, let's say we want it to,

**[1:19:19](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4759s)** you know, um- You know, add tool. There we go. And then let's call this, you know, Python implementation.

**[1:19:39](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4779s)** Okay, I'm gonna do something very unsafe. So, you know, what would it be? It's like function obj equals

**[1:19:51](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4791s)** eval of Python. Don't do this. Don't do this, kids. Um,

**[1:20:01](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4801s)** and then will this work? Is this how Python works? Sam's there. Uh, okay, so if I have this

**[1:20:10](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4810s)** and I eval, like, you know, def a...

**[1:20:27](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4827s)** Does that do it? Um, okay. You know what?

**[1:20:41](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4841s)** Um, so I guess it's like, uh, I want to write a,

**[1:20:47](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4847s)** write a function that takes a string representing an implementation of a Python function and returns the actual Python function as interpreted.

**[1:21:06](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4866s)** I don't know. Let's see what it does.

**[1:21:10](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4870s)** Um, so essentially we wanna do that. Once we have the function, then we can just append it to the agent, and then we might need to reload it. Uh, so we can then just return the agent, and this might be it. [laughs]

**[1:21:26](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4886s)** This might be it. So add tool. Exec, not eval.

**[1:21:35](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4895s)** Why didn't anyone say that? You guys can shout out.

**[1:21:39](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4899s)** Okay. Okay, so it's exec. And then what is this, a?

**[1:21:57](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4917s)** I don't know. Someone save me. Like, ah.

**[1:22:08](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4928s)** Uh, hey, there's a couple implementations in the Slack.

**[1:22:11](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4931s)** Sorry?

**[1:22:12](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4932s)** Check the Slack.

**[1:22:18](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4938s)** Did someone do this? Hey. Okay. [laughs]

**[1:22:23](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4943s)** It's almost like someone's

**[1:22:25](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4945s)** No, no, no, but this is not-- Okay, no, no, but this is not what I want, right? Like, I don't want it to run it in a subprocess. I want it to, I want it to evalu- like evaluate the function-

**[1:22:35](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4955s)** Uh-huh

**[1:22:36](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4956s)** ... and then turn it into a ... Is that-- Oh, go up. Oh, Sam, of course. Amazing.

**[1:22:43](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4963s)** Uh, [laughs] Jesus Christ. [laughs] Okay. Um, make it so the add tool function, uh,

**[1:23:04](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4984s)** evaluates the implementation and adds it to the tools, similar to now.

**[1:23:15](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=4995s)** Here's a great reference for how to. That's-- And then we wanna grab-- Was this a good idea? This was a terrible idea. I hope people are enjoying this.

**[1:23:30](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5010s)** Um ... Okay, let's see. Um, and let me just read this, 'cause it might not be that complicated to add in. So

**[1:23:49](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5029s)** I can't-- Okay, it got in the way. No, not Zoom. Where's Slack? [sighs]

**[1:24:17](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5057s)** Was this it? Is this it? [laughs] Okay, I'm gonna, I'm gonna put this on hold for now. It sort of ignored your implementation, Sam. I'm sorry.

**[1:24:33](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5073s)** Um, let's see. So if you have parse function, can I just

**[1:24:40](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5080s)** do this? Does this work? Uh, okay, let's see. I've-- There's a first time for everything. Uh, wrong one. Sub

**[1:24:53](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5093s)** bootstraps. Hi. Um, add a tool that prints hello when called.

**[1:25:11](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5111s)** Call it. Oh, but no, no, no, no, no. Make it print it, not just return it.

**[1:25:27](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5127s)** My heart's pounding. Okay. Um, so say hello tool, call it.

**[1:25:35](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5135s)** Look at that! Look at that. Okay, so now we have-- Yes, I will take a clap for that. We did this together, guys. Um, so this is actually a lot less code than I was expecting, but now we have a system, look at that, it's tiny, um, that can write its own tools.

**[1:25:51](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5151s)** Um, and so, like, maybe we can do something like, you know, um, what is, you know, like, make yourself a little calculator.

**[1:26:05](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5165s)** I can't believe this just worked. Uh, you know, what is

**[1:26:10](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5170s)** two times three times... Can someone check this? Uh, wait, wait, wait. [laughs]

**[1:26:23](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5183s)** Three, four, six, nine, eight. Three, four, six, nine, eights. This is, this is crazy. This is, this is so fun. Uh, yeah, I hadn't done this before, and this is a lot less code than I thought.

**[1:26:34](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5194s)** Look at this. Look, this is all you need. I mean, it's... This is super dangerous code. Like, this, [laughs]

**[1:26:41](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5201s)** this is not good. Don't do this. But it's fun. Uh, I would put this squarely in the fun things. We can, we can now transition to looking at other fun things.

**[1:26:51](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5211s)** Um, they're definitely not as fun as this one, I think. Um, they're just a couple of, like, random things that I've found related to real-time, since I did sort of put it in this, uh, title.

**[1:27:02](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5222s)** So whatever. Okay. These are the two main tricks that I, that I kind of thought were pretty cool, and you might have already seen them. Um, one is if you've ever dealt with, like, the Realtime API,

**[1:27:15](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5235s)** um, like jumping in, uh, before you're done with an idea or, like, done talking or something, um, like, what I was thinking is, like, if, if really what you want is you want it to, like, use the model's own intelligence to decide if you're done talking or not, um, and you can treat our VAD, like our voice

**[1:27:35](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5255s)** detection, as like a trigger-happy version of that. It's like a, it'll always tell you when maybe the user is ready to stop talking. But if you want the model to check, you can have a stay silent function or something else that essentially handles the other side of that, where it's like, okay, we're definitely gonna let you know

**[1:27:53](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5273s)** whenever the user might be done talking, but then you can actually verify with a function call. And so this implementation is, like, super, super simple. You literally just give-- you give the, the function itself

**[1:28:05](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5285s)** to Realtime API and tell it to call it when the user is not quite done talking. And I'm not gonna try to demo this live, like realtime demos are tough, audio is tough, all that fun s- fun stuff's tough.

**[1:28:18](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5298s)** But, um, it works, like, surprisingly well. Uh, if you just describe, uh, uh, I can... You can probably find this tweet. It has the full prompt. But essentially it's like, you can, you can like pause, you can say like, "You know, I've been thinking about," and then like stop, and like it'll get triggered, call stay silent, and

**[1:28:36](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5316s)** then you can keep talking. Um, so pretty, pretty cool, uh, useful thing. Um, and then the other one is also related to Realtime API. And if, again, if you, if you, uh, are following me, you might have already seen this.

**[1:28:49](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5329s)** But, um, someone at DevDay just, like, came up to me and asked me like, "Hey, um, is there a way to like make the Realtime API talk in like a specific way?"

**[1:29:00](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5340s)** Uh, and I was like, [laughs] "I don't know. Let's try it." And so like we had a demo booth, and I sort of pushed someone out of the demo booth and grabbed the laptop, and I was like, "Let's just like try, try this stuff."

**[1:29:10](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5350s)** And apparently, if you ask the model to just-- you give it like a, a script, and you're just like, "Hey, read this out according to these XML tags," um,

**[1:29:19](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5359s)** you can have it follow them. Here, let me, let me find, um,

**[1:29:24](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5364s)** the original, the original one. Yada, yada, yada.

**[1:29:30](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5370s)** Sorry, this is-- I'm not trying to show you the whole timeline. Where is it? Okay, this is the stay silent one. Um...

**[1:29:47](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5387s)** Where is it? Where is it? There we go.

**[1:29:52](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5392s)** Um, uh, it's impossible you'll hear this, right?

**[1:29:58](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5398s)** You guys don't hear this. Yes? No?

**[1:30:03](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5403s)** Uh, we don't hear it.

**[1:30:04](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5404s)** Okay, that's fine.

**[1:30:05](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5405s)** But you can share your computer audio.

**[1:30:08](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5408s)** Can I?

**[1:30:10](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5410s)** It's doing things.

**[1:30:10](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5410s)** I'm, I'm, I'm actually-- I'm not gonna try. It's fine. Um,

**[1:30:15](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5415s)** wait, can I? Seems... No. No, it's fine. Whatever. Anyway, um, yeah, so if you, if you, if you like give it like

**[1:30:25](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5425s)** a script like this, um, we didn't actually train it for this, right? Like this is just a really nice consequence of like behavior. It's technically not function calling, I'm realizing now, but it's like, it's very function calling-esque.

**[1:30:37](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5437s)** It's real time. The title of this talk does include real time, so this is, uh, this is it. Um, I will pause here. I have so much more I can go through, but I wanna give you guys a chance to like ask questions, poke around with some of these ideas.

**[1:30:49](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5449s)** Uh, Swarm is public, you can just try it out. Um, we can also just try creating other functions. Uh, this, this is one of the-- this is easily one of the coolest, like, little programs I've ever made.

**[1:30:59](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5459s)** Um, so yeah. Uh, let, let me see if there's any other questions in the Slack.

**[1:31:14](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5474s)** Uh, da, da, da, da, da. It's a room full of people autocompleting. [laughs]

**[1:31:20](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5480s)** Make... Yeah, yeah, yeah. Okay, let's not do that.

**[1:31:25](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5485s)** Uh, okay, revisiting memory. Let's see. Do you have any suggestions for trying to enforce consistency of stored memories?

**[1:31:33](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5493s)** Identifying inconsistencies and figure out how to resolve them. Okay. And then the second part is, what data structures do you suggest for more structured memory, helping enable more meaningful comparison of objects?

**[1:31:43](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5503s)** I think-- I mean, this question opens, like, you start to go down a path where you can get as complex as you would like, right? Like, like you can start simple, and you can end up with, like, an entire operating system to manage memory, right?

**[1:31:57](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5517s)** There's like a whole range. Um, one way to do... O-off the top of my head, like, one way I can think to do this is, um, when you are about to store memory, do a retrieval, like do search, to find similar memories or like memories that like are semantically similar.

**[1:32:18](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5538s)** Um, and then do an explicit check, uh, with a model to see if like, you know, th- one is like updating or contradicting another, right? An example of this is like, you know, what is the latest state of a project, right?

**[1:32:31](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5551s)** You know, if someone's like, "Is the project..." Like, at some point you say like, "I'm working on the project. Like, it's not ready yet." And it saves that, and then later you're like, you know, "I, um, ha- like the project's done now."

**[1:32:44](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5564s)** Right? Like, those are two contradicting memories. Um,

**[1:32:49](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5569s)** what you can do is essentially, uh, have a timestamp for them, but also when you are about to store the second one or any memory, check for similar ones and create like a direct, like, essentially,

**[1:33:06](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5586s)** um, like node, uh, pointing from the original memory to the new one. And so I guess, I guess what I'm thinking is like that way if anybody asks

**[1:33:23](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5603s)** y- and you surface both, like you can keep both in memory. And when you do like retrieval and semantic similarity, you can surface both. But essentially, you can present like the whole chain of updates.

**[1:33:34](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5614s)** And so you can just present the last one if you want, or you can present the whole chain and the model have so- has some idea of like, you know, maybe if you ask it like, um, you know, how long is this project delayed?

**[1:33:45](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5625s)** Because that was the last you heard about it. But somebody at some point said, "Oh, it's actually done." Um,

**[1:33:51](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5631s)** like if it raises both and has one with a later date, you know, maybe. But if you like, if you've already made this chain explicitly, um, like you can actually represent that, and you can choose to not show the previous ones.

**[1:34:03](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5643s)** So that's one idea. Like I said, there's so many. You can like-- there's so many ways to do this. Uh, and, and like, as soon as I stop talking, you guys walk out, someone's gonna like be like, "Oh, there's actually this, like much easier way that like this idiot didn't think of."

**[1:34:15](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5655s)** So anything you think of probably works. Um,

**[1:34:21](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5661s)** here's a real-time API prompt. Yeah. Cool. Uh, any other, any other questions about anything? Um, it's been like an hour and forty minutes, so happy to, like, keep going with random content.

**[1:34:37](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5677s)** Um, there's a couple demos that I have that are like demoing some public repos that we have that you can use. Um,

**[1:34:47](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5687s)** yeah, but I wanna g- I, I wanna give anyone a chance to like speak up, say something if you want, ask questions.

**[1:34:54](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5694s)** Um, I, I don't see, I don't see a, a lot happening in... Like I can't, I c- you guys are tiny on my screen.

**[1:35:09](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5709s)** Uh, cool. Okay. Then I'll pose this to you. Sorry, what?

**[1:35:15](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5715s)** Oh, no, go ahead. It sounds like you're wrapping up. [laughs]

**[1:35:21](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5721s)** Yeah. The, the last thing we can do, I guess, is like, either I can, um, try and pull up a real-time, uh, demo that shows how to do the o1 stuff, uh, in a, in a slightly easier way.

**[1:35:35](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5735s)** Okay, cool. People wanna do that demo. [laughs] Okay, let's do it. So, um, the reason I'm a little iffy about it is because, yeah, it's real-time, uh, and those demos are tough to do publicly, but, um, there is this repo, openai, um, realtime-twilio-demo,

**[1:35:58](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5758s)** um, that essentially sets up your whole, um, like phone calling assistant. Uh, and it's just works right out of the box. It walks you through the steps. Um, I may end up sharing a, a phone publicly.

**[1:36:12](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5772s)** Don't call it during this demo and don't share it, and I will delete it. But, um, yeah, I trust you guys. So let's see.

**[1:36:25](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5785s)** Okay, so looks like this is already running.

**[1:36:31](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5791s)** Oh, I do have it already running. Okay.

**[1:36:34](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5794s)** Um, oh, never mind. I, I did, uh, I did make it all dots. But yeah, essentially this, um, this little checklist is like live updates. So as you set up the account, as you set up the phone number, as you set up your local web server, et cetera, it'll like get checked.

**[1:36:50](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5810s)** So setting up Twilio and ngrok and everything has been one of the most annoying things I've had to do multiple times, um, related to the real-time API. So this hopefully makes that process like a lot, a lot easier.

**[1:37:00](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5820s)** You can do most of it directly from here, and it lets you know like when things are done. So you don't actually have to do a lot from the Twilio console at all.

**[1:37:07](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5827s)** Um, anyway, so, um, I-- let me show you the back end. So there is a

**[1:37:18](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5838s)** handler function. There we go. Function handlers. So, um, you can either implement tools, uh, locally as a JSON schema, and we can, we can try that really quick. So this is the real-time playground, and I can say like, you know, make a-

**[1:37:36](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5856s)** Function to, you know, get the answer to answers to everything.

**[1:37:45](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5865s)** No params. [laughs] Maybe one param. Okay, so it gave, it gave us this nice little, uh, nice little function. Now we can just paste it in here.

**[1:38:01](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5881s)** Save it. And cool. So now we have this get universe answers. And I can save this configuration and call the phone number.

**[1:38:15](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5895s)** So let's see. Hello? Hello? Okay, this is why I love them.

**[1:38:31](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5911s)** Let me, let me try once more. Okay, let's go. Tool. Paste this. Save changes. Save config. Um.

**[1:38:53](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5933s)** Hello? Hello? I don't think it's happy. Is someone else-- No, I didn't show the number. Hello? Okay.

**[1:39:08](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5948s)** It's not working. That's fine. Sort of expected it. Um, essentially what you can do, like, when you, when you use this, um, it's cool because these tools you can either specify local ones with schema and they appear here, or you can define them in the back end.

**[1:39:24](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5964s)** Um, so if you define them in the back end, you can actually give, like, code to execute. Um, if not, they'll just show up here, uh, and you can enter in, like, what the response will be, uh, like a mock response.

**[1:39:34](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5974s)** Um, but you can also, like, set up back-end functions that will actually get handled in the back end. Uh, the sample one is, like, a real implemented get weather one.

**[1:39:43](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5983s)** But as you can see, there's like-- it's pretty straightforward to implement, like, the o1 one. Now, the main difference between the Realtime API here and, like, what we were doing before is the Realtime API does actually allow asynchronous functions natively.

**[1:39:59](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=5999s)** So you can-- the model can call a function, um, get no response, and you can keep talking with the model, um, until a response is back. So that, that is behavior that, like, we specifically had to teach the real-time models, because unlike a chat conversation, you can't really enforce, um, like, you can't really halt the whole conversation

**[1:40:21](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=6021s)** until the function response comes back. So we had to do that for, for, for launch. Um, because originally when we hadn't done that, you know, it-- we hadn't ever shown it how to do asynchronous functions, so it just couldn't, couldn't handle them correctly.

**[1:40:35](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=6035s)** Anyway, sadly, uh, demo didn't quite work. Maybe I can try this one more time. We'll see.

**[1:40:40](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=6040s)** Third time's a charm. Hello? Hello?

**[1:40:59](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=6059s)** No. Okay, great. Anyway, um, I believe that is most of what I wanted to cover today.

**[1:41:11](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=6071s)** Um, I'm gonna play with this hyper unsafe function-making agent a bit. But, um, yeah, thank you all for coming. I'll hang around for questions for a bit if anyone has any.

**[1:41:23](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=6083s)** Otherwise, I think we're ending a little bit early. Um, like I said, yeah, mo-most of you can, can hang out or, or leave as you please. Um, but I'll-- maybe I'll call it wrapped up here.

**[1:41:36](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=6096s)** Um, maybe what we can do is if you're interested, you can stay and, like, hack on some of the stuff that you saw. I'm happy to hang around, uh, and answer questions as well.

**[1:41:46](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=6106s)** So thank you all for coming. Uh, hope you, hope you got something out of this.

**[1:41:58](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=6118s)** Um, Anup is also here, uh, to help you folks.

**[1:42:03](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=6123s)** Uh, otherwise, Ilan, I guess you can share your screen a little bit in case people have questions.

**[1:42:09](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=6129s)** Mm-hmm. I'm actually gonna dump this, but this may be a really bad idea. But, um,

**[1:42:15](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=6135s)** here you go. Here's the code for the super unsafe self, like, tool writing agent. [laughs]

**[1:42:34](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=6154s)** And I'm probably gonna stop sharing my screen.

**[1:42:38](https://www.youtube.com/watch?v=KUEmEb71vzQ&t=6158s)** Um, yeah, I can, I can, I can share the repo and the slides. There's not a lot on the slides, but yeah, I'm happy to, happy to share them after.
