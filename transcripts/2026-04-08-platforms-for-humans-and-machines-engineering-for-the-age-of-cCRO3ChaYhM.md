---
title: "Platforms for Humans and Machines: Engineering for the Age of Agents — Juan Herreros Elorza"
video_id: "cCRO3ChaYhM"
url: "https://www.youtube.com/watch?v=cCRO3ChaYhM"
upload_date: "2026-04-08"
date_precision: "exact"
duration: "21:15"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3412
---

# Platforms for Humans and Machines: Engineering for the Age of Agents — Juan Herreros Elorza

[Watch on YouTube](https://www.youtube.com/watch?v=cCRO3ChaYhM) · uploaded 2026-04-08 · 21:15 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/cCRO3ChaYhM-platforms-humans-machines-engineering-age-agents))

## Transcript

**[00:01](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=1s)** Hello, everyone. Thank you very much for watching, and welcome to my talk, Platforms for Humans and Machines.

**[00:09](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=9s)** My name is Juan, and I work as the team lead for the cloud-native technology team in a company called Banking Circle. You probably don't know about us, so let me tell you just a bit about what we do.

**[00:21](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=21s)** Mainly, we are a global cross-border payments provider,

**[00:26](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=26s)** uh, on top of accounts and liquidity management. We provi-- we process over one trillion euro per year, and we provide banking services to over seven hundred regulated financial institutions.

**[00:40](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=40s)** We are very much a fintech, and in fact, a lot of us are working within some capacity of engineering.

**[00:48](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=48s)** Because of that, some years ago, we decided to establish a platform engineering team in Banking Circle, which is where I'm working.

**[00:57](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=57s)** More than two hundred and fifty people in Banking Circle are building some type of technical systems, and this includes the APIs that our clients are using. This includes the core banking systems, some internal tools.

**[01:09](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=69s)** This includes data science and data engineering, and of course, the integration with the clearing schemes where we settle the payments.

**[01:18](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=78s)** Because of that, we have decided to establish a platform that all of these teams can use so that we abstract away the complexity in, uh, some of the underlying infrastructure and cloud concerns, and so these people can focus on building the systems that they are supposed to build.

**[01:37](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=97s)** We call that platform Atlas, and Atlas has a number of sub-platforms. We have a platform for compute, where people run their applications based on Kubernetes. We have a platform for infrastructure which people can use to provision blob storage services.

**[01:55](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=115s)** They can also use it to provision databases. They can use it to provision secret management systems. We have platforms for messaging for the different applications and the different systems to communicate with each other, and we have platforms for observability so that we can know what is happening with all of our applications and all of the payments that

**[02:14](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=134s)** we are processing. Now, we have come a long way in this platform engineering journey, but it wasn't always easy. And I would like to start my talk with a bit of a story using fictional names and characters, but a story based on my experiences while working here in Banking Circle.

**[02:33](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=153s)** I'm sure many of you will relate to this story as well. Let's say that we have a new developer, right? And they have joined the company. They have joined a team.

**[02:43](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=163s)** They start working, and they build their first application. Um, this developer is great. They are very good at, uh, coding the application, perhaps for some payment system.

**[02:54](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=174s)** Um, but eventually they hit a wall. They have the code, but they need to deploy that application somewhere.

**[03:03](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=183s)** Then the developer will naturally ask someone in the team, "Hey,

**[03:07](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=187s)** what should I do with this application? How do I deploy it?" And then the person in the team might say to the developer, "Well, you know what? Actually, I did that, but it's already set in this pipeline.

**[03:20](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=200s)** Why don't you copy it from there?" The developer might go copy the pipeline, then maybe they have to adjust something. It wasn't exactly the same in this case because the application had some specific requirements.

**[03:32](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=212s)** Then they will try to just run this pipeline. Maybe the pipeline will fail, and ultimately, the developer doesn't know why it's failing because the error has nothing to do with the application that they coded.

**[03:44](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=224s)** Maybe they then go back to their teammate and they are like, "Hey, what can I do with this?" And the teammate might say, "You know what you should do?

**[03:52](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=232s)** You should talk to this person that is working in the infrastructure team. They will help you."

**[03:57](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=237s)** Now, this developer will go. Maybe they will talk with this person. Eventually, they will say, "Oh, yeah, of course. This is an error that happens very often. I can solve it just for you."

**[04:07](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=247s)** The error will be solved, then the developer will deploy the application, and then maybe that deployment will succeed, only to realize at the end of it that actually on top of that application, the developer also needed a database or maybe some blob storage.

**[04:23](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=263s)** Back to square one, the developer will go to maybe this person in the infrastructure team to ask, "Hey, could I use you to create this database or this, uh, blob storage for me?"

**[04:35](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=275s)** And maybe the person, let's assume best intentions, of course, maybe they want to help, but they will say, "You know what? I actually have a lot of other things that I'm working on.

**[04:45](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=285s)** I will help you, but that's gonna be next week."

**[04:50](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=290s)** Um, so obviously, the developer will get frustrated because they kinda had done their part, but then they struggled a lot in this process to then deploy the application and to get it running with all of the dependencies that it needs.

**[05:08](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=308s)** Um, perhaps they were following some pieces of documentation, something that someone wrote along the way, but then they were also relying on asking this teammate and asking the person in the other team.

**[05:20](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=320s)** Now, this is a bad situation that again, I think all of us have been at some point. It's a bad situation for a person.

**[05:30](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=330s)** But today, all of us are using LLMs. We're using AI agents to help us in our daily job. And if this situation was tricky for a developer,

**[05:42](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=342s)** this situation is essentially impossible for a machine 'cause the machine is not going to, you know, go and try the pipeline and then go up to the second floor and talk to the person in that other team.

**[05:55](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=355s)** Now, of course, an agent could use Teams or maybe even use something from, um, some voice model and call over the phone. But generally, a coding agent is not going to be able to do all of these things.

**[06:07](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=367s)** So these pain points that the developers were facing suddenly become much more obvious when an agent is facing them, and they are a limiting factor in how productive this coding agent can be or how productive the developer can be when using the coding agent.

**[06:27](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=387s)** And what I'm about to tell you, um, I'm going to address some of the points in this story, but the gist of it is that best practices are still best practices.

**[06:37](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=397s)** We have known for a while that some of these things, like relying on a teammate to tell us how to deploy an application, or having to reach out to a person in a different team, or having to wait for a pipeline only to realize that it wasn't exactly what we needed, they were never good.

**[06:55](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=415s)** They are just much more obvious and perhaps much more painful now that we have these coding agents working next to us.

**[07:03](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=423s)** So what can we do about it? Well, the first thing to me, it has to be self-service.

**[07:11](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=431s)** If I need any resources from this platform, if I need to be able to do anything through these platforms, I should be able to do it in my own.

**[07:20](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=440s)** Similarly, if my agent needs to be able to do anything on the platform, it should be able to do it on its own. There should be no process that requires talking to a specific person or waiting for a specific person to do something.

**[07:39](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=459s)** The agent should be able to trigger everything it needs, and for that, of course, it's also important that this self-service flow or this self-service process is intuitive. Of course, we need to document how these things work, and I will get to that in just a moment.

**[07:58](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=478s)** But the easier that we make it, the more self-service it actually is. Because if, if it is technically self-service, but it requires fetching some building blocks from five different places and putting them together and then triggering a flow somewhere else, then it's not really self-service.

**[08:18](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=498s)** So make it automatic, remove people from the process, and make it easy to the greatest extent possible.

**[08:29](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=509s)** The second point that I think it's important is make it API based. Self-service could look in many different ways, and it could also be something based on sending some, um, text somewhere.

**[08:42](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=522s)** It could be based on clicking a button. It could be based on many things, but agents are good at calling well-defined APIs. It could also be, of course, a CLI on top of the API.

**[08:55](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=535s)** It could be something like an MCP server around the API that the agent uses. All of those are also good ideas. But generally, under all of that, you should have a well-defined API.

**[09:06](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=546s)** This is discoverable, so as it interacts with it, the agent is going to discover what it can do and the options that are there.

**[09:15](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=555s)** It has schema validation, so naturally, the agent will only send things that are going to work. Um, it also has authentica-- or it can have, depending on what you're building, authentication and authorization in place.

**[09:30](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=570s)** So because of that, your agent will be allowed to use your credentials as a developer. Or maybe if the agent is in a particular flow, it will have its own.

**[09:39](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=579s)** But it will be able to do all of these things in a secure way, and it will know what it's doing. And with this, the agent can go back and forth.

**[09:47](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=587s)** It can try to do something, the API will give a response, and the agent can start working in this way where it goes in a loop until it gets what it needs or what it was asked to do.

**[10:02](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=602s)** Which brings me to my next point. An agent is typically running in your machine.

**[10:08](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=608s)** You could also have it on, uh, some server somewhere, and you might have OpenClaw or something, and you're communicating with an agent there. But typically, an agent is local to the machine.

**[10:19](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=619s)** Of course, the models are running somewhere else, but the work the agent is doing is local. So make it easy for the agent to do that.

**[10:29](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=629s)** First of all, shift left. If something is going to fail, it should fail as soon as possible. So don't make the agent push something to your version control system only to then fail on some workflow after a few minutes.

**[10:45](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=645s)** If you can validate things up front, if you can run them just locally, again, by calling those APIs or maybe using some, some type of wrapper about, around them, do that.

**[10:56](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=656s)** Shift left as much as possible. Then, like I say, the agents are gonna go on a loop. So if the agent is in your machine and it can do everything it needs there, and you clearly define, "This is what I need," the agent is going to iterate until it gets there.

**[11:15](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=675s)** Now, it is important that you give it precise instructions, that you describe the task, that you tell the agent, "This is what I need you to do." And it is also important that you tell the agent, "This is how you know you have succeeded at the task."

**[11:32](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=692s)** This is a bit important when, when working with agents because as humans, we could verify this in different ways. And we have a lot of observability systems where perhaps we would like to check if the application has been, uh, deployed and the metrics are looking fine.

**[11:47](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=707s)** Maybe we will be looking at some dashboards. The agents are not going to be looking at those graphical interfaces. So you also need to think, how does observability look like if the prime user is gonna be an AI agent?

**[12:05](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=725s)** Make those logs, metrics, traces, everything that can help. Available via an API or via CLI or an MCP server or something like that. By doing that, you're letting the agent close the loop.

**[12:20](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=740s)** You're telling it how to do things and how to verify that the things have been done correctly.

**[12:29](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=749s)** And since I'm speaking about telling the agent how to do things, something that is crucially important is documentation.

**[12:38](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=758s)** Of course, you already have documentation. I think many of us have written documentation, uh, have put it somewhere, and then we're unable to find it.

**[12:49](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=769s)** Um, when we need to expose this documentation to agents, but then again, this was already true for humans, we need to be structured around it. So there are different strategies that you might want to take.

**[13:02](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=782s)** One of them could be, especially if you're working in smaller repositories, keep your documentation next to the code it's documenting. That way, if an agent is working in that particular folder or repository, it has everything it needs.

**[13:16](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=796s)** It has the code it needs to work on and the documentation that describes it. If you're working on something bigger or perhaps as a platform team, if you need to expose all of the documentation about the platform that an agent might need,

**[13:31](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=811s)** the better idea is to put it in a centralized place so that the agent can go there and start discovering which documentation is available. Now, once again, think API first

**[13:44](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=824s)** because the agent is gonna be much better at consuming the website by doing that, and specifically, if you can give it the specific bits of, uh, documentation that it needs over API, even better, rather than getting the entire HTML, HTML page in memory and trying to figure out what is the relevant, uh, bits there.

**[14:05](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=845s)** Of course, when we talk documentation, we can also think about, um, agent-specific documentation. And I assume that many of you are already familiar with this, but you can use the AGENTS.md files or CLAUDE.md, copilot-instructions.md, depending on, on your agent of choice.

**[14:24](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=864s)** And by doing that, you can also describe the agent, how it should work in a particular repository. You can tell it, "Well, you should always build in this way, test in this way, deploy in this way."

**[14:34](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=874s)** You can verify in this way. You can include all of that in your AGENTS.md.

**[14:40](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=880s)** You can also have one of these more generally applying to different systems and then add, uh, a one, uh, uh, an AGENTS.md more specific to, um, a particular project or repository on top of that.

**[14:54](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=894s)** You can also use skills. If you have some conventions that you're following or some, uh, well-defined way of, uh, interacting with some of your platforms, you can codify those in a skill, which is again, just a markdown document.

**[15:08](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=908s)** And by doing that, you're telling the agent, "When you do this type of task, you should do it like that."

**[15:17](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=917s)** Last but not least, you should also encourage contributions in your platforms. If you're building internal developer platforms, those are going to serve the developers in your organization, and you want them contributing because that way they can also help you.

**[15:33](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=933s)** They can help you help them. Um, so you should encourage them. You should welcome contributions, and because they are using AI agents, the entry barrier is gonna be lower.

**[15:45](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=945s)** And so I would expect, and that's what I have seen, that people are more welcome to contribute to the platforms. Now, of course, this is a lab-- a double-edged sword because ultimately, as the person or the team owning the platform, you are responsible for its maintenance.

**[16:02](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=962s)** So you should think a lot about which things should be taken into consideration when contributing to the platform. You need to have some guardrails thinking about security or compliance or just following a well-defined set of standards that then helps you maintain the platform, um, by virtue of always following those conventions.

**[16:26](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=986s)** You can do this, um, with some policies perhaps in your systems, but you can also just rely on giving context to the agent. Once again, you could, uh, use AGENTS.md.

**[16:39](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=999s)** You could use some skills so that when people want to contribute on your platform, they can also point their agents to these markdown files and refer to those as, uh, as documentation on how to contribute.

**[16:51](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=1011s)** Generally, I would encourage a combination of the two. Have guardrails in place for everything that you absolutely don't want to happen. Use some sort of policies for that. But then on top of that, use, uh, these markdown files to help the agents work in the way that you want them to.

**[17:10](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=1030s)** And then we get to a very important question, uh, which is, okay, we have done all of these things, right? People are using AI, um, in the organization. They are following now these practices that we have been recommending.

**[17:23](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=1043s)** We have built a platform that can be used by AI, but did it work?

**[17:31](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=1051s)** And I think the way of knowing if it works is by measuring whether it worked or not. You can of course measure these things before and after, um, making some changes in your platform so that you can see whether they had an effect or not.

**[17:45](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=1065s)** And depending on what you want to do, you might want to focus on some type of metrics or on others. Now, we know that there is metrics about application delivery, and we have the whole, uh, DORA, um, metrics on that.

**[17:59](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=1079s)** Uh, change frequency, mean time till recovery, um, lead time, and, uh, and another one that I can't, uh, really remember right now. But those metrics are measuring how Often your developers are able to release and how good those releases typically go.

**[18:20](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=1100s)** You can also measure reliability. Perhaps that's, um, the main concern. It certainly is in, in fintech institutions. So you can check, okay, are my applications more reliable than they were before?

**[18:32](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=1112s)** Am I having less errors than I was having before? Is, um, traffic performing in any different way?

**[18:40](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=1120s)** Um, or you might want to look at more platform-specific metrics, such as how many support requests have I got? If people and their agents can do everything on their own because it's self-service, am I then not needed to support them?

**[18:56](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=1136s)** Or am I now having more support requests because the way in which I implemented this is confusing?

**[19:02](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=1142s)** Um, you can also use some other frameworks about developer, uh, satisfaction and developer experience, such as the SPACE one.

**[19:09](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=1149s)** But my general point is think about what you want to achieve with this, making it easier for AI agents to contribute, and then measure whether you actually succeeded at that or not.

**[19:25](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=1165s)** And with that, I'll just summarize my advice that once again comes from my experience. There could be more points in this list, but I think this is a good point where to get it started.

**[19:35](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=1175s)** If you want to make your platform ready for AI agents so that you can get the most out of them, make sure your platform is self-service, API-based, and local-first.

**[19:47](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=1187s)** Make sure you have good documentation and observability in that platform so that it's easy to tell the agent what to do, how to do it, and how to verify it's done.

**[19:58](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=1198s)** And encourage welcome contributions to your platform 'cause that way you can also move faster and implement the features that your users need. Last but not least, measure that all of these indeed worked.

**[20:13](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=1213s)** And maybe one extra piece of advice. Maybe your organization has been resisting some of these best practices. Maybe you have been trying to push for these API-first platforms or to make them more local friendly or to have the time to write proper documentation.

**[20:31](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=1231s)** But then you have gotten some resistance to that because people ha-- were focused on other priorities. Take advantage. Everyone from the executive level to the individual contributors are looking at AI now.

**[20:44](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=1244s)** It is a very hot topic. So you can use AI as the excuse to implement some best practices that, again, were always best practices if you didn't have the chance to do it until now.

**[20:58](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=1258s)** Thank you very much for listening. My name is Juan Herreros Elorza. Here you have links to my LinkedIn, my personal website, and my GitHub. And if you've liked it, please connect over there.

**[21:08](https://www.youtube.com/watch?v=cCRO3ChaYhM&t=1268s)** Thank you, and have a great AI Engineer Europe event.
