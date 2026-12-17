---
title: "AI Music Generation, From Prompt to Production: Phlo Young"
video_id: "CoaL4JZKsWI"
url: "https://www.youtube.com/watch?v=CoaL4JZKsWI"
upload_date: "2025-02-10"
date_precision: "exact"
duration: "54:34"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 9691
---

# AI Music Generation, From Prompt to Production: Phlo Young

[Watch on YouTube](https://www.youtube.com/watch?v=CoaL4JZKsWI) · uploaded 2025-02-10 · 54:34 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/CoaL4JZKsWI-ai-music-generation-from-prompt-production))

## Transcript

**[00:00](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=0s)** [upbeat music] Good morning, everyone.

**[00:15](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=15s)** Good morning. [laughs] Um, I'm excited to be here. I, I really have, uh, one main goal in mind, and that's for this talk to be-- or this workshop to be interactive.

**[00:30](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=30s)** I want it to be fun, and I want you [REDACTED:gender] to walk away with something tangible. Um, so I, I... We, we can actually switch, switch to the slides.

**[00:38](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=38s)** Uh, slideshow. It should be live now. If you [REDACTED:gender] wanna go ahead and go to this link that I have up on the screen or use your phone to go to the QR code, I have some notes for you [REDACTED:gender] at that URL.

**[00:52](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=52s)** Um, but, but tho-those are my stated goals for this workshop. I wanna really probably start by, uh, asking you [REDACTED:gender] some questions so I can get some interactions going.

**[01:03](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=63s)** But I'm glad you [REDACTED:gender] came. Thank you for, for, for coming. I really do appreciate it. Um,

**[01:08](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=68s)** the music stuff is something I have been into for a long time, like lifelong musician, artist. Uh, but the AI music stuff is something I just started paying attention to, um,

**[01:19](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=79s)** with, with regard to the tools I'm gonna show you today maybe about a month or so ago. So basically, what this workshop is gonna be about is I'm gonna start with the insights that I've gained by, like, doing all the research over the last thirty days, and then we'll get straight into the tools so you [REDACTED:gender] can,

**[01:32](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=92s)** again, uh, walk away with something tangible. Um,

**[01:36](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=96s)** let's start with... Okay, by, by-- I know it's early and, and, uh, I'm still groggy myself, [laughs] so, uh, you know, you don't have to necessarily go crazy here. But by show of hands, uh, how many of you have ever used a music generation model, period?

**[01:53](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=113s)** Okay, we got... Okay, nice. About half, half of you [REDACTED:gender]. That's dope. Um,

**[02:00](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=120s)** b-by show of hands, how many of you [REDACTED:gender] used-- I had someone in the, in the crowd already say that they used Boomy. Have you [REDACTED:gender] ever used Boomy before?

**[02:07](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=127s)** No, no, no Boomy? Okay, that'[REDACTED:url]- You're an OG if you used Boomy 'cause it was from like two years ago. [laughs] But it was a music generation model that, um, was actually pretty cool, but, but didn't get as complex as the, the music generation models we have today.

**[02:20](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=140s)** How many of you [REDACTED:gender] have, have-- H-how many of you [REDACTED:gender] have ever used, uh, Suno or Udio, by show of hands? Okay, nice. Okay, so you [REDACTED:gender] will be familiar with, with what I'm gonna do today.

**[02:30](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=150s)** Uh, hopefully, I can show you [REDACTED:gender] some, like, advanced prompting techniques at the least. But for the most part, that'[REDACTED:url]- tho-those are the tools that we're gonna, uh, be focused on.

**[02:38](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=158s)** Um, I was doing this earlier, asking some of the AV crew what you [REDACTED:gender]' favorite artists are. My [REDACTED:gender] here, right, right here in the middle, if you could name, uh, your favorite artist of all time, what, what would it be?

**[02:49](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=169s)** Who would it be? Me? Yes. Miles Davis. Miles Davis, okay. And correct me if I'm wrong 'cause that's a little bit out of my league. Like [REDACTED:url] Blues, R&B, jazz?

**[03:02](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=182s)** Jazz. Okay, okay. I, I think I have something special for you today then. So,

**[03:07](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=187s)** uh, let's, let's start. I can get into,

**[03:14](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=194s)** uh, a little bit of what we're gonna do as well.

**[03:18](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=198s)** And I, I actually would like to say-- 'cause I've already talked about my workshop goal. What I would actually like to say is that, um, I am not a classically trained musician.

**[03:26](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=206s)** I've-- I, I wrote my song, my first song when I was [REDACTED:age]. But I welcome any discourse you [REDACTED:gender] have in terms of, like, uh, accuracy, right? So if you [REDACTED:gender] feel like, uh, you're actually wrong, like, I-- that's cool.

**[03:38](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=218s)** I, I welcome that. [laughs] And, uh, I actually have, uh, something for you on that link that I showed earlier where you can send me questions or comments li-- like, live while we're doing this, um, to either correct me or, or send me the question or whatever.

**[03:50](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=230s)** So that, that was one of the main things I wanted to say is, like, I'm-- I, I try and be as accurate as possible, but if I say something wrong, you know, feel free to call me out.

**[03:57](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=237s)** I, I'm, I'm comfortable with that. I'm cool with that. Um, and actually, let me make sure I have my stuff pulled up.

**[04:06](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=246s)** If you [REDACTED:gender] can go to this link, there's a link on there that says Poll. If you [REDACTED:gender] c-can go, uh, fill out that poll. I think there's, like, two or three questions on there.

**[04:15](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=255s)** Uh, if you [REDACTED:gender] could go to that link now and start submitting your answers, I'd really, really appreciate that 'cause it, it-- I wa-- again, I want this to be really interactive, but I also, uh, wanna tailor it to specifically what you [REDACTED:gender] wanna know about, uh, AI music generation.

**[04:32](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=272s)** So if you [REDACTED:gender] could make your way over to that link and [REDACTED:url]- and, uh, submit, would really, really apprecia-- uh, appreciate it.

**[04:40](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=280s)** Now that I've done some housekeeping, I can kinda get into, um, my journey here. I would say I'm way more of a... My-- First of all, my name's Phlo, as you [REDACTED:gender] may or may not know.

**[04:51](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=291s)** Um, I'm way more of a songwriter than, like, a software engineer. Uh, but I have a lot of respect for what you [REDACTED:gender] do. I, I, I know enough Python to be dangerous, but beyond that, [laughs] I'm not really that good at, uh, software design or, or engineering.

**[05:04](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=304s)** Um, but I, I, over the pandemic, uh, took a lot of time out to learn how to write scripts. And a-- Um, I'm really, really big into automation, so I use Python for automation for a lot of my stuff.

**[05:15](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=315s)** Da-daily personal life stuff, uh, and, and, uh, stuff for work as well. Um, the other thing I would say is

**[05:25](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=325s)** I'm really, really big into experimentation. Um, Phlo is actually my artist name, and if you go on Google or YouTube or Spotify, Apple Music, you can actually look me up and find my music.

**[05:34](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=334s)** Uh, but the truth is that, like, I have a very eclectic taste, and I, like, have, uh, experimented in a, in a lot of different genres. So I, um...

**[05:45](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=345s)** Couple years ago, I decided that I wanted to do some split testing, which is pretty odd for an artist. Uh, but I, I did wanna do some split testing.

**[05:52](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=352s)** And what, what I really found out was that the same song under two different artists can behave wildly diff-- or can perform wildly differently. So I literally would take the same recording, like I'm a self-taught engineer, would record at my home or other studios, and upload it under two different artist names.

**[06:09](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=369s)** And depending on the cover art, the marketing, uh, who you try and target when you're, when you're posting online in terms of the daily content, I would see that songs would perform differently.

**[06:18](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=378s)** Um, so what I basically did was start, uh, creating these quote-unquote pen names and putting out music that way. And I actually have a pen name, uh, that has way more streams than my actual artist name.

**[06:28](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=388s)** So if you look up me as an artist [laughs], I don't have that many streams, but I have a couple pen names that, uh, have been, like, viral. I have one that's got, like, 5 million streams over the last couple months.

**[06:37](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=397s)** Uh, and it's just instrumental music. So I, I'm an artist that does, like, R&B and hip hop, but I've experimented with, like, EDM. I actually have a song with some, like, country influence, believe it or not.

**[06:45](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=405s)** Uh, so I've just b- experimented a lot, um, and, and, and that's kinda how we got here today. I was-- I like to say I was experimenting with, uh, multiple genres way before AI music got here, but I, I love AI music for, for that reason.

**[06:58](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=418s)** Um, in this workshop we'll cover, uh, AI music generation and demystifying it. I kinda like distilling better, um, but you know, ChatGPT gave me this word, so I put it in the slides. [laughs]

**[07:09](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=429s)** Um, and we're gonna get hands-on with Suno and Udio, uh, and talk about turning ideas into songs. And, and then, uh, actually I, I have a question about this later on, but, um, I really wanna talk about opportunities for using AI music.

**[07:22](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=442s)** I'm super passionate about, like, distribution, um, and, and for, like, regular everyday artists to be able to make, um, an income from, from their music. So if any of you [REDACTED:gender] are actually artists, like, I would love to get into, uh, those type of, uh, discussions.

**[07:36](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=456s)** Um, let's see. Uh, have you [REDACTED:gender]... Did anybody actually fill out the thing that I was asking about? Let's see.

**[07:46](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=466s)** Oh, I'm disconnected. Break, uh, leg. 'Cause I really can start throwing in little tidbits here and there about, um,

**[07:56](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=476s)** what you [REDACTED:gender] wanna learn about. I put what, like, one of the options that I put for the poll is, like, an advanced option where we can, like, actually pull down some of the music that Suno is generating, uh, get stems for that, that music, and start to, like, mix and master.

**[08:09](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=489s)** Um, so I don't know if you n- if, if any of you [REDACTED:gender] would actually be interested in that, but I put that as- That'd be great. Yeah? Yeah.

**[08:14](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=494s)** Okay. Awesome. Yeah. Th- th- that was the hardest thing about, uh, preparing for this, is like, I just don't know exactly who's gonna be in the crowd, and what, like, what level they're at.

**[08:22](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=502s)** So I tried to, like, uh, come up with a couple different tracks just for this, this, uh, presentation alone, but, um, yeah, I just needed you [REDACTED:gender]' feedback. So, oh, nice.

**[08:30](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=510s)** We did get a bunch of submissions. And it looks like, um, prompt techniques. Okay. Tweaking. A lot of prompt techniques. Okay. Cool. I have this [REDACTED:gender] that I call, like, the prompt master.

**[08:42](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=522s)** H- how many of you g- by show of hands, how many of you [REDACTED:gender] are in the Suno or Udio Discord server? Nobody. Oh, yeah. Oh, you're in there?

**[08:48](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=528s)** Okay. Nice. Yeah. Even for you, I think I'll have a treat. 'Cause like, uh, there's a couple people in there that have posted, uh, since the beginning of, uh, Suno and Udio, and then [REDACTED:url] there's this one [REDACTED:gender] who's, like, been able to do some really, really cool, like, banjo music and bagpipe music that's insane.

**[09:02](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=542s)** But hi- the prompts are very unintuitive in, in my opinion. So you kinda have to see it to, you know, understand what it's doing.

**[09:10](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=550s)** Um, so we'll definitely get into the... I'll, I'll make sure that I include a lot of prompting stuff. Thank you for everyone that just came in. I appreciate you [REDACTED:gender] joining.

**[09:18](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=558s)** Um, right. So this actually gets into-

**[09:25](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=565s)** You might notice that I sound-- You might notice that I sound-

**[09:27](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=567s)** Okay. It did actually work, but I'm, I still might play it from my computer. So

**[09:35](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=575s)** this is where we start with the insights that I've learned by studying AI music and how it got to this point over the last, uh, couple months. And then I'll get into...

**[09:45](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=585s)** It, it, it's, uh, kinda painful, but I have to play some videos for you, for you [REDACTED:gender] to catch up to where I'm at in terms of, like, understanding and how this whole thing developed.

**[09:52](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=592s)** Um, so we'll have some videos to watch, uh, but maybe five or six minutes of, of, of videos. Um,

**[10:00](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=600s)** when people say AI music, I think that can mean a lot of different things. And when I first started doing my research, uh, it was really frustrating that someone, uh, e- everyone, everyone meant something slightly different.

**[10:18](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=618s)** So what I've tried to do is compartmentalize the definitions of AI music, and tidy up, like, like, I guess really tidy up the definitions, 'cause there was a lot of, like, blurred lines, uh, when I started doing the research.

**[10:29](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=629s)** Um, and, and the way that I, I, uh, compartmentalized this was to say that we have, uh, text to music, uh, where you're generating short, short samples, um, and full songs using text, text prompts.

**[10:42](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=642s)** You have, um, audio to music, and this is where you're taking an existing sound and transforming it into, into, uh, actual music. And you have, like, style transfer, uh, which is basically voice conversion.

**[10:52](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=652s)** Um, and voice conversion is actually the first thing that I came across, uh, when I found AI music, uh, last year, actually. So it's been, like, a long time coming, but I didn't really start doing the research until recently.

**[11:04](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=664s)** But I think what most people call AI music is really actually just voice conversion. What, what... It's hard to say that now, but maybe when I started doing research it was, but, but I would say that, um, the, the general consumer, w- what they call AI music is, is, is mostly just style transfer, where someone, like, took

**[11:22](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=682s)** their voice and converted it to another voice. And that actually gets into the first video, and I'll go ahead and play it now.

**[11:30](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=690s)** You [REDACTED:gender] may have seen this video. It's actually pretty cool. Text to music.

**[11:38](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=698s)** Uh.

**[11:45](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=705s)** You might notice that I sound like Kanye West. No, you-

**[11:48](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=708s)** Could we, uh, turn it up just a little bit in the house? 'Cause this one's a little bit low. He gets a little louder later, but you'll, you'll catch it

**[11:58](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=718s)** You might notice that I sound like Kanye West. No, Yeezy didn't record a voiceover for me for this video. I didn't learn how to do impressions. This is AI.

**[12:06](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=726s)** So let me come back to my original voice for a second because this is crazy. Today on Metaverse, I posted AI Kanye covering popular songs. Here's an example of him singing Day 'N Nite.

**[12:15](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=735s)** Day 'n Nite. Whoa. I toss and turn, I keep stress in my mind.

**[12:19](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=739s)** So that's clearly crazy, and I started thinking, you know, "What are the implications of this for the music industry?" Now all you have to do is record reference vocals and replace it with a trained model of any musician you like, which is exactly what I did.

**[12:30](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=750s)** I found this Kanye-style beat on YouTube. I wrote eight bars, and I'm gonna record them now, and then I'm gonna have AI Kanye replace me. I got a fantasy that's beautiful, that's dark and twisted.

**[12:41](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=761s)** But I attacked [REDACTED:location] whole religion all because of my ignorance. What was I thinkin'? That was some bitch shit. I lost Adidas, but I'm still Yeezy. Back in [REDACTED:location], [REDACTED:gender], I'm a genius.

**[12:50](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=770s)** [REDACTED:gender] in the hood just like I'm Eazy. Kanye Weezy, [REDACTED:location] of Chicago, life ain't easy. All praise be to Lord Jesus. Ghanda, please rest easy. All right, let me cut it there.

**[13:00](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=780s)** Let me cut it there. So let's hear those vocals I just recorded now with Kanye over them. I got a fantasy that's beautiful, that's dark and twisted. But I attacked the whole religion all because of my ignorance.

**[13:12](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=792s)** What was I thinkin'? That was some bitch shit. I lost Adidas, but I'm still Yeezy. Back in [REDACTED:location], [REDACTED:gender], I'm a genius. [REDACTED:gender] in [REDACTED:location] hood just like I'm Eazy.

**[13:20](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=800s)** Kanye Weezy, [REDACTED:location] of Chicago, life ain't easy. All praise be to Lord Jesus. Ghanda, please rest easy. All right, let me cut it there. Let me cut it there.

**[13:29](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=809s)** Yo, that new- So you [REDACTED:gender] kinda get the, uh, the gist of what he was doing there. But I think, um, a lot of times when we hear AI music, AI music, uh, that's what it is.

**[13:38](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=818s)** It's like someone taking, uh, the, the regular songwriting process where you go get production or do the production yourself, uh, you write the lyrics and then record your own vocals.

**[13:48](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=828s)** And then what people are calling AI music is really just style transfer or voice conversion, where they're taking that voice and turning it, it into someone else's. So this is actually the first-- Shout out to, this [REDACTED:gender]'s name's, uh, Roberto Nixon, if I'm not mistaken.

**[14:00](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=840s)** And I saw this video, and it kind of... I think it just definitely changed the trajectory of, of what I was doing at the time. I dropped everything and was like, "I have to figure out how the heck he just did this Kanye West, uh, voice thing."

**[14:10](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=850s)** Uh, so I, I pretty much, uh, followed, uh, the steps in his video. I dove into some Discord servers and some subreddits, and that's how I really figured out how to, uh, do this for myself.

**[14:20](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=860s)** Um, so, so I think, uh, that's, that's one compartment that I've kind of, like, created for AI music and put it, um, uh, to the side. The other one-- Or actually, I, I have a, a couple more examples of, of this as well.

**[14:32](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=872s)** Let me... I think of, the, the next one is-- How many of you [REDACTED:gender] were familiar, by show of hands, how many of you [REDACTED:gender] heard that Drake AI song that went viral last year?

**[14:44](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=884s)** Okay, we got a couple people. Nice. Um, so I'll, I'll play it. I don't wanna play the whole thing, but, uh, again, this is another example of, uh, voice conversion.

**[14:52](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=892s)** And a lot of people were saying, "Oh my God, he pressed a button and generated a whole Drake song," and that's not really the truth. Uh, this kid is, his name is Ghostwriter, the, the person behind the song, and he did an interview where he talked about the process of, uh, creating the song, and it was all

**[15:04](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=904s)** him except for the actual vocals. He, like, changed his voice to sound like Drake and, and The Weeknd. I'll play a little bit of it. [singing]

**[15:19](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=919s)** I came in with my ex like Selena on the flex, ayy. Bumping Justin Bieber, the fever ain't left, ayy. She know what she need, yeah, I need her, she blessed, ayy.

**[15:30](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=930s)** Giving you my best, ayy, yeah. You got my heart on my sleeve with a knife in my back. What's with that? Ayy. [REDACTED:age], I love him, that my [REDACTED:gender].

**[15:39](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=939s)** That's my slatt, ayy. Metro made the beat, so you know that it's gon' slap, ayy, yeah. It's gon' slap, ayy. Tell 'em run it back. Talking to a diva, yeah, she on my nerve.

**[15:51](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=951s)** That's actually my favorite part, but I'ma cut it off. [laughs]

**[15:54](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=954s)** Um, so the Drake song was interesting to me 'cause I kind of saw it unravel. Like I, I think I found the video or heard the song when it was, like, under 1,000 views, uh, p- being posted in some of those sub- subreddits that, that I was talking about.

**[16:07](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=967s)** Uh, but it went super viral. I think he got like 9 million streams in the first 24 hours. He was on his way, this [REDACTED:gender], uh, Ghostwriter, was on his way to charting, of course, before the RIAA got ahold of it [laughs] and was like, "We're shutting this down."

**[16:19](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=979s)** So he got DMCA'd, and the song got wiped from everywhere. Uh, you can still find it on the internet, but it, it pretty much got wiped from everywhere. And, uh, I just thought, I said, "[REDACTED:gender], this is really gonna change everything."

**[16:29](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=989s)** But again, everybody was calling it and saying it was AI music without, uh, being specific about what ki- kind of, uh, AI music it was. Um, so I have a couple more videos to show you [REDACTED:gender], but I just wanted to go over the Drake one 'cause I thought that was pretty cool.

**[16:42](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1002s)** This next one is actually my favorite example of voice conversion that I've seen to date. Let, let me backtrack a little bit. These two songs that I just played, or videos that I just played, are from a rough- roughly a year ago.

**[16:54](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1014s)** I think March of last year or April of last year. Since then, the voice conversion tools have gotten 10 times better, and, like, 'cause it-- When I listened to the Kanye West one back then, it was amaz- it literally blew my mind, no, no lie.

**[17:06](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1026s)** And today I kind of listen to it and I'm like, "Wow, it sounds... It's really artifacty. It's, it's bad. It doesn't exactly sound like a natural human Kanye West."

**[17:13](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1033s)** But today they have stuff that sounds almost exactly, you know, like Kanye West. I think-- And I say the kids because when I joined the Discord server, it was literally a bunch of, like, [REDACTED:age], [REDACTED:age], [REDACTED:age] doing this, [laughs] uh, these, these conversions.

**[17:25](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1045s)** Um, but, uh, the kids have gotten a lot better at, like, t- uh, training, training, uh, these, um, models, these voice models.

**[17:35](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1055s)** Uh, so the next one is actually my favorite, uh, example of voice conversion. Uh, how many of-- By show of hands, how many of you [REDACTED:gender] in here are familiar with Randy Travis?

**[17:44](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1064s)** Yeah, I knew I was gonna get y'all back there. Yes, sir. Yes, sir. Okay. So Randy Travis, um, and forgive me 'cause I'm not exactly sure how this happened, but he lost his voice some time ago.

**[17:55](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1075s)** And, uh, Randy Travis and his team kind of saw this AI thing unraveling or un- unfolding and decided to sit down, write a song

**[18:04](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1084s)** Uh, produce a song, and then use this voice conversion technique for, uh, Randy to sing the song without him actually singing the song. So this is one of my favorite examples.

**[18:13](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1093s)** I think also in the last year or so, the,

**[18:17](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1097s)** the not-- maybe temperament is not the best word, but

**[18:23](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1103s)** the general public opinion about AI music has shifted a little bit. It hasn't gotten too much better. It's really taboo, honestly. Like, I was a little bit, uh, nervous about doing this conference 'cause, like, people just do not like AI music at all, don't want it in their lives.

**[18:35](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1115s)** But since then, this, this R-Randy Travis song came out a couple of months ago, or a couple weeks ago, I think it was.

**[18:42](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1122s)** And when I looked at the YouTube comments of this video, the feedback was overwhelmingly positive. People were, like, in the comments saying, "I'm c-- I'm a [REDACTED:age] [REDACTED:gender], I'm bawling tears right now listening to this Randy Travis song."

**[18:55](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1135s)** Um, like, they were like, "I-- We don't care how we get Randy, as long as we get him back. We'll, we'll take AI or not." You know what I mean?

**[19:00](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1140s)** So i-it just was a, a really cool example of, I think, how voice conversion can be used in the, in the right way, you know, by, by the original artist.

**[19:07](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1147s)** So I'll go ahead and play some of this as well. [singing]

**[19:54](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1194s)** Hello, hello. Okay. Sorry, I apologize to the Randy Travis fans in the back. I'm, I'ma cut him off a little bit 'cause I, I do wanna keep it going.

**[20:00](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1200s)** But, um, even though I'm not super into country music, I, I, I thought it was really touching that he was able to, like, get with his team and, and use, uh, AI to, uh, to create, um, new original music.

**[20:10](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1210s)** I thought that was really cool. Uh, so that, that pretty much, uh, takes care of the style transfer stuff. I've showed you [REDACTED:gender] some examples. The next thing I wanna get into is, uh, text to music.

**[20:20](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1220s)** Um, and I'll go over full songs as opposed to, uh, um, uh, the, the short samples that I was talking about. If you, uh, go-- A-again, just wanna remind you [REDACTED:gender], if you go to the link, aietalk.com/music, and send me the question on there, I can see it pop up on my screen.

**[20:37](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1237s)** Um, and so, so I can, like, answer it in a, in a, in motion. I also wanna repeat it out loud for the transcription and all that good stuff.

**[20:43](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1243s)** Um, okay, so text to music. Text to music. Text to music. I'm gonna show you [REDACTED:gender] a couple examples. The w-- I, I broke text t-to music down even a l- a little bit further, uh, by

**[20:57](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1257s)** having... I have a couple folders here, and I think the way I did text to music was-- Yeah, m-meme songs and samples. Uh, okay, by show of hands, how many of you [REDACTED:gender] have heard about this Drake and, uh, Kendrick Lamar beef going on?

**[21:10](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1270s)** Okay, dang. Okay, y'all are, y'all are up on game. I appreciate y'all. [laughs] Okay. Um, so

**[21:19](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1279s)** for anyone who hasn't been paying attention, just know that one [REDACTED:gender] said very disparaging words about another [REDACTED:gender], and then the internet ran with it. So I don't have to catch you up on eighteen million songs that these [REDACTED:gender] have recorded now. [laughs]

**[21:33](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1293s)** I couldn't even keep up with myself, to be honest with you. Um, but, but yeah, so, so w-- basically, the internet ran with this whole concept of BBL Drizzy, and Kendrick Lamar said a lyric in one of these diss songs that they had back and forth over the last couple weeks where he called Drake BBL Drizzy.

**[21:47](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1307s)** If-- I, I don't wanna explain BBL to y'all. I ain't gonna lie to you. Um, so ho-hopefully you, you understand what a BBL is, and they call him BBL Drizzy.

**[21:53](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1313s)** And it's funny because, like, uh, it can be taken a, a couple different ways, but I'll just play the music so I'm not rambling too much. [singing]

**[22:13](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1333s)** My grandma would probably cuss me out for, uh, turning that off early, but I'ma cut it there and, um, basically say that, that this song was gener-- Th-- To me, this is

**[22:38](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1358s)** w-really what gets to what AI music is. Uh, because, uh, there's a comedian named King Willonius who logged into Udio, one of the tools I'm gonna tell you about, typed in a prompt, I think typed in some lyrics, if I'm not mistaken, and generated this song.

**[22:51](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1371s)** He didn't get in a studio. He didn't record his vocals. There was no voice conversion. He just typed in some words and got this BBL Drizzy song. Um, and I, I think, uh, this is, like, a monumental moment in music as well because it was one of the first times I saw something like this go viral.

**[23:08](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1388s)** And I think we'll get int- we-- I mean, we can, if you [REDACTED:gender] are interested, we can get into, like, some of the legality of AI-generated music and the copyrights around it.

**[23:16](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1396s)** Um, but, but I think this, this moment where he, he created this BBL Drizzy song and it went viral, it's been used in a bunch of different songs now.

**[23:25](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1405s)** It's, like, it's, like, monumental. But, but, but this is text to music. There was no prior recording. He just generated, uh, this song. One, one-shot, uh, prompt to a song.

**[23:36](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1416s)** I think I might have one more good example for-- Y'all, I'll, I'll play this for a little bit.

**[23:45](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1425s)** ElevenLabs is another, uh, AI startup that has now entered the text-to-music space, and this is a song that they generated. Uh, again, no prior recordings. This is just text.

**[23:58](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1438s)** Uh, music came out the other end, and it went viral on Twitter. [singing]

**[24:14](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1454s)** One, programming young. Dreaming that one day we'd make it work. Lines of code we'd write all night. Hoping that one day we'd get it right.

**[24:33](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1473s)** Can we teach the-

**[24:36](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1476s)** Oh, he was about to get into it. I, I cut off a little too early. But, but basically this is a sort of meta song because it's an AI model singing about GPUs. [laughs]

**[24:43](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1483s)** Um, and I thought that that was pretty cool. Uh, but, but yeah, another text-to-music song that I would kind of put into the, uh, meme, the meme song category.

**[24:53](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1493s)** Uh, with that being said, I think I had... Oh, yeah, so, uh, audio to music. These are actually the most interesting samples-- examples, and also, uh, the shortest if I'm not mistaken.

**[25:04](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1504s)** Um, so I'll get into some of these. These are really cool. I, I think the, the people who are like, uh, musicians or artists who have, uh, a lot of talent already, uh, like m- musical talent already are, are into, um...

**[25:22](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1522s)** Oh, let me play this. Into this style of, uh,

**[25:26](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1526s)** music generation because it takes an existing sound and transforms it into-

**[25:28](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1528s)** You might notice that I sound like Ky-

**[25:30](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1530s)** A new Yeezy track goes hard-

**[25:31](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1531s)** Into another song. Uh, an, an existing sound and, and turns it into music, sorry. [beatboxing]

**[25:58](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1558s)** So th- uh, this is, uh, using Stable Audio. It's another tool. It's not Suno or Udio, but it is called Stable Audio. And I think this was the first tool I saw that had this feature publicly available where you could put audio in and get a, a song out or get music out.

**[26:12](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1572s)** Maybe not a, a full song. Um, but I, I, I really like this because it-- I think it unlocks a lot of different ways to create music. Um, so I th- I think that'[REDACTED:url]- I might have one more example to show you [REDACTED:gender].

**[26:26](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1586s)** This one was cool. This is also from the, the Suno team as opposed to Stable Audio. [drum beating] This one's pretty good. [rock music]

**[26:51](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1611s)** Nice. Okay. Um, so I thought that was pretty cool because literally all he recorded was his fingers drumming like that on the desk, and then out came this full song with the guitar and all these other instruments.

**[27:02](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1622s)** Um, so I think that'[REDACTED:url]- You [REDACTED:gender] kind of get the, the gist of like what, uh, audio, uh, audio to audio, um, model generation or music generation can be like.

**[27:11](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1631s)** Um, and I wanna say with that, we can get directly into actually generating some songs ourselves. Okay, we could talk about how it works, but, uh, it-- You [REDACTED:gender] didn't really seem so much interested in like the technical side [chuckles] when I was looking at the poll, so I could briefly touch on it.

**[27:29](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1649s)** But I think, um, h- how-- By show of hands, how many of you [REDACTED:gender] saw that Suno and Udio have been, uh, are getting sued this week? You [REDACTED:gender] saw that?

**[27:39](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1659s)** Already?

**[27:39](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1659s)** Yeah. The RIAA just, uh, filed a complaint against both services. So, um... And, and what they're alleging is that these, uh, AI models are trained on massive music datasets that are copyrighted, and we are-- Well, not we.

**[27:53](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1673s)** Uh, don't, don't put me in no indictments. I do not wanna be [laughs]

**[27:57](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1677s)** But-- 'Cause I, I don't-- That, that's another thing I, I didn't mention at the beginning, but I have no affiliation to Suno, Udio, Stable Audio, Boomy, no one. Like I, I, I just like this stuff and learned it and, uh, figured it out and wanted to do a presentation on it.

**[28:09](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1689s)** Um, but, but what they are alleging is that Suno and Udio are infringing on their copyrights by training on this, this music.

**[28:20](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1700s)** That, that last song that you played before, that just really sounded like Tom Petty.

**[28:23](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1703s)** Yeah. Yeah. [laughs] Yeah, we had a, a comment from the audience saying that the last, uh, generation sounded like Tom Petty. Um, if you are more interested in how these models actually work, the architecture, transformers versus diffusion, uh, I have a link on the page that I mentioned earlier.

**[28:39](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1719s)** If you click on the Notes button and then scroll all the way to the bottom, I have compiled a list of all of the, uh, music model papers. So if you [REDACTED:gender] are interested, uh, there's some-- you, you can find it there.

**[28:52](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1732s)** Um, okay. So what I wanna do now as we get into, uh, Udio and Suno, there is a lot less people than I thought there was gonna be, so this'll work well, hopefully.

**[29:03](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1743s)** But there's a business card on the table in front of you, and that business card has a secret code on it. This is a little PVP, uh, survival of the fittest.

**[29:15](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1755s)** Like may, may, may the best [REDACTED:gender] win. But if you take that secret code, go to the link that I showed earlier, let me put it on the screen again,

**[29:26](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1766s)** and click on the Gateway button, there should be a green Gateway button that looks like this. If you put in that code, what will pop up is a username and a password.

**[29:39](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1779s)** If you use that username and password to sign into any of these services...

**[29:44](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1784s)** Let me try and make it a little bigger than that.

**[29:49](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1789s)** If you wanna get into Udio, you can use Google, Discord, Twitter, Apple. I've signed up for all the services. If you wanna get into Suno, you can do Discord, Google, or Hotmail, Microsoft, whatever they're calling it nowadays.

**[30:03](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1803s)** And then you can sign into-- So what I did for this presentation so you [REDACTED:gender] could generate music, uh, freely, because I, I, I know i- in the, the show notes, uh, for this workshop, I put that you [REDACTED:gender] should have your own account, but I also thought it would be cool if we could do like unlimited

**[30:15](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1815s)** generations as opposed to what they give you on the free, uh, account. So what I did was I signed up and paid for a Premier account for Udio and Suno and gave you [REDACTED:gender] the login just now.

**[30:25](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1825s)** So if you go log in, you can generate music as we're talking about, uh, the next couple steps.

**[30:33](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1833s)** Just know that, uh, I, like, I think 2FA is on Apple, if I'm not mistaken, so there might be some difficulty getting in, but just try and get into one of these services, then log into Udio or Suno.

**[30:45](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1845s)** And, and the w- the, uh, URL for that, I think I have it here, is U-D-I-O.com once you've signed into one of the other, uh, authorization services, or [REDACTED:url]U-N-O.com will get you into, uh, one of these, one of these sites.

**[30:59](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1859s)** It worked.

**[31:00](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1860s)** Worked? Nice. Awesome. We got somebody in. Oh, another person. Oh, awesome, awesome, awesome. Hey, PVP, some of you [REDACTED:gender] might not make it. I'm not gonna lie to you. [laughs]

**[31:10](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1870s)** But yeah, I just wanted to do that so you [REDACTED:gender] had, um... And actually what I'm gonna do as well, like when you [REDACTED:gender] are in your seats generating songs, there's another link on this, uh, uh, aietalk.com/music page where it says Submissions.

**[31:22](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1882s)** What I wanna do, uh, we might be tight on time, but what I wanna do is have everyone who generates songs here in person to submit to this link.

**[31:32](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1892s)** Uh, it's basically just a Google Form. So you generate some music,

**[31:36](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1896s)** take the link, sh- the share link to that music on either service, uh, click on this link here, Submissions, and submit your song. And I think what I'm gonna do at the end is just take like a random number generator, and, uh, two people will be selected to get access, like, keep access to these two accounts that

**[31:52](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1912s)** I set up. So one of you [REDACTED:gender] will walk away with like a Suno account, one of you [REDACTED:gender] will walk away with a Udio account.

**[31:59](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1919s)** And like I said, I, I paid for the Premier. It's, I didn't pay for the whole year. After they got sued, I was like, "Yeah, I might not wanna invest." [laughs] [laughs]

**[32:07](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1927s)** So I just went ahead and did 30 days.

**[32:12](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1932s)** Okay, so we can get into some of the techniques. W- while, while we're on this topic, uh, and you [REDACTED:gender] are hopefully generating in your seats as well, does anyone here have a birthday this week?

**[32:23](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1943s)** Nice, my [REDACTED:gender]. Randy Travis. Um, what's your name?

**[32:30](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1950s)** Patrick.

**[32:31](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1951s)** Patrick. Okay, I think what we're gonna do is generate a, a birthday song for Patrick,

**[32:35](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1955s)** and I'm gonna do that from my account. [laughs]

**[32:40](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1960s)** Wait, what's... Uh, one more time.

**[32:42](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1962s)** I'll be immortalized.

**[32:43](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1963s)** Yes, absolutely. [laughs] Patrick, my [REDACTED:gender]. Uh, Randy Travis. Oh, they're gonna block that. Fan and, uh, music.

**[32:59](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1979s)** I'm not even gonna try. [laughs] There you go.

**[33:07](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1987s)** Yeah, they just... I don't know, U- Udio may not be as bad about this, but, uh, if you put, uh, artist names, and obviously now because they're being sued, but if you put artist names, they like, they, they have a content filter, you know what I mean?

**[33:19](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=1999s)** They don't-

**[33:23](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2003s)** Yeah, but like

**[33:26](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2006s)** Absolutely. I'm, I'ma talk about that as well, like ways to kinda get around the filters. Um, but yeah, that definitely works. Uh, we had a comment from the audience that basically said if you, like, change the spelling up a little bit and then put like the style of music that the artist is related to, you can, uh,

**[33:44](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2024s)** you can skate.

**[33:46](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2026s)** He's an attorney.

**[33:47](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2027s)** An attorney?

**[33:49](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2029s)** He's a patent attorney, so put that in there.

**[33:50](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2030s)** Oh, shit. Oh, you're the one suing, uh, Suno and Udio. [laughs] [laughs]

**[34:02](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2042s)** Uh, birthday song for Patrick. Let's put in some...

**[34:08](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2048s)** Well, yeah, Patrick, what do you like? What kind of music you like?

**[34:14](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2054s)** It's a weird question. Uh, it would be The Band.

**[34:18](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2058s)** Which is what genre?

**[34:21](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2061s)** Rockabilly.

**[34:22](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2062s)** Rock? One more time.

**[34:25](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2065s)** Rockabilly.

**[34:26](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2066s)** Rockabilly. I don't... I'm, I'm gonna be honest with you, I'm lost.

**[34:31](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2071s)** Did you say The Band? The Band. The Band. Yeah. Yeah. That's kind of like... I guess you would call it rockabilly.

**[34:37](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2077s)** Let's go ahead and generate a song for my [REDACTED:gender] Patrick.

**[34:41](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2081s)** Cool.

**[34:41](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2081s)** And then I'm gonna take the same prompt.

**[34:45](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2085s)** I'm kinda getting into some of the, um, prompting techniques here, but

**[34:50](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2090s)** you [REDACTED:gender] are able to see this screen, I hope, and see what I'm doing.

**[34:56](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2096s)** And then we'll play a song. Uh, couldn't generate that. Song description, name Randy Travis.

**[35:03](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2103s)** What about Tandy Ravis? Ravis.

**[35:19](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2119s)** Who is Ravis? Listen, [REDACTED:gender], just give me my song.

**[35:29](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2129s)** All right. All right, so I'm not monologuing the whole time. I'm gonna go ahead and wrap it up. But I, I... The way I think of these two different services is that, uh, Udio is more like a songwriting partner.

**[35:43](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2143s)** Um, they have an experimental model that you [REDACTED:gender] now ha- have access to if you log into that Premier account that I paid for. Uh, but, but the default Udio experience is that you generate 30 sec- 30 seconds of music at a time.

**[35:54](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2154s)** Um, and you can either extend that idea, remix that idea, or there's a third option I didn't write here, and you can scrap it, 'cause a lot of times, you know, you get weird stuff, uh, when you, when you're not great at prompting.

**[36:05](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2165s)** Um, but you can also use inpainting, uh, to, to modify [REDACTED:url] uh, specific sections of a song, like if you wanna change or tweak one or, or two little things.

**[36:16](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2176s)** And then now they have this feature o- on, uh, within Udio where you can do the audio to audio, and it, it allows you to upload music. Um, so I, I- If you are an artist and you write songs or have written a song before, or spoken word or anything,

**[36:32](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2192s)** I would urge you to try to take one of your creations, especially if you've recorded it, it gets crazy. If you've recorded some music before, you should take the tempo, uh, the key that that song is in, and your lyrics and put it into Udio and see what comes out the other end.

**[36:49](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2209s)** It's blown my mind a couple of times. I've taken a couple of my own songs and putting them in, and it, and it gets crazy what, what comes out the other side.

**[36:55](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2215s)** Like, Udio does me better than I do me sometimes,

**[36:59](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2219s)** honestly. So, so it, it's a really cool experience if you have, like, e- pre-existing music, you can, uh, really play with Udio a lot. And then the way that I think about Suno, um, is your in-house music producer.

**[37:12](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2232s)** Uh, I like to describe it in a way that I, I feel like

**[37:17](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2237s)** somewhere in the system prompt of Suno's model, they have, like, Top 40 music in there, 'cause it always comes out really polished and clean, and maybe it's the way that the, the data that they put into the mu- into the model in the first place.

**[37:27](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2247s)** But I, but, uh, my experience with Suno has that been, been that, uh, it just comes out really, really clean, um, Top 40-ish. One thing it's gotten really, really good at lately, this is like a, a, a side note, is that when I first ...

**[37:41](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2261s)** I, I personally have onboarded, like, I think a dozen or so people over the last couple weeks because I wanted to, um, understand what is the actual use case, uh, for these services.

**[37:51](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2271s)** So I just started onboarding friends and family, some of my music friends, some people that are not into music at all. And what I found when, uh, a couple weeks ago, was that, like, when I would generate songs, uh, if you're not super specific and counting the syllables in each line of the song, when you're getting into

**[38:07](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2287s)** the, the custom mode of Suno, it'll ... The timing of the beat and the artist's, quote unquote, the vocal's, uh, lyrics, gets super off. Really, really, really off. Um, but they've gotten really good about this lately.

**[38:20](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2300s)** Like, uh, the last couple songs I've generated from Suno aren't off. Um, they've-- The song structure's a lot better, 'cause that's another tip we'll get into. The, the song structure really, um,

**[38:31](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2311s)** has improved a lot, um, um, in Suno over the last couple weeks. But, but it's more or less the same, just the outputs are a little bit different from, uh, Udio.

**[38:40](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2320s)** And now we get into the tutorial. Um, so have you [REDACTED:gender], anyone submitted any songs yet?

**[38:48](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2328s)** Let me see. Let me recheck. I was just, uh, generating some music for my [REDACTED:gender] Patrick. We're gonna play that in a second. But that was, that was the basic tutorial.

**[38:57](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2337s)** You kind of ... It's about as simple as it gets. Like, it really, really lowers the barrier to entry for creating music, and I think we, we can get into some, some other stuff a- about, like, more conversations about that.

**[39:07](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2347s)** But I think it ... For now I'll just say that it, it lowers the, the barrier and makes it easier to, uh, create stuff for [REDACTED:url] you know, specific situations.

**[39:16](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2356s)** Okay, nice, we have a couple submissions. We do have a couple submissions. But the gist of it is you go to Udio.com, you log in,

**[39:24](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2364s)** you go to this, uh ... Oh, they used to have ... Oh, I guess here at the top it al- it always says Create. Then you can type in,

**[39:33](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2373s)** oh, what's another one? The AI Engineer World's Fair.

**[39:41](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2381s)** Let me start over. A song about the AI Engineer World's Fair.

**[39:49](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2389s)** And I know, uh, the organizer Benjamin Duffey, Dunphy really likes old school hip hop.

**[39:58](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2398s)** Boom bap. So I'll generate a song. So you come in, you type in your prompt, you hit Create. Uh, there's a couple of different options down here. Again, if you have a free account you won't th- see this experimental longer song.

**[40:10](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2410s)** Um, uh, you'll, you'll be defaulted to the Udio 32 model. But you can come in and write your own lyrics on top of this prompt that you just put in.

**[40:20](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2420s)** Or, or you can select to only have an instrumental generated as opposed to, uh, a full song with lyrics and everything. Um, so a- at, at its core, that's how it works, for pretty much all these services as well.

**[40:30](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2430s)** There's not too much beyond that that you need to know to start generating music. I would argue that there's a lot more that you need to know if you wanna get good at it, but that's, that's pretty much, uh,

**[40:38](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2438s)** how we, um, generate music on both services.

**[40:42](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2442s)** And what I like to do, just to get a nice even comparison, is use the same exact prompt. I'll refresh the page, 'cause, like, for some reason they're really buggy, uh, sometimes, where if you generate song after song without refreshing the page, you get, like, extensions of songs as opposed to a brand-new song.

**[40:59](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2459s)** But I will go ahead and create based on this prompt.

**[41:06](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2466s)** And then I'ma come back because we've now gone over the basic tutorial. I'ma come back and look at some questions, 'cause I know some questions came in. Nice.

**[41:15](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2475s)** And in the meantime, while I'm getting my thoughts together, I'm going to, uh, play my song, or the song that, that was created for Patrick, wishing him a happy birth- Oh, moderation error.

**[41:26](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2486s)** They didn't like your, um, or my, my Randy Travis.

**[41:32](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2492s)** Let's go ahead and play this one for a little bit. [upbeat music]

**[41:40](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2500s)** It's your day, Patrick. We're singing loud for you. Oh yes, oh yes, it's true. It's your time, Patrick. Celebrate the whole day through. Oh yeah, oh yeah, you know.

**[41:55](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2515s)** Ooh. Yeah. Yeah.

**[42:13](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2533s)** Happy birthday. Ooh yeah. Oh, we know, Patrick, you love that rock and roll. Oh yeah, yeah. Oh yeah. Hey

**[42:32](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2552s)** Patrick, what'd you think?

**[42:33](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2553s)** It's great. Thank you. [laughs] Theme song to my sitcom. [laughs]

**[42:40](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2560s)** Patrick said it's the, the theme song for his sitcom. I'm gonna play these other two quick. I just wanna hear what they sound like. [singing]

**[42:52](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2572s)** Uh, real quick, if you click on the actual song name, you can see the lyrics on the Suno side.

**[43:01](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2581s)** Birthday candles flame so bright. For a connoisseur of music's light.

**[43:12](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2592s)** Rocking through the day and night, night. Patrick's world is pure delight.

**[43:25](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2605s)** I'm gonna try the other version, see if, uh... Was that more your speed, Patrick?

**[43:29](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2609s)** Yeah, they're both great.

**[43:29](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2609s)** Oh, awesome. Okay. All right. Oh, we got five minutes left on the presentation.

**[43:42](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2622s)** Birthday candles fla-

**[43:44](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2624s)** Okay. So either they generated the same song twice or...

**[43:51](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2631s)** Yeah, maybe. Yeah. Let's see what the AI Engineer World's Fair song. Uh, and actually, l- let's address these questions 'cause we only have a couple minutes left.

**[44:02](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2642s)** And then I'll get into the notes real quick 'cause, uh, I did wanna show you [REDACTED:gender] some of the prompt stuff. The truth is that, like, I have everything in, um, under the Notes section, like pretty much everything I talked about today.

**[44:12](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2652s)** Also, when the recording becomes available, you can come back to the same page, get, uh, access to the recording, and then I'll hopefully have the transcript up in, like, an hour, um, because I recorded it myself.

**[44:23](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2663s)** But if you come here to this page, aietalk.com/music, and click on the Notes section, um, and you wanna not listen to me talk about the prompts, you can find the prompt stuff yourself, uh, not quite all the way at the bottom, but here, uh, close to the bottom.

**[44:39](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2679s)** And, uh, this is a GPT prompt, meaning you literally can go to ChatGPT, use this prompt. It, it got a little bit weird. Like, for some reason when I use these closing brackets in GitHub, um, it, like, basically disappears the whole...

**[44:52](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2692s)** And, like, you won't even see lyrics anymore. But basically, what you can do is... I, I think even this would work. Like, GPT-4 is now smart enough to do this.

**[44:58](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2698s)** You can take and you can put in this, uh, template, and then actually fill in the top here where it says Song Description, and GPT will actually produce some coherent lyrics.

**[45:06](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2706s)** And it allows for better music generation when you, uh, come in with the lyrics, as opposed to giving it a general topic and hoping it comes up with good lyrics itself.

**[45:14](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2714s)** You can kind of tweak the lyrics yourself before you start to generate. So that's the GPT prompt. And then for the music model prompts, uh, these are pretty much just examples of what we, it, uh, just did with, uh, Patrick and, um, the AI Engineer World's Fair song.

**[45:27](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2727s)** It's just, like, a general description of a song, um, that you wanna hear, that you wanna generate, and then it pops out the other end.

**[45:35](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2735s)** Uh, super pressed for time. Um, there are some official Udio and Suno tips, um, that are very useful as well. And then here, I wa- I kinda wanna get into the Prompt Master thing, actually.

**[45:53](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2753s)** Philip asked, "Is there a way to transfer-- to do voice transfer of a more generic voice rather than a specific v- voice?" Referring to, uh, the voice conversion stuff that we talked about earlier.

**[46:04](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2764s)** And I think the end of that question got cut off

**[46:08](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2768s)** 'cause you said, "Like..."

**[46:10](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2770s)** Yeah, like, like for copyright reasons. I don't wanna be Eminem. I wanna do, like, generic [REDACTED:origin] rapper voice.

**[46:16](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2776s)** Are you talking about doing voice conversion training, like training models yourself? Like going to one of the services or downloading the tools? You literally can just take and blend multiple voices.

**[46:25](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2785s)** So the way that it works is, like, you need, depending on what service or model you're us- or what, um, um, training tool set you're using, you need, like, minimum six seconds of someone's voice to start training.

**[46:37](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2797s)** Um, and, and you get, like, a kind of coherent model after that. But what you can essentially do is just six seconds of your voice, six seconds of his voice, six seconds of Emi- Eminem, and it kind of, like, blends it together.

**[46:46](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2806s)** Or you can just go to a TTS service and get, like, an actual, like, robot voice, like someone-- a, a voice that doesn't belong to a real person, and then use that to train on.

**[46:54](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2814s)** So yeah, for copyright purposes, yeah, you can, you can do that.

**[46:59](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2819s)** Dang, they gotta wrap it up. Okay, um,

**[47:02](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2822s)** what recommendations do you have to help advocate for the responsible and ethical use of...

**[47:09](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2829s)** Yeah, sorry about that. I don't know why the questions are getting cut off.

**[47:15](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2835s)** Oh, ethical use of AI music. Um, [sighs] that's a good one. I'ma be honest, I'ma plead the Fifth 'cause I'm not a lawyer.

**[47:27](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2847s)** I'ma, I'ma be completely honest. [laughs] I'ma be completely honest.

**[47:30](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2850s)** Maybe the other thing to do is law.

**[47:32](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2852s)** Oh, yeah, yeah. Good point. Um, what tool generates the best cloned voice that can match emotional tone, like Kendrick Lamar's Euphoria three switches? What is the best cloned voice?

**[47:43](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2863s)** I would definitely look into RVC. If you can-- You can use RVC in the cloud. You don't have to... Like, when you Google RVC, there comes up a bunch of tutorials on how to run it yourself locally.

**[47:51](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2871s)** You do not have to do that. You can run it in the cloud 'cause y- you need, um, some decent hardware to do, like computer hardware to do it.

**[47:58](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2878s)** But, but definitely look into RVC. It's the best, uh, right now. Can we have access to the slides? Yeah. And my time is up shortly. Oh, oh, my-- Did my thing go to sleep?

**[48:08](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2888s)** It did go to sleep.

**[48:10](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2890s)** I think I heard a question about how to log into your accounts.

**[48:15](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2895s)** Oh, to log into Udio, Udio or Suno?

**[48:17](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2897s)** No, to get the Google Docs.

**[48:20](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2900s)** Really? Uh-

**[48:23](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2903s)** You said request access through Google.

**[48:25](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2905s)** Oh, okay, okay. Sorry. That's my blunder. Um, that was pretty much it. Oh, r- Rate Your, Rate Your Music is something you definitely should check out. Like, what someone basically reverse engineered is that- These models were trained on labels from Rate Your Music, so you can almost reverse engineer exactly what sound you want by going to Rate

**[48:46](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2926s)** Your Music, typing in an artist name, typing in a genre, um, or r- really just typing in what you wanna hear, and then using whatever labels they put on that music.

**[48:56](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2936s)** You put it back into the model itself, Suno, Suno or Udio, Stable Audio sometimes, I think, um, and you can get, like, very, very close to a specific, uh, sound.

**[49:05](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2945s)** I don't wanna say specific artist, but, like, yeah, you, you can get pretty close. Um,

**[49:10](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2950s)** yes. And I, I was gonna get into, like,

**[49:14](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2954s)** the law thing. I don't-- I-- You, you want me to differentiate between ethics and law, and I understand. But I was gonna get into it a little bit, but we, we kinda ran out of time, so I apologize for that.

**[49:21](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2961s)** If you [REDACTED:gender] would like, I'd love to talk about this stuff all day. If you, if you wanna approach me after the workshop, and we chop it up all day about this stuff, I, I'd love it.

**[49:29](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2969s)** Um, yeah. And, and then what I'll do for giving away the accounts, maybe I'll do, like, a live stream or something like that and do, like, a-- grab everybody's email who submitted, 'cause I think we had-- Nice, we had 12 submissions.

**[49:42](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2982s)** Let me refresh. I think we had 12 submissions, and I'll pick somebody and just, like, send you [REDACTED:gender]-- I'll change the username and password so everybody can't log into your stuff. [laughs]

**[49:50](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2990s)** And then I'll give you, uh, I'll give you the accounts. But yeah, I, I appreciate you [REDACTED:gender] for coming. Uh, hope you [REDACTED:gender] got something out of this and walked away with some music, generated some stuff.

**[49:58](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=2998s)** And I think I'll play a song to go out. [singing]

**[50:04](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3004s)** Walking through the fair. Copper wires in the air. Coders in the screens. Dreams turning into scenes. Blueprints in my hand. Robots take a stand.

**[50:19](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3019s)** Lines of code they shift. Tech minds give the gift. AI dreams they see.

**[50:29](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3029s)** This fair-

**[50:31](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3031s)** Dang, that's dope. I wonder what Udio generated.

**[50:37](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3037s)** Oh, oh, first-- 'Cause I just saw the question that someone said, uh, stems, how to, like, pull the stems out and, like, edit them. There's a tool, again, not, not, um, like I have no affil- affiliation with them.

**[50:47](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3047s)** But if you just go to-- Actually, the, the easy way to do this is let's say we just take this, uh, happy birthday song by Patrick. We go to suno.com.

**[50:56](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3056s)** All you have to do is, uh, [REDACTED:url].com or [REDACTED:url] [REDACTED:url] [REDACTED:url]. Like, literally go to the link where you just generated the song. Type in D-A-W, digital audio workstation, at the end of the, uh, URL.

**[51:09](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3069s)** Not the end of the URL, but the end of the, the domain name, and hit Enter. And I think it takes anywhere from 30 seconds to... Let's go ahead and sign in real quick.

**[51:22](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3082s)** To 90 seconds. I've had to wait longer for some of the songs 'cause it's more complicated to do. Uh, [REDACTED:url] sorry, [REDACTED:gender], I, I forgot to mention this. But yeah, like, if you go and do that, type in D-A-W at the end of the, uh, Suno song, it'll pull that [REDACTED:url] that exact song that you just generated

**[51:37](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3097s)** into this digital audio workstation and give you stem by stem, and then let you control the volume of each, each specific stem. And by stem, I just mean each, uh, specific instrument.

**[51:45](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3105s)** They do all the different instruments and then the vocal itself. So this is a really, really cool tool that I think is, like, [REDACTED:url] a startup that, uh, hasn't been around for that long.

**[51:54](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3114s)** Um, but it's, it's a really, really cool tool for, like,

**[51:59](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3119s)** uh, being able to, to, to get more control out of your generations.

**[52:03](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3123s)** So I just wanted to- D-A-W? D- D-A-W, so digital audio workstation.

**[52:10](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3130s)** And you can, like- [singing]

**[52:11](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3131s)** Birthday candles flame so bright.

**[52:15](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3135s)** Like, let's say I don't like the vocals, but I really like the music. [singing]

**[52:18](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3138s)** Connoisseur of mu- Rocking- Patrick's world is pure delight.

**[52:40](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3160s)** In the code and in the show.

**[52:45](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3165s)** And this is just vocals. [singing]

**[52:46](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3166s)** Has a patent when he's on go.

**[52:52](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3172s)** It's the bass. [singing]

**[52:54](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3174s)** Rock tunes flowing in his veins. Patrick dances through the rain.

**[53:07](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3187s)** Happy birthday, Patrick dear. Let the music keep you near.

**[53:22](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3202s)** Rock and roll all through.

**[53:26](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3206s)** So yeah, that, that's, uh, pretty much how you use Wave. It's called WavTool, that, uh, that service. So that's how you can get the stems. Th- there's also another tool called UVR5, but it gets really involved.

**[53:36](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3216s)** You do have to have, like, dec- decent hardware. But you can also use, like, uh, instead of using, like, an online service where-- I think all the accounts on WavTool right now are free.

**[53:45](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3225s)** But you can use UVR5 locally forever. It's like an open source software project that, uh, allows you to pull stems just like this, literally. You can get-- A- a- and that, that's not just, uh, AI-generated music.

**[53:56](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3236s)** Any song you can put into UVR5 and get, like, the stems from it. It's, it's actually pretty cool. I know- [audience applauding] Yeah, appreciate it.

**[54:04](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3244s)** I know you-- They're-- They want you [REDACTED:gender] to go over to the, uh, what was it called again? The general session. Yeah, the general session. So I'm, I'ma, I'ma shut the hell up now.

**[54:13](https://www.youtube.com/watch?v=CoaL4JZKsWI&t=3253s)** I appreciate you [REDACTED:gender]. Thank you. Thank you for coming. [outro music]
