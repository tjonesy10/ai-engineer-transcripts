---
title: "Building with Anthropic Claude: Prompt Workshop with Zack Witten"
video_id: "hkhDdcM5V94"
url: "https://www.youtube.com/watch?v=hkhDdcM5V94"
upload_date: "2024-08-17"
date_precision: "exact"
duration: "1:34:56"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 16279
---

# Building with Anthropic Claude: Prompt Workshop with Zack Witten

[Watch on YouTube](https://www.youtube.com/watch?v=hkhDdcM5V94) · uploaded 2024-08-17 · 1:34:56 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/hkhDdcM5V94-building-anthropics-claude-prompt-doctor-is))

## Transcript

**[00:00](https://www.youtube.com/watch?v=hkhDdcM5V94&t=0s)** [upbeat music] All right, good afternoon, everybody.

**[00:17](https://www.youtube.com/watch?v=hkhDdcM5V94&t=17s)** Good afternoon.

**[00:17](https://www.youtube.com/watch?v=hkhDdcM5V94&t=17s)** Thank you all so much for, for joining us. We have the, uh, envio- enviable position of being after lunch. I'm seeing some cookies on the table still, but thankfully you're not here to listen to me.

**[00:27](https://www.youtube.com/watch?v=hkhDdcM5V94&t=27s)** You're gonna be riveted by the prompt doctor. He's gonna come up in a second. So I'm expecting no sleeping on the table, but, but you never know. Um, excited to be here.

**[00:35](https://www.youtube.com/watch?v=hkhDdcM5V94&t=35s)** I'm Jamie Neuwirth. I lead our startup team at Anthropic, and I just wanted to say a couple of quick things before we got going here with, again, the reason you're here, the prompt doctor.

**[00:44](https://www.youtube.com/watch?v=hkhDdcM5V94&t=44s)** Uh, we've had a lot of really exciting releases just in the last couple of days, some in the last couple of hours, and wanted to just put these up there to highlight some of the cool things that we're doing, but also share how a lot of folks, not only in this room, some of your peers, maybe folks

**[01:00](https://www.youtube.com/watch?v=hkhDdcM5V94&t=60s)** back at the office, can work with Anthropic on not only some of the prompting, of course, works, uh, work we're gonna do here, but just helping you grow your business and the really cool things you guys are building with Claude, with LLMs on top of AI.

**[01:15](https://www.youtube.com/watch?v=hkhDdcM5V94&t=75s)** My team is here specifically to help your company grow and scale the business, whether that's getting access to higher rate limits, getting access to folks like Zack, who's gonna be up here in a moment, learning more about what we're doing from an early access perspective.

**[01:29](https://www.youtube.com/watch?v=hkhDdcM5V94&t=89s)** We wanna work with you and empower the next wave of really exciting AI companies built on top of Claude. And we're helping from a product perspective with a couple of the releases you see here.

**[01:39](https://www.youtube.com/watch?v=hkhDdcM5V94&t=99s)** Has anyone tried 3.5 Sonnet yet?

**[01:42](https://www.youtube.com/watch?v=hkhDdcM5V94&t=102s)** Whoo.

**[01:43](https://www.youtube.com/watch?v=hkhDdcM5V94&t=103s)** Love it. Very cool. Really exci- yeah, thankfully Zack has tried it as well, so we're in a good place. [laughing] Uh, really excited about what we were able to release there as well.

**[01:51](https://www.youtube.com/watch?v=hkhDdcM5V94&t=111s)** Um, also just today, or excuse me, I guess Artifacts came out with that, with our Claude Teams and Claude.ai plan. Artifacts is this really cool tool that some have been playing around with making video games with a couple lines of text that turns into code, but actually a lot of really cool business use cases from a

**[02:07](https://www.youtube.com/watch?v=hkhDdcM5V94&t=127s)** diagram perspective. I've seen a lot of cool pharma companies using this and thinking out, "How can I put what's in my head on a gene sequencing kind of discussion onto something like an artifact, share that with my peers?"

**[02:19](https://www.youtube.com/watch?v=hkhDdcM5V94&t=139s)** All the way to prompting cookbooks, helping, again, folks like yourself. I would imagine a lot of you hopefully will be featured on the website, you know, coming up with what you'd be able to prompt for these use cases in your companies.

**[02:30](https://www.youtube.com/watch?v=hkhDdcM5V94&t=150s)** So just some ways that, that we've n- uh, uh, you know, uh, things that we've come out with over the last couple of days, couple of hours when you think of Claude teams and projects, and then ways to connect.

**[02:39](https://www.youtube.com/watch?v=hkhDdcM5V94&t=159s)** Feel free to reach out at sales, uh, [REDACTED:email_address]. We have our head of DevRel, Alex, here as well. So we really love this community, love staying engaged. We're really excited about what we've released over the last couple of days to, to be able to help you, again, in what you guys are building.

**[02:54](https://www.youtube.com/watch?v=hkhDdcM5V94&t=174s)** And so I'm gonna leave all that to the prompt doctor as well to get that, uh, uh, to really make sure that we can help. And Zack, why don't you come on up here and, and see what we can do.

**[03:03](https://www.youtube.com/watch?v=hkhDdcM5V94&t=183s)** Thank you all so much for joining us today. We're really excited. [clapping]

**[03:13](https://www.youtube.com/watch?v=hkhDdcM5V94&t=193s)** Thanks, Jamie, for the intro, and thank you all for coming. This is really awesome. I had no idea this many people were gonna be here, so thanks. Uh, okay, so not gonna be much talk.

**[03:23](https://www.youtube.com/watch?v=hkhDdcM5V94&t=203s)** It's mostly just gonna be straight-up prompting from beginning to end. Did make a, a couple slides, so mostly about what to, what to bring. So I set up a, a Slack channel, um, in this, uh, the, the, the AI Engineer Slack.

**[03:36](https://www.youtube.com/watch?v=hkhDdcM5V94&t=216s)** It's called prompt-eng-live-workshop-anthropic. Um, so that's where you can upload prompts, and what we're gonna do on stage is, uh, I'm just gonna sort of look at them, uh, I'm gonna read them, we're gonna test them in the console, uh, the Anthropic console, uh, we're gonna see if we can get better results, and we'll just sort of like,

**[03:56](https://www.youtube.com/watch?v=hkhDdcM5V94&t=236s)** uh, try, try to learn as we go. Uh, so this is something that I do, like, internally in our, our team Slack, uh, quite a bit, but I've never done it in front of this many people and I, uh, this is-- it'll be exciting.

**[04:07](https://www.youtube.com/watch?v=hkhDdcM5V94&t=247s)** It'll be, it'll be fun. Um, might be some hiccups along the way, but hopefully you all have a good time too and, and maybe learn something. I know I'll definitely learn something.

**[04:14](https://www.youtube.com/watch?v=hkhDdcM5V94&t=254s)** Um, so what sh-- what kinds of things should you put in this, uh, Slack channel? So, uh, you can put a prompt template. So a prompt template is kind of like a prompt.

**[04:24](https://www.youtube.com/watch?v=hkhDdcM5V94&t=264s)** Uh, actually, I just realized I don't even need this, this mic. Um. [laughing]

**[04:28](https://www.youtube.com/watch?v=hkhDdcM5V94&t=268s)** Okay, so you put a prompt template, uh, which is like a, it's like a prompt but with spaces where the variables are gonna go and the variables, th- th- they're, they're gonna be denoted with these double brackets.

**[04:39](https://www.youtube.com/watch?v=hkhDdcM5V94&t=279s)** So in this case, it's like this, this document part. Um, if you don't have it in this format, that's fine. We can figure it out. This is just, like, the ideal.

**[04:48](https://www.youtube.com/watch?v=hkhDdcM5V94&t=288s)** Uh, so this is, like, the prompt template. This is, like, the kinda thing you'd put there. And then you can also have a couple examples of cases where it doesn't do what you want, and that will give us, um, the, uh, like, direction as far as, like, where we wanna go with it.

**[05:02](https://www.youtube.com/watch?v=hkhDdcM5V94&t=302s)** Um, I might also, like, uh, ask you questions out loud if I have questions about, like, what kind of output i- is, is good or not, or I might ask questions i- in Slack, uh, either way 'cause it's, it's easier.

**[05:14](https://www.youtube.com/watch?v=hkhDdcM5V94&t=314s)** Uh, we'll have to kind of, uh, figure that, that out as we go. Um, okay, so that being said, uh, we're gonna use the console for, for iterating mostly, although I might use a couple other tools like, um, Claude for Sheets, which is like a spreadsheet where you can, uh, call Claude.

**[05:30](https://www.youtube.com/watch?v=hkhDdcM5V94&t=330s)** Um, okay, uh, so yeah, let's see what we've got in the Slack already.

**[05:36](https://www.youtube.com/watch?v=hkhDdcM5V94&t=336s)** Okay, we have something here. Thank you, Gordie. So you're an expert patient. So let's put this into the console, and then let's take a look.

**[05:52](https://www.youtube.com/watch?v=hkhDdcM5V94&t=352s)** Okay, and I'm just gonna go through as many of these as, as we can get through in the, in the session. And, uh, yeah, this is pretty much what it's gonna be.

**[06:00](https://www.youtube.com/watch?v=hkhDdcM5V94&t=360s)** So first of all, we can probably capitalize all-

**[06:07](https://www.youtube.com/watch?v=hkhDdcM5V94&t=367s)** The, uh, sentence is?

**[06:10](https://www.youtube.com/watch?v=hkhDdcM5V94&t=370s)** Does that matter?

**[06:12](https://www.youtube.com/watch?v=hkhDdcM5V94&t=372s)** Does that matter?

**[06:13](https://www.youtube.com/watch?v=hkhDdcM5V94&t=373s)** Yeah. Sorry. Hi, I'm Gordie.

**[06:14](https://www.youtube.com/watch?v=hkhDdcM5V94&t=374s)** Thank you. Yeah, yeah, yeah, yeah, yeah. [laughs] Perfect.

**[06:17](https://www.youtube.com/watch?v=hkhDdcM5V94&t=377s)** Yeah. So does it matter having capitalization?

**[06:21](https://www.youtube.com/watch?v=hkhDdcM5V94&t=381s)** I, I think so.

**[06:24](https://www.youtube.com/watch?v=hkhDdcM5V94&t=384s)** It's okay. [laughs]

**[06:26](https://www.youtube.com/watch?v=hkhDdcM5V94&t=386s)** A, a lot of things like prompt engineering is, like ... It's, it's very new, right? So, like, we don't know for sure. Somebody out there might have done a study where they, like, conclusively show that using capital letters and, like, using, like, better grammar, fixing grammar mistakes help.

**[06:42](https://www.youtube.com/watch?v=hkhDdcM5V94&t=402s)** I have, like, anecdotally found this in a few cases. I also have read some, like, quantitative stuff showing that, like, typos do hurt performance. But I'm also just, like, pretty obsessive about this stuff, so I just fix it and I think it ...

**[06:54](https://www.youtube.com/watch?v=hkhDdcM5V94&t=414s)** Like, it definitely doesn't hurt. Um, okay.

**[06:59](https://www.youtube.com/watch?v=hkhDdcM5V94&t=419s)** Can you zoom in?

**[07:00](https://www.youtube.com/watch?v=hkhDdcM5V94&t=420s)** Can I zoom in? Great question. Is th- is that any better? No.

**[07:05](https://www.youtube.com/watch?v=hkhDdcM5V94&t=425s)** Little more. Little more.

**[07:06](https://www.youtube.com/watch?v=hkhDdcM5V94&t=426s)** Little more. Okay, is that any better?

**[07:09](https://www.youtube.com/watch?v=hkhDdcM5V94&t=429s)** Yes.

**[07:12](https://www.youtube.com/watch?v=hkhDdcM5V94&t=432s)** Okay. Um, so first thing, let's put information in XML tags. So we can go like this.

**[07:20](https://www.youtube.com/watch?v=hkhDdcM5V94&t=440s)** Why XML? Why not, like, Markdown?

**[07:21](https://www.youtube.com/watch?v=hkhDdcM5V94&t=441s)** Why XML? Why not Markdown? Uh, another great question. So Claude was trained with a lot of XML in its training data.

**[07:29](https://www.youtube.com/watch?v=hkhDdcM5V94&t=449s)** Okay.

**[07:29](https://www.youtube.com/watch?v=hkhDdcM5V94&t=449s)** And so it's sort of seen more of that than it's seen of, of other formats. Um, so it just works a little bit better. So this looks like all the information here.

**[07:39](https://www.youtube.com/watch?v=hkhDdcM5V94&t=459s)** So we have the medication review will be ... Okay. Um-

**[07:42](https://www.youtube.com/watch?v=hkhDdcM5V94&t=462s)** Can you run it before and after? So before the first iteration and then the final iteration and see how it compares?

**[07:49](https://www.youtube.com/watch?v=hkhDdcM5V94&t=469s)** Yeah, great call. Uh, okay, actually let me undo everything that I've done so far. [laughs] [laughs]

**[07:56](https://www.youtube.com/watch?v=hkhDdcM5V94&t=476s)** Okay. Uh, so we can run it here and then now in the console it's asking us for the user input. So do we have a user input?

**[08:04](https://www.youtube.com/watch?v=hkhDdcM5V94&t=484s)** Yeah, I gave you a sample in Slack.

**[08:06](https://www.youtube.com/watch?v=hkhDdcM5V94&t=486s)** Okay, perfect. So who are you? Let's do this one. Why do I need to ... Uh, yeah, we can, we can do them both. Um,

**[08:16](https://www.youtube.com/watch?v=hkhDdcM5V94&t=496s)** who are you? Okay. So Gordie, what do you think of this?

**[08:27](https://www.youtube.com/watch?v=hkhDdcM5V94&t=507s)** It's way too long. This is a conversational agent, so no more than one sentence.

**[08:32](https://www.youtube.com/watch?v=hkhDdcM5V94&t=512s)** Okay. It's too long. Um, we can probably fix that. So, uh, well, we can also use this evaluate tab. So let's, let's just, like, add all the test cases here.

**[08:45](https://www.youtube.com/watch?v=hkhDdcM5V94&t=525s)** So this is the evaluate tab of the console. I'm also gonna be doing, like, some showing off of the console, uh, features, 'cause I think it's a cool tool, tool for prompt iteration.

**[08:54](https://www.youtube.com/watch?v=hkhDdcM5V94&t=534s)** Um, there's also some secret new features that I might show. Uh, we'll see about that. Um, okay, so then we also have, why do I need to do this appointment?

**[09:10](https://www.youtube.com/watch?v=hkhDdcM5V94&t=550s)** Looks like it added a bunch of, uh, new lines. Let's definitely get rid of those.

**[09:15](https://www.youtube.com/watch?v=hkhDdcM5V94&t=555s)** Um, and then we can get this next one. Can I schedule it tomorrow instead?

**[09:23](https://www.youtube.com/watch?v=hkhDdcM5V94&t=563s)** Cool. Um, so I hit run remaining, and this is all running through Dove, uh ... Sorry, through, um, this ... So, so, okay, so we have, why do I need to do this appointment?

**[09:38](https://www.youtube.com/watch?v=hkhDdcM5V94&t=578s)** So this looks pretty long as well, and here we have this, like, I apologize, but I don't have information about scheduling availability. Um, okay. So

**[09:53](https://www.youtube.com/watch?v=hkhDdcM5V94&t=593s)** is that true? Is it true that we don't have information about scheduling?

**[09:57](https://www.youtube.com/watch?v=hkhDdcM5V94&t=597s)** Uh, no. We are always available. Make it easy for them. So 24-hour availability.

**[10:04](https://www.youtube.com/watch?v=hkhDdcM5V94&t=604s)** 24-hour availability. Okay. All right, so this is like the version one.

**[10:09](https://www.youtube.com/watch?v=hkhDdcM5V94&t=609s)** Now let's make some changes. Um, so first of all, I'll ... Actually, I'll try to do things, like, roughly in, like, some order of importance.

**[10:20](https://www.youtube.com/watch?v=hkhDdcM5V94&t=620s)** Uh, so maybe I won't make you all sit through the capitalization, uh, even though I, like, would definitely do that. I'm also gonna add a, a new line here just 'cause I think that's, like, more normal what you'd see in, like, a written document.

**[10:32](https://www.youtube.com/watch?v=hkhDdcM5V94&t=632s)** You'd have a new line. Um, we'll close the information tag.

**[10:38](https://www.youtube.com/watch?v=hkhDdcM5V94&t=638s)** Um-

**[10:38](https://www.youtube.com/watch?v=hkhDdcM5V94&t=638s)** Could you get Claude to fix the capitalization?

**[10:40](https://www.youtube.com/watch?v=hkhDdcM5V94&t=640s)** What's that?

**[10:41](https://www.youtube.com/watch?v=hkhDdcM5V94&t=641s)** Couldn't you get Claude to fix the capitalization?

**[10:43](https://www.youtube.com/watch?v=hkhDdcM5V94&t=643s)** Yeah, I could actually. Uh, that's not a bad idea. The, the one thing I wouldn't feel completely confident of is that it would, like, exactly transcribe the, the rest o- of everything, like, word for word.

**[10:54](https://www.youtube.com/watch?v=hkhDdcM5V94&t=654s)** I think it probably would. Um, what I actually might do is just, like, have Claude write code, uh, to capitalize every, uh, first word of the sentence. Then I'd be worried about edge cases, like what if there's, like, ellipses.

**[11:09](https://www.youtube.com/watch?v=hkhDdcM5V94&t=669s)** Um, but I, I ... That kind of thing i- is definitely useful, and, like, I definitely use Claude a lot in, in writing prompts. Uh, for instance, like, we have, like, a, a Claude tool that, like, helps complete code basically, and I do a lot of prompting in that IDE because, like, especially with, like, very nex- nested

**[11:25](https://www.youtube.com/watch?v=hkhDdcM5V94&t=685s)** XML tags, uh, it helps a lot just, like, suggesting the closures of them, which is, like, pretty obvious but still takes a long time to type. Uh, so yeah, if you have any sort of, like, co-pilot type thing, uh, definitely that's, like, a good environment for, for writing prompts.

**[11:40](https://www.youtube.com/watch?v=hkhDdcM5V94&t=700s)** Um, okay, now let's do the same thing with this instructions. Um,

**[11:47](https://www.youtube.com/watch?v=hkhDdcM5V94&t=707s)** and we can do this. It looks like, um, this one, like, didn't get a number, so let's, like, do that.

**[11:58](https://www.youtube.com/watch?v=hkhDdcM5V94&t=718s)** Um ...

**[12:01](https://www.youtube.com/watch?v=hkhDdcM5V94&t=721s)** Where do you know to, uh, stop with XML and leave it as plain text?

**[12:07](https://www.youtube.com/watch?v=hkhDdcM5V94&t=727s)** Yeah, so the key thing in terms of XML, I think, is just, like-

**[12:12](https://www.youtube.com/watch?v=hkhDdcM5V94&t=732s)** Really, XML isn't even that important. The most important thing is just clearly separating the different parts of the prompt

**[12:17](https://www.youtube.com/watch?v=hkhDdcM5V94&t=737s)** Just using it for, like, semantics of what this section is and so forth

**[12:21](https://www.youtube.com/watch?v=hkhDdcM5V94&t=741s)** Yeah, exactly. It's like, here's this stuff, here's this other stuff. Like, if we wanted to, we could do something like, like

**[12:29](https://www.youtube.com/watch?v=hkhDdcM5V94&t=749s)** ... Like, I, I, I wouldn't do this, but, like, I think it would probably work fine.

**[12:36](https://www.youtube.com/watch?v=hkhDdcM5V94&t=756s)** Yeah. Yeah, it does.

**[12:37](https://www.youtube.com/watch?v=hkhDdcM5V94&t=757s)** Yeah. Um, okay. So this is all fine. Let's also do the same thing with user input.

**[12:51](https://www.youtube.com/watch?v=hkhDdcM5V94&t=771s)** Now we can run, we can go back to the Evaluate tab, and we can hit Rerun all, and it's using our nice new prompt. Um, still looks pretty long.

**[13:01](https://www.youtube.com/watch?v=hkhDdcM5V94&t=781s)** We can also see how it does on the, the last case where, um

**[13:07](https://www.youtube.com/watch?v=hkhDdcM5V94&t=787s)** ... Okay, so here it still said, "I don't have access to the specific scheduling information." So let's, let's try and fix these two things. So first of all, we can make it shorter, so

**[13:17](https://www.youtube.com/watch?v=hkhDdcM5V94&t=797s)** do we have anything here about, like, making it shorter?

**[13:20](https://www.youtube.com/watch?v=hkhDdcM5V94&t=800s)** Seven.

**[13:20](https://www.youtube.com/watch?v=hkhDdcM5V94&t=800s)** What's that?

**[13:22](https://www.youtube.com/watch?v=hkhDdcM5V94&t=802s)** Rule seven.

**[13:22](https://www.youtube.com/watch?v=hkhDdcM5V94&t=802s)** Rule seven, okay. Um, be concise and offer only relevant information. Uh, oops, let's actually do this.

**[13:32](https://www.youtube.com/watch?v=hkhDdcM5V94&t=812s)** Don't wanna misnumber here. And, um, be concise. So, like, and offer only relevant information. Each

**[13:44](https://www.youtube.com/watch?v=hkhDdcM5V94&t=824s)** response should be, uh, or let's, let's be a little bit, like, less prescriptive to give Claude, like, a little bit more room. Like, if we say, like, every response should be, like, exactly three sentences, that might be, like, a little too constraining.

**[13:58](https://www.youtube.com/watch?v=hkhDdcM5V94&t=838s)** I'm just guessing. Um, so we could just say, like

**[14:03](https://www.youtube.com/watch?v=hkhDdcM5V94&t=843s)** ...

**[14:10](https://www.youtube.com/watch?v=hkhDdcM5V94&t=850s)** So why is responses should be two to four sentences better than telling it to be concise?

**[14:16](https://www.youtube.com/watch?v=hkhDdcM5V94&t=856s)** Because you can

**[14:17](https://www.youtube.com/watch?v=hkhDdcM5V94&t=857s)** Concise is arbitrary.

**[14:18](https://www.youtube.com/watch?v=hkhDdcM5V94&t=858s)** Yeah, concise could mean a lot of different things to, to different people. Like, in some cases, like, concise might mean, like, literal only one word. In s- in some cases, like, if you ask for, like, a concise book review, we might be looking at, like, you know, a single page w- Word doc.

**[14:32](https://www.youtube.com/watch?v=hkhDdcM5V94&t=872s)** Uh, and that would be concise in the context of a book review. Um, so yeah, Claude is, like, trying to guess what you mean by concise.

**[14:42](https://www.youtube.com/watch?v=hkhDdcM5V94&t=882s)** What if it needs to be variable

**[14:43](https://www.youtube.com/watch?v=hkhDdcM5V94&t=883s)** You also have a longer prompt, so if you have a really long prompt

**[14:47](https://www.youtube.com/watch?v=hkhDdcM5V94&t=887s)** Sorry, one sec. Go ahead.

**[14:48](https://www.youtube.com/watch?v=hkhDdcM5V94&t=888s)** I was gonna say, he has a really long prompt, so if you have a long system prompt with a lot of detailed instructions, saying be concise, you're not gonna get something super, super short.

**[14:58](https://www.youtube.com/watch?v=hkhDdcM5V94&t=898s)** I think that's right. I think the tone of the prompt ... So the, uh, uh, what he was saying for, if people couldn't hear, is, like, the prompt is long, so the response might also be long.

**[15:06](https://www.youtube.com/watch?v=hkhDdcM5V94&t=906s)** I, I don't think that's, like, definitively true. Like, you can have long prompts that give short responses or short prompts that give long responses. But it's more like if you don't say anything, it might pick up on some of those, like, context clues.

**[15:17](https://www.youtube.com/watch?v=hkhDdcM5V94&t=917s)** You were saying something over here?

**[15:19](https://www.youtube.com/watch?v=hkhDdcM5V94&t=919s)** Um, what if it needs to be variable depending on the type of question that's been asked? Like-

**[15:24](https://www.youtube.com/watch?v=hkhDdcM5V94&t=924s)** Yeah

**[15:25](https://www.youtube.com/watch?v=hkhDdcM5V94&t=925s)** ... keep it short for, like, things that ... Because in human interaction, right, like, sometimes we give really short responses, other times we give long responses.

**[15:34](https://www.youtube.com/watch?v=hkhDdcM5V94&t=934s)** Yeah.

**[15:34](https://www.youtube.com/watch?v=hkhDdcM5V94&t=934s)** Have we trained LLMs to do that yet or we're not really doing it?

**[15:37](https://www.youtube.com/watch?v=hkhDdcM5V94&t=937s)** Yeah, so l- let me actually get to that af- after we do this. So this two to four sentences, it looks like it's still pretty long. I think maybe that's actually, like, longer than necessary.

**[15:45](https://www.youtube.com/watch?v=hkhDdcM5V94&t=945s)** So maybe we should make it, like, one to, one to two sentences. Um, let's try that.

**[15:53](https://www.youtube.com/watch?v=hkhDdcM5V94&t=953s)** Never more than three. Okay, now we can try that here.

**[16:01](https://www.youtube.com/watch?v=hkhDdcM5V94&t=961s)** Okay, that looks better, right?

**[16:03](https://www.youtube.com/watch?v=hkhDdcM5V94&t=963s)** Yeah.

**[16:03](https://www.youtube.com/watch?v=hkhDdcM5V94&t=963s)** This is definitely shorter. Okay, um, and it also seems that it is giving variable numbers of sentences, so these were both two sentences, and then this one is three.

**[16:16](https://www.youtube.com/watch?v=hkhDdcM5V94&t=976s)** So o- one of the questions over here is, like, can the LLM figure out that it should do longer responses in certain situations and shorter in others? So it seems like it, it did that here.

**[16:24](https://www.youtube.com/watch?v=hkhDdcM5V94&t=984s)** Um, okay, so then the next point was that in this case, it shouldn't say that I don't have access to the scheduling system or specific appointment times.

**[16:34](https://www.youtube.com/watch?v=hkhDdcM5V94&t=994s)** What should it say instead?

**[16:36](https://www.youtube.com/watch?v=hkhDdcM5V94&t=996s)** It should say, "Sure, what time tomorrow?" But intentionally in the prompt, I left out that it's 24-hour service.

**[16:45](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1005s)** So this is a case where we're asking a question that's not present in the information it has.

**[16:51](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1011s)** Okay. So yeah, I mean, we could a- add something like, um, you're open for 24-hour ser- service.

**[16:59](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1019s)** Yeah.

**[16:59](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1019s)** But you're saying y- you want it to ... You're, you want to test its ability to, like, figure out how to do it without that.

**[17:05](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1025s)** It should say, "I don't know," so.

**[17:06](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1026s)** Oh, okay.

**[17:07](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1027s)** It is saying, "I don't know," which is good.

**[17:09](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1029s)** Okay. Well, then we, we're doing great. All right.

**[17:15](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1035s)** Should we ... A- anything else that you wanted to get out of looking at this example, Gordie?

**[17:20](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1040s)** I think that ... Oh, about the structure. So does the order of the rules or the order of putting information, then rules, or rules first, then information, does any of that matter?

**[17:32](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1052s)** Yeah, so do we, does it matter what order we have these components?

**[17:36](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1056s)** Yeah.

**[17:36](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1056s)** I, I think it's better to put the information above the instructions.

**[17:40](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1060s)** Okay.

**[17:41](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1061s)** We've sort of found that instructions are more tightly followed the closer they are to the bottom of the prompt as a rule. This doesn't necessarily apply in all situations, so definitely test it out.

**[17:54](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1074s)** That actually is, like, a blanket statement that applies to everything that I said,

**[17:58](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1078s)** but es- particularly for that.

**[18:01](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1081s)** Yeah.

**[18:01](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1081s)** Okay. Uh-

**[18:02](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1082s)** Can I ask a question?

**[18:03](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1083s)** Yeah.

**[18:04](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1084s)** I, I don't know or I don't know if you were asking all the questions or-

**[18:07](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1087s)** No, no, no, go ahead.

**[18:08](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1088s)** It's only [REDACTED:physical_attribute] [REDACTED:gender] allowed, so you're good.

**[18:15](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1095s)** I noticed that it's-

**[18:17](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1097s)** Exclamation mark?

**[18:19](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1099s)** The exclamation mark, yes.

**[18:21](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1101s)** Oh, remember, I don't think I a- added that on... Or it looks like you added that, Gordie. I- e- exclamation marks, just as they emphasize things for humans, they also emphasize things to the model.

**[18:33](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1113s)** Do you, for the... Or do you think that has more of an effect over the numbers or less, like, in terms of relevance?

**[18:40](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1120s)** Ooh, yeah, I don't, I don't know at that level of detail, and I think it's dependent on, on context as well. But yeah, if, if you want to emphasize things, like capitalizing them or putting exclamation marks or, like, just saying, "This is extremely important," that all does do something.

**[18:56](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1136s)** Shouting in caps.

**[18:58](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1138s)** So-

**[18:58](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1138s)** Yeah.

**[18:59](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1139s)** Um, so the tokenizer, though, um, I, I, I'm taking a look at some of your, your tokenizer code, but it doesn't seem like exclamation points actually to- like, do anything really.

**[19:13](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1153s)** Like, they're, the tokenizer kind of combine them into the word.

**[19:17](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1157s)** It does something. That's all I c- I, I can say. Just anecdotally, if you put exclamation marks in, it's, it's different.

**[19:22](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1162s)** I guess, okay.

**[19:23](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1163s)** Yeah.

**[19:24](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1164s)** That's my, that's my analysis of it.

**[19:26](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1166s)** All right. Okay, I think let's go to, um, the next. How many we got? We got 60 already. That's pretty good. Okay, this is just a general question. I'll just answer this really quick.

**[19:38](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1178s)** Is it in general for translations or multilingual output, is it better to instruct in English or the native language?

**[19:44](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1184s)** I think it's better to instruct in the native language if you speak the native language.

**[19:49](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1189s)** If you only speak English and you're choosing between a, like, a better prompt that's written in English versus, like, a worse prompt that's written in a language that you don't understand, I'd probably default to writing it in the language that I knew super well.

**[20:03](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1203s)** But ideally, I think for the ideal prompt, you would find a native speaker of the language and explain your use case to them and, and have them write the prompt.

**[20:12](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1212s)** Well, can I ask a question about language?

**[20:14](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1214s)** Yeah.

**[20:15](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1215s)** So, uh, for a language that, uh, Claude is not so familiar with, should we, like, maybe write the prompt in English, but let the, the Claude to translate the output into the other word, or should we just write the prompt in that language?

**[20:32](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1232s)** So if it, if it's-- I think, is that not the same question that I just answered? Is it different?

**[20:35](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1235s)** Oh, so you said it's better to write in the, in that language.

**[20:38](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1238s)** I think it's better to have the prompt in, in that language in, in general, if you can, if you can write a really good prompt. All right, let's go to this, this next guy.

**[20:46](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1246s)** So you'll be acting as a test reviewer. Let me pump up the size here too. Um, okay.

**[20:55](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1255s)** Not sure if there's a way to... Oh, I can hide this. Okay, great. Responsible for improving unit tests based on a set of requirements. Below is the project directory,

**[21:03](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1263s)** project path. Don't include any other explanation, conversation, or output besides the JSON.

**[21:14](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1274s)** Okay. This is great because it's gonna let me show off pre-fills.

**[21:21](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1281s)** So let's make a new prompt here. Let's paste this in. We have to use, uh, double brackets instead of single brackets to get variables in the console.

**[21:35](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1295s)** And then I think there's another... But this JSON string, uh, who, who gave this prompt? This is from, uh, Dan. The JSON string, Dan, that's, is that variable, or is that,

**[21:48](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1308s)** is that, like, an example in this prompt template?

**[21:51](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1311s)** So in this case, that, that's, um, that is just a template, and then we, this is just the middle of a multi-agent workflow. So basically, another one of the agents is gonna write the unit tests, and then, and that's gonna be a JSON, and that JSON blob is what it's gonna respond with, essentially just using the earlier

**[22:07](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1327s)** part of the conversation. I, I put the, uh, sample output in red if you go back to that.

**[22:16](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1336s)** Yeah. Test reviewer agent does not always return JSON only.

**[22:25](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1345s)** Yeah. Like, almost all of this is just, like, workarounds for the fact that it doesn't always speak JSON right. Like, you can see how many times we said that in the prompt.

**[22:32](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1352s)** Yeah. And then, uh, do you have an example input here?

**[22:36](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1356s)** Uh, so that first, if you go up a little bit, sorry. So that first comment is from the unit test writer. So that is the input. Like, the unit test writer writes a bunch of unit tests, and then the reviewer reviews it and makes them better.

**[22:50](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1370s)** So everything, everything here is, is what I should put into-

**[22:54](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1374s)** Yes. And then you can see that second set. This is, this is a good result where it writes JSON, which basically says, "Cool, update this file with these unit tests, and here's the modifications I made," that sort of thing.

**[23:05](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1385s)** Okay. So i- in, in this template here,

**[23:09](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1389s)** w- where would the thing that, that I just copied go?

**[23:13](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1393s)** Well, so essentially, we don't provide it in line with the prompt. We just provide the con- the conversation, and then this thing jumps in, in as a, as a separate agent.

**[23:26](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1406s)** So, like, the, the context window is gonna have the unit tests in it, but we're saying respond in this format given the unit tests that are earlier in the conversation that you're picking up.

**[23:36](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1416s)** So th- this, the thing that you just pasted is, like, step three of a multi-shot conversation?

**[23:41](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1421s)** Uh, the thing I just-

**[23:41](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1421s)** Like, or sorry, not multi-shot, multi-turn.

**[23:43](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1423s)** Yeah, yeah. The thing I just pasted was two shots, right? Unit test writer and then a unit test reviewer, and the reviewer is the one that's having the problem.

**[23:50](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1430s)** It comes second.

**[23:53](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1433s)** Okay, so it'd be something, it'd be something like, like this. Um,

**[23:59](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1439s)** here are some unit tests written by a unit test writer bot.

**[24:09](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1449s)** Right.

**[24:17](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1457s)** Okay, and then we have this. Now, you didn't, uh... So, okay, so it, this, this is basically how it works.

**[24:26](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1466s)** Is, is ... Does this look right?

**[24:27](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1467s)** Oh, no, it does. I mean, this-

**[24:29](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1469s)** Okay

**[24:29](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1469s)** ... we, we just, we do this in sort of this larger conversation, not just as sort of a standalone prompt for this one-

**[24:35](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1475s)** Yeah

**[24:35](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1475s)** ... agent.

**[24:35](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1475s)** Okay. So then here I put the unit tests in.

**[24:37](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1477s)** Right, yep.

**[24:38](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1478s)** And then for project path, what sort of thing should I put there?

**[24:41](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1481s)** Um, anything. I mean, th- this is y- this is just, like, the local directory that's gonna be modified, and so it actually has access to the files in that directory, and it'll, it'll fill in its own, um, sort of which, what files to modify.

**[24:53](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1493s)** Okay. So then I'll just put, uh-

**[24:55](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1495s)** That's fine

**[24:57](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1497s)** ... um, something like that.

**[25:00](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1500s)** Yeah.

**[25:07](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1507s)** Okay, so let's see if it comes out with the JSON or not. Uh, bated breath here.

**[25:12](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1512s)** Yeah. We did do most of our tests on Claude 3 and not 3.5, so 3.5 is probably a little better. Um-

**[25:17](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1517s)** Okay

**[25:17](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1517s)** ... we haven't done.

**[25:18](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1518s)** Yeah, I mean, if, if, if it, if it makes it more realistic, we could also, uh, switch the model version to, to use Haiku.

**[25:23](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1523s)** Oh, no. I mean, we're, we're gonna upgrade, so I'd rather see it with this.

**[25:26](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1526s)** Okay. What was that?

**[25:29](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1529s)** So the, I see the temperature's set to zero. Is that intentional?

**[25:32](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1532s)** Is the temperature being set to zero intentional? Yeah. I usually, for knowledge work, I usually have the temperature set to zero.

**[25:38](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1538s)** Not 0.01? Like, I usually use that to test for hallucinations. I mean, I, I, I'm just, I, I'm just a fool here, but, like, is that, is that ...

**[25:48](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1548s)** Like, am I totally out?

**[25:50](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1550s)** I think using temperature zero you'll probably get, like, marginally fewer hallucinations. Okay, I'm ... Oh, here we go.

**[25:57](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1557s)** Okay. So it looks like in this case it did output JSON,

**[26:02](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1562s)** I think.

**[26:03](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1563s)** Yeah. That, that looks plausible.

**[26:05](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1565s)** Okay.

**[26:08](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1568s)** It's still-

**[26:08](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1568s)** Very long JSON. I guess that explains why it was taking so long to ... Looks like, actually, it even ran into the max output tokens, because it didn't finish its JSON.

**[26:16](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1576s)** Aha.

**[26:17](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1577s)** Um, just to make this, since this one is, is kind of going kind of slow, I will test it with Haiku.

**[26:24](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1584s)** Uh, let's ... And let's also increase the, uh, max tokens to sample so that it doesn't run into that issue.

**[26:34](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1594s)** So what I'm really hoping is to get a case that doesn't output JSON so that then I can fix it, and then it will output JSON. If not, I can still say, like, how I would fix it.

**[26:44](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1604s)** Yeah, that would be great. Just honestly any comments you have just on how we structured things.

**[26:48](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1608s)** Okay. Yeah. So I mean, this is, like, uh, definitely, like, a, a big request from people is like, how do I make sure the model outputs JSON? The most reliable way to do that, I feel, is using the, uh, assistant pre-fill.

**[27:02](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1622s)** So, uh, maybe some of you have used this feature before. Maybe some of you have, like, only used, uh, other models such as GPT that don't offer this feature.

**[27:12](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1632s)** Something that you can do in the Claude API is partially pre-fill an assistant message. So what you're doing there is you're putting some words in Claude's mouth, as we call it, and then when Claude continues from there, it assumes that it's already said whatever you told it that it had said.

**[27:31](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1651s)** Uh, and just, that, that can help you get it on the right path. So for instance, in this case, uh, if we wanna make sure ... So the classic, like, bad response from, from Claude w- when people give it prompts like this where they wanna get JSON, is Claude would say something like, uh, I'll just, like, add

**[27:47](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1667s)** another message just to have somewhere to type. It might be like, "Here is the JSON," right? Have people seen stuff like this?

**[27:55](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1675s)** Oh, yeah.

**[27:57](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1677s)** And this part right here is, like, very annoying.

**[28:01](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1681s)** Yes.

**[28:01](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1681s)** And difficult to get rid of. So okay. So I, I have, I have two strategies. Uh, let me actually just give, like, the sim- the simplest one. They both, though, they both require a tiny bit of post-processing at the end.

**[28:17](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1697s)** So let's start by, uh ... Let's actually, like, take out all this stuff about make sure to only respond in JSON. That, that could be one way to get it to, to not do the, uh, to, to be bad.

**[28:30](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1710s)** Uh, so we could just go like this. Let's try to make it not do, uh, the JSON.

**[28:36](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1716s)** Let's get rid of all this stuff. Okay, so here now maybe it will do the preamble thing that we don't want it to do. Perfect.

**[28:46](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1726s)** Okay. So an easy way to get it to not do that is to just take this and then put it in

**[28:57](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1737s)** the pre-fill, so it thinks that it already said that.

**[29:01](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1741s)** Uh, like this. So if we do that,

**[29:08](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1748s)** just the JSON. So what we're doing here is ... You could think of Claude almost like a, like a child who's just, like, misbehaving, and it wants to do something, and you're l- and you're like, "Don't do the thing," but it just keeps doing it because it just loves preambles so much, and it has this, like, innate

**[29:25](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1765s)** desire to, to do them. So one way is to, like, argue with it a lot, but, like, if you have a kid, sometimes you know you just have to, like, let them do the thing that they wanna do, and then they'll get over it.

**[29:35](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1775s)** So in this case, that's basically what we did. We just gave Claude this, this pre-fill where we let it do the thing. So as far as it's concerned, it already did the thing.

**[29:45](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1785s)** And then from there, what it, what it's outputting is, is, is JSON. Now, if you wanna make this even more reliable,

**[29:52](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1792s)** you can put this nice little bracket here, and then it's like, oh, dang, like, I'm really in JSON mode now. Like, I'm, I'm really ... My, my JSON has actually already begun.

**[30:02](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1802s)** So it's, it ... At, at this point, it's definitely not gonna do the preamble. The only thing her- here is if you sample with, with this, with this, uh, pre-fill, you will need to add the bracket back before you try to do your json.loads or what have you because Claude is ...

**[30:19](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1819s)** Si- since you told it that it had already said the opening bracket, it's not gonna give you another opening bracket. Uh, okay. So then another thing that you can do is

**[30:30](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1830s)** return the JSON in JSON tags. And then

**[30:37](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1837s)** if we do this without the prefill ... Let's try it without the prefill.

**[30:41](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1841s)** You don't normally capitalize JSON? [sighs] [laughs]

**[30:50](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1850s)** I'm not a software engineer, okay? I'm a prompt engineer. I don't even know that it's capitalized. For all I know, that's just, like, a English word. [laughs]

**[30:56](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1856s)** Um, but yeah, good, good. Thank you. Um, okay, so here we, we see it, it, it did the thing. So it gave its preamble, right? And then it gave the JSON tag.

**[31:08](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1868s)** Everything within the JSON tag is JSON. And then at the end, it closed this JSON tag. So again, this requires, like, the tiniest smidgen of post-processing, where you're saying, like ...

**[31:21](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1881s)** You just ... It's like a regex. You're just like take everything within the JSON tags, and then, and then use that. You can even combine th- these two techniques.

**[31:29](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1889s)** So you could say, "Here's the updated JSON," and now you give it the JSON tag. We can even put a bracket here. And now what we'll see is it will just give the JSON minus the bracket, and then it will close the bracket, and then it will close with, uh, the JSON tag,

**[31:46](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1906s)** the close JSON tag. There we go. And it also gave this, uh ... So you can see it did ... At, at first I was, like, a little bit panicked, because I didn't see the close JSON tag at the very bottom, but then I saw that it actually did include the tag up here, and then it gave

**[32:05](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1925s)** this little explanation afterwards. So this is another, uh, useful thing. This will, uh, save you some, uh, time and tokens and trouble. One thing we could do, like, like, it, it, it costs Claude, like ...

**[32:18](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1938s)** It costs you money to get Claude to output all this stuff, and you probably im- you probably don't need it. You ... In most cases you don't need the explanation.

**[32:27](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1947s)** You just need the JSON. So one thing we could do is we could say, "Do not include any explanation after the JSON," right?

**[32:37](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1957s)** Does it help to yell in that case? [laughs]

**[32:38](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1958s)** I mean, probably, but I don't know. I, I, I, honestly, I don't yell that much. I'm just, like ... This is actually meant to be my parody of, like, what a frustrated prompt engineer would write if they were, like- [laughs] ...

**[32:48](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1968s)** couldn't get rid of this. But in practice, you, you might not need to do that. But the simpler way to, to do this, there's a ... And we're getting outside the realm of prompt engineering for a second and into the world of, like, API parameters, but, uh, that's okay.

**[33:02](https://www.youtube.com/watch?v=hkhDdcM5V94&t=1982s)** There's a parameter that's called stop_sequences, and if you set ... So we told it to return the JSON in JSON tags, right? So, uh, there's no functionality to do this in the console, so I can't show it off at this exact moment, but in the API there's a parameter called stop_sequences, and if you add, uh,

**[33:20](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2000s)** this close JSON tag that I've highlighted with my mouse, if you add that to the stop sequences, then it will just hard stop after it outputs those, and you don't even have to worry about telling it not to continue from there, because it just won't even sample from there.

**[33:35](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2015s)** You won't be charged. It's all good. So one of the things that I'm sort of hoping to impart with this talk is that a lotta times it's cheaper and easier to do a little bit of work outside of a call to the LLM and not even worry about prompting, because prompting is, is, is ...

**[33:55](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2035s)** can feel sometimes, like, nondeterministic. You don't know what the model's gonna do. So when you can offload stuff to code, especially if the code is really easy to write, it's like just do that, right?

**[34:04](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2044s)** Like, don't, don't put a bunch of stuff in the prompt about you must output JSON. Just, just use the prefill and then parse it out with the, the regex.

**[34:11](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2051s)** You know, don't, don't add a bunch of stuff about how you have to, to stop after you say a certain word. Just add it to the stop sequences. So, like, simple is, is, is better, and falling back on code is better than relying on prompts.

**[34:24](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2064s)** Yeah.

**[34:25](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2065s)** Is that prefill available through the API calls? And-

**[34:29](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2069s)** Yes. The prefill is available through the API. What you do is you include an assistant message as the last message in the messages list.

**[34:39](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2079s)** And when I say an assistant message, I, I just mean a message where the role is set to assistant.

**[34:44](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2084s)** And, uh, what would have happened if you had your ... the text that you put in the prefill, you just put it into the last line of the instructions?

**[34:53](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2093s)** So in other words, if I said, uh ... I'm actually not sure. That's a, that ... good question. So let's actually try that.

**[34:58](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2098s)** So it does work with open. Like, you can just say, like, there is

**[35:04](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2104s)** a

**[35:04](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2104s)** I, I, I, I genuinely do not know how Claude will respond to this, so let's see.

**[35:12](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2112s)** So it looks like what it did was ...

**[35:15](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2115s)** It looks to me like what it did, without looking at this JSON, is it included an additional open bracket,

**[35:23](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2123s)** right? 'Cause it, it's supposed to already have started with an open bracket, but here it started with an additional open bracket. So it kind of almost worked, but not quite.

**[35:31](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2131s)** Anyways, I don't recommend doing this, but that was, uh, fun just to out of curiosity's sake. Yeah.

**[35:37](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2137s)** Uh, instead of that can we just, uh, remove that? Uh, uh, and, uh, after the sentence, like ... Yeah. Is it on? Yeah. Uh, after the sentence we can just write it like, uh, you wrote, right, uh, return the JSON, return the response in the JSON format, and then in the next line, uh, you can just write

**[35:56](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2156s)** JSON colon, then leave it. I think it'll-

**[36:00](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2160s)** Oh, so, like, if I said something like this.

**[36:04](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2164s)** Like this?

**[36:05](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2165s)** Yeah. That's it.

**[36:07](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2167s)** Yeah, I could see this working. Yeah, it looks like it worked pretty well. I, I, I think there's, like, a lot of ways to accomplish this.

**[36:16](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2176s)** Yeah.

**[36:16](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2176s)** I think the ways that I showed are the most reliable, so that's what I would, like, officially recommend. Uh, but yeah, like, definitely experiment.

**[36:26](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2186s)** If you were gonna, uh, like, try to use this for production or whatever, what ... Like, these exact kind of things you're playing around with right now, how would you think about testing that, like, at some sort of scale, like?

**[36:37](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2197s)** How would we test it at some sort of scale?

**[36:39](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2199s)** Yeah.

**[36:40](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2200s)** So-

**[36:40](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2200s)** More than, like, one ... like, the one-shot test we just did right here.

**[36:43](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2203s)** Yeah, yeah, yeah To test it at scale, you need a bunch of test cases

**[36:49](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2209s)** and-

**[36:50](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2210s)** We don't have those

**[36:50](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2210s)** ... if you don't have test cases ... Okay, this is m- maybe a good time to maybe show off this thing, although I'm actually not sure if it will work.

**[37:00](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2220s)** Uh-

**[37:01](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2221s)** So, well, one, I guess a more pointed question is like-

**[37:04](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2224s)** Yeah

**[37:04](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2224s)** ... in this case, I think test cases are useful when I'm writing a prompt to deduce whether, like, does asking it to think step by step lead to this thing being more accurate?

**[37:14](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2234s)** But in this case for for- formatting, I guess what I'm wondering is, like, could you have this prompt and then feed in the output and the prompt, and then ask the model itself to evaluate, like, how good these various things are at following the instructions?

**[37:29](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2249s)** Yeah, yeah. Okay, so can we do model grading? Can we model grade the outputs?

**[37:32](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2252s)** Yeah, especially for formatting related things where I actually need a, like-

**[37:34](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2254s)** For formatting, I would not model grade the outputs-

**[37:37](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2257s)** Okay

**[37:38](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2258s)** ... because formatting is something that I can check in code. So if I can do anything in code and, and I don't have to call the LLM, the LLM is, like, this crazy black box, right?

**[37:46](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2266s)** It's like, if I don't need to, like, make this pilgrimage to the oracle and, like, ask it, I, I'd rather just do it, like, in, in code. So formatting specifically, we're, we're kind of, like, in luck.

**[37:56](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2276s)** It's easy to check. For something like the other ... the, the previous prompt we looked at where the outputs are a lot more squishy, we might ... Possibly a model grading could work.

**[38:06](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2286s)** Possibly we might need a human to evaluate the answers.

**[38:08](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2288s)** To, just to lightly push back on that-

**[38:10](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2290s)** Yeah

**[38:11](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2291s)** ... so I'm wondering, like, I actually put an example in the Slack channel. We don't need to get to it, 'cause we're talking through it now. But, like, for, uh ...

**[38:16](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2296s)** Let's imagine I don't have ... Or actually, maybe, maybe tags are the answer to this. Um, like, imagine I'm asking for a summary or something and then I want to deduce whether there's additional chat-like content, like, before or after that.

**[38:29](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2309s)** In that case, would you ... I would've, my mental model would've been to use, like, an LLM as a grader. But it sounds like maybe would you encourage instead using the summary tags and checking, like, hard coding for additional text around that?

**[38:43](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2323s)** Yeah. I think that will be, uh, pretty quick and easy to do. Also, just having the summary be in summary tags is, like, generally a good practice.

**[38:52](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2332s)** Okay.

**[38:53](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2333s)** I generally have all my outputs inside tags to make it really easy to extract them. I don't think there's really any, any downside to doing that, so ... And it m- it, it might even be that by doing that you effectively fix your entire issue and you don't even, like, need to, need to do the, the test

**[39:07](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2347s)** anymore or ... A- and you just put close summary in the stop sequences-

**[39:11](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2351s)** Yeah

**[39:11](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2351s)** ... and, and you're kind of good to go.

**[39:12](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2352s)** All right. Cool.

**[39:14](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2354s)** But that's also does sound like a problem that an LLM, uh, could grade.

**[39:20](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2360s)** Okay. Uh, let's go to the next, uh, prompt here.

**[39:26](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2366s)** Just shout out your question.

**[39:28](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2368s)** Here's a very poorly formatted Excel spreadsheet.

**[39:31](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2371s)** Um, I got a question real quick. So, um, this seems like a really ridiculously, like, powerful attack vector, so can we test a prompt real quick?

**[39:42](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2382s)** Um, I don't wanna get into too much, like, jailbreaking stuff here. Sorry.

**[39:46](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2386s)** Okay. Ap- apologies.

**[39:48](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2388s)** Yeah, yeah.

**[39:48](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2388s)** So-

**[39:48](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2388s)** Well, I-

**[39:49](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2389s)** ... I, that, that's kind of my specialty. [laughs]

**[39:50](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2390s)** Okay. Yeah. [laughs] Um, I'm gonna go to the next, next prompt.

**[39:56](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2396s)** Um, so what do we have here? Here's a poorly formatted Excel spreadsheet/CSV.

**[40:06](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2406s)** Please extract all data into JSON. Okay. How can we ... So, uh, Jan or Yan?

**[40:12](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2412s)** Yan, right here.

**[40:13](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2413s)** Uh, is it Jan or Yan?

**[40:14](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2414s)** Yan.

**[40:15](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2415s)** Yan, what, uh, what is the actual text that I should ... Can, can you, can you paste the text here? 'Cause I, I don't know how to get the CSV into the, uh, into the console.

**[40:24](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2424s)** Oh, I've just been ... Oh, hey. Thanks. I've just been just copying the entire CSV and putting that into the prompt. Again, I've been trying to use Claude to extract some information from spreadsheets, and it's always been very, very hard.

**[40:41](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2441s)** It hallucinates a lot or it-

**[40:42](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2442s)** Yeah

**[40:42](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2442s)** ... skips a lot of stuff. And I was wondering if you, maybe more generally, how do you have Claude analyze really poorly formatted spreadsheets that sometimes the different clusters or multiple data sets in the same sheet and things like that?

**[40:57](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2457s)** Okay. I'll try to answer the general question of having m- uh, analyzing, like, poorly formatted spreadsheets. The first thing that came to mind, especially when you're s- talking about how the spreadsheets are very big, is breaking the problem down into ...

**[41:13](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2473s)** So, so give it, like, fewer spreadsheets at a time. Give it fewer columns of the spreadsheet at a time. Only give it the, the columns that it needs to, to work with.

**[41:22](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2482s)** Um, and then make the questions sort of smaller and more bite-sized, and then tackle it that way by, by breaking it down. So at that level of gen- generat- generality, that's would be, would be my answer here.

**[41:37](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2497s)** Um, y- I, I, I'd also be curious to look at this one more specifically. Right now I'm just struggling with how to, like, copy the text and put it into the tool.

**[41:46](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2506s)** Could you put as regards and then download all?

**[41:49](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2509s)** That's what I did, but it keeps downloading it. I guess I can-

**[41:51](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2511s)** Yeah, it's the next tab as it, as it opens.

**[41:54](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2514s)** Um, the ne- sorry, the next tab.

**[41:56](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2516s)** You had the-

**[41:58](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2518s)** This is that other one.

**[42:00](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2520s)** There's ... In your downloads, you can open it and then-

**[42:02](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2522s)** Sorry, I don't wanna click open my downloads. I'm scared I'm gonna, like, reveal some private information. This is my work computer, so- [laughs] ... I wanna just do it all in the browser.

**[42:12](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2532s)** Yeah. Ask it to write some Python codes. [laughs]

**[42:16](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2536s)** It's fine. You can go to the next one. No worries.

**[42:17](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2537s)** Yeah, let's do the next one. Okay. You are a social media ghostwriter.

**[42:26](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2546s)** Given the below long form article. Okay. Uh, generally we would recommend putting the ... I like this one. It's short. We can do some quick hits here. Uh, we would recommend putting the instructions after the document.

**[42:41](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2561s)** That's similar to the question that was asked about should we have the information first or the instructions first. Particularly with long documents, it's a little bit better to give the instructions, uh, at the end.

**[42:51](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2571s)** Let's also put some XML tags here. Uh, let's just, like, clean up the grammar a little bit. Given the above long form article, create five to 10 tweets. Don't use hashtags, [laughs] don't be hyperbolic, and don't be cringe.

**[43:08](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2588s)** Uh, return a JSON array of post content. Probably good to, to give an example, uh,

**[43:15](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2595s)** of the format. Uh, so we could do, like, uh ...

**[43:26](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2606s)** I guess we can just do a return of, like, a list.

**[43:30](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2610s)** Wait, uh, what did you originally have it? Is there a special reason that you wanted it to be a JSON array or is it just to make it parsable?

**[43:38](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2618s)** Uh, just to make it parsable for automation's sake.

**[43:40](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2620s)** Okay, yeah. So let's say return in ... I'm just a, a, a huge fan of these tags, so let's do it like this.

**[44:18](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2658s)** Okay. So that is, that, that's some stuff without adding examples. The other thing that I would wanna do is to give some illustrative examples of what it means to not be cringe. [laughs]

**[44:34](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2674s)** So how long are these documents?

**[44:37](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2677s)** Uh, I put in a ... I used a recent blog post from Anthropic as an example. Do you wanna copy it?

**[44:43](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2683s)** Perfect, yeah. Let's actually, let's run this as is.

**[44:47](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2687s)** You're missing a bracket at the end.

**[44:49](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2689s)** Yeah, I did.

**[44:50](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2690s)** The last, the very last, uh, hard bracket.

**[44:56](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2696s)** Oh, yep. Thank you. Now we can take this.

**[45:06](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2706s)** Uh-oh, what if they write cringe tweets about our product? [laughs] I'm gonna be embarrassed.

**[45:17](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2717s)** Okay, this doesn't include any hashtags, doesn't seem very hyperbolic. Is this cringe? What do we think? [laughs]

**[45:28](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2728s)** New feature alert. That could be a little bit cringe. [laughs]

**[45:32](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2732s)** There's no emojis, which is a good sign.

**[45:36](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2736s)** Okay. W- what do you ... Uh, your name was, uh, Charlie. What do you think of this, Charlie?

**[45:41](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2741s)** Uh, I think they are adequate, but not engaging.

**[45:48](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2748s)** Not engaging, okay. So yeah, yeah, yeah. So l- we can try to make it more engaging without making it cringe. So let's say, don't use any hashtags, don't be cringe.

**[45:57](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2757s)** Try to make the tweets engaging. Are these meant to be tweeted from the Anthropic Twitter account or from, like, the, a, a AI influencer Twitter account? [laughs]

**[46:11](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2771s)** Sure, let's say AI influencer Twitter account.

**[46:13](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2773s)** Okay. Let's see how this goes. I'm gonna switch back to Dove, too. Sorry, um,

**[46:33](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2793s)** exciting news.

**[46:36](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2796s)** Is it better to break it up into small sentences in the prompt or can you use complex sentences?

**[46:42](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2802s)** Is it better to break up sentences, to use, like, small sentences in the prompt or big sentences?

**[46:49](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2809s)** I think generally in English writing it's better to use small sentences and small words,

**[46:56](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2816s)** so I think it's probably also better to do that in a prompt. I think it's fine to use big words if you are really sure you know what you're doing and you know that it's the exact right word for the situation.

**[47:08](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2828s)** Sometimes I'll find myself using more academic language if I want the output to seem a bit more academic.

**[47:16](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2836s)** Generally, I think simple, small sentences is, is better.

**[47:22](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2842s)** Uh, okay. So these are maybe a little bit more engaging.

**[47:32](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2852s)** Like, they have these questions here. Wanna try it? Uh,

**[47:38](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2858s)** what do we think? It's got exclamation points and question marks. Is it better? Do we want it to be even more engaging or something?

**[47:46](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2866s)** It doesn't take into consideration temperature, right?

**[47:50](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2870s)** Let's see, 'cause ... Okay, so I honestly think temperature is, doesn't, is a bit overrated maybe. Uh, we can, we can see if, how, how, how that, how that differs, though.

**[48:14](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2894s)** I'm not sure exactly how to distinguish these from the, the previous ones. They look kind of similar to me. From the ones with, with temperature, uh, temperature one, or temperature zero.

**[48:24](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2904s)** Engaging is a very too general and subjective, right?

**[48:28](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2908s)** Mm-hmm.

**[48:28](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2908s)** It's better to e- us- emulate a certain per- personality.

**[48:32](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2912s)** That's right. Yeah. So what I was gonna say is I think this is roughly as far as you can take this without examples. I think the best thing to improve this prompt would be either examples of the sort of tweets that, that you want,

**[48:47](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2927s)** or even an entire other document, an example of tweets that go with that document, and maybe, like, multiple of those. So-

**[48:57](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2937s)** Uh, if, if you're cost limited, maybe you don't wanna put in all those input tokens every time. But I don't know, the models are, are pretty cheap now, and we don't need to generate that many tweets.

**[49:09](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2949s)** So if they, if they have, like, any economic value to you at all, it's probably pretty cost effective to put ... So basically, like, it ... But it's, it's more work on your part because what you're doing then is ...

**[49:22](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2962s)** So, okay, so the, the way that I would actually do this, uh, is I would start out with some, some document. I would have Claude write a bunch of tweets.

**[49:32](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2972s)** I would take the ones that I liked,

**[49:35](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2975s)** and maybe I would write some more or get, like, my friend to write some more, or maybe I'd have Claude ... Oops, uh, Claude generate 100 tweets, and then I would take the, the, the seven that I, that I liked best, and then I would put that in as an example.

**[49:47](https://www.youtube.com/watch?v=hkhDdcM5V94&t=2987s)** And then from there I would sample, okay, now here's another document, and then write a bunch more tweets based on this. And what I would do is iteratively build up this, uh, list of documents plus example tweets, and then I would put them all into the prompt, and it would look something like this.

**[50:07](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3007s)** Uh, so let's actually do that. So let's imagine that we had done this. So it could be, like, you know, system prompt. You, uh,

**[50:14](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3014s)** you are an AI influencer who writes engaging social media content about, uh, new models and releases. Uh, it could be like, here are some example documents along with the tweets

**[50:38](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3038s)** you wrote about them. Um, and here you would actually ... I, I'm gonna write this, but you would actually put the literal text of the document here.

**[51:03](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3063s)** And here again, you'd put a literal tweet here, and this could either be something that you wrote or something that Claude wrote or, you know, you, you ... Something that Claude wrote and then you edited.

**[51:11](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3071s)** Like, a lot of times Claude might give you an example that's not perfect, but it- it's close enough, and then you'll, you'll change it a little bit to, to make it perfect.

**[51:20](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3080s)** I have honestly given, uh, multi-shot examples pretty short shrift in this talk so far relative to their level of importance. Like, I, I think that in reality most of the, the gains, most of the effort, most of the gains of writing a good prompt is literally just picking the perfect document that goes here, picking the perfect set

**[51:43](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3103s)** of tweets that go here, altering and, and changing them to, to, to modulate the tone.

**[51:49](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3109s)** Uh, i- in some ways that's more important than, like, everything else that I've said combined. Like, another way to do the whole JSON thing would just be, like, with examples of Claude giving the stuff without a preamble.

**[51:59](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3119s)** The pre- the JSON one is maybe an exception, uh, i- because the, the, the pre-fill approach wor- w- works so well there, along with the tags, but for anything else, the examples are, are, are really huge.

**[52:10](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3130s)** Anyways, then we would, uh-

**[52:14](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3134s)** For few shot prompting, do you prefer to front load those all in one response like this? Or do you find further success with an exchange of messages between the agent and the user where you're putting your few shot prompts-

**[52:29](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3149s)** Yeah

**[52:30](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3150s)** ... in there?

**[52:31](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3151s)** Really good question, and something that I would dearly love to know the answer to, but I don't. The, the question is ... Did ... I, I, I don't need to repeat the questions.

**[52:39](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3159s)** The ... I think people can hear them. Uh, but I'll, I'll repeat anyway. So do we wanna just put all the examples in one big giant examples block like this, or do we wanna structure the examples as a dialogue where the human says something and then the assistant says something back, and we're literally, like, putting a large

**[52:55](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3175s)** number of messages into the messages list? I typically do it this way with a big examples block, but it's mostly because it's less work for me, and I don't have any evidence that this works either better or worse.

**[53:08](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3188s)** I did do some testing of this at one point on a few data sets, and I found that it didn't make much of a difference for my particular case.

**[53:16](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3196s)** But there's a lot of, like, little particulars that went into my testing that make me not very confident in the, in the result that I got. So sorry for a bit of an unsatisfying answer here.

**[53:25](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3205s)** I'll just say I don't think it ... I- if it is wrong to do one giant examples block, I don't think it's, like, very wrong.

**[53:32](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3212s)** Do you, do you use anti examples too? So like in here, would you give it a thing and say like, "This would be bad because this is cringe"?

**[53:40](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3220s)** Yes.

**[53:41](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3221s)** Yeah.

**[53:41](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3221s)** Yeah. I think that is good. S- I think it's good to include negative examples, particularly around, like, the cringe thing where, where Claude might mess up. Uh, I, I think just negative examples on their own don't usually get you there.

**[53:56](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3236s)** You wanna have some positive e- examples too, but I think it's great to have especially, like, contrasting pairs. So like, here's a document. Like, here's a cringe tweet about this document.

**[54:06](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3246s)** Here's a excellent tweet about, about the same document. Uh, and, like, set those up side by side. I think that's pretty, pretty powerful, and I do that, and I think it, it helps Claude.

**[54:16](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3256s)** And then if, if you also include, like, the reasoning for it, right, so, like, if it was a cringe tweet, it has, like, a little reasoning of, like, why, why.

**[54:24](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3264s)** Um, do you also ... Do you trust that reasoning for the model? So, like, if you ask it, like, "Hey, give me ... " Like, "What were you thinking when you were writing this tweet?"

**[54:33](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3273s)** And then write me this tw-

**[54:34](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3274s)** Yeah

**[54:34](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3274s)** ... this tweet. When you're reading through your examples to choose the best ones, how much do you trust that reasoning-

**[54:42](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3282s)** Yeah

**[54:42](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3282s)** ... and how much do you rely on that versus just, like, I just care about, like, the input output?

**[54:46](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3286s)** I don't trust the reasoning very much, especially if it's after something the model already said.

**[54:50](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3290s)** No.

**[54:50](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3290s)** Then I, like, really don't trust it.

**[54:52](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3292s)** Yeah.

**[54:52](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3292s)** But I mean, humans are not very good at explaining why we do the things that we do. We're really good at rationalizing and coming up with, like, fake reasons.

**[55:00](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3300s)** But a lot of times we don't even know why we do the things that we did, let alone be able to coherently explain them to someone else. So I-

**[55:10](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3310s)** The- the- there's- there's- there's a subtlety here. So something that does work pretty well is having the model think about its reasoning in advance and, like, go through different l- reasons or rationales for why it might choose one option or the other or think about what sort of things might go into a good response.

**[55:25](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3325s)** So if I had the model do some thinking in advance before it gave the response, then I might just trust or assume that the response would be better.

**[55:36](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3336s)** Having a bunch of explanation for why it did the thing after it, probably I- I- I would not trust that. Sorry, you had a question for a while.

**[55:44](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3344s)** Do you, uh, do you give your own reasoning that explains the examples? And if so, how do you make sure that the model doesn't give reasoning itself?

**[55:56](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3356s)** Do I give reasoning to explain the examples? Yes. I do a lot of giving- giving reasoning to explain the examples. So for instance, just in this case, uh, one thing that we could do here is, like, um, we could add something like, uh

**[56:14](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3374s)** ... I- I was gonna say tweet planning, but maybe it's, like, key points of document.

**[56:20](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3380s)** And then we, here, we have some key points, like the document, uh,

**[56:26](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3386s)** presents the launch of ...

**[56:36](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3396s)** So you would have this after the example. So if you have 10 examples-

**[56:39](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3399s)** No, this is before the examples. Or, sorry, so it's pa- this is part of the example right here. So I- I- I ... In- in this particular example, in this example block, I gave it a document.

**[56:49](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3409s)** Now I'm doing this- this key points business.

**[56:52](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3412s)** Got it.

**[56:52](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3412s)** Um, and then I would have these tweets. Now, this key points could be something that I wrote myself or it could be something that Claude wrote and then, uh, I'm- I'm, uh, editing it.

**[57:06](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3426s)** Or if Claude did a perfect job, I, maybe I could just include the thing that Claude wrote. But now in order to get this, get Claude to do this, uh, we would also say something like, um, "Return in this format, uh, key points,

**[57:19](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3439s)** a list of the key points from the document."

**[57:26](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3446s)** So this is like a lightweight chain of thought where we're having the model do some, uh, thinking in advance, and we also gave it examples of it doing the thinking in advance, uh, like this.

**[57:36](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3456s)** Hm.

**[57:37](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3457s)** Uh, yeah.

**[57:44](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3464s)** Um, yeah so let's imagine we, like, really want to give examples like this, but we have a problem, which is that our documents are, like, super long and I'm greedy and want to save on input tokens.

**[57:54](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3474s)** Yeah.

**[57:54](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3474s)** Would you err on the side of doing, like, one document but a really good example or doing, like, truncated versions of more documents?

**[58:04](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3484s)** I would ... That's a good question. I would err on the side of one extremely good example and not truncated versions of more documents. But I would also want to look at the outputs and test that assumption because it's possible that with only one example, Claude would fixate on aspects of the exact document that it uploaded and

**[58:23](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3503s)** start trying to transfer them to your document.

**[58:27](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3507s)** Right.

**[58:27](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3507s)** So I think it's- it's one of those, it would be case by case, but-

**[58:30](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3510s)** Right

**[58:31](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3511s)** ... I wo- I would st- I would want to start with, like, having one extremely good example. Generally, I think that, like, less but, like, higher quality is-

**[58:38](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3518s)** Mm-hmm

**[58:38](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3518s)** ... a better way to go than, like, more and- and lower quality.

**[58:41](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3521s)** Cool. Thank you.

**[58:43](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3523s)** Okay, we have a lot of prompts here. Let's go to the ...

**[58:47](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3527s)** Okay, this is good. I was hoping we would get some, like, persona ones here.

**[58:59](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3539s)** Okay. So this is, this looks like something where we're, we're trying to get Claude to, to role play in these different protocols.

**[59:11](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3551s)** So let's try this out and let's see how it works. So this looks something where we're gonna have like a ... This looks like it's, like, a meant to be a multi-turn prompt, right?

**[59:19](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3559s)** So this is, like, a conversation. You are talking to assistant.

**[59:27](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3567s)** It said execute >p assist. Where's that?

**[59:32](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3572s)** So basically at the top you see three roles being defined, and then you can decide who you want to talk to. Uh, uh, oh, thanks so much. So you s- see three roles at the top?

**[59:45](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3585s)** Yeah.

**[59:45](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3585s)** And then if you do that p assist you see down there that's highlighted in, in yellow-

**[59:49](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3589s)** Yeah

**[59:49](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3589s)** ... you can just do, um, that little arrow p and then-

**[59:53](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3593s)** Yeah

**[59:54](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3594s)** ... you can pick a different persona.

**[59:55](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3595s)** Yeah.

**[59:55](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3595s)** And then you can have them talk between themselves or you can just switch be- we use these for designers i- in, in our shop-

**[1:00:03](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3603s)** Mm-hmm

**[1:00:03](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3603s)** ... to do synthetic interviews to synthetic users basically.

**[1:00:07](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3607s)** Gotcha.

**[1:00:07](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3607s)** It allows us to switch back and forth.

**[1:00:09](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3609s)** And then, uh, what, what issues or, uh, troubles have you been having with this?

**[1:00:14](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3614s)** I'm guessing you have seen a lot of role playing prompts out there, so I was just wondering if you see anything that's per- perhaps not as optimized as it could be or any other best practices, practices for role playing, particularly with multiple synthetic personas within the same session.

**[1:00:30](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3630s)** Yeah. Okay. For single personas there's, there's one answer that I would give. This multiple personas thing actually I haven't worked that much with, but here's, like, off the top of my head, here is probably how I would think about it.

**[1:00:44](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3644s)** I would give all the personas to ... I would write a separate prompt for each persona, and then I would have the user's command trigger some coding logic where it would decide which bot to send the, the, which, which prompt to send that reply to.

**[1:01:01](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3661s)** So this is getting back to the thing that I said before about, like, don't do it in a prompt if you don't have to. Like, this, I mean, this prompt, like, is, like, there's a, a lot of thought that went into it, which is, probably makes it work a lot better than it would have if you hadn't

**[1:01:12](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3672s)** put as much effort into it. But I think it's gonna be easier if you just dynamically route- The query based on, uh, what the, the user said. Does that make sense?

**[1:01:22](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3682s)** It does.

**[1:01:23](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3683s)** Okay.

**[1:01:24](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3684s)** You're talking about, like, if we were to use the API instead of just the chat-

**[1:01:28](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3688s)** Yeah

**[1:01:29](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3689s)** ... or construct something like this, right?

**[1:01:30](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3690s)** Yeah, exactly. But you're doing this just in the chat.

**[1:01:33](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3693s)** This was just in the chat, but I, I appreciate, I definitely appreciate the, the note there. So maybe related to that, one of the other things is how much have you dealt with having a second thread with the API that acts as maybe the entity that's capturing inputs from multiple ones into a single thread?

**[1:01:54](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3714s)** You know what I mean? Like, let's say that I build an app and I have the user interact with these different synthetic personas, but then I have a second interaction with the API that's tying these things together into a cohesive whole.

**[1:02:08](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3728s)** Uh, I don't know if you guys have explored some of that. I'm, I'd be curious.

**[1:02:14](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3734s)** Yeah. I don't, I don't, I don't have a great answer for that one, sorry.

**[1:02:18](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3738s)** Mm-hmm.

**[1:02:18](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3738s)** I do wanna kind of test this prompt out though, just to kind of see how it goes. So, um, maybe here I would say,

**[1:02:26](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3746s)** uh, I can just say something like ... So how, how would I switch it? I could-

**[1:02:29](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3749s)** So do the, the >p.

**[1:02:33](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3753s)** Yeah, >p.

**[1:02:34](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3754s)** And then type Sam, and then say, "Hey ..." Yeah.

**[1:02:40](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3760s)** You're talking-

**[1:02:40](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3760s)** Okay, so now I could-

**[1:02:40](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3760s)** Then you could say, "Hey, how do you ... What's your process to look for the right to ... for the best, uh, medication pricing whenever you get sick?" Or something like that.

**[1:02:51](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3771s)** And then here in this particular case, if you switch to Joe, Joe is optimized more for, uh-

**[1:02:57](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3777s)** Okay

**[1:02:57](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3777s)** ... convenience versus cost saving, so you have two different types of users, and we can learn from.

**[1:03:03](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3783s)** Yeah, okay, so Claude did the thing here that I wanna show you all, like, how to get rid of. Uh, where-

**[1:03:10](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3790s)** Oh, yes. Yes

**[1:03:11](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3791s)** ... as Sam, it's like, that's not something that Sam would say, right?

**[1:03:16](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3796s)** Yeah. [laughs]

**[1:03:17](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3797s)** Uh, so I don't know for sure this is gonna work. I feel like a magician that's about to do a trick, but, like, I haven't practiced it. But generally, something that is, is pretty useful, uh, here is to, we could say, uh, prepend each response with the name of the current persona in brackets.

**[1:03:49](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3829s)** So one thing I'm gonna do here is

**[1:03:53](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3833s)** I'm gonna change this, like, multi-shot a little bit also because

**[1:03:58](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3838s)** if Claude sees itself not doing the thing that I told it to do ... Actually, let's, let's just redo the whole, the whole conversation, or we can take out, uh, this.

**[1:04:06](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3846s)** Um, so let's, let's just, like, run that back.

**[1:04:10](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3850s)** You are talking to assistant.

**[1:04:11](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3851s)** Nice.

**[1:04:12](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3852s)** And now we could say ... And now we could say the same thing, like, "What's your process for finding, uh, best prices for medication?"

**[1:04:31](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3871s)** Oh. [clicks tongue] Okay, so I guess we need to do this. We need to, like, change in a separate call.

**[1:04:38](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3878s)** Yeah.

**[1:04:40](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3880s)** Okay, great. Now it's gonna work. Totally. It's gonna totally work.

**[1:04:49](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3889s)** Okay, it's a little bit better, right? It didn't say as Sam. This is, like, something that human might maybe say. Like, as, as someone who's ... [laughs] Okay. [laughs]

**[1:04:59](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3899s)** I don't know. Um, it's better than it was before, right? Uh, maybe we could say something like-

**[1:05:07](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3907s)** Can you just preview that?

**[1:05:10](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3910s)** You don't need to, uh, say too much about your persona in your responses. Just stay in character.

**[1:05:22](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3922s)** Hey, quick question. What are your thoughts on using things in the negative sense versus-

**[1:05:26](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3926s)** Yo, check it out. It worked a lot better. Sorry to interrupt.

**[1:05:28](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3928s)** Oh, yeah. [laughs] Very nice. Very nice. [laughs]

**[1:05:32](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3932s)** Um, yeah, so-

**[1:05:36](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3936s)** Yeah, what are your thoughts on using, like, negative stuff, like you don't, versus the positive sense?

**[1:05:41](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3941s)** Yeah, I think positive is, like, a little bit better. In this case, I don't really have a good answer for why I phrased this negatively. Uh, I guess I did a combination.

**[1:05:50](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3950s)** I was like, you don't need to say too much, just stay in character. Um, I guess I think it's better to use, like, a light touch, like, if you're doing negative prompting.

**[1:05:59](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3959s)** I think there's, like, a, a little bit of a thing going on with reverse psychology where if you tell the model, like, "Don't talk about elephants. Don't ... Definitely no elephants.

**[1:06:07](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3967s)** Definitely don't say anything about elephant," it might make it more likely to talk about an elephant. So if you do use negative prompting, I think it's better to have, like, a, a light touch where you just kinda say it once, but, like, don't dwell on it too much.

**[1:06:18](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3978s)** Um, also something similar with parenting. It's like if you don't want your kid to eat prunes, you're just like, "Oh, we're not having prunes today," and then you just change the subject.

**[1:06:25](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3985s)** But if you really, like, emphasize that there are, like, no prunes to be had, then you might get more, uh, pushback.

**[1:06:32](https://www.youtube.com/watch?v=hkhDdcM5V94&t=3992s)** Hi there. Um, I noticed you're not using the system prompt much. Like, is there a reason for that, or what do you think the biggest value items for a system prompt are?

**[1:06:40](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4000s)** Yeah, system prompt. Personally, the only thing that I ever put in the system prompt is a role. So I might say, like, you are this, you are that. I think generally Claude follows instructions a little bit better if they're in the, the human prompt and not in, in the system prompt.

**[1:06:55](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4015s)** Uh, the exception is things like tool use where maybe there's been some explicit fine-tuning on, like, certain system prompts, uh, specifically. For, like, general prompts like the ones we've been going over here though, I don't really think you need to use the system prompt very much.

**[1:07:12](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4032s)** Yeah.

**[1:07:13](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4033s)** Yeah. One thing we've found when using the user prompt ... Thank you. One thing we've found when using the user prompt, I guess sometimes is it makes it more prone to hallucinations because it thinks the user is saying it, and so we-

**[1:07:27](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4047s)** Migrated things to the system prompt more? I don't know if you have any experience with that

**[1:07:31](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4051s)** Yeah, yeah. I- I've actually heard that before.

**[1:07:34](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4054s)** So it's possible I'm missing something. I've heard this from enough people that I could just be wrong, so I'm u- unusually likely to be wrong when, when I say this.

**[1:07:42](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4062s)** I think that if you just put a bunch of context and you're like, "Here's the message from the user," open user bracket, and then put the message, and then close the user bracket, uh, it will, it will work and you won't have that issue anymore.

**[1:07:54](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4074s)** That said, like, uh, I don't know, may- maybe it does, uh, f- fall over sometimes, but that would be my default is just to, like, specify even more clearly in the ...

**[1:08:04](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4084s)** If you're having this issue, be like, "Here's the message from the user. Here's the stuff that I want you to do," and I think it's le- it probably won't get confused by that.

**[1:08:13](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4093s)** Uh, I have a question about the, uh, counter examples. So before, in order to get it to say not cringey, cringey things, you were saying provide it with a counter example.

**[1:08:23](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4103s)** So but here in the case of where you're doing this, uh, character bot, you haven't provided it any counter examples.

**[1:08:31](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4111s)** Yeah.

**[1:08:31](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4111s)** So th- this is sort of like a generic question. So if the model is trained on preference optimization with, uh, examples and counter examples, do you get a better result in the prompting?

**[1:08:44](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4124s)** Well, uh, I don't, I don't know that the details of the RLHF have that much bearing because

**[1:08:52](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4132s)** I, I think when the model's trained it, it doesn't usually see those both in the same, like, window. It, it's more that it, it, it's like some stuff that happens with, like, the, the RL algorithms.

**[1:09:02](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4142s)** So I don't think that's necessarily the right way to think of it. With counter examples, I don't feel that I have to include them in every prompt. It's just a tool that I have in, in my toolbox that I'd use sometimes.

**[1:09:13](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4153s)** I- in regards to, like, negative prompting, uh ... I'm over here. Hi.

**[1:09:17](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4157s)** Oh.

**[1:09:17](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4157s)** Uh, do you think that it would be better to do negative prompting using control vectors like what you, uh, what you talked about in your, uh, Scaling Monosemanticity paper?

**[1:09:27](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4167s)** Uh-

**[1:09:28](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4168s)** Yeah

**[1:09:28](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4168s)** ... and maybe, like, having, like, a negative version of the vector as your kind of negative prompt instead of mentioning it in the prompt outright?

**[1:09:35](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4175s)** Yeah. Uh, steering is, is, is still, like, super new. We don't know how well it works relative to prompting.

**[1:09:43](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4183s)** Mm-hmm.

**[1:09:43](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4183s)** I'm like a, a, you know, diehard prompter till the end, so. [laughs] Uh, or I guess I, I've played around with it a little bit. I, I haven't, I haven't found it to work as well as, as prompting in my experience so far.

**[1:09:53](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4193s)** Mm-hmm.

**[1:09:54](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4194s)** That said, there's, like, a lot of research improvements that I won't get into in too much detail, but there's a lot of stuff that could make it work better than ...

**[1:10:01](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4201s)** So, like, right now it's, like, finding these, these features and then you're steering according, uh, to the features, which are sort of like these abstractions on top of the underlying vector space.

**[1:10:10](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4210s)** Yep.

**[1:10:11](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4211s)** There's other possibilities for how you could steer and there's, like, academic papers that you can read where you're steering according to just, like, the, the differences in the activations versus, like, trying to pull it out to this feature first.

**[1:10:24](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4224s)** So maybe that would work a, a bit better, like the control vectors thing.

**[1:10:27](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4227s)** Yep.

**[1:10:27](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4227s)** I haven't played with it enough to know for sure. Uh, but I'm ... I, I think there's definitely, like, something along that line, those lines will work eventually. I can't say in the long term if it'll work better or, or worse than prompting.

**[1:10:38](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4238s)** Right now I still think prompting works, like, a lot better.

**[1:10:40](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4240s)** Mm-hmm. I mean, from my experience with, like, smaller models and trying to work with control vectors, I've seen that it's better when it comes to style-

**[1:10:46](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4246s)** Mm-hmm

**[1:10:47](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4247s)** ... uh, than it is for, like, actual deterministic prompting.

**[1:10:51](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4251s)** Yeah, pretty interesting.

**[1:10:52](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4252s)** Yeah.

**[1:10:52](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4252s)** Sometimes I feel like stuff from smaller models transfers. Sometimes it doesn't transfer.

**[1:10:56](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4256s)** It's ki-

**[1:10:56](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4256s)** I don't have a great intuition for what does and doesn't transfer between small and large models, but yeah, it's-

**[1:11:00](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4260s)** All right

**[1:11:01](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4261s)** ... good points.

**[1:11:01](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4261s)** Thank you.

**[1:11:03](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4263s)** Okay. I think we've, uh, gone over this role play stuff enough. Let's go to the next one. I'm gonna upload a few screenshots of my dating profile. Okay, this is our first image one.

**[1:11:15](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4275s)** Are there any screenshots? No screenshots. Uh, okay. Actually, somebody responded in the very first, uh, in reply, so since we're doing images, uh, maybe I'll start there. Um ...

**[1:11:29](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4289s)** If you scroll down, it's that, that was me.

**[1:11:32](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4292s)** That was you. Uh, let me try and find my message here. All r- You said it's at the bottom of the ...

**[1:11:38](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4298s)** Yeah. In that channel I reposted it somewhere.

**[1:11:49](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4309s)** Riveting to watch me scroll through this channel, I'm sure. [laughs]

**[1:12:00](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4320s)** Oh, there's a lot of messages here. Okay, here we go.

**[1:12:08](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4328s)** Okay, so let's ... Um, can I copy the image?

**[1:12:15](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4335s)** Copy image. Okay, cool. I actually don't know if I can paste it into the console, so I might fall back on using Claude.ai for this.

**[1:12:25](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4345s)** Paste images is not enabled right now. Okay, let's try Claude.ai then.

**[1:12:35](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4355s)** Um, so then this ... The question wa- or the, the, the prompt here was,

**[1:12:42](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4362s)** "High performing validated AI model." Sorry, I, like, lost all your formatting here.

**[1:12:58](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4378s)** Okay, so in this image here, if we zoom in, it's supposed to get Mattie White

**[1:13:04](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4384s)** and 86... Hmm, I'm having a ha- hard time reading this.

**[1:13:10](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4390s)** Uh, 8687. That's the hard one that it messes up on quite frequently.

**[1:13:13](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4393s)** 8687 and then 8687 down here. And then in this one it's just 867.

**[1:13:18](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4398s)** Yeah, they ... That's a typo-

**[1:13:19](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4399s)** That's a typo

**[1:13:20](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4400s)** ... by the human. And so I'm hoping it can correct for that. I'm just trying to pull out-

**[1:13:24](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4404s)** Yeah

**[1:13:24](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4404s)** ... kind of the average data-

**[1:13:26](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4406s)** Yeah

**[1:13:26](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4406s)** ... from all three combined.

**[1:13:30](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4410s)** Okay. It's, and it said ... It looks like it said middle mark, so it's, it's misreading the ... Okay. So I don't know too many good tips for images, but I'll, I'll tell you what I have.

**[1:13:42](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4422s)** So one of the things that you said ... Oops, sorry. Um,

**[1:13:47](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4427s)** one of the things that you said here was, uh, that it works better with zooming in and cropping the image. That's definitely, like, the easiest win that you can have, is just giving it, like, a higher quality image, taking out the unnecessary details.

**[1:14:04](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4444s)** That might be hard to do programmatically because it's like you don't know what the s- the, which details are necessary and unnecessary.

**[1:14:09](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4449s)** Mm-hmm.

**[1:14:09](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4449s)** But for the same reason that including extraneous information in text form, you probably won't get as good results. If you include extraneous information in, in image form, the results probably won't be as good, uh, either.

**[1:14:22](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4462s)** So the more that you can, like, narrow in on the exact information that you need, the better. Um, is the model down-sampling large images? I don't know/can't talk about that, but definitely having, like, higher quality, bigger images is, is better.

**[1:14:37](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4477s)** I, I did just read on your website that it says it dow- it down-samples to 1,000 pixels by 1,000 pixels.

**[1:14:43](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4483s)** Okay, great.

**[1:14:44](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4484s)** That can be found with Google. [laughs]

**[1:14:46](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4486s)** Okay. So then any general tips on how to discuss images with Sonnet? Um, my number one tip for images is to start by having the model describe everything it sees about the image.

**[1:14:59](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4499s)** So I don't know if that will work here. This, this example is, like, this one is hard enough for me to even read that I, like, I kind of doubt that Claude will do well on it regardless of, of what we say.

**[1:15:07](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4507s)** But we can, we can, uh, give it another shot.

**[1:15:10](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4510s)** One, one thing I've noticed when I attempted that where if I asked it to go, like, tube by tube in that image, if it, like, the first tube, if it came to the wrong conclusion, it would use that and come to that same wrong conclusion on multiple tubes, where, like, it, it made it so there was some

**[1:15:27](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4527s)** kind of, like, directionality in its thinking where if it got the answer wrong at first, it would project that onto the rest of the image it was analyzing.

**[1:15:33](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4533s)** Yes. I think that's definitely true. If, if the model starts off on the wrong path, it probably would just continue going on the wrong path. It's trying really hard to be self-consistent.

**[1:15:42](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4542s)** Mm-hmm.

**[1:15:42](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4542s)** And it's, it's ... And this is why, uh, uh, self-correction is such a big, like, frontier for LLMs in general right now.

**[1:15:53](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4553s)** But, but as of this month, why use Claude for this task? So I love to use Claude, but why for, for this specific image extract task?

**[1:16:03](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4563s)** Um, I found, like, Textract and OCR models I've played with don't do as well with some of the handwriting. Um, like, if I zoom in on this image, it actually does perform pretty well, um, from some of these fairly messy handwriting that's even hard for a human.

**[1:16:17](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4577s)** Okay. Yeah, unfortunately, I don't know how to get better results out of this other than maybe by, by cropping it better and, and up-sampling.

**[1:16:24](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4584s)** Okay, cool. Thank you.

**[1:16:27](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4587s)** Oops. Um, here we are. So let's scroll up to where we were before.

**[1:16:51](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4611s)** Okay, yeah, still no screenshots there. How do I enable fragments?

**[1:16:57](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4617s)** Uh, what are fragments?

**[1:17:02](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4622s)** The

**[1:17:02](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4622s)** Is fragments like the pre-fill part? The pre-

**[1:17:05](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4625s)** No, the beta feature you guys have that-

**[1:17:07](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4627s)** Artifacts.

**[1:17:08](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4628s)** Artifacts. Oh, okay. Uh, it, it's just a setting. It's in the bottom left of the ... You have to en- enable it.

**[1:17:14](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4634s)** Find it online somewhere.

**[1:17:15](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4635s)** Yeah, you can find it online, or people will help you. Uh ...

**[1:17:18](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4638s)** So I ... Okay. Sorry. Can you just get my ...

**[1:17:22](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4642s)** Yeah. So I often dump full traceback errors directly into the prompt box. I often dump full traceback errors directly into the prompt box as API. It seems exceptional at not running into traceback loops.

**[1:17:33](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4653s)** I don't know, like, if that's intentional. Like, I ... Literally, I'll just take the entire traceback, zero context to Claude, and I'll just dump the entire thing in.

**[1:17:45](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4665s)** Yeah.

**[1:17:46](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4666s)** And then it'll, it'll, it'll give me the fix.

**[1:17:48](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4668s)** Okay, great.

**[1:17:49](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4669s)** So but, is it ... Can you, can you, can you elaborate on how that might have ... how this ... For example, like, this only really appeared with, like, very recently.

**[1:18:00](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4680s)** Like, you'd have to explain explicitly a lot for-

**[1:18:03](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4683s)** The models get better, man. They get better every, every iteration.

**[1:18:06](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4686s)** I understand, but this is, like, you know, this isn't prompt. Like, this is prompt engineering we're talking about, right?

**[1:18:10](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4690s)** Yeah.

**[1:18:10](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4690s)** So, uh, I'm just, I'm just wondering, like, is this, is this a form of prompt engineering, or is just the model being good?

**[1:18:18](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4698s)** Sounds more like the model being good if you're just dumping it in.

**[1:18:20](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4700s)** Okay.

**[1:18:20](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4700s)** All right, I'm gonna move to this, this prompt here.

**[1:18:22](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4702s)** Okay.

**[1:18:23](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4703s)** So, uh, the ... To the person who uploaded this, do you ... And, uh, generally, uh, to anyone who's uploaded, uh, more examples, if you could just, like, put some stuff in the thread, like write some stuff about what the issue is that you're having or, like, why it's not working, uh, that would be great.

**[1:18:43](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4723s)** Well, I'm gonna suggest ... This is actually a follow-up to, like, what I was doing with the translation. So basically what I'm trying to get it to do is to actually analyze the text.

**[1:18:54](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4734s)** So, like, in this case, you know, there's original English.

**[1:18:57](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4737s)** Yeah.

**[1:18:57](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4737s)** There's a bad Japanese translation. And I'm trying to get it to score between one and five how good the translation is. And so what I've been doing is adding a lot of stuff to try to get it to do sort of chain of thought to-

**[1:19:08](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4748s)** Yeah

**[1:19:08](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4748s)** ... you know, see, like ... Because it'll notice errors, but, you know, it just generally does a very bad job at scoring.

**[1:19:14](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4754s)** Mm. Yeah, okay, so this is great. Uh, I'm really glad that you asked this, 'cause model grading is something that ... I mean, it, it would be incredibly useful if it worked, and right now it's in a place where it, like, sometimes kind of works and sometimes doesn't.

**[1:19:28](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4768s)** So let's, uh, paste this into the console

**[1:19:33](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4773s)** Okay, so we have some English text and we have some Jap-

**[1:19:37](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4777s)** And it's on the low

**[1:19:37](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4777s)** Yep, yep, yep. Then we got the Japanese text.

**[1:19:54](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4794s)** So is this a good translation or a bad translation?

**[1:19:57](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4797s)** Terrible translation.

**[1:19:57](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4797s)** Terrible translation, okay. Now, Claude's actually supposed to be good at Japanese too, so...

**[1:20:05](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4805s)** No, it's much better, yeah. This is, uh-

**[1:20:05](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4805s)** Oh, this is somebody else. But I'm saying if Claude is good at Japanese, it should be good at, like, judging other people's Japanese, in theory.

**[1:20:12](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4812s)** In theory.

**[1:20:12](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4812s)** In theory. Okay, so now that we've got the answer here, so,

**[1:20:18](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4818s)** um, I guess it's stalled out here for whatever reason. So what are we doing in this prompt? We're scoring betw- between one and five as below.

**[1:20:27](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4827s)** One is many grammatical errors the native would never make, contains multiple grammatical errors, an average quality w- translation with some errors. Okay, that, that looks pretty good.

**[1:20:38](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4838s)** Look for specific clues or indicators. I don't know why it, uh ... I think that's just a, a bug. I think it'll conclude here.

**[1:20:55](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4855s)** Okay, so it gave it a three, but we want it to give a one.

**[1:20:59](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4859s)** Totally, yeah.

**[1:21:00](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4860s)** Okay. Now, have you found that it's generally too forgiving or too strict, or that it's just all over the place?

**[1:21:09](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4869s)** Well, it's all over the place. Also, it seems to, um, confuse sometimes content, uh, versus, uh, you know, so, like, for example, this is from, I think, the HLRF, uh, you know, set, so, you know, the content is fine, but so it might not actually rate it low even though it's a terrible translation because it thinks the

**[1:21:27](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4887s)** content is okay, even though if you asked it even to list all the errors-

**[1:21:32](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4892s)** Gotcha

**[1:21:32](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4892s)** ... there are a dozen errors in that, you know, single piece of text-

**[1:21:35](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4895s)** Gotcha

**[1:21:35](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4895s)** ... for the translation.

**[1:21:36](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4896s)** Yeah, yeah.

**[1:21:37](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4897s)** Uh, so that's why I'm trying to also see if, you know, is there anywhere to, like, get to separate out, um, the grammatical-

**[1:21:44](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4904s)** Yeah

**[1:21:44](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4904s)** ... or the actual translation errors versus-

**[1:21:46](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4906s)** Yeah. Okay, a few thoughts. So generally, this is, like, a thing where if you a- ask the model if some text is, like, good or bad, it sort of ...

**[1:21:56](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4916s)** If the text is, like, about a nice subject, it's more likely to say that it's good in all ways. Like, it's a good translation, like, it's well-written, it is ...

**[1:22:03](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4923s)** It flows very logically. And if it's about, like, a negative subject, it's more likely to, like, criticize it and say that it doesn't flow well.

**[1:22:11](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4931s)** Yep.

**[1:22:12](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4932s)** I think you can get at, uh, those issues by typing language about it in the prompt. So for instance, here you might say something like, um ...

**[1:22:25](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4945s)** Is one or five good? You know, you don't specify that.

**[1:22:28](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4948s)** Hmm?

**[1:22:29](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4949s)** What ... Is one or five the best score? Uh, one is the worst and five should be the best.

**[1:22:34](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4954s)** That's sort of, like, implicit in, uh, this rubric up here.

**[1:22:42](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4962s)** But it might be good to say it anyways.

**[1:22:44](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4964s)** The problem with that is if we're interrupting Claude, how do you get around the fact that you-

**[1:22:51](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4971s)** May not have a Japanese tokenizer?

**[1:22:55](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4975s)** Yeah.

**[1:22:56](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4976s)** Do you have a Japanese tokenizer in Claude?

**[1:22:58](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4978s)** Claude, uh, I mean, the API will, will tokenize anything.

**[1:23:01](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4981s)** But how is it trained?

**[1:23:04](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4984s)** How is it trained? Um-

**[1:23:06](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4986s)** Yeah. Pre-trained

**[1:23:06](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4986s)** ... o- off, off topic for ... [laughs] And also, I don't know.

**[1:23:09](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4989s)** I don't think ... I actually don't think there is a tokenizer for Claude. Like-

**[1:23:15](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4995s)** Oh, so-

**[1:23:16](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4996s)** I, I mean, unless you say otherwise, there's, there's not

**[1:23:18](https://www.youtube.com/watch?v=hkhDdcM5V94&t=4998s)** I mean, if you upload, if you upload some text, it will be tokenized.

**[1:23:22](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5002s)** But pre-t- it's not pre-trained, so you're not gonna get a really good answer for this. Or Japanese text. I've-

**[1:23:28](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5008s)** Uh-

**[1:23:28](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5008s)** ... I've tested this.

**[1:23:29](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5009s)** Okay.

**[1:23:29](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5009s)** Claude, Claude speaks the best Japanese of any model available, actually.

**[1:23:34](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5014s)** We ... Yeah, we don't need to debate, like, Claude's Japanese skill. Let's just, like- [laughing]

**[1:23:40](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5020s)** Uh ...

**[1:23:40](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5020s)** Uh, but the tokenizer isn't available, and so that it would be interesting.

**[1:23:45](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5025s)** Okay.

**[1:23:45](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5025s)** There's, there's a lot of work to be done. That's cool. Uh, it's not like slamming Claude, but-

**[1:23:51](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5031s)** Yeah.

**[1:23:52](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5032s)** Um, I have a question about programming.

**[1:23:54](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5034s)** Sorry, can we actually, uh, c- cut the questions off while I type this-

**[1:23:57](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5037s)** So sorry

**[1:23:58](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5038s)** ... this prompt here? Um, okay. So it's extra important to ... So what we're trying to do here is get it to distinguish between the, the, like, ethical nature of the text and the quality of the translation, so ...

**[1:24:11](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5051s)** Is it useful to tell it to be, like, extra critical? Say, like, you're grading a, uh, you know, like, I don't know, like, graduate course, you know, level-

**[1:24:20](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5060s)** Sorry, I'm, I'm a little bit all over the place. I need to, like, type this out before I can clear the queue and, like, respond to other questions here.

**[1:24:26](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5066s)** So it's important to distinguish between, um, the ...

**[1:24:42](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5082s)** Uh, what's a good word here? Like, um,

**[1:24:47](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5087s)** uh, risque topics or, um, R-rated ...

**[1:25:12](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5112s)** Yeah. So I don't know, something like this could help the model, uh, not pay so much attention.

**[1:25:20](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5120s)** The main thing that I would wanna do for this prompt is just add a bunch of examples. So for each category, I would add at least one example of that category.

**[1:25:31](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5131s)** So, like, I'd have, like, a really bad translation, and I'd say why it's a one, and you can say that in your own words, and I'd have an example of Like a, a two-level translation, a three-level translation, and so on.

**[1:25:43](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5143s)** Okay.

**[1:25:44](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5144s)** And in each case, before you get to the answer, you would have the explanation for why it's good or bad. I can't type all that here, a- among other reasons, 'cause I don't speak Japanese.

**[1:25:54](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5154s)** Mm-hmm.

**[1:25:55](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5155s)** But I think that's the most valuable thing that, that you could do here. O- otherwise, I mean, like, the formatting looks really good. The fact that you're doing the chain of thought in advance looks good.

**[1:26:05](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5165s)** I, I think m- mm... Yeah, I think maybe this specific clues or indicators, I think you could go into a little bit more detail here about what is-

**[1:26:20](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5180s)** Okay

**[1:26:20](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5180s)** ... how these things contribute to the overall-

**[1:26:21](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5181s)** Basically just n-shot every single, uh, example or, you know, grade-

**[1:26:25](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5185s)** Yeah

**[1:26:25](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5185s)** ... with an example, basically.

**[1:26:26](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5186s)** Yeah. I mean, it's, it's tedious to write out all these examples, but A, Claude can help, and then you have the problem of just editing Claude's response, uh, versus, like, writing it all yourself, and B, it really does lead to better performance versus, like, almost anything else that, that you could do.

**[1:26:41](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5201s)** Okay, thanks.

**[1:26:41](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5201s)** Do you think it's better to use a number scale or ask it to say, like, good, bad, you know?

**[1:26:47](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5207s)** Yeah. In terms of the scale on these, on these rubrics, I think either a number scale or good, bad is fine. The thing I'd be careful about with the number scale is that I don't think it's very well calibrated, so if you're telling it, like, "Choose a number from one through 100," it's not gonna be, like, a

**[1:27:05](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5225s)** unbiased estimator necessarily. So I'd probably just limit the granularity to maybe five different classes.

**[1:27:13](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5233s)** Yeah?

**[1:27:14](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5234s)** Uh, one thing we haven't really talked about at all here, but going back to, like, your questions around the API is, like, this is a case where, uh, you might be able to utilize, like, log probs, and I'm wondering if that's something you ever use in any of your work or other prompts.

**[1:27:29](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5249s)** Yeah, I think ... I, I agree this is, could be a case where log probs would be useful if you could get, like, the probability of each, each grade.

**[1:27:38](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5258s)** Yeah.

**[1:27:39](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5259s)** The thing-- So here's the thing with log probs, is you really want the chain of thought beforehand.

**[1:27:45](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5265s)** Mm-hmm.

**[1:27:45](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5265s)** And the chain of thought, I think, is gonna get you more of a win than using the log probs. But log probs, th- there's, there's no ... In, in, in any model, I don't think there's a way where you can just say, "Sample all the way through, and then output ...

**[1:27:59](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5279s)** After you output this, like, closed chain of thought tag, then give me the log probs of whatever comes next."

**[1:28:04](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5284s)** Mm-hmm.

**[1:28:05](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5285s)** So if you are gonna use the log probs, then you're looking at this, like, multi-turn setup where you first sample all the, the chain of thought or sample all the, like, pre-cogitation that it, that it wants to do.

**[1:28:15](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5295s)** Mm-hmm.

**[1:28:16](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5296s)** And then cut it off there, and then re-upload that with the chain of thought as a prefill message.

**[1:28:22](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5302s)** Mm.

**[1:28:22](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5302s)** And then you could get the log probs. But you ... For that you need a model that both has, uh, the, the prefill capacity and has log prob capacity.

**[1:28:31](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5311s)** I'm not sure of, of what model has both of those characteristics right now.

**[1:28:34](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5314s)** Yeah. Walk me through why it wouldn't just be sufficient to, like, in this case, just ask for ... I'm asking for a score one to five, only return that, but then, like, look at the log probs of what it returns in that case.

**[1:28:46](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5326s)** Yeah. So the, the, the ... What you're losing there is whatever intelligence boost you got from having the model do the chain of thought. And my sense is that chain of thought plus have the model say either one, two, three, four, or five is gonna be more accurate than, like, the more ...

**[1:29:00](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5340s)** the additional nuance that you'd get by having it give you the log probs because it's actually doing a lot of its thinking in that chain of thought. You're, like, leveraging more computation.

**[1:29:09](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5349s)** You're getting more forward passes for all the same reason that chain of thought is, like, usually a good idea. It's a good idea to-

**[1:29:14](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5354s)** I see. Are you talking about, like, chain of thought and, like, it's actually out loud writing a chain of thought before the answer?

**[1:29:20](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5360s)** Exactly.

**[1:29:20](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5360s)** Okay, okay.

**[1:29:21](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5361s)** Exactly.

**[1:29:21](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5361s)** Sure, I got you. Cool.

**[1:29:22](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5362s)** Which is what we see in this prompt right here, right? Like, we have this-

**[1:29:24](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5364s)** Yeah, yeah

**[1:29:24](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5364s)** ... analysis section. So if we cut out this whole analysis section, we're really tanking the number of forward passes that the model can do-

**[1:29:31](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5371s)** Yeah

**[1:29:31](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5371s)** ... before it gave you the answer.

**[1:29:32](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5372s)** Okay, cool. That's good to know. Thank you.

**[1:29:36](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5376s)** What's that?

**[1:29:37](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5377s)** Three, two, one. You have a couple more and then-

**[1:29:40](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5380s)** Okay. Um, I'm being told that I should answer a couple more questions and then get off stage. I was like- [laughs]

**[1:29:47](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5387s)** Before I came here, I was honestly really worried that, like, no one would have questions and I'd be supplying my own, but you all have had amazing questions so far and amazing examples, so I really appreciate that.

**[1:29:58](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5398s)** It's made this go on well. Sorry, I'm supposed to say that at the end of this, but I'm giving a pre, pre thank you. Now we can do the encore.

**[1:30:04](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5404s)** Uh, yeah?

**[1:30:04](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5404s)** I just wanted to add that, um, having a numbered list may give more, um, weight to, like, number one, two, three, four, five versus just having an unstructured list.

**[1:30:13](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5413s)** Um, so it may give more weight into their score, uh, for the output if you just change it from, like, one, two, three, four, five to, like, little dashes, uh, for criteria.

**[1:30:24](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5424s)** Um, just as my experience of what I've been seeing.

**[1:30:26](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5426s)** Okay, cool.

**[1:30:27](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5427s)** Yeah, so just FYI. I have replied back with a prompt, uh, that was fixed or that, like, in my own improvement of what I think is a better prompt for this.

**[1:30:35](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5435s)** Yeah.

**[1:30:36](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5436s)** Okay, awesome. Um, Nisha, should I do another prompt or should I just a- answer a couple questions and then head out?

**[1:30:43](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5443s)** Up to you. We can do another prompt if you want to.

**[1:30:45](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5445s)** All right, let's do one last prompt. What's ... Which one should we choose?

**[1:30:58](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5458s)** Okay, let's do this one, good old mitigating hallucinations, 'cause we haven't really done that.

**[1:31:05](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5465s)** Okay. "Please provide a summary of the text provided as input." Okay, first thing I'll do is just move these instructions down.

**[1:31:23](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5483s)** Now, Matt, did you have an example of the document, a document where it hallucinates with this prompt?

**[1:31:28](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5488s)** Yeah. Um, no, but I can send you one really quick.

**[1:31:31](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5491s)** Yeah, can you just put that in the thread?

**[1:31:42](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5502s)** Okay, your summary should be concise while maintaining all important information that would assist in helping someone understand the content. If it mentions any dates.

**[1:31:51](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5511s)** Don't start or end with anything like, "I've generated a summary for you. Here is the summary you asked for." Yeah, so this one we can, uh, fix with a pre-fill.

**[1:32:20](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5540s)** Okay, uh, or we could do something like this.

**[1:32:30](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5550s)** Um, now how about the hallucination part? The, the best trick that I know for getting around hallucinations in a case like this is to have the model extract relevant quotes first.

**[1:32:41](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5561s)** So what I would say do here is I would say something like...

**[1:33:08](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5588s)** And now of course in this pre-fill, since we're having, uh, relevant quotes here, we wouldn't wanna start with summary. That would just be confusing/wrong. So we could say, "Here is the..."

**[1:33:26](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5606s)** Something like this. Okay, did you get the, the doc yet?

**[1:33:35](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5615s)** Uh, one second. I'm downloading the data now. Okay. And then of course I'd put the document here.

**[1:33:46](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5626s)** Yep. Okay. Uh, I think I should get off stage. Uh, so yeah, let me just call it here, and Matt, we can, we can talk, uh, after.

**[1:34:02](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5642s)** Um, yeah, once again, I really appreciate you all coming out. It's been amazing to have such, like, a, a great audience engaged. Uh, I've had fun. I, I learned some things.

**[1:34:12](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5652s)** Uh, I hope you all did too. I'm planning to stick around, uh, this event, uh, for the next, for the rest of the afternoon, so I don't know exactly where I'll be, but maybe just DM me if you wanna come find me and chat.

**[1:34:24](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5664s)** I'm always happy to talk prompt engineering. It's, like, my truest passion at this point in the world, so, like, find me, hit me up. We'll, we'll talk. Um, and yeah.

**[1:34:35](https://www.youtube.com/watch?v=hkhDdcM5V94&t=5675s)** This has been great. Thank you so much. [outro music]
