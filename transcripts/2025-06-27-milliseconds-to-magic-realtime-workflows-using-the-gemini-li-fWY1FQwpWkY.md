---
title: "Milliseconds to Magic: Real‑Time Workflows using the Gemini Live API and Pipecat"
video_id: "fWY1FQwpWkY"
url: "https://www.youtube.com/watch?v=fWY1FQwpWkY"
upload_date: "2025-06-27"
date_precision: "exact"
duration: "21:43"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3601
---

# Milliseconds to Magic: Real‑Time Workflows using the Gemini Live API and Pipecat

[Watch on YouTube](https://www.youtube.com/watch?v=fWY1FQwpWkY) · uploaded 2025-06-27 · 21:43 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/fWY1FQwpWkY-milliseconds-magic-real-time-workflows-using))

## Transcript

**[00:00](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=0s)** [on hold music] So voice is the most natural of interfaces.

**[00:20](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=20s)** Humans are storytellers, talkers, listeners, conversationalists. We think out aloud. We learn to talk before we learn to read, and most of us talk faster than we type.

**[00:38](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=38s)** We express emotion through our voices, and we use sound to understand the world around us.

**[00:46](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=46s)** We've been working together for the past few months, uh, Shrestha from the angle of models and APIs, and me from the application layer and agent framework direction. And I think we both believe that voice is a critical and universal building block for the whole next generation of, of GenAI, especially at the UI level, but more generally as

**[01:04](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=64s)** well. I mean, those of us who are early adopters of personal voice AI talk to our computers all the time. Uh, we think of the LLMs we talk to as sounding boards and coaches and interfaces to everything that lives on our devices and in the cloud.

**[01:18](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=78s)** And this is not just an early adopter phenomenon, right? Like we already have voice agents deployed at scale. Language translation apps that translate between a patient and a doctor, directed learning apps that a fourth grader can use to learn a topic they want to, speech therapy apps, and copilots that help people navigate complex enterprise software.

**[01:43](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=103s)** One of the things we see in our work with customers at Daily is it's pretty common for people not to realize that they're talking to a voice agent on a phone call, even when you tell them at the beginning of the phone call that they're talking to an AI.

**[01:57](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=117s)** Yeah, and kids born today will probably take all of this for granted, but those of us who are living through this evolution of talking computers, this can sometimes feel like magic.

**[02:08](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=128s)** But of course, anybody who's seen a really great magician prepare a magic trick knows that the magic is just the interface. There's a lot of hard work that goes into creating that magic trick.

**[02:24](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=144s)** So here's a partial list of the hard things that done right collectively add up to that magic. So real-time responsiveness, which we've all in this whole track all day talked about as the foundation thing you have to get right or voice AI is unworkable, through the things that we're just starting to experiment with, like generating dynamic user

**[02:42](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=162s)** interface elements for every conversational turn. These are the things we've been hacking on and thinking about together for the past few months. And we're not gonna go over all of these today, although we did have a little extra time in the session, right, Thor?

**[02:54](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=174s)** Thor said we could talk for like a couple hours maybe.

**[02:56](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=176s)** Yeah.

**[02:57](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=177s)** Um, but we do have a framework that we thought would be useful to share with you, a framework that sort of maps onto how we've worked together from the model layer all the way up.

**[03:07](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=187s)** Yeah, and this barely scratches the surface, but here are the layers of the voice AI stack. So at the bottom, underpinning everything, you have the large language models, uh, that frontier labs like DeepMind work on.

**[03:20](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=200s)** Then above that, you have carefully designed, but at this stage, constantly evolving real-time APIs. Google's version is called the Gemini Live API. Um, above the APIs are the orchestration libraries and frameworks like Pipecat that help to manage and abstract away the complexity of building these real-time multimodal

**[03:45](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=225s)** applications. And then, of course, at the top of the stack, you have the application code.

**[03:52](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=232s)** For each of the hard things we listed on the previous slide, the code that implements that hard thing lives somewhere in that stack. So one of the ways we think about this is that there's a map, and you can sort of think about it two-dimensionally maybe.

**[04:04](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=244s)** There's the where does the code live that kind of solves the hard problem that you're, you know, you're thinking about as a voice agent developer, where in the stack, and then how mature is our solution to that right now?

**[04:17](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=257s)** Yeah. Basically, how solved is this thing? And what we've tried to do here is map all of these various things that you need to get right on a right to left axis of maturity.

**[04:29](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=269s)** And there are a couple of things that are kinda top of mind for me about this mapping. One is that I don't think of any of these things as more than about 50% solved.

**[04:36](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=276s)** Totally arbitrary, like, personal thing. Shrestha and I just argued about it a little bit.

**[04:40](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=280s)** Yeah.

**[04:40](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=280s)** Like, what's the right way to represent that on this slide? But what we're trying to say is basically it's early. It's early for voice AI, and there's a lot of work to do at every part of the stack to get to that universal voice UI we're imagining.

**[04:55](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=295s)** Yeah. And secondly, um, as this technology matures, and we've already seen some of this happening, um, the capabilities tend to move down the sto- stack. So what might happen is in your one-off individual applications, you might write some code to solve a specifically difficult challenge.

**[05:14](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=314s)** Now, if enough people expe- experience that challenge, then that tends to get built into the orchestration libraries and frameworks, and then eventually make its way into the APIs. But indi- independently all-- of all of that, the models themselves are getting more and more generally capable.

**[05:33](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=333s)** I mean, we just talked about semantic voice activity detection in the previous talk. So...

**[05:39](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=339s)** Yeah. This is like a great boo-- like follow on to Tom's talk a-about, about turn detection because I think turn detection is a perfect example of this. So, like, I built some of the first talk to an LLM voice AI applications, uh, a little over two years ago now, and I tried to solve turn detection right there

**[05:54](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=354s)** in the application code because there weren't any tools yet for it. A few months later, we built what we thought were pretty generalized at the time, state-of-the-art turn detection implementations into Pipecat, so moved down the layer into the framework.

**[06:08](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=368s)** Now, Shrestha has turn detection in the multimodal live API sort of inside the surface area of those same APIs that are doing inference and other things for you. And I think all of us, as Tom said, expect the models over time to just do turn detection for us.

**[06:24](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=384s)** And all those hard things, I mean... It, it varies depending on exactly what you're talking about of that long list we put, uh, together on that slide. But in general, I think everything is moving down the stack, and then more and more interesting use cases are creating more things to put sort of at the top of the

**[06:40](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=400s)** stack.

**[06:41](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=401s)** Yeah. I will say we have server-side turn detection built in, but we also allow you to turn off tu- turn detection and use models like, uh, Daily and, uh, LiveKit.

**[06:53](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=413s)** So should we start with the demo?

**[06:56](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=416s)** Yeah, we can. We do have a demo to show you. Um, a- and it's, it's sort of a demo of some stuff I've been using in my own life every day for the last year or so.

**[07:07](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=427s)** Uh, I've been experimenting with talking to my computer and my phone as much as I can to do various things, um, as you can imagine, 'cause I post about it probably too often on social media.

**[07:17](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=437s)** And o- one of the things that's become really sticky for me is, uh, is kind of managing my priorities in, like, a very loose way with voice AI. Uh, these days, the conversations I have with my phone and my computer often tend to be in this sort of funny and interesting and new gray area for me between,

**[07:32](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=452s)** like, a to-do list and brainstorming or kind of trying to work stuff out. Um, and because I write this code for myself and am always messing with it, this is definitely a cobbler's children never wear shoes situation.

**[07:46](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=466s)** Like, I don't have unit tests. I don't have evals for this code. I'm always using, like, Shrestha's latest models. I'm always using some bleeding edge branch of Pipecat. So what I thought would be fun to do is fire up a version of this code, have Shrestha talk to it, and see what breaks.

**[08:03](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=483s)** And then maybe we can talk about, like, where those bugs are and, like, how I could have done better next time.

**[08:10](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=490s)** Yeah. I will say, having played with this, there's quite a lot of variation in how the model behaves, so we'll see where we get today.

**[08:19](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=499s)** One thing that I think is interesting is as I write more and more of this code, I keep relearning the lesson that the way the models drive the whole application cycle is very different from my traditional programmer's view of things.

**[08:33](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=513s)** So half the things I'm sure you encountered when you were, like, playing with this are the model did something that my code actually didn't expect. That might have been bad, but it might actually have been good, and it's a whole sort of adjustment to how we think about these applications.

**[08:45](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=525s)** Yeah. There's definitely pleasant surprises also.

**[08:50](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=530s)** I am ready.

**[08:52](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=532s)** Okay. Do I talk?

**[08:54](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=534s)** I think you can just talk, and I don't think I can mute it 'cause I don't know how to use the mouse backwards very well. [laughing]

**[09:01](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=541s)** Okay.

**[09:01](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=541s)** Yeah.

**[09:02](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=542s)** I just need to be a bit-

**[09:02](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=542s)** You can talk whenever you're ready. [laughs] No problem.

**[09:05](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=545s)** You can step around in front of the-

**[09:06](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=546s)** I'm here to help whenever you need. Yep. I can hear you loud and clear.

**[09:11](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=551s)** All right. Okay. So-

**[09:14](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=554s)** What can I help you with today?

**[09:16](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=556s)** Yes. Can you help me create a grocery list for asparagus pizza?

**[09:23](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=563s)** Absolutely. Got it. Pizza ingredients are added to your grocery list. Anything else?

**[09:28](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=568s)** No. Can you list out the pizza ingredients for asparagus pizza, though?

**[09:35](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=575s)** Sure. I've updated the grocery list to include pizza crust, mozzarella cheese, tomato sauce, and asparagus.

**[09:42](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=582s)** Anything else? Would you add anything else to the list?

**[09:51](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=591s)** I've added garlic and olive oil to the list. Does that sound right?

**[09:56](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=596s)** That sounds perfect. All right. Now let's create my reading list. So-

**[10:01](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=601s)** Great. Uh-

**[10:03](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=603s)** Can you create a-

**[10:04](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=604s)** I'm just start adding to your reading list.

**[10:05](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=605s)** Okay, great. [laughs]

**[10:06](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=606s)** Absolutely. What books would you like to have?

**[10:08](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=608s)** Turn detection. Yeah. [laughing]

**[10:10](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=610s)** Yeah.

**[10:10](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=610s)** Uh, okay. Reading list. Um, uh, can you add the f- Could... Please add the first book, "Dream Count," and can you look up the author?

**[10:20](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=620s)** Okay. I've added "Quick" to your reading list.

**[10:22](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=622s)** No, that was not the book I wanted to add. Please add the first book, "Dream Count," and look up the author for me. [laughs]

**[10:37](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=637s)** Hey, are you there?

**[10:40](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=640s)** Segmentation fault.

**[10:43](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=643s)** Got it. "Segmentation Fault" is added to your reading list. [laughing] What's next? [laughing]

**[10:49](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=649s)** That is, uh... I guess I'll have to... [laughing]

**[10:55](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=655s)** It clearly couldn't find the author for that one. [laughing]

**[10:59](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=659s)** But let's try one last time. Okay. One more book, "Dream Count," and can you look up the author?

**[11:10](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=670s)** Hey, are you there?

**[11:13](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=673s)** Segmentation. [laughing] [laughs]

**[11:16](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=676s)** Shit.

**[11:17](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=677s)** Okay. "Segmentation" has been added to your reading list. [laughing]

**[11:21](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=681s)** It just likes your voice better than mine.

**[11:25](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=685s)** All right. No. "Segmentation Fault" is great, but I would really like to read "Dream Count." Can you add "Dream Count"?

**[11:39](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=699s)** All right. Hey, are you still there?

**[11:43](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=703s)** Yes. I'm still here. How can I help you?

**[11:46](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=706s)** Okay. Can you add the second and third books of the Three Body Problem trilogy?

**[11:53](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=713s)** Sure. The second and third, both "Segmentation Fault" and se- [laughing] While segmentation could be about dividing things into parts-

**[11:59](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=719s)** Can you add the second and third books of the Three Body-

**[12:03](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=723s)** ... which can also be a computer science concept. Is there anything else I can help you with?

**[12:07](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=727s)** I swear it worked much better 10 times last night. Um-

**[12:13](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=733s)** I apologize if my performance isn't up to par today. [laughing] Is there anything specific you'd like me to try again?

**[12:19](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=739s)** Well, maybe you can try... All right. But, but, um, let's recover here.

**[12:26](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=746s)** Please add the second and third books of the Three Body Problem trilogy

**[12:35](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=755s)** You want to add the second and third books of the "Three Body Problem" trilogy.

**[12:40](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=760s)** I just-

**[12:40](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=760s)** I've added-

**[12:41](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=761s)** I just wanna point out that it did look up the names and find it. Uh, let's see if it'll call out-- co-cooperate.

**[12:48](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=768s)** It does a Google search, right?

**[12:48](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=768s)** Yeah.

**[12:49](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=769s)** A compound Google search with the-

**[12:50](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=770s)** This one might be in its training data 'cause it's a bit older, but the Dream Count one, which it was spectacular on last night, it did a Google search because it's a new book.

**[13:02](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=782s)** All right. Let's move on. Can you create a new list for me called work tasks?

**[13:10](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=790s)** So first item, I would like to say, "Create H2 roadmap by end of day Friday."

**[13:17](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=797s)** Got it. Create H2 roadmap by end of day Friday is added to your work list.

**[13:22](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=802s)** I don't see it. Can you show me on the screen?

**[13:26](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=806s)** I've displayed the work list for you.

**[13:28](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=808s)** All right.

**[13:28](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=808s)** You should see-

**[13:30](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=810s)** Let's add another item. Um-

**[13:32](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=812s)** Okay.

**[13:33](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=813s)** Fi-finish-

**[13:34](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=814s)** What's the next item?

**[13:34](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=814s)** ... writing podcast script by end of day Thursday, and can you add the exact date?

**[13:42](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=822s)** Okay. I've added finish writing podcast script by end of day Thursday to your work list. You should-

**[13:47](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=827s)** What's the exact date for end of day Thursday?

**[13:51](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=831s)** Today is Wednesday, June fourth, twenty twenty-five. So end of day Thursday is June fifth, twenty twenty-five.

**[13:59](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=839s)** Can you add that to the list?

**[14:02](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=842s)** Yes. I've added the exact date to the work list.

**[14:05](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=845s)** All right.

**[14:05](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=845s)** It now says, "Finish writing podcast script by end of day Thursday-

**[14:09](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=849s)** Perfect. Perfect

**[14:09](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=849s)** ... June fifth, twenty twenty-five."

**[14:11](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=851s)** Can you-

**[14:11](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=851s)** Is there anything else you'd like to add to the list?

**[14:13](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=853s)** Yes, actually.

**[14:14](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=854s)** Or anything el-

**[14:14](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=854s)** Yes, I would. Can you combine my grocery list, my reading list, and my work list and split them into two lists: personal tasks and work tasks?

**[14:29](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=869s)** I've combined your grocery list, reading list, and work list. They are now displayed on the screen as separate lists.

**[14:36](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=876s)** Why are garlic oil-- garlic and olive oil separate from pizza ingredients? Can you f-flesh out the grocery list, please?

**[14:47](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=887s)** You're right. I've updated the grocery list to include garlic and olive oil as part of the pizza ingredients.

**[14:52](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=892s)** All right. And can you consolidate the work list? W-- I see two on the screen.

**[14:59](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=899s)** You're right. I apologize for the duplication. I've consolidated the work list to a single entry. You should now see the updated list on the screen.

**[15:07](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=907s)** Okay. And then finally, can you do the following? Can you assign grocery list to Kwin, reading list to Shrestha, with the exception of Segmentation Fault, which Kwin will read, and work list to Shrestha?

**[15:25](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=925s)** I understand you want to assign the grocery list to Kwin, the reading list to Shrestha, except for Segmentation Fault, which Kwin will read, and the work list to Shrestha as well.

**[15:34](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=934s)** Is that correct?

**[15:34](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=934s)** Can you show that on the screen?

**[15:39](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=939s)** I've updated the lists to show the assignments you specified. You should now see the updated lists on the screen.

**[15:45](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=945s)** And you've spelled my name correctly, which was the harder name, but you spelled Kwin incorrectly. Um, but okay. We'll-- d- we're out of time here. Okay. So if we want...

**[15:57](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=957s)** The final thing here is we would like to have a nice background for this app. So can you-

**[16:04](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=964s)** I apologize for spelling your...

**[16:06](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=966s)** Okay. Could you help us generate... Actually, I'll be more assertive. Please generate a, an app that has the words "Hello World" jumping up and down on the screen with the colors of Google, and then we also want two neon green ASCII cats which are animated.

**[16:32](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=992s)** I'm now generating an app with "Hello World" jumping up and down in Google colors and two animated neon green ASCII cats. It may take a moment for the app to appear on your screen.

**[16:51](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1011s)** The tension. [audience cheering] [audience applauding]

**[17:07](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1027s)** So yeah, there you have the Google colors and the cats from Pipecat. So with that, I'll hand it over to Kwin.

**[17:16](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1036s)** So first, thank-- Or you should go back to your pride of place right in the middle. Um, thank you for being such a good sport. Uh, very messy code on my part, including things like basically no instructions to the LLM about how to display text on the screen, and just telling it it has a function that can

**[17:31](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1051s)** pla-- display text on the screen, and it sort of guesses and learns in context, as you can tell from Shrestha, about when it should clear the screen, 'cause there's an optional clear argument to the add text to the screen function.

**[17:43](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1063s)** And it's super impressive, but also super jagged frontier about whether it kinda can intuit what you wanna do in those contexts. So thank you for, like, doing this, 'cause this is what I do all the time with this code, trying to figure out, like, what these models can do and what kind of code you have to write

**[17:59](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1079s)** and what you don't have to scaffold for them to do well.

**[18:02](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1082s)** Yeah, and it's been, you know, p-playing with this, every turn is different, and it's interesting to see the things that it struggles with, like your name Even if I spell out the exact letters, it somehow really wants to spell Kwin the way it spells.

**[18:19](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1099s)** I think it also, um, I mean, turn detection, as we saw, there's a lot of work that can be done of, of course there. Um, and I'm trying to remember.

**[18:28](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1108s)** There's... And there's of course a lot of variation, and sometimes here, like, there are times when it gets the grocery list perfect and, you know, combines the list perfectly, and sometimes it's a bit in the middle, like here.

**[18:39](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1119s)** And the way this code works is it just, for a given, like, session, it loads lots and lots and lots of previous conversational sessions in user assistant, user assistant sort of messages.

**[18:48](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1128s)** Does sometimes, depending on the version of the code I've sh- like, got running, it summarizes a little bit. Sometimes it doesn't. So we really are leaning on the intelligence of the LLM to do all of the sort of contextual understanding about what we mean by a list, what we mean by the context in that, in which we

**[19:05](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1145s)** are talking about that list. It is super amazing that it, that it works at all, basically, in my mind. And it's all voice-driven, and it's all multimodal from the ground up.

**[19:13](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1153s)** Um, we have a whole nother video we can show, but I, I definitely think we're, we're out of time. So we will-

**[19:18](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1158s)** You have time to do the final talk, and everyone seems to be excited, so...

**[19:22](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1162s)** Gonna show one minute of video.

**[19:23](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1163s)** Maybe should we talk about our grandmothers?

**[19:25](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1165s)** Oh, yes. I totally forgot that part.

**[19:26](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1166s)** Sure.

**[19:26](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1166s)** Sorry. Let's skip past the demo where it gets the grocery list perfect. Um [laughs].

**[19:30](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1170s)** You th- I, I think maybe, maybe this crowd-

**[19:31](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1171s)** I am ready

**[19:31](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1171s)** ... would like to see that demo, so. [laughs]

**[19:33](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1173s)** No, no, that was great. Um, so this has been fun for me to work on 'cause, like, it's so relevant to my everyday life. But and Shrestha and I were talking about it, and I think there's actually something else that really kind of hooked me that she said.

**[19:46](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1186s)** Yeah. So, you know, um, my grandmother was [REDACTED:origin], of course, and she used to wear this cloth garment called a sari, and her way of reminding herself when she had to do things was tying knots on the sari.

**[19:59](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1199s)** Uh, of course, um, and then I was chatting with Kwin, and what was incredible is apparently his grandmother in North Carolina, so very different from Calcutta in India, used to, uh, tie strings around her fingers.

**[20:12](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1212s)** Um, and firstly, you know, this is kind of incredible. You know, no matter how many continents separate us, like, smart people come up with the same generally intelligent patterns.

**[20:22](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1222s)** But it's also incredible how technology allows humans to evolve. Now, the, the one problem with either the knots or the strings is you knew you had to remember something, but you didn't know what it was, so you still relied on your memory.

**[20:37](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1237s)** And, you know, ultimately, that's why I do the work I do at Google because I want to build the technologies that enable, you know, an infinite world of creative possibilities tomorrow or even today across continents.

**[20:54](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1254s)** Um, and I just wanna say that we believe that voice is the most natural of interfaces, and there will come a world where most of the interaction with language models will happen via voice.

**[21:06](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1266s)** And the Gemini models are trained to be multimodal from the ground up, so of course they ingest text, voice, but also images and video. So if you have any questions about Gemini, please reach out to me on, on X, on LinkedIn, email, wherever.

**[21:24](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1284s)** Happy to work with builders like yourself.

**[21:27](https://www.youtube.com/watch?v=fWY1FQwpWkY&t=1287s)** Yeah. Thanks for coming to the talk, and we would love to see what you build with these models and APIs. [audience applauding] [upbeat music]
