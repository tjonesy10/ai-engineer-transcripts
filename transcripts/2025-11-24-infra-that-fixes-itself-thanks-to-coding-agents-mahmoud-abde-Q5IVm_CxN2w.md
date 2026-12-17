---
title: "Infra that fixes itself, thanks to coding agents — Mahmoud Abdelwahab, Railway"
video_id: "Q5IVm_CxN2w"
url: "https://www.youtube.com/watch?v=Q5IVm_CxN2w"
upload_date: "2025-11-24"
date_precision: "exact"
duration: "18:08"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3256
---

# Infra that fixes itself, thanks to coding agents — Mahmoud Abdelwahab, Railway

[Watch on YouTube](https://www.youtube.com/watch?v=Q5IVm_CxN2w) · uploaded 2025-11-24 · 18:08 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/Q5IVm_CxN2w-infra-that-fixes-itself-thanks-coding-agents))

## Transcript

**[00:00](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=0s)** Your app's infrastructure should fix itself. Let me show you. So right now, I'm on the Railway dashboard, and I have a bunch of services that are deployed, and all of these services have one thing in common.

**[00:09](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=9s)** They all have bugs and problems. So, for example, this service has a memory leak. If I click on it, go to Metrics, we can just see memory utilization keeps growing high and very quickly.

**[00:22](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=22s)** This is just a sign of a memory leak, and pretty sure the service would eventually crash. If I look over at the amount of requests, we have a high number of 500s, so the server is failing to respond.

**[00:34](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=34s)** We have a high request error rate of 94%, and we also have an extremely high response time of, like, multiple seconds, uh, for, like, the service to respond, which is not ideal.

**[00:47](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=47s)** Like, if this was a service running in production, everything would be on fire, you'd be getting paged, and you'd just try to bring back the service, uh, back quickly.

**[00:57](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=57s)** But the thing is, not all problems are this obvious. For example, this service, all it does is just queries a Postgres database, and if we go to Metrics, we'll just see that, well, CPU utilization seems fine.

**[01:11](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=71s)** Memory usage is also fine. Sure, it's a bit spiky, but okay, whatever. We have some fails, but okay, nothing too alarming. Request error rate is somewhat high, so that also should make us kinda, like, wanna investigate, but the response time is extremely high.

**[01:31](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=91s)** The thing is, this is because the service makes queries that are super slow, and the thing is, if you're an end user that's trying to use this experience, you would just suffer.

**[01:41](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=101s)** You would need, like, 30 seconds for, like, a page to load, which would be a nightmare. So, the thing is, when you deploy your app to production, maybe some, you know, bugs or issues make their way to production.

**[01:54](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=114s)** Things happen. And kinda like the typical way of dealing with these things is maybe you set up a bunch of thresholds, and when these thresholds are met for, let's say, CPU or memory utilization, maybe, uh, you wanna have a threshold for the request error rate that shouldn't exceed a certain amount.

**[02:14](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=134s)** Well, what will happen is you're gonna get alerted, and you'll be aware that there's an issue, but you still have to do the investigation yourself. You have to dig through logs, metrics, and traces to try to paint a picture in your head and try to piece things together so that you can ship a fix.

**[02:31](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=151s)** Now, what I'm proposing is you should have a coding agent that monitors the state of your project and your application's infrastructure, and if any issue is detected, so, you know, any of the thresholds we define are met, we should just have a fix shipped, right?

**[02:48](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=168s)** So, like, instead of, you know, getting the alert and investigating, you just review a pull request, and you're like, "Oh, looks good to me." You ship it, and then everything is good and crisis averted.

**[03:01](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=181s)** So today, I'm gonna show you what I have in terms of demo that kind of paints a picture of how this could be achieved. So at a high level, I wanna have a series of workflows that will kick in that will help me go from issue detected in, on Railway, my deployment provider, to a pull request being

**[03:21](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=201s)** open in my GitHub repo, and this is what I have in mind. Uh, the first workflow that I wanna have is a workflow that runs on a schedule. So let's say it runs every 10 minutes, 15 minutes, 30 minutes, and what this workflow will do is, one, it should fetch the application's architecture.

**[03:37](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=217s)** We should have an understanding of what services are deployed, which, you know, like, front ends, back ends, crons, queues are live in my project. And I then want to fetch each service's resource metrics, so CPU and memory utilization, and I also wanna fetch each service's HTTP metrics.

**[03:57](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=237s)** So I wanna see the request error rate, the number of failed requests for, you know, 500, 400 errors. And once that's done, I will want to then see which services have exceeded which thresholds, and then I just wanna return a list of the affected services.

**[04:15](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=255s)** So this would be essentially the goal. Now, you might be wondering, "Well, why not make this an alert-based system?" So maybe we configure something like webhooks for alerts, and then that would kick off, uh, essentially this workflow instead.

**[04:30](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=270s)** I would argue that it's probably better to be able to analyze a slice of time rather than just having a threshold being met, because it can get pretty noisy.

**[04:40](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=280s)** Like, imagine you have a spiky workload, uh, and, you know, you reach that 80% resource utilization for, like, your CPU, but things are still fine, and that's not... Like, in my mind, this is enough to be investigate, but it might not...

**[04:57](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=297s)** Like, it might mean that there just aren't issues when we try to look at, uh, like, the bigger picture and all of the details.

**[05:06](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=306s)** Now, once we have this list of impacted s- impact services, we essentially wanna pull in even more context for them. So, like, at a high level, we wanna see project health, all of the services.

**[05:17](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=317s)** Is everything operating as expected? Oh, we have this thing that we're suspicious about. Let's actually pull all of, you know, additional context for the service. Because imagine, again, you have, like, high resource utilization.

**[05:29](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=329s)** Maybe you're just successful. [laughs] You have high usage. Uh, but then when you pull the logs, it's like, oh, everything seems fine. There aren't any errors. Well, you're good. And you can imagine that we can even pull even more context.

**[05:42](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=342s)** Like, imagine maybe we scan the code in the repo, and based on that, we infer the upstream providers that the repo relies on, and then we can automatically check the status pages of these services.

**[05:53](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=353s)** Imagine, like, a payment processor goes down. Well, that's kinda how you can know, and then the coding agent will be able to maybe tell you, like, "Hey, you should just, like, wait out this issue."

**[06:06](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=366s)** And once we have all this information, we can just write a detailed plan. So, like, we can look at, oh, we have a high number of 500 requests. We see that we have very high resource utilization for memory, and we see that we have, you know, um, just errors specifying that a specific endpoint is failing.

**[06:28](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=388s)** Well, this is enough information that we can write a detailed plan of, "Hey, this is my application's architecture. These are the affected services." We just then give this plan to an agent, and then the agent will just follow the process of, "Hey, let me clone this repo.

**[06:43](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=403s)** I'll just create a to-do list based on the plan you gave me. I'll implement all the fixes, and I'll just create a pull request." And this is kinda how we go from issue detected to an open pull request.

**[06:55](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=415s)** So let's actually sh- see this in practice. So because we have the idea of workflows, what I wanna do is actually use what is known as durable execution. So the idea of durable workflows has been around for a while, and it's really one of my favorite abstractions because it can help you simplify complex logic while making it

**[07:14](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=434s)** more reliable. So for example, here, we have this workflow. So this actually is Inngest, but there are lots of solutions out there that pretty much do the same thing.

**[07:24](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=444s)** And we have this function that, you know, called processVideoUpload. It listens on an event of video uploaded, and we essentially wanna do three things. We first want to generate a transcript, and we do this by making an API call to a third-party API.

**[07:40](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=460s)** Once we get that transcript, we wanna generate a summary by also making a request to an LLM provider. And once we have the transcript and the summary, we wanna store them in a database.

**[07:50](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=470s)** The thing is, all of these steps, they are not 100% guaranteed to work. Uh, they are prone to failure. And what's neat about this pattern is, by default, these steps will be automatically retried.

**[08:04](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=484s)** You don't even have to think about it. But if you, let's say, want to modify this behavior, maybe you want the retry to happen, uh, like, on a certain schedule, like, you know, exponential backoff, uh, maybe you want to define another thing that should happen in the case of failure, you'll be able to do it.

**[08:23](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=503s)** But what's neat is each step, when it succeeds, uh, the result is cached. So if, for example, we are able to transcribe the video correctly, we summarize the transcript correctly, but we failed to write to the database, if we were to retry this workflow, we just continue where we left off.

**[08:40](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=520s)** Uh, we don't... We won't really repeat any work, which is, one, awesome 'cause it's faster, but also it's more cost effective. So at a high level, this is the thing that I'll be relying on in my code because I'll be making API calls to the Railway API to be able to fetch the project architecture, all of the

**[08:56](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=536s)** resource metrics, um, as well as, you know, the HTTP metrics and whatnot. So yeah, uh, this is kinda like the first thing that, um, we need to talk about.

**[09:08](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=548s)** The second thing is the coding agent. And for the coding agent, I'll be using OpenCode. OpenCode is an AI agent that's built for the terminal. You can think of it as an alternative to something like Claude Code.

**[09:20](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=560s)** But the main difference is OpenCode is fully open source, and you can choose any LLM provider or, uh, you know, model that you like, which is pretty nice. Uh, you have this nice terminal UI, but honestly, what's so cool about the project is how it's architected.

**[09:36](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=576s)** So if you go to their docs, they actually have a server implementation. You can have a, a, a headless server that runs, that exposes an API for you to essentially interact with an agent.

**[09:50](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=590s)** So the way it works is when you run the command opencode, which is what starts up the agent in your terminal, it doesn't just run a single app. It actually starts a terminal UI and a server.

**[10:02](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=602s)** And because the terminal UI here is the client, we can essentially bring our own client and talk to the server, which is awesome, uh, because now we can run OpenCode on a server, in this case, it would be on Railway, and we can just have this server have all the tools that the agent would need.

**[10:20](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=620s)** So we'd install all of the necessary, you know, tools. We can configure Git, and then the agent will be able to open pull requests and, you know, go through the file system and do everything.

**[10:32](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=632s)** Let me show you what... how easy it is to essentially have this deployed on Railway. So if we go to the code, uh, here right now, this is my project.

**[10:40](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=640s)** It's called railway-autofix. I know, great name. Uh, I have essentially two directories. One is for my API. The other one is for OpenCode. And OpenCode, really, we just have a single server running using Bun, and all we're doing is we're just calling a function, uh, that is called createOpenCodeServer.

**[11:01](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=661s)** So if I actually stop this here, you can see it runs on port 4900, uh, 4096, and this is pretty much all we need. And I have a Dockerfile, and in this Dockerfile, we're essentially defining the environment.

**[11:16](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=676s)** So we're installing a bunch of tools. You can see we're installing curl, jq, Bash, all the other tools, even Git. Uh, we're installing the GitHub CLI, which is what will allow us to open pull requests against a given repo.

**[11:28](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=688s)** We're then installing OpenCode in the environment. We're configuring Git, and at the end, we're just exposing the port, and we're just authenticating the GitHub CLI, which is pretty neat.

**[11:39](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=699s)** Uh, by the way, the code will be linked somewhere down below. But that's really it for OpenCode. And when it comes to the actual API, let me actually run it.

**[11:49](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=709s)** So now the... This is the OpenCode server that's running. And if I go here, I have my actual API running on localhost:3000, and I have a UI that is provided by Inngest, which is very useful for debugging.

**[12:04](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=724s)** So if I go here And I go to functions. Essentially, each function here is a workflow, and it has a bunch of steps. So let's actually try to run it to see what happens.

**[12:16](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=736s)** Uh, now in production, when this is live, this monitor project health workflow should run on a schedule, and if an issue is detected, we will call the pull service context, and then pull service context will call the workflow for generating a fix.

**[12:33](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=753s)** So if we actually just kick things off, this is how the flow of things will happen. So if I actually have now, I have this function run, we called monitor project health, then we call pull service context, and now we're actually calling generate fix because we detected an issue.

**[12:48](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=768s)** And we're just setting, um, like the Railway-specific variables as environment variables, and all of these are actually available, uh, on Railway. They're just set automatically, which is pretty neat.

**[13:00](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=780s)** So if I actually go to monitor project health, you'll see we have a bunch of steps. Uh, the first one is getting the project architecture, and this step right here, this is...

**[13:10](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=790s)** We can actually see its output. So we can see all of the databases that I have in my project. I just have one. Uh, we can see also a list of all the services as well as their configuration.

**[13:21](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=801s)** We can see which, like, where is the repo for them, and we just now have a high-level overview of our application's infrastructure. Uh, we also see that we have any kinda like volumes that are there, which is cool.

**[13:36](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=816s)** And then we have a series of steps that are actually running in parallel, so like, you know, things are efficient. So we're getting the database resources. We can see on average, well, what's the max CPU?

**[13:47](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=827s)** Uh, and it's like 0.9 CPU. Okay. Same thing for memory. And we actually have a summary, and this summary essentially is us formatting these results so that we can then pass it to the coding agent.

**[13:59](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=839s)** So you can see CPU usage, average 0.93 vCPU, um, and you know, this is the max, and memory usage as well. Now, this is actually high, uh, and we'll be able to kinda understand that because it's like, oh, memory usage here is 31.96 gigabyte out of a max, which is 32 gigs.

**[14:18](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=858s)** Uh, and then we just pull even more, um, like resources. So, like, because we have multiple services, we will call each step for it. So, like, we will pull the HTTP metrics for each of the three services that we have deployed, for example.

**[14:32](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=872s)** But also, for this one, for the HTTP metrics, we can see the error rate percentage for 400s, for 500s. We see, like, the latency, um, and we just have like a status count.

**[14:44](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=884s)** So we can also have a summary, and then we can say, "Hey, these, this is the rate of, um, like request error rates. This, these are the latencies." And this way, when we actually, at the end of, like, this workflow, so if I go to runs, go here again, towards the end, we will actually give this, uh,

**[15:06](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=906s)** pull service context function just all of this information in a nicely formatted way. So if I actually go now to this function run, we will see here that we're fetching the HTTP logs, the build logs, the deployment logs for, like, all the services that are affected.

**[15:23](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=923s)** And we can see here, like this is the function payload, uh, so this is the stuff that we passed from the other function. And we can see we just have all this info.

**[15:33](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=933s)** We also have an architecture summary. So this, actually, we can expand this. Uh, the architecture summary is just a nicely formatted, uh, text saying, like, "This is the project architecture.

**[15:43](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=943s)** We have three services. We are running in the production environment. We have one database. We have all these volumes," and we just have all of this information. It's just harder to read 'cause it's like in one line.

**[15:55](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=955s)** But for the, um, coding agent, we'll just give it to it as, like, markdown. So now that we have that, I'm just go to runs again. Now that we have that, we are just going to make a call to another workflow, which is generate fix.

**[16:11](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=971s)** And for this one, what it does is, one, it will analyze with AI. So this is the actual output in terms of, like, the input. It's a bit large to render here.

**[16:22](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=982s)** Uh, but we analyze it with AI. So, like, you can imagine we give a large language model saying like, "Hey, this is my project architecture. This is the data.

**[16:31](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=991s)** This is how things are performing." And then we take all of this information, and now we actually come up with a plan. So you can see here debugging steps.

**[16:41](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=1001s)** We want to see reproduce locally with the same load. Maybe we want to run it. We want to see what will happen. If we see that the agent is like, "Oh, I ran into an error," then it's going to fix it.

**[16:53](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=1013s)** And then we have like recommendations. So, like, this is the plan that we'll then just pass to our coding agent, and then we have a step to create a session.

**[17:01](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=1021s)** So on the coding agent, you can imagine each session being its own chat. So this will run, like imagine you have multiple repos. Each repo will have its own session.

**[17:11](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=1031s)** The coding agent will work, and then at the end, it should, you know, if, as expected, it should open a pull request. So yeah, that's pretty much it. This is how it works.

**[17:22](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=1042s)** Now, if everything works as expected, we should see a pull request on the project. And here we go. We have a pull request that is open with all of our changes.

**[17:33](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=1053s)** If we go to the conversation, we'll actually be able to see that we have a summary of all the changes, uh, an analysis summary, the root causes, what was fixed.

**[17:42](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=1062s)** So we should be able to just review this. If everything looks good, we merge, and we're good to go. And that's it. Hope you enjoyed this talk as much as I enjoyed making it.

**[17:52](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=1072s)** If you have any questions, feel free to reach out to me on X or Twitter. This is where I mostly hang out. Also, the repo for this project will be available somewhere down below, so make sure to check it out.

**[18:03](https://www.youtube.com/watch?v=Q5IVm_CxN2w&t=1083s)** And with that, thank you so much for watching, and I'll see you in the next one.
