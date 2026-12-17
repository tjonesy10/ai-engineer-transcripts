---
title: "The New Application Layer - Malte Ubl, CTO Vercel"
video_id: "XKup1pj-34M"
url: "https://www.youtube.com/watch?v=XKup1pj-34M"
upload_date: "2026-04-20"
date_precision: "exact"
duration: "18:52"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3251
---

# The New Application Layer - Malte Ubl, CTO Vercel

[Watch on YouTube](https://www.youtube.com/watch?v=XKup1pj-34M) · uploaded 2026-04-20 · 18:52 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/XKup1pj-34M-new-application-layer))

## Transcript

**[00:00](https://www.youtube.com/watch?v=XKup1pj-34M&t=0s)** [upbeat music] Our first speaker draws on over 25 years of software engineering experience.

**[00:22](https://www.youtube.com/watch?v=XKup1pj-34M&t=22s)** From his time at Google and now Vercel, he will explore what it means to build infrastructure and applications in a world where agents are both the builders and users of software.

**[00:35](https://www.youtube.com/watch?v=XKup1pj-34M&t=35s)** Please join me in welcoming to the stage the CTO of Vercel, Malte Ubl. [upbeat music] [audience applauding]

**[00:50](https://www.youtube.com/watch?v=XKup1pj-34M&t=50s)** Good morning, everyone. This is awesome. I'm so glad to be here. Welcome to the first ever AI engineer conference in Europe. Um, my name is Malte, and I'm the CTO of Vercel.

**[01:02](https://www.youtube.com/watch?v=XKup1pj-34M&t=62s)** Now, this is not... You know, usually I give technical talks, but I thought because I'm currently going first, that I need to give a proper keynote. But I did want to feature what I call my vibe coding, uh, stack.

**[01:14](https://www.youtube.com/watch?v=XKup1pj-34M&t=74s)** Uh, I've been hacking on a thing called Chat SDK, which is a way to hook your agents to whatever, like Slack, Telegram, WhatsApp, chat app, you know, you like.

**[01:24](https://www.youtube.com/watch?v=XKup1pj-34M&t=84s)** And I've been working on just-bash, which is a Bash interpreter written in TypeScript that gives you something like a sandbox with zip nanosecond startup time, um, for your agents because they love Bash.

**[01:37](https://www.youtube.com/watch?v=XKup1pj-34M&t=97s)** All right. One thing I wanted to mention is that the reason why I'm so excited to be here is that I used to run a little conference in Berlin called JSConf EU.

**[01:47](https://www.youtube.com/watch?v=XKup1pj-34M&t=107s)** And I feel I... Once in my life, I had completely impeccable timing because it was the summer of 2019, and we decided after 10 years it was enough, and we went out with a bang.

**[01:59](https://www.youtube.com/watch?v=XKup1pj-34M&t=119s)** And the reason why this was such great timing was that there just wouldn't have been a conference one year later because of COVID. But also, when we decided that we would, you know, step away, we were hoping that someone else would take the reins, and again, that did not happen because of COVID.

**[02:17](https://www.youtube.com/watch?v=XKup1pj-34M&t=137s)** So it's now been more than half a decade, and I'm very excited that things are finally starting up again.

**[02:23](https://www.youtube.com/watch?v=XKup1pj-34M&t=143s)** But it was also clear that it wasn't going to be like a web development conference that would really bring the tech community in Europe back together in 2026, right?

**[02:32](https://www.youtube.com/watch?v=XKup1pj-34M&t=152s)** In many ways, I think AI engineering is the legitimate successor to web development as a really mainstream discipline of engineering that will shape the next decade of software development as, you know, software eng- engineering itself faces an unprecedented disruption.

**[02:50](https://www.youtube.com/watch?v=XKup1pj-34M&t=170s)** So you're definitely in the right place today, and it's more important than ever to come together as a community and reflect on both our profession as software engineers and AI engineers.

**[03:01](https://www.youtube.com/watch?v=XKup1pj-34M&t=181s)** And that's because we're facing a disruption of both how we build, which is with AI, and what we build, which is AI and agents.

**[03:11](https://www.youtube.com/watch?v=XKup1pj-34M&t=191s)** And of course, disruption can sometimes lead to anxiety. In fact, I really actually very often get asked, "Hey, Malte, is there still a place for engineers in the future?

**[03:22](https://www.youtube.com/watch?v=XKup1pj-34M&t=202s)** And what about that next generation of engineers?"

**[03:26](https://www.youtube.com/watch?v=XKup1pj-34M&t=206s)** And I couldn't be more convinced that the answer is yes.

**[03:30](https://www.youtube.com/watch?v=XKup1pj-34M&t=210s)** I often give this example of like envision me doing a TikTok video. They mentioned in the intro that I have 25 years of experience, which is actually substantial understatement.

**[03:39](https://www.youtube.com/watch?v=XKup1pj-34M&t=219s)** And so I would not be good at a TikTok video. I should not be recording TikTok videos because I didn't grow up with this, right? And in a very similar way, the next generation of junior engineers are just gonna be so much better at this discipline because they get molded in the AI world, just like all of

**[03:55](https://www.youtube.com/watch?v=XKup1pj-34M&t=235s)** you are. But it's not only the kids that are gonna be all right. We'll all be fine, and this is why. One of our main thesis is that agents are a new kind of software.

**[04:09](https://www.youtube.com/watch?v=XKup1pj-34M&t=249s)** Because there was always all this stuff we wanted to automate, but not all of it was economically viable to do with traditional software, but it is with agents. And what that means is there will be just so much more software in the future.

**[04:23](https://www.youtube.com/watch?v=XKup1pj-34M&t=263s)** Indulge me with a Venn diagram. Um, maybe the circle should be bigger because the circle represents all software that should exist. Imagine all software that should exist. The problem was that we couldn't write all of it because it was too expensive using traditional methods.

**[04:42](https://www.youtube.com/watch?v=XKup1pj-34M&t=282s)** Like you can envision like all these things where like you have all this if statements, you have all this like knowledge about the c- the business. Like you have to figure it all out.

**[04:49](https://www.youtube.com/watch?v=XKup1pj-34M&t=289s)** You have to hard code into the application. So much of this software you just would never write because it would be obviously, uh, too expensive.

**[04:58](https://www.youtube.com/watch?v=XKup1pj-34M&t=298s)** But now with agents, that part of software becomes economically viable. I can build it now, um, with not that much e- much effort, right? And that means that with AI agents, essentially all the software, maybe not all of it, we'll find more in the future, but like that circle gets filled out, right?

**[05:17](https://www.youtube.com/watch?v=XKup1pj-34M&t=317s)** All of this stuff that should be automatable is automatable. There, there's gonna be so much more software out there.

**[05:24](https://www.youtube.com/watch?v=XKup1pj-34M&t=324s)** And in a similar line, more and more companies when they ask that question whether they should buy some software like a SaaS product or make some software themselves, they're answering that with the make side, right?

**[05:38](https://www.youtube.com/watch?v=XKup1pj-34M&t=338s)** Over in Silicon Valley where I live today, we are talking a lot about the SaaS apocalypse, I think is what it's called, right? People like make their own stuff, and they don't buy the SaaS software anymore.

**[05:51](https://www.youtube.com/watch?v=XKup1pj-34M&t=351s)** I actually think the SaaS companies will be all right. You know, don't worry about them. But as engineers ourselves,

**[05:59](https://www.youtube.com/watch?v=XKup1pj-34M&t=359s)** more companies making more software, again, leads to us having more work even if it's faster.

**[06:06](https://www.youtube.com/watch?v=XKup1pj-34M&t=366s)** And in fact, the way I've been kind of framing this for a while is that we are speed running what's really an experiment in economics of how elastic the software market is.

**[06:17](https://www.youtube.com/watch?v=XKup1pj-34M&t=377s)** The thesis being that the cheaper it is to make software, the more software we're going to make, right?

**[06:24](https://www.youtube.com/watch?v=XKup1pj-34M&t=384s)** And as a consequence, what's actually happening is the demand for software engineers is going up. Now, we don't know, like, you know, like, there's gonna be an S-curve, you know?

**[06:36](https://www.youtube.com/watch?v=XKup1pj-34M&t=396s)** But there's no signs of, of, of us reaching the S-curve. In fact, because we're getting better at agents, et cetera, there's so much leeway in the future, um, I think we'll be all right.

**[06:47](https://www.youtube.com/watch?v=XKup1pj-34M&t=407s)** So as AI engineers, it's our job to build that next application layer.

**[06:53](https://www.youtube.com/watch?v=XKup1pj-34M&t=413s)** And of course, what that actually means is building agents, right?

**[06:58](https://www.youtube.com/watch?v=XKup1pj-34M&t=418s)** I wanted to spend some time talking to-- talking about archetypes of agents that I'm seeing actually being built today, actually being effective, actually something you can do today without, you know, having to make major changes.

**[07:10](https://www.youtube.com/watch?v=XKup1pj-34M&t=430s)** I think we're all a little bit drunk on the coding agents because they're so great, right? They work so well, and it seems so obvious that you can translate that to all other domains, and, and sometimes these things don't go so well, right?

**[07:23](https://www.youtube.com/watch?v=XKup1pj-34M&t=443s)** But the thing is that we don't really have to be doing the most advanced agents you could possibly imagine. That there's just so much low-hanging fruit to be, to be, be done where you can really, really help companies save them millions or billions of dollars without actually, you know, making these massive changes of processes that in practice

**[07:41](https://www.youtube.com/watch?v=XKup1pj-34M&t=461s)** will always take a long time, fail often, et cetera.

**[07:45](https://www.youtube.com/watch?v=XKup1pj-34M&t=465s)** So this is what I'm actually seeing in the wild. The first part, when you think about what agents you can build, is people think, "Well, agents? That rings a bell.

**[07:54](https://www.youtube.com/watch?v=XKup1pj-34M&t=474s)** I have a team of support agents. Maybe I can automate part of that," right? And that's also where kind of the first generation of what we call s- agent as a service, you can make that acronym in, in your head, um, startups are, are shipping, right?

**[08:10](https://www.youtube.com/watch?v=XKup1pj-34M&t=490s)** Like, you know, the, the Sierras and Decagons of this world. Um, but more generally, I think it's worth asking yourself, in your business,

**[08:18](https://www.youtube.com/watch?v=XKup1pj-34M&t=498s)** is there a job where it would be quite transformative if, if that, you know, we went from a nine-to-five thing 'cause, you know, people need to sleep, and I can actually do twenty-four/seven because agents don't need to sleep, right?

**[08:30](https://www.youtube.com/watch?v=XKup1pj-34M&t=510s)** And I think there's, there's many places for that.

**[08:33](https://www.youtube.com/watch?v=XKup1pj-34M&t=513s)** The next one is probably actually even more important. Um, I call it, call it compress the research. Because every business has a certain type of business process that in a very abstract fashion has the following shape.

**[08:46](https://www.youtube.com/watch?v=XKup1pj-34M&t=526s)** There's some business event, and you have to do some research, and then you make a human decision, right? And you can just build an agent that does the research phase automatically, and that's all you do.

**[08:59](https://www.youtube.com/watch?v=XKup1pj-34M&t=539s)** That's all you ship, right? And the important part why this is, like, such an easy thing to ship is because the process is still the same. There's still that business event, there's another research,

**[09:09](https://www.youtube.com/watch?v=XKup1pj-34M&t=549s)** and there's a human decision. The research goes faster, and, you know, maybe it goes from something that took a human thirty minutes. Now they can do the same thing in five minutes, and if you run that process a hundred thousand times a year, you just save the company a wh-whole lot of money.

**[09:23](https://www.youtube.com/watch?v=XKup1pj-34M&t=563s)** But you didn't increase the risk profile, and you didn't have to change the process.

**[09:27](https://www.youtube.com/watch?v=XKup1pj-34M&t=567s)** At Vercel, we actually have, like, at least two agents of this shape. When you go to vercel.com and you hit the Contact Sales button,

**[09:35](https://www.youtube.com/watch?v=XKup1pj-34M&t=575s)** that message actually goes to an agent, right? And I hear about seventy-five percent of the time that agent says, "Well, actually, they just wanted support," and hand it over to the, the support team.

**[09:46](https://www.youtube.com/watch?v=XKup1pj-34M&t=586s)** But then in the other case, it will go, "Oh, that's interesting. Um, let me check out their LinkedIn. Let me google the company. Let me figure out the-- how large they are.

**[09:54](https://www.youtube.com/watch?v=XKup1pj-34M&t=594s)** Let me route it to the right person," right? And then there's a human eventually taking a look that it makes sense, but that obviously was something that took maybe a person fifteen minutes before, and now they don't have to do it anymore.

**[10:07](https://www.youtube.com/watch?v=XKup1pj-34M&t=607s)** And another example is exact- the same process. If you sent us a re- abuse report,

**[10:13](https://www.youtube.com/watch?v=XKup1pj-34M&t=613s)** again, there's an agent taking a look. Is that website abusive? What, what should we do, right? Still, obviously, the decision in the end should be done by, by the actual professional, but they don't have to, like, do all this research themself anymore.

**[10:29](https://www.youtube.com/watch?v=XKup1pj-34M&t=629s)** Next is what I think is probably the most magical thing that you can do in any company today,

**[10:36](https://www.youtube.com/watch?v=XKup1pj-34M&t=636s)** which is to surface information that already exists.

**[10:40](https://www.youtube.com/watch?v=XKup1pj-34M&t=640s)** It's extremely common that there's information somewhere in the company, right? But for all intents and purposes, you cannot practically use it.

**[10:52](https://www.youtube.com/watch?v=XKup1pj-34M&t=652s)** Take, for example, everyone, y- you all engineers, you have issue trackers, right? So

**[10:59](https://www.youtube.com/watch?v=XKup1pj-34M&t=659s)** is it up to date? Probably not all the time, right? Could it be up to date? Like, does the information exist? Did you Slack it? Did you have a Granola recording that technically contains the information that could update your issue tracker?

**[11:12](https://www.youtube.com/watch?v=XKup1pj-34M&t=672s)** Yes, right? Like, probably yes. And so you can, you know, build an agent that does this for your company, right? Whenever you have, like, a manager saying, "Well, give me a last-- list of updates," right?

**[11:24](https://www.youtube.com/watch?v=XKup1pj-34M&t=684s)** Why don't they already have the updates, right? Why doesn't an agent have already kind of done that research already? Um, so again, this just makes-- takes advantage of existing information, which is so powerful.

**[11:36](https://www.youtube.com/watch?v=XKup1pj-34M&t=696s)** And finally, for the last big category, um,

**[11:40](https://www.youtube.com/watch?v=XKup1pj-34M&t=700s)** there's a magical question that you can do to figure out agents you should build in your company, which is to ask folks, "What do you hate most about your job?"

**[11:50](https://www.youtube.com/watch?v=XKup1pj-34M&t=710s)** And I actually have a case study about this in-- at Vercel. So we actually did build our own in-house support agent, and it has what's called a ninety percent deflection rate.

**[11:58](https://www.youtube.com/watch?v=XKup1pj-34M&t=718s)** So ninety percent of the time it just helps the person in real time rather than going down somewhere else. And what happened? This job satisfaction rate on our support team exploded.

**[12:10](https://www.youtube.com/watch?v=XKup1pj-34M&t=730s)** Why? Because they no longer have to do the boring stuff, right? "Oh, my credit card got rejected," blah, blah, blah, right? Now they get to actually go and figure out these actually interesting cases, actually help people who really need help, rather than doing all the toil, right?

**[12:25](https://www.youtube.com/watch?v=XKup1pj-34M&t=745s)** So that's, like, I think eliminating boring work is a very noble mission that we should all kind of strive to do for the companies that we work for.

**[12:37](https://www.youtube.com/watch?v=XKup1pj-34M&t=757s)** Cool. So clearly that new application layer are agents, but we also have to shift, uh... we have to consider another shift, that the software itself is going to be used by agents now, right?

**[12:49](https://www.youtube.com/watch?v=XKup1pj-34M&t=769s)** And, you know, I work in software development, developer tools, et cetera, and I think we're kind of ahead of the game here, speed running that transformation. Um, what I will share, though, is that, you know, on our own web properties, humans are actually now in the minority.

**[13:08](https://www.youtube.com/watch?v=XKup1pj-34M&t=788s)** So in the last seven days, and we have not shared this before, over sixty percent of page views on vercel.com were AI agents. In a similar way, we're seeing the way you use our platform going from people clicking around in the dashboard to, uh, usage shifting to our API and CLI.

**[13:26](https://www.youtube.com/watch?v=XKup1pj-34M&t=806s)** So whenever I now, you know, have someone proposing a feature to me and they show me, like, a UI, I'm like, "Guys, what's the CLI? Like, how do you-- How do I automate this?

**[13:35](https://www.youtube.com/watch?v=XKup1pj-34M&t=815s)** How do, how does an agent use this?" You know? You know, UI is now something that's so cheap.

**[13:42](https://www.youtube.com/watch?v=XKup1pj-34M&t=822s)** The other thing that we're observing is that kind of the relationship changes between software development, software developers and infrastructure, right? If I didn't write the code myself, I also don't have maybe as strong feelings about how that stuff runs in production, right?

**[13:57](https://www.youtube.com/watch?v=XKup1pj-34M&t=837s)** And so for a company like us, it's really important that we shift how we deploy infrastructure to a model where most of the software was written by agents and, you know, has to just run, and people, like, expect it to run just like they prompted the agent to do the work.

**[14:13](https://www.youtube.com/watch?v=XKup1pj-34M&t=853s)** And finally, and nobody here obviously is surprised about this, the applications themselves are, you know, they're agents now, and that requires us to have different infrastructure available, right? Everyone's now shipping sandboxes.

**[14:26](https://www.youtube.com/watch?v=XKup1pj-34M&t=866s)** I think it's almost a meme. Um, I was mentioning earlier that I created this thing called just-bash, and I'm really interested in kind of this innovation of how you can give an agent a computer maybe without giving them a computer.

**[14:38](https://www.youtube.com/watch?v=XKup1pj-34M&t=878s)** There's lots of interesting stuff there in the market, um, and I'm, I'm sure this conference is gonna have lots of stuff there as well.

**[14:46](https://www.youtube.com/watch?v=XKup1pj-34M&t=886s)** And then also more broadly, again, it was mentioned, [laughs] I've been here for, for a while, like, we're, we're, like, marching head-on into a security nightmare. It almost feels like a little bit like nineteen ninety-nine, where really everything can be hacked, right?

**[14:58](https://www.youtube.com/watch?v=XKup1pj-34M&t=898s)** And we just didn't know how to make something secure. Um, I think we'll have a rude awakening, but what that really means is that we have to be open-minded for, for how to change things.

**[15:10](https://www.youtube.com/watch?v=XKup1pj-34M&t=910s)** Uh, I will give one example. Um, I think almost all currently popular agent harnesses have fundamentally the wrong architecture, and that is that they combine where the harness runs with where the code that it runs, uh, that it generates runs, right?

**[15:25](https://www.youtube.com/watch?v=XKup1pj-34M&t=925s)** Um, as of actually yesterday, I, I did see that Anthropic dis- agrees with that thesis 'cause they, they, um, on their new agent product, they do have that separation, and it's really, really key.

**[15:36](https://www.youtube.com/watch?v=XKup1pj-34M&t=936s)** And that's really just also a point that, that these are all solvable problems, but my ma- main message today is that we are still in the very early innings, and we have to be prepared to be open-minded about, like, paradigm shift happening in the future, right?

**[15:48](https://www.youtube.com/watch?v=XKup1pj-34M&t=948s)** We just had the paradigm shift of agents being kind of these, like, very general sandbox-using things. In the future, we will see more of those paradigm shifts.

**[15:59](https://www.youtube.com/watch?v=XKup1pj-34M&t=959s)** Cool. Um, last point I wanted to make is that this new application layer that we're building can thrive independent of the models, right? 'Cause sometimes model X is better, sometimes model Y is better, but we are, as AI engineers, building a stable layer on top.

**[16:17](https://www.youtube.com/watch?v=XKup1pj-34M&t=977s)** And one of the very interesting consequences is that we don't have to work at a model lab to m- drive AI innovation. In fact, and I think this is almost like a narrative violation, Europe is the leader in AI engineering innovation, right?

**[16:33](https://www.youtube.com/watch?v=XKup1pj-34M&t=993s)** Um, our own AI SDK, which Vercel makes, it gets now over ten million downloads a week, and it's led by Lars Grammel, who lives in Berlin, right? Um, he's working on this.

**[16:44](https://www.youtube.com/watch?v=XKup1pj-34M&t=1004s)** Then there's obviously Pi, the coding agent, um, made in Austria. You'll be hearing from Mario about it tomorrow. And of course, probably some of you have heard of it, there's a little thing called OpenClaw, um, and Peter will be on stage here in an hour.

**[16:58](https://www.youtube.com/watch?v=XKup1pj-34M&t=1018s)** And so it appears to be that Europe, against all odds, is taking actually a leadership role in AI engineering. But we also have to be realistic, right? Like, Europe isn't gonna play a major role on the model side, but I don't think it needs to.

**[17:11](https://www.youtube.com/watch?v=XKup1pj-34M&t=1031s)** In fact, I do see kind of two big futures ahead of us.

**[17:15](https://www.youtube.com/watch?v=XKup1pj-34M&t=1035s)** One is where the big model labs win. In that world, AI will stay very expensive. All the value of all that cool agent tech will accrue to that company, and we won't really be AI engineers anymore, right?

**[17:31](https://www.youtube.com/watch?v=XKup1pj-34M&t=1051s)** We'll be, like, forward-deployed engineers who- whoever the winner is, if it's OpenAI, Anthropic, or Google.

**[17:39](https://www.youtube.com/watch?v=XKup1pj-34M&t=1059s)** But I don't think that's very likely, and I think what's actually going on is that the opposite is happening. The model companies are commoditizing. Claude is amazing. Codex is amazing.

**[17:49](https://www.youtube.com/watch?v=XKup1pj-34M&t=1069s)** Google will catch up. And importantly- [audience laughing] I'll give them props now because I think Google's playing an amazing role here because they have the cheapest infrastructure on the, on the cost side.

**[18:01](https://www.youtube.com/watch?v=XKup1pj-34M&t=1081s)** And so in that commoditized world, they will always decide to make it cheaper, right? And that will keep the price for where it should be, which is very low, and that's the outcome that we want, right?

**[18:12](https://www.youtube.com/watch?v=XKup1pj-34M&t=1092s)** Because in that world, we, the AI engineers, are the powerful ones. Our agents are the ones that actually create the business value,

**[18:19](https://www.youtube.com/watch?v=XKup1pj-34M&t=1099s)** and it's the application layer where the real innovation happens, right? This is where OpenClaw gets invented, and that's where the next paradigm of AI engineering gets discovered. And that's really all I wanted to leave you with today.

**[18:32](https://www.youtube.com/watch?v=XKup1pj-34M&t=1112s)** Thank you very much. [audience applauding] [upbeat music]
