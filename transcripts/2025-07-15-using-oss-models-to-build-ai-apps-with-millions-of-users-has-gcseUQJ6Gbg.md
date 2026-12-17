---
title: "Using OSS models to build AI apps with millions of users — Hassan El Mghari"
video_id: "gcseUQJ6Gbg"
url: "https://www.youtube.com/watch?v=gcseUQJ6Gbg"
upload_date: "2025-07-15"
date_precision: "exact"
duration: "18:47"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4289
---

# Using OSS models to build AI apps with millions of users — Hassan El Mghari

[Watch on YouTube](https://www.youtube.com/watch?v=gcseUQJ6Gbg) · uploaded 2025-07-15 · 18:47 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/gcseUQJ6Gbg-using-oss-models-build-ai-apps-millions))

## Transcript

**[00:00](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=0s)** [upbeat music] Hello, everybody.

**[00:16](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=16s)** Thank you for, uh, coming. My name is Hassan. I'm super excited to be here today, uh, to talk to you about, uh, how to use open source models to build AI apps with millions of users.

**[00:27](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=27s)** Um, I've been building AI apps for, for several years now, and I just wanna come tell you a little bit about my journey, show off some of the apps, and then tell you about, uh, kinda my whole process, uh, of, of building these apps from idea to having the finished app and, uh, how I, uh, market them

**[00:43](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=43s)** as well, and then some, some, uh, a-advice overall. So I'll start off with some intros about who I am, Together AI, the company I work for, uh, why it's one of the best times to build right now, and then we'll get into demos.

**[00:54](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=54s)** Uh, I'll talk about my tech stack and architecture, and then I'll end with, uh, my process for building these apps and, uh, advice I have for other people, uh, building these apps.

**[01:04](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=64s)** So, um, I lead developer relations for an AI infra company called, uh, Together AI. But probably the most relevant part, uh, for this talk is the fact that I, I build a lot of these AI apps, and I've probably averaged one a month for the last four years.

**[01:18](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=78s)** Um, and I've been fortunate enough that some of them have done, uh, pretty well and, and have gotten, uh, a good amount of users and, and GitHub stars as well.

**[01:25](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=85s)** Everything I do also is open source, so I'm gonna show off some demos. Uh, but also you can check those out in your own time, and you can, uh, dig into the code, uh, as well.

**[01:35](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=95s)** Um, like I said, I, I lead developer relations for an AI cloud platform called Together AI. Um, we're a platform for open source models. We give you an inference API to be able to query, uh, really any open source models probably that are out there that, that are good.

**[01:49](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=109s)** Uh, so we have, uh, chat models like Qwen3. We have, uh, reasoning models like DeepSeek-R1. We have image models like the Flux Kontext model that came out recently.

**[01:57](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=117s)** Uh, we have vision models, audio models, uh, you know, uh, almost all modalities. We also let you, uh, run these models on dedicated instances, uh, or fine-tune them on your own data.

**[02:07](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=127s)** And, and we have a GPU cluster product as well, uh, if you want a training cluster.

**[02:12](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=132s)** Um, so before I get into the demos, I just wanna talk about the fact that it's, it's really a historic time right now for building, and I think this is because of two things.

**[02:21](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=141s)** Like one, I think the barrier for building has lowered dramatically with a lot of these AI tools, right? You can use Cursor and Windsurf with your IDE to autocomplete stuff.

**[02:31](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=151s)** You could use, uh, these AI builders like Bolt and v0 and, and Lovable to prototype apps really quickly. Uh, you can use chat apps to kind of brainstorm ideas or, or, um, go through the process of building an app.

**[02:43](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=163s)** You know, you can go to a chat app and say, uh, "I'm building a Swift app for the first time. Can you guide me through how to do it?"

**[02:48](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=168s)** Right? So I think, like, the, the barrier has lowered on one side. And on the other side, we're having these, like, groundbreaking models come out every single week that are enabling, um, completely-- en-enabling builders to, to build completely new things.

**[03:01](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=181s)** So it's like these incredible AI models are coming out that you can build with, and it's gotten a little bit easier. Um, so I, I, I just think it's, it's an incredible time to, to be building apps right now.

**[03:12](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=192s)** Um, I'm going to dig into a couple of demos. These are some of the apps I, I've built that I'll, I'll spend like thirty seconds [chuckles] on each one demo-demoing really quickly.

**[03:20](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=200s)** Uh, but one thing to, to, to note really quick is the fact that some of these apps have a couple thousand, uh, people that have used them, and then some of them [chuckles] have like a million plus.

**[03:27](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=207s)** And I think, like, uh, at, at a certain point it is a numbers game and you kinda have to try out a lot of different stuff, and, and I'll talk about kinda how, how I approach that.

**[03:35](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=215s)** Um, so we'll, uh, switch into some demos. So in the beginning when I was-- when I started building kind of a few years ago, um, I wouldn't know what to build.

**[03:43](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=223s)** So I'd go on Twitter, and I'd look up, you know, people that tweeted like, "Oh, I need an app to do this." And so here Samina said, uh, "Can someone build an AI app to help me pick some glasses?"

**[03:51](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=231s)** And I was like, "Sure, I got you," um, and, uh, you know, built this little, um, tool that takes a bunch of different requirements, uh, turns them into a query, and then actually, um, uses the Amazon API to find products that you can actually, you know, click on and, and buy.

**[04:09](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=249s)** Um, an-another one of these was, uh, one of my friends, Theo, tweeted out like, uh, you know, "I just want an AI app that writes my commit messages for me."

**[04:16](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=256s)** And, uh, my CTO at the time was like, "I love that idea." And, uh, so I just decided to build it. And, um, all it does is when you do git add, it takes the Git diff, it sends it to an a- to an AI model, and, uh, it writes a commit message for you, and it, and

**[04:27](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=267s)** it kind of, uh, shows it to you, and you can kind of accept it. So this was one of my first apps that I built that, that ended up doing really well and, uh, got, uh, I, I think it got about forty thousand people that have installed it and, and downloaded it, and it's also open source, and,

**[04:40](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=280s)** and I had, uh, a bunch of people contribute, which, which has, uh, been great. Um, another app I built was a, like, text-to-app builder. There's a bunch of these, um, where you can type in an app that you wanna build.

**[04:52](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=292s)** Here I'm gonna say, like, a quiz app about American history. And the way this works is it, it takes this prompt, it sends it to an AI model to come up with a project plan, and then it sends it to another model to actually, uh, write React code that, that we can show.

**[05:04](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=304s)** So, um, in, in a second this should populate, but, uh, uh, obviously also, also open source. Um, I've had about five million requests go through this app and about a million apps built, um, just through this.

**[05:16](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=316s)** Uh, a-and I have, uh, a little over a million people that have ended up, uh, using it. So this is an app, yeah, that, that kinda just generates images, uh, as, as you go through it and, um, also has about o-over a million people and, and has, uh, about forty-eight million images that were actually generated, uh, w-with

**[05:32](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=332s)** this app. And I have an app called Napkins where, uh, it, it takes a, uh, screenshot of an, uh... The idea is it takes a screenshot of a napkin.

**[05:40](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=340s)** The idea is, like, you draw a little web app on a napkin, it takes a screenshot of it, and it can actually, uh, uh, build it for you. Um, so yeah, that's, uh, that's another one of my apps.

**[05:50](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=350s)** That one has about forty thousand, uh, uh, users. I have another one that lets people kind of upload a resume and then builds them, like, a personal site like this, uh, for, for people to check out.

**[06:00](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=360s)** Uh, and, you know, there's, there's a bunch of others. Ones that visualize menus. Um, I built like an, an AI, uh, chat app, like a, a tutor app where you can, um, you know, put in a topic that you're interested in, like personal finance, and it can explain it in the level of like an elementary school, um,

**[06:15](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=375s)** uh, uh, person. Uh, and then some OCR stuff as well. So I'll get back to the slides. Um,

**[06:24](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=384s)** a lot of these apps have, uh, a very similar architecture that I end up using. And so this similar architecture starts with, uh, a user coming in and typing something or uploading an image usually.

**[06:36](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=396s)** So it's some sort of user input, right? And I take that, and I generally will send it to an AI model on, on Together AI. So it could be like an image-to-image app where I, I take an image, and I send it to an AI model to make another image and then show that to the user.

**[06:49](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=409s)** Um, so step two is I send it to an AI model. Step three, a lot of the time, is I, I store that, uh, image or, or that text in the database to be able to show it to the user.

**[06:57](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=417s)** And then step four is I just show it to the user. Um, so it's a, a very, very simple architecture. A lot of the time, there's one single API call happening.

**[07:05](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=425s)** You know? The user does something, I send one API call to an AI model, I get the response back, and I show it to the user. Um, and I think it's this simplicity that, uh, is, is really, really important both for moving very quickly, um, but also for validating these ideas.

**[07:20](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=440s)** You know, the more simple you can drill down an idea, the, the, the faster you can kinda build. And then this is my tech stack, uh, that I usually use.

**[07:26](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=446s)** I use Together AI for all of my AI models. I use Next.js and TypeScript as my, like, full stack framework, uh, for building things. I use Neon as a, uh, as my database.

**[07:36](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=456s)** It's, uh, just like a really good serverless Postgres host. I use Clerk for authentication. Uh, I use Prisma as a way to talk to my database in TypeScript. Uh, I use shadcn and Tailwind for, for styling, S3 for uploading images, Plausible for, uh, website analytics, and I kind of, uh, showed you guys this, uh, in, in a

**[07:54](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=474s)** couple different places. Uh, so it's cool that I can see the number of unique visitors. I can also see where they're coming from and what countries and what device they're using it on.

**[08:02](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=482s)** Uh, and one thing I always get very, um, uh, surprised by is the fact that a lot of people use most of my apps on, on mobile. So, like, it just goes to show that the, like, mobile experience is really, really important.

**[08:12](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=492s)** Um, so Plausible for website analytics, Helicone for LLM analytics, so I can dig into my LLM requests and, like, troubleshoot things, and then Vercel for, uh, for hosting, uh, these apps.

**[08:24](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=504s)** Cool. So I'm going to talk about my process for building these apps. And, and a question I get a lot is like, "How do you come up with these ideas?"

**[08:32](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=512s)** Uh, and, and I think, like, the, the biggest thing I did for ideas that, that helped me out was just to keep a l- a list of running ideas.

**[08:41](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=521s)** Um, I think we all get great ideas at random times, and most of us don't write them down, and I think, like, uh, that makes a lot of the difference.

**[08:49](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=529s)** And so I think keeping this list of ideas, uh, trying to write down any time you see an interesting idea or see an interesting product and you say, "Oh, wow, that's actually really cool.

**[08:56](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=536s)** Maybe I can use, uh, a similar methodology to... a- and apply it to something else." Um, so ideation is like, uh, a, a big thing and, uh, the list of ideas I have, I usually always have this short list of like the top five.

**[09:08](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=548s)** And so I-- like, I know right now kinda the top five apps I wanna build next. Um, and then if anything kind of drops in between, then I'll, I'll build it.

**[09:17](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=557s)** You know, if a new image model comes out next week that's like really, really incredible and open source, um, I'm probably gonna be scrambling to build an app with, with that.

**[09:24](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=564s)** Uh, naming is another big one. You know, you want a short, memorable name. I-- y- you know, you can use AI tools like DomainsGPT to kind of, uh, check names that also have the domain name available, uh, to, to use them.

**[09:35](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=575s)** Uh, number three is design. You know, thinking through how the app will work. Like, you know, I'm gonna have a landing page, and the user's gonna click, like, Enter, and then enter-- get this page where they upload something, and then they see an image.

**[09:44](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=584s)** You know? And so it's like these two screens, and, uh, you can either kinda sketch it out on a piece of paper, you can use Figma, uh, or you can use a lot of these prototyping tools, uh, to, to try to help you think through, uh, what, what the app is.

**[09:56](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=596s)** Uh, and then I go about building the actual app, so trying to make the simplest possible working version of a specific app. Um, and like I said, I, I always try to shoot for like one API endpoint.

**[10:08](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=608s)** You know, like one-- like just very, very simple. Um, step five is like, you know, I have a working prototype now. I, I start to think through, uh, authentication and limits of like, okay, like how expensive, uh, is this?

**[10:19](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=619s)** Like, how many, um, how many uses, uses do I wanna give each person per day? Do I wanna, wanna add authentication? Do I wanna add bring your own API key?

**[10:28](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=628s)** Uh, so it really just depends on, on the app and the AI model that I'm using. Uh, and then step six is usually kinda prepping for the launch, getting a nice OG image, getting a domain, adding analytics, uh, writing a nice README 'cause like I said, uh, uh, everything I kinda do is open source, so I also

**[10:41](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=641s)** wanna make sure the code is, is really easy to use and, and really easy to, uh, to clone. Um, and then the last step is actually launching. And so I usually use LinkedIn or X to, to launch and, uh, you know, kind of, uh, just see what people say a-at that point.

**[10:59](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=659s)** Cool. Final section, uh, and then I think we'll get into some Q&A. We have a little bit more time 'cause the demos didn't work. Um, so advice for building apps.

**[11:07](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=667s)** I have these like seven tips that I'm gonna go through. Uh, one is thinking of an idea that excites you but is very, very simple, uh, that you should be able to describe to anyone in five words, right?

**[11:17](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=677s)** Like BlinkShot, generate real-time images. LlamaCoder, go from some text to an app, right? Like, uh, and I think this is one of the biggest mistakes people use is they try to, they try to think like, "Okay, you know what?

**[11:27](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=687s)** I like, I wanna build this, like, personal CRM software that has this dashboard that will email me every week and do this and that," and, you know, they come up with this like grandiose version and spend like six months building it, and then they realize, "Oh, wow, it's like, it's, it's, um, this isn't, this wasn't the right

**[11:41](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=701s)** thing to build," or, um, "This is just like really hard and nobody cares about it now." And so it, it's all about, uh, thinking of an idea that excites you but is also, uh, really, really simple.

**[11:51](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=711s)** Number two, and this is very underrated, is making sure the UI looks good. A lot of the apps I showed you are AI apps, but I actually spend 80% of the time on the UI for most of my apps.

**[12:02](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=722s)** Um, and that should tell you, like, how, how important this thing is. I, I've like... The first few apps I built kind of looked really, really bad, and that was a big part of why nobody kinda used them.

**[12:11](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=731s)** And I've started learning that even if you take a really simple idea or something that's like so simple, like summarizing a PDF, right? You can go to ChatGPT and summarize a PDF right now, but I, I built a PDF summary app, and I spent a lot of time making it look really, really, really good, and, and then

**[12:25](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=745s)** I had tens of thousands of people that, that ended up using it. Um, so it's all about making it look really good, making it really easy to use, uh, and making it really, really straightforward.

**[12:34](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=754s)** Um, the third tip is just keeping the app simple. I talked about this a bunch, but, uh, most of my apps have only one or two API calls. Um, tip number four is trying to incorporate the latest AI models.

**[12:45](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=765s)** A lot of these apps, um, that, that I showed you have, like, used some of the latest AI models. Like BlinkShot real-time image generation app, um, that used, uh, a model called Flux Schnell, and I, and I launched this app, I think, two days after this model came out.

**[13:00](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=780s)** Um, and so it was one of the first apps that leveraged kinda this new technology or this new really, really fast model that was good. Um, and so doing that kind of increases, uh, the potential for, uh, virality.

**[13:12](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=792s)** Uh, tip five is launching early and then iterating. Um, for a lot of these apps, like still to this day, you know, like 40 apps later, I still have no idea what will do really, really well versus what won't.

**[13:22](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=802s)** Um, and the only way to de-risk this is to simplify your project, to launch early, and then if nobody really cares about it or not a lot of people use it, then at least, you know, you didn't spend six months building, you spent a week building, and you can kinda move on to another idea.

**[13:36](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=816s)** Cool. Uh, another tip that I, that I've kind of done is trying to make it free and open source, um, so folks can kinda learn from you and are, are also very incentivized to share it.

**[13:45](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=825s)** Um, and so, uh, th- th- this is something that, that's worked well, uh, for me.

**[13:50](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=830s)** And then the last tip I have is, uh, just keep shipping. Um, a lot of AI apps, like I said, don't do very well. It's a numbers game. You have to kind of keep building and building and building, and the more you build, the more you realize, you know, kinda what resonates and what doesn't.

**[14:03](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=843s)** The faster you get at building, uh, and the better you get at, like, picking, picking ideas. So, um, a, a lot of it just comes down to, you know, putting in the hours, building a lot of stuff, and then, uh, seeing what happens.

**[14:16](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=856s)** And that's all I have. We actually have five minutes for Q&A if anybody has any questions. Um, and yeah, I think you can line up at these, uh, podiums, and we can, uh, take a few questions, but just, uh, before that, uh, you can find me on Twitter [REDACTED:username] or, uh, my email [REDACTED:email_address].

**[14:34](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=874s)** Uh, we also have a Together AI booth here at S25. Um, I'll be there, uh, for a few hours after, after the talk, so, uh, come and talk to us.

**[14:42](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=882s)** Yes.

**[14:42](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=882s)** Okay. Thanks for sharing. I'll pull this on. Uh, yeah, I'll just yell.

**[14:48](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=888s)** Great.

**[14:48](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=888s)** Uh, oh, it's on. Okay. Uh, thanks for sharing. This is great. Uh, I'm just curious. Uh, you have a lot of traction success, more than many most YC startups.

**[14:56](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=896s)** Why don't, why don't you just start a company? It, it seems like the perfect formula. I'm just really curious.

**[15:00](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=900s)** Yeah. Um, that's a good question. I mean, a part of it is I, I really enjoy, um, I really enjoy teaching, and a lot of these apps, like I can...

**[15:08](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=908s)** A, a lot of these apps, first of all, do well because they're free and open source, right? And so because I'm, I'm strictly not trying to monetize them, I'm, I'm strictly, like, trying to make them free, and I get companies to kinda sponsor it and, and, uh, and, and keep it open source.

**[15:21](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=921s)** Um, so I just kind of enjoy doing that and launching these apps, and I, I will also, like, make videos and blog posts about different things. Uh, but yeah, maybe eventually I'll, I'll come out with an idea that I really, really love working on and, uh, and, and do that.

**[15:34](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=934s)** But, um, for now, it's just been really fun getting to build a lot of the stuff and experiment.

**[15:37](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=937s)** Well, if you ever do start a startup, let me know. I'll, I'll angel invest. [laughs] [laughs]

**[15:41](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=941s)** Thank you. Yes.

**[15:45](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=945s)** So what are some common trends with ideas that maybe you thought were good but didn't resonate with people and the reverse? Where have the surprises been?

**[15:53](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=953s)** Yeah, that's a really good question. Um, where have the surprises been? It's, it's been a little bit random, honestly. Um, I think,

**[16:03](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=963s)** I, I think one insight I got is, like, building apps where people can very easily share what they create tend to do way, way better. Um, and so now I try to think about that, like building in that viral loop into my apps on, like, if you can generate an image, I wanna make it really easy to

**[16:18](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=978s)** share that image or, and share it in with, like, a really nice OG image. Um, and so that's one insight I've had is like, you know, apps that have that viral loop of, of like, oh, this is really cool, and I can share this with a friend, and they can go on it and try it out, and

**[16:30](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=990s)** they can go on it. Um, and so that, that's something that I've incorporated a little bit more. Yeah.

**[16:36](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=996s)** Yes.

**[16:37](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=997s)** I love that you're making all of this, like, you know, it's all free so far. It's not monetized. But how are you paying for, like, all the compute and the model calls yourself?

**[16:44](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=1004s)** Like, are you funding this?

**[16:45](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=1005s)** Yeah, great question. So, um, first off, you know, I, I work at Together AI. We sponsor all of the compute in terms of the AI models. Uh, but then I'll also partner with other AI companies, like Neon gives me a free database to use their database and, and, like, you know, all, like Clerk gives me a free

**[17:00](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=1020s)** account for authentication. And, uh, uh, and the reason for that is 'cause it's, it's, it's all open source. So it's, it's in their best interest to be in that open source project and, and to, for, for people to use it.

**[17:09](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=1029s)** Um, and so that, that's also, uh, like a good piece of feedback I have for people is like, if you wanna just tinker with apps and build them, a lot of people are like, "Oh, but I, I can't launch an app because AI models are too expensive," or, "This thing's too expensive."

**[17:20](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=1040s)** Um, more often than not, if you launch something and you reach out to these companies and you say, "Hey, like I'm building this, this open source app, can you please give me some credits?"

**[17:28](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=1048s)** More often than not, they will. Uh, and so that's generally how I do it.

**[17:31](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=1051s)** Awesome. Thank you.

**[17:31](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=1051s)** Yeah. Yes.

**[17:33](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=1053s)** Yeah. Um, I mean, thank you for this talk. It was, it was really great. Um, I just had a question because you talk about how frequently you build these apps, like every, every week you said for, for a decent amount of time.

**[17:44](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=1064s)** Um, and you also talked about, you know, using the latest and greatest in AI models. With them changing so quick and with you having so many apps out there, do you ever struggle with, like, going back through and, and, like, changing the models that you've used for some of these apps, and, and how do you deal with

**[17:59](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=1079s)** that?

**[18:00](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=1080s)** Yeah, it's a great question. Um, I, I, I think, like, a really cool, um, a really cool thing is the fact that you can do that. You can just build an app with an AI model, and then a better AI model comes out three months later, and you can go, and a lot of the time it's like

**[18:13](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=1093s)** a one-line change of like, "Let me update this model," and the app just gets way better, or it just unlocks new things. Uh, and so that's something I do frequently, where I'll, I'll go back and I'll, like, even, like, relaunch an existing app with a new AI model or add a, a, a tiny feature to it.

**[18:27](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=1107s)** Um, and so, um, yeah, I, I think that's kinda the superpower of, like, building with AI is the fact that you can just kinda replace these AI models.

**[18:34](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=1114s)** Thank you.

**[18:34](https://www.youtube.com/watch?v=gcseUQJ6Gbg&t=1114s)** Yeah. All right. Awesome. Thank you all so much for coming. Appreciate it. [applauds] [upbeat music]
