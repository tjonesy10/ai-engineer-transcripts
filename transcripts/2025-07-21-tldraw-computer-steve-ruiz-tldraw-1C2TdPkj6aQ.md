---
title: "tldraw.computer - Steve Ruiz, tldraw"
video_id: "1C2TdPkj6aQ"
url: "https://www.youtube.com/watch?v=1C2TdPkj6aQ"
upload_date: "2025-07-21"
date_precision: "exact"
duration: "18:45"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3339
---

# tldraw.computer - Steve Ruiz, tldraw

[Watch on YouTube](https://www.youtube.com/watch?v=1C2TdPkj6aQ) · uploaded 2025-07-21 · 18:45 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/1C2TdPkj6aQ-tldraw-computer))

## Transcript

**[00:00](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=0s)** [on-hold music] My name's Steve, uh, Steve Ruiz.

**[00:17](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=17s)** I am from a company that I started called tldraw. tldraw started as a, um... Well, a couple things. Started as, like, a, a, a digital ink library that then, uh, Christopher had me im-implement in Excalidraw.

**[00:30](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=30s)** When I was working on that, I was like, "You know, there should probably be, like, a kind of a, a really good SDK for building these types of things."

**[00:37](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=37s)** And I'd already worked on a couple of projects that, uh,

**[00:41](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=41s)** were kinda going in that direction, so I did. Turned out, if you build a canvas that other people can use, people will, will build cool stuff with it. So

**[00:52](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=52s)** today I'm gonna be talking about some of the stuff that we've done with, uh, AI using our, kind of our own toys, playing with our own canvas here. So I'm here in tldraw.com.

**[01:03](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=63s)** It's a free whiteboard. Um, you can come on, use it, make your diagrams, make your slides. Uh, very, very similar in, in use case to, uh, to Excalidraw actually.

**[01:14](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=74s)** Um, but there are a few things that are, are kinda special here, and I'll show you real quick. So again, this is tldraw.com, free, uh, end user whiteboard application.

**[01:25](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=85s)** Uh, and we also have tldraw.dev, which is the, um, SDK website. If you wanted to build stuff with tldraw, um, then you could go to tldraw.dev and learn all about the, the code and the documentation and how to do that.

**[01:41](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=101s)** The cool thing about the, the canvas is that it is, um... Well, I'll, I'll skip this one for a second. It is just normal web stuff. It's, like, React all the way down.

**[01:49](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=109s)** So for example, I can do, like, things like, you know, play YouTube videos and, uh, you know, still interact with them, still draw on top of them. But the, uh...

**[01:57](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=117s)** Yeah, every one of these little shapes, including, like, doing some pretty cool stuff like, um, you know, have a whole code editor here. This is just CodeSandbox that's embedded in tldraw.com.

**[02:08](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=128s)** This one is, uh, Figma, um, that, like, just is embedded in tldraw.com.

**[02:13](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=133s)** Uh, even y- if you really like Excalidraw, you can even use Excalidraw, uh, inside of, uh, tldraw.com. So, um, and I'm pretty sure, I hope, hope this doesn't break my slides, but if I paste the own- the tldraw inside of itself, um, then we can, we can kind of...

**[02:31](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=151s)** Let me see if I can draw inside of tldraw. Oop. Hang on a second.

**[02:37](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=157s)** Uh, wee. Yeah, right? Was that... We're, we're kind of modifying the, the inner from the outer, whatever. I'll let you think about how that works. Um, but yeah, and, and it has a lot of, like, kinda little details, I'll do this really quick, of, like, you know, nice arrows that just, you know, perfectly kinda follow the different

**[02:54](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=174s)** shapes of things and, you know, boxes where the, um, uh, you know, the, the, the, the corners of the boxes always stay in the corner of this, right? So that's part of our value propositions, that we, we take care of all these little, like, little details, make sure the corners are right, make sure the arrows are right,

**[03:11](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=191s)** stuff like that. Um, we did a couple of different

**[03:17](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=197s)** AI stuff on top of this, and some of these are gonna work, some of these are not, are, are not gonna work. Um, did we find out, is, is, uh, is Fal in the room here?

**[03:26](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=206s)** Uh, the... Okay. Well, in 2023 we had, um, a lot of success with, with Make Real. I'll skip this one for now. Uh, Make Real was the idea that, um, people were using tldraw for whiteboarding,

**[03:43](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=223s)** uh, as well as wi- like, drawing wireframes. And the idea would be like, well, what if we could take the diagrams that we were drawing, the wireframes that we were drawing, and we could just kinda, kinda make them real, right?

**[03:54](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=234s)** What would, what would be involved in that? Um, and so we, when the, uh, um, when the vision models came out, like GPT-4 with Vision... Uh, that's annoying.

**[04:08](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=248s)** I'll have to do it myself. We, uh, we realized you could just send a screenshot to, um, continue, boom, uh, to the model and say, "Hey, model, you're a web developer.

**[04:19](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=259s)** Your designers just gave you this lo-fi thing. Can you, can you create a, a higher... Like, can you actually prototype this? Can you build it?" And the models could do that really well.

**[04:27](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=267s)** Um, as usual, I'm gonna kinda, like, give this a second to, to load while we, uh... [chuckles] All right. They're really running with this input. All right. Well [laughs]

**[04:38](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=278s)** the models have since become very, very ambitious. Uh, here, here's another good one. Uh, let's say I wanna have a stop motion application where, like, I have a, a, a feed from my camera, and I wanna be able to take pictures, um, and I wanna be able to, like, see all those pictures there, but I also wanna

**[04:53](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=293s)** be able to play them, like, in series. Uh, using only the, the input here, right? I won't even do the title, just, just to be, uh, to be fun.

**[05:04](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=304s)** The model will, will spin off on that, and it will eventually... We can kinda watch it generate. But it will eventually come up with this. I just did this, um, during the last talk where, uh, that, that's my app.

**[05:16](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=316s)** You know, I can kinda do this. It's doing the onion skinning, uh, and there, there's my GIF, right? And not surprising. I mean, you can add images to Cursor and stuff like that, and it, it just works really well.

**[05:29](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=329s)** Um, but the fun part is because, I'm gonna stop this, um, because this is back on the canvas, you can actually, um, annotate on top of the website and use that as the next prompt to kinda click this and kinda, kinda just generate the next one.

**[05:45](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=345s)** And I've done this already, but you can see that, yeah, sure enough, it made the button solid like I asked it to. And so using these drawing tools as a way of not only generating stuff, but annotating and, like, kinda iterating through these, uh, you can get some pretty, pretty wild results.

**[06:03](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=363s)** This came out at the end of 2023. It was, uh, one of the first kind of-

**[06:08](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=368s)** ... tools that let people that, um, couldn't program and couldn't create software to, to, to kind of do it, and it was, uh, it was pretty remarkable. So, like, this, this being the input, uh, leads to, um, you know, leads to an app.

**[06:23](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=383s)** But you might have seen there the, uh, that it, it just did a little flash of green. You know, there was a bug involved. So I just took a screenshot of the bug and, and sent it together with the, uh, the original source and said, "Hey, uh, can you, can you fix that particular bug?"

**[06:38](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=398s)** And, and yeah, it did. So it's, uh, it's pretty cool. The, um, if I don't crash my browser. Hey. All right, so that's Make Real. Uh, we also did this one called Draw Fast, which may or may not work.

**[06:50](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=410s)** I'm just gonna see if it does. This used a, uh, a thing called, like, latent consistency models. I think that's the name. Basically, like, uh, uh, create an image for me as fast as possible, and we will see if I can wake up the, uh, the server here.

**[07:07](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=427s)** Oh, hey, look. Hey, this normally doesn't work. Special. Uh, where you have a drawing, you have an image being created from the drawing, and I, as I change the drawing...

**[07:16](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=436s)** Oh, come on, do it. Uh, then the image is gonna, gonna change as well. Um, you can even take these things and flatten them like this, and now I can interact with the, um, the model, the images like this.

**[07:30](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=450s)** And, you know, let's say I'm gonna rotate it or, or maybe stretch it out really big. Uh, and

**[07:37](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=457s)** in, in, in good circumstances, this stuff works almost in real time. But you'll have to, you'll have to accept the, uh, well, uh, whatever. [laughs]

**[07:46](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=466s)** Uh, the, the one, one moment of, uh, of, of working as the best that we're gonna get. I'm gonna need to use two hands to do this. But no.

**[07:56](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=476s)** If I just make a whole bunch of people, will they...

**[07:59](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=479s)** Oh, 'cause they, they're running 'cause they're all sideways, right? I got it. Anyway, this is Draw Fast. Uh, but the one that I'm gonna talk about, uh, mainly is tldraw computer.

**[08:12](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=492s)** So this is how... Well, I'll just, I'll just do it. This is a kind of a graph full of these little, other little components. Uh, I am gonna say,

**[08:22](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=502s)** uh, AI engineer, um, MCP observability. I don't know, whatever. Uh, [laughs]

**[08:33](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=513s)** uh, conference. Uh, and I'm gonna draw a, a picture too of, like, maybe a, uh... I'll just do, like, a big, um, uh, top hat or something like that.

**[08:45](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=525s)** I don't know, whatever, with some playing cards in the, in the brim. Got it.

**[08:51](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=531s)** Write a short commercial is the instruction here. Uh, I'll even do please, uh,

**[08:58](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=538s)** and run it. Okay, so a couple of things are gonna happen all at once here. This graph is gonna execute. Right now, the instruction is creating a script for itself, and then it just executed the script.

**[09:07](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=547s)** Sorry, this goes fast. Wrote the text. Now it's generating speech. It's al- also generating an image based on this. Um, each one of these blocks accepts inputs and produces outputs.

**[09:19](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=559s)** So this image [laughs] is based on, uh, [laughs] our, our, our text, which was based on this, this instruction, which was based on these inputs. Uh, and then it's, it's, you know, creating speech right now.

**[09:32](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=572s)** Um, and that's gonna be whatever. The AI Engineer Conference is where innovation- You got it. And then I can, I can keep piping it on, and it'll, you know, but this time it'll make it sad and, and serious, and we create an image based on that, right?

**[09:48](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=588s)** So we-- It, this is cool. Um, the--

**[09:53](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=593s)** Each one of these things, like I said, has this script of, like, how should I use my inputs? What should I produce based on my inputs? So for this write a short commercial, it's something like, it's tiny.

**[10:04](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=604s)** I'll, I'll read it. Analyze inputs, looking for guidance on the product services style or other requirements for the commercial. Based on the inputs, write the text for a short commercial script.

**[10:12](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=612s)** Output the result, right? And it'll repeat those same instructions based on whatever I give it, and it'll, it'll pipe it out in the same sort of data that, uh, um, is acceptable as inputs by the next, next thing down the line.

**[10:28](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=628s)** Um, we did this in, uh, collaboration with Google. They, uh, came to me and said, "Hey, we have, uh, Gemini 2 coming out, and we wanna launch with a bunch of cool demos and a bunch of cool partners.

**[10:38](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=638s)** Um, do you wanna have, uh, you know, be a part of that?" I'm like, "Awesome. Does that mean we get early access to the, the new models?" You know, these, um, they had shown the, you know, using your phone and kinda like, you know, where did I leave my keys, and all that type, type of real-time stuff.

**[10:51](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=651s)** And they're like, "No." I'm like, "All right." I'm like, "Do I-- Anything?" "No, no, you gotta work with what you got." So, uh, cool. All right, we'll do that.

**[11:00](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=660s)** The, uh, and so we did. Um, you know, Gemini 1.5 was out. That's pretty cool. But also, Gemini Flash was out, and Flash was fast and pretty good and multimodal.

**[11:12](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=672s)** So that was the kind of the inspiration for this. As we worked on it more... That's, that's good. That's good. Sad and serious AI engineer conference. [laughs]

**[11:22](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=682s)** Um, yeah, it's good stuff. As we worked on this more, we, we realized that, like, you could, you could kind of do computer stuff with it. You could kind of like take a, uh, an instruction, say something like, like increment or like, I'll, I'll do this, like add up, uh, all your inputs,

**[11:41](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=701s)** and then you give it some inputs, uh, like, um, you know, whatever, uh, two,

**[11:48](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=708s)** and, uh, it's hard to do this, you know, 11, and it will come up with, uh, like you, like you kind of expect. It'll, it'll come up with, whatever, 13.

**[11:57](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=717s)** But the execution here is not being done in code. The execution is being done by a language model. Language models are capable of this kind of like nonlinear thinking.

**[12:07](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=727s)** Um, so if I gave it two and, uh, octopus, um, as the inputs and asked it to add that up-

**[12:15](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=735s)** Um, well, the octopus is not a number, but

**[12:19](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=739s)** if you forced me to, which we do in the prompt, uh, infer a number from whatever, you know, uh, maybe, maybe, maybe it's eight and, and eight and two should make 10, and there you go, right?

**[12:31](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=751s)** And, you know, if it, if it was a, uh, you know, a camera feed and it is me-- I'm gonna try and do this. Uh, hold on a second.

**[12:40](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=760s)** Um, four. You know. Like, is it gonna be 14?

**[12:49](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=769s)** Maybe. Yeah, there we go, right? So, like, it's, it's able to use... Thank you. Yeah. [laughs] [clapping]

**[12:59](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=779s)** And it's not-- it shouldn't be that, like, surprising, you know? It's, it's just, uh, you know, multimodal model, take a bunch of inputs, uh, produce outputs.

**[13:09](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=789s)** Um, we, we kind of went further with this. I'm gonna have to jump to... And by the way, the, the, the killer use case for this, if it's not immediately obvious, is turning your daughter's, uh, drawings and stuff into, uh, pictures and stories and piping them all around, right?

**[13:23](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=803s)** Uh, but the, um... Where is this one? This is a good one.

**[13:30](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=810s)** You can also do-- I was playing a lot of Factorio at the moment as, [chuckles] as well. Um, oh, no, this is the wrong one. Hang on. All the way down at the bottom.

**[13:40](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=820s)** Grab this one. And so, uh, the idea of having these, these machines that even include cycles and loops, and that'll just operate forever. Um, so in this one, it comes up with a random pop song,

**[13:54](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=834s)** adds it to a list, feeds it back in so it doesn't repeat.

**[13:58](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=838s)** Asks, "Is this song about love?" Uh, and then sorts it according to, you know, well, again, we're working with language models, so we have a Boolean value of yes, no, or maybe.

**[14:08](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=848s)** Um- [laughs] So we have... [laughs] And, and it, it feeds back around and it, it, it kind of pipes and I can just leave this forever just spending my, my, uh, the credits that Google gave me to, uh, to burn.

**[14:20](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=860s)** Um, and yeah, it-- this is, this is really fun. tldraw computer. It, it got pretty popular. Not, not necessarily as popular as the, uh, Make Real, but it was, uh, it's, it's pretty amazing what you can do, and it really rewards creativity, to put it lightly.

**[14:33](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=873s)** Um, I have seen people using this to, to do actual multi-stage prompting, um, you know, decision-making analysis. And you can imagine this being asynchronous and somewhere up in the cloud, and maybe that's, that's what we do next, where we say,

**[14:49](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=889s)** "Take this CSV of, uh, email addresses of people who've engaged with our product. Email them all. Get a response. Do sentiments analysis. If they like it, you know, do something next, uh, you know, so forth.

**[15:01](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=901s)** Wait for me, you know, text me and say, like, 'Should I really email this person again?' Maybe I say yes." So having a big, long, long-lived asynchronous process, um, that could be run in parallel, this would be a great, great interface for, for designing that.

**[15:16](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=916s)** And everyone seems to get this. Um, when we, when we [chuckles] originally, uh, did this, the creative prompt, the, the kind of the, the philosophy of this project before we-- uh, I went home and prototyped, it was like, I want a computer that works the way that I thought a computer worked before I knew how a computer works,

**[15:34](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=934s)** right? Where you would just have, like, I want this stuff, and I wanna do this to it, and then I wanna take the results and go over here. So that's, uh, that's tldraw computer.

**[15:43](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=943s)** Um, I wasn't gonna show teach, but I will show teach, uh, which is, uh, create a flowchart that begins with AI and ends with engineer. Incorporate existing shapes. Um, when you have a really cool hackable canvas, like an SDK for canvas with, like, a runtime API, um, it, it plays really, really well with other AI tools.

**[16:06](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=966s)** Um, and you can really quickly-- even though these models aren't, like, great at this, um, you can really get it to work with the canvas in a way that is, um,

**[16:19](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=979s)** kinda like a virtual collaborator. Like, you can kinda get it to do stuff. I mean, the demo that I always show and that I'll do really quick is the whole, like, you know, draw a cat.

**[16:30](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=990s)** Um, somewhere on this page is a uni- uh, a pelican riding a unicycle. But I, uh, [chuckles]

**[16:36](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=996s)** um... There's a lot of stupid drawings here. Uh, but yeah, draw a cat, and it'll draw a cat. But, you know, it's, it's doing this stuff not as a, as an image.

**[16:45](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=1005s)** It's not painting pixels in the way that, like, Midjourney would. It's, it's doing it as text. It's, like, kind of returning a structure that I can map into, to, to shapes on the canvas.

**[16:55](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=1015s)** And so, you know, I can, I can work with them myself. I can correct it. Um, and it can, it can work with my stuff as well. So if I do, like, uh, this, it's, like, orange, uh, and I say, uh, "Make the cat,

**[17:09](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=1029s)** the cat blow out the candle." I didn't tell it was, it was a candle, but, uh, let's see if it can do it. Um, I don't think cats can actually blow.

**[17:21](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=1041s)** But I don't know that for sure. Uh, [laughs]

**[17:25](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=1045s)** uh, this is using Claude as, as the back end. If you wanna know how this works, definitely catch me up afterwards. Um,

**[17:31](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=1051s)** yeah, right on. [laughs] [clapping] Hey, and we get smoke as well. That's wonderful, right? Uh, the, uh, tldraw, a lot of this stuff, and, and, in fact, I would say our, uh, our advantage over the bigger companies in this space is that, uh, shitty but amazing is definitely on brand for tldraw.

**[17:50](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=1070s)** Uh- [laughs] And yeah, if, if this seems like a good problem that you might wanna work on, definitely talk to me because we have some tools that make it easier.

**[17:59](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=1079s)** Um, people build all sorts of crazy stuff with tldraw. Um, this is, uh, Grant Kat's liquid, you know, uh, simulation that's using tldraw as, like, the, the geometric physical in- you know, like, control layer, I don't know, authoring layer on top of it.

**[18:15](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=1095s)** Um, companies build really cool stuff with tldraw, like Observables is built with tldraw now. It's, it's incredible. Um, I think we're only... It, it-- not even scratching the surface, uh, of what can be done with this paradigm and these tools.

**[18:31](https://www.youtube.com/watch?v=1C2TdPkj6aQ&t=1111s)** Please build something amazing. Uh, I got the canvas. We have the technology. So that's my talk. Uh, thank you very much. [clapping] [outro music]
