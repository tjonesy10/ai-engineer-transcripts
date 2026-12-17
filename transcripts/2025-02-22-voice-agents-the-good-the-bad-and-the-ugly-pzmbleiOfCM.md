---
title: "Voice Agents: the good, the bad, and the ugly"
video_id: "pzmbleiOfCM"
url: "https://www.youtube.com/watch?v=pzmbleiOfCM"
upload_date: "2025-02-22"
date_precision: "exact"
duration: "18:48"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3912
---

# Voice Agents: the good, the bad, and the ugly

[Watch on YouTube](https://www.youtube.com/watch?v=pzmbleiOfCM) · uploaded 2025-02-22 · 18:48 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/pzmbleiOfCM-voice-agents-good-bad-ugly))

## Transcript

**[00:02](https://www.youtube.com/watch?v=pzmbleiOfCM&t=2s)** Hey, everyone. My name is Eddie Siegel. I'm the CTO at Fractional AI. Uh, and today I'm here to talk to you about AI voice agents and, uh, all the challenges we've run into building with them and ways we've been able to work around those challenges.

**[00:15](https://www.youtube.com/watch?v=pzmbleiOfCM&t=15s)** So to start, uh, voice models are just generally tough to wrangle. I mean, building with LLMs is tough to begin with, right? They hallucinate. They're generally difficult to evaluate.

**[00:24](https://www.youtube.com/watch?v=pzmbleiOfCM&t=24s)** Coming up with metrics to know how well your system works is really challenging, especially if you're dealing with something that is conversational in nature, where there's no objective metric to know how well you did or how poorly you did in a particular interaction.

**[00:36](https://www.youtube.com/watch?v=pzmbleiOfCM&t=36s)** And latency is challenging for many different kinds of applications that leverage LLMs. They're especially, uh, it's an especially important challenge when you're dealing with conversational UIs that are meant to, to be, uh, sort of fluid the way a human conversation would be fluid.

**[00:51](https://www.youtube.com/watch?v=pzmbleiOfCM&t=51s)** And when we're dealing with audio, uh, and these voice agents, everything's on hard mode. You deal with all these existing, uh, AI problems, plus you're trying to deal with things like transcription, which is not as straightforward as you might think.

**[01:04](https://www.youtube.com/watch?v=pzmbleiOfCM&t=64s)** You're dealing with a streaming environment instead of the sort of batched back and forth, uh, uh, kind of interaction that you get with text, and this all makes it really, really hard to do development.

**[01:14](https://www.youtube.com/watch?v=pzmbleiOfCM&t=74s)** So let's go into a case study with an actual application that we built recently so that we can see in practice why the, the sort of theory, uh, was not exactly what we encountered in practice.

**[01:24](https://www.youtube.com/watch?v=pzmbleiOfCM&t=84s)** Um, so for this case study, we're, we're talking about, uh, automating this sort of consulting style of, of interview. And what I mean by that is like going into big companies and interviewing employees there to learn information.

**[01:38](https://www.youtube.com/watch?v=pzmbleiOfCM&t=98s)** It's not, not interview as in a job interview, but interview as in, let me go, uh, into some Fortune 500 company and understand how people are doing their jobs.

**[01:45](https://www.youtube.com/watch?v=pzmbleiOfCM&t=105s)** This is a thing that consultants do all the time. When they're trying to research how something works within a company, they have to go in and do this sort of in-depth qualitative research where they're going and meeting with employees at a company and asking them questions.

**[01:57](https://www.youtube.com/watch?v=pzmbleiOfCM&t=117s)** It's a pretty expensive process. Uh, you know, if I wanna send a bunch of consultants into Coca-Cola to ask employees about things they're doing, the consultants have to spend a whole bunch of time.

**[02:07](https://www.youtube.com/watch?v=pzmbleiOfCM&t=127s)** It's very inefficient. You've got people's schedules to line up and do the sort of, you know, how do, how do you cram a calendar full of these interviews back to back?

**[02:13](https://www.youtube.com/watch?v=pzmbleiOfCM&t=133s)** Lots of overhead, but it's necessary. This is a kind of a difficult thing to automate, right? You might think, why not just send them, uh, you know, a form to fill out or something?

**[02:22](https://www.youtube.com/watch?v=pzmbleiOfCM&t=142s)** And there's certain cases where you probably can, but in a lot of cases, you need the human touch, right? You need the interviewer to, to be navigating, you know, when do I sort of improvise?

**[02:31](https://www.youtube.com/watch?v=pzmbleiOfCM&t=151s)** How do I build trust? What follow-up questions do I wanna ask? Um, and also people being interviewed answer differently when they're asked to type out, uh, questions to specific or answers to specific questions.

**[02:43](https://www.youtube.com/watch?v=pzmbleiOfCM&t=163s)** Whereas like if they're given the freedom to just ramble, they often say more stuff. And so the goal here is let's build an AI interview agent that can replace this function here, where our AI system should conduct interviews just like a human would conduct these interviews.

**[02:58](https://www.youtube.com/watch?v=pzmbleiOfCM&t=178s)** It should feel less like filling out a form and more like having a conversation. But our system will be able to interview hundreds of people at once and not deal with this sort of scheduling issue and the high cost of sending consultants into a company.

**[03:09](https://www.youtube.com/watch?v=pzmbleiOfCM&t=189s)** Um, and one nice outcome of the system should be that we get automatic transcription of what happened during the conversation so that later on we can extract whatever data we need to extract, uh, and aggregate it across all these different interviews.

**[03:23](https://www.youtube.com/watch?v=pzmbleiOfCM&t=203s)** Uh, so let me just dive into a quick demo and show you what we ended up building so you can see what it looks like in practice.

**[03:29](https://www.youtube.com/watch?v=pzmbleiOfCM&t=209s)** So here I just set up a test interview that's gonna ask me just a, a few basic questions like, you know, who I am and, and what I'm here to do.

**[03:35](https://www.youtube.com/watch?v=pzmbleiOfCM&t=215s)** But on the back end, this can be configured with all sorts of different sort of use cases that we'd have in mind.

**[03:43](https://www.youtube.com/watch?v=pzmbleiOfCM&t=223s)** Hello. Let's begin. What is your name and role in your organization?

**[03:50](https://www.youtube.com/watch?v=pzmbleiOfCM&t=230s)** Hi, I'm Eddie Siegel. I'm the CTO at Fractional AI.

**[03:58](https://www.youtube.com/watch?v=pzmbleiOfCM&t=238s)** Pleasure to meet you, Eddie. As we continue, I'm curious to know what you hope to accomplish with this interview. What are your main goals?

**[04:06](https://www.youtube.com/watch?v=pzmbleiOfCM&t=246s)** Mainly, I just want to show a quick demo of what your capabilities are so that I can talk about what it took to build you.

**[04:12](https://www.youtube.com/watch?v=pzmbleiOfCM&t=252s)** Got it. You'd like to showcase a demo of what I can do and discuss what went into creating me. That's a clear goal. Shall we move on to another question, or is there anything else you'd like to add?

**[04:26](https://www.youtube.com/watch?v=pzmbleiOfCM&t=266s)** No, I think that's all I got from my end. Thanks.

**[04:31](https://www.youtube.com/watch?v=pzmbleiOfCM&t=271s)** Thank you for taking the time to talk to me, Eddie. It was great hearing about your role and your intentions to showcase a demo of my capabilities. I'm looking forward to being a part of your demonstration.

**[04:46](https://www.youtube.com/watch?v=pzmbleiOfCM&t=286s)** So now you see what the final product looks like, we can talk a little bit about how we started building something like this. And when we first started, we figured there's this great OpenAI Realtime API that lets you build, uh, uh, you know, voice agents like this.

**[04:59](https://www.youtube.com/watch?v=pzmbleiOfCM&t=299s)** Um, and we just did the naive starting thing. We integrated with the OpenAI API. We built a big prompt that explains, you know, you're trying to conduct this kind of interview, and it tells them all these things about the interview, and then puts all the interview questions we might wanna ask into the prompt and tries to explain

**[05:15](https://www.youtube.com/watch?v=pzmbleiOfCM&t=315s)** how to navigate asking those questions. Um, the problem is, like, we quickly realized that we wanted some additional functionality here, and the f-- one of the early things we realized we wanted was we wanted to show a little roadmap on the side of the screen that, that shows the list of questions you're gonna be asked, which one's

**[05:30](https://www.youtube.com/watch?v=pzmbleiOfCM&t=330s)** being asked right now, and ideally would let you click on this and jump around from question to question. Um, and this really just was not well suited to the monolithic prompt approach that we had at the beginning because there's really no way to know what question the LLM is currently asking, and it's difficult to sort of coax

**[05:47](https://www.youtube.com/watch?v=pzmbleiOfCM&t=347s)** it into moving around and, and asking a different question if they do click around. So something we introduced here was, let's just ask one question at a time, put that one question into the prompt that we're sending to the LLM, uh And then introduce some tool use here where we give the LLM access to a tool where

**[06:03](https://www.youtube.com/watch?v=pzmbleiOfCM&t=363s)** it can say, "I want to move on to the next question now." And when it says it wants to move on, on to the next question, then we'll feed it the next tool, sort of determine-- Oh, sorry, the next question deterministically.

**[06:14](https://www.youtube.com/watch?v=pzmbleiOfCM&t=374s)** And then we also added some additional prompts that we inject into the stream with the LLM in the case where the user just clicked around in this roadmap so that the LLM can be made aware, uh, the user is, you know, we're moving on to this question because the user clicked next or because the user skipped around.

**[06:32](https://www.youtube.com/watch?v=pzmbleiOfCM&t=392s)** And so this is what it ends up looking like on our back end. We have different prompts for what happens when a user's revisiting a question, what's happening when a user is skipping to something new, uh, and this enables some really cool behavior.

**[06:42](https://www.youtube.com/watch?v=pzmbleiOfCM&t=402s)** When we skip around the, uh, the agent can now do things like saying, "Sure, let's move on to, you know, XYZ. We can come back to that later," or, "Let's go revisit that question we were talking about, about A-ABC."

**[06:56](https://www.youtube.com/watch?v=pzmbleiOfCM&t=416s)** Very quickly, once we started playing with this and actually using this in practice over and over again, we found that the LLM had a real tendency to, to go down these rabbit holes where, you know, now that we gave it this tool to use to say, "I want to move on to the next question," it was hard

**[07:10](https://www.youtube.com/watch?v=pzmbleiOfCM&t=430s)** to get it to call that tool the appropriate amount of time. LLMs just love chit-chatting and asking follow-up questions and digging down rabbit holes and being very encouraging about things that they hear.

**[07:21](https://www.youtube.com/watch?v=pzmbleiOfCM&t=441s)** Uh, and so this resulted in sort of a reluctance to move on to the next question. Uh, and if we forced it too hard, then we would eliminate its ability to improvise at all, which is obviously not what we want.

**[07:32](https://www.youtube.com/watch?v=pzmbleiOfCM&t=452s)** So we introduced at this point an additional background agent that's listening to the conversation and running a separate side thread to decide with a totally separate call to a te-- non-voice text-based LLM based on the transcript right now, do we think we're kind of like off track or on track?

**[07:47](https://www.youtube.com/watch?v=pzmbleiOfCM&t=467s)** And we call this the Drift detector agent. And so this is like a totally separate prompt, and it's just looking through the history, and it's trying to decide, how are we doing?

**[07:56](https://www.youtube.com/watch?v=pzmbleiOfCM&t=476s)** Are we on topic? Are we off topic? Is, has the question we're trying to a-ask been answered, and is it time to move on? And when we get back a result that says pretty strongly it's time to move on, we can prevent this sort of rabbit holing from continuing any further by like forcing the tool use and

**[08:11](https://www.youtube.com/watch?v=pzmbleiOfCM&t=491s)** s-- you know, flipping the flag on the API call to OpenAI to say, "Okay, you have to use this tool now and have to move on to the next question."

**[08:21](https://www.youtube.com/watch?v=pzmbleiOfCM&t=501s)** Broadly, it's pretty hard to get these human-like interviews tuned into the right place. They're always either like following up too little or following up too much. You want them to be able to rephrase questions, but sometimes they rephrase them in ways that are not conducive to the overall interview.

**[08:35](https://www.youtube.com/watch?v=pzmbleiOfCM&t=515s)** And because of our approach of, uh, you know, giving it one question at a time, it doesn't always know what the whole interview is gonna be like. Um, and also this linear flow, the only thing I can do is decide to go on to the next question, is pretty restrictive.

**[08:49](https://www.youtube.com/watch?v=pzmbleiOfCM&t=529s)** It's either digging in really hard into the question it's on, or it's saying, "Okay, give me what's next." Um, and this sort of limited the, the natural flow of the conversation.

**[08:59](https://www.youtube.com/watch?v=pzmbleiOfCM&t=539s)** And so we introduced some things to try and correct for this even further.

**[09:04](https://www.youtube.com/watch?v=pzmbleiOfCM&t=544s)** Um, the first is we added goals and priorities as a first-class concept, uh, in the sort of plan for the interview. So rather than just telling the LLM, "Here's this-- the question you're asking right now," we're telling it the why behind the question so that it can be informed when it's trying to rephrase or informed when it's

**[09:21](https://www.youtube.com/watch?v=pzmbleiOfCM&t=561s)** like trying to decide how to ask follow-up questions. Um, and then we introduced yet another side agent, uh, which we call our next question agent, and this guy is just in charge of figuring out what should we ask next.

**[09:33](https://www.youtube.com/watch?v=pzmbleiOfCM&t=573s)** And so the first point is the-- this is what the goals look like. This is a screenshot from our admin interface, but, you know, we have this question that it's, that it's gonna ask.

**[09:41](https://www.youtube.com/watch?v=pzmbleiOfCM&t=581s)** You know, in this case, the question is, what are your main responsibilities and daily tasks? And without the goals, you know, it, it may repeat this question verbatim. It'll probably repha-phrase it ever so slightly, but it's gonna ask something pretty similar.

**[09:54](https://www.youtube.com/watch?v=pzmbleiOfCM&t=594s)** And then when it comes to digging into follow-up questions, who knows? Like, if it's gonna be satisfied after your answer, like, "Okay, I understand this person's responsibilities and tasks" or not, sometimes it's gonna be satisfied, sometimes it won't.

**[10:06](https://www.youtube.com/watch?v=pzmbleiOfCM&t=606s)** So instead, we add in these goals, and we say there's a high priority goal o-of we want to get a clear picture of this person's regular activities and a medium priority goal of we'd like to be able to start to suss out where AI might be useful.

**[10:18](https://www.youtube.com/watch?v=pzmbleiOfCM&t=618s)** This is an imaginary use case where you, um, the reason you're doing these interviews is you're trying to find ways to help with AI. And so this really can like help guide what the follow-up questions will look like.

**[10:28](https://www.youtube.com/watch?v=pzmbleiOfCM&t=628s)** And then we have this, the tuning of this side, uh, you know, next question bot that's just running on the transcript in the background, uh, as the conversation's going, and it's sort of taught how to be a good interviewer, and is this interviewer on track?

**[10:41](https://www.youtube.com/watch?v=pzmbleiOfCM&t=641s)** And it has the ability to say, "No," like, "it's time to go, go down this path now," um, a-and, and guide the rest of the conversation.

**[10:51](https://www.youtube.com/watch?v=pzmbleiOfCM&t=651s)** Um, speaking of transcripts, you know, these, these background bots are running off of the transcript of the conversation, and you also see the transcript live. When you're being interviewed, you don't just see what the model is asking you, you see what you said to the model.

**[11:07](https://www.youtube.com/watch?v=pzmbleiOfCM&t=667s)** And luckily, OpenAI makes this really easy. When you make API calls, you get back, you know, what, what did the user actually say? You get a transcript kind of, you know, baked into the API response.

**[11:17](https://www.youtube.com/watch?v=pzmbleiOfCM&t=677s)** But, uh, a challenge in the implementation here is that, uh, the OpenAI Realtime API, it has its core model that's listening and understanding you, but it uses a side model called Whisper that's doing the transcription of what the user said.

**[11:32](https://www.youtube.com/watch?v=pzmbleiOfCM&t=692s)** That core model is this fully integrated model that's able to think about what it's hearing. It's operating in the sound domain. It-- if you clap or if you cough or if you bang on the table and you ask it what you just did, it'll be able to tell you.

**[11:45](https://www.youtube.com/watch?v=pzmbleiOfCM&t=705s)** Whisper does not work that way. Whisper is converting everything into text. And so, uh, you know, if you clap, you might get some surprising results. And so, like, this is the result of me just not speaking.

**[11:57](https://www.youtube.com/watch?v=pzmbleiOfCM&t=717s)** I just sent some silence for a little while. And despite the long conversation history and all the evidence that I was speaking English, it decided, "I guess he's not speaking English anymore."

**[12:06](https://www.youtube.com/watch?v=pzmbleiOfCM&t=726s)** Um, or another one where there's like a little bit of background noise, and I didn't say anything, uh, [chuckles] this is the transcript that came out. So, like, clearly, I was not saying, "Creeping dippity, dippity, dippity, dippity," but you know, it said that I was.

**[12:19](https://www.youtube.com/watch?v=pzmbleiOfCM&t=739s)** And this is not a great user experience, and there's no way to tune this. There's no, uh, you know, if we were working with, um, Whisper at a low level, there might be things we can do here.

**[12:31](https://www.youtube.com/watch?v=pzmbleiOfCM&t=751s)** The OpenAI Realtime API does not give you knobs to really control this. And so to handle this at the UX level, we added an entire separate agent that is taking in the whole context of the conversation as it's happened so far.

**[12:45](https://www.youtube.com/watch?v=pzmbleiOfCM&t=765s)** Here's the entirety of the transcript, and, uh, its, its entire task is should we hide this piece of the transcript from the user? Do we think we have a transcription error?

**[12:54](https://www.youtube.com/watch?v=pzmbleiOfCM&t=774s)** Um, and we still capture the transcript in that case, but now we can at least hide, you know, these embarrassing examples so that it just doesn't show up as anything to the user.

**[13:02](https://www.youtube.com/watch?v=pzmbleiOfCM&t=782s)** And the nice thing about that is if these, these, uh, blocks are hidden, the core model still knows what's going on. So I don't include in these screenshots what the response was, but typically the response was like, you know, "I didn't really get that.

**[13:14](https://www.youtube.com/watch?v=pzmbleiOfCM&t=794s)** What..." You know, and sort of re-re-ask the question, "What, what do you hope to accomplish with this interview? I didn't hear what you said before." And so hiding the transcript actually helps a lot in these cases for the user experience.

**[13:26](https://www.youtube.com/watch?v=pzmbleiOfCM&t=806s)** So as you can tell, this is getting kind of complex. Like, we're just adding lots and lots of agents to sort of Band-Aid over different things. We're doing a test interview and seeing how it went and realizing that we've got these issues and then trying to, uh, you know, piecemeal, uh, uh, fix them in this kind of

**[13:43](https://www.youtube.com/watch?v=pzmbleiOfCM&t=823s)** vibes-driven way, which is not the worst thing for the very beginning of the development cycle, but this thing is starting to get complex, and now we have a lot of different prompts to update.

**[13:51](https://www.youtube.com/watch?v=pzmbleiOfCM&t=831s)** We have all these side agents. When we have an issue, it's not clear which one to update or if it even worked, and sometimes you're gonna introduce regressions, right?

**[13:59](https://www.youtube.com/watch?v=pzmbleiOfCM&t=839s)** You perform poorly in one interview setting, and so you update your, you know, uh, um, your Drift detector to sort of handle that case, and maybe you just made yourself worse at the last thing you've tried to fix with that Drift detector.

**[14:12](https://www.youtube.com/watch?v=pzmbleiOfCM&t=852s)** Um, this is a very challenging situation. It's common to all LLM-based development, but it's extra hard in this domain. We wanna know how well it's working, and the answer is evals.

**[14:23](https://www.youtube.com/watch?v=pzmbleiOfCM&t=863s)** We need some systematic way to sort of measure, uh, the performance of this system. And so what we ended up coming up with in this case was a set of metrics that, that measure all the different attributes we wanted, uh, to, to see.

**[14:36](https://www.youtube.com/watch?v=pzmbleiOfCM&t=876s)** Um, and each one of these metrics you're looking at is, you know, something, an automated test suite that we're able to run over a conversation, and then we ask an LLM as judge to measure how clear was this conversation, how complete was this conversation, how professional was the agent, um, all of these different things we see here.

**[14:53](https://www.youtube.com/watch?v=pzmbleiOfCM&t=893s)** And behind each one of these is a, uh, a prompt that we've tuned to try and do this evaluation. Um, this is really, really useful for getting, uh, more objective.

**[15:03](https://www.youtube.com/watch?v=pzmbleiOfCM&t=903s)** It's still not completely objective. You know, we don't have a perfect ground truth to measure against here. Um, there's always improvement that we can make in the prompts that are measuring these things, but this is really useful for getting further outside of this sort of purely vibes-driven style of, of iteration and more sort of metrics-driven style of

**[15:21](https://www.youtube.com/watch?v=pzmbleiOfCM&t=921s)** iteration. Um, as I mentioned, there's no good ground truth here. When you're designing evals for, uh, you know, any system that is gonna do sort of, uh, you know, the sorts of things you'd want to use AI to do, your ideal situation is you've got some objective metrics, you've got some historical data to run, uh, your metrics

**[15:43](https://www.youtube.com/watch?v=pzmbleiOfCM&t=943s)** and your current system against, and you can know objectively, like, how well are you doing. That clearly doesn't exist here. There's no way to say

**[15:51](https://www.youtube.com/watch?v=pzmbleiOfCM&t=951s)** with perfect, uh, understanding how well does my system work. But still, we wanna make sure that, like, we don't ship a system that we think is okay and then find out from users in practice, you know, we have a bunch of, uh, these interview agents go out into Coca-Cola, and we find out from Coca-Cola we're annoying all

**[16:07](https://www.youtube.com/watch?v=pzmbleiOfCM&t=967s)** their users for some reason, or we've got this horrible edge case. Uh, so as we thought about this problem, um, what we ended up introducing was synthetic conversations where we would come up with-- we would use LLMs to fake users and to do fake interviews as the interviewee, and we'd run a whole bunch of these and at

**[16:26](https://www.youtube.com/watch?v=pzmbleiOfCM&t=986s)** least be able to measure, uh, how well we think we would do against the types of users we want to be able to interview. This also just helps with automation, so that it's not us just clicking around a bunch and taking these interviews.

**[16:35](https://www.youtube.com/watch?v=pzmbleiOfCM&t=995s)** It gets very tiring to talk to your computer to, to test this thing out. Um, and so the way these synthetic conversations work is we can just create a persona.

**[16:44](https://www.youtube.com/watch?v=pzmbleiOfCM&t=1004s)** That persona is used as a prompt to the LLM, where we tell it who it is. You know, in this case, I said, "You're a snarky teenager that's in charge of a Fortune 500 company."

**[16:52](https://www.youtube.com/watch?v=pzmbleiOfCM&t=1012s)** In practice, we've come up with a whole list of the types of people we expect to be interviewing and their different personalities, their different job functions, uh, and we have a whole roster of them.

**[17:02](https://www.youtube.com/watch?v=pzmbleiOfCM&t=1022s)** And then for each one, we can run it, uh, where the, the agent interviews it, and then it uses that persona to try and answer the questions. Um, and then afterward, we can run that very same eval suite over them, and now we can get average metrics over a broad population of the types of people we'd be,

**[17:18](https://www.youtube.com/watch?v=pzmbleiOfCM&t=1038s)** uh, we'd be interviewing. So to wrap it up, you know, that was a case study with us building with voice, but I think it highlights in general that this approach of, uh, you know, maybe we just call OpenAI, it's got these nice voice capabilities, now we'll have a nice robust voice app, is kind of wishful thinking.

**[17:38](https://www.youtube.com/watch?v=pzmbleiOfCM&t=1058s)** Um, you know, the basic kinda call the API, do some prompt engineering, and get it into a good place is very helpful. It gets you a very, uh, uh, uh, gets you very far in the development process, but it's not enough to build you a robust app.

**[17:52](https://www.youtube.com/watch?v=pzmbleiOfCM&t=1072s)** As you're trying to build that more robust app, some really helpful additions are adding some out-of-band checks, where you've got separate agents operating in the text domain instead of the audio domain, trying to make decisions about whether the thing you're trying to do is, is working properly, um, trying to get the, the overall thing back on track.

**[18:09](https://www.youtube.com/watch?v=pzmbleiOfCM&t=1089s)** And tool use can be very, um, powerful for constraining behavior and for getting, uh, sort of, uh, as like sort of a hack to instrument the LLM and understand what's going on.

**[18:20](https://www.youtube.com/watch?v=pzmbleiOfCM&t=1100s)** Instead of letting it just sort of do whatever it wants, it's gotta call your tools in order to do what it wants, and so now your tools know what's happening.

**[18:27](https://www.youtube.com/watch?v=pzmbleiOfCM&t=1107s)** Um, and then lastly, as with all LLM-based projects, evals are critical to measure success. Uh, they're also critical to guide development. It's, it's hard to know what to do without some metric.

**[18:36](https://www.youtube.com/watch?v=pzmbleiOfCM&t=1116s)** And even in this domain where you've got no objective source of truth, there are still ways to harness evals, uh, to get a really robust development process.
