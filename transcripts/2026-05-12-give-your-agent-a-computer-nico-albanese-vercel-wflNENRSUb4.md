---
title: "Give Your Agent a Computer — Nico Albanese, Vercel"
video_id: "wflNENRSUb4"
url: "https://www.youtube.com/watch?v=wflNENRSUb4"
upload_date: "2026-05-12"
date_precision: "exact"
duration: "1:08:53"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 11017
---

# Give Your Agent a Computer — Nico Albanese, Vercel

[Watch on YouTube](https://www.youtube.com/watch?v=wflNENRSUb4) · uploaded 2026-05-12 · 1:08:53 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/wflNENRSUb4-ai-sdk-v6))

## Transcript

**[00:00](https://www.youtube.com/watch?v=wflNENRSUb4&t=0s)** [upbeat music] I now have my, uh, live deployment here, and I can continue to dashboard, and I've got my project.

**[00:23](https://www.youtube.com/watch?v=wflNENRSUb4&t=23s)** One out of five things for the production checklist.

**[00:28](https://www.youtube.com/watch?v=wflNENRSUb4&t=28s)** Uh, is that all? Were you able to get that?

**[00:30](https://www.youtube.com/watch?v=wflNENRSUb4&t=30s)** Yeah.

**[00:30](https://www.youtube.com/watch?v=wflNENRSUb4&t=30s)** Cool.

**[00:31](https://www.youtube.com/watch?v=wflNENRSUb4&t=31s)** I have the same, uh, same thing.

**[00:32](https://www.youtube.com/watch?v=wflNENRSUb4&t=32s)** So we're gonna jump over to the repository on GitHub, that... Clicking that big, uh, repo button. And then I'm going- I'm gonna quit out of Slack and all these things, and I'm gonna jump into a terminal, head over to a directory that I'm happy with, that I'm happy to pop this in, and I'm gonna git clone that.

**[00:53](https://www.youtube.com/watch?v=wflNENRSUb4&t=53s)** Oops, that's not it. Need to copy it, obviously. Click the big green code button, copy the clone, and then git clone aie-london-demo.

**[01:03](https://www.youtube.com/watch?v=wflNENRSUb4&t=63s)** Awesome. I'm gonna jump into that, uh, that repo there. And then if we jump back to the doc site, um, this is at, by the way, this site is if you go nicoalbanese.com/aie, and then that will redirect you here.

**[01:22](https://www.youtube.com/watch?v=wflNENRSUb4&t=82s)** Um, if you don't have the Vercel CLI installed, you can install it with-

**[01:27](https://www.youtube.com/watch?v=wflNENRSUb4&t=87s)** What if you don't have it on this machine?

**[01:31](https://www.youtube.com/watch?v=wflNENRSUb4&t=91s)** So you can install that with npm i -g vercel.

**[01:36](https://www.youtube.com/watch?v=wflNENRSUb4&t=96s)** Uh, that will probably take you to a Vercel login the first time you use it, uh, which will pop up this, um, this sign-up process that you can allow, and then you should be signed in, and you can check that with vercel whoami and take yes.

**[01:59](https://www.youtube.com/watch?v=wflNENRSUb4&t=119s)** Good thing is that in a small room like this, the Wi-Fi shouldn't be an issue.

**[02:03](https://www.youtube.com/watch?v=wflNENRSUb4&t=123s)** Yes. [chuckles] Setup info.

**[02:11](https://www.youtube.com/watch?v=wflNENRSUb4&t=131s)** Were you able to log in?

**[02:12](https://www.youtube.com/watch?v=wflNENRSUb4&t=132s)** Yeah.

**[02:13](https://www.youtube.com/watch?v=wflNENRSUb4&t=133s)** Cool. So-

**[02:14](https://www.youtube.com/watch?v=wflNENRSUb4&t=134s)** I need to cd to the correct-

**[02:15](https://www.youtube.com/watch?v=wflNENRSUb4&t=135s)** Yep

**[02:16](https://www.youtube.com/watch?v=wflNENRSUb4&t=136s)** ... folder for the link.

**[02:17](https://www.youtube.com/watch?v=wflNENRSUb4&t=137s)** Perfect.

**[02:17](https://www.youtube.com/watch?v=wflNENRSUb4&t=137s)** I, I don't think I had to login so maybe I already have it installed.

**[02:21](https://www.youtube.com/watch?v=wflNENRSUb4&t=141s)** The-- Our IM team is doing awesome work with the Vercel CLI. Um, I'm a big fan. I am biased, but I am a big fan. Uh, so once we are all set up, logged in, we go into our repository that we just cloned, and we run vercel link.

**[02:40](https://www.youtube.com/watch?v=wflNENRSUb4&t=160s)** Uh, we say yes. Should be able to find it if you have the same name. Uh, and then we wanna pull down our environment variables, and that should give us V, which I probably shouldn't show, um, but it gets invalidated.

**[02:55](https://www.youtube.com/watch?v=wflNENRSUb4&t=175s)** That should give us an OIDC token, which we'll be using to authenticate with both the AI gateway for our inference and Vercel Sandbox, which is-

**[03:05](https://www.youtube.com/watch?v=wflNENRSUb4&t=185s)** I logged in as the wrong user. [laughs]

**[03:10](https://www.youtube.com/watch?v=wflNENRSUb4&t=190s)** Yeah. We, we get that a lot as well, where internally, you can imagine, we have a ton of teams. I think I'm on, like, seven or eight different, like, Vercel teams.

**[03:20](https://www.youtube.com/watch?v=wflNENRSUb4&t=200s)** And so authenticating with the right one can be, um... Or finding the projects can sometimes be a challenge, but we're making it easier every single time.

**[03:30](https://www.youtube.com/watch?v=wflNENRSUb4&t=210s)** vercel logout, vercel login. Probably entered this one.

**[03:36](https://www.youtube.com/watch?v=wflNENRSUb4&t=216s)** Yeah. You may have already had a token in there from-

**[03:39](https://www.youtube.com/watch?v=wflNENRSUb4&t=219s)** It's the accounts for my personal-

**[03:40](https://www.youtube.com/watch?v=wflNENRSUb4&t=220s)** Yeah

**[03:40](https://www.youtube.com/watch?v=wflNENRSUb4&t=220s)** ... Vercel account, but now I have a-

**[03:42](https://www.youtube.com/watch?v=wflNENRSUb4&t=222s)** A work one

**[03:43](https://www.youtube.com/watch?v=wflNENRSUb4&t=223s)** ... work phone number, so now I can have a work-

**[03:45](https://www.youtube.com/watch?v=wflNENRSUb4&t=225s)** Nice

**[03:45](https://www.youtube.com/watch?v=wflNENRSUb4&t=225s)** ... Vercel account as well. So that's why.

**[04:11](https://www.youtube.com/watch?v=wflNENRSUb4&t=251s)** Seems like I didn't get the latest version.

**[04:13](https://www.youtube.com/watch?v=wflNENRSUb4&t=253s)** Oh, of the Vercel CLI?

**[04:15](https://www.youtube.com/watch?v=wflNENRSUb4&t=255s)** At least I get the, the page is just a, uh...

**[04:19](https://www.youtube.com/watch?v=wflNENRSUb4&t=259s)** Oh, I see it now.

**[04:19](https://www.youtube.com/watch?v=wflNENRSUb4&t=259s)** Oh, yeah. Yeah. That is if you have--

**[04:23](https://www.youtube.com/watch?v=wflNENRSUb4&t=263s)** If it's installed with, uh, with npm, you can do npm install -g, uh, vercel@latest, and that should get you onto the latest one. I had that recently as well 'cause we just invalidated the old authentication method-

**[04:42](https://www.youtube.com/watch?v=wflNENRSUb4&t=282s)** Mm-hmm

**[04:42](https://www.youtube.com/watch?v=wflNENRSUb4&t=282s)** ... in favor of a new one.

**[04:44](https://www.youtube.com/watch?v=wflNENRSUb4&t=284s)** Mm-hmm.

**[04:49](https://www.youtube.com/watch?v=wflNENRSUb4&t=289s)** You can also look which vercel, and that should tell you where- what you installed it with.

**[04:56](https://www.youtube.com/watch?v=wflNENRSUb4&t=296s)** See, mine is with pnpm [chuckles] instead of npm, which that classic frustrating problem of-

**[05:01](https://www.youtube.com/watch?v=wflNENRSUb4&t=301s)** Oh, right

**[05:02](https://www.youtube.com/watch?v=wflNENRSUb4&t=302s)** ... which package manager owns this.

**[05:04](https://www.youtube.com/watch?v=wflNENRSUb4&t=304s)** The same as Vercel.

**[05:08](https://www.youtube.com/watch?v=wflNENRSUb4&t=308s)** Uh, which vercel.

**[05:09](https://www.youtube.com/watch?v=wflNENRSUb4&t=309s)** You've done this now.

**[05:19](https://www.youtube.com/watch?v=wflNENRSUb4&t=319s)** Were you able to set things up? Yeah.

**[05:23](https://www.youtube.com/watch?v=wflNENRSUb4&t=323s)** The new issue, I took, it's taking my personal- [laughs] Uh, let me set up the work one. This one's managed by Lotus, so that's probably why it was not [laughs]

**[05:35](https://www.youtube.com/watch?v=wflNENRSUb4&t=335s)** S and...

**[05:38](https://www.youtube.com/watch?v=wflNENRSUb4&t=338s)** I love your shirt, by the way.

**[05:40](https://www.youtube.com/watch?v=wflNENRSUb4&t=340s)** Thank you. It's, uh, homemade.

**[05:41](https://www.youtube.com/watch?v=wflNENRSUb4&t=341s)** Homemade?

**[05:42](https://www.youtube.com/watch?v=wflNENRSUb4&t=342s)** Yeah.

**[05:44](https://www.youtube.com/watch?v=wflNENRSUb4&t=344s)** It-

**[05:45](https://www.youtube.com/watch?v=wflNENRSUb4&t=345s)** And we have a robot-

**[05:45](https://www.youtube.com/watch?v=wflNENRSUb4&t=345s)** It, it looks, it looks very professional

**[05:47](https://www.youtube.com/watch?v=wflNENRSUb4&t=347s)** Yeah. [chuckles] It's a robot.

**[05:48](https://www.youtube.com/watch?v=wflNENRSUb4&t=348s)** For those watching, it's a TypeScript shirt. It's very cool. TypeScript till I die. Um, I die on that hill

**[06:09](https://www.youtube.com/watch?v=wflNENRSUb4&t=369s)** Is it getting set up or it's installing new?

**[06:11](https://www.youtube.com/watch?v=wflNENRSUb4&t=371s)** Yes. Now I am authenticated.

**[06:13](https://www.youtube.com/watch?v=wflNENRSUb4&t=373s)** Great.

**[06:14](https://www.youtube.com/watch?v=wflNENRSUb4&t=374s)** Need to get to the next step.

**[06:15](https://www.youtube.com/watch?v=wflNENRSUb4&t=375s)** Yeah. Which is the vercel link.

**[06:41](https://www.youtube.com/watch?v=wflNENRSUb4&t=401s)** By the way, if you haven't seen, we did ship a new landing page. Finally, after two years, we replaced my terrible landing page, um, which this was definitely not done by me.

**[06:52](https://www.youtube.com/watch?v=wflNENRSUb4&t=412s)** This was design engineers on our team. Very, very [chuckles] cool. Um, live download figures. I love showing this work 'cause it's looks so good.

**[07:08](https://www.youtube.com/watch?v=wflNENRSUb4&t=428s)** Oh, and if you didn't know, if you've used OpenCode, OpenCode is all built on AI SDK as well, and this is the most Dax quote ever. [laughs]

**[07:18](https://www.youtube.com/watch?v=wflNENRSUb4&t=438s)** OpenCode uses AI SDK. Uh, all right. We all set up?

**[07:23](https://www.youtube.com/watch?v=wflNENRSUb4&t=443s)** Yes. I have put them in the meantime.

**[07:27](https://www.youtube.com/watch?v=wflNENRSUb4&t=447s)** Cool.

**[07:28](https://www.youtube.com/watch?v=wflNENRSUb4&t=448s)** So I think we are-

**[07:29](https://www.youtube.com/watch?v=wflNENRSUb4&t=449s)** So we're good to go. So first thing we're gonna run is, uh, pnpm install or npm install. Uh, if you're using npm in 2026, maybe, maybe use pnpm or Bun.

**[07:41](https://www.youtube.com/watch?v=wflNENRSUb4&t=461s)** I love Bun. Uh, and then we can just check that it is working. This is a fresh Next.js app, so we shouldn't have any issues. But if you run the dev server and then head to localhost:3000, you should see the wonderful, um, pretty new actually, starting screen.

**[08:00](https://www.youtube.com/watch?v=wflNENRSUb4&t=480s)** Is that all set up for everyone?

**[08:03](https://www.youtube.com/watch?v=wflNENRSUb4&t=483s)** Yes.

**[08:04](https://www.youtube.com/watch?v=wflNENRSUb4&t=484s)** Amazing.

**[08:05](https://www.youtube.com/watch?v=wflNENRSUb4&t=485s)** Just started.

**[08:07](https://www.youtube.com/watch?v=wflNENRSUb4&t=487s)** Uh, so n- we're gonna start with our agent. We are gonna build an agent. First thing we're gonna have to do is install a few dependencies because we are working with JavaScript, right?

**[08:17](https://www.youtube.com/watch?v=wflNENRSUb4&t=497s)** We love installing dependencies. So we're gonna jump into the terminal, and we're gonna run pnpm add ai [REDACTED:username]/react and, uh, zod. Don't worry, we're right at the beginning, so you're not missing anything.

**[08:31](https://www.youtube.com/watch?v=wflNENRSUb4&t=511s)** Um, so we are... If you wanna follow along with your computer, um, I should write it... Is there like a whiteboard or something? No, there isn't. Um, the, this site that we're on is nicoalbanese.com/aie.

**[08:47](https://www.youtube.com/watch?v=wflNENRSUb4&t=527s)** Um, and that will get you to the project setup, which you can follow right here, and then we're just on-- We're literally just starting off with building out the agent.

**[08:56](https://www.youtube.com/watch?v=wflNENRSUb4&t=536s)** Um, so, uh, first thing we're doing, I was saying we are building with JavaScript, so we gotta install some dependencies. Uh, we are gonna be installing the AI SDK, which is this very nice, uh, two-letter npm package right here.

**[09:12](https://www.youtube.com/watch?v=wflNENRSUb4&t=552s)** Um, our React adapter, which we'll see in a little bit, and Zod, uh, which we'll be using for defining a few, um, a few schemas that we'll be using later on in the project.

**[09:25](https://www.youtube.com/watch?v=wflNENRSUb4&t=565s)** So last time I did an AIE workshop was in AI SDK 4, and back then everything was built a-along pretty much four primitives, which were generateText, streamText, generateObject, streamObject.

**[09:39](https://www.youtube.com/watch?v=wflNENRSUb4&t=579s)** Those still exist, although we've kind of pushed as much into the, the text generation functions as possible, so you can now do structured outputs with just those generateText and s- and streamText.

**[09:51](https://www.youtube.com/watch?v=wflNENRSUb4&t=591s)** Um, but we've also been working on providing a more object-oriented approach to building agents with the SDK. And part of that was, like we saw in our own applications, how much they were ballooning by having all of the LLM logic in the call site.

**[10:07](https://www.youtube.com/watch?v=wflNENRSUb4&t=607s)** So you had your api/chat/route.ts Next.js route handler, and in there you had 2,000 lines of code because you had the tools defined in line, and you had the system prompt assign- defined in line.

**[10:19](https://www.youtube.com/watch?v=wflNENRSUb4&t=619s)** And so, um, part of the, the beauty of the AI SDK is it is lightweight JavaScript, and so you can define this once in code in a monorepo and then use it anywhere, whether it's a Next.js app, it's a, it's a simple Bun server.

**[10:36](https://www.youtube.com/watch?v=wflNENRSUb4&t=636s)** Whatever it is, it's plain JavaScript. Um, and so this was our like first foray, I would say, into that, which is what we call a ToolLoopAgent. Now, um, we have...

**[10:47](https://www.youtube.com/watch?v=wflNENRSUb4&t=647s)** The mastermind behind the AI SDK is [REDACTED:origin], uh, and so n-naming is something we, uh, we hold quite dearly. Uh, this is one of our shorter APIs, but we find that this is quite obvious as to what it does.

**[11:00](https://www.youtube.com/watch?v=wflNENRSUb4&t=660s)** It is a ToolLoop-using agent. Um, kinda does what it says on the tin. Uh, so to build our first agent, all we need to do is define this, import this ToolLoopAgent, um, and then specify a model.

**[11:15](https://www.youtube.com/watch?v=wflNENRSUb4&t=675s)** So we're gonna do this. We're gonna create a new file called, um, agent.ts in a lib folder, and I'm actually gonna open this up in an editor so it's a little easier for me, and I'm gonna bump up the

**[11:29](https://www.youtube.com/watch?v=wflNENRSUb4&t=689s)** font so everyone can see. Let's do... Is that better? Can we read? Yeah. Cool. Um, so we're gonna head into the app.

**[11:45](https://www.youtube.com/watch?v=wflNENRSUb4&t=705s)** Actually, w-we can do it in the top level, and we're gonna create a new file, and it's gonna be in a lib folder, and it's gonna be called agent.ts.

**[11:57](https://www.youtube.com/watch?v=wflNENRSUb4&t=717s)** Now, in here, we'll copy this snippet, uh, and like I said before, we're importing ToolLoopAgent, uh, specifying our model. Uh, the cool thing here, uh, if you've used the AI SDK before, you may have seen this syntax where you, uh, import a provider.

**[12:12](https://www.youtube.com/watch?v=wflNENRSUb4&t=732s)** So you'd import OpenAI From [REDACTED:username], if I can type, [REDACTED:username]/openai, and then you could specify this would create a model provider instance that you could then specify a, um, model ID in here.

**[12:31](https://www.youtube.com/watch?v=wflNENRSUb4&t=751s)** One of the cool things that we ship with, uh, in AI SDK 6 is the concept of a global provider, which allows you to effectively attach a provider to every single, um, AI SDK function that you have in your application.

**[12:46](https://www.youtube.com/watch?v=wflNENRSUb4&t=766s)** And by default, that is the AI gateway, and so by specifying just plain strings, you can access any model in the A- AI gateway. If you want, you can override this and use any provider as that global provider here.

**[13:00](https://www.youtube.com/watch?v=wflNENRSUb4&t=780s)** Um, but this just makes it really easy to get started. So, uh, we are going to be using... What did we say? GPT-5.4 mini. Always hard to keep these kind of things up to date.

**[13:10](https://www.youtube.com/watch?v=wflNENRSUb4&t=790s)** I did this last night, so this is pretty up to date. Uh, but probably when this video goes out, this will not be. Um, this model will give us-- I haven't used 5.4 mini a lot.

**[13:21](https://www.youtube.com/watch?v=wflNENRSUb4&t=801s)** I've used 5.4 a ton. Um, but this gives us a nice way of kind of cheap and fast way to experiment with our agent as we go. So this is our agent definition.

**[13:31](https://www.youtube.com/watch?v=wflNENRSUb4&t=811s)** Kind of surprising how, how little it is, but it literally is just this reusable agent using GPT-5.4 mini. Um, we're then going to have to create a way to call our model, and we're gonna do that by building a route handler.

**[13:48](https://www.youtube.com/watch?v=wflNENRSUb4&t=828s)** So that's gonna be in a folder called api, which has a folder called chat, and then in there, uh, with Next.js' conventions, we can define a post handler in a route.ts file.

**[14:01](https://www.youtube.com/watch?v=wflNENRSUb4&t=841s)** Uh, so again, that's s- a- app/api/chat/route.ts.

**[14:06](https://www.youtube.com/watch?v=wflNENRSUb4&t=846s)** And so one of the cool things, uh, going back to why you might wanna use this instead of just streamText out of the box, is that this allowed us to keep all of our agent definition in one place while having just the concerns for streaming from that agent in another place.

**[14:23](https://www.youtube.com/watch?v=wflNENRSUb4&t=863s)** And we've abstracted a lot of the complexities for that streaming into really that one line of code, this createAgentUIStreamResponse. Again, if you've used, um, the AI SDK before, what's happening here is literally the same as, uh, const result equals streamText.

**[14:42](https://www.youtube.com/watch?v=wflNENRSUb4&t=882s)** You have your streamText call, and then you return result.toUIMessageStream, um, or response. Uh, so it's effectively the same thing. Um, and on your agent, you h- also have myAgent.stream, which is your agent's streaming function.

**[15:03](https://www.youtube.com/watch?v=wflNENRSUb4&t=903s)** Um, so that gives us our way of-- And I'm gonna get rid of this. Uh, that gives us our way of actually calling our agent. You can see that our post handler is taking in some messages and just passing that in alongside our agent.

**[15:18](https://www.youtube.com/watch?v=wflNENRSUb4&t=918s)** And now we need to actually create a, a page, um, and a client to call that, uh, that agent or call that endpoint. So we can head to our page.tsx, our homepage, and replace it with the text that's here.

**[15:35](https://www.youtube.com/watch?v=wflNENRSUb4&t=935s)** And what we've got here is, uh, the infamous now useChat hook, which was actually the first component of the AI SDK when we launched, whatever, three, three years ago.

**[15:45](https://www.youtube.com/watch?v=wflNENRSUb4&t=945s)** Um, and this is managing all of our message state and then helping us send those messages off to our route handler. So we have-- we destructure messages, which will be our message store.

**[15:58](https://www.youtube.com/watch?v=wflNENRSUb4&t=958s)** It will all be on the client today. Um, error and the sendMessage function. Uh, we check if there is an error, and then otherwise, in our markup in the UI, we will map through the messages in our message state, and then for each message, we will map through the parts.

**[16:16](https://www.youtube.com/watch?v=wflNENRSUb4&t=976s)** Uh, and we can-- Have you used the AI SDK before? Is this the first? Okay. So, and, and you have as well, so. Um, or you haven't. This is the first time seeing.

**[16:25](https://www.youtube.com/watch?v=wflNENRSUb4&t=985s)** Okay, great. So I'll, uh, most of you guys have seen this, so I can fly through this. Um, but yeah, this is how we're rendering on the client. So we can now run pnpm run dev, and we should now...

**[16:38](https://www.youtube.com/watch?v=wflNENRSUb4&t=998s)** I think I... We should now be able to say hi

**[16:42](https://www.youtube.com/watch?v=wflNENRSUb4&t=1002s)** and get back our response. So we've got our, our chatbot, or our agent, as we should say, it's 2026, uh, ready, ready to go. Now, the first and most basic thing that we'll be wanting to update our agent is to change its behavior.

**[16:59](https://www.youtube.com/watch?v=wflNENRSUb4&t=1019s)** And one, like, very core way of doing that is altering its system prompt or its instructions. And you can do that with the AI SDK in your agent definition by passing in an instructions, uh, parameter.

**[17:17](https://www.youtube.com/watch?v=wflNENRSUb4&t=1037s)** So you can do that here. I can say, "Respond like a cowboy." Um, and now when I go back to our agent and I say, "Hi," we should see, "Howdy, partner.

**[17:26](https://www.youtube.com/watch?v=wflNENRSUb4&t=1046s)** How can I help y'all today?" With a nice cowboy emoji as well. Um,

**[17:32](https://www.youtube.com/watch?v=wflNENRSUb4&t=1052s)** so this goes back to I mentioned to Casper right at the beginning. Uh, what I wanted to do today is try and communicate, uh,

**[17:41](https://www.youtube.com/watch?v=wflNENRSUb4&t=1061s)** what I believe to be the core building blocks for building agents in 2026, which are an agent runtime, uh, being a way to build your, your harness effectively. So how do you manage the loop?

**[17:53](https://www.youtube.com/watch?v=wflNENRSUb4&t=1073s)** How do you manage context between the loop? That kind of thing. Uh, the tools itself that you're passing into that runtime, and then finally a computer, uh, or some kind of sandbox file system for the agent to be able to persist state or execute code, uh, within, within its run.

**[18:12](https://www.youtube.com/watch?v=wflNENRSUb4&t=1092s)** Uh, we'll call the runs being the work, the sessions that it's working on. And so, uh, this is like o- one of the building blocks, the instructions. I think a lot of folks kind of scoff their head at system prompt being something of 2023 when we were first really starting.

**[18:27](https://www.youtube.com/watch?v=wflNENRSUb4&t=1107s)** But we'll see today how we're going to use the instructions alongside those two other comp- to really, like, get the most out of an agent and really, uh, influence its behavior.

**[18:38](https://www.youtube.com/watch?v=wflNENRSUb4&t=1118s)** Um So that's the starting point. That's-- We've built our basic agent here. Uh, we're going to do the first thing that I think a lot of folks will wanna do is give the agent the ability to pull in more context in some kind of way.

**[18:55](https://www.youtube.com/watch?v=wflNENRSUb4&t=1135s)** Uh, basic thing that we can do today, because we don't have a great use case, is just bring in web search. Uh, so the way that we can do that is we're gonna jump back to the terminal.

**[19:03](https://www.youtube.com/watch?v=wflNENRSUb4&t=1143s)** Uh, I'm gonna stop my dev server here, and I'm gonna run this pnpm add [REDACTED:email_address]@openai. And the reason we're going to add the OpenAI provider, uh, is to be able to get the tool definition for something that's called a provider executed tool.

**[19:20](https://www.youtube.com/watch?v=wflNENRSUb4&t=1160s)** Now, there are roughly three types of tools. There are custom tools, and I can actually find this, uh, right here because this is a good help for me. Um, so there are three types of tools.

**[19:31](https://www.youtube.com/watch?v=wflNENRSUb4&t=1171s)** You've got custom tools, which are tools that you define yourself. Uh, you provide a description, you provide an input schema, and you provide an execute function. This is effectively giving the agent the ability to run any kind of arbitrary function that you wanna give it based on the context of the conversation.

**[19:50](https://www.youtube.com/watch?v=wflNENRSUb4&t=1190s)** Uh, we then have provider-defined tools. These are quite interesting. These are tools that an LLM provider will usually post-train their models to use effectively. So Anthropic has, like, a bash tool, which alongside all that Claude Code usage that is subsidized, uh, they are training to use a lot better.

**[20:09](https://www.youtube.com/watch?v=wflNENRSUb4&t=1209s)** Um, they also have, uh, a tool for computer use as well. And so the idea here is that you define what the agent should do when it calls it, but they've worked really hard on the description and the input schema to make sure that the agent is very effective at calling it.

**[20:27](https://www.youtube.com/watch?v=wflNENRSUb4&t=1227s)** The final type is, uh, provider executed, and these are tools that the, that exist in the LLM provider's infrastructure. And so, uh, the classic example of this is web search.

**[20:40](https://www.youtube.com/watch?v=wflNENRSUb4&t=1240s)** OpenAI has a web search tool. Anthropic has a web search tool as well. You don't actually provide the tool or the e- what should happen when the tool is called, but you kind of opt yourself into the LLM provider being able to use it.

**[20:55](https://www.youtube.com/watch?v=wflNENRSUb4&t=1255s)** And if the agent decides to use it, they will literally execute that on their server and add the tool result to the message state and return all of that back to you.

**[21:05](https://www.youtube.com/watch?v=wflNENRSUb4&t=1265s)** So the really nice thing about it is that we don't have to write any more code. Like, you get it out of the box. The bad thing about these provider executed tools is you're obviously tied to a, a single provider.

**[21:17](https://www.youtube.com/watch?v=wflNENRSUb4&t=1277s)** But for today, for this demo, uh, not so much of an issue and allows us to move quite quickly. Uh, and so what's happening when we, when we import the OpenAI provider here is that we're literally just using this to augment our request that's going off to OpenAI ultimately to include that opt-in flag, like, I want the

**[21:37](https://www.youtube.com/watch?v=wflNENRSUb4&t=1297s)** web search tool included. Um, so we will add that into our definition, our agent definition, and you'll see we remove our instructions as well. And actually, that is literally it for us to-- Well, I need to run the dev server as well, pnpm run dev.

**[21:57](https://www.youtube.com/watch?v=wflNENRSUb4&t=1317s)** But I can now jump back to my agent here and say, like, "When is AIE London, AI Engineer Summit London?" I think that's what this is called. And we'll see a long pause, terrible UI, but eventually we should see our response come back in here.

**[22:16](https://www.youtube.com/watch?v=wflNENRSUb4&t=1336s)** Our augmented context, our RAG bot, if you will [chuckles] using the old archaic language. Um, but our agent now has the ability to fetch in and pull in relevant context, uh, via web search.

**[22:29](https://www.youtube.com/watch?v=wflNENRSUb4&t=1349s)** And there are some cool things that we can do here. Uh, if you pass in an object into this, um, into this tool, uh, what is this? Like, factory function here.

**[22:42](https://www.youtube.com/watch?v=wflNENRSUb4&t=1362s)** You can actually specify things like the user location here. And so you can say type. I just use the, uh, language server to kinda help me here, but I can say that we're in London.

**[22:55](https://www.youtube.com/watch?v=wflNENRSUb4&t=1375s)** Uh, and that allows you to maybe get, like, uh, when is AI Engineer Summit? So we don't include London, and in theory, we'll get more London-oriented... Yeah, there you go.

**[23:08](https://www.youtube.com/watch?v=wflNENRSUb4&t=1388s)** So, like, that extra context, uh, or those parameters are now being passed into OpenAI, in, into the request that's going off to OpenAI ultimately.

**[23:18](https://www.youtube.com/watch?v=wflNENRSUb4&t=1398s)** Uh, so cool. We've got a way now of augmenting our context, and we've provided our agent with its first tool. Um, but the problem that we have, if we show this again, uh, when is AI Engineer Summit?

**[23:34](https://www.youtube.com/watch?v=wflNENRSUb4&t=1414s)** You guys already saw this, uh, I think. What did I do? When is AI Engineer Summit?

**[23:43](https://www.youtube.com/watch?v=wflNENRSUb4&t=1423s)** Is that there is nothing showing up in the UI right now. Uh, so user has no idea what's going on and, uh, while the agent is actually going through multiple steps there and calling a tool.

**[23:56](https://www.youtube.com/watch?v=wflNENRSUb4&t=1436s)** So what we really wanna do is actually render in our markup in this, uh, uh, page.tsx. We want to render for different, uh -- We want to render what should -- We want to describe what should be rendered in the UI when different tools are being used, specifically when our tool web search.

**[24:20](https://www.youtube.com/watch?v=wflNENRSUb4&t=1460s)** Uh, so we could go in here and we could say case, and then the AI SDK follows this convention of, uh, u- a prefix of tool-, and then you would specify your tool name.

**[24:31](https://www.youtube.com/watch?v=wflNENRSUb4&t=1471s)** So we'd go and we'd go to our agent and we see it's called webSearch. Uh, so we'd say tool-webSearch, and then we define some kind of markup here,

**[24:42](https://www.youtube.com/watch?v=wflNENRSUb4&t=1482s)** like, uh, let's see. Say, like, div called Web Search.

**[24:50](https://www.youtube.com/watch?v=wflNENRSUb4&t=1490s)** Oh my God, I'm typing. I haven't typed in months. Uh, and you can see now that our, our agent has called web search. Um, but this process is terrible.

**[25:00](https://www.youtube.com/watch?v=wflNENRSUb4&t=1500s)** Like, what if we n- wanted to see, like, what is the p dot, like, input? There's probably a query here that's going in, but it's typed as unknown. That's ugly.

**[25:10](https://www.youtube.com/watch?v=wflNENRSUb4&t=1510s)** We don't wanna do that. Um, so this is where I'm gonna delete all of that. That's why I typed it and it's not on the page. This is where we are going to leverage another really awesome component of the AI SDK, which is the end-to-end type system that we built.

**[25:27](https://www.youtube.com/watch?v=wflNENRSUb4&t=1527s)** Um, so the big assumption that goes through every single AI SDK API decision is, like, we want to have the agent definition being the source of truth that everything kind of inherits from and derives from.

**[25:41](https://www.youtube.com/watch?v=wflNENRSUb4&t=1541s)** So we spend a lot of time across tool calls, across the UI library, making sure that it can flow nicely. Uh, and so where we start, where we have to start with that is the atomic unit of state in our application, which is the message.

**[25:55](https://www.youtube.com/watch?v=wflNENRSUb4&t=1555s)** Um, and so we can get a typed message by using this type helper InferAgentUIMessage. Uh, so we're gonna jump back into our agent definition and pass in the type of our agent.

**[26:08](https://www.youtube.com/watch?v=wflNENRSUb4&t=1568s)** Now, this agent UI message is fully type-safe based on the tools that we pass. Um, and so we can now, if we head to the route handler, we can update the route handler to show that the-- to define that the messages coming in are of our custom UI message type.

**[26:29](https://www.youtube.com/watch?v=wflNENRSUb4&t=1589s)** But most importantly now, we can go back into the page, and we can type useChat as having my agent UI message.

**[26:39](https://www.youtube.com/watch?v=wflNENRSUb4&t=1599s)** And so what you'll notice, uh, once you've done that, and that's imported from our lib agent file. So when we scroll back down and we check for the different part types, we'll see that we should have our web search tool here now.

**[26:55](https://www.youtube.com/watch?v=wflNENRSUb4&t=1615s)** And if you were to go in here and check for the, um, the input and output types, you'll see that they are typed, which is very cool. So I'm not gonna bore you with trying to type out and build a component on the spot 'cause I can't design at all, um, and I don't think any of us

**[27:15](https://www.youtube.com/watch?v=wflNENRSUb4&t=1635s)** design anything really by hand anymore. But you'll see if we jump back, we now have a nice component in line for our web search. And we can try that out again and say, "Who is

**[27:27](https://www.youtube.com/watch?v=wflNENRSUb4&t=1647s)** Nico Albanese?" Sorry, kind of egoistic. But, um, now you can see our component has that pending state, which is really cool in line. Uh,

**[27:38](https://www.youtube.com/watch?v=wflNENRSUb4&t=1658s)** so what do we have next? That's augmented our context. Now on to, like, what I think is the most interesting component also in 2026, which is providing our agent with a computer, with a sandbox to interact with.

**[27:51](https://www.youtube.com/watch?v=wflNENRSUb4&t=1671s)** Um, and to kind of take a second here, we saw this really take off where internally we have an agent called [REDACTED:generic_id], which has access to all of our-- like the chat with your data that we were talking about, has access to pretty much all of the Vercel back- backend, our entire admin panel, all of Salesforce, all

**[28:13](https://www.youtube.com/watch?v=wflNENRSUb4&t=1693s)** of these kind of things. Uh, and the idea here was, I think it was our head of data who wanted-- was, was destroyed from getting tagged in everything, and he wanted naturally a replacement Slack bot that could do all of that, um, and help scale his team as well.

**[28:29](https://www.youtube.com/watch?v=wflNENRSUb4&t=1709s)** And there was a really interesting point where it went from, let's have all of this, this agent that has all of these tools, and it would use maybe five or, or ten of them at a time and return an answer that was kind of somewhat hallucinated, to when he added a file system to it and some instructions

**[28:50](https://www.youtube.com/watch?v=wflNENRSUb4&t=1730s)** there to say, "Okay, every single piece of work, every session that you do, you have like a scratch pad in the file system, which is where you're storing like an initial plan.

**[29:00](https://www.youtube.com/watch?v=wflNENRSUb4&t=1740s)** That becomes your reference for exactly what you should be doing in each step. And then you have a directory that's for your research, and you collect everything in there."

**[29:09](https://www.youtube.com/watch?v=wflNENRSUb4&t=1749s)** And there were two things that were happening there. For one, like the agent started fol- like actually following through and going through entire tasks because things weren't just being layered in this insanely long context window where the initial thing was getting, was getting thrown away.

**[29:26](https://www.youtube.com/watch?v=wflNENRSUb4&t=1766s)** Like the, the instructions there were, "Create this plan file," and in that plan file was the objective right at the top. And then right below the instructions were, "Follow this plan file to a T.

**[29:36](https://www.youtube.com/watch?v=wflNENRSUb4&t=1776s)** Check things off as you go." And all of a sudden now you have this fascinating thing where the agent is reading and pulling in and reminding itself at every single step, "Okay, this is my objective."

**[29:48](https://www.youtube.com/watch?v=wflNENRSUb4&t=1788s)** And so it's staying on track more. And at the end, you get this really great artifact that shows exactly what the agent did, what work went into it. Uh, and so it was kind of this emergent behavior that we saw where they were actually very good pairing this file system, whether it was a full computer or just

**[30:06](https://www.youtube.com/watch?v=wflNENRSUb4&t=1806s)** a Virtual file system, worked very, very well. Um, so we've now seen it across pretty much every agent that we build internally. We've got an agent for the GTM team.

**[30:16](https://www.youtube.com/watch?v=wflNENRSUb4&t=1816s)** Uh, we've got an agent, like I said, the data one. Um, we have a customer support one that pushed our customer support tickets down by like 90% with I think a 95% like...

**[30:27](https://www.youtube.com/watch?v=wflNENRSUb4&t=1827s)** There are people that were actually saying, "Thank you, thank you," which we, we haven't really seen before. All of these are backed and underpinned by this kind of file system backed agent approach.

**[30:38](https://www.youtube.com/watch?v=wflNENRSUb4&t=1838s)** And so that's what I wanted to show off today. Um, we are gonna be using a Vercel product for this, uh, Vercel Sandbox. And I have built a lot with different sandboxes over the years, and there's something really cool that is just shipping now that's in beta, which is called, um, named sandboxes, persistent sandboxes, and I think

**[30:59](https://www.youtube.com/watch?v=wflNENRSUb4&t=1859s)** I have them up right here. Uh, and that's what we're gonna be taking advantage of today. So one of the, uh- Issues that you have with sandboxes in general is that

**[31:12](https://www.youtube.com/watch?v=wflNENRSUb4&t=1872s)** unless you're using it on your computer, they are fundamentally ephemeral, right? Like, whether a provider has a, a sandbox that can live for 30 days or five hours, at the end, it's done.

**[31:25](https://www.youtube.com/watch?v=wflNENRSUb4&t=1885s)** Um, and so we were thinking about how we could work around those challenges, and what the team ended up coming up from is this really cool concept of, like, every sandbox has a name, and then every sandbox can have sessions.

**[31:40](https://www.youtube.com/watch?v=wflNENRSUb4&t=1900s)** And sessions are just instances of that underlying, like, sandbox item, we can call it. Um, and every time you, in your product or in your code, want to use a sandbox, you reference it by its name, and under the scenes, Vercel will either see if there's an active instance for that session and route you to that, or

**[32:02](https://www.youtube.com/watch?v=wflNENRSUb4&t=1922s)** it will spin up a new one optimistically and route you to that. So in your code, you simplify all of this life cycle management of, is my computer running?

**[32:12](https://www.youtube.com/watch?v=wflNENRSUb4&t=1932s)** Which one should I point to? I've written, we'll show, if I have time at the end, something I've been working on that I built out an entire, like, life cycle management system where I was literally, like, uh, tarring the entire file system after every single request and then storing in blob and then [chuckles] like spinning up new.

**[32:29](https://www.youtube.com/watch?v=wflNENRSUb4&t=1949s)** It was terrible, and this is just so much easier. So where we'll be getting to today is almost this kind of like, I hate to drop the OpenClaw thing, but like we will ha- be able to have this specific computer that we'll be able to reference throughout every single request.

**[32:46](https://www.youtube.com/watch?v=wflNENRSUb4&t=1966s)** Um, and behind the scenes, what will be happening is that Vercel will actually spin it down after a timeout, after inactivity, but it will snapshot the file system, so the state remains the same, and when you make subsequent requests, it will spin up a new one with that snapshotted state, so it effectively feels like the exact same

**[33:05](https://www.youtube.com/watch?v=wflNENRSUb4&t=1985s)** machine, which is really cool. Um, so this is in beta right now, uh, but I'm already using it a ton, and it's working really, really well. And we've got a lot more that's coming here.

**[33:15](https://www.youtube.com/watch?v=wflNENRSUb4&t=1995s)** So the first thing that we're gonna do is we're gonna jump... By the way, any questions so far?

**[33:20](https://www.youtube.com/watch?v=wflNENRSUb4&t=2000s)** Yeah.

**[33:20](https://www.youtube.com/watch?v=wflNENRSUb4&t=2000s)** Yeah, of course.

**[33:20](https://www.youtube.com/watch?v=wflNENRSUb4&t=2000s)** Sorry. I'm, I'm wondering, um, if you trim down because you have access to both sandboxes-

**[33:26](https://www.youtube.com/watch?v=wflNENRSUb4&t=2006s)** Yeah

**[33:27](https://www.youtube.com/watch?v=wflNENRSUb4&t=2007s)** ... do you trim down the messages that s- that goes from the user to the model, et cetera, so that it doesn't contain too much? Because you might not need everything, you know, the whole conversation-

**[33:40](https://www.youtube.com/watch?v=wflNENRSUb4&t=2020s)** Yeah

**[33:41](https://www.youtube.com/watch?v=wflNENRSUb4&t=2021s)** ... might not be useful or needs to be at some point.

**[33:44](https://www.youtube.com/watch?v=wflNENRSUb4&t=2024s)** Yeah. Great. Um, so the question, because I don't know if the mic picks it up, is like, do you... Ch- you're saying for every agent request, do you send the entire history?

**[33:54](https://www.youtube.com/watch?v=wflNENRSUb4&t=2034s)** Yes. I, I think that's the default, um-

**[33:58](https://www.youtube.com/watch?v=wflNENRSUb4&t=2038s)** With useChat? Yes. So that is a default, um, is right here. When we make every single request with sendMessage, this is going to send the entire-- this is gonna take the entire message history in the route and send that over to your agent.

**[34:15](https://www.youtube.com/watch?v=wflNENRSUb4&t=2055s)** Um, now you'll always want to send or...

**[34:20](https://www.youtube.com/watch?v=wflNENRSUb4&t=2060s)** That's a bold claim. Uh, you will y- y- your, your message history is your context, right? Going into, to, into this, into your agent. And so that will always want to be something

**[34:35](https://www.youtube.com/watch?v=wflNENRSUb4&t=2075s)** bigger, right? Like as much of your conversation history as you would like. But sending over the wire all of those messages every single time is not really something that you'll do.

**[34:46](https://www.youtube.com/watch?v=wflNENRSUb4&t=2086s)** And so the m- the more classic pattern is sending just the most recent message here, and you can do that in your client with, uh, prepare. I think it's in the...

**[35:02](https://www.youtube.com/watch?v=wflNENRSUb4&t=2102s)** God, I don't write code anymore, so I can't remember what the name is. Uh, it's probably on the transport, which is new, and then we have, uh, in here.

**[35:14](https://www.youtube.com/watch?v=wflNENRSUb4&t=2114s)** Where is it? Oh, we're not importing anything from AI. From AI. Uh, I'll just show you very quickly. Actually, you know what I should be doing is just show you in the docs.

**[35:24](https://www.youtube.com/watch?v=wflNENRSUb4&t=2124s)** That's even better. [chuckles] I don't know why I'm trying to type this all out. Um, basically what we will do here is you can specify to just send the most recent message, and then you fetch the, all of the messages on the server in your endpoint, and you put those together and send those to the model.

**[35:45](https://www.youtube.com/watch?v=wflNENRSUb4&t=2145s)** But where I think you're, where you're leaning is more around like the context thing, right? You don't wanna send old irrelevant things to the model.

**[35:55](https://www.youtube.com/watch?v=wflNENRSUb4&t=2155s)** Yes.

**[35:56](https://www.youtube.com/watch?v=wflNENRSUb4&t=2156s)** Right? Like the context engineering side of things of like pruning stuff and, and making things go away. Is that where you're going or?

**[36:02](https://www.youtube.com/watch?v=wflNENRSUb4&t=2162s)** Yes, exactly.

**[36:02](https://www.youtube.com/watch?v=wflNENRSUb4&t=2162s)** Yeah. Um, so that's where things get harder to do, uh, more from a...

**[36:12](https://www.youtube.com/watch?v=wflNENRSUb4&t=2172s)** They're, they're simple to do with SDK, but it, it requires trade-offs, um, and it requires decisions from the developer that we don't necessarily impose from the framework. So we have a few approaches that you can do here.

**[36:27](https://www.youtube.com/watch?v=wflNENRSUb4&t=2187s)** Uh, they're all based on using, or most of them are based on using, uh, two things. For one, in, um,

**[36:36](https://www.youtube.com/watch?v=wflNENRSUb4&t=2196s)** behind the scenes, what's happening in our endpoint here is that we're actually taking our UI messages, these messages, and we use, uh, a function under the hood called convertToModelMessages, which strip away a lot of the UI, um, specific like timestamps, IDs, and all of that kind of stuff.

**[36:56](https://www.youtube.com/watch?v=wflNENRSUb4&t=2216s)** Um, but under the hood as well, you can define this, I believe, to like i- ignore certain things, convert data parts to different structures, to ... alter your context that's coming in.

**[37:10](https://www.youtube.com/watch?v=wflNENRSUb4&t=2230s)** Um, so in general, like you own the messages that are coming in. So if you wanted to messages.map and like, uh, go through and say, uh, if m., if message role is, I don't know, uh, assistant and, uh, m.parts.includes, what is it?

**[37:32](https://www.youtube.com/watch?v=wflNENRSUb4&t=2252s)** Like, if there is a tool call, uh, this with the typing starts getting fun. What is the type here? Basically, you can go through and, and, and define it like, "I wanna strip out this type of tool call."

**[37:44](https://www.youtube.com/watch?v=wflNENRSUb4&t=2264s)** You can totally do that. Um, the, the way that we see

**[37:49](https://www.youtube.com/watch?v=wflNENRSUb4&t=2269s)** bigger code bases doing, uh, is actually using a function that we have called prepareStep, and this runs before... If we think about everything that was happening in our previous web search is like agent, we send a message that spins up a new assistant message.

**[38:09](https://www.youtube.com/watch?v=wflNENRSUb4&t=2289s)** In the first step of that assistant message, it called web search, and then it sent back-- It basically, the agent runtime took all of that context and then decided what to do next.

**[38:19](https://www.youtube.com/watch?v=wflNENRSUb4&t=2299s)** And it could have used web search again, could have used the computer or whatever it might be. But each of those are like individual steps. And with the AI SDK, you can listen in.

**[38:30](https://www.youtube.com/watch?v=wflNENRSUb4&t=2310s)** You have this callback for -- that runs before every single step, and then this allows you to modify any of the parameters going into that specific step. So what do you get in here?

**[38:43](https://www.youtube.com/watch?v=wflNENRSUb4&t=2323s)** You get like the messages, the context, the model that you're using, the step number, and any of the, like the steps data, what has happened. Um, and then in here you can literally return any of those top level parameters.

**[38:54](https://www.youtube.com/watch?v=wflNENRSUb4&t=2334s)** So you could return a completely different message state for like if, uh, let's say if step number,

**[39:05](https://www.youtube.com/watch?v=wflNENRSUb4&t=2345s)** step number equal or is greater than 20, you could basically take in just... Where is it? These are the messages that are actively in running. You could say messages.slice and take the, just the last five.

**[39:20](https://www.youtube.com/watch?v=wflNENRSUb4&t=2360s)** And so in this way, you now have running at the beginning of every single step, you've got this sliding filter that is only taking the most recent five messages.

**[39:31](https://www.youtube.com/watch?v=wflNENRSUb4&t=2371s)** Now, this is a very interesting like long rabbit hole that we can go down because I've been thinking about this a lot. Uh, I was telling Casper before, like I, I've been working on a coding agent for a few months now that I have it like yesterday it ran for, uh, I wonder if I can find the

**[39:48](https://www.youtube.com/watch?v=wflNENRSUb4&t=2388s)** exact photo, but like it ran for 104 minutes in, in one single turn. Uh, let's see if we have the exact

**[39:58](https://www.youtube.com/watch?v=wflNENRSUb4&t=2398s)** so I can prove to you. These are all my screen [laughs]. I think it was right here. Yeah, 104 minutes it ran for, used 316 tool calls, changed 29 files, and it used only 32% of GPT-5.4's, um, context window.

**[40:16](https://www.youtube.com/watch?v=wflNENRSUb4&t=2416s)** I have zero compaction running on this, and I think this is like kind of a hot take today 'cause everyone's got like their own systems where they're... I, I previously had-- I was stripping away tool calls that were earlier on in the message history when I hit a certain threshold so that I would stay between 40% and

**[40:36](https://www.youtube.com/watch?v=wflNENRSUb4&t=2436s)** 60% of the token window or the context window. Um, but you have a really big problem that comes up when you do that, which is you invalidate the, the input cache every single time you do that.

**[40:48](https://www.youtube.com/watch?v=wflNENRSUb4&t=2448s)** Um, which I think is like, is, is, it's like a, oh shit, yeah [laughs]. Like, of course. Um, but just it was important when the token windows I think were like 400K.

**[41:01](https://www.youtube.com/watch?v=wflNENRSUb4&t=2461s)** So when I, when I was first building this main models I was using was Opus with I think the 400K token window and GPT-5.3-Codex, both 400K token windows.

**[41:12](https://www.youtube.com/watch?v=wflNENRSUb4&t=2472s)** And so you would hit that 40% pretty quickly. But with these million token windows,

**[41:19](https://www.youtube.com/watch?v=wflNENRSUb4&t=2479s)** I'm not seeing as much of an issue. So what I'm building instead for it is more of the... Or are two things. One, uh, more comprehensive like I have sub-agents implemented here, and we can talk about that a lot as well, like taking dedicated pieces of work that can be somewhat independent and putting them off of the

**[41:40](https://www.youtube.com/watch?v=wflNENRSUb4&t=2500s)** main context thread and then like returning just a thousand tokens, which is a summary of whatever the objective was and bring that back in. So that's just like efficient use of the context window in a session.

**[41:52](https://www.youtube.com/watch?v=wflNENRSUb4&t=2512s)** Um, but also having like a dedicated tool, uh, the Amp, the folks at Amp did a really cool implementation of this, is giving the agent a handoff tool, which at a certain point agent can call, generate some kind of context that it wants to pass into a fully new m- uh, thread and that is, that becomes like

**[42:14](https://www.youtube.com/watch?v=wflNENRSUb4&t=2534s)** the main thread to start off with. And so I,

**[42:19](https://www.youtube.com/watch?v=wflNENRSUb4&t=2539s)** I feel as, as much as you can push into sub-agent territory is the best because these, uh, summarization, this compaction by agent summariz- or by LLM summarization is lossy.

**[42:32](https://www.youtube.com/watch?v=wflNENRSUb4&t=2552s)** Like you saw the, there was the [laughs], the infamous Twitter thread of I think the head of, one of the heads of AI at, at Meta AI who let her, who asked her OpenClaw like, "Can you archive like emails from yesterday?"

**[42:47](https://www.youtube.com/watch?v=wflNENRSUb4&t=2567s)** And it just deleted her entire inbox. And she was like asking, telling it to stop and it was like, "No, um, um, you asked me to do this. I'm gonna keep going."

**[42:57](https://www.youtube.com/watch?v=wflNENRSUb4&t=2577s)** And the reason why was because there were so many emails that were brought in by an inefficient tool. Put that in, that triggered auto compaction and the emails overwhelmed her initial instructions and so her initial instruction that was, "Don't do this," was gone And so, like, that's what scares me a lot about...

**[43:20](https://www.youtube.com/watch?v=wflNENRSUb4&t=2600s)** Like, I don't have a great system for whether you just keep the user messages and strip out everything else. I don't know. But that's my long tangent here. I can go into that a little bit more.

**[43:29](https://www.youtube.com/watch?v=wflNENRSUb4&t=2609s)** My whole point here trying to say is, like, I don't think having, having used this, my coding agent for 14 hours a day for every single piece of work that I've done in the last four months, compaction has not been an issue to me.

**[43:43](https://www.youtube.com/watch?v=wflNENRSUb4&t=2623s)** Um, and I, like I, I was showing you earlier, I have a 95%, uh, cache token read ratio on, on that as well. And that, to me, is like more valuable both in terms of like speed, performance, and, and cost.

**[43:59](https://www.youtube.com/watch?v=wflNENRSUb4&t=2639s)** But that long-winded, very long-winded, uh, rabbit hole for that, and we can go into that more as well.

**[44:06](https://www.youtube.com/watch?v=wflNENRSUb4&t=2646s)** But this is, this is like, this is how you would manipulate context between steps. Uh, and the last thing I'll mention here is like a lot of... We were very, um, intentional with this API being functional, right?

**[44:20](https://www.youtube.com/watch?v=wflNENRSUb4&t=2660s)** Like this is a function that runs on every single step rather than like returning a, uh, a new message array here and persisting that to the steps afterwards. Like this is very easy to reason about because this is a blank, like a, a, an empty function that starts at every single invocation.

**[44:40](https://www.youtube.com/watch?v=wflNENRSUb4&t=2680s)** Your messages coming in here are the aggregated set of messages throughout. And it also gives you, like when you do persist at the very end, you know that you're getting like the full message history at the end.

**[44:53](https://www.youtube.com/watch?v=wflNENRSUb4&t=2693s)** Sorry. Is that helpful?

**[44:55](https://www.youtube.com/watch?v=wflNENRSUb4&t=2695s)** Yes, exactly.

**[44:55](https://www.youtube.com/watch?v=wflNENRSUb4&t=2695s)** Cool. All right. Um, and this is good as well because I know I'm kind of doing kind of basic stuff, and you guys have already used it, so please do stop me with interesting questions like that.

**[45:06](https://www.youtube.com/watch?v=wflNENRSUb4&t=2706s)** I'm happy to, to blabber. Um, so we're gonna do... We're getting to the fun part now. We have-- I think we installed the beta, right? Uh, no, we didn't.

**[45:17](https://www.youtube.com/watch?v=wflNENRSUb4&t=2717s)** So we're gonna go through, and we're gonna run this command pnpm add @vercel/sandbox@beta.

**[45:26](https://www.youtube.com/watch?v=wflNENRSUb4&t=2726s)** And then, um, we are going to create a new lib file

**[45:32](https://www.youtube.com/watch?v=wflNENRSUb4&t=2732s)** called sandbox.ts. And like I was explaining before with these, um, persistent sandboxes, we're just gonna create a function that leverages this functionality. So we pass in a name, and then it's gonna check if that sandbox exists.

**[45:46](https://www.youtube.com/watch?v=wflNENRSUb4&t=2746s)** If it does, it will return that. Otherwise, it will create it and return that sandbox instance.

**[45:52](https://www.youtube.com/watch?v=wflNENRSUb4&t=2752s)** Uh, so we've got that set up. Now, this is some new stuff that I don't think any of you would seen if you haven't used, uh, AI SDK 6 before.

**[46:02](https://www.youtube.com/watch?v=wflNENRSUb4&t=2762s)** So we've been using the ToolLoopAgent, and we've been calling it just like this, pass in our agent, pass in our messages. But very rarely is your-- is the only thing dynamic in your agent your context.

**[46:17](https://www.youtube.com/watch?v=wflNENRSUb4&t=2777s)** Like a lot of the time, there is different c- there are different structured inputs that should be changing the way that your agent behaves. A lot of the time, like the classic example I give here, if you have a customer support agent, one of the classic things that you'll want coming into that is like the customer ID

**[46:35](https://www.youtube.com/watch?v=wflNENRSUb4&t=2795s)** and like maybe their, their, um, [lip smacks] what do you call? The customer type, whether they're enterprise or hobby, for example, with Vercel. And then the behavior of that model might change based on that.

**[46:48](https://www.youtube.com/watch?v=wflNENRSUb4&t=2808s)** If you're running a system for hundreds of thousands of people, maybe you're an airline. I think you're, you're in travel, right? Or no?

**[46:54](https://www.youtube.com/watch?v=wflNENRSUb4&t=2814s)** Yeah. I was in construction.

**[46:55](https://www.youtube.com/watch?v=wflNENRSUb4&t=2815s)** Construction. So tr-tra-travel works. We'll, we'll use that for now. Imagine you're British Airways and you've got a chatbot, and you are serving hundreds of thousands of customers every day with your chatbot.

**[47:06](https://www.youtube.com/watch?v=wflNENRSUb4&t=2826s)** And maybe a blue member who's like the bottom of the thing, you wanna give them GPT-5.4 mini, but for gold member, you wanna give them GPT-5.4 pro or something like that.

**[47:17](https://www.youtube.com/watch?v=wflNENRSUb4&t=2837s)** These are like structured inputs that fundamentally alter and augment the behavior. And the way that we used to do that before is like functional style. You'd say const createAgent, and you'd have some kind of input that would change.

**[47:33](https://www.youtube.com/watch?v=wflNENRSUb4&t=2853s)** You'd have your input here that would ultimately like change the behavior, and you're doing if statements and all that kind of stuff. And so we saw that and thought like these are, uh, [chuckles] it's frustrated some people online, which I didn't realize it would.

**[47:46](https://www.youtube.com/watch?v=wflNENRSUb4&t=2866s)** Uh, these are call options. They change the way that... They're options that you pass at call time that change the way that the model, um, behaves. And, uh, so the way that you can define those is with a call option schema that you pass into your agent definition.

**[48:06](https://www.youtube.com/watch?v=wflNENRSUb4&t=2886s)** Uh, so I'm gonna copy over all of this code right here, and I may strip away some of it, so it's just easier to, to see. So we'll, maybe we'll close this off and focus just on the callOptionsSchema.

**[48:20](https://www.youtube.com/watch?v=wflNENRSUb4&t=2900s)** So what we want for our agent that is gonna be like this agent with a computer is it should take in a sandbox in each invocation, right? And the agent is going to interact with that sandbox.

**[48:33](https://www.youtube.com/watch?v=wflNENRSUb4&t=2913s)** So we define a Zod object for our call options expected, um, and it's going to be an instance of our sandbox class from the Vercel sandbox.

**[48:46](https://www.youtube.com/watch?v=wflNENRSUb4&t=2926s)** We can then pass in that call option schema into our ToolLoopAgent definition. And if we were to go to our route, you can see in our createAgentUIStreamResponse, there is an options key.

**[49:01](https://www.youtube.com/watch?v=wflNENRSUb4&t=2941s)** And in there, we now have this typesafe, uh, options object that we need to pass in. You can see we've got an error here. Our options expect a sandbox.

**[49:10](https://www.youtube.com/watch?v=wflNENRSUb4&t=2950s)** Checking in. Hi.

**[49:12](https://www.youtube.com/watch?v=wflNENRSUb4&t=2952s)** Howdy.

**[49:13](https://www.youtube.com/watch?v=wflNENRSUb4&t=2953s)** Sorry. Oh.

**[49:13](https://www.youtube.com/watch?v=wflNENRSUb4&t=2953s)** No worry.

**[49:14](https://www.youtube.com/watch?v=wflNENRSUb4&t=2954s)** I didn't know you have capacity at Windows. I hope you put it away.

**[49:16](https://www.youtube.com/watch?v=wflNENRSUb4&t=2956s)** Okay. Yeah. Um- So we have our call option schema. Now we, like we actually need to do something with our call options, and what we're gonna do here, we're gonna-- This isn't gonna make a ton of sense right now, but it will as we go into it.

**[49:32](https://www.youtube.com/watch?v=wflNENRSUb4&t=2972s)** We want to have our sandbox available within our agent runtime for any tool to use. And the way that we're gonna do it is with a kind of loaded term here, is something called context within [chuckles] the, uh, within the AI SDK agent runtime.

**[49:51](https://www.youtube.com/watch?v=wflNENRSUb4&t=2991s)** And what the context is, is this is more similar to React context than it is agent context. And so if you're familiar with React context, you have a provider, and any component within that nested, uh, component tree can access random arbitrary values within that.

**[50:09](https://www.youtube.com/watch?v=wflNENRSUb4&t=3009s)** And so this is the same idea, is that you can pass in any kind of arbitrary data, variables, functions, whatever they might be, into this object, and then you can access it in your tool runtime, in your tool execute functions.

**[50:24](https://www.youtube.com/watch?v=wflNENRSUb4&t=3024s)** So what we're doing here is we're saying our agent now expects a sandbox to come in every single time it's used. And then the first time it's called, this prepareCall function will run.

**[50:35](https://www.youtube.com/watch?v=wflNENRSUb4&t=3035s)** It runs only once, the first time that our agent is called. And then it's going to take that sandbox off of the call options and inject it into our runtime context, this runtime state that you have across agent invocations.

**[50:53](https://www.youtube.com/watch?v=wflNENRSUb4&t=3053s)** Uh, sorry, not across agent invocations, across the entire agent run within across steps. So that's, that's the big thing. Um, and I know this, this is, this is a lot right now.

**[51:04](https://www.youtube.com/watch?v=wflNENRSUb4&t=3064s)** We'll, we'll see it in a second. It will make a lot more sense, um, because we are gonna define our first tool.

**[51:11](https://www.youtube.com/watch?v=wflNENRSUb4&t=3071s)** So we're gonna define a tool, uh, called in a file called tools.ts, and this is going to be a Bash tool. Now, we feel very strongly that Bash is all you need.

**[51:23](https://www.youtube.com/watch?v=wflNENRSUb4&t=3083s)** In a lot of cases, these agents are really, really good at writing Bash commands. And so, uh, we actually for this whole session are going to have just this one tool, Bash, that is gonna do everything for us.

**[51:36](https://www.youtube.com/watch?v=wflNENRSUb4&t=3096s)** So how do you define a tool with the AI SDK? You guys have all used AI SDK before, but there are three components. Description, super important, like can't overstate it enough.

**[51:46](https://www.youtube.com/watch?v=wflNENRSUb4&t=3106s)** This is what the model uses to decide whether to use your tool, um, and can also influence how it uses your tool. Then input schema, obviously this is what that tool needs in order to run.

**[52:00](https://www.youtube.com/watch?v=wflNENRSUb4&t=3120s)** And then we have the execute function, and this is the code that will be executed every single time the agent uses it. And so now you'll see where the context comes in.

**[52:08](https://www.youtube.com/watch?v=wflNENRSUb4&t=3128s)** This is an argument on the second, uh, the second argument of the execute function that you can pull off in your tool runtime, access any of that, um, any of that runtime state, and then run commands.

**[52:22](https://www.youtube.com/watch?v=wflNENRSUb4&t=3142s)** So this is that cool way of your tool is effectively like, uh, wholly independent from the agent it's interacting with, but expects this input to come in, uh, and then can, can use it.

**[52:38](https://www.youtube.com/watch?v=wflNENRSUb4&t=3158s)** And we have a cool update coming to AI SDK 7 which actually adds typing for the context, and it types the main, uh, context on the top level agent.

**[52:50](https://www.youtube.com/watch?v=wflNENRSUb4&t=3170s)** So if you were to pull in a, a tool that expects some kind of context, that will then throw an error in your agent definition for saying like, "You need to provide this," which is really cool.

**[53:00](https://www.youtube.com/watch?v=wflNENRSUb4&t=3180s)** Um, and directly as a result of me pestering Lars for three months as I've been using this pattern a ton. Um, but so what we have under the scenes is like we're literally just pulling off the sandbox from the context, running our Bash command that the agent generated, and then returning the standard out, any errors, um, and

**[53:19](https://www.youtube.com/watch?v=wflNENRSUb4&t=3199s)** then the exit code. So we could jump back and head back to our agent, which I don't think is running, so we'll run pnpm dev.

**[53:29](https://www.youtube.com/watch?v=wflNENRSUb4&t=3209s)** And we could say like run ls, run ls -la.

**[53:34](https://www.youtube.com/watch?v=wflNENRSUb4&t=3214s)** Nope. Why aren't we-- Oh, huh. You see? It's not working, uh, because we haven't provided the sandbox, of course. Um, if I followed instructions, I would've known that. Uh, the next step, which is...

**[53:49](https://www.youtube.com/watch?v=wflNENRSUb4&t=3229s)** Well, there are two steps that are quite important. One, we need to actually give our-- I was going way ahead of myself. We need to give, um, our tool to our agent.

**[53:58](https://www.youtube.com/watch?v=wflNENRSUb4&t=3238s)** So we're gonna head back to our agent definition. I'm just gonna replace it all, and you'll see that now on line 21, we are passing in our Bash tool that we just created.

**[54:09](https://www.youtube.com/watch?v=wflNENRSUb4&t=3249s)** And then most importantly, we actually need to update our route handler to get said sandbox and pass it in to the agent run. And so we're gonna do that with our, uh, helper function that we created before, createOrGetSandbox, specifying a sandbox name.

**[54:27](https://www.youtube.com/watch?v=wflNENRSUb4&t=3267s)** So this is the, this is just a random ID. I-In an application, you'd have these names tied probably to a user's name or to a session, um, and that becomes this persistent sandbox that you can use across invocations.

**[54:42](https://www.youtube.com/watch?v=wflNENRSUb4&t=3282s)** Uh, so we get our sandbox here, you can see, and then we pass it in to our call options. You see again, if you didn't pass this in, we would get an error 'cause it's, uh, end-to-end type safe, and who doesn't love end-to-end type safety?

**[54:57](https://www.youtube.com/watch?v=wflNENRSUb4&t=3297s)** So the final thing that we're gonna wanna do, uh, you can-- It will work right now, but you obviously need to wait and you don't see the terminal actually, like the, the commands running in line.

**[55:08](https://www.youtube.com/watch?v=wflNENRSUb4&t=3308s)** So we can actually define a component for our Bash tool, which we'll do, uh, here by providing a case for tool-bash. Uh, so I'm gonna jump to back to the page.

**[55:20](https://www.youtube.com/watch?v=wflNENRSUb4&t=3320s)** I'm gonna copy this in and we can look at this again. So before we had, we have what should be rendered if the model generates a text, um, or model or the user Has some text.

**[55:31](https://www.youtube.com/watch?v=wflNENRSUb4&t=3331s)** What should be rendered in the UI if the model uses web search? And then finally, what should be rendered in the UI if the model uses Bash? Uh, and this obviously I didn't create because it both looks good and, um, and it works [chuckles].

**[55:49](https://www.youtube.com/watch?v=wflNENRSUb4&t=3349s)** So we can say run ls -la, and now we should see our terminal that's spun up. It's running the command, and we'll see returned that we are in a Vercel Sandbox.

**[56:03](https://www.youtube.com/watch?v=wflNENRSUb4&t=3363s)** So this is like, uh, I know this is kind of a small... This is a small leap for us today, but a huge jump for our agent to be able to now have this.

**[56:12](https://www.youtube.com/watch?v=wflNENRSUb4&t=3372s)** Uh, but you'll notice, and I go back to instructions and behavior, if I said, "What do you see?"

**[56:24](https://www.youtube.com/watch?v=wflNENRSUb4&t=3384s)** The agent is like oblivious. It now knows that it's got a Bash tool, but it doesn't really know when to use it, how to use it, what to use.

**[56:33](https://www.youtube.com/watch?v=wflNENRSUb4&t=3393s)** Um, and so this is when we could literally say we could jump into our agent's instructions here and say, "You are, uh, an agent with a computer you can access with Bash.

**[56:48](https://www.youtube.com/watch?v=wflNENRSUb4&t=3408s)** If the user asks what you can see, use ls," something like that. This is terri-terrible system prompt, but you can be like, "What do you see?" Naturally, like it's going to start using the computer a little bit more.

**[57:05](https://www.youtube.com/watch?v=wflNENRSUb4&t=3425s)** Um, this is not hugely helpful right now. I think a natural progression to having access to a file system is like, let's store stuff in it, right? Um, and the pretty natural next step for storing things with an agent is memory.

**[57:23](https://www.youtube.com/watch?v=wflNENRSUb4&t=3443s)** I think a lot of people are thinking about what's the ideal memory? My hot take here is that memory is a file that you store in your sandbox, and you have some kind of actual deterministic code for pulling that in, injecting it into the system prompt, and then potentially having some kind of structure in your file system

**[57:43](https://www.youtube.com/watch?v=wflNENRSUb4&t=3463s)** for different memory types. So you'll have like a core memories.md, which is the stuff that gets sent in every single turn. And in there are probably some information like for, uh, to search conversation history, it's stored in conversations.jsonl or something like that.

**[58:00](https://www.youtube.com/watch?v=wflNENRSUb4&t=3480s)** But the point being the file system becomes this playground, this environment for you to store in a structured way a lot of this information. And the beauty here is that these agents are so good at generating Bash commands that they can use things like find, like ls, like grep, like Glob, all of these kinds of things.

**[58:20](https://www.youtube.com/watch?v=wflNENRSUb4&t=3500s)** Um, so we're gonna... Our final thing that we're gonna play around with here is adding this concept of persistent memory. So, uh, I'm gonna copy this in quickly in here.

**[58:34](https://www.youtube.com/watch?v=wflNENRSUb4&t=3514s)** I, I explained the basic idea of what I was thinking about, which is like, let's have a file in our file system called memories.md. Uh, the agent will know to put new memories inside there, and then we'll actually in that prepareCall, which runs once before every single agent run, let's fetch that file and just inject it

**[58:56](https://www.youtube.com/watch?v=wflNENRSUb4&t=3536s)** into the system prompt, into the instructions with some kind of context around it. So that's what I'm doing here. I'm fetching the memories.md. I'm getting the, the string itself, and then I have the instructions from before.

**[59:07](https://www.youtube.com/watch?v=wflNENRSUb4&t=3547s)** You're a coding agent with access to a computer. You have a memories.md file that you can read and write to. You should always add any facts the user shares to memories.md.

**[59:16](https://www.youtube.com/watch?v=wflNENRSUb4&t=3556s)** And then if we have any memories, here are your memories. Otherwise, no memories yet. And we could even add something like, uh, no, actually that's fine. We can go like this.

**[59:25](https://www.youtube.com/watch?v=wflNENRSUb4&t=3565s)** And so now I could say, "Hey, my name is Nico." Again, really kind of dumb, dumb examples here, but we'll see the, the beginning of it. User's name is Nico.

**[59:35](https://www.youtube.com/watch?v=wflNENRSUb4&t=3575s)** And now if I refresh and I say, "Hi,"

**[59:42](https://www.youtube.com/watch?v=wflNENRSUb4&t=3582s)** we'll see that it's doing some behavior that we don't want, which is it's adding some kind of arbitrary like user greeted with hi.

**[59:50](https://www.youtube.com/watch?v=wflNENRSUb4&t=3590s)** That, but you can see that it did regardless, like it had Nico in the file system. I could say something here like, uh, "Don't record every...

**[1:00:04](https://www.youtube.com/watch?v=wflNENRSUb4&t=3604s)** Only record important memories."

**[1:00:07](https://www.youtube.com/watch?v=wflNENRSUb4&t=3607s)** You say always add any fact, and it was a fact that you supported the file.

**[1:00:11](https://www.youtube.com/watch?v=wflNENRSUb4&t=3611s)** Y- you're, you're absolutely right.

**[1:00:13](https://www.youtube.com/watch?v=wflNENRSUb4&t=3613s)** Exactly.

**[1:00:14](https://www.youtube.com/watch?v=wflNENRSUb4&t=3614s)** Important facts the user shares. Only record important memories. Let's try it. You see this, this explains what's broken with most agents is that like me, even as a native English speaker kind of, uh, writes conflicting instructions that an agent will obviously take very literally.

**[1:00:32](https://www.youtube.com/watch?v=wflNENRSUb4&t=3632s)** So I say hi, and now hopefully [laughs] it's done it again. So, so you see like this is so much of this. This is also like a kind of a dumber model, uh, with...

**[1:00:44](https://www.youtube.com/watch?v=wflNENRSUb4&t=3644s)** Or no, we moved up to GPT-5.4, so it's not even. Uh, I would say, "Don't,

**[1:00:51](https://www.youtube.com/watch?v=wflNENRSUb4&t=3651s)** don't save greetings." And this is bad 'cause you obviously, this is like the pur- the pink elephant. You don't really want to mention behavior you don't want it to do because it's now activating parameters, and we don't really know what it's doing.

**[1:01:03](https://www.youtube.com/watch?v=wflNENRSUb4&t=3663s)** But let's [laughs] uh, let's see.

**[1:01:07](https://www.youtube.com/watch?v=wflNENRSUb4&t=3667s)** You're feeding it the memory.

**[1:01:08](https://www.youtube.com/watch?v=wflNENRSUb4&t=3668s)** Fuck. [laughs] That is [laughs] it really... Uh, so, uh, that doesn't... Yeah, exactly. The fact that it-

**[1:01:15](https://www.youtube.com/watch?v=wflNENRSUb4&t=3675s)** You named the memory file.

**[1:01:16](https://www.youtube.com/watch?v=wflNENRSUb4&t=3676s)** Nuke my memories. Uh, so let, let's get rid of...

**[1:01:21](https://www.youtube.com/watch?v=wflNENRSUb4&t=3681s)** Delete them Okay, great. Let's remove the... So now, I mean, this is the, this is kind of the fun part of building this, is like we're, we're literally trying to get this kind of machine to use this persistent state.

**[1:01:38](https://www.youtube.com/watch?v=wflNENRSUb4&t=3698s)** And you'll see that I, I find this so co- having built so much with sandboxes now, the fact that we just have that ID, that name, and it's just persisting whether it's alive or whether it's actively running or not, but we have that persistent state is really cool.

**[1:01:52](https://www.youtube.com/watch?v=wflNENRSUb4&t=3712s)** I did work on some prompts before that do make the memory system better. Uh, so you could see, "Do not save trivial interactions like greetings, small talk, or information that can be derived from the code base itself."

**[1:02:04](https://www.youtube.com/watch?v=wflNENRSUb4&t=3724s)** So we're gonna copy this over and see how this does. Um, and now hopefully when we go, "Hi." I've also made this added system prompts here to make it a little bit more inquisitive.

**[1:02:16](https://www.youtube.com/watch?v=wflNENRSUb4&t=3736s)** So a bit like OpenClaw's, like onboarding was like, "What's your name? What do you do?" So I'm like, "Hi, I'm, I'm Nico." Um, and so now it's adding user's name.

**[1:02:26](https://www.youtube.com/watch?v=wflNENRSUb4&t=3746s)** What do you do? I work on... Why am I doing this? I work on the AI SDK at Vercel. I don't know why I was typing so much today.

**[1:02:35](https://www.youtube.com/watch?v=wflNENRSUb4&t=3755s)** Uh, so then we get that added, and now when I pop into a new chat, "Hi." Like we've got that memory that's persisted over these states. Now, another really cool thing that you can start doing just by leveraging the bash that we have here is using something we already have in the environment and something the agent is

**[1:02:58](https://www.youtube.com/watch?v=wflNENRSUb4&t=3778s)** already very good at, which is generating code and executing code. And so a classic thing that you'll see, which is I think is why OpenClaw was so exciting and why agents have really taken off this year, is this idea of agents modifying or extending themselves.

**[1:03:14](https://www.youtube.com/watch?v=wflNENRSUb4&t=3794s)** And a big part of that is less about modifying itself, but it's about like creating these, giving it the feedback loop and the environment where it can build, run code, evaluate the output, and, uh, and iterate on that.

**[1:03:29](https://www.youtube.com/watch?v=wflNENRSUb4&t=3809s)** And I think that's also why coding has become naturally like the first place this has really gone crazy is like we've got compilers, we've got type checkers. It's like it is the perfect environment for that, uh, basically REPL, uh, loop.

**[1:03:42](https://www.youtube.com/watch?v=wflNENRSUb4&t=3822s)** Um, but so I've added another kind of thing here that telling the agent if there are any repeatable tasks, like make a Python script out of it, and then inject those Python scripts into or the description of it into the end of our memories.md and use that as like a core or, or use that to decide what

**[1:04:04](https://www.youtube.com/watch?v=wflNENRSUb4&t=3844s)** to do next. So if the user asks you to get the weather, make a weather script, and if the user asks to get the weather again, use that script that you already have access to.

**[1:04:14](https://www.youtube.com/watch?v=wflNENRSUb4&t=3854s)** And this is like these are the building blocks of this agent that learns, that builds what, builds on itself as we go. And so we can give this a go.

**[1:04:22](https://www.youtube.com/watch?v=wflNENRSUb4&t=3862s)** We can see how it will do. Um, if we say, "Get the weather in London," uh, use Python. I mean, this is a... I'm gonna force it a little bit here given we're doing a demo, uh, and we'll see what it does.

**[1:04:38](https://www.youtube.com/watch?v=wflNENRSUb4&t=3878s)** So it's gonna write some Python here. And we'll see it's, it's gotten the weather,

**[1:04:45](https://www.youtube.com/watch?v=wflNENRSUb4&t=3885s)** and now it's added that to our, our memories.md.

**[1:04:50](https://www.youtube.com/watch?v=wflNENRSUb4&t=3890s)** And it's pretty cool. Like this was all one assistant turn just using bash, and now it's got this tool for, for getting the weather. So now we could see get weather in SF.

**[1:05:05](https://www.youtube.com/watch?v=wflNENRSUb4&t=3905s)** Let's try. Will it work? And look, it used, it used-- It is not -11, uh, because it got Quebec, Canada for some reason. We'll have to modify it, uh,

**[1:05:19](https://www.youtube.com/watch?v=wflNENRSUb4&t=3919s)** slightly. Yes, do this. Do this. Oops. I probably broke everything here. Um, amazing it actually worked. Okay. So it's 12 degrees Celsius, but you can see now like we've got this, um, I prefer...

**[1:05:36](https://www.youtube.com/watch?v=wflNENRSUb4&t=3936s)** See, it's cool. Like the m- more that it's asking, the more that it's building itself, the more that it's learning about what I like. And now in this computer, this is like my agent's dedicated playground and workspace for it to help me out with anything.

**[1:05:50](https://www.youtube.com/watch?v=wflNENRSUb4&t=3950s)** So that was the basis for what I wanted to go through today. What I did wanna show you is like what you can...

**[1:05:58](https://www.youtube.com/watch?v=wflNENRSUb4&t=3958s)** I've, I've built a very complex agent system on top of these exact patterns that I use now every single day to get my work done. Um, so I wanted to, I mean, shill.

**[1:06:12](https://www.youtube.com/watch?v=wflNENRSUb4&t=3972s)** This is coming out later today. I'm holding myself to that. And this is effectively like a Cursor background agent, uh, but using those concepts that we had today. So it uses AI SDK, uses that exact pattern, um, uses, um, AI gateway for inference, uses workflow so it can run infinitely, and each of the steps are durable.

**[1:06:36](https://www.youtube.com/watch?v=wflNENRSUb4&t=3996s)** So each LLM step is matched to a durable workflow step, and if any step fails, it literally retries until it gets, um, it gets a, a result. Um,

**[1:06:49](https://www.youtube.com/watch?v=wflNENRSUb4&t=4009s)** and yeah, this also builds on that, uh, what we were talking about before with sub-agents. So like I can create any new session, um, and be like... Yeah, we have to finish.

**[1:07:01](https://www.youtube.com/watch?v=wflNENRSUb4&t=4021s)** I'm done anyway. Uh, this is more me showing off. But, um, spin up a, uh, sub-agent to explore this project

**[1:07:10](https://www.youtube.com/watch?v=wflNENRSUb4&t=4030s)** and, um, after it creates, 'cause this is on my hotspot so it's a little bit slow.

**[1:07:20](https://www.youtube.com/watch?v=wflNENRSUb4&t=4040s)** Kind of see effectively what I'm trying to show is like this, this, uh, pattern scales to a pretty large system, uh, and to show you like this is being used by, uh, so yeah, we've got sub-agents spinning up, um, and this runs in the background.

**[1:07:37](https://www.youtube.com/watch?v=wflNENRSUb4&t=4057s)** Like this is being used by 23 people at Vercel. I've put three and a half, 3.8 billion tokens through this, uh, in the last like month or two. That cache read ratio I was telling you I'm very proud of, 90, 91%, uh, responsible for

**[1:07:55](https://www.youtube.com/watch?v=wflNENRSUb4&t=4075s)** close to 350 PRs, although this doesn't include all of them that closed. Um,

**[1:08:01](https://www.youtube.com/watch?v=wflNENRSUb4&t=4081s)** and yeah, and you'll see like this will, if we go back here, has resumable streams and our, you can see our sub-agent was going off finding, searching all of this stuff off of the main thread.

**[1:08:13](https://www.youtube.com/watch?v=wflNENRSUb4&t=4093s)** Used 30,000 tokens, but just returned like 500 at the very end. So that keeps us within literally 7,000 tokens for the main like agent thread. So yeah.

**[1:08:26](https://www.youtube.com/watch?v=wflNENRSUb4&t=4106s)** And this hopefully will be out later today.

**[1:08:29](https://www.youtube.com/watch?v=wflNENRSUb4&t=4109s)** I'm, I'm obviously here if you guys have questions afterward if we're getting kicked out. Um, yeah. [clapping] [outro jingle]
