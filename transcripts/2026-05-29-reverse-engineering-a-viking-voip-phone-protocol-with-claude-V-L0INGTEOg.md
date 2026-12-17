---
title: "Reverse engineering a Viking VOIP phone protocol with Claude Code — Boris Starkov, Eleven Labs"
video_id: "V-L0INGTEOg"
url: "https://www.youtube.com/watch?v=V-L0INGTEOg"
upload_date: "2026-05-29"
date_precision: "exact"
duration: "20:11"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2989
---

# Reverse engineering a Viking VOIP phone protocol with Claude Code — Boris Starkov, Eleven Labs

[Watch on YouTube](https://www.youtube.com/watch?v=V-L0INGTEOg) · uploaded 2026-05-29 · 20:11 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/V-L0INGTEOg-reverse-engineering-viking-voip-phone-protocol))

## Transcript

**[00:00](https://www.youtube.com/watch?v=V-L0INGTEOg&t=0s)** [upbeat music] Hi, everyone.

**[00:15](https://www.youtube.com/watch?v=V-L0INGTEOg&t=15s)** Thank you for coming, even though there is, uh, lunch being served now. I really appreciate you coming here. Um, I'm Boris. I work for ElevenLabs. Usually, we do agents, voice agents, um, like, all things voice.

**[00:32](https://www.youtube.com/watch?v=V-L0INGTEOg&t=32s)** But for this chat, I just wanted to show you something else. Um, you might have seen, if you've been on the third floor, you might have seen this phone booth.

**[00:41](https://www.youtube.com/watch?v=V-L0INGTEOg&t=41s)** This is swyx, by the way, the organizer. Um,

**[00:45](https://www.youtube.com/watch?v=V-L0INGTEOg&t=45s)** uh, they've built it as a, as a demo, um, demo for this summit. Uh, there is this phone inside. Um, and I don't know, how many of you have went through it?

**[00:56](https://www.youtube.com/watch?v=V-L0INGTEOg&t=56s)** Did anyone? You should totally give it a try. Oh my God. Okay. But, uh, the idea is that when, when you pick it up, you actually end up talking to AI agent, uh, with the Michael Caine's voice, uh, approved, um, legal, who, who then, uh, walks you through five questions about British AI history, and then if you

**[01:19](https://www.youtube.com/watch?v=V-L0INGTEOg&t=79s)** answer at least one of them, you can get a swag from, from ElevenLabs. So that's the idea. But, uh, today I wanna show you how I actually build it.

**[01:27](https://www.youtube.com/watch?v=V-L0INGTEOg&t=87s)** So this is how it looks like now, and this is how it looked like last week. This is the, um, old... I mean, it's not that old. It still has a, a controller inside, but it's a quite old piece of hardware, this phone.

**[01:45](https://www.youtube.com/watch?v=V-L0INGTEOg&t=105s)** And the main problem when we tried to make this happen, the main problem with the, this piece of hardware was that, um, it only had a Windows, Windows XP compatible, uh, software.

**[02:02](https://www.youtube.com/watch?v=V-L0INGTEOg&t=122s)** So it was very hard to set it up, because it turned out that nobody at ElevenLabs have a Windows, uh, laptop. Uh, we all had Macs. But also when we tried to set up like, a virtual environment, you know, also had some driver issues.

**[02:15](https://www.youtube.com/watch?v=V-L0INGTEOg&t=135s)** So, uh, what happened to this phone, uh, our team in San Francisco purchased it one year ago for some other event, and three software engineers, three senior software engineers and a Claude...

**[02:26](https://www.youtube.com/watch?v=V-L0INGTEOg&t=146s)** Uh, sorry, ChatGPT at the time, they couldn't figure out how to make it work. So it was just for one year, it was just laying there, uh, waiting for, waiting to be rescued.

**[02:38](https://www.youtube.com/watch?v=V-L0INGTEOg&t=158s)** And, um, for this project, we, we, we asked them to send it to, to London. Um, and uh, then I tried to crack it, hack it, reverse engineer it using Claude Code.

**[02:51](https://www.youtube.com/watch?v=V-L0INGTEOg&t=171s)** And this is what I wanted to talk about, how to use Claude Code not just to build, uh, applications, but how to use it to actually like, uh, reverse engineer some hardware.

**[03:02](https://www.youtube.com/watch?v=V-L0INGTEOg&t=182s)** So by the way, these slides are fully, fully made by Claude Code as well. So I... The way I made them is I, um, put the whole conversation we had about this, um, process, and then asked it to, as a context, and then asked it to make slides based on that.

**[03:20](https://www.youtube.com/watch?v=V-L0INGTEOg&t=200s)** So the goal here, uh, what we want to achieve is, uh, we have this Viking phone, the,

**[03:28](https://www.youtube.com/watch?v=V-L0INGTEOg&t=208s)** uh, retro legacy Viking phone, and we want to connect it to a conversational AI agent by ElevenLabs. Uh, it can only make a phone call to a phone number, so we need to put Twilio in between just, um, to handle that SIP, SIP domain complexity.

**[03:45](https://www.youtube.com/watch?v=V-L0INGTEOg&t=225s)** So it goes Viking phone, then Twilio, then ElevenLabs.

**[03:49](https://www.youtube.com/watch?v=V-L0INGTEOg&t=229s)** Um, yeah, the problem, [laughs] I have a Mac.

**[03:55](https://www.youtube.com/watch?v=V-L0INGTEOg&t=235s)** Uh, so we couldn't really like easily set it up. Uh, so what we ended up doing, what I ended up doing instead, I, uh, connected the,

**[04:07](https://www.youtube.com/watch?v=V-L0INGTEOg&t=247s)** connected, uh, my laptop to the phone via router and, uh, started, uh, exploring. I mean, by saying I started exploring, uh, Claude Code started exploring it. So first, it, um, Nmap'd all of the ports that were available, uh, so port 1001, um,

**[04:30](https://www.youtube.com/watch?v=V-L0INGTEOg&t=270s)** which turn- turned out to be the wrong one. It was just a electronics tunnel.

**[04:36](https://www.youtube.com/watch?v=V-L0INGTEOg&t=276s)** Um, then it proceeded to iterate, and the next one was the actual, uh, target port that could be used to communicate with the phone. So step one, Claude Code found the way to communicate with the phone.

**[04:49](https://www.youtube.com/watch?v=V-L0INGTEOg&t=289s)** Um, then, uh, then it started discovering it. So it sent, um, some random sequence. I mean, not random Viking, but just random sequence, um, to the phone. And the phone responded.

**[05:04](https://www.youtube.com/watch?v=V-L0INGTEOg&t=304s)** So that's how Claude Code realized that, um, that this is an actual interface, a protocol. But the protocol is not, like, Googleable. You can't... There is no open documentation on what the exact protocol is, so it had to then, um, reverse engineer it, right?

**[05:22](https://www.youtube.com/watch?v=V-L0INGTEOg&t=322s)** So first thing Claude noticed is that when you send a random string to the phone, it returns, uh, this ER and then the string itself, meaning likely it's an error, error that this string is not a correct command for the phone.

**[05:38](https://www.youtube.com/watch?v=V-L0INGTEOg&t=338s)** So next, um, yeah, next Claude figured out those commands that, um,

**[05:51](https://www.youtube.com/watch?v=V-L0INGTEOg&t=351s)** that this, uh, this phone, it operates using two letter commands, command codes. Um, some of them are non-existent, then, um, it returns an error, like on this slide. Other, however, they return something else.

**[06:05](https://www.youtube.com/watch?v=V-L0INGTEOg&t=365s)** Um, the next idea was that actually if it's two-letter commands, then we can just iterate through all of them, right? Uh, brute forcing. So it, uh, wrote, uh, this, this program and, uh, literally like tried out every single combination of two letters.

**[06:23](https://www.youtube.com/watch?v=V-L0INGTEOg&t=383s)** Um, and it turned out that most of them returned error codes, but eight of them returned actual like something else, meaning they're actual valid commands.

**[06:34](https://www.youtube.com/watch?v=V-L0INGTEOg&t=394s)** Uh, those were some of them. By the way, I'm not sure...

**[06:45](https://www.youtube.com/watch?v=V-L0INGTEOg&t=405s)** Okay, I'm not sure what this is, but, uh,

**[06:49](https://www.youtube.com/watch?v=V-L0INGTEOg&t=409s)** yeah. Then it, uh, then it, uh... Some of the commands, they kinda made sense based on the,

**[06:56](https://www.youtube.com/watch?v=V-L0INGTEOg&t=416s)** on, on the name. Uh, maybe not those ones, but for example, uh,

**[07:02](https://www.youtube.com/watch?v=V-L0INGTEOg&t=422s)** SA for status kinda makes sense. I don't know if it makes sense. Yeah. Uh, then, uh, then it proceeded to try to set up the actual credentials on the phone.

**[07:15](https://www.youtube.com/watch?v=V-L0INGTEOg&t=435s)** So this is, this is, uh, this is the phone memory, and it... Basically what we're trying to do here is to put the right credentials to the phone memory so that it knows where to call.

**[07:25](https://www.youtube.com/watch?v=V-L0INGTEOg&t=445s)** We want to call Twilio SIP trunk, right? Um, and it turned out that, yes, these commands, they worked, and, uh, all of the settings got accepted. But the problem is the moment the phone got rebooted, they all were gone.

**[07:40](https://www.youtube.com/watch?v=V-L0INGTEOg&t=460s)** So they were not saved in the memory. They were just wrote to the temporary memory. And then, uh, we started, me and Claude Code, we started like a multi-hour operation of trying to figure out how to actually save what you put to the- put, put to this like s- temporary memory, how to make it actually, um, uh,

**[08:06](https://www.youtube.com/watch?v=V-L0INGTEOg&t=486s)** persistent, like how to save it to the long-term memory of the phone. It tried everything. It tried different commands. Then it... I don't know if the slides g- are gonna show this, but it tried three-letter commands.

**[08:19](https://www.youtube.com/watch?v=V-L0INGTEOg&t=499s)** It iterated over all three-letter commands, over all reasonable words, and it didn't find anything.

**[08:28](https://www.youtube.com/watch?v=V-L0INGTEOg&t=508s)** Uh, so this was the dead-end situation. This was around the place where, uh, our team in San Francisco, when we just started, uh, exploring it the first time, um,

**[08:43](https://www.youtube.com/watch?v=V-L0INGTEOg&t=523s)** they, they could, they couldn't figure out what to do next. But that was one year ago, and, um, it was only ChatGPT. Now with Claude. Claude didn't give up at this point.

**[08:54](https://www.youtube.com/watch?v=V-L0INGTEOg&t=534s)** Claude suggested that, uh, there is a... Yeah, Claude figure, figured out the problem, and then it suggested a solution. So the solution at this, uh, step was, was to set up a Windows virtual machine.

**[09:12](https://www.youtube.com/watch?v=V-L0INGTEOg&t=552s)** However, uh, the main problem with, with Windows virtual machine is that you can't bridge Wi-Fi, uh, to macOS, so there is no internet connection in the Windows virtual machine.

**[09:23](https://www.youtube.com/watch?v=V-L0INGTEOg&t=563s)** So what Claude did next was actually a very smart thing. It set up a TCP proxy on the Mac so that the, uh, traffic from the virtual machine... Oh, why are we setting up virtual machine?

**[09:36](https://www.youtube.com/watch?v=V-L0INGTEOg&t=576s)** Because in the virtual, in the Windows virtual machine, we can set... We can, um, run the software of this phone that actually knows how to communicate with it. So the solution, uh, so what we are trying to do now, we are trying to, uh, put like a man-in-the-middle attack kind of, to intercept the traffic

**[09:55](https://www.youtube.com/watch?v=V-L0INGTEOg&t=595s)** between the software and the phone, to analyze it and to figure out how, how it communicates, how it works.

**[10:03](https://www.youtube.com/watch?v=V-L0INGTEOg&t=603s)** So the software is running in Windows virtual machine now. Then it, it's directed, it communicates to the proxy on my Mac. The proxy is relaying it to the Viking phone, but also it logs everything, so that to figure out what they're talking about and what's the protocol is.

**[10:22](https://www.youtube.com/watch?v=V-L0INGTEOg&t=622s)** What are the... What is the missing piece?

**[10:25](https://www.youtube.com/watch?v=V-L0INGTEOg&t=625s)** Um, very simple code. And then, yeah, then it started capturing the

**[10:33](https://www.youtube.com/watch?v=V-L0INGTEOg&t=633s)** communication, and it, uh, figured out that there was this command that, uh, that, uh, Claude didn't understand before, which is TS, uh, which had like some weird binary payload.

**[10:50](https://www.youtube.com/watch?v=V-L0INGTEOg&t=650s)** And then that had like this format. And what you can see here is most of the,

**[11:00](https://www.youtube.com/watch?v=V-L0INGTEOg&t=660s)** most of the params of this, uh, command, they kinda make sense except for the checksum. But checksum turned out to be only, uh, one byte. So it's something that you can

**[11:12](https://www.youtube.com/watch?v=V-L0INGTEOg&t=672s)** brute force as well. Um, right. Yeah. Uh, so the way it, uh, it work, it doesn't know the checksum, but it knows which data is being sent, and it knows the result.

**[11:29](https://www.youtube.com/watch?v=V-L0INGTEOg&t=689s)** So it can, uh, easily reverse engineer the, the encryption protocol, which is just... Which turned out to be just adding a, a...

**[11:41](https://www.youtube.com/watch?v=V-L0INGTEOg&t=701s)** Yeah, basically doing a simple subtraction, like adding a sim- a simple one-byte value, uh, to the checksum. It's not just Claude Code. I want to highlight it. Claude Code didn't just figure out what the, um, format of the checksum is.

**[11:58](https://www.youtube.com/watch?v=V-L0INGTEOg&t=718s)** It actually like managed to find it, and then it confirmed it, uh, by running, uh, by running more values through it. So it, it was kinda like closed-loop iteration.

**[12:11](https://www.youtube.com/watch?v=V-L0INGTEOg&t=731s)** Um, and at this point, the phone was pretty much cracked.

**[12:17](https://www.youtube.com/watch?v=V-L0INGTEOg&t=737s)** Um, so now we managed to figure out how the software communicated to the phone.

**[12:24](https://www.youtube.com/watch?v=V-L0INGTEOg&t=744s)** And, uh, we had the list of commands, and we... What was that?

**[12:33](https://www.youtube.com/watch?v=V-L0INGTEOg&t=753s)** Yeah, and then, uh, we figured out how to actually... The, the problem I stated in the beginning, how to actually, uh, save what you, what you put to the memory.

**[12:43](https://www.youtube.com/watch?v=V-L0INGTEOg&t=763s)** You need, um, this, uh, to run this sequence of commands.

**[12:49](https://www.youtube.com/watch?v=V-L0INGTEOg&t=769s)** Um, and the last one, uh, the fun bit was that actually there is this, uh, 256 bytes, um, memory in the phone, which, um, it also happened to crack.

**[13:04](https://www.youtube.com/watch?v=V-L0INGTEOg&t=784s)** Um, and then the, the last bit, the last bit of this, uh, process was that actually I didn't want to run Windows, uh, virtual machine every time. So the last bit was actually, uh, now when I know the protocol, I know how to talk to the phone, I can just factory reset it, and now I can use

**[13:25](https://www.youtube.com/watch?v=V-L0INGTEOg&t=805s)** this skill, this information to program it directly without having to run the virtual machine at all. So what I did, I put all of this as a skill and open sourced it so that now, um, now everyone, if any of you by any chance have a Viking phone, you don't have to set up Windows machine.

**[13:47](https://www.youtube.com/watch?v=V-L0INGTEOg&t=827s)** You can just ask Claude Code, like give this, um, skill to Claude Code, and, um, it will set it up.

**[13:55](https://www.youtube.com/watch?v=V-L0INGTEOg&t=835s)** Um, yeah, victory. Um, it works. I mean, I didn't go into much details about how this step works because it's super easy thanks to ElevenLabs. We, we really made it and Twilio.

**[14:08](https://www.youtube.com/watch?v=V-L0INGTEOg&t=848s)** I mean, this step is super easy. This one was the most painful part. I think it took me, like, couple of days to, to reverse engineer it. I'm really trying to avoid the word hack, uh, that I hacked the phone.

**[14:22](https://www.youtube.com/watch?v=V-L0INGTEOg&t=862s)** I reverse engineered it. Um, yeah, so I mean, what we learned about the protocol, it has two layers. Um, the encryption, it... We were lucky that the encryption was just a single byte checksum because it, if it was something harder, then it would probably be much harder to break.

**[14:43](https://www.youtube.com/watch?v=V-L0INGTEOg&t=883s)** And, um, yeah, and the persistence bit, we had to run the server, intermediate server between virtual Windows machine and, and the phone. And

**[14:56](https://www.youtube.com/watch?v=V-L0INGTEOg&t=896s)** that's how, just, yeah, to comment on the step five here, um,

**[15:03](https://www.youtube.com/watch?v=V-L0INGTEOg&t=903s)** without Claude Code, it wouldn't be possible to, to, to do that demo. It, it, it's not just it made it 10 times faster. It just made it possible because I'm not a, a security, security engineer whatsoever.

**[15:18](https://www.youtube.com/watch?v=V-L0INGTEOg&t=918s)** I'm actually, like, just a normal software engineer. And I had, like... When I looked at all these, like, programs, I was like, "What, what is that? What is that?

**[15:25](https://www.youtube.com/watch?v=V-L0INGTEOg&t=925s)** What is 0x?" Okay. Um, yeah, that's it. Um, so now, uh, the outcome of this is not just a nice demo that you can see on the third floor.

**[15:37](https://www.youtube.com/watch?v=V-L0INGTEOg&t=937s)** It's also a skill that makes it much easier to,

**[15:43](https://www.youtube.com/watch?v=V-L0INGTEOg&t=943s)** to program the, this, this kind of phone. And, um, the nice part is that I think this is extendable to other hardware as well. So it's not just, like, Viking specific, but, like, if you want to crack some other hardware, I would really recommend thinking about...

**[16:01](https://www.youtube.com/watch?v=V-L0INGTEOg&t=961s)** Well, you don't... The, the difference is that one year ago you actually needed the proprietary software interface that the provide- the, the company that made the hardware provides. Now you don't need it.

**[16:13](https://www.youtube.com/watch?v=V-L0INGTEOg&t=973s)** You can connect to, to the phone, but you can... The same way you can connect to any, like, piece of hardware in your house. Um, so this is, this is cool.

**[16:23](https://www.youtube.com/watch?v=V-L0INGTEOg&t=983s)** Um, yeah, this is how it started. Uh, yeah, and the, the actual demo, again, to people who just came here. On the third floor we have, uh, this red telephone booth.

**[16:33](https://www.youtube.com/watch?v=V-L0INGTEOg&t=993s)** Uh, lets you speak to Michael Caine. Uh, how many of you have tried it? Have, has anyone? Oh my God. Okay, you should totally try it. It's, it's, it feels magical and I just, uh, told you how I, how I made it into real life.

**[16:49](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1009s)** Yeah. Um, any, I guess, any questions? This is the booth. And this is swyx.

**[16:57](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1017s)** Do, do you know how many tokens you burned? [laughs]

**[17:01](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1021s)** I used ElevenLabs', uh, our corporate tokens. So I, I... Yeah, I think it was an order of between $10 and $100. So quite reasonable.

**[17:12](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1032s)** And, and, and did, did you have the... Did you have Claude... So, so you had some software that you installed on UTM on Windows. Did you have Claude control that as well or, or, or did somebody have to manually control it?

**[17:25](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1045s)** It, it, it was, it was a quite interesting process because my participation in that was basically following Claude's commands.

**[17:33](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1053s)** Right.

**[17:33](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1053s)** So it would tell me like, "Hey, can you, can you, like, take the handle and how many beeps can you hear?" And I would, like, listen and like, "Okay, I think three."

**[17:43](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1063s)** It was like- [laughs] ... "You idiot, it's either two or four." And I'm like, "Oh yeah, it's two." [laughs] So it was like I was actually, like, the agent for Claude.

**[17:52](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1072s)** Like, Claude was orchestrating the whole thing. And answering your... No, answering your... Basically, I was the hands for Claude. It couldn't really... I think if I used, like, computer use or something, I could, uh, make it fully, like, close the r- close the loop and make it control the virtual machine.

**[18:10](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1090s)** But I was too lazy, so I just did what it told me to do.

**[18:14](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1094s)** Were there any places where Claude got stuck and you had to help or is it all done for you?

**[18:21](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1101s)** Uh, stuck in, in what sense?

**[18:23](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1103s)** As in it couldn't figure out the next step.

**[18:25](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1105s)** So that's the thing. It, it was orchestrating it. Like, I had no idea what was going on. So intellectually, I couldn't unblock it.

**[18:32](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1112s)** How did you just remove it?

**[18:33](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1113s)** I unblocked it by, like, actually, like, rebooting, like physically rebooting the phone or, like, controlling the virtual machine. But the intellectual part, which is, like, cracking the, cracking the algorithm, I c- I wouldn't be able to unblock it.

**[18:48](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1128s)** I mean, it was just smarter than me, I think. Yeah. Um...

**[18:54](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1134s)** How, how did you physically connect to the phone?

**[18:57](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1137s)** Yeah. I, I wish I had a picture. Um,

**[19:02](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1142s)** so this phone, you can see the black cable.

**[19:05](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1145s)** Yeah.

**[19:05](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1145s)** It's, uh, called, uh, power over Ethernet, PoE.

**[19:09](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1149s)** Yeah.

**[19:09](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1149s)** Which is, uh, basically there is an Ethernet cable, the one that everyone probably has at home for home internet, and there is also a power adapter, and it brings them together.

**[19:20](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1160s)** And I put a router in between which let me connect my... So this was connected to the router, and my laptop was connected to the Wi-Fi router as well.

**[19:32](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1172s)** Okay.

**[19:32](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1172s)** And then, yeah, and then there was this step of, uh, [clears throat]

**[19:37](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1177s)** searching the network. So this was the first step. Claude just checked all of the devices connected to the router and found the, the phone.

**[19:46](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1186s)** Okay. I'm gonna have to call time.

**[19:49](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1189s)** Yeah. Yeah.

**[19:49](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1189s)** Next session coming in.

**[19:50](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1190s)** Thanks. Thanks everyone.

**[19:51](https://www.youtube.com/watch?v=V-L0INGTEOg&t=1191s)** Great. Um... [clapping] [upbeat music]
