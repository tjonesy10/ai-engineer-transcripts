---
title: "Building safe Payment Infrastructure for the autonomous economy — Steve Kaliski, Stripe"
video_id: "KLSuFPj2ld0"
url: "https://www.youtube.com/watch?v=KLSuFPj2ld0"
upload_date: "2026-06-06"
date_precision: "exact"
duration: "18:46"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3354
---

# Building safe Payment Infrastructure for the autonomous economy — Steve Kaliski, Stripe

[Watch on YouTube](https://www.youtube.com/watch?v=KLSuFPj2ld0) · uploaded 2026-06-06 · 18:46 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/KLSuFPj2ld0-building-safe-payment-infrastructure-autonomous))

## Transcript

**[00:00](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=0s)** [on-hold music] Just wanted to thank everyone for being here.

**[00:17](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=17s)** Um, I'm from Stripe, and today I'm gonna talk about building safe payment infrastructure for the autonomous economy or, uh, how we can let robots spend money and how businesses can receive money from robots.

**[00:28](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=28s)** So just about me, I'm a principal software engineer at Stripe. Spent my first four years leading our issuing team, so that's a product that lets developers create physical and virtual credit cards, uh, that historically would be for humans, um, increasingly for bo-robots.

**[00:41](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=41s)** In the last two years, um, I've been exploring how to l-let robots spend money and how Stripe businesses can adapt to that new kind of buyer. And if I have just one takeaway, if you stop listening for the rest of, uh, the presentation, um, discovery and exploration benefit from non-determinism, right?

**[00:57](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=57s)** So the amazing thing about LMs is huge corpus of information, the world's information can, uh, predict and, and recommend code or products or, or businesses for you. Um, but credentials, payments, and checkout require determinism, so not just benefit from it, but require it.

**[01:12](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=72s)** So, um, that sort of isolation of how do I find things or h- or what should I do from how am I gonna transact, um, is sort of the critical separation.

**[01:22](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=82s)** So what we're gonna talk about, uh, agents as economic actors, all the bad things that can happen, um, the solutions that, that Stripe and our partners have worked together on to fix those, and then a little bit of what's next.

**[01:34](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=94s)** So, uh, again, maybe another takeaway. Uh, agents are already economic actors, right? They have their own currency and tokens. So as you are in Claude Code or Codex or any other kind of application, um, you are in effect spending money, right?

**[01:47](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=107s)** It might be proxied through the subscription you have or converted from the tokens that are being inputted or outputted, turning into dollars. But in effect, we're already letting them spend, right?

**[01:57](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=117s)** Just not with any business but the LM, uh, provider that they're working with. So how do we enable other currencies and other spend patterns and other payment methods and other business interactions is our, is our main question.

**[02:09](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=129s)** So, um, we probably, like, we're gonna zoom through this 'cause all we've talked about today is agents, I imagine. So, uh, agents produce text. Sometimes they need to read or write data or interact with third parties.

**[02:19](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=139s)** They do so using tools, and sometimes those tools require money. So how do we safely enable this? Um, again, we all know this, but, uh, crudely, an agent is just calling LM and calling tools.

**[02:31](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=151s)** There's spend in both of them, um, and the tools in particular we're gonna talk about are search, credential management, and payment.

**[02:41](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=161s)** It's the magic, but it's also the risk. So, uh, what are the main problems? Um, I can buy from the wrong place. I can buy the wrong thing. I can spend the wrong amount.

**[02:49](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=169s)** I can use the wrong credential. So the base approach, uh, sort of the OpenClaw style, let's just let the robot operate a human. Uh, operate... Well, hopefully not operate a human, but, uh [laughs] [laughing]

**[03:01](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=181s)** Concerning slip, uh, hopefully doesn't come true. Let the robot just operate the browser like a human. Um,

**[03:08](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=188s)** so wrong place. Well, first, how does an agent certify it's in the right place or domain? Um, how do I know that, you know, maybe the, the website looks a lot like, you know, amazon.com, but is, you know, Amazon dot whatever and, and is a fake one?

**[03:21](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=201s)** Um, the wrong thing. Uh, you could stumble through a site looking for a purple T-shirt, and you could maybe less concerningly buy an orange T-shirt, but you could also, you know, uh, buy something that's ten times more expensive.

**[03:33](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=213s)** The wrong amount. Um, you know, as we know, at least for me, I've seen totally different prices here than back at home. Prices can drift. There's miscalculations, different currencies, taxes, and so on.

**[03:43](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=223s)** Like, the number you- your robot may extract from the page may not actually be the amount of money that you want to spend. And of course, wrong credential. Um, you could paste a credit card.

**[03:52](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=232s)** It could go to the wrong place. Um, but, you know, as, as here, there are other diff- payment methods that are hard or, if not impossible, for an agent to relay.

**[04:01](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=241s)** So we want to be able to solve all four of those things. And again, the base approach of taking a card number, bad. Browsing a site can be finicky.

**[04:08](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=248s)** Filling forms, clicking pay, it's all slow. Um, hard to observe outcomes.

**[04:13](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=253s)** And, you know, this isn't unique to payments, right? It's the same as operating any web app, uh, or anything that has a monetary risk, and that's why MCPs and, uh, APIs exist.

**[04:22](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=262s)** So, you know, in Stripe parlance, the, the left-hand side dashboard is for a human, and the right-hand side, robots prefer code. So the ideal approach is something where we can bind to a merchant.

**[04:33](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=273s)** We can enforce spend policies. It can be API-driven and thus programmatic, and you can have verifiable identities.

**[04:40](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=280s)** So I'm gonna talk about three different things that Stripe and our partners have built together around credentials, payment flows, and checkout to illustrate how we're trying to solve all of those problems.

**[04:50](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=290s)** So first I wanna talk about shared payment tokens. And the idea here is that, um, you know, first, not all payment methods are, you know, universal like credit cards.

**[05:01](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=301s)** Um, some are expressed in different ways. Um, but there's also no way to enforce spend limits or controls when you just hand a card number to someone else, right?

**[05:09](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=309s)** You're gonna trust them that they charge the amount that you parsed out of the page or whatnot. And what we built with shared payment tokens is this idea that an agent can collect a payment credential, and it can share it with the seller, you know, across hundreds of different payment method types, and it can encode sort of

**[05:25](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=325s)** like a mandate or smart contract the limitations of that credential to be used by a particular seller. So, you know, uh, we'll do a demo in a second, but I can apply usage limits to specific currencies, to amounts for time, and a particular seller.

**[05:39](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=339s)** So, uh, even if I've been, you know, uh, duped by a domain or, um, ha- you know, haven't parsed the amount correctly, I can still apply what I think is right in terms of the amount and the particular seller that I'm targeting.

**[05:52](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=352s)** So again, scope to seller, en- it's enforced by Stripe, works across payment methods, and it's auditable. So we're gonna jump into a quick demo just to show you how that works.

**[06:03](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=363s)** So- Let's look at, um, kind of a common Stripe integration. So I have my seller Stripe account, and I wanna charge, uh, $50. So like, normally I would create a PaymentIntent, and on line 39 I'd collect that payment method myself, and it would run, and that's all great.

**[06:21](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=381s)** Um, but now instead of collecting the payment method on my website, an agent is collecting a payment method that it may have already received from its human operator or through the subscription that backs the harness or whatever it may be.

**[06:33](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=393s)** So we're gonna introduce a second Stripe account, and this is the agent Stripe account. And it's gonna provision a shared payment token, let's say it collect-- had collected a Visa card.

**[06:44](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=404s)** And it's gonna say that this Visa card, which has a much higher credit limit, is only gonna work for $25, and it's only gonna work for the next thirty days, and it's scoped to this particular seller, illustratively my internal test account.

**[06:57](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=417s)** So we're gonna go ahead and we're gonna create that credential.

**[07:02](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=422s)** And instead of the seller using a payment method that they've collected, they're gonna receive a token that's been granted to them and try to run the payment.

**[07:13](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=433s)** So let's... Cool. So the first thing we see is that we created that new shared payment token, which applies to that Visa card. It's active. It has that twenty-five dollar limit, and it's gonna expire in thirty days.

**[07:30](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=450s)** Now, what's important as part of this also is we don't want the seller to be fully hidden from what's happening. So in the same way that they would have otherwise collected a card and knew the brand and knew the last four and so on, um, we still send that information over.

**[07:43](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=463s)** So the, the brand and the last four, the credit type, they can use all these inputs in their existing risk analysis. So an important part here too is that we're not trying to do something secret from the seller.

**[07:55](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=475s)** We w-- still wanna provide the relevant infor-information to the seller so that they can still apply their exec-- uh, their previous, uh, risk systems, um, so that, you know, they, they can accept payment.

**[08:07](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=487s)** Um, but what we'll see is we actually had a failure here. So the requested amount, which was fifty dollars, is greater than the amount that was, uh, mandated. So again, we, like, collected a credential.

**[08:18](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=498s)** We shared it. We applied a limit. We trusted the seller. The seller tried to do more, and now Stripe enforced its own limitations. So, uh, again, like, this would work across any payment method type and, you know, now that we, you know, can lower the cost, we'll see that, uh, this actually goes through.

**[08:37](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=517s)** Yep, and that payment went through. So now we're able to securely send credentials, apply limits, make sure there's a minimized blast radius, um, and still allow the seller to process payments as they normally would.

**[08:48](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=528s)** Now, um, that covers credential sharing, but there's two more parts to this is how do we actually associate payment to a product, and then how do we do checkout?

**[08:57](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=537s)** So, uh, the second thing we built, uh, we worked with our friends at Tempo, was what we call the Machine Payments Protocol. So back to that original point around tool calls, um, well, tool calls are just sort of HTTP requests that agents can make.

**[09:10](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=550s)** Um, and H-HTTP requests, um, should be able to be paid for, right? So one way is you pass in an API key, but sometimes those interactions with tools can be ephemeral.

**[09:19](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=559s)** So we wanna be able to communicate the need to pay, um, in those HTTP requests by returning a 402 status code and then supply that credential that we showed earlier, um, so that we can actually get a good back.

**[09:32](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=572s)** So, um, we've covered, uh, how do we get credentials, how do we know to pay for them and associate with the actual product we're buying, so again, um, closing that window of, uh, uh, of improved determinism.

**[09:45](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=585s)** Um, so maximizing determinism. Let's do a demo.

**[09:50](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=590s)** So now if we jump over here, I'm gonna start a server.

**[09:59](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=599s)** This server's a regular sort of, uh, web server. It has pro-protected endpoints that now require payment. So let's say my robot is calling one of these endpoints to try to execute a tool and make a cURL request to it.

**[10:13](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=613s)** It fails, tells us that we need to pay. It gives us some, uh, uh,

**[10:19](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=619s)** encoded payload that explains what we're buying and who we're paying and the, uh, what we're paying for and the, the mechanism to pay for it. Um, and I can go ahead and,

**[10:33](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=633s)** uh, pay for it now. So now we get some extra information back because we're speaking that protocol. We can see that it's gonna cost a penny, um, this, to this particular recipient.

**[10:45](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=645s)** Um, it'll be pathUSD on the Tempo blockchain, and I can go ahead and

**[10:51](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=651s)** approve it. So now that goes through, we get our success, and then we can see a transaction landed on the blockchain. So, uh, we're, you know, able to create credentials that have limited use.

**[11:06](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=666s)** Now we can be, uh, told by a seller how they want money and have it be associated with the actual re-resource I'm requesting, and now I can send them funds.

**[11:15](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=675s)** Um, but the last part is, um, let's just jump back in, is like we're not always buying API calls, right? And sometimes the, uh, details, uh, of the purchase matter quite a bit, right?

**[11:28](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=688s)** The tax amount, maybe there's that. There's, uh, restrictions about the amount of things I could buy. All the things that a typical e-commerce site is trying to convey. And to that earlier point around, you know, the, the robot, you know, stumbling around a checkout page, there are a lot of details that we want to be able to

**[11:44](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=704s)** relay back to the agent and ultimately back to the human buyer, um, to make sure that the thing we're buying is the, is the thing we think we're buying, right?

**[11:52](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=712s)** Um, we wanna mi-minimize disputes and chargebacks and so on. And if we have this proxy layer of the agent in between, we run the risk of, uh, incorrectly relaying those details.

**[12:01](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=721s)** So what we built, uh, with OpenAI being the Agentic Commerce Protocol is a standard set of APIs and objects that can explain how checkouts work, uh, across the web.

**[12:13](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=733s)** So, um, similar to the last thing we showed where the seller kind of conveys the need to pay, um, we establish a back and forth between agent, a seller, and their PSP,

**[12:24](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=744s)** um, where every single time the agent wants to create a checkout or update the quantity or pick a shipping amount, um, the seller can relay, sort of like a tool call, relay back the latest state, respond to that request, um, and ultimately result, uh, in payment.

**[12:39](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=759s)** So we can sort of illustrate how this works with a, a real business. Let's open up a server here.

**[12:52](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=772s)** So, um, Stripe operates something called Stripe Press. It's our store of books. Um, and this is obviously a very cool, uh, human-friendly way to look at it. Um, but our equivalency, um, is the robot-friendly way of looking at it.

**[13:04](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=784s)** So, um, the ACP protocol or the ACP covers a few things. Uh, how do we express a product catalog, right? So, um, instead of the robot stumbling around and having to click on links and figure out what to buy, we can express our products just in JSON with images and descriptions and pricing, and then the robot can

**[13:22](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=802s)** pick one of those and initiate a checkout. So, uh, we can pull up a familiar UI, maybe I'm asking for recommendations about AI books, and on the right-hand side, we'll see the requests that the agent makes.

**[13:35](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=815s)** So it tells a little bit about the buyer, the line items and quantity it wants, and then the seller can relay back basically the state of the cart. So instead of the robot trying to, you know, pull information, you know, out of a UI like this, it has structured data that it can refer to.

**[13:50](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=830s)** So, uh, the, the line items, the base price of each, applicable tax, the different fulfillment options, and so on. So nothing surprising here, but, you know, our goal is to sort of establish that determinism, right?

**[14:03](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=843s)** Where like we've segued from discovery, where maybe we were doing some web crawling, now we've transitioned to just purely programmatic back and forths. So, you know, as I change payment methods or I change shipping and ultimately pay,

**[14:17](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=857s)** those back and forths happen. Payment goes through using something like a shared payment token or otherwise to relay those credentials.

**[14:28](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=868s)** Back in. Yep. So, you know, at the end, we, we have API-driven commerce flows that are flexible to different payment methods, whether they're crypto or cards or any of the other hundreds of payment methods that exist.

**[14:41](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=881s)** And critically, the seller remains in control. They continue to have the relationship that they expected to have with the customer, but also receive the signals, um, a-and risk data that they need to safely interact with agents.

**[14:54](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=894s)** And sort of the, you know, goes without saying, most of us have already done this with, with our products, but, you know, we want to make our products agent-friendly.

**[15:01](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=901s)** Um, and if we only expose u-- web UIs or, or, or applications like that, um, we increase the l-likelihood of non, you know, the nondeterminism interacting with our businesses.

**[15:12](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=912s)** Instead, we should make them agent friend- agent-friendly, um, to maximize the deterministic flows that agents have with our businesses. So leveraging things like shared payment tokens or wallets or other technologies to then manage those credentials safely, um, is then important for agents so that they're able to, uh, you know, not accidentally spend a gajillion dollars on a

**[15:30](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=930s)** card. Um, so TLDR, discovery we should keep with nondeterminism, that's perfect. Payments and checkout and credentials, we want to shift towards exclusively deterministic. Um, so nondeterministic planner and constraints with verifiable parties and structured negotiation results in a small radius of risk and hopefully safe, uh, payments between agents and businesses.

**[15:54](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=954s)** So that's all I got. Thank you. [audience applauding] I have two minutes and nine seconds if people have questions.

**[16:07](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=967s)** You mentioned blockchain. Yeah. What-- Is this hosted by Tempo or Stripe, or do our own separate? Yeah. So, um, you know, Stripe supports a number of different, uh, protocols and, and, uh, a variety of networks, including Base and Tempo.

**[16:21](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=981s)** So the transaction data, uh, innately lives on those chains, and then Stripe replicates the sort of product view of that data in our own system. Yeah.

**[16:32](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=992s)** The microphone. This guy.

**[16:35](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=995s)** Um, the shared payment token's really cool. Uh, in terms of, say, like recurring budgets and payments, like I'm thinking of, you know, I wanna give OpenClaw twenty-five dollars a week to use with like a particular model.

**[16:49](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=1009s)** How, how does that, uh, kind of factor in?

**[16:52](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=1012s)** Yeah. So you touched on two points, the sort of the subscription thing and then sort of more enduring policies. Um, on the subscription side, um, in the same way you give a credit card to a business and you permit it to spend twenty-five dollars or, or whatever on a, on a periodic basis, but it still uses the

**[17:07](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=1027s)** same credential. Uh, we have a similar idea there as well, sort of similar to in OAuth access and refresh flow, where you could sort of like request, uh, subsequent usage.

**[17:16](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=1036s)** Um, and then on the, on the other part about like, uh, uh, sort of more balanced budgets, the, the sort of equivalency can work here where you just pick a higher number.

**[17:26](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=1046s)** Um, we still scope it to individual sellers, um, but you could just create infinite of them.

**[17:32](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=1052s)** Yeah.

**[17:35](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=1055s)** Um, so I'm wondering, is Stripe Projects just effectively a wrapper of these primitives that you've discussed during the session?

**[17:41](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=1061s)** Uh, yes. Th-thank you for that plug. I did not have time to include that, but yes, Stripe Projects is built on shared payment tokens and then, uh, the manner in which a seller or, uh, SaaS business can express their products is the idea.

**[17:53](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=1073s)** And then the point you touched on, the recurring part is how the, uh, monthly part would work.

**[17:58](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=1078s)** Thank you.

**[17:58](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=1078s)** Thank you.

**[18:00](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=1080s)** You mentioned that you have, uh, started this, uh, two years ago. I'm wondering about the, the number of, uh, such payments done and the v-volume of money moved.

**[18:10](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=1090s)** Yeah, we-

**[18:10](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=1090s)** Can you share something-

**[18:11](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=1091s)** We don't have public stats on any of that. Um, but I think in general we're very encouraged by it, and we're really excited about, um, trying to support more businesses and accepting that type of, uh, payment.

**[18:20](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=1100s)** Okay.

**[18:20](https://www.youtube.com/watch?v=KLSuFPj2ld0&t=1100s)** Yeah. [gavel pounding] Well, I'm at zero now, so thank you everyone. Appreciate it. [audience applauding] [upbeat music]
