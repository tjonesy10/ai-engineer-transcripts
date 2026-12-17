---
title: "Forward Deployed Engineering at Cursor — Pauline Brunet"
video_id: "APqXGyCoGW4"
url: "https://www.youtube.com/watch?v=APqXGyCoGW4"
upload_date: "2026-07-14"
date_precision: "exact"
duration: "20:47"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3925
---

# Forward Deployed Engineering at Cursor — Pauline Brunet

[Watch on YouTube](https://www.youtube.com/watch?v=APqXGyCoGW4) · uploaded 2026-07-14 · 20:47 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/APqXGyCoGW4-forward-deployed-engineering-at-cursor))

## Transcript

**[00:00](https://www.youtube.com/watch?v=APqXGyCoGW4&t=0s)** [upbeat music] Hello, everyone. Can you hear me okay?

**[00:14](https://www.youtube.com/watch?v=APqXGyCoGW4&t=14s)** Yes.

**[00:16](https://www.youtube.com/watch?v=APqXGyCoGW4&t=16s)** Fantastic. Are we having a great conference?

**[00:18](https://www.youtube.com/watch?v=APqXGyCoGW4&t=18s)** Yeah.

**[00:18](https://www.youtube.com/watch?v=APqXGyCoGW4&t=18s)** Everyone's excited? Uh, amazing. Uh, I would love to introduce myself. My name is Pauline Brunet. I lead the Forward Deployment Engineering team globally at Cursor. I'm super excited to share some of the learnings that we've had as a company as we build out this function.

**[00:33](https://www.youtube.com/watch?v=APqXGyCoGW4&t=33s)** I have been doing AI deployments to enterprises for the last ten years across consulting, and I've worked in-- uh, it's my third tech company, so I'm incredibly excited to share some of the learnings.

**[00:44](https://www.youtube.com/watch?v=APqXGyCoGW4&t=44s)** I encourage the discussions. I'm incredibly passionate about the FDE function and, uh, only twenty minutes to talk about it is not nearly enough, so please catch me after. I'd, I'd love to chat with you about how we're thinking about this, what we've learned, and what we want to do going forward.

**[00:59](https://www.youtube.com/watch?v=APqXGyCoGW4&t=59s)** So a couple things about Cursor. Uh, we are an AI coding platform, as you're well aware. Um, we have incredible, uh, products that we're offering as we're helping people go from autonomous coding to asynchronous and synchronous agents, all the way to an AI software factory.

**[01:16](https://www.youtube.com/watch?v=APqXGyCoGW4&t=76s)** I'm really gonna focus today on the Forward Deployed Engineering function, and I wanna share some of the learnings that we've had, so I'll really strictly focus on that. But always eager to talk to you about what we're doing at Cursor and what we're building.

**[01:29](https://www.youtube.com/watch?v=APqXGyCoGW4&t=89s)** So I always hear about FDE. I'm waiting for the Forbes article that's gonna say twenty twenty-six hottest, uh, job of the year is the FDE. I feel like this is the year, and I really wanna talk about it.

**[01:42](https://www.youtube.com/watch?v=APqXGyCoGW4&t=102s)** If you're thinking about building an FDE for your business, for your company, what I would personally recommend you do. And the first thing is, I want you to understand your customers, or at least the target market that you're going after, and where they are in their transformation journey.

**[01:58](https://www.youtube.com/watch?v=APqXGyCoGW4&t=118s)** And then I want you to understand your own product. What are you offering to those folks? How customizable is it? And the reason for that is 'cause I think of it on a, on a matrix, right?

**[02:08](https://www.youtube.com/watch?v=APqXGyCoGW4&t=128s)** And a lot of people ask me, "Hey, is FDE like professional services? Is it the same thing as staff augmentation? What is FDE?" And I have some pretty strong opinions about where it fits and where it's not a great use of your 10x engineers to invest that time in for your customers.

**[02:24](https://www.youtube.com/watch?v=APqXGyCoGW4&t=144s)** So the first part is, think about your digital maturity of your customer. How, how mature are they? How technically advanced are they? Where are they on their transformation, and how can you actually help them for it?

**[02:35](https://www.youtube.com/watch?v=APqXGyCoGW4&t=155s)** The second part is the product customization. Like how configurable is your product? Is it SaaS straight out of the box, you just sort of send a login? Like for example, Teams.

**[02:44](https://www.youtube.com/watch?v=APqXGyCoGW4&t=164s)** Is it super easy to get set up and get running by yourself or is it highly customizable, highly configurable for your customers? And think about that on a matrix.

**[02:54](https://www.youtube.com/watch?v=APqXGyCoGW4&t=174s)** So if you have a customer who is really mature in their digital transformation, they have engineers, um, it's a low customization on your product, I would really just say provide your product in a self-service fashion.

**[03:07](https://www.youtube.com/watch?v=APqXGyCoGW4&t=187s)** Great-- Give great documentation. Probably not a great use of your FDE motion. Same thing on your low maturity, low customization. To me, this is like a traditional SaaS deployment, right?

**[03:17](https://www.youtube.com/watch?v=APqXGyCoGW4&t=197s)** Like I go in, deploy it. You can picture the waterfall project going through. Um, not a great use of your FDE projects. Then you have customers who are really, really mature, and you have highly customizable products.

**[03:30](https://www.youtube.com/watch?v=APqXGyCoGW4&t=210s)** Here, you're gonna have crazy adoption, right? And I would say a lot of it should be your FDE team should be acting as advisors and help accelerate them. And then finally, you have some of your customers that are sort of further back in their transformation journey.

**[03:44](https://www.youtube.com/watch?v=APqXGyCoGW4&t=224s)** They're learning a little bit about how to do it. They may not be able to hire or staff the folks that you can, and so they need a lot more help, and here is where I think of, like, that embedded transformation.

**[03:56](https://www.youtube.com/watch?v=APqXGyCoGW4&t=236s)** And then across this, that blue sort of square that you see is where I think the FDE really fits in. And for a few reasons, which is for those that are very mature, low customization, you can help them maybe extend, right?

**[04:10](https://www.youtube.com/watch?v=APqXGyCoGW4&t=250s)** Create a couple new features, extend the application. You have that great feedback loop that you give to your product and engineering teams. But your FDE team won't be as helpful or as impactful with those folks.

**[04:21](https://www.youtube.com/watch?v=APqXGyCoGW4&t=261s)** Same thing on high maturity, high customization. There's definitely room to help them, but they can do a lot of their work themselves. And you don't wanna be like a solution architect.

**[04:29](https://www.youtube.com/watch?v=APqXGyCoGW4&t=269s)** You don't wanna be writing down bugs. You don't wanna be, you know, updating documentation. You really wanna focus on what's gonna drive business for them. Same thing on the traditional deployment.

**[04:39](https://www.youtube.com/watch?v=APqXGyCoGW4&t=279s)** Maybe you can do some configuration extension. I would be very mindful that you're not doing a product one oh one, two oh one session, that you're not, like, holding workshops for everyone in the company to, uh, be trained on your latest SaaS software.

**[04:52](https://www.youtube.com/watch?v=APqXGyCoGW4&t=292s)** I think that's not a good use of the FDE function, personally.

**[04:57](https://www.youtube.com/watch?v=APqXGyCoGW4&t=297s)** So then once you've decided, "Hey, where am I in this box?" hire accordingly because you have to attract this talent. You have to pay them, and then you have to make sure that they are working on critical, interesting, important things.

**[05:12](https://www.youtube.com/watch?v=APqXGyCoGW4&t=312s)** Otherwise, they're gonna get bored, rightfully so, and they're gonna leave because you sold them FDE that wasn't FDE in my opinion.

**[05:19](https://www.youtube.com/watch?v=APqXGyCoGW4&t=319s)** So what is a magical unicorn that is the FDE, the Forward Deployed Engineer? To us, it is someone incredibly technical who also has really high EQ. So what does the job entail?

**[05:33](https://www.youtube.com/watch?v=APqXGyCoGW4&t=333s)** It entails working with all types of customers across all levels of the organization, so CIO, CTO, COOs, as well as a developer, engineering managers working with, uh, VPs of transformations, VPs of AI.

**[05:48](https://www.youtube.com/watch?v=APqXGyCoGW4&t=348s)** And so you have to be able to really quickly lead a discovery, find the right use case, understand their processes. How are they doing things today? How can you help them do things better?

**[06:00](https://www.youtube.com/watch?v=APqXGyCoGW4&t=360s)** You have to understand their culture, how you're gonna affect change, and then you have to accompany them on that digital transformation journey, right? So you're an actor of change.

**[06:09](https://www.youtube.com/watch?v=APqXGyCoGW4&t=369s)** Of course, you're using technology to do so, but you have to help them accompany them. I always say, if you put in the latest and greatest tech in your organization and you don't accompany people, no one's gonna use it.

**[06:22](https://www.youtube.com/watch?v=APqXGyCoGW4&t=382s)** And then finally, as an FDE, you have to be at the cutting edge of the technological advancements. So I don't know about you guys, but I'm-- You know, there's like new releases every week.

**[06:32](https://www.youtube.com/watch?v=APqXGyCoGW4&t=392s)** We gotta catch this up. You have to be curious. You have to be able to enjoy it and want to learn from it. Otherwise, this is not a fun job, let me tell you, because your customers are expecting you to be the expert, and that's super important.

**[06:46](https://www.youtube.com/watch?v=APqXGyCoGW4&t=406s)** And then finally, you have to work very delicately between the product and engineering teams and your customers where you wanna give that feedback loop to your product team saying, "Hey, we're hearing this over and over again."

**[06:57](https://www.youtube.com/watch?v=APqXGyCoGW4&t=417s)** Uh, and the FDE team is so close to the customers embedded in their organizations, they're gonna be the first ones to have a really good pulse on what we should build next as a company.

**[07:08](https://www.youtube.com/watch?v=APqXGyCoGW4&t=428s)** So really effective feedback loop. Uh, we work very closely with our engineering and product teams.

**[07:14](https://www.youtube.com/watch?v=APqXGyCoGW4&t=434s)** So I wanna share a little bit about what Cursor looks like, uh, in terms of the FDE team, what we've learnt, what works for us, what doesn't. Uh, so as you know, we are an AI coding platform.

**[07:24](https://www.youtube.com/watch?v=APqXGyCoGW4&t=444s)** A lot of our customers are incredibly mature organizations, deeply technical buyers and users, and that has informed of who we hire and the profiles we're looking for. So I recommend you think about who is buying your software and how can you help them, and then match the right folks to hire in your FDE team.

**[07:44](https://www.youtube.com/watch?v=APqXGyCoGW4&t=464s)** So for us, it is project-based, highly impactful projects. So I usually would like to work with the economic buyer or j- a very senior champion within my accounts to make sure that we are scoping something that is a strategic objective for the company, right?

**[08:00](https://www.youtube.com/watch?v=APqXGyCoGW4&t=480s)** That is gonna drive meaningful ROI for the company, and that they have the resourcing that they're gonna put on this project, because you're gonna need to be working with them side by side.

**[08:11](https://www.youtube.com/watch?v=APqXGyCoGW4&t=491s)** You're gonna need to get access to their systems 'cause we develop on top of their code base. You're gonna need to affect change, so you're gonna need to have, of course, the top-down support to do so.

**[08:21](https://www.youtube.com/watch?v=APqXGyCoGW4&t=501s)** And you're gonna make sure that you're working on something really meaningful that when you walk away at the end of the engagements, and we, in our case, have deployed cloud agents, long-running agents, we've deployed automations, we've built applications on top of our Cursor SDK, that when we walk away it is a strict ROI for them.

**[08:42](https://www.youtube.com/watch?v=APqXGyCoGW4&t=522s)** That means they're not gonna turn things off when we leave, right? Because that's part of the FDE project. We wanna make sure that we're affecting change and that we're building things that matter to them.

**[08:53](https://www.youtube.com/watch?v=APqXGyCoGW4&t=533s)** Meaningful return on investment. We also-- Some cool things is we push the edge cases for the Cursor platform. So as we get really cool use cases that are, are a little bit outside of the software development life cycle, the FDE team to me is the tip of the spear that is going to test out these new use

**[09:09](https://www.youtube.com/watch?v=APqXGyCoGW4&t=549s)** cases with customers. So we have incredible folks working with us on, "Hey, how do I help across my HR team, uh, my finance team, my supply chain team, my e-commerce team?"

**[09:20](https://www.youtube.com/watch?v=APqXGyCoGW4&t=560s)** Right? Working with retailers, financial banks. How do I do asset management better? And as we're pushing the, the edge use cases for Cursor, we're getting more and more momentum on how we can help you do other things, not just within the software development life cycle, which is super important, but also across your entire company.

**[09:38](https://www.youtube.com/watch?v=APqXGyCoGW4&t=578s)** We work in co-development with customer teams in their code base. This is where you have to be really careful that you end up, uh, not doing staff augmentation. So if anyone says, uh, "Yeah, you have to do this, uh, we're understaffed," red flag for me personally.

**[09:54](https://www.youtube.com/watch?v=APqXGyCoGW4&t=594s)** I get a little antsy on those phone calls. I'm like, "Oof, I don't think this is the right case for us." And so you wanna make sure that you're driving something meaningful that they're gonna put resources towards and that you're gonna work in collaboration.

**[10:05](https://www.youtube.com/watch?v=APqXGyCoGW4&t=605s)** So my trick is I just ask for who are the people we're gonna work with. That's great. We- we'd love to partner with you on this use case. We'd love to build long-running agents to automate your call center ticketing system.

**[10:16](https://www.youtube.com/watch?v=APqXGyCoGW4&t=616s)** Who will be the working team? So super important to get that. And then finally, working between our engineering and our product teams to influence the roadmap, um, and our customers.

**[10:26](https://www.youtube.com/watch?v=APqXGyCoGW4&t=626s)** So let them know new things are coming that are gonna all of a sudden enable use cases we couldn't do before, and that's the beauty of it, is we can actually go and solve more things at scale very quickly.

**[10:37](https://www.youtube.com/watch?v=APqXGyCoGW4&t=637s)** I would recommend you have a mission of the FDE. I'll offer you mine. This is the Cursor FDE mission. Uh, we partner with your organization to co-design and co-build your AI software factory.

**[10:48](https://www.youtube.com/watch?v=APqXGyCoGW4&t=648s)** We transform how you design, develop, and maintain software across your entire life cycle. I would just encourage that you have one. It's very clear to the customer what you're trying to drive.

**[10:58](https://www.youtube.com/watch?v=APqXGyCoGW4&t=658s)** It's clear to your team of what we should focus on, and it helps our team members think, "Hey, when I'm hearing this project that sounds like staff augmentation, I don't feel like I'm doing that towards our mission."

**[11:08](https://www.youtube.com/watch?v=APqXGyCoGW4&t=668s)** So that's ours. I offer you your own.

**[11:12](https://www.youtube.com/watch?v=APqXGyCoGW4&t=672s)** What does the team structure at, uh, Cursor look like for the FDE is we are highly technical, highly experienced profiles. For the beginning, it makes sense for you to hire what I call unicorns.

**[11:24](https://www.youtube.com/watch?v=APqXGyCoGW4&t=684s)** So we hire five-plus years software engineers. We don't hire out of school. We don't hire early career professionals at this moment. Once we grow the team bigger, we will, and so I welcome those folks that are reaching out to us.

**[11:37](https://www.youtube.com/watch?v=APqXGyCoGW4&t=697s)** For the first set of founding forward deployed engineers, we are hiring very technical folks with customer-facing experience. Over time, we will split the role, so we'll have folks that are a little bit less technical, more customer-facing, but still with technical aptitude and vice versa.

**[11:54](https://www.youtube.com/watch?v=APqXGyCoGW4&t=714s)** Those are highly technical folks who perhaps are not as customer-ready but have the aptitude to learn it.

**[12:02](https://www.youtube.com/watch?v=APqXGyCoGW4&t=722s)** We have a matrix organization. Uh, we are ready to pivot in any way, shape, or form that will happen. Uh, we are geography-based for now, but at some point we will likely mature to industries, because when you talk to an industry and you don't use their lingo, you immediately lose credibility.

**[12:17](https://www.youtube.com/watch?v=APqXGyCoGW4&t=737s)** So if you talk to a bank and you're not talking about payment systems, if you're not talking about asset management risk, um, you kind of lost them. And so you really have to have that industry knowledge.

**[12:29](https://www.youtube.com/watch?v=APqXGyCoGW4&t=749s)** And then finally, across our product areas, we really wanna focus on having the right SMEs who then become the experts. So for example, we have someone on the team who is the expert on our long-running cloud agents.

**[12:41](https://www.youtube.com/watch?v=APqXGyCoGW4&t=761s)** We have someone who's an expert on the Cursor SDK, and other team members can come in on their projects and say, "Hey, I need to pull in this person because they're important."

**[12:50](https://www.youtube.com/watch?v=APqXGyCoGW4&t=770s)** So for us, we have folks, phenomenal folks from Spotify, from Rippling, from Palantir, um, from a lot of organizations where we have found that we get the best people because they are incredibly excited to work with customers, and they have the aptitude to do so.

**[13:05](https://www.youtube.com/watch?v=APqXGyCoGW4&t=785s)** And then finally, we will change the roles and the structure over time. Um, one thing we always joke about on my team is what we're doing today is not what we're gonna do six months from now.

**[13:14](https://www.youtube.com/watch?v=APqXGyCoGW4&t=794s)** It- we won't be hiring for the same profiles. We'll have change. New products will have come out. Our customers will have change in their journey.

**[13:23](https://www.youtube.com/watch?v=APqXGyCoGW4&t=803s)** Here are some best practices. By the way, it- we are in no way perfect. I have done this for ten years. I've made a ton of mistakes. Um, learn quickly and pivot is my recommendation.

**[13:34](https://www.youtube.com/watch?v=APqXGyCoGW4&t=814s)** Just learn from it. Try out a project with a customer. You might fail. That's okay, right? Just actually try it out. You will learn so much more than if you're just kind of waiting and planning.

**[13:45](https://www.youtube.com/watch?v=APqXGyCoGW4&t=825s)** I don't recommend doing that. Listen to your customers. I'll give you a really concrete example. Um, I was not planning on offering this as an FDE offering. I've heard it six or seven times now, and so I'm gonna create one.

**[13:57](https://www.youtube.com/watch?v=APqXGyCoGW4&t=837s)** The question I get asked is, "Hey, Pauline, how do I change my organization now that we have these amazing tools? How do I capture value? So who do I hire?

**[14:08](https://www.youtube.com/watch?v=APqXGyCoGW4&t=848s)** What are the job description? Um, how do I rearrange the teams, right? How do I change the ways of working together, the processes to actually go capture this value?"

**[14:16](https://www.youtube.com/watch?v=APqXGyCoGW4&t=856s)** Not something I was gonna offer, um, so we actually might be offering that very soon, and we'll hire the right team to actually support that. So listen to your customers.

**[14:25](https://www.youtube.com/watch?v=APqXGyCoGW4&t=865s)** Adapt accordingly. Uh, work with partner organizations. You can always benefit from, uh, system integrators and consultants. One, they really know your customers. They've been in there for a while, and they have great relationships.

**[14:37](https://www.youtube.com/watch?v=APqXGyCoGW4&t=877s)** Two, there's a lot of stuff that I just frankly don't wanna do, and let's have the SIs do it. So for example, I'm not really that great at change management, not a fan favorite.

**[14:46](https://www.youtube.com/watch?v=APqXGyCoGW4&t=886s)** Um, and so the lot of that can be actually accompanied with partners. Same thing on rolling out, uh, existing products that we're really good at, and we've done this a bunch across telco.

**[14:56](https://www.youtube.com/watch?v=APqXGyCoGW4&t=896s)** We've done it a bunch across healthcare life sciences. You can roll this out and increase the reach of your organizations. So partner with your, your, uh, system integrators and your consultants so they can go do that at scale and broaden your reach.

**[15:10](https://www.youtube.com/watch?v=APqXGyCoGW4&t=910s)** Talked about this already. Um, don't be afraid to say no. This one's a hot topic. Uh, I have customers who will say, "I wanna do this." And I will say, "Ooh, Cursor is not the right tool for that."

**[15:21](https://www.youtube.com/watch?v=APqXGyCoGW4&t=921s)** Couple of reasons. One is you build credibility by being very honest about where our applications and our products and our platform are the right tools and where they're not.

**[15:31](https://www.youtube.com/watch?v=APqXGyCoGW4&t=931s)** So you earn a lot of, um, sort of feedback from that because they'll say, "Actually, I have this other use case now that I trust you as a trusted partner."

**[15:38](https://www.youtube.com/watch?v=APqXGyCoGW4&t=938s)** And then two, of course, if, if it doesn't go well, then you're on the hook for that. So I would recommend be very specific in the use cases you're solving.

**[15:46](https://www.youtube.com/watch?v=APqXGyCoGW4&t=946s)** And then finally, attract and pay the right talent. So just make sure that you are hiring the right profile for what you wanna deliver on. Very dependent on you, we talked about this at the beginning.

**[15:57](https://www.youtube.com/watch?v=APqXGyCoGW4&t=957s)** And make sure that you are attracting them, paying them, keeping them motivated. So very important, especially in this, you know, war for talent that we're currently in.

**[16:07](https://www.youtube.com/watch?v=APqXGyCoGW4&t=967s)** Here are the tips for running through FDE. Uh, check you're solving the right problem. It seems easy. It's actually really not. Uh, sometimes you're, you're solving sort of a symptom, not the right problem.

**[16:18](https://www.youtube.com/watch?v=APqXGyCoGW4&t=978s)** Sometimes you're talking to the wrong person who thinks they have the right problem, but they may not. So just always inquire, ask questions. Um, who's responsible for this? Can I talk to them, right?

**[16:28](https://www.youtube.com/watch?v=APqXGyCoGW4&t=988s)** I really like to talk to the person responsible for the process, the workflow, the department, whatever we're trying to solve for.

**[16:35](https://www.youtube.com/watch?v=APqXGyCoGW4&t=995s)** Define success from the start. If I accomplish this, will this be successful for you? If I automate this process from start to finish and it now takes twenty minutes instead of three hours, which is current baseline, is that sufficient for you?

**[16:50](https://www.youtube.com/watch?v=APqXGyCoGW4&t=1010s)** Does that measure success? Yes. Great. Um, k- I, I have a lot of opinions about scope. So I think that you cannot just do, like, hey, take two FDEs for six months.

**[17:03](https://www.youtube.com/watch?v=APqXGyCoGW4&t=1023s)** Do whatever you want with them. I think that's a recipe for failure. What I would recommend is you incent or trying to solve a problem, and you establish what you're going to do to solve that problem.

**[17:13](https://www.youtube.com/watch?v=APqXGyCoGW4&t=1033s)** So we wanna automate this process from ar- start to finish using long-running agents. Long-running agents are gonna grab data from these. They're gonna make these decisions. They're gonna involve these people in the feedback loop, and they're gonna go and reduce our mean time to resolution.

**[17:28](https://www.youtube.com/watch?v=APqXGyCoGW4&t=1048s)** They're gonna go and automate this process from start to finish. They're gonna reduce, in terms of claims management, um, the time to answer a customer on their claim. Whatever the KPI is that we're trying to drive, keep the scope directional.

**[17:41](https://www.youtube.com/watch?v=APqXGyCoGW4&t=1061s)** We're gonna do phase one and two. We're gonna automate these things. We're gonna set up these agents for you. It's gonna take six weeks. We're gonna do as much or as little as we can.

**[17:50](https://www.youtube.com/watch?v=APqXGyCoGW4&t=1070s)** The reason for that is I do not know the customer processes. I haven't really seen their data. I haven't seen their systems, right? And so I'm a little bit on the hook if it takes more than six weeks or less.

**[18:02](https://www.youtube.com/watch?v=APqXGyCoGW4&t=1082s)** That's the first part. The second part is from a customer perspective, we're gonna learn a lot, and they're gonna maybe want to pivot once we learn something. And having something that's directional where I can go and sort of pivot based on the, the learnings I have, customers actually really appreciate that in the end.

**[18:18](https://www.youtube.com/watch?v=APqXGyCoGW4&t=1098s)** And so that would be my recommendation. Involve the customer in every spe- step. Scoping, uh, actually building and designing the solution, implementation, doing the human-in-the-loop validation, looking at baseline versus the results, identifying the ROI we're driving.

**[18:36](https://www.youtube.com/watch?v=APqXGyCoGW4&t=1116s)** They should own that. We are supporting them in this journey, right? We are still hands on keyboard. We are still configuring. We are still developing on top of their code base.

**[18:46](https://www.youtube.com/watch?v=APqXGyCoGW4&t=1126s)** But make sure you're not doing it alone. If you're doing it alone in their office in a little cubicle, we have a problem. Okay? Please raise your hand if that's the case.

**[18:56](https://www.youtube.com/watch?v=APqXGyCoGW4&t=1136s)** Uh, we need to solve something. Finally, measure success. Did... Were we successful? I said that we could do this from three hours to 20 minutes. Did we get close?

**[19:05](https://www.youtube.com/watch?v=APqXGyCoGW4&t=1145s)** If not, why not? What can we do about it? And then finally, what's the return on investment? You wanna over-communicate that, right? I had, uh, someone mentioning to me that an agent was running.

**[19:15](https://www.youtube.com/watch?v=APqXGyCoGW4&t=1155s)** It was costing $2,000 per day. And I said, "Well, what was the agent doing?" And he explained it to me, and I said, "Hey, that sounds like you're actually reducing costs to send the right person to go fix this equipment.

**[19:26](https://www.youtube.com/watch?v=APqXGyCoGW4&t=1166s)** Would that not be worth $2,000 a day?" And he said, "Absolutely, but I never measured it this way." So always think about what's the ROI you're driving. It's always three things.

**[19:34](https://www.youtube.com/watch?v=APqXGyCoGW4&t=1174s)** Super simple. Am I increasing revenue? Am I decreasing costs? Or am I mitigating risks? That's it. Every company, as complex as they are, that's what they care about. Which one are you doing?

**[19:46](https://www.youtube.com/watch?v=APqXGyCoGW4&t=1186s)** Could be all three, which is fantastic, but at least one of them.

**[19:51](https://www.youtube.com/watch?v=APqXGyCoGW4&t=1191s)** Finally, leave your documentation artifacts behind so that you can help them. So I'll 32 seconds wrap up. Build the right FDE motion for your company. Learn, pivot, and scale.

**[20:03](https://www.youtube.com/watch?v=APqXGyCoGW4&t=1203s)** Super important. And then create this amazing culture where people wanna be a part of it. They wanna learn. They wanna do their best work, and give them the chance to do so.

**[20:13](https://www.youtube.com/watch?v=APqXGyCoGW4&t=1213s)** And so the, the thing I'll leave you with is, um, you know, I always say hire A players hire A players, B players hire C players. So just be very mindful of that.

**[20:23](https://www.youtube.com/watch?v=APqXGyCoGW4&t=1223s)** Make sure that you are hiring the right talent for your organization, for your customers, and you're keeping them motivated. [clears throat]

**[20:29](https://www.youtube.com/watch?v=APqXGyCoGW4&t=1229s)** Thank you, everyone. [outro music]
