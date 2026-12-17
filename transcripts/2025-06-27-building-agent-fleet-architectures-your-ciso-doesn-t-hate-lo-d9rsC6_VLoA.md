---
title: "Building agent fleet architectures your CISO doesn't hate — Lou Bichard, Gitpod"
video_id: "d9rsC6_VLoA"
url: "https://www.youtube.com/watch?v=d9rsC6_VLoA"
upload_date: "2025-06-27"
date_precision: "exact"
duration: "13:52"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2837
---

# Building agent fleet architectures your CISO doesn't hate — Lou Bichard, Gitpod

[Watch on YouTube](https://www.youtube.com/watch?v=d9rsC6_VLoA) · uploaded 2025-06-27 · 13:52 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/d9rsC6_VLoA-building-ciso-approved-agent-fleet-architecture))

## Transcript

**[00:00](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=0s)** [upbeat music] Hello, everyone.

**[00:15](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=15s)** Welcome. So today, we'll be talking basically about CISO Approved, uh, Agent Fleet Architecture. So, um, my name is Lou. I'll actually jump-- I have to jump into that, actually.

**[00:25](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=25s)** So my name is Lou. I am a Field CTO at a company called Gitpod. Um, in a past life, you know, for, for many years, basically software engineering and platform engineering is my background.

**[00:33](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=33s)** But for the last four years, actually nearly four years, I've been working at Gitpod, effectively building, uh, a platform for automated development environments.

**[00:42](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=42s)** What I'm gonna talk about today is actually the journey over the last-- It even extends beyond my, my tenure at the company for the last sort of six years, building our sort of product infrastructure and architecture for secure environments, particularly around regulated industries and that kind of thing.

**[00:57](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=57s)** Uh, I assume they'll probably... In fact, actually, I think I'm, I'm already on the next slide, so. Um, yeah, so in terms of, like, who this talk is for, um, so different aspects.

**[01:07](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=67s)** So first aspect is really about how do we start to think about how technical architectures of product affect our business. If you're a vendor, this is obviously something for you.

**[01:15](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=75s)** Uh, there are probably a bunch of people here as well that are either building or consuming or thinking about AI tools, maybe also in these secure environments. But then also if you're a buyer of this as well, I think this, this talk will also be interesting if you're buying, using, or consuming AI tools, thinking about, like, what

**[01:29](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=89s)** architectures might be right for you and what considerations you might wanna, uh, take throughout that process.

**[01:35](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=95s)** So let's go ahead and actually just jump into it. So for a little bit of context, um, it's very hard to talk about this talk without actually giving a bit of background to the company and what we do.

**[01:44](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=104s)** So, uh, Gitpod is basically a platform for secure dev environments. Um, a lot of people sometimes mix this up with things like staging or integration environments, things like that.

**[01:52](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=112s)** But to give you an idea, like, developers actually work inside of Gitpod for around thirty-seven hours a week, thirty-six, thirty-seven hours. So, like, you're-- it's almost like a replacement, I suppose, like, for your machine or your laptop, something like that.

**[02:03](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=123s)** So as a, a consequence of that as well, it's highly mission-critical software. So if Gitpod goes down, that has a huge impact for our customers. So it's really important that this is incredibly reliable.

**[02:15](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=135s)** In addition to that, what we effectively do is, because the automated aspects of our dev environments, we run also, uh, mostly with, uh, highly secure regulated organizations. So banks, pharmaceutical, healthcare.

**[02:27](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=147s)** Uh, a lot of the companies that we work with as well, like, are quite particular about, like, their logo rights and publishing some of their names, but for sure, it's a lot of companies that you will know, a lot of household names and things like that as well.

**[02:39](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=159s)** So as you can imagine, building this type of product then and actually bringing it to market is not an insignificant task, especially as, you know, if you're a smaller company with sort of limited resources trying to do that.

**[02:48](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=168s)** Um, and in addition to that as well, I'll talk about this a little bit later, but we actually launched and talked more publicly about our agent offering, um, two days ago, but we've been building this for, for months with some of our design customers as well.

**[03:00](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=180s)** And I'll get onto that and how, how that, uh, interfaces with the architecture as well.

**[03:06](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=186s)** So just as an overview, and I will actually deep dive into these a little bit as we go through, is, um, we've gone through various iterations of different architectural models, and they had different implications for us as a company, but also for our customers.

**[03:18](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=198s)** The implications on, for instance, how much ownership they have over those products, like the cost of running those products, uh, and the security as well, um, of actually when they run them.

**[03:27](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=207s)** So very quickly, 'cause I will actually deep dive on these. So we started off 2019, uh, with a managed SaaS product. It's where a lot of products start. Hosted on the internet, multi-tenant.

**[03:37](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=217s)** You can go, you click on the website, you swipe a credit card, you can use the product. Wonderful. But this doesn't work for secure companies, right? So, uh, we went through several iterations, first with a very self-hosted architectural approach.

**[03:49](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=229s)** Uh, we then adjusted that, and I'll talk about exactly how. And then we have what we effectively have today, which is also the platform that we run our agent, uh, fleet architecture on, and we'll talk about how that works as well.

**[04:02](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=242s)** So if we start at the beginning with our sort of fully managed SaaS, and I don't know if any of you know Shawn, but it's funny 'cause I remembered this tweet the other day, um, that he put out several years ago.

**[04:11](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=251s)** He's like, Gitpod really inspired him to do a, you know, a video 'cause it has a, a nice time to wow, which is, you know, Gitpod was very well known.

**[04:18](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=258s)** You click on a link and you end up in a dev environment literally from, from one click interaction. Um, this was at the time hosted on top of GCP, Kubernetes architecture.

**[04:28](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=268s)** We chose GCP obviously for the connection with Kubernetes. Uh, and the way the dev environments were then orchestrated was pods running inside of Kubernetes. So multi-tenant infrastructure. But if you know anything about Kubernetes, it's not really designed for that type of workload.

**[04:41](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=281s)** And we will talk a bit about that, uh, as we go on. But obviously, there are several challenges with this type of approach. One, it's great to get started, really easy to use your product, but we had a ton of crypto mining and abuse on this.

**[04:52](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=292s)** It's one of these things like we can't have nice things on the internet, like where we give away free compute 'cause somebody always wants to do something, uh, always wants to abuse it effectively.

**[05:00](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=300s)** Uh, but it's also just insufficient for enterprise. And one of the goals of Gitpod was really to bring our product to professional developers doing real worl- real world work in, uh, in real companies.

**[05:13](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=313s)** So what do we do? What's the next step? The obvious, almost like the, the logical thing there is just, well, okay, well, can we take our existing architecture, take that, package that up as a self-hosted installation, then just give that to our customers?

**[05:24](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=324s)** So we tried it. Uh, we did do exactly that. We didn't think too much necessarily about, let's say, the specifics of cloud provider support. So we kind of opened this up for Google.

**[05:33](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=333s)** I think we had, uh, AWS at the time and some of the others. And, you know, we had all manner of then requests from different companies with all their different flavors of Kubernetes and different configurations to try and figure out how do we then self-host on those platforms.

**[05:47](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=347s)** In the fullness of time, though, what this came up with, both for us as a vendor but also for our customers, is significant day two effects. So self, self-hosting is great as a, as a general model, but it comes also with this huge overhead.

**[05:59](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=359s)** You typically have to set it up, you have to run it. And then as a business also that- Ultimately, it's like your cost of ownership. So, uh, as a company, like, we're selling-- ultimately selling a product to our customers.

**[06:11](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=371s)** Um, having a very difficult product to set up and run is effectively eroding your ROI. If you need to allocate two, three, maybe even a whole team to actually set up and run this infrastructure, then the benefit that you're getting from that product is also being eroded.

**[06:25](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=385s)** The difficulty with that as well is then we don't have a strong relationship with the people that are actually using or running that product. That's also really important, especially in an enterprise sort of situation.

**[06:33](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=393s)** How you adopt and roll out the product can be critical to its success. And oftentimes we found that, you know, especially in a self-hosted model, without support from our side, some of those people that are trying to adopt the product also are unsuccessful.

**[06:48](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=408s)** So considering that with the self-hosted model, uh, what did we do next? So we, we looked at this ownership and this sort of overhead, uh, challenge and said, "Okay, we can solve this by effectively providing what we call the substrate, so that we could allow customers to self-host, but then we could also manage the service.

**[07:05](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=425s)** So we could take away some of that overhead." But in order to do that, we also needed to reduce variance. So one of the things that we did is we effectively doubled down on AWS as the individual provider where we run the infrastructure, um, but then we would then manage it.

**[07:18](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=438s)** So that meant small pieces of telemetry data, other things that we would need to, to operate that infrastructure were still being emitted to us as a provider. But what it still meant is the workload, or in our case, source code, data, integrations, all still live on the customer's infrastructure, which is then still ticking the box when it

**[07:36](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=456s)** comes to these regulated companies. But despite this being a success, certainly from an operational standpoint, it still continued to have effectively fundamental issues because they're still built on this sort of Kubernetes-based infrastructure, still highly complicated, let's say, even to what-- when you want to install.

**[07:53](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=473s)** In this case, we're running multiple clusters with a high fixed cost, let's say, and also still a lot of complexity.

**[08:01](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=481s)** This ultimately culminated in us moving away from Kubernetes for our specific use case. Um, I put this blog post up 'cause it goes into a lot of, a lot of detail specifically about why Kubernetes was particularly challenging for us and our use case and our workloads.

**[08:16](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=496s)** Um, but we decided to move away from that and start to think from first principles about what an architecture looks like that solves this challenge of running inside of regulated companies, running highly securely, but doing so in a way that doesn't create a huge operational burden for our customers, which is bad for them and bad for us.

**[08:34](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=514s)** So ultimately, this is actually the architecture that we came up with and that we have today that's also running our AI agent fleet. So I'll just run you through this real quick.

**[08:41](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=521s)** So we have, uh, what we call effectively like a runner. And if you're an engineer, maybe you're probably familiar with this, like tools like GitHub CI as well has like this runner.

**[08:50](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=530s)** The runner takes everything that's secure. So in our case, source code, uh, and access to data, and runs that on the customer's infrastructure. A runner is actually very, very simple in our case.

**[09:01](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=541s)** The runner is actually a single ECS task, so it's a single container running. And it obviously then costs like we're talking dollars, single figures of dollars to run, uh, every month.

**[09:10](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=550s)** The core workload that we spin up is then dev environments. Uh, each runner runs on a different, uh, in our, in our case, this is AWS, but if we, you know, for our Linux runner, they, uh, inherit the qualities of the platform they're running on.

**[09:24](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=564s)** So for AWS, we run workloads on top of EC2, and those are also then backed up to EBS. So we can use the native functionality and features of the cloud provider to build that solution rather than something like Kubernetes, which is theoretically portable, but it also comes with all of that overhead and complexity of having the portability

**[09:41](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=581s)** across different platforms. Then what we did is then also start to think about, okay, so what are the things that we can keep on our side as a vendor so that our customers aren't taking on a significant amount of operational overhead?

**[09:54](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=594s)** So a lot of that is like metadata, IDs, information about users, et cetera. Not personally identifying information, but like user IDs, like stuff that if you were to get your hands on it, it's not particularly significant for our customers.

**[10:05](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=605s)** They're not bothered about losing that. They're bothered about losing the IP, the source code, things that's running actually inside their infrastructure.

**[10:17](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=617s)** So I did actually throw in a quick video here because-- I'm going to turn off the audio on this just to-- so you actually see what this looks like from a user experience point of view.

**[10:27](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=627s)** So this is actually the user choosing their, their workload. When they choose those, those actually do run inside of their network, inside of their, their cloud account. To then set up and install on their side, what we're able to now do is provide them with this runner interface, creates a very simple CloudFormation, ask the customer to

**[10:44](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=644s)** go through and actually, uh, put in all of their different network details. That bit is all on their side. Create this. The process of running this, it takes as little as three minutes.

**[10:54](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=654s)** The overhead or the challenge is usually getting all of that network configuration, VPC information, subnets, finding out who in your organization owns those, who can actually allocate them to you.

**[11:03](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=663s)** But fundamentally, this makes it then exceptionally simple to then deploy that for customers, and the overhead of this then is also significantly reduced.

**[11:15](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=675s)** Just one second. I think I have to back out of this to change, but

**[11:21](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=681s)** there we go. Cool. So I mean, we're at an agent conference, so I also presumably should certainly be talking about AI and agents. So two days ago, I mentioned we basically launched our, uh, agent offering, which we've been working on for months now since the start of the year actually with customers and our design partners.

**[11:37](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=697s)** Now, because we have that existing infrastructure already within those customers, we can actually run the exact same workloads. So because we create dev environments, dev environments are effectively for humans to be productive, but everything that an autonomous agent needs to operate is exactly the same thing that a dev does.

**[11:53](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=713s)** They need the source code. They need access to internal systems, whether that be an internal database, a cluster, et cetera. So when you give an agent the ability to access source code and iterate, it can do it inside of that same dev environment with the same access and privileges that an individual human would as well.

**[12:08](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=728s)** Because of, uh, like our target market and the customers we go for, that our agent offering as well is also privacy first. Because what we've effectively built here allows us to, um, not only run inside the customer's infrastructure, but there's lots of other additional benefits that come from that as well.

**[12:25](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=745s)** Let's say things like audit logs. Once we did that, and I'll just jump back a few slides. Once we rearchitected to this architecture, one of the other first principles that we, we came back to is building this in an API first way.

**[12:37](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=757s)** So every action, interaction, when you spin up a dev environment, everything that you do is then audit logged and allows us to give our customers also an entire sort of audit history, uh, of the-- on the platform.

**[12:47](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=767s)** Which also then extends to once you start running these workloads with agents, you also benefit from that as well. So that audit log also runs for those agent tasks.

**[13:02](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=782s)** What time is it? I have two more minutes and the other guy is straight after. So, um, that is a very sort of whirlwind run-through. We do have a booth downstairs.

**[13:09](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=789s)** I will be here and we, we can dig into this a little bit deeper if you want to as well. Um, I can show you how this works in our context as well.

**[13:16](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=796s)** But like when you're then ultimately looking at if you're purchasing other tools, AI tools, these are the types of considerations you want to make about what is the architecture and infrastructure and what sort of different qualities they do have.

**[13:27](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=807s)** Um, but then also if you're a vendor as well, there's probably a lot of learnings here from our side that you can take from this to build out a more simplified, effectively technical architecture, um, rather than, you know, building on top of like difficult and complicated platforms like Kubernetes and ultimately keeping things simple for your customers as

**[13:42](https://www.youtube.com/watch?v=d9rsC6_VLoA&t=822s)** well. But that's it. Thank you very much. Hope you enjoy the conference. [upbeat music]
