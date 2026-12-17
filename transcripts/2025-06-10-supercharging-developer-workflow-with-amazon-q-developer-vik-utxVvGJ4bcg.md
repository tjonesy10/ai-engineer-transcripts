---
title: "Supercharging developer workflow with Amazon Q Developer - Vikash Agrawal"
video_id: "utxVvGJ4bcg"
url: "https://www.youtube.com/watch?v=utxVvGJ4bcg"
upload_date: "2025-06-10"
date_precision: "exact"
duration: "13:22"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2551
---

# Supercharging developer workflow with Amazon Q Developer - Vikash Agrawal

[Watch on YouTube](https://www.youtube.com/watch?v=utxVvGJ4bcg) · uploaded 2025-06-10 · 13:22 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/utxVvGJ4bcg-supercharging-developer-workflow-amazon-q))

## Transcript

**[00:00](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=0s)** Hi, everyone. I'm Vikash. I'm a Software Development Manager with AWS at Amazon.

**[00:05](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=5s)** I'm Linda. I'm a Developer Advocate at AWS, and in this video we're going to talk about the software development life cycle, and specifically how you can use GenAI throughout that life cycle.

**[00:17](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=17s)** We're going to focus on Amazon Q Developer, which is an AI coding assistant, and we're going to show you where you could use it in all the different parts of that.

**[00:25](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=25s)** So I'm going to throw to Vikash because he, as a manager, always gets a very common question regarding this.

**[00:31](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=31s)** One of the most common questions that I hear from the engineering team is how can they incorporate generative AI practices into their software development life cycle, or the SDLC?

**[00:42](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=42s)** For those of us who don't know what SDLC is, it's a process of building and releasing software to our, uh, customers. We generally start with a planning phase where we gather requirements, product feedbacks, et cetera.

**[00:55](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=55s)** Then we go to the create phase where we actually build the software app- application itself. Then we test it, do end-to-end testing, integration testing, penetration testing to make sure that the software that we are building is safe for our customers.

**[01:09](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=69s)** We then deploy it, and finally we maintain it and modernize it. Over time, depending upon the feedback, we go through this cycle all over again.

**[01:18](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=78s)** So let's get right into it. Amazon Q Developer is a coding s- assistant that is also in your IDE, can be even in your CLI and terminal. Actually also has a GitHub extension and can be also in different parts of the life cycle, right?

**[01:33](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=93s)** So I'm gonna show you where you could get started. One of the cool things is if you install it in the command line or the IDE, doesn't require an AWS account.

**[01:41](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=101s)** All you have to do is go to this page, click Get started for free, and choose which one you want. Once you do that, I'll just quickly show you, here you have an example of how it appears in Visual Studio Code.

**[01:51](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=111s)** Over here... And we're gonna build, don't worry. Here is the way it appears in the CLI. What we d- can do next is jump into the CLI version because that's the most lightweight version for you to install Amazon Q.

**[02:01](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=121s)** You all have a command line on your computer, and here you can do either the planning phase, or if you've already done the planning phase somewhere else, you can go straight into creating and coding.

**[02:12](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=132s)** So let's get into it.

**[02:14](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=134s)** I have an idea. Why don't we build a game for our viewers today? So this game is called 2048 or 2048. So we have multiple tiles. The goal of the game is to merge two tiles of the same number, and then the numbers double.

**[02:28](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=148s)** The goal is to reach a total of 2048, or 2048. So here if you see we are merging two tiles of two, they become four. We are merging two tiles of four, they become eight.

**[02:39](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=159s)** We are merging two tiles of eight, making them 16, and so on and so forth.

**[02:43](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=163s)** This is a really fun game to build. So I actually think let's get right into the CLI and try it out. So everyone has a command line, right? So in order to start Q, once you install it, we showed you where to install it.

**[02:54](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=174s)** Now Vikash gave me a challenge. We have to build this 2048 game. To start it, all I have to actually write is q. I press Enter. If you aren't sure what to do and how to use it, you can just type with natural language right now and start just talking to it also as a chat, also to

**[03:08](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=188s)** ideate. But if you want to see all the other options you have, you could do /help and you will see also that you have all these, uh, different commands, as well as MCP if you would like to use that, and other tips.

**[03:21](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=201s)** So for now, I want to build a 2048 game in Python.

**[03:28](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=208s)** Using FastAPI?

**[03:29](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=209s)** Yeah, let's do using FastAPI.

**[03:33](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=213s)** Uh, let's use Poetry.

**[03:34](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=214s)** Using Poetry. Let's see what it comes up with. So now it's giving me the plan. It's telling me, "Here's what I w- I'm, I'm going to do," and now I have an ability to either accept each step by pressing Y and Enter, or I can just do T and trust it.

**[03:49](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=229s)** Vikash, should we trust it?

**[03:51](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=231s)** I, I trust Q.

**[03:52](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=232s)** Of course, this is a demo. If you're building in production, we always recommend reviewing the code, but here we're gonna trust it and it'll start running. And now you can see how long each step is taking as well.

**[04:01](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=241s)** All right. So now while we were chatting, this was generating some 2048 code here. One thing I forgot, and check this out. One thing I forgot is, look, it's putting it in inside just my, my regular folder.

**[04:13](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=253s)** I actually want it to move the whole thing into my development folder. So guess what? I could actually asked it, "Can you move this project to my development folder?"

**[04:21](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=261s)** So now it will move it in there.

**[04:23](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=263s)** That's actually pretty nifty little hack.

**[04:25](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=265s)** Yeah, 'cause I always forget when I do this to [laughs] put it in the right place. All right. So now, uh, it's saying the p- the project's set up. You could see that here it appears in my development folder.

**[04:35](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=275s)** Awesome. I think this code actually looks good. I am really happy that it is using FastAPI rightly. It has a response model. It has created POST APIs.

**[04:45](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=285s)** Agreed. What's cool, Vikash, you could also use this in your IDE, right? And open the folder structure 'cause of course this is more coming out in the CLI, but you can use Q in your IDE of choice.

**[04:58](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=298s)** Given that my engineering team relies on VS Code, IntelliJ, Eclipse, um, and everyone has their own preferences, right? And Amazon Q Developer touches all these touchpoints, which makes it very seamless of an experience.

**[05:11](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=311s)** It even created a README, Vikash. Which part of the software development life cycle is that? [laughs]

**[05:17](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=317s)** Awesome.

**[05:19](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=319s)** So now it tells me what my project structure is, it created it in the development folder even though I only remembered midway, and it tells me how to run it.

**[05:26](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=326s)** I think this is a great start, but is it production ready? I w- I would say no too. Why don't we add unit test? Yes. So let's open it in the IDE.

**[05:36](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=336s)** So why don't we start with adding unit test to make sure that it's production ready? So let's start with that. I quickly open up in my IDE, and I start invoking my Amazon Q Developer agent for test, for generating unit test by invoking /test.

**[05:52](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=352s)** So here I'm doing /test. It automatically invokes the Amazon Q Developer agent, and it quickly starts looking at the code itself. Once it's done, let's look at the generated code.

**[06:05](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=365s)** Here we see it is able to understand all pieces of the code, and we have, I think, a good amount of test. It is amazing that it was able to also understand the state and created relevant test for the state management itself.

**[06:19](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=379s)** So I think this looks pretty, pretty robust. I generally use /test a lot. There's also a feature called /dev, which is for feature development. You can give it a prompt in the IDE.

**[06:30](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=390s)** It will automatically understand the entire project as context and build context-aware features for me. So let's go ahead and quickly ask Q to fix my bugs by just saying fix and giving the error message.

**[06:45](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=405s)** It quickly analyzed my code base, it figured out where the error is, gave me the code, I applied it, and now let's see what happens.

**[06:55](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=415s)** Voila. I have a working code for a game with unit test. Let's do one more thing. Why don't we generate documentations before we raise a pull request? So let's invoke the /doc, which is the Amazon Q Developer agent to generate documentation.

**[07:11](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=431s)** I go ahead, I quickly pass on /doc. I ask it to create a README. So initially, there was a README generated, but now that we have a code and we have unit test, I, I want to see how it does better.

**[07:23](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=443s)** So it quickly started my summarizing my code base, started going through my source files. So now I see a documentation. It is able to understand my source code. It gives me the instruction, which was pretty much the same last time as well.

**[07:36](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=456s)** This is interesting. Now my API endpoints also have relevant examples with my troubleshooting documentation, and it also gave me a data flow diagram of how my state is being managed.

**[07:49](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=469s)** And I think one of the next steps could be deploying or having a PR, but did you know also that Q is available inside GitHub, and you can actually build inside GitHub?

**[07:58](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=478s)** It has agents there, and I'm going to show you really quick that as well. So if you like to build on GitHub and not leave GitHub, you can also do that.

**[08:06](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=486s)** Awesome.

**[08:06](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=486s)** I'm gonna give you a quick overview. So head over to Q Developer in, in Marketplace in GitHub, and all you have to do is choose which repos you want.

**[08:14](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=494s)** You can put all or a few. And now you can actually either use an existing issue or create a new one. Apply a label. Here, let's say we're just doing development agent.

**[08:23](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=503s)** And based on that issue, it will generate code. It will tell you when the PR is ready, and you can then look at the files that were changed. And now if we wanna change something in the PR, you can actually add comments and request changes like I normally would in a review, and then request the changes so

**[08:41](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=521s)** it does it again. So you don't even have to leave GitHub. And then Q also automatically runs code scans and fixes it right in the PR. And so it's pretty awesome how you can use also agents right inside GitHub with Q.

**[08:55](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=535s)** And we talked about where we could code, which is IDE, CLI, GitHub. We're building this 2048, uh, uh, game. We even ran tests. We add documentation. So what's next in the life cycle?

**[09:08](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=548s)** So n- the next would be to deploy it to our cloud services already. So one of the most common things, and I'm guilty of it, is saying, "Works on my machine."

**[09:17](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=557s)** Right? To make this game- [laughs] ... an actual production ready, we'll deploy it into AWS console. And in the background, I use the /dev agent in the IDE to actually generate SAM scripts and deploy my application.

**[09:31](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=571s)** You, you know what's something interesting I found?

**[09:34](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=574s)** What?

**[09:35](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=575s)** That our application was actually not running the right way in production.

**[09:39](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=579s)** Oh.

**[09:40](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=580s)** Yes. So I need to investigate. So let's go ahead and do that. So here I come to my AWS console. I go into my CloudWatch. Let's first look at the Lambda where I deployed through SAM, and I'm d- looking at the logs, and I quickly see there's, is some import error happening in the Lambda itself.

**[09:59](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=599s)** Now I can start investigating the application directly in the console itself using Amazon Q Developer.

**[10:07](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=607s)** The Amazon Q Developer AI operations automatically starts looking at the log group and all the associated resources. It creates a topology and then figures out the root cause for me.

**[10:20](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=620s)** I don't have to spend time debugging. I can look at the graphs. I can figure out what's going on and come back and fix my application. It's so easy for developers to actually know what's happening rather than trying to find the right timestamp and create reports or incident reports for the team.

**[10:37](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=637s)** So this feature enables me to quickly look what, what's wrong in my application, and I can go back in time and go ahead and fix it. I think this...

**[10:47](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=647s)** I was happy with this report, so let's just go ahead and close the investigation. Taking this game to production, I think, uh, when we saw the errors and Amazon Q Developer helped us debug what's the reason, I think one of the takeaways for me in this particular situation is to think of infra upfront, how your application is

**[11:07](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=667s)** going to the customers. I think if that's something that we would have done early on, we wouldn't have-

**[11:12](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=672s)** Right

**[11:14](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=674s)** ... faced this-

**[11:14](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=674s)** I should have asked Q CLI to generate an IaC.

**[11:17](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=677s)** We should have thought about infra upfront.

**[11:18](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=678s)** We are both part of the software development life cycle, Vikash. [laughs] [laughs]

**[11:22](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=682s)** So we should have thought about it upfront. What was your takeaways?

**[11:27](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=687s)** My takeaway is kind of similar to yours, where we have to k- pre-plan. So that planning phase might have other things, and maybe one way to actually follow best practices is to actually ask...

**[11:38](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=698s)** Even in the CLI, we could say, "What is the best way for me to plan for something that's a bit more robust, right, and production ready, and follow best practices?"

**[11:46](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=706s)** And you can iterate before you ever actually have the code saved anywhere, right? Or like generate and iterate. So I think the planning part where you can, of course, if you're deploy- deploying to the cloud, use IaC.

**[11:58](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=718s)** And then being able to use and utilize Q in different ways for your use case in so many different locations is helpful. Of course, it's always you are the person planning, you're the manager, and AI just is just helping you with all these tedious tasks and almost becoming your assistant in so many places there.

**[12:13](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=733s)** So it's awesome you have it in all these different places, but of course, it's on you as we learn to [laughs] be able to, uh, do this responsibly. Um, and I love the security scans and the monitoring and observability 'cause I think it's helps a lot in mitigating issues, so.

**[12:27](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=747s)** Absolutely. One of the things that you rightly pointed out is as engineers and with generative AI and Amazon Q Developer, the planning phase might probably also include planning your prompts, because prompt engineering is going to be a very important skill set to make sure that you get desired outputs from the, uh, from the la- models and the

**[12:48](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=768s)** agents.

**[12:48](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=768s)** So for anyone who's watching this and wants to try Q, first of all, you could try it for free in the IDE. You could try it for free in the CLI.

**[12:55](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=775s)** You could try it for free in GitHub and so many different locations. So definitely give it a try. Play around with it yourself. So you could head over to aws.amazon.com/q/developer and get started building right over here.

**[13:08](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=788s)** If you wanna see what's new also, check out... There's updates coming through, so be sure to check that out. And if you have any questions, let us know in the comments.

**[13:17](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=797s)** And as always, happy building.

**[13:20](https://www.youtube.com/watch?v=utxVvGJ4bcg&t=800s)** Thank you.
