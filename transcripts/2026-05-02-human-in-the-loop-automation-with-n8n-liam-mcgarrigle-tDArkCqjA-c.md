---
title: "Human-in-the-Loop Automation with n8n — Liam McGarrigle"
video_id: "tDArkCqjA-c"
url: "https://www.youtube.com/watch?v=tDArkCqjA-c"
upload_date: "2026-05-02"
date_precision: "exact"
duration: "1:19:22"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 11149
---

# Human-in-the-Loop Automation with n8n — Liam McGarrigle

[Watch on YouTube](https://www.youtube.com/watch?v=tDArkCqjA-c) · uploaded 2026-05-02 · 1:19:22 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/tDArkCqjA-c-building-your-own-secure-ai-workflows-human))

## Transcript

**[00:00](https://www.youtube.com/watch?v=tDArkCqjA-c&t=0s)** [upbeat music] How's everybody doing?

**[00:16](https://www.youtube.com/watch?v=tDArkCqjA-c&t=16s)** Good.

**[00:17](https://www.youtube.com/watch?v=tDArkCqjA-c&t=17s)** Is this everyone's first workshop of the day, or you guys did one before?

**[00:21](https://www.youtube.com/watch?v=tDArkCqjA-c&t=21s)** Second.

**[00:21](https://www.youtube.com/watch?v=tDArkCqjA-c&t=21s)** You guys have been busier than me. All right, great. Well, I'm Liam. I'm a, uh, developer advocate at n8n, which means I get to fly around the world and do [chuckles] really cool stuff like this, and speaking f- to people what probably way smarter than I am, uh, about some, some really cool stuff.

**[00:38](https://www.youtube.com/watch?v=tDArkCqjA-c&t=38s)** Today, we have a pretty short workshop. Uh, is this, is this everyone's first time with n8n? Has everyone used n8n before? Sh- raise a... Everyone has used it before?

**[00:48](https://www.youtube.com/watch?v=tDArkCqjA-c&t=48s)** Yes.

**[00:49](https://www.youtube.com/watch?v=tDArkCqjA-c&t=49s)** Haven't used it? Okay. Of those people who used it, like entry-level, power users? Like, what, what would you guys say in terms of-

**[00:56](https://www.youtube.com/watch?v=tDArkCqjA-c&t=56s)** Always a beginner. [laughs] Always a beginner.

**[01:00](https://www.youtube.com/watch?v=tDArkCqjA-c&t=60s)** Okay. Well, we'll be starting from the basics here. Essentially, we're going to build as if it was your first workflow. We're gonna start from there. We're gonna make an agent, and then we're gonna add some human-in-the-loop to it, and you'll be set up to take that and expand it to do much more for you.

**[01:17](https://www.youtube.com/watch?v=tDArkCqjA-c&t=77s)** We'll essentially be making a really simple Google, uh, Gmail and Calendar management agent that can go and, and manage your schedule for you. [clears throat]

**[01:35](https://www.youtube.com/watch?v=tDArkCqjA-c&t=95s)** Um, and out of the room here, 'cause I'm not sure what to expect with this conference,

**[01:40](https://www.youtube.com/watch?v=tDArkCqjA-c&t=100s)** is there, like, uh, what's everyone's, like, technical level? Just from like a really high, you can code, down here, you don't know how to code. Like, JavaScript experience from this room?

**[01:53](https://www.youtube.com/watch?v=tDArkCqjA-c&t=113s)** Yes, no, maybe, yes? Okay.

**[01:55](https://www.youtube.com/watch?v=tDArkCqjA-c&t=115s)** I can code, but not in JavaScript. [laughs] [laughs]

**[01:58](https://www.youtube.com/watch?v=tDArkCqjA-c&t=118s)** Well, one of the great things about n8n is you don't need to know how to code for it. It's a visual tool, but you can break out into code wherever you need it.

**[02:07](https://www.youtube.com/watch?v=tDArkCqjA-c&t=127s)** Even directly in each field, you can write one JavaScript method. You can write, like, dot toUpperCase, and it just works, right? So, like, you don't even need to do a whole code node or s- open a separate file.

**[02:20](https://www.youtube.com/watch?v=tDArkCqjA-c&t=140s)** You can do everything visual, and if you need a little bit of extra power right there, you just do it right in code.

**[02:27](https://www.youtube.com/watch?v=tDArkCqjA-c&t=147s)** So right now, I'm sure we all can see the landscape since you're here. You can go anywhere and build an agent. It's so easy to build agents right now.

**[02:37](https://www.youtube.com/watch?v=tDArkCqjA-c&t=157s)** One of the problems we're seeing, and where the winners are going to lie, is seeing what your agent can do, knowing what it's doing, seeing what went wrong, and being able to tweak it and fix it.

**[02:53](https://www.youtube.com/watch?v=tDArkCqjA-c&t=173s)** I think that's really where we stand out, and it's kind of where we started off at, which gives us a really strong starting point here as being the agent builder and orchestrator that you can see and control what's happening.

**[03:06](https://www.youtube.com/watch?v=tDArkCqjA-c&t=186s)** And I promise I hate slides. I removed almost all of them from the slide template. These are the only ones we have pretty much. [chuckles] So if anyone can go to this, this link on your computer.

**[03:17](https://www.youtube.com/watch?v=tDArkCqjA-c&t=197s)** If you fall behind, or if you wanna do it again, or for the people, uh, on video, this is a Notion page that has the entire workshop, and it actually goes and gives you homework after.

**[03:29](https://www.youtube.com/watch?v=tDArkCqjA-c&t=209s)** So if you wanna continue, there's prompts there of how to continue your agent afterwards to keep it moving, 'cause we only have an hour here, which isn't a ton of time.

**[03:44](https://www.youtube.com/watch?v=tDArkCqjA-c&t=224s)** All right. And, uh, is anyone still waiting on this link here?

**[03:52](https://www.youtube.com/watch?v=tDArkCqjA-c&t=232s)** Okay, I can always come right back to this

**[03:55](https://www.youtube.com/watch?v=tDArkCqjA-c&t=235s)** if we need it. And in there, you'll have this page.

**[04:04](https://www.youtube.com/watch?v=tDArkCqjA-c&t=244s)** And you guys have a little bit of work to do starting off so that you can actually use n8n. So you can go into this link right here,

**[04:14](https://www.youtube.com/watch?v=tDArkCqjA-c&t=254s)** register for an n8n Cloud account. You'll automatically get a 14-day free trial there. That's enough for now. You don't have to upgrade now. But then make sure you go and do this, you know, today or tomorrow 'cause I'll remove these codes after.

**[04:29](https://www.youtube.com/watch?v=tDArkCqjA-c&t=269s)** I, uh, I [chuckles] I got you guys a year of

**[04:35](https://www.youtube.com/watch?v=tDArkCqjA-c&t=275s)** Cloud Pro, which is a $600 value, uh, which we don't do very often. I, uh, I like to be generous. So you guys can go in and use that.

**[04:42](https://www.youtube.com/watch?v=tDArkCqjA-c&t=282s)** You get a, a year for free. So I'll just give you guys a minute. If you already have your own n8n, um, instance, like if you use it already, if you use self-hosted and, like, you have credentials set up and everything, that's great.

**[04:56](https://www.youtube.com/watch?v=tDArkCqjA-c&t=296s)** Just make sure you're on 2.14., uh, 2, latest stable version. If you have your own cloud version, make sure you're upgraded to that. If you have, like, a new cl- self-hosted thing and you haven't used it much, just know if you run into issues related to your configuration, I unfortunately can't really help you, uh, in this session.

**[05:17](https://www.youtube.com/watch?v=tDArkCqjA-c&t=317s)** It's a little out of scope. We have to make sure we keep moving fast. So I'll just give everyone a few minutes to get this set up. I know there's a questionnaire, and it takes a minute to load. [clears throat]

**[06:02](https://www.youtube.com/watch?v=tDArkCqjA-c&t=362s)** And the people here who use n8n, do you use it at work, just personally for fun?

**[06:08](https://www.youtube.com/watch?v=tDArkCqjA-c&t=368s)** Both.

**[06:09](https://www.youtube.com/watch?v=tDArkCqjA-c&t=369s)** Both? Is that usually the consensus? Are you guys the ones who are bringing it to your job at work?

**[06:13](https://www.youtube.com/watch?v=tDArkCqjA-c&t=373s)** Yeah.

**[06:14](https://www.youtube.com/watch?v=tDArkCqjA-c&t=374s)** Yeah? That's great.

**[06:16](https://www.youtube.com/watch?v=tDArkCqjA-c&t=376s)** For example, news curator for me is very handy every day with the AI news. So every day I can find news, different sources and everything, so-

**[06:25](https://www.youtube.com/watch?v=tDArkCqjA-c&t=385s)** Yeah

**[06:25](https://www.youtube.com/watch?v=tDArkCqjA-c&t=385s)** ... I can pay for that, for example.

**[06:29](https://www.youtube.com/watch?v=tDArkCqjA-c&t=389s)** That's great. That's great. If you guys need help using it at work, need help convincing your bosses, we got two guys over here who, uh, that's what they specialize in, so you can find them.

**[06:38](https://www.youtube.com/watch?v=tDArkCqjA-c&t=398s)** Ask me the nerdy questions, you can ask them, uh,

**[06:41](https://www.youtube.com/watch?v=tDArkCqjA-c&t=401s)** uh, you know, the boring questions [laughing].

**[06:47](https://www.youtube.com/watch?v=tDArkCqjA-c&t=407s)** If anybody has any questions, can we do it?

**[06:49](https://www.youtube.com/watch?v=tDArkCqjA-c&t=409s)** Oh, for sure. So, uh, another thing I want to make sure we're not really leaving anybody behind. Down here, there is, um...

**[07:00](https://www.youtube.com/watch?v=tDArkCqjA-c&t=420s)** There's a screenshot of kind of what it looks like we're gonna be building, and then right here is the workflow JSON that you can just press this button right here to copy.

**[07:09](https://www.youtube.com/watch?v=tDArkCqjA-c&t=429s)** And the great thing-- One of the many great things about n8n is you can just copy and paste stuff into it. So you can copy this, paste it right into your canvas, and you'll have the completed thing.

**[07:18](https://www.youtube.com/watch?v=tDArkCqjA-c&t=438s)** Try to follow along, but, uh, you can go back and look at this, compare, see what I did. I'm sure I built it better here than I will live in front of you.

**[07:27](https://www.youtube.com/watch?v=tDArkCqjA-c&t=447s)** Uh, and if you have a question, whether it's like even if it's not really directly related, raise your hand or shout it out and I'll stop. I really wanna focus this session on getting the foundations right, making sure everybody is good to move on and, you know,

**[07:43](https://www.youtube.com/watch?v=tDArkCqjA-c&t=463s)** expand this yourself afterwards. How's progress on, on setting this up? Are we getting closer for, uh... Can I get a show of hands of who still isn't set up in n8n?

**[07:55](https://www.youtube.com/watch?v=tDArkCqjA-c&t=475s)** Everybody is?

**[07:55](https://www.youtube.com/watch?v=tDArkCqjA-c&t=475s)** I'm just upgrading my local one, for example.

**[07:57](https://www.youtube.com/watch?v=tDArkCqjA-c&t=477s)** Okay.

**[07:57](https://www.youtube.com/watch?v=tDArkCqjA-c&t=477s)** It was one two six, so [laughing]

**[07:59](https://www.youtube.com/watch?v=tDArkCqjA-c&t=479s)** It's-- You should, you should be okay. I just, uh... There's been times where people are like sixty versions behind in a workshop [laughing].

**[08:07](https://www.youtube.com/watch?v=tDArkCqjA-c&t=487s)** But, but if you're self-hosted, you probably don't need the-

**[08:13](https://www.youtube.com/watch?v=tDArkCqjA-c&t=493s)** I am hosted. So at work, we have our cloud one.

**[08:16](https://www.youtube.com/watch?v=tDArkCqjA-c&t=496s)** Okay, great.

**[08:16](https://www.youtube.com/watch?v=tDArkCqjA-c&t=496s)** But I want to do this one.

**[08:17](https://www.youtube.com/watch?v=tDArkCqjA-c&t=497s)** Oh, yeah. That, that's fine. I'm just gonna give a quick, uh, intro to n8n as well, so...

**[08:25](https://www.youtube.com/watch?v=tDArkCqjA-c&t=505s)** Uh, this is the demo one. So for those very new to n8n,

**[08:34](https://www.youtube.com/watch?v=tDArkCqjA-c&t=514s)** um... Is this, is this very hard to see for everybody? I can...

**[08:39](https://www.youtube.com/watch?v=tDArkCqjA-c&t=519s)** I think.

**[08:41](https://www.youtube.com/watch?v=tDArkCqjA-c&t=521s)** It will make me very sad, but I can turn on light mode. [laughing]

**[08:48](https://www.youtube.com/watch?v=tDArkCqjA-c&t=528s)** Ugh.

**[08:49](https://www.youtube.com/watch?v=tDArkCqjA-c&t=529s)** Oh, nice.

**[08:50](https://www.youtube.com/watch?v=tDArkCqjA-c&t=530s)** Gross. [laughing] Ugh. Okay. Sorry to the people watching on YouTube. I know you're like, "Ugh." At least that's how I always feel, but...

**[09:04](https://www.youtube.com/watch?v=tDArkCqjA-c&t=544s)** So this is n8n. This is the interface. If you're on self-hosted, you don't have these projects over here.

**[09:11](https://www.youtube.com/watch?v=tDArkCqjA-c&t=551s)** You just have your personal space, which is, which is fine. On Cloud and Enterprise and all those, you get these specific projects. Really nice thing about that is you can have all your credentials separate.

**[09:20](https://www.youtube.com/watch?v=tDArkCqjA-c&t=560s)** So if you have one project where you're doing one thing, another project where you're doing a completely different thing, you don't use different, um, credentials by accident, and you can share in different people between the different projects, you know, to have good access control.

**[09:34](https://www.youtube.com/watch?v=tDArkCqjA-c&t=574s)** We can make a workflow here, and we'll build this manually.

**[09:38](https://www.youtube.com/watch?v=tDArkCqjA-c&t=578s)** n8n started in 2019, before ChatGPT came out, back when AI was much more boring than it is today. And back then, it was just like an integration, workflow integration tool.

**[09:51](https://www.youtube.com/watch?v=tDArkCqjA-c&t=591s)** So it's just a low-code way to say, "If this, then do that, then do something else."

**[10:02](https://www.youtube.com/watch?v=tDArkCqjA-c&t=602s)** So you can, for instance, have a form. Uh, there, there's these triggers, right? So I'm jumping ahead. Everything starts with a trigger. So it can be when a form is submitted, which we can say, uh, lead,

**[10:15](https://www.youtube.com/watch?v=tDArkCqjA-c&t=615s)** and then that will be name, and then the native n8n form will come up here and say, "My name is Liam."

**[10:27](https://www.youtube.com/watch?v=tDArkCqjA-c&t=627s)** Right. So that's a trigger. There's also stuff like schedule and hundreds and hundreds of others. There's webhook and, uh, API calls and everything like that. So you have a trigger, and then there's actions, things that happen in other apps like Google Create a Contact, send an email,

**[10:48](https://www.youtube.com/watch?v=tDArkCqjA-c&t=648s)** um, and like Salesforce, if you wanna create a contact. Just gluing stuff together. And one of the really powerful things is the control flow, right? So if this, then do that.

**[10:59](https://www.youtube.com/watch?v=tDArkCqjA-c&t=659s)** You can have different conditions. If you-- If this is a personal contact, Google Contacts, business contact, go right into Salesforce. And this right here is

**[11:12](https://www.youtube.com/watch?v=tDArkCqjA-c&t=672s)** what me and many, many others fell in love with before ChatGPT was ever released, before AI Agent meant anything. This was a platform that people loved to use to build things and to build full integrated systems.

**[11:28](https://www.youtube.com/watch?v=tDArkCqjA-c&t=688s)** And you can do much more than you'd expect with this. Anyone who is a developer or anything, you would know this is pretty much just an abstracted version of putting together API calls.

**[11:36](https://www.youtube.com/watch?v=tDArkCqjA-c&t=696s)** You're just hooking stuff up, running logic with it.

**[11:40](https://www.youtube.com/watch?v=tDArkCqjA-c&t=700s)** Of course, now we do, uh, it a little bit differently.

**[11:47](https://www.youtube.com/watch?v=tDArkCqjA-c&t=707s)** Uh, and now we can start to follow along if, if you weren't already. This, we're gonna build our workflow. Now we pretty much want to chat with everything. It's not really...

**[11:57](https://www.youtube.com/watch?v=tDArkCqjA-c&t=717s)** When this happens, we're on a schedule or whatever, our primary interface a lot is a chat, or at least to get it to an AI somehow. So in a new workflow, we're going to open a...

**[12:09](https://www.youtube.com/watch?v=tDArkCqjA-c&t=729s)** Put in a chat trigger. And with n8n, you can integrate to many different things. Like for instance, you can add a Slack trigger.

**[12:22](https://www.youtube.com/watch?v=tDArkCqjA-c&t=742s)** So, uh, Slack, and then in the trigger, like on a message received, on message posted to channel, you can have it start that way.

**[12:33](https://www.youtube.com/watch?v=tDArkCqjA-c&t=753s)** At the end of that Notion document, that's your homework to go in and connect it to your own messaging system. But for right now, we're going to use the built-in chat just 'cause it's easy and already built in.

**[12:43](https://www.youtube.com/watch?v=tDArkCqjA-c&t=763s)** When you add chat to your canvas, you get this box down here where you can type a message. This is great for debugging and just testing while you're making it 'cause it just starts it right there.

**[12:54](https://www.youtube.com/watch?v=tDArkCqjA-c&t=774s)** You can even just start a workflow without any AI in there. What we'll also do, if you click in the trigger, there's this checkbox that says, "Make available in Chat Hub."

**[13:07](https://www.youtube.com/watch?v=tDArkCqjA-c&t=787s)** This is relatively new, and as long as the workflow is published,

**[13:14](https://www.youtube.com/watch?v=tDArkCqjA-c&t=794s)** when we have that, there's this little chat icon right here in the sidebar.

**[13:22](https://www.youtube.com/watch?v=tDArkCqjA-c&t=802s)** If we click this and go to the tab,

**[13:27](https://www.youtube.com/watch?v=tDArkCqjA-c&t=807s)** we actually have a whole chat interface right inside of n8n. So you don't have to connect it to an external tool if you don't want to, it's just easier to kinda use it right in here.

**[13:38](https://www.youtube.com/watch?v=tDArkCqjA-c&t=818s)** I think that's this one right here. So this is that chat tr- chat trigger we put in there. So if we say in here, "Hello from AI engineer," and send that, it's not hooked up to anything.

**[13:52](https://www.youtube.com/watch?v=tDArkCqjA-c&t=832s)** But if we come back to this workflow and go to the Executions tab,

**[14:00](https://www.youtube.com/watch?v=tDArkCqjA-c&t=840s)** this right here is that message. Let me pull this over so you can see it, or I can just click in. Hello from AI engineer. So you can just use it right inside of here.

**[14:12](https://www.youtube.com/watch?v=tDArkCqjA-c&t=852s)** So that's what we'll be setting up today in this session, where you can chat with your agent here. In the future after the session, you can set it up with your own chat tool.

**[14:24](https://www.youtube.com/watch?v=tDArkCqjA-c&t=864s)** And of course, we need to get AI hooked up to this, right? So you can click the little plus here. You can press N on your keyboard or this up here, and we'll just search AI agent.

**[14:41](https://www.youtube.com/watch?v=tDArkCqjA-c&t=881s)** And the AI agent node is a special kind of node. You can see it looks much different, where it has these little legs coming off the bottom instead of on the side.

**[14:50](https://www.youtube.com/watch?v=tDArkCqjA-c&t=890s)** So the AI agent is-- wants three things by default, essentially, and only one of them is required. We need a chat model. This is the large language model. Another really big benefit of n8n is you can connect

**[15:04](https://www.youtube.com/watch?v=tDArkCqjA-c&t=904s)** any that you want. If it's not on this list, you can actually do, uh, pick the OpenAI model one and change the base URL to another provider, and that will usually work.

**[15:14](https://www.youtube.com/watch?v=tDArkCqjA-c&t=914s)** If you use a proxy or something like that for a big enterprise, that's how you do it. I'm going to use OpenRouter,

**[15:21](https://www.youtube.com/watch?v=tDArkCqjA-c&t=921s)** which has a really big benefit of from that service, you can pick any model you want. So you can use ChatGPT 5.3 or Claude Opus 4.6 or whatever you want.

**[15:33](https://www.youtube.com/watch?v=tDArkCqjA-c&t=933s)** And even bigger bonus, I gave you a key for it. I will remove this after today, but if you copy this key

**[15:42](https://www.youtube.com/watch?v=tDArkCqjA-c&t=942s)** right in Notion that you should have open,

**[15:45](https://www.youtube.com/watch?v=tDArkCqjA-c&t=945s)** you can click Set Up Credential right here

**[15:48](https://www.youtube.com/watch?v=tDArkCqjA-c&t=948s)** on the OpenRouter account and just paste it in, and that should work.

**[16:02](https://www.youtube.com/watch?v=tDArkCqjA-c&t=962s)** Now with that in there, it should load these. I'm going to use Sonnet 4.6. You can use whatever you want. Use something smart so it, uh, knows to use your tools.

**[16:15](https://www.youtube.com/watch?v=tDArkCqjA-c&t=975s)** And then you connect that into there. And just keep in mind any large language model node you use, you have to use the token for that specific,

**[16:34](https://www.youtube.com/watch?v=tDArkCqjA-c&t=994s)** um, provider. So you can't use that OpenRouter token inside of something other than OpenRouter, for instance.

**[16:43](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1003s)** All right. Any questions thus far? We're all good?

**[16:50](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1010s)** Is everybody at this point with this agent? Okay.

**[16:55](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1015s)** Now, at this point, we can chat with the agent right here. We can say, "How are you?" Or whatever we want, and we should get a response back.

**[17:05](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1025s)** Just like that. But if we say, "What was my first message?"

**[17:16](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1036s)** You don't have any previous messages. Does anyone know here, know what the problem is?

**[17:25](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1045s)** It's not playing memory.

**[17:26](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1046s)** It has no memory. OpenRouter is not being nice enough to store it for us. We have to store it ourself. So there's this Memory tab right here

**[17:37](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1057s)** where there's these, uh, all these different options you can use. I just always use simple memory unless I'm doing something super fancy. Even though it says for beginners, no shame, it just makes it easy, works right away.

**[17:49](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1069s)** Do I see a hand in the back?

**[17:52](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1072s)** No?

**[17:53](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1073s)** I have a question.

**[17:53](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1073s)** Yep. What's up?

**[17:55](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1075s)** What are the, what are the difference and periods or different types of memory you would use and for what type of applications?

**[18:06](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1086s)** For sure. So the question was, what are the different types of memories, and what are the different applications?

**[18:12](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1092s)** So simple memory, we store it in n8n ourself. We handle it all for you And inside of here, there's this context window length,

**[18:23](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1103s)** which means... This is five here. So what that means is it will only remember five messages in your context, and it won't remember anything past there. Um, that sh- default should probably be a bit higher.

**[18:34](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1114s)** People have longer conversations these days. You can make that, like, 50 or something. Just know you're paying for all those past tokens. But this is all abstracted for you.

**[18:41](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1121s)** It just works. You don't have to do anything else.

**[18:44](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1124s)** That works for a, pretty much any application where you're doing a chat-based system. You would use something like Postgres or Redis or one of these other ones if you're integrating it into an existum- existing system.

**[18:58](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1138s)** For instance, with Postgres, you can put it into a table, and then if you have another application, you can just use Postgres with, like, your ORM or whatever to get that messages and display it.

**[19:10](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1150s)** For instance, if you had a chat UI or some- like a dashboard you vibe coded, you could just query Postgres and put those messages on there as one, uh, example.

**[19:19](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1159s)** But the biggest difference is just that this is abstracted. We do everything in n8n for you. With Postgres, it just goes and saves those messages to a table.

**[19:30](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1170s)** And now with, uh, memory here, the chat node

**[19:35](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1175s)** gives you a session ID, and then it just passes that in to the simple memory to remember it.

**[19:43](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1183s)** And I guess this is a good point to mention expressions if you have not, uh, seen this before. Some people walked in, uh, right bef- since. You should get on this.

**[19:56](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1196s)** For anyone who walked in, uh, after we started, this Notion page is the home of everything we're doing right now. So if you haven't gotten to this, I'll have it up for five more seconds.

**[20:07](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1207s)** Please scan or take a picture of the...

**[20:16](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1216s)** All right. So in n8n, you'll see these brackets and the green stuff. We call that an expression.

**[20:30](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1230s)** So you can type things into fields just, and then that's just a static value. It's always just going to be that keyboard mash. But if you change it to expression, this is still just gonna be a static value, but anything that you put inside of these curly braces is JavaScript.

**[20:47](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1247s)** And you'll see some s- suggestions here. We give some, um, convenience functions. For instance, like, $now, it'll put the date, time. It really is just anything JavaScript works here.

**[20:57](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1257s)** You can say, uh, like, Math.random, and it does that function.

**[21:05](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1265s)** But what people use the most for this is, of course, you can just take a field, this is from the trigger node, and you can just drag a value and plop it right in there.

**[21:17](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1277s)** Great thing about this, if we're building something other than this ID, you could go in and it concatenates everything, puts it into one, one field.

**[21:33](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1293s)** And now we have an agent that will work. You can go and chat with it, and you're essentially just chatting with the provider. But we want this specifically to manage our, uh, email and calendar bot.

**[21:46](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1306s)** So what we need to do for that is add those same nodes I put on that simple canvas that said... Did you have a question?

**[21:55](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1315s)** Sorry, I thought you raised your hand. Put those same nodes on to do those actions.

**[22:01](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1321s)** But the difference is with an agent, instead of putting them at the end here just as a different node, we can just give them as tools for the agent to use by itself.

**[22:10](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1330s)** Every node that we have in the regular tool, like Google Count- Contacts, Gmail, you can use as a tool, which makes it this little circle node, and then the AI agent can just use this node at its discretion.

**[22:29](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1349s)** So, uh, for instance, we can say send a message,

**[22:34](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1354s)** and then these little buttons right here let the AI fill it in automatically.

**[22:41](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1361s)** And, uh, does everyone here use Gmail for their, uh, work or for their, for personal? Otherwise, uh, Microsoft isn't quite as easy to h- set up with. But just go w- go ahead, sign in with Google.

**[22:55](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1375s)** I did not mean to flash all of my stuff there, but, oh, Jesus.

**[23:02](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1382s)** Is it gonna break the recording if I unplug my, uh, computer for a second? It will? Like, can I plug it back in after? Okay. [laughs]

**[23:10](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1390s)** I'm gonna connect my Google really quick. So while I'm doing this, you can go ahead and also click that and, uh, get yours set up,

**[23:21](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1401s)** which should just be a one-click install.

**[23:44](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1424s)** And my browser crashed.

**[24:10](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1450s)** It's the demo effect.

**[24:12](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1452s)** Mm-hmm. If that's the worst thing that happens today, we're doing okay.

**[24:26](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1466s)** Yes, it's me. All right, does everyone have their Google connected?

**[24:51](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1491s)** Yes.

**[24:51](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1491s)** That worked for everybody. Probably took you less time than me.

**[24:58](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1498s)** Okay, we good on the recording? Okay. So now you should have... Oh, it connected three times. Okay, great.

**[25:06](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1506s)** What, um, what trips a lot of people up about n8n, if you haven't used it before, if you click this, you're going to edit your old connection. If you wanna add a new one, you need to click in here and say the Add New Credential.

**[25:21](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1521s)** And we just authenticated Gmail. We're also gonna use Google Calendar.

**[25:27](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1527s)** So you have to sign in with Google with that one as well.

**[25:35](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1535s)** And now those will be connected, and it should work for everything that we need.

**[25:41](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1541s)** So now we essentially just wanna go in and set up these, these tools. So we're gonna want this agent to be able to read our emails, search our emails, archive emails, um, s-send messages.

**[25:53](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1553s)** So essentially, I'm just gonna go ahead and do that. You guys can go ahead and do that too. If you have questions, hit any q- troubles. Uh, what you will need to know when you do that, you-- This button right here lets the AI set it.

**[26:09](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1569s)** And I guess this is, this is i- important to cover because

**[26:13](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1573s)** in a lot of... Like, let's say Claude Code, for example. If you give it access to your Google Calendar, it's essentially able to go in and do whatever it wants.

**[26:23](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1583s)** It has to go and make those API calls. When we're giving a t-- something a tool in n8n, it has every single field individually, so it can only set the things that we tell it to specifically.

**[26:38](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1598s)** So we could, for instance, have the subject set, the message set, and only let it set the To field. And since that's the only thing that we have, you can actually see how this is set up.

**[26:52](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1612s)** It puts this helper expression in here. This is the only field it can do, so it can never change the other ones.

**[27:01](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1621s)** So that's one side of the double-edged sword. The other side of the double-edged sword is that it means we have to set up all the fields. So we have to go in and say subject defined, message defined, To defined.

**[27:16](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1636s)** Which you can click that button, but you can also say $fromAI, like this, using this expression, and it will work. The reason why you wouldn't just always click this little magic button is because sometimes you wanna mix stuff together, right?

**[27:31](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1651s)** So imagine I'm going to get a test value by sending a message like, "What's my latest emails?"

**[27:42](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1662s)** You have to have that set. What's my latest emails?

**[27:54](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1674s)** And I can stop that. And now not only can I, uh,

**[28:06](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1686s)** can I put in the $fromAI and then put in the field name,

**[28:15](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1695s)** which this lets the AI-- even though it says undefined, that's just because it doesn't have a value now. When it runs, the AI will provide a value. You could hard code something else in here.

**[28:23](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1703s)** Like, you can say, "Responding to message," and then you can type as much static text as you want, but you can also reference other fields, like chat input right here.

**[28:34](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1714s)** So if you wanna be really, um, transparent about what you're doing, you can be like, "This is an AI responding to message this." And then you can just include that in your email or whatever you're setting up with.

**[28:47](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1727s)** So that's why you would use the $fromAI if you want to template it into text like that. For us right now, I just want it to do everything here.

**[28:56](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1736s)** And let's see. Is this set up correctly? Send a message.

**[29:03](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1743s)** Perfect. One other thing you need to know with setting up your tools is the prompting. This is something that I see people messing up in n8n all the time, is you need to name your nodes really well.

**[29:17](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1757s)** So this automatic name was pretty good, Send a Message in Gmail. I would even just rename it to Send a

**[29:25](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1765s)** Email. And then the s- tool description, where it's set automatically, you always want to set it manually and describe the tool and prompt it here. This is passed into the LLM to show it what tools are available to it.

**[29:44](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1784s)** So every LLM call, essentially, and this is how tools work under the hood for every platform, the AI can see a list of all the tools with their names and descriptions.

**[29:54](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1794s)** The node name is the tool name. The node description is the tool description. So you can actually put in full prompts here. So what I do a lot of the times, instead of adding the system prompt inside of this AI agent, which sorry, I, I didn't show you that yet.

**[30:12](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1812s)** I'm getting to it. I'm sure we're all familiar with the system prompt, being that we're at AI engineer conference. Uh, in here, the, in the system message,

**[30:24](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1824s)** that's where you would normally put all of your different stuff. But I like to make it a little bit more modular by... I only put my, like, email-

**[30:35](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1835s)** Prompts like, "Oh, don't use em dashes, don't do whatever," in the actual description, which maybe some people would disagree with that approach. I really like it 'cause it's modular.

**[30:44](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1844s)** I can copy a tool from different workflows, and it will just work.

**[30:52](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1852s)** Um, I'm sure people are probably ahead of me now f- in from a tool perspective of adding them, uh, which is good. And if you fall behind like I am here,

**[31:02](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1862s)** again, you can come into this Notion page,

**[31:05](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1865s)** and inside of here, you can cheat, copy,

**[31:11](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1871s)** and then you just Command + V, and it pastes everything in.

**[31:17](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1877s)** And while I have this here, so that you guys don't have to

**[31:22](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1882s)** sit through me writing a giant prompt and spell everyth- spelling everything incorrectly, um, I'll just paste in the prompt I wrote last night right here and kind of walk through the, uh, the anatomy of it a little bit while you guys fill out those tools.

**[31:40](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1900s)** And all of the different boxes in n8n,

**[31:43](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1903s)** you can always expand them up to be full screen, which makes it a little easier.

**[31:48](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1908s)** So as I'm sure we're all aware, you want to tell the AI in the system prompt essentially who it is and what its purpose is. I like to keep them pretty simple and just add stuff as I need to.

**[32:00](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1920s)** So if a tool isn't being called, something's not happening, you just come in here, and you tell it to change. So I gave it a brief list of how to behave,

**[32:12](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1932s)** like ask instead of hallucinating, all that kind of stuff.

**[32:16](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1936s)** And this is really important. I'm sure we've all experienced this. You don't want to send a, uh, [chuckles] you know, to lead name to an actual, uh, pr- um, prospective client.

**[32:27](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1947s)** That's really embarrassing, which we say right here, "Don't use the placeholders."

**[32:35](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1955s)** Um, and also, LLMs usually don't know the time. So you'll say, "What's today's emails?" And it'll say, "You have no emails on January 2023." And it's like, "What?" So if you use that, uh, convenience function here, which why did that change back?

**[32:55](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1975s)** That needs to be an expression. And then you'll see date time, and it'll show this evaluates to this on this one.

**[33:08](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1988s)** Any questions from ev- anyone? I know I've been jumping around a little bit. We still all working on getting tools placed? Okay. Good. Good. Good.

**[33:18](https://www.youtube.com/watch?v=tDArkCqjA-c&t=1998s)** And then I will cheat, and I'm just going to copy these.

**[33:28](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2008s)** I guess I could've dragged them, but and paste them here.

**[33:40](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2020s)** A good tip, uh, when you're setting up something, set up the first one, get your authentic- authentification set up, and then instead of making a new one and setting the values, just copy and paste it because then that field is already set inside of it.

**[33:56](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2036s)** Um, saves a little bit of time having to click the, the little button every time.

**[35:49](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2149s)** And then another, uh, little prompting trick is inside... Like, when you set this here, you-- there's this button here that says, "Add a description."

**[36:01](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2161s)** And then this does what it says. It adds a description to that field with the AI. You'll notice sometimes there'll be a field that maybe it picks the wrong thing.

**[36:13](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2173s)** Like, for instance, in Gmail, thread ID, maybe it'll put the message ID or something like that. You can add in a prompt here, and you can make this as long as you want.

**[36:21](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2181s)** Tons and tons of lines, and it's fine. So if something happens where it passes the wrong value or something, this is just yet another box where you can steer it to go into the right direction.

**[36:35](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2195s)** Something else you can do if something like, uh... Let me find a better example than thread ID

**[36:40](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2200s)** Maybe... Oh, a great example. Great example is when creating an event in Google Calendar,

**[36:48](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2208s)** the name of the, uh, let's see, where is it?

**[36:56](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2216s)** Summary is actually the title, which is extremely confusing even for all the humans using Gmail. We should probably change the name of this to title, but we just followed what Google's, um, API names were.

**[37:12](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2232s)** When you set this, what you should do is add a description and say, "This is the title of the event."

**[37:22](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2242s)** Because summary, it would just put a summary of what the event is, of course. But this tells it this is the title. You could do even one better than that and click this, and you see the automatically generated key right here.

**[37:36](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2256s)** You can change it from summary to just say title.

**[37:39](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2259s)** And then AI will go in and fill title from there.

**[38:03](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2283s)** Now I'm gonna test it, see if it's working.

**[38:06](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2286s)** I have some fields that aren't filled in.

**[38:14](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2294s)** Does not have access to the credential. Mm.

**[38:23](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2303s)** Okay. Sometimes when you're working inside of a project and you make a credential inside of the project, remember projects are these things on the sidebar,

**[38:34](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2314s)** you'll get an error saying it doesn't have access, which is really confusing because it looks like it does. If you ever run into this, all you need to do is go to your home,

**[38:46](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2326s)** and then in credentials, you can share them. So say share, and then you share it with the project.

**[38:55](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2335s)** Save. Another example of du- double-edged swords where you're keeping it, um...

**[39:07](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2347s)** Okay, this one's already owned by it. My calendar bot.

**[39:39](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2379s)** All right, and now my scaling is making this a little funny. But

**[39:46](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2386s)** when we ask it, we can s-- "What's on my calendar for today?" We can see exactly what tools it used. It used Get Many Messages.

**[40:02](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2402s)** And then if we click into that node specifically,

**[40:08](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2408s)** we can see the exact output from that. And in the bottom here, we have detailed logs of everything that happened as well. So Get Many Messages, the input in the search field was after 26/4/08 and before tomorrow.

**[40:30](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2430s)** And then in the message, we just got a summary of what these are,

**[40:35](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2435s)** which this was me worrying 'cause, "Was a lot of people stuck in the line outside?" [laughs]

**[40:40](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2440s)** There's a big line out there. Maybe you guys got in early.

**[40:47](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2447s)** Is everyone at this point where they're able to chat, chat with it? Or are we still putting tools?

**[40:53](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2453s)** We're all right? All right. Great. Then at this point, I'm already a little nervous testing this with my real account because I don't wanna send an email to anyone by accident or reply by accident, right?

**[41:06](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2466s)** And I'm sure you guys are like, "Ugh, I don't wanna say send an email and just have it do it automatically." And that's pretty much the whole point of today's presentation

**[41:16](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2476s)** is we made it so, so easy to add, uh, a lot of peace of mind here. So everything that we would consider, like, destructive or sensitive, we can add a human review step.

**[41:29](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2489s)** And let's see. That would be send an email reply. I'll just drag them to separate them. Send an email.

**[41:36](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2496s)** Create event. And then I would say archive email would be borderline. I'm gonna let it archive my emails. If I miss an email, not that big of a deal.

**[41:46](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2506s)** So now all you do on this branch right here

**[41:49](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2509s)** is there's a trash can and a plus.

**[41:52](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2512s)** If you press the plus button, it brings up the human review, and you can just use the chat platform you're, we're using. We're using the native n8n chat.

**[42:03](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2523s)** And then this makes this little human review step right here.

**[42:07](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2527s)** And now it is not possible. It just cannot get past this layer. It can't use this tool without going through this chat.

**[42:18](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2538s)** And we can give it options like what the approve button would say. We can change this to say send, uh, and we can also add a disprove, uh, disallow button.

**[42:31](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2551s)** And then we can block user input, but I like to leave it off because then you can just respond to it, and responding to the message will deny. And now we can see what this looks like and say, uh,

**[42:44](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2564s)** "Send a test email to..." And hopefully it listens.

**[42:58](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2578s)** And we got an error when it hit it. We can see it went and used it, but we got an error. Response mode in the chat trigger must be set to using response nodes.

**[43:07](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2587s)** Uh, another tip, a lot of people really, they see something red pop up and they're like, "Oh my gosh." If you read the error, it usually tells you what the problem is, uh, [chuckles] honestly, and a lot of painstaking work goes into wr- the engineers write these messages themselves, or maybe it has Claude do it these days.

**[43:24](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2604s)** But let's see. Response mode in the chat trigger must be set. So inside of the chat trigger,

**[43:32](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2612s)** let's see, under Options, there's this Response Mode.

**[43:38](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2618s)** By default, it's set to Streaming, and you'll see that the words come back one at a time in that chat screen. But for the chat nodes to work, we need to set it to Using Response Nodes.

**[43:49](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2629s)** And that just essentially does what it says. Instead of it streaming back right from the LLM, we are controlling what messages go to it using nodes on the screen.

**[44:00](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2640s)** So that would be a node like this human review. We also just have these, um,

**[44:09](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2649s)** regular chat nodes in here where you can just send a message. That's the wrong one.

**[44:16](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2656s)** I'll show you this 'cause it's very cool. Chat tool,

**[44:21](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2661s)** where you can just send a message in the chat with a tool, which you can do some cool stuff with.

**[44:26](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2666s)** Uh, but then now we actually, when we set that, we need to also-- It won't respond at all unless it's through a chat node, so we have to add a chat node after the agent as well.

**[44:39](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2679s)** Send a message. And right now you can see that's blank.

**[44:44](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2684s)** Uh, I think this is $json.uh, message? It might be chat output. We'll test it though.

**[44:57](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2697s)** Say hi. And it'll come back. And what's the output? [sniffs]

**[45:19](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2719s)** Well, it's hanging now. That's another demo sy- syndrome. [keyboard clacking]

**[45:39](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2739s)** Okay, I'm gonna deactivate this node. Send a message, 'cause it's always good to have test data in there.

**[45:47](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2747s)** I think the problem was this was undefined.

**[45:51](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2751s)** Okay, it's output. It's not message. So then we can just drag this right to send a message.

**[45:59](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2759s)** Now we can test it again and make sure we get a message back. And then we can see it doesn't stream back. It sends it back in one chunk.

**[46:08](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2768s)** Does that kinda make sense? I know that can trip people up. You just have to respond with nodes at all time. Something else you can do cool with that as well is set like if branches, right?

**[46:19](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2779s)** So you can check something in that message with an if branch and have different conditions of how to respond. But we don't need to worry about that right now.

**[46:28](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2788s)** We're just responding with that. And now this will work again, so we can go back to testing and say,

**[46:35](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2795s)** send a test email to... [swallows]

**[46:50](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2810s)** All right, and now we can see here in the chat,

**[46:56](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2816s)** if we can scale this up, the agent wants to s- wants to call send an email. And if you're looking at on, that on your phone, you're probably gonna say, "Okay, and?"

**[47:08](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2828s)** Because obviously that's not really showing us anything.

**[47:12](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2832s)** So we are going to press Decline because I want to see my message.

**[47:18](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2838s)** And when we click into the human review node, now that we have that example, we can see where that came from. In this message, the agent wants to call $tool.name.

**[47:31](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2851s)** In this field, we can use this tool, um, convenience function

**[47:39](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2859s)** by saying money sign tool dot, and then parameters, which every field in n8n, that's called a parameter under the hood.

**[47:51](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2871s)** If you ever get this [object Object], the people who work, uh, in JavaScript will know, [chuckles] will know what that's about. But you can say .toJSONString as a tip to see what the output is.

**[48:02](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2882s)** And even just this right here would be, would tell you the information that you need to know to the human review step, but obviously that's kinda ugly. So what I would rather do is say

**[48:14](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2894s)** to, and this can say .message, or .to, right? And we don't need this toJSONString anymore.

**[48:25](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2905s)** From, or not from, subject. $tool.parameters.subject message.

**[48:45](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2925s)** $tool.parameters.message. And now we can see that, uh, the agent

**[48:55](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2935s)** That message will be something we can actually reasonably approve or deny.

**[49:03](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2943s)** And I will actually just rename this to the agent wants to send an email. Right.

**[49:13](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2953s)** And now I'm actually going to publish this so that I can see it in the Chat Hub.

**[49:22](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2962s)** I'll go over here, and I'll say, again, send a test email to...

**[49:35](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2975s)** I'll actually-- Uh, I, I can't open my email, unfortunately. Whatever.

**[49:40](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2980s)** Dot NCG. And it comes back and says, "The agent wants to send an email," and does all of that, and we can see it, and we can send it or decline it.

**[49:55](https://www.youtube.com/watch?v=tDArkCqjA-c&t=2995s)** And you can also deny it by just responding. So we can say, "I'd rather the, uh, the message be Markdown. Write an email that has

**[50:12](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3012s)** different Markdown features." And then that denies it, and it'll pretty much just try again.

**[50:23](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3023s)** It didn't listen to the markdown because it listened to the tool, uh, description much more. Uh, but you can see how that works, and then I can go ahead and send myself this junk email.

**[50:36](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3036s)** And there we go. Hope that kinda shows how powerful and, and cool this is because

**[50:45](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3045s)** that is not able-- That tool can't be called without going through that. It's just in the way. We at n8n made that layer to just intercept it in the middle.

**[50:58](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3058s)** And one of the really cool things about it is it doesn't even really know that there's a human review step there. So if you have your tools working and you add a human review step, it's not calling that human review step.

**[51:10](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3070s)** It's calling the tool, and we're intercepting it.

**[51:13](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3073s)** Uh, like a lot of things in AI, that's also a double-edged sword because AIs will typically be, um, wary of that. You know, AIs that are a little smarter, they typically won't just send an email without asking unless you specifically tell it to.

**[51:28](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3088s)** So what I found is that sometimes in the descriptions, uh, in these prompts, I'll say,

**[51:35](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3095s)** "This won't send automatically. Don't be afraid to send a message.

**[51:45](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3105s)** Message there is a human in the loop." And that usually fixes it 'cause it'll be like, "Okay, it won't just be blasted out. It will be reviewed."

**[51:54](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3114s)** Right? So you can also, if you're really lazy like I am sometimes, you can actually put multiple,

**[52:10](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3130s)** multiple tools under one a-- under one human in the loop.

**[52:15](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3135s)** So we could put, like, the draft one under here as well, and then it will intercept it for both without anything having to change. It's just the fields are different, and we made a custom message for it, so we're going to write-- we're gonna add a different one.

**[52:28](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3148s)** But laziness still prevails, so I'm gonna try something. We'll see if the demo syndrome,

**[52:34](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3154s)** uh, hurts us here. And I'm going to say add human in the loop just like it is on send an email to

**[52:50](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3170s)** the... And this is the n8n AI builder. Let's see. Let me make sure this prompt is good. Add human in the loop just like it is.

**[53:06](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3186s)** Uh, name the params and everything to match the tools. I found what helps a lot is y- if you have a lot of things that repeat, you can make one and then just say, "Okay, do this over there as well."

**[53:20](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3200s)** And you don't have to really click through. It'll actually do it faster than you're able to.

**[53:30](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3210s)** And we have this on, um, cloud and enterprise. It's not on self-hosted yet. We're working on getting it there. But we did just release an MCP feature, uh, where you, you can hook it up to Claude Code or whatever agent you have, and it can do the same functions that this has just through the CLI with the

**[53:48](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3228s)** MCP. And did this work? It looks like it might have. Validating the workflow. We can click in.

**[53:57](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3237s)** It looks like it's working. Okay, great. So now I'm going to publish this

**[54:05](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3245s)** and say... I'll go back to Chat Hub because it's a little nicer to see here.

**[54:11](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3251s)** Um, add a calendar invite for-- or calendar for lunch today at noon and email.

**[54:27](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3267s)** Oh my gosh. I don't know my own email.

**[54:34](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3274s)** Asking if he wants to go. Send. Looks good to me.

**[54:51](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3291s)** Wants to create a calendar event, lunch. Oh, that's kinda ugly. Okay. So I'm gonna create it because it won't change what's actually in there, but we can fix that.

**[55:01](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3301s)** Let's make it better. And this makes it so nice for testing, 'cause you can do du-dummy events and actually [chuckles]

**[55:11](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3311s)** see if it's going to the wrong person or doing the wrong thing, and you can just decline it, uh, so you know you won't do anything by accident.

**[55:19](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3319s)** Um, remember in the beginning when I said, "Oh, you can see what goes wrong and everything"? In this Executions tab, you will see all of the times it was executed.

**[55:30](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3330s)** Uh, it marks the test ones with a flask, but we'll see that, that execution from chat right here,

**[55:36](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3336s)** we can see it went into the human in the loop, and then it went down and created the event. If you click Copy to editor, we can now work with this data in here.

**[55:46](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3346s)** So if we click into the tool, we see these dates that are super ugly here.

**[55:53](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3353s)** And now this is where the JavaScript really comes in handy. If you don't know JavaScript, you can just go ask a chat to tell you, "Format this date for me."

**[56:02](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3362s)** But we can just say, toDateTime, and then dot

**[56:09](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3369s)** format. Uh, ooh, and I think I can do DDDDT?

**[56:24](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3384s)** Cannot convert. Oh, why not? Let's see. Oh, my God. I tried to convert lunch to a date time. [laughs]

**[56:38](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3398s)** We... I... We can't blame, uh, [laughs] the demo

**[56:42](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3402s)** luck for that one. Okay. And then, see, now it knows that this is, uh, compatible, so when you press the dot, toDateTime just already comes up. And if we press the dot again, format already comes up.

**[56:53](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3413s)** And the very nice engineers at n8n went in and added docs for us in here, so we can see what all these things do. And you could even say like C and minus.

**[57:02](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3422s)** They show you code examples and everything. It's, it's very nice to go in and read it. I know we're tempted to just go ask Claude everything right now, but if you read the things on the screen, I promise it, it is very helpful.

**[57:15](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3435s)** But if we'll format this and say capital D,

**[57:19](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3439s)** I think. Yeah, there we go. Nice. If you add a couple more Ds, it just becomes even nicer.

**[57:29](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3449s)** DDDD and then TT. And this is, if you're wondering what this is, this is just, uh, the Luxon date functions. It's just the date library we, we use,

**[57:49](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3469s)** is what this DDT... I just have written it enough times to remember, but you can just ask, uh, Claude to format it

**[58:00](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3480s)** for n8n, and it'll do it. So now that looks much better. That's much more, much easier for us to approve without having to read a UTC, uh, a, a timestamp.

**[58:11](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3491s)** So we'll publish it again and say, "Put dinner on the cal for seven."

**[58:26](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3506s)** There we go. It's fixed, and we can see how easy that is to go in and tweak and play around with everything. Does this all

**[58:35](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3515s)** make sense here? Any questions? It doesn't have to be specifically related. [phone chimes]

**[58:42](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3522s)** Oh, and there's an email coming through, I guess.

**[58:46](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3526s)** Well, only discount code doesn't work.

**[58:48](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3528s)** It-

**[58:50](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3530s)** Only a month. Only a year.

**[58:51](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3531s)** Only a month?

**[58:51](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3531s)** Only a month or a year.

**[58:53](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3533s)** Oh, really? Hmm. Only a month. Are you on Cloud Pro when you select it?

**[59:00](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3540s)** Yeah, when I select it. The... I can only select for a month or a year. When I select a month, then it-

**[59:06](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3546s)** I will go and make a new one right now. Or check after.

**[59:09](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3549s)** Yeah.

**[59:10](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3550s)** I'll make a new one so I don't leak how to-

**[59:11](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3551s)** I will come-

**[59:11](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3551s)** ... how to create coupons.

**[59:13](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3553s)** Yeah, yeah. I will come after the session. I will come to you.

**[59:15](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3555s)** Yeah. So I'll put it up.

**[59:17](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3557s)** Yeah.

**[59:17](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3557s)** I'll leave it up for 24 hours.

**[59:19](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3559s)** Yeah, yeah.

**[59:19](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3559s)** And then I'll remove it.

**[59:21](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3561s)** Perfect.

**[59:21](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3561s)** Sorry about that.

**[59:24](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3564s)** No, it's okay.

**[59:24](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3564s)** Fun thing, I actually made an entire discount sys- like the, our coupon generator at n8n is created entirely in n8n, and it abstracts all of the different coupon systems we have across merch, enterprise, giveaway stuff, uh, cloud.

**[59:41](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3581s)** It all has a single entry point with a REST API that goes through n8n, and it has all the, um,

**[59:49](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3589s)** uh, audit logs and all that. It's really interesting, and I built the entire system in like six hours.

**[59:55](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3595s)** Wow.

**[59:55](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3595s)** So it's, it's really, really powerful stuff. Yep.

**[59:58](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3598s)** Yeah. Um, you mentioned something about n-

**[1:00:01](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3601s)** Oh, hold on. Do you mind waiting for the, the mic?

**[1:00:05](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3605s)** Thank you. Uh, you mentioned MCP server, uh, because, um, up till late there was an unofficial one on GitHub that I've actually been using so far, [chuckles] and it's been working great with Claude Code.

**[1:00:16](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3616s)** Uh, I'm just, uh... Can you share a little bit more about the native MCP server that you have and if it's available?

**[1:00:22](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3622s)** Yeah, absolutely. So, uh, this is really, really exciting. Um, you should just be able to go into Settings, and right here, Instance level MCP.

**[1:00:35](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3635s)** If you click in here, you can just enable it and give it access to workflows. So, um,

**[1:00:43](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3643s)** let's see what we have here. Workflows that are published or have a webhook, form schedule, or a chat trigger. So that should be ours.

**[1:00:54](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3654s)** Email and calendar bot, enable. You have to give access per workflow,

**[1:01:00](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3660s)** um, which you can do up here as well and say Settings Available in, in MCP. That's just so that if you connect it to your thing, it won't go and change the wrong workflow by accident.

**[1:01:13](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3673s)** It has to be enabled. And now, in that MCP, um, thing, you can say Connected Clients, uh, or how do you... Connection Details.

**[1:01:25](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3685s)** You would just put in your server URL in OAuth. So in, in, uh, let's see, in Claude.

**[1:01:33](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3693s)** I'm almost afraid to, to open my Claude. But we are a official connector in Claude, so you could just say connect n8n, you put that URL in, it'll connect.

**[1:01:42](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3702s)** With OAuth, you just press Log In. Or if you, um, are doing access token, you can copy that here, and you, uh, will copy this, paste it into your configuration file, and replace your access token with this, and it does all the same things that that MCP does, except we didn't have the limitation of having to work

**[1:02:04](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3724s)** with the existing API we had. We built it right in. So it does, it does all the same stuff.

**[1:02:10](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3730s)** I would say you can try both out and see, but ours is, is going to be adding more and more over time. Uh.

**[1:02:19](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3739s)** Did that answer your question?

**[1:02:20](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3740s)** Yeah.

**[1:02:21](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3741s)** I guess I didn't really go into that much detail, but essentially, it's able to create, read, do all that. It's actually also able to execute.

**[1:02:28](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3748s)** So you could say to emps- you could say to Claude,

**[1:02:32](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3752s)** "Run my email and calendar bot," and it will send a chat message to it, and it's able to interact with it. So that's something else I don't think, uh, Roman's MCP can do.

**[1:02:44](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3764s)** No.

**[1:02:44](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3764s)** Yeah. So, so that's something that, um, our MCP is able to do.

**[1:02:47](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3767s)** Yeah.

**[1:02:47](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3767s)** Any other questions? It can just be a random question like that too if you have any MCP stuff. Yep.

**[1:02:54](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3774s)** The mic.

**[1:02:55](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3775s)** Oh, yes. Sorry.

**[1:02:58](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3778s)** Thank you. So, um, assuming I want to build a, a company-wide workflow, right? And I want to have specific human-in-the-loop from specific departments, specific actions, if that makes sense.

**[1:03:10](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3790s)** Is there a way that I can log and see where, um, the wor- wor- uh, the whole workflow, uh, delays, so like a heat map or of logs of who takes longer to res- to, to respond-

**[1:03:25](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3805s)** Hmm

**[1:03:25](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3805s)** ... stuff like that?

**[1:03:28](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3808s)** Hmm. Who takes longer to respond? That's an interesting use case. Um, I was going to say we have lots of... We have, like, audit logging functionalities in our enterprise plans, but that wouldn't be something baked in, but it's something you can make with, with n8n because what happens with this, uh, I'll sh- I'll show you really quickly.

**[1:03:50](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3830s)** This still says waiting even though that's not true, but I will say,

**[1:03:56](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3836s)** "Send an email to that same other email. Do anything, just test." [laughs]

**[1:04:04](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3844s)** So if we... Okay. So now, what happens is this workflow... Oh, that's the wrong thing.

**[1:04:14](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3854s)** This workflow goes into a waiting state, and you can see it here, and then once it resumes, it shows Finished. You can use a n8n node

**[1:04:30](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3870s)** to get the execution, and it will show when it started waiting, when it stopped waiting, um, and then if you have your Slack connections and everything, it'll show all those details.

**[1:04:39](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3879s)** So it would just be a matter of parsing that data. So it's something you can make separately in n8n, aggregate the data together. That's an interesting use case. I would...

**[1:04:49](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3889s)** I'll write that... I'll, I'll, I'll think about that because audit logging human-in-the-loop is, is something that we should definitely really get polished. Let's see. Time check. We're at, uh, 11:50.

**[1:04:58](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3898s)** I wanna show you guys one more thing specifically to set you guys up, and that is

**[1:05:06](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3906s)** converting this to Slack, right? So, uh, if we take... Did anyone have any other questions that was... before we do that? Okay. So I'll just add Slack here. Does everyone here use Slack or Go- or Microsoft Teams?

**[1:05:19](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3919s)** Hopefully no one uses Teams.

**[1:05:22](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3922s)** Slack.

**[1:05:22](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3922s)** Slack. Yeah, I figured it would be mostly Slack. So my personal agent I use for myself, um, I use Slack, uh, and it's really nice. I even have it set up.

**[1:05:33](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3933s)** So right here, I put in a Slack node to add a loading animation, which is a GIF of a, something dancing, and then at the end, a- after it responds, it takes the thing away.

**[1:05:46](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3946s)** So it even has, like, a loading indicator. Uh, it's, it's really nice. So you can go in and just replace the trigger and this response with Slack and do the same thing here, where these go through Slack.

**[1:06:01](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3961s)** So that w- all works the same way you saw in ChatHub, it would work in Slack. Something even cooler, though, or depending on what you think is cool, I suppose.

**[1:06:11](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3971s)** Instead of having this run just when you message it, imagine if we just added a schedule trigger

**[1:06:21](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3981s)** and had that run every hour, once per hour, and added a prompt there to the schedule trigger

**[1:06:31](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3991s)** that says, "Clear my inbox," or whatever. Then it would run

**[1:06:38](https://www.youtube.com/watch?v=tDArkCqjA-c&t=3998s)** once per hour, do those actions, and these can be connected to Slack to just ping a channel, so it's still human-in-the-looping for everything, but just running in the background.

**[1:06:48](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4008s)** You don't even have to initiate it. So you can imagine all the things in the background. What I use this for, if there's a GitHub issue or a PR or something, I have it come in, I, I have it go through, scan the, scan the code, do whatever, and send off messages to people asking them details that

**[1:07:04](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4024s)** I know I'll have when I read through it,

**[1:07:07](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4027s)** and then I just have the message come to me, 'cause I don't want a AI message coworkers or clients or anything without seeing it first.

**[1:07:18](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4038s)** Does that make sense? Yeah. And all of that is actually in this Notion document as the next steps here. I, uh... In the next step, you can give it memory, so it can persist memory through...

**[1:07:33](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4053s)** Oh, sorry, you can hardly see that. But if you're in the Notion document, you can see.

**[1:07:38](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4058s)** You can give it persistent memory. It will remember across s- sessions. Um, I give you everything you need to set that up. This is the instructions to go through and make it autonomous, where you can still chat with it through Slack, but it also runs hourly and has everything set up.

**[1:07:56](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4076s)** Um, and that's all in here for you to experiment with and expand this past, which hopefully I've set you up decently, uh, to be able to do that. We have 10 minutes left, and, um, instead of starting the next thing, I would just like to answer anyone's, anyone's questions or just chat about what's coming next for n8n,

**[1:08:17](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4097s)** what you want it to be, anything like that. So, any questions? I would be happy to take. Yep.

**[1:08:29](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4109s)** I want to ask, uh, about the human-in-the-loop executions. [clears throat]

**[1:08:35](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4115s)** Uh, my case is a self-hosted instance, uh, in which we have a limit on concurrent executions.

**[1:08:44](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4124s)** Mm-hmm.

**[1:08:44](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4124s)** So, I was asking, uh, whether the waiting executions count as, um, running executions, because, for instance, if you have a 10 limit on, uh, concurrent executions, you may, um, um, beco- uh, become stuck because maybe, uh, 10 users,

**[1:09:09](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4149s)** um, just don't respond.

**[1:09:11](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4151s)** Yeah. I don't know the answer to that. I don't think it does, but it might. I'll give you something, um, you can do to... If it does count, this will make it a little less painful.

**[1:09:26](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4166s)** You can limit wait time. So you can say, after 10 minutes, automatically deny it. Right? So then you won't just have them piling up indefinitely if someone just misses it.

**[1:09:36](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4176s)** I know, like, that just happens sometimes. And then it's not like, okay, we're inevitably going to hit a point where we have, have this run out. So you can set a time limit.

**[1:09:46](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4186s)** Do you know the answer to that?

**[1:09:47](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4187s)** I don't know.

**[1:09:48](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4188s)** Yeah. So, um, we can follow up with you for sure. I can find out, uh, after the session.

**[1:09:54](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4194s)** Thanks.

**[1:09:59](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4199s)** Any other questions? Hang on.

**[1:10:10](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4210s)** Um, hey. Yeah. So in a team setup where you have multiple people potentially working on the same workflow and so on, what's the, like, approval process? And do you have something similar to, like, a normal PR flow where you have someone who has to go in and approve the changes and so on to make sure it makes

**[1:10:27](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4227s)** sense for the context, right?

**[1:10:30](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4230s)** Yeah. So you could have, in the trigger - and this is what's great about it all being so customizable. So you said Microsoft Teams?

**[1:10:36](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4236s)** No.

**[1:10:37](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4237s)** Oh. Oh, if you have Teams.

**[1:10:38](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4238s)** Right. No, but, like-

**[1:10:39](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4239s)** Inside of a team. Yeah. So what you can do is, the trigger, let's say it's Slack, it can take the user ID, and then the one that responds it, responds to it just references the user ID to respond to from there.

**[1:10:53](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4253s)** But then let's say that this tool is requesting vacation days. Obviously, that shouldn't go to the person who asked, right? So then that Slack message, you can just change the to field to whoever that decision maker is, or whatever channel that is, and then they can press approve or deny.

**[1:11:07](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4267s)** Uh, does that... Is that what you were asking?

**[1:11:09](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4269s)** Not really.

**[1:11:10](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4270s)** Oh, sorry. What was the- [laughs]

**[1:11:11](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4271s)** But, but it's a good, uh, good additional thing. No, uh, my question was more around, like, managing workflows in general.

**[1:11:17](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4277s)** Mm-hmm.

**[1:11:18](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4278s)** You have a, you have a project, you have someone who initially sets it up, and then you invite some other people onto your team plan, uh, who also are supposed to help out, maybe adding some notes, tweaking, maybe you're on vacation and so on.

**[1:11:30](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4290s)** Do you have some sort of approval process within the n8n platform that says, "Hey, I made changes," like I branched out from this, made changes. "I wanna push this.

**[1:11:42](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4302s)** Who can accept this?" And so on.

**[1:11:45](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4305s)** Yeah. So the answer would really depend on if you're enterprise or not.

**[1:11:50](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4310s)** Right.

**[1:11:51](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4311s)** Um, assuming, assuming it's not an enterprise plan, that would be just a matter of workflow design to do that, and then just managing that internally of, you know, you make a copy of it, and then whoever's in charge of managing it will replace it with those, those changes.

**[1:12:08](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4328s)** If you are on enterprise, there's a whole environments and Git feature, which is exactly that. It has Git integrations. You can have multiple environments, so you can have dev, staging, prod, and you can have people managing that and specific approvers.

**[1:12:21](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4341s)** The... But in terms of multiple people using... Do you mean multiple people using the same workflow or editing it?

**[1:12:31](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4351s)** More editing.

**[1:12:31](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4351s)** Yeah. Yeah, that's something that can be, that can be

**[1:12:37](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4357s)** tricky with, with branches. Like, if you wanted to, like, have a feature branch or whatever, that would be something you would need to copy with, to just copy it, bring it back, make the changes, or, um, use enterprise and use the, the Git integrations.

**[1:12:53](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4373s)** That did get a whole lot better recently, 'cause there's now the... There's not full two player yet, where you can see two people working at the, on the workflow at the same-- where you can work on the workflow with another person live, but it live updates in the background now that we have auto save.

**[1:13:07](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4387s)** So, like, if you're working on a workflow with another person remotely, you can see each other s- like, moving stuff around and stuff like that.

**[1:13:14](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4394s)** Okay. Thanks.

**[1:13:15](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4395s)** Yep. All right. Last couple questions if anyone has anything. Yep.

**[1:13:28](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4408s)** Um, what about, uh, human-in-the-loop, um, for cases, um, in which you have no, uh, UI? Because I saw that, um, it shows two buttons, like accept and decline.

**[1:13:44](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4424s)** But if you... I guess that if you just respond accept to the LLM, he cannot just execute the tool.

**[1:13:56](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4436s)** Exactly. Yeah.

**[1:13:57](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4437s)** So, um, in cases like, um, a phone call, uh, which, uh, provide, um, has no, uh, buttons to click, you'd, mm, expect the agent to, uh, ask for a, a confirmation.

**[1:14:15](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4455s)** For instance, uh, on a phone call with an agent that books appointments for you, and maybe he just, uh, ask for a confirmation before doing that. So, uh, can it, um, handle such situation in which, uh, the prompt should suggest which button to click?

**[1:14:40](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4480s)** So I'm not sure if we'll ever have, um, the, the... Because that would require the LLM deciding if it's approved or denied, which the entire, you know, purpose of this is human review.

**[1:14:53](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4493s)** It cannot get past otherwise. So that's a, that's a brick wall, DMZ. Nothing getting past it, right? That being said, um,

**[1:15:03](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4503s)** right now it's only chat platforms. I would like us to also have the ability to say custom, and it gives you back webhooks, 'cause under the hood, what it's doing is it's just making an endpoint that then those chat platforms send API requests to.

**[1:15:21](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4521s)** I would love if I just had those two API links, which it just puts a unique token so it knows which is which, and then you can integrate it yourself.

**[1:15:28](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4528s)** So hopefully that will come eventually. But for your specific use case, what I would say is you can use a sub workflow and do that logic manually. So you can make a sub workflow, and you can have the action where it goes in and actually, you know, asks the question.

**[1:15:45](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4545s)** You get it back, and then you just do an if node, if it's approved, if it's not, and then you have two branches based on that. And you could do that in a tool with the execute sub, sub workflow, and you can just name it Confirm, and then it can re- respond true or false or whatever it

**[1:15:59](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4559s)** needs to do. So you could do that, like abstract away that into a tool. It would just be workflow design instead of the human review step. Does that make sense?

**[1:16:08](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4568s)** Great.

**[1:16:08](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4568s)** Yes. Thanks.

**[1:16:09](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4569s)** All right. One last question.

**[1:16:14](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4574s)** Yes. Uh, let's say you design a workflow in, uh, n8- n- n8n and you want to, um, [lips smack] to use it as an API and call it from someplace else.

**[1:16:23](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4583s)** Like in my company we have... We are able to deploy Microsoft stuff. The rest is complicated, but use it as an engine, and then just call it and hide the...

**[1:16:34](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4594s)** Is that, is that possible?

**[1:16:35](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4595s)** Absolutely. I make, um, full REST APIs in n8n all the time, and I make, you know, the fancy, uh, like Swagger docs and everything. Like I just, like I mentioned with the coupon generation, I made that whole coupon tool.

**[1:16:49](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4609s)** It's a REST API so that other people on our team can integrate it into their n8n workflows and into the external tools. And I made all of that and then just gave them REST API docs, and it's all inside of n8n, and everything's managed inside of there, including all the human-in-the-loop and everything.

**[1:17:07](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4627s)** So, um, I hope that answers your question. Absolutely. You would just make a webhook trigger like this.

**[1:17:14](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4634s)** Okay.

**[1:17:15](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4635s)** And then you get a path right here, and you could do RESTful names too. So you could do it like user,

**[1:17:23](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4643s)** and then like, I don't know, POST to create a user, for instance, if that makes sense.

**[1:17:31](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4651s)** All right. And I think that's pretty much all the time we have. I hope that this was helpful and showed you new things and that you learned stuff, and that you will go later and expand this to have much more than just Gmail and Google Calendar to do all of the things your heart wants.

**[1:17:51](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4671s)** Um, one thing I would say, if you're gonna add a bunch more tools to this, use the sub agent tool.

**[1:17:57](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4677s)** Uh, agent. And then you can have one agent that calls other specialized agents. So this agent we just made can go to be a calendar and email management sub agent, and you can build these out as many as you want.

**[1:18:12](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4692s)** This one could be your GitHub issues.

**[1:18:14](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4694s)** Mm-hmm.

**[1:18:14](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4694s)** This one could be your, uh, God forbid, Jira management, uh, agent, and the list goes on. That way you're not adding so much context to just the main agent, and you can change the model between each one.

**[1:18:29](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4709s)** Each one can have a different LLM optimized for a different thing. Hope that makes sense, and I'm excited for you guys to try it out. If you guys see either of us or me at any other time during the conference, please come up and chat.

**[1:18:42](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4722s)** Uh, and don't forget to go and use your

**[1:18:47](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4727s)** coupons.

**[1:18:47](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4727s)** Don't forget to update the device.

**[1:18:48](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4728s)** Yeah. [laughs] I was... I've been pressing defer on this for like the last month straight, and I'm like, it's, it's... I'm like, "It's gonna force an update during the thing." [laughs]

**[1:18:58](https://www.youtube.com/watch?v=tDArkCqjA-c&t=4738s)** So it came up at exactly twelve, so that's the session. Thank you guys so much. [clapping] [upbeat music]
