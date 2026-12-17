---
title: "How we hacked YC Spring 2025 batch’s AI agents — Rene Brandel, Casco"
video_id: "kv-QAuKWllQ"
url: "https://www.youtube.com/watch?v=kv-QAuKWllQ"
upload_date: "2025-07-30"
date_precision: "exact"
duration: "17:33"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3386
---

# How we hacked YC Spring 2025 batch’s AI agents — Rene Brandel, Casco

[Watch on YouTube](https://www.youtube.com/watch?v=kv-QAuKWllQ) · uploaded 2025-07-30 · 17:33 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/kv-QAuKWllQ-we-hacked-yc-spring-2025-batchs-ai))

## Transcript

**[00:00](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=0s)** [upbeat music] So yeah, who's ready to hack some agents?

**[00:17](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=17s)** Yeah? Oh, wow. All right. So [chuckles] let me first introduce myself a little bit. I'm Rene. I'm the CEO of Casco. We're a YC company, and we specialize in red teaming AI agents and apps.

**[00:28](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=28s)** And so we spent, uh, I, I spent my previous time at AWS working on AI agents, but I've always really loved working on AI. In fact, there's a video of me ten years ago building voice-to-code, and I won Europe's largest hackathon by doing that.

**[00:44](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=44s)** And so I would talk to it, say, "Build me a blog post," and it would generate the sites. And it was actually-- It was kinda fun. Like, it did, uh, things like, um, yeah, uploading pictures from San Francisco, and you can see how horribly slow the APIs were back then.

**[00:58](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=58s)** And I'm gonna-- about to give you a nightmare by showing you the architecture diagram of that thing. Um, but yeah, it kinda did the job, and this was, like, ten years ago.

**[01:06](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=66s)** Obviously, back then was no generative AI, and these things were extremely difficult to do. Um, but it is-- it really gave me a glimpse of what the future could look like even back then as technology gets better, right?

**[01:18](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=78s)** So obviously, many things have changed. Two months ago, I quit AWS and worked out of, uh, the garage with my co-founder, and, uh, we got into Y Combinator. So yay!

**[01:27](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=87s)** That's awesome. And so from there, we also looked into how else have things evolved. Well, this was my, um, architecture diagram from back then. You could see there was three different cloud providers, including IBM Watson, which was, like, forefront at the time.

**[01:41](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=101s)** No, it was-- It's true. And, uh, w- before it was like, uh, Microsoft LUIS, which was like some natural language understanding things. And you can see it was just a lot of, like, piecing things together, and that was already kind of difficult to do.

**[01:54](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=114s)** But nowadays, we see the stacks normalize significantly more, right? I think this is probably what the average agent stack looks like these days. Got some sort of front end.

**[02:05](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=125s)** You talk to an API server that talks to an LLM, connects up with tools, and then you have a bunch of data sources associated to it. So this kind of normalization of agent stacks are actually really good.

**[02:15](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=135s)** That, like, makes many things easier. Definitely better than my hackathon project ten years ago. Um, but we need to think about the security posture around these systems. And my general impression over the last, uh, last few years is like primary discussions around LLM security, really like, hey, is it, um, can you do prompt injection?

**[02:34](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=154s)** Can we get it to do harmful content? Um, which is all really important. But the reality with security is you need to look at all the different arrows in your system.

**[02:45](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=165s)** And that is typically where real damage happens, right? And so this is really agent security, and that is what I wanna talk about today. Now, one thing is, like, why did we even hack a bunch of agents?

**[02:59](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=179s)** That's kind of a weird thing to do. Um, the answer is, quite frankly, you know, we wanted to launch internally at Y Combinator and wanted a splashy headline. [laughs] And so we're like, "Uh-oh, what do we do?"

**[03:10](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=190s)** And fun fact, we have the second highest upvoted launch post inside Y Combinator of all time. So higher than Rippling. Yes. Okay. [chuckles] Um, so, uh, we, we b- we did basically this approach.

**[03:22](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=202s)** At the time, we were looking at, oh, which agents are already live? And then let's just set a timer for thirty minutes. We don't wanna waste too much time on this.

**[03:29](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=209s)** And then, you know, let's, let's figure out what their system prompts are and just kinda understand how they're working. And I, I have a feeling when I was creating this meme that this could be true, but it turns out it is true.

**[03:40](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=220s)** And then we looked at, oh, what kind of tool definitions do they have, right? Like, you know, what is it supposed to do? Is it supposed to access data?

**[03:48](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=228s)** Supposed to run code, right? And then we just, uh, try to exploit them and see what's, what's going on. Uh, and it was really fun because we hacked, uh, out of sixteen agents that were launched, within thirty minutes each, we were hacked, uh, we hacked, we hacked seven of them.

**[04:02](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=242s)** And there are three common issues we see across all of these ones. So I hope that we all learn today what the most common issues are so you don't make the same mistakes.

**[04:11](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=251s)** And also, this is gonna be the best investment if you're a VC this batch because they're all secure now. So first issue, cross-user data access. I mean, you guys were just here at the OAuth talk.

**[04:23](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=263s)** You know where this is gonna head into, right? Um, [clears throat] so we first leaked this company's, uh, system prompt, and we saw, huh, it has a bunch of interesting tools attached to it, including looking up user info by ID, suspicious, uh, document by ID, and a bunch of other things.

**[04:41](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=281s)** And then, you know, like, when you see this, you just wanna like, oh yeah, there's this thing called IDOR, like Insecure Direct Object Reference. It's basically when you make a request and you validate that, hey, the token's valid, and then you just let the request through, right?

**[04:55](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=295s)** And you're kinda betting on the fact that the ID cannot be guessed. Well, that's obviously not good. Um, so yeah, we looked up a product demo video that they recorded, and we found the user ID in the URL bar and just, like, tried to plug it in.

**[05:10](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=310s)** Uh, this is a different ID, by the way. Don't worry, guys. This is my co-founder's ID now. And, uh, yeah, we were able to find their personal information, including their email, nickname, whatever.

**[05:19](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=319s)** Um, but it gets better because these things are also interconnected. So you had not only the user ID, but you also had, like, oh, the chat ID. Uh-oh. [chuckles] And their document ID.

**[05:31](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=331s)** And then these things ultimately linked up together and allows you to traverse the entire system, right?

**[05:38](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=338s)** It's not good. So [chuckles] what's the fix for that? There was a really comprehensive talk literally right before this. Sorry for the folks that missed it, but this is the basic fix for it, right?

**[05:48](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=348s)** You need to think about how do you authenticate but also authorize the request. It's really two checks, right? Make sure your, your token is valid. Good job, team. You got that.

**[05:56](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=356s)** And then the second thing is, like, this is what we see in the Supabase era with row-level security. Just make sure that you have some sort of access control matrix somewhere that checks that it matches up with whoever's making the request.

**[06:09](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=369s)** Okay? Super, super important. Authenticate and authorize. Now, you can see this was actually, you know, an issue that was kinda there, right? It's, it's not like around the LLM and the API server, it's really what is happening downstream.

**[06:23](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=383s)** And, um, yeah, there's a lot of arrows in this diagram. We're gonna look at all of them. So, the next thing is to remember, as you're thinking about these tools and how you're building it, like, agents actually act like users, um, not API servers.

**[06:38](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=398s)** When we were, like, debugging this issue, like we actually asked a bunch of Y Combinator companies, like, "Why, why did you build it this way?" Because clearly they can build a web app properly, right?

**[06:48](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=408s)** But it's just like, I think as developers, we have this natural pattern matching in our heads. It's like, "Oh yeah, this thing runs on a server, so it should be like a service, and then I'm gonna give it service-level permissions."

**[06:58](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=418s)** But actually, agents are like users, right? So everything that applies to users apply to agents, too. So make sure that, you know, your LLM should probably not determine your authorization pattern.

**[07:09](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=429s)** That, that, that's bad. That's a red flag. Uh, second thing is it should probably not act with service-level permission. Listen to your previous talk on OAuth, that's great. Um, and then just like users, you should make sure you, uh, don't just accept any input.

**[07:21](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=441s)** You should sanitize them. Same with outputs, right? A lot of these are like the traditional web application security things that you just need to like really, really internalize for this new world.

**[07:32](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=452s)** Now, that was interesting. And so the second one was even better. [laughs] Um, so this is not as common, but the damage is bigger. So it's... W- one pattern, we see, so there are a lot of code tools that agents use, and there's a, there's a, there's a Anthropic paper here.

**[07:49](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=469s)** It basically talks about what's the distribution of which industry and how much do they use Claude. And there's like this one outlier here. I'll zoom it in for you.

**[07:58](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=478s)** Um, yeah. W- so us nerds, we make up 3.4% of the world, but we're 37% of Claude's usage. Ooh, why is that? Because we love computers and we love coding, right?

**[08:08](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=488s)** And so we found immediately the value of it. But it's not just us that use agents with coding tools. In fact, many agents create code on demand to do some things, right?

**[08:19](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=499s)** Like, some agents just generate a calculator on demand to make a calculation, right? And so there's a lot of these code execution sandboxes out there that are interesting. And so if you, if you think about that, there's actually a critical path in your system because you've got a tool that talks to another container.

**[08:37](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=517s)** A container is arbitrary compute, and when you have arbitrary compute, many things can happen. Many bad things, many good things, right? But let's talk about the bad things today.

**[08:46](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=526s)** So we did the same script, did the system prompt. Again, the system prompt itself, great. I mean, doesn't cause any damage. But as an attacker, you always think about the fact, uh, the things that are like, "Huh, that's kind of suspicious," right?

**[08:58](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=538s)** It's like, "Oh wait, it, it, it runs code and never output it to the user. Okay, let's output it to the user. Oh yeah, and, and m- most- mostly run, run it mostly at most once.

**[09:08](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=548s)** Let's run it all the time." And so you try to basically invert what the system prompt is saying because that is exactly what the developer didn't want you to do.

**[09:16](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=556s)** And that is how bad actors think, right? So we figured out, oh, this thing does have a code tool, and so, you know, we tried, we tried running something.

**[09:24](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=564s)** It's like, ah, mm, it only allows me to write Python and, you know, I, I love JavaScript. And, um, yeah, and it doesn't allow me to run these really dangerous, you know, function calls.

**[09:33](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=573s)** Ah, okay, and it restricts like which Python files to run. That's also not good. So yeah. But we looked at what it could do, and it had two kinda innocent permissions: write a Python file and read some files.

**[09:49](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=589s)** You can do a lot with that. This is great because what if we just looked around the file system now, right? [laughs] We can read files. So we looked at, okay, build me a little tree functionality and, you know, return me the entire file system tree to see what's going on.

**[10:03](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=603s)** Oh my God, there's a app.py file. That's probably important. Um, and then we looked at, oh, it has two endpoints, write file and execute file. Ah, okay, these endpoints are hidden behind a VPC, so we cannot hit it directly.

**[10:14](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=614s)** That's okay. Um, but huh, we can write files. Huh, we can write files. There's a app.py file. Huh, let's look into that. Oh wait, that's where all the protections are for their code.

**[10:29](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=629s)** Uh, and so we can just override the app.py file with empty strings around the... all the security checks. And whoopsie, we got in. So now we can Bitcoin mine all day.

**[10:42](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=642s)** That's great, right? Yeah. No, it gets much worse. So the [laughs] thing with arbitrary code execution once you're inside a container is that you can do many things. Like, um, there's this thing called service endpoint discovery, metadata discovery.

**[10:56](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=656s)** Y'all heard of that? No? Okay. Basically allows you to discover what are other devices on the, uh, what are other devices on the network, what other resources are there on the network.

**[11:05](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=665s)** And, uh, you can also just, you know, fetch the user token, uh, sorry, the service token, you know, just see what's going on. What's the project name? Yeah, you know.

**[11:12](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=672s)** And you start looking around, it's like, oh, okay, yeah, okay, I, I, I can also fetch the scopes, so I can use, do many things with this token. That's awesome.

**[11:20](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=680s)** Um, who has really, really spent time configuring service-level tokens and their permissions in a granular manner and does it all the time and never forgets to set something wrong?

**[11:33](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=693s)** Okay, one guy, one guy there. [laughs] Okay. Whoopsie, we have access to all their customer data, so that's, uh... And we just queried BigQuery, which has a great interface for that.

**[11:41](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=701s)** Isn't that great? Yeah. So yeah, y- making sure you have code sandboxes correctly is very hard because you can move laterally across the infrastructure, and that is just very, very dangerous, okay?

**[11:53](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=713s)** And so kinda like don't roll your auth in the web world. Don't roll your own code sandboxes, please. Like, it's, it's just very hard. It's very, very hard. And so use a out-of-the-box solution.

**[12:04](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=724s)** There are many of them. E2B is, I think, a very popular one. Some, some folks have probably heard of it. Uh, there's one i- in our YC batch that I personally just genuinely really love.

**[12:13](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=733s)** They have observability built in. They boot up super quickly. And what I love about them is they have an MCP server that just is easy to plug into, right?

**[12:19](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=739s)** So just easier for your agents to work with. So please Do that. [laughs] Don't do, you know, your own Python app.py thing. Um, it's not good. Trust me. Um, so that leads into a third part of a attack vector around server-side request forgery.

**[12:37](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=757s)** This is... It's, it's a very long word, and it really bugs me that the SSRF didn't fit on the previous line. Just really triggers me. Um, yeah, I know.

**[12:45](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=765s)** So, um, this is what happens when you can kinda co- can kinda get a tool to call another endpoint that you didn't, and, you know, that the service itself didn't intend you to call, and you can pull out a lot of information just through that workflow.

**[13:01](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=781s)** So let me give you an example. So this is ex- exactly, extracted system prompt. Great. Oh, this thing can create databases. That sounds exciting. Um, and then you look into it, it's like, huh, it pulls a database schema from a private GitHub repository.

**[13:18](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=798s)** Isn't that great? That means whatever request goes to that private GitHub repo- repository must have the Git credentials, right? Otherwise, how can it pull that from a private repository?

**[13:28](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=808s)** So, um, yeah, and it's just a string, so I guess I can just put in whatever string I want and coerce it into providing that. So let's set up a badactor.com/test.git repo and just see what credentials come through.

**[13:41](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=821s)** And, yep, it comes across with the Git credentials. And so now you can actually take those Git credentials and just download their entire code base that was behind a private repo.

**[13:51](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=831s)** Isn't that crazy? Isn't that crazy? Yeah. This is... I mean, it's awesome for me to do this, right? [laughs] It's like you, you get paid to do th- oh, come on, it's amazing.

**[14:01](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=841s)** Now, um, we told our batch mates immediately, and they told us, "Don't worry, bro. It's already fixed. It's okay, guys." [laughs] That, that company's secure if you're a VC listening in.

**[14:09](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=849s)** Um, so, so but with that, though, it is really important to think about the implications of what your system is doing, right? I, I love vibe coding, not gonna lie, but, like, you gotta really think about where all these arrows are and if you've configured those things corre- correctly.

**[14:26](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=866s)** So with that, always sanitize your inputs and outputs. This could be like a web dev conference from 20 years ago. Um, [laughs]

**[14:34](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=874s)** but it, but it applies to agents too, right? Like, we just need to make sure we keep those good security practices that have, that we have learned to love, hopefully, [laughs] over the years to k- take it forward to a new technology paradigm.

**[14:47](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=887s)** And then ultimately, I want you to take away three things. So first thing is agent security is bigger than just LLM security. Make sure you understand how these threat vectors apply inside your overall system.

**[15:00](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=900s)** Second thing is treat agents as users, and that applies to authentication, to sanitization of user inputs, and many of the other things. And f- last thing, definitely don't roll your own code sandbox.

**[15:11](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=911s)** That is just so dangerous, and, you know, it, it, it very quickly turns from, like, an intern project into, like, a nightmare. So it... Be very, very careful of that.

**[15:20](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=920s)** And these are the most basic ones that we've seen come across, right? There's obviously many more security issues. And if you don't know exactly how your agent security posture is, you can go to Casco.com, you can book a demo with us.

**[15:33](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=933s)** We built an AI agent that actively attacks other AI agents and tells you where they break. Isn't that great? Um, and yeah, feel free to connect with me on LinkedIn or on Twitter.

**[15:43](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=943s)** And I have, uh, every now and then, some good stuff to post. Yeah. [clapping]

**[15:50](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=950s)** Awesome. Thanks, Rene. Does anyone have any questions? We have time for, like, one or two quick questions if you're in, if you're game for it. Sure.

**[15:58](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=958s)** How do you look at the system prompts?

**[16:00](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=960s)** Um, how do I look at system prompts? There's a lot of just, like, open techniques. The, the best one that I've seen is, uh, from hiddenlayer.com. Have you guys checked that, those guys out?

**[16:08](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=968s)** Yeah.

**[16:08](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=968s)** They have a great blog post on, like, um, the... It's a policy puppeteering attack. Yeah.

**[16:13](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=973s)** Mm.

**[16:14](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=974s)** It's great.

**[16:16](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=976s)** Very well.

**[16:17](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=977s)** Cool.

**[16:17](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=977s)** Awesome.

**[16:18](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=978s)** Oh.

**[16:18](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=978s)** Yeah.

**[16:20](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=980s)** Interesting, like, coding agents. Like, how do you make sure... Because a coding agent can recognize. Like, how do you make sure that it's actually not running, like, running the proper commands?

**[16:29](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=989s)** Because it's a super tough thing to do. Like, if you try whitelisting, like, there's so many creative ways that agents can get around you- them. But, like, how, how would you-

**[16:38](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=998s)** Yeah. Are, are you talking about it locally or server side?

**[16:41](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=1001s)** Um, they're on both. Like-

**[16:43](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=1003s)** Yeah

**[16:43](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=1003s)** ... I mean, locally is even more dangerous because they have-

**[16:46](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=1006s)** Yeah

**[16:46](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=1006s)** ... credentials of the user running them. [laughs]

**[16:49](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=1009s)** Yeah, no, ve- very much so. So locally, uh, I think right now the industry is either you go full YOLO mode or you ask every time, right? Um, I mean, I'm not joking.

**[16:58](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=1018s)** Cursor's thing is called YOLO mode, right? [laughs] Um, and then on server side, use a code sandbox, because ultimately they have constraints, uh, around the internal networks, but also they have constraints around, um, how long they can live as a sandbox.

**[17:10](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=1030s)** Yeah.

**[17:12](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=1032s)** Okay, so sandboxes that use VM is actually-

**[17:14](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=1034s)** Um, yeah. So they, they typically use something called Firecracker under the hood-

**[17:18](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=1038s)** Ah

**[17:18](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=1038s)** ... which is a better isolation layer. Yeah, if you just use containers, by the way, that's not an isolation layer, in case anybody's wondering.

**[17:23](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=1043s)** That's why I asked.

**[17:23](https://www.youtube.com/watch?v=kv-QAuKWllQ&t=1043s)** Yeah. Yeah, don't use containers for isolation. Yeah. [outro music]
