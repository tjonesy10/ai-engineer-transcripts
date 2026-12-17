---
title: "Browser Agents Don't Need Better Models. They Need Better Eyes. - Kushan Raj, Sarvam AI"
video_id: "JnubYCYunk8"
url: "https://www.youtube.com/watch?v=JnubYCYunk8"
upload_date: "2026-06-28"
date_precision: "exact"
duration: "4:26"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 937
---

# Browser Agents Don't Need Better Models. They Need Better Eyes. - Kushan Raj, Sarvam AI

[Watch on YouTube](https://www.youtube.com/watch?v=JnubYCYunk8) · uploaded 2026-06-28 · 4:26 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/JnubYCYunk8-browser-agents-dont-need-better-models-they))

## Transcript

**[00:00](https://www.youtube.com/watch?v=JnubYCYunk8&t=0s)** Okay, everyone. I am Kushan.

**[00:02](https://www.youtube.com/watch?v=JnubYCYunk8&t=2s)** I worked at Seraphim as a founding

**[00:03](https://www.youtube.com/watch?v=JnubYCYunk8&t=3s)** engineer for 2 years. Let's talk about

**[00:05](https://www.youtube.com/watch?v=JnubYCYunk8&t=5s)** what I'm interested in right now, and

**[00:06](https://www.youtube.com/watch?v=JnubYCYunk8&t=6s)** that is browser agents.

**[00:07](https://www.youtube.com/watch?v=JnubYCYunk8&t=7s)** Browser agents as an idea are so cool,

**[00:09](https://www.youtube.com/watch?v=JnubYCYunk8&t=9s)** right? The browser agent should go

**[00:11](https://www.youtube.com/watch?v=JnubYCYunk8&t=11s)** crazy, right? I personally have not seen

**[00:12](https://www.youtube.com/watch?v=JnubYCYunk8&t=12s)** that adoption, and me myself, I don't

**[00:14](https://www.youtube.com/watch?v=JnubYCYunk8&t=14s)** use browser agents that much. I've been

**[00:15](https://www.youtube.com/watch?v=JnubYCYunk8&t=15s)** exploring that for some time. I've been

**[00:17](https://www.youtube.com/watch?v=JnubYCYunk8&t=17s)** trying to understand why that is. So, on

**[00:19](https://www.youtube.com/watch?v=JnubYCYunk8&t=19s)** my screen right now, we have the browser

**[00:20](https://www.youtube.com/watch?v=JnubYCYunk8&t=20s)** challenge.

**[00:21](https://www.youtube.com/watch?v=JnubYCYunk8&t=21s)** But, this is a very interesting

**[00:23](https://www.youtube.com/watch?v=JnubYCYunk8&t=23s)** benchmark for browser agents because

**[00:25](https://www.youtube.com/watch?v=JnubYCYunk8&t=25s)** there are so many things that you have

**[00:26](https://www.youtube.com/watch?v=JnubYCYunk8&t=26s)** to do, long rising sequencing of your

**[00:28](https://www.youtube.com/watch?v=JnubYCYunk8&t=28s)** tasks. And this actually reveals, you

**[00:30](https://www.youtube.com/watch?v=JnubYCYunk8&t=30s)** know, why browser agents suck. If you

**[00:31](https://www.youtube.com/watch?v=JnubYCYunk8&t=31s)** saw at the beginning of the video,

**[00:33](https://www.youtube.com/watch?v=JnubYCYunk8&t=33s)** the browser this agent took like maybe

**[00:35](https://www.youtube.com/watch?v=JnubYCYunk8&t=35s)** 10-20 seconds just to click the start

**[00:37](https://www.youtube.com/watch?v=JnubYCYunk8&t=37s)** button. And now, we're on step one.

**[00:38](https://www.youtube.com/watch?v=JnubYCYunk8&t=38s)** There are 30 steps, and it has taken so

**[00:40](https://www.youtube.com/watch?v=JnubYCYunk8&t=40s)** long just to click one button.

**[00:42](https://www.youtube.com/watch?v=JnubYCYunk8&t=42s)** Um so, enough of this. I want to show

**[00:44](https://www.youtube.com/watch?v=JnubYCYunk8&t=44s)** you what I've been building. So, same

**[00:45](https://www.youtube.com/watch?v=JnubYCYunk8&t=45s)** website.

**[00:47](https://www.youtube.com/watch?v=JnubYCYunk8&t=47s)** Um I've tried to sort of replicate the

**[00:48](https://www.youtube.com/watch?v=JnubYCYunk8&t=48s)** feeling of seeing what's happening, you

**[00:50](https://www.youtube.com/watch?v=JnubYCYunk8&t=50s)** know, you can see what the browser agent

**[00:51](https://www.youtube.com/watch?v=JnubYCYunk8&t=51s)** is thinking. But as you can see, it is

**[00:53](https://www.youtube.com/watch?v=JnubYCYunk8&t=53s)** so much faster and so much quicker, and

**[00:54](https://www.youtube.com/watch?v=JnubYCYunk8&t=54s)** I'm using a much cheaper model, right?

**[00:56](https://www.youtube.com/watch?v=JnubYCYunk8&t=56s)** The hypothesis here is models are pretty

**[00:58](https://www.youtube.com/watch?v=JnubYCYunk8&t=58s)** smart, but it's the infra around them

**[00:59](https://www.youtube.com/watch?v=JnubYCYunk8&t=59s)** that sucks. If you noticed in the video

**[01:01](https://www.youtube.com/watch?v=JnubYCYunk8&t=61s)** earlier, maybe I'll put a screenshot,

**[01:03](https://www.youtube.com/watch?v=JnubYCYunk8&t=63s)** the agent is trying to debug what's

**[01:05](https://www.youtube.com/watch?v=JnubYCYunk8&t=65s)** going on. It's trying to click

**[01:06](https://www.youtube.com/watch?v=JnubYCYunk8&t=66s)** something, but it doesn't understand

**[01:07](https://www.youtube.com/watch?v=JnubYCYunk8&t=67s)** what's going on. So, my core thesis here

**[01:09](https://www.youtube.com/watch?v=JnubYCYunk8&t=69s)** has been

**[01:10](https://www.youtube.com/watch?v=JnubYCYunk8&t=70s)** give a nice environment for the agent to

**[01:12](https://www.youtube.com/watch?v=JnubYCYunk8&t=72s)** use, right? So, where it can plan long

**[01:13](https://www.youtube.com/watch?v=JnubYCYunk8&t=73s)** sequences, it can figure out where it

**[01:15](https://www.youtube.com/watch?v=JnubYCYunk8&t=75s)** failed, what is going on, and it can

**[01:17](https://www.youtube.com/watch?v=JnubYCYunk8&t=77s)** plan the click correctly. I figured out

**[01:18](https://www.youtube.com/watch?v=JnubYCYunk8&t=78s)** is a cool representation which

**[01:20](https://www.youtube.com/watch?v=JnubYCYunk8&t=80s)** compresses the website and lets the

**[01:22](https://www.youtube.com/watch?v=JnubYCYunk8&t=82s)** agent see the entire page in very few

**[01:24](https://www.youtube.com/watch?v=JnubYCYunk8&t=84s)** few tokens. Now, I want to show you some

**[01:26](https://www.youtube.com/watch?v=JnubYCYunk8&t=86s)** actual examples. Let's say I want to

**[01:28](https://www.youtube.com/watch?v=JnubYCYunk8&t=88s)** download my Aadhaar. Um so, this is

**[01:30](https://www.youtube.com/watch?v=JnubYCYunk8&t=90s)** Claude trying to do it. So, I'd assume

**[01:32](https://www.youtube.com/watch?v=JnubYCYunk8&t=92s)** that this is very simple for a browser

**[01:33](https://www.youtube.com/watch?v=JnubYCYunk8&t=93s)** agent. I take a screenshot, you see the

**[01:34](https://www.youtube.com/watch?v=JnubYCYunk8&t=94s)** button right there, click it. Uh but

**[01:36](https://www.youtube.com/watch?v=JnubYCYunk8&t=96s)** then, what's interesting is that it got

**[01:38](https://www.youtube.com/watch?v=JnubYCYunk8&t=98s)** stuck after this point. So, from 46

**[01:40](https://www.youtube.com/watch?v=JnubYCYunk8&t=100s)** seconds until the end of this video, it

**[01:42](https://www.youtube.com/watch?v=JnubYCYunk8&t=102s)** took a screenshot, it scrolled for some

**[01:43](https://www.youtube.com/watch?v=JnubYCYunk8&t=103s)** reason, it took a screenshot.

**[01:45](https://www.youtube.com/watch?v=JnubYCYunk8&t=105s)** Basically, this entire process took 2

**[01:47](https://www.youtube.com/watch?v=JnubYCYunk8&t=107s)** minutes, whereas

**[01:49](https://www.youtube.com/watch?v=JnubYCYunk8&t=109s)** in my case, in our video,

**[01:55](https://www.youtube.com/watch?v=JnubYCYunk8&t=115s)** so, it just boots, and

**[01:57](https://www.youtube.com/watch?v=JnubYCYunk8&t=117s)** boom, done.

**[01:58](https://www.youtube.com/watch?v=JnubYCYunk8&t=118s)** And that's the beauty of a browser

**[02:00](https://www.youtube.com/watch?v=JnubYCYunk8&t=120s)** agent. Just how quick was that? And I'm

**[02:02](https://www.youtube.com/watch?v=JnubYCYunk8&t=122s)** using such a cheap model for this.

**[02:03](https://www.youtube.com/watch?v=JnubYCYunk8&t=123s)** Another interesting example is So, my

**[02:06](https://www.youtube.com/watch?v=JnubYCYunk8&t=126s)** friends and I are going trekking on

**[02:08](https://www.youtube.com/watch?v=JnubYCYunk8&t=128s)** on Sunday. I was wondering, you know

**[02:10](https://www.youtube.com/watch?v=JnubYCYunk8&t=130s)** what? Because this this site is in

**[02:12](https://www.youtube.com/watch?v=JnubYCYunk8&t=132s)** Canada and I am not very fluent in

**[02:13](https://www.youtube.com/watch?v=JnubYCYunk8&t=133s)** Canada.

**[02:14](https://www.youtube.com/watch?v=JnubYCYunk8&t=134s)** Like it took me some time to figure out

**[02:16](https://www.youtube.com/watch?v=JnubYCYunk8&t=136s)** this website. So, I asked Claude like,

**[02:17](https://www.youtube.com/watch?v=JnubYCYunk8&t=137s)** "Hey, can you book this for me?" And by

**[02:19](https://www.youtube.com/watch?v=JnubYCYunk8&t=139s)** the end of it, it's unable to pick a

**[02:20](https://www.youtube.com/watch?v=JnubYCYunk8&t=140s)** date and it just stuck. This is the

**[02:22](https://www.youtube.com/watch?v=JnubYCYunk8&t=142s)** video of my agent.

**[02:34](https://www.youtube.com/watch?v=JnubYCYunk8&t=154s)** You can see it selects it and

**[02:39](https://www.youtube.com/watch?v=JnubYCYunk8&t=159s)** puts in the date and boom, done. Right?

**[02:41](https://www.youtube.com/watch?v=JnubYCYunk8&t=161s)** It's so simple and convenient to use in

**[02:43](https://www.youtube.com/watch?v=JnubYCYunk8&t=163s)** theory. So, what's next, right? What am

**[02:45](https://www.youtube.com/watch?v=JnubYCYunk8&t=165s)** I planning on doing? I'm thinking of

**[02:46](https://www.youtube.com/watch?v=JnubYCYunk8&t=166s)** open sourcing this project because again

**[02:48](https://www.youtube.com/watch?v=JnubYCYunk8&t=168s)** my this code is not super defensible.

**[02:50](https://www.youtube.com/watch?v=JnubYCYunk8&t=170s)** The product that I want to give is again

**[02:52](https://www.youtube.com/watch?v=JnubYCYunk8&t=172s)** maybe an API that as you can see we were

**[02:55](https://www.youtube.com/watch?v=JnubYCYunk8&t=175s)** running these commands. Maybe I just

**[02:57](https://www.youtube.com/watch?v=JnubYCYunk8&t=177s)** want to expose this command as an API.

**[02:59](https://www.youtube.com/watch?v=JnubYCYunk8&t=179s)** Give me a URL, give me your intent and I

**[03:01](https://www.youtube.com/watch?v=JnubYCYunk8&t=181s)** will execute it for you and give it back

**[03:02](https://www.youtube.com/watch?v=JnubYCYunk8&t=182s)** to you and or maybe open this as a

**[03:04](https://www.youtube.com/watch?v=JnubYCYunk8&t=184s)** website

**[03:05](https://www.youtube.com/watch?v=JnubYCYunk8&t=185s)** or expose this as a plugin. But yeah, so

**[03:08](https://www.youtube.com/watch?v=JnubYCYunk8&t=188s)** bottom line is I want to make browser

**[03:10](https://www.youtube.com/watch?v=JnubYCYunk8&t=190s)** agents faster, cheaper and more reliable

**[03:13](https://www.youtube.com/watch?v=JnubYCYunk8&t=193s)** and just make sure everybody in the

**[03:14](https://www.youtube.com/watch?v=JnubYCYunk8&t=194s)** world is using them because they can

**[03:15](https://www.youtube.com/watch?v=JnubYCYunk8&t=195s)** just do so much for you.

**[03:17](https://www.youtube.com/watch?v=JnubYCYunk8&t=197s)** So yeah, that's the broad idea here.

**[03:19](https://www.youtube.com/watch?v=JnubYCYunk8&t=199s)** Thank you for watching.

**[03:24](https://www.youtube.com/watch?v=JnubYCYunk8&t=204s)** This

**[03:25](https://www.youtube.com/watch?v=JnubYCYunk8&t=205s)** entire

**[03:26](https://www.youtube.com/watch?v=JnubYCYunk8&t=206s)** markdown

**[03:28](https://www.youtube.com/watch?v=JnubYCYunk8&t=208s)** presents the website, that particular

**[03:30](https://www.youtube.com/watch?v=JnubYCYunk8&t=210s)** page. And let's actually do this

**[03:31](https://www.youtube.com/watch?v=JnubYCYunk8&t=211s)** interesting comparison, right? Let's go

**[03:33](https://www.youtube.com/watch?v=JnubYCYunk8&t=213s)** to AIS. The full DOM for this would be

**[03:35](https://www.youtube.com/watch?v=JnubYCYunk8&t=215s)** around 20,000 tokens. But so, let's say

**[03:37](https://www.youtube.com/watch?v=JnubYCYunk8&t=217s)** we have this screenshot.

**[03:38](https://www.youtube.com/watch?v=JnubYCYunk8&t=218s)** All right, this screenshot's about 1,100

**[03:40](https://www.youtube.com/watch?v=JnubYCYunk8&t=220s)** tokens.

**[03:41](https://www.youtube.com/watch?v=JnubYCYunk8&t=221s)** My markdown's about 1,800 tokens and

**[03:43](https://www.youtube.com/watch?v=JnubYCYunk8&t=223s)** instead in one screenshot where you

**[03:44](https://www.youtube.com/watch?v=JnubYCYunk8&t=224s)** could see only one particular snippet,

**[03:46](https://www.youtube.com/watch?v=JnubYCYunk8&t=226s)** you can see the entire

**[03:48](https://www.youtube.com/watch?v=JnubYCYunk8&t=228s)** website, right? A couple of other things

**[03:50](https://www.youtube.com/watch?v=JnubYCYunk8&t=230s)** that it's important to give feedback,

**[03:51](https://www.youtube.com/watch?v=JnubYCYunk8&t=231s)** right? So, we say that okay, hey, these

**[03:53](https://www.youtube.com/watch?v=JnubYCYunk8&t=233s)** are the new things that have popped up

**[03:54](https://www.youtube.com/watch?v=JnubYCYunk8&t=234s)** on the page. This is now gone, right?

**[03:56](https://www.youtube.com/watch?v=JnubYCYunk8&t=236s)** And similarly, we can say that you know,

**[03:57](https://www.youtube.com/watch?v=JnubYCYunk8&t=237s)** this thing that was blocking up things

**[04:00](https://www.youtube.com/watch?v=JnubYCYunk8&t=240s)** that you wanted to click has now been

**[04:01](https://www.youtube.com/watch?v=JnubYCYunk8&t=241s)** removed. You know, we give it feedback

**[04:02](https://www.youtube.com/watch?v=JnubYCYunk8&t=242s)** that you tried to click this, but that

**[04:03](https://www.youtube.com/watch?v=JnubYCYunk8&t=243s)** didn't happen because you know, we're

**[04:04](https://www.youtube.com/watch?v=JnubYCYunk8&t=244s)** keeping track of the entire end-to-end

**[04:06](https://www.youtube.com/watch?v=JnubYCYunk8&t=246s)** browser

**[04:07](https://www.youtube.com/watch?v=JnubYCYunk8&t=247s)** page.

**[04:08](https://www.youtube.com/watch?v=JnubYCYunk8&t=248s)** Right? So, all of this together, what I

**[04:10](https://www.youtube.com/watch?v=JnubYCYunk8&t=250s)** built is a very clean representation

**[04:12](https://www.youtube.com/watch?v=JnubYCYunk8&t=252s)** that that basically compresses the

**[04:13](https://www.youtube.com/watch?v=JnubYCYunk8&t=253s)** website, and you can give this along

**[04:14](https://www.youtube.com/watch?v=JnubYCYunk8&t=254s)** with the screenshot. It's pretty cheap

**[04:16](https://www.youtube.com/watch?v=JnubYCYunk8&t=256s)** token-wise. Um so, the model can reason

**[04:18](https://www.youtube.com/watch?v=JnubYCYunk8&t=258s)** really well, and then it can construct

**[04:19](https://www.youtube.com/watch?v=JnubYCYunk8&t=259s)** this long sequence of tasks to execute.
