---
title: "GitHub Copilot: The World's Most Widely Adopted AI Developer Tool"
video_id: "uhoPM-ABuV0"
url: "https://www.youtube.com/watch?v=uhoPM-ABuV0"
upload_date: "2025-02-06"
date_precision: "exact"
duration: "29:49"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4194
---

# GitHub Copilot: The World's Most Widely Adopted AI Developer Tool

[Watch on YouTube](https://www.youtube.com/watch?v=uhoPM-ABuV0) · uploaded 2025-02-06 · 29:49 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/uhoPM-ABuV0-github-copilot-worlds-most-widely-adopted-ai))

## Transcript

**[00:00](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=0s)** [upbeat music] So good morning, everybody.

**[00:15](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=15s)** Good morning.

**[00:16](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=16s)** There we go. My name's Dave Burnison. I'm a senior DevOps advocate with GitHub, and I wanna talk today about GitHub Copilot and demo a little bit of everything that Copilot is today because it has...

**[00:33](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=33s)** The capabilities have grown a lot now over the last, uh, two, three years. So how many, how many of you are using GitHub Copilot today?

**[00:43](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=43s)** Okay, looks like, uh, half to two thirds kind of a thing, kind of a ratio or so here. So yeah, as we get started, we can see GitHub Copilot started out just as generating code in the IDE with Copilot Individual.

**[01:01](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=61s)** Then we launched Copilot Business into GA. Uh, shortly after that, year and a half ago, I guess that would be, we launched Copilot Chat. So now not only could you ask Copilot to generate code for you, but you could take somebody's existing code.

**[01:21](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=81s)** Maybe they didn't write very good comments in their code. Shocker, right? Say, "Hey, Copilot, explain that code to me," or, "Help me simplify that code." So many more ways to use GitHub Copilot.

**[01:33](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=93s)** And then just this February, we launched GitHub Copilot Enterprise, being able to not only use Copilot in your IDE of choice, but also right on github.com itself, have Copilot help you generate pull request summaries or tap into information that may be stored in your knowledge bases and ask Copilot questions,

**[01:58](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=118s)** uh, and things like that, and use a lot of the same chat features right there. And I'll also talk about some of the things that, um, we're launching. Uh, right now we've got in beta and, and technical preview and, and such.

**[02:13](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=133s)** So as most of you know, uh, GitHub Copilot is there to be your AI pair programmer, help you, uh, generate code based on comments and things. Now, the thing about Copilot Individual and Copilot Business, it lives and runs as extensions in Visual Studio Code, GitHub Codespaces, which is Visual Studio Code running inside the browser, the JetBrains

**[02:38](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=158s)** IDEs like PyCharm and IntelliJ, and Visual Studio. And a key thing about this is it doesn't actually matter where your code lives, right? The code hopefully lives on GitHub, GitHub Enterprise Cloud, but the code could live in Bitbucket or Azure DevOps, even in Team Foundation Version Control.

**[02:59](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=179s)** It doesn't even have to be Git-based version control, and you can still take advantage of everything that Copilot Business and Copilot Individual have to offer. So I am gonna play through a little, little video of the basics here because there's a couple of things I wanna point out.

**[03:15](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=195s)** This is just a two-minute video.

**[03:17](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=197s)** Let's see how Copilot can make me a more productive developer. I'm using Django Python, which like most programming languages and frameworks, is supported by Copilot. Django is a framework for creating line-of-business applications, and the first step is to create my model classes, which is typically tedious.

**[03:36](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=216s)** What I'm gonna do instead is describe, using natural language, what I need my model to look like. That gray italicized text is Copilot generating the appropriate code. It creates the class definition and the full class across multiple lines of code.

**[03:55](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=235s)** Copilot is also context-aware. It saw the fact that I created a speaker class, and once again goes, "Well, speakers need to do something," and it generates a talk class for me.

**[04:07](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=247s)** That entire class, all of those lines of code, was generated for me automatically by Copilot. There was one thing I didn't necessarily want here, which is it's allowing for speakers and talks all to be deleted.

**[04:24](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=264s)** I wanna modify that, so I go back to Copilot, ask it for a new suggestion, and it generates one. Finally, I wanna add on a code for the talk which matches a particular pattern.

**[04:38](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=278s)** Normally, at this point I would go running off to Stack Overflow to look up how to write this regular expression. Instead, I describe in natural language what that pattern is supposed to look like, and Copilot generates all of the appropriate code for me.

**[04:55](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=295s)** This allows me to stay in the zone and focus in on the more important aspects of writing code.

**[05:04](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=304s)** All right, now I know that's a very basic demo, and most of you who are using Copilot have seen it and used it in this way, but still there's some key things to point out here.

**[05:14](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=314s)** It's called GitHub Copilot. It's not called GitHub Autopilot. You know, this is not gonna replace developers. We still need that person in the middle, and there was a great example here of that.

**[05:27](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=327s)** You know, when it generated, uh, the, the, in the talk class, initially it was allowing speakers to be deleted even when talks existed. So he wiped out that line.

**[05:40](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=340s)** Con- he continued the conversation with Copilot, added that additional comment to say, "Hey, no, don't allow speakers to be deleted when talks exist," and then he was able to get, you know, exactly what he needed in this case.

**[05:56](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=356s)** Now, another thing, there's, there's actually an opportunity here in this, in the, even in this little demo to talk about prompt crafting or prompt engineering You know, when, when he was adding this talk code, he didn't just say, "Add a talk code."

**[06:13](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=373s)** He was more specific, right? He said, "With a format of three letters, a dash, and three numbers." And that w- allowed him to get back the regular expression that he needed.

**[06:26](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=386s)** So the, you know, part of prompt crafting is that specificity in your comments, in your requests and things. But another key element here is he was able to stay in the flow.

**[06:38](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=398s)** He didn't have to leave the IDE and go to find some regular expression documentation or do a, a Google search or anything like that to figure out that syntax.

**[06:49](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=409s)** He got that in a matter of seconds. So you can see, in a second actually, you know, so you can see just how much this can improve productivity and keep you in the flow and things like that.

**[07:01](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=421s)** Now, next we la- ... Oh, so here's some ... At the end, I'll have a link where you can find a lot of these resources, uh, and things. And at some point after this session, I'll put a PDF up there so you've also got all of these, uh, links and things.

**[07:19](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=439s)** But we got several resources now to learn about prompt crafting. You know, this is not something where you need a week-long boot camp or anything like that. Just an hour or two of, you know, w- it'll take less than an hour to understand prompt crafting, but then just kind of playing around with it yourself to get a

**[07:35](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=455s)** better feel, how do you get more accurate suggestions for the context that you're in and everything? And then next, we launched GitHub Copilot Chat. So we went from just typing in comments in code to having a chat panel right inside the IDE.

**[07:53](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=473s)** So now I can do things like, "Hey, give me an overview of the entire solution. Uh, help me write automated tests. Explain this code to me. Help me find and fix the bugs in my code and stuff."

**[08:05](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=485s)** So let's see a little demo of that

**[08:06](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=486s)** Copilot is great for giving you code suggestions inline as you type, but there was no way to easily ask questions or provide additional context until now. Copilot Chat lets you have a much richer pair programming experience right in Visual Studio and Visual Studio Code.

**[08:22](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=502s)** It can suggest tasks based on your code. For example, here I have some code I've inherited with a bunch of regular expressions in it, but it's pretty poorly documented.

**[08:31](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=511s)** Let's ask Copilot what they do. Oh, looks like we have validation for email addresses, phone numbers, and strong passwords. Makes sense. But let's ask for help to make this code a bit more readable for the next person.

**[08:44](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=524s)** I'll type, "Make this code more readable." Not bad, but I'd like some more, so let's ask Copilot to separate out the validation functions and add more comments.

**[08:58](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=538s)** Okay, great. That's much better. The code is now in separate functions with the comments, and the variables have much more meaningful names. This is gonna be a lot easier to maintain going forward, so let's bring it over.

**[09:12](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=552s)** Now let's take a look at some code that isn't working and see if Copilot can help me figure out why. I'll ask Copilot to propose a fix for the bugs in my code.

**[09:24](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=564s)** Now, Copilot's determined by looking at my comment and comparing it to the code that I was treating the data as comma-separated in my code. But in my comment, I was saying it was space-separated.

**[09:36](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=576s)** It's also noticed from the comment that I was returning the values in a different order, and it's adding some error checking for me that it typically sees with this type of code.

**[09:47](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=587s)** Okay, so let's bring this code over and run it. And yep, that works. Brilliant. While we're here, let's ask Copilot to create us some unit tests so we don't accidentally break this code again.

**[09:59](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=599s)** Perfect. Copilot's analyzing the code paths we take in our code and using the context from the comment to generate a set of unit tests for the branches of logic it sees.

**[10:09](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=609s)** It's a great start for us, so we could take this, copy it over into a test function, and then build that out over time. But let me show you one last thing.

**[10:17](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=617s)** With chat functionality right in your editor, it's so much easier to stay focused and on task. You can ask for help about coding right where you are. You can even have a conversation with Copilot to learn more.

**[10:30](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=630s)** Let's ask for an example here. However, we're deliberately constraining the prompt to ensure we only have questions that we detect has an intent around programming. If we stray outside of this, it'll politely decline.

**[10:44](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=644s)** So yeah. While Copilot can help, you're, you're on your own as far as figuring out what's for dinner. So,

**[10:52](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=652s)** so yeah, you can see there he was able to have the code explained to him, generate comments for the code, refactor it, uh, debug code, write unit tests for it, all from working right inside of GitHub Copilot Chat.

**[11:08](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=668s)** So we added a lot more capabilities there. Now, we made a pretty big splash at Microsoft Build last month talking about GitHub Copilot Extensions. So this brings the world's knowledge into the most widely adopted AI developer tool.

**[11:29](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=689s)** And through a growing partner ecosystem, Copilot Extensions are gonna enable developers to build and deploy to the cloud where the, with natural language with their preferred tools and services.

**[11:41](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=701s)** You know, a lot of third parties out there, MongoDB and, and, um, Octopus Deploy, and DataStax and, and, and lots of others understand that GitHub is the place that developers wanna be.

**[11:56](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=716s)** So the developers can stay in the flow now with GitHub Extensions. You can access information and things, uh, from a lot of these other third-party systems directly from GitHub Copilot Chat.

**[12:13](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=733s)** And so you can see we had a, an initial set of partners here, and actually I'm gonna play through one of the little demos here that, so that, that link there, and again, all, this'll all be provided, uh, at the end, uh, takes you to this blog post where we made the announcement, and I'm gonna play the,

**[12:35](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=755s)** uh, Octopus Deploy demo. [upbeat music]

**[12:42](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=762s)** The Octopus extension for GitHub Copilot allows developers to maintain a state of flow by querying the state of their deployments from the same tools they use to write their code.

**[12:52](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=772s)** In this example, we have a Node.js web application. We will commit and push changes to our Git repository and track those changes through the GitHub Copilot Chat interface. We'll make a small change to the index page, save those changes, and then push those to our repository.

**[13:08](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=788s)** Once pushed, the GitHub Actions workflow will trigger a build and initiate a deployment to Octopus Deploy. We can then track the deployment through the Octopus extension for GitHub Copilot.

**[13:19](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=799s)** We can view the high-level status of deployments to all environments with a text-based dashboard.

**[13:25](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=805s)** So you can see he asked there, "Hey Octopus Deploy, show me the dashboard." And again, without breaking the flow, right inside of GitHub Copilot Chat, he's getting this information to see, okay, have the changes been deployed all the way to production yet?

**[13:41](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=821s)** Let's look at the versions and see. No, the latest version is not yet in production. So getting all of this valuable information without leaving, uh, your flow.

**[13:53](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=833s)** Useful items in the deployment logs, like URLs, can be extracted. We can use the comprehension ca-

**[13:59](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=839s)** Actually, in the interest of time, we'll ju- we'll just stop there 'cause there's definitely other things that I want to, uh, cover. But yeah, you c- you can see that full demo if you go to github.blog and look for the Copilot Extensions blog post, and we'll have links to that, uh, available, uh, later.

**[14:18](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=858s)** So in February, we launched GitHub Copilot Enterprise. So now, not only are you able to do all of this inside of your IDE, but bringing it to GitHub Enterprise Cloud and adding new capabilities, like building a Bing search right into, uh, the chat and everything, be-

**[14:43](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=883s)** being able to tap into knowledge bases of information that you have, uh, and everything. So for this, I'm actually gonna do a live demo, if I can find... Here we go.

**[14:59](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=899s)** So here I am on GitHub. Uh, let me reload this.

**[15:11](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=911s)** Get logged in here. There we go. So I'm on [REDACTED:url], you know, where, where we have our repositories and everything, and you can see here now, we actually have, uh, the chat available to us right inside of github.com.

**[15:31](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=931s)** So I can come in here, and I can ask general questions. Like let's say I'm starting a new project and I know we wanna put feature flags into our solution.

**[15:43](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=943s)** So I could say, "How do I..." Whoops. If I type my little shortcut right here, "How do I get started with feature flags here at GitHub?" Now, if I don't specify that I wanna search our knowledge bases, I'm gonna get a very generic answer.

**[16:01](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=961s)** Choose a feature flag library, integrate that library, uh, and, and, and such. But now we have the capability to add in your own knowledge bases. So knowledge bases are collections of markdown files that are stored right inside of your repos themselves.

**[16:23](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=983s)** So if I say, "Hey, I, I want as context to look at the GitHub engineering documentation," and then I ask that same,

**[16:35](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=995s)** ask that same... Well, yeah, I should br- pulled out my other keyboard. This keyboard's a little sticky. Come on now.

**[16:53](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1013s)** There we go. "How do I get started using feature flags here at GitHub?" Now I'm gonna see a different answer with more specifics based on GitHub Engineering's, uh, documentation and everything.

**[17:08](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1028s)** So, and actually, this is still somewhat generic. It's, it's, it, but it is referencing documentation from our, uh, from our knowledge base. So I'm gonna do this again, 'cause I typically get a little different answer there.

**[17:31](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1051s)** There we go. Now my shortcut's working. There we go. This is more what I was hoping to see. So now it's giving me specifics. You know, it's saying, "Hey, we use the Flipper fr- Framework here internally."

**[17:49](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1069s)** So it's showing me specifics about here's what I need to actually put in my code to get started with feature flags.

**[17:57](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1077s)** So that's using knowledge bases. All right, now I'm gonna flip over to another environment. This environment uses enterprise-managed users, so let me do a refresh here, 'cause I'll have to re-log in.

**[18:12](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1092s)** There we go So yeah, I have a separate identity under enterprise-managed users, 'cause now this is for everything internal. You know, this is a walled garden to ensure that I, nobody can accidentally take a private repository and make it public, uh, and things like that.

**[18:33](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1113s)** So a lot of the security that enterprises are looking for. But in this case I have... This is, this is, uh, Parts Unlimited, uh, website. So if I open up,

**[18:48](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1128s)** and if I open up the website, it's a site for selling auto parts, right? And how many recognize Parts Unlimited?

**[18:58](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1138s)** Anybody ever read The Phoenix Project by Gene Kim? Okay. Yeah. Parts Unlimited was the fictional company that was in that book. But anyway, um, yeah. So Parts Unlimited started out as a brick and mortar store in the Washington area.

**[19:17](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1157s)** So right now sales tax is kinda hard-coded to sales tax for Washington, but that, that's not what we want. Now that we're an e-commerce site, we have to be able to calculate sales tax wherever the buyer lives, right?

**[19:33](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1173s)** So I'm gonna bring up GitHub Copilot Chat here, Enterprise Chat, and ask where...

**[19:43](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1183s)** Come on, if my keys will cooperate. Where in this repo do we have code that calculates sales tax?

**[19:54](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1194s)** So it'll take a moment, but it's looking... So something you,

**[19:59](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1199s)** something to notice here is it's saying, "This repository has been indexed for improved understanding and accuracy." So with GitHub Copilot Enterprise, you go through and pick what repos you want to index for these types of searches.

**[20:14](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1214s)** So it's telling me, yes, there's the DefaultShippingTaxCalculator.cs file that includes this CalculateTax function. And I'm actually going... Oh, come on.

**[20:29](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1229s)** Well, there we go. I'm gonna copy CalculateTax there. But then it's also showing me who the other callers are of CalculateTax. So I, I get a good picture, you know, of how this is, uh, working throughout the entire solution, uh, or repository.

**[20:48](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1248s)** So we can open that file up and we'll see, okay, here's CalculateTax and yeah, in fact it is hard-coded right now to certain tax rates. So 7.5% sales tax for state of Washington.

**[21:05](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1265s)** That might even be out of date. Um, but now I'm gonna ask Copilot, this is where kinda like the, the Bing, built-in Bing search comes into play. Are there any public APIs out there that I can use to calculate sales tax in any postal code?

**[21:23](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1283s)** So now it's gonna come back with, uh, a, a list of APIs that I could use here.

**[21:32](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1292s)** Free sales tax API, tax APIs, uh, Sales Tax USA,

**[21:39](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1299s)** Avalara, et cetera. So now I wanna leverage GitHub Copilot Enterprise to say, "Hey, what would that CalculateTax function look like if I wanted to use, let's say, the Aval- Avalara, uh, API?"

**[21:57](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1317s)** So the... But what I wanna do is first kinda set the context for Copilot. So I'm gonna say...

**[22:05](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1325s)** Now did that paste? Nope, doesn't look like it. Uh, see if I can spell it right. Calcu...

**[22:13](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1333s)** And see if my keyboard will cooperate. There we go. CalculateTax.

**[22:28](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1348s)** So now I'm telling Copilot that's the context that I'm talking about. So now I will say,

**[22:39](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1359s)** "How would this, how would I update this code to use

**[22:47](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1367s)** Avalara API?" All right, and you can see this, this is live demo responding in real time.

**[23:10](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1390s)** So now if we look here at the, the differences, I'll kinda z- try to zoom in here. Yeah, you can see where we were calculating, you know, the tax rate here hard-coded.

**[23:24](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1404s)** Now it is showing me how to... It's doing the same thing. It's still returning taxable times tax rate and all that, but here it is using that Avalara API and everything instead.

**[23:43](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1423s)** Now another key thing here, if I scroll down and look at some of the additional explanation it gave me, said, "Hey, there's one possible vulnerability here. You're, y- when you're working with an API like that, you're gonna have an API key that you have to store."

**[24:01](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1441s)** So it's telling me, "Make sure you do not hard-code that API key in your code. Make sure you store that in HashiCorp Vault or Azure Key Vault or GitHub Secrets or, or something like that."

**[24:15](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1455s)** So it's helping you with some of those security best practices, uh, as well along the way.

**[24:25](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1465s)** Couple more things and then kinda, uh, about five, six minutes left. So yeah, there's demos out there on YouTube for GitHub Copilot Enterprise and everything also. Oh, yeah, so that was the chat in the repository.

**[24:41](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1481s)** One other thing I wanna show you is

**[24:46](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1486s)** we, we have it now so that when we're looking at pull requests. So here's, here's an existing pull request. And I was kinda lazy when I first created this pull request.

**[24:58](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1498s)** I've got GitHub integrated with Azure Boards, so I referred to the Azure Boards user stories and, uh, work i- uh, tasks and stuff that I'm completing as part of this, but I didn't provide any other kind of a description.

**[25:12](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1512s)** Well, now with GitHub Copilot Chat, well, I can edit this, and you'll see we have the Copilot icon in here as well. So I could come in here and say, "Hey, Copilot,

**[25:28](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1528s)** generate a summary for me." So c- how many times do developers write nice summaries that anybody could read? You know, getting ready to c- review the code, uh, and everything.

**[25:41](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1541s)** Yeah, [chuckles] not very, not very often. But with Copilot, it's gonna look at all the changes that you've made, provide a nice summary paragraph, and then file by file, list out all of the changes.

**[25:54](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1554s)** There we go. Just took a few seconds.

**[25:58](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1558s)** So now I have a nice summary here, and then you can see, yeah, file by file, it's listing out each change in each file kind of a thing. So, and it makes it easy for developers then to provide a lot of information and, uh, you know, not have to spend a lot of time doing that.

**[26:19](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1579s)** Now, the other thing that you can do here when you're looking at a pull request, and we, we, we even have more coming with this.

**[26:28](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1588s)** Okay. Come on, internet, you can do it. There we go.

**[26:33](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1593s)** So I can go in and look at one of my changes. I'm gonna skip over this one for the moment. Yeah, let me just look at this change, and I can come in...

**[26:44](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1604s)** Whoops, that's not the- what I want. Here we go. You'll see the Copilot icon here too. Now, this is obviously a very simple change. We're just doing some rebranding of the website here.

**[26:54](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1614s)** But if this were more complex, you know, I could say Explain and have, uh, Copilot explain the change to me. So yeah, th- in this case, it's just that simple changing from Fabrikam to Contoso.

**[27:08](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1628s)** But if this were more complex, you know, the, the reviewer can look at this, look back at that user story and say, "Okay, by looking at the user story, I know what the intent was.

**[27:19](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1639s)** Now, does Copilot agree that the, what's actually implemented matches that intent?"

**[27:25](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1645s)** So that's another way to use Copilot Enterprise.

**[27:30](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1650s)** So we talked about the chat. We talked about searching the knowledge bases,

**[27:37](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1657s)** pull request summaries, and such. This, this works with... Copilot works with any language. The large language models have been built off of the vast majority of the open source code that's out there.

**[27:50](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1670s)** There's even COBOL code out there. So I found a COBOL, uh, a repository out there that has COBOL examples in it. So I said, "Hey, what, what does this code do?"

**[28:07](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1687s)** And GitHub Copilot was able to provide an explanation for me. You know, simple Fibonacci sequence. So you could then next prompt and say, "Hey, how would, what would that code look like in Java?

**[28:21](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1701s)** What would that code look like in C#?" Or something. So use this as a way to modernize your, your, uh, COBOL and other code. The next one is Copilot Workspace.

**[28:34](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1714s)** Ah, I ran out of time. I actually don't... Uh, let's see. Let's go...

**[28:43](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1723s)** All right, let me do this. I'm not sure if there's anybody coming in the room right away here at 11:15. Let me do this first, just in case there is somebody coming in next.

**[28:53](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1733s)** So if you wanna take a screenshot of this, uh,

**[28:59](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1739s)** URL, we have a page out there that has, I don't know, 15, 20 links to additional training, some of our key blog posts, and things like that that we've recently had.

**[29:14](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1754s)** And yeah, this will be dynamic. As more and more things come in, we'll, um, we'll add to that and everything. Uh, also, yes, we'll be at the GitHub booth, uh, where we can a- answer additional questions and, and things like that.

**[29:33](https://www.youtube.com/watch?v=uhoPM-ABuV0&t=1773s)** So yep, I see people moving on. Thank you very much for your time. So yeah, stop by the Microsoft booth and we'll show you Copilot Workspace. [outro music]
