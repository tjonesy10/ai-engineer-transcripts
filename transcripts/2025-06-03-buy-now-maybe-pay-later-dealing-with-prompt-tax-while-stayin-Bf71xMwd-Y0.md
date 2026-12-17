---
title: "Buy Now, Maybe Pay Later: Dealing with Prompt-Tax While Staying at the Frontier - Andrew Thomspson"
video_id: "Bf71xMwd-Y0"
url: "https://www.youtube.com/watch?v=Bf71xMwd-Y0"
upload_date: "2025-06-03"
date_precision: "exact"
duration: "25:09"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4417
---

# Buy Now, Maybe Pay Later: Dealing with Prompt-Tax While Staying at the Frontier - Andrew Thomspson

[Watch on YouTube](https://www.youtube.com/watch?v=Bf71xMwd-Y0) · uploaded 2025-06-03 · 25:09 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/Bf71xMwd-Y0-buy-now-maybe-pay-later-dealing-prompt))

## Transcript

**[00:00](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=0s)** If you're building an agentic system today or going to be building it tomorrow, I want to introduce you to the concept of prompt tax. My talk's broken down into four sections: the pain of progress, what it's like to ship at the frontier, a bunch of advice in the form of battle-tested tactics, and then ultimately a series of

**[00:19](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=19s)** questions about how to think about paying back the prompt tax. Let's begin with the first section, the pain of progress. Here's a nice animation from Peter Gostev of Moonpig that shows you the Elo scores over time as AI labs are shipping new models.

**[00:36](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=36s)** But what does it actually feel like to develop with this rate of progress? Well, for me, it feels like having a birthday just about every month. Anthropic recently released things just in the last couple of weeks.

**[00:46](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=46s)** Google Gemini had a plethora of new additions to their models and functionality, and OpenAI keep shipping at a breathtaking pace. But with all these advances, as you bake a lot of those functionality into your own applications, there's a hidden prompt tax.

**[01:04](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=64s)** So what is that actually like? It's like getting a new bike on your birthday. You think about riding fast, uh, the newfound freedom you may get to go to your friend's house, but ultimately some unexpected things can happen.

**[01:17](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=77s)** You go for a ride, you don't know how to ride a bike, and you fall over and you hurt yourself. Applied to AI models, there's an incredible amount of new functionality that you can bolt into your own applications, but there are also unintended consequences by using this probabilistic system that can behave in ways that are unexpected.

**[01:37](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=97s)** Ultimately, shipping product at the frontier has this constant tension between the opportunities that new AI models can give versus the risks that you could introduce, either regressions or unintended consequences to your products.

**[01:52](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=112s)** Let's look at what shipping at the frontier of AI is really like. I'm the CTO of a company called Orbital with offices both in New York and London. The mission of our business is to automate real-estate due diligence so that we can fast-forward the transaction of properties.

**[02:09](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=129s)** Why does this matter? We all live in homes. We all work in offices, and every time those get developed and bought and sold, real estate lawyers are involved in the due diligence of those properties which often in-involve reading mountains of paperwork, um, hunting for needles in a haystack in order to find red flags for their clients before

**[02:27](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=147s)** those properties can be transacted. Our agentic software helps to supercharge that process by radically reducing the time to find those needles in a haystack and compile all the needed paperwork in order to complete a real estate transaction.

**[02:43](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=163s)** This is our team. It's neither New York or London, but it's sunny Mallorca. We were at an off-site. We're roughly eighty people. Half of that is the product engineering team, and in terms of how we're structured, we have a product manager and designer that head up the team.

**[02:55](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=175s)** We then have domain experts that are embedded in that team. We then have software engineers and AI engineers and a tech lead that oversees, uh, the delivery of how all of this sort of cross-functional team works together to ship working agentic products.

**[03:13](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=193s)** Let's rewind way back to January twenty twenty-four. We had just developed our first agentic product called Orbital Copilot. It thought like a real estate lawyer, and we started selling that to lawyers inside law firms and to real estate professionals in various businesses that needed access to, to the work that Orbital Copilot can perform.

**[03:37](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=217s)** I'm gonna show you a quick demo of the product. It's on sort of warp speed, so it'll go pretty fast and I'll, uh, talk through it pretty quickly. But I thought it might be helpful to see what a sort of long-running task usually performed manually by lawyers reading paperwork and compiling all of the information that is extracted

**[03:57](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=237s)** manually, whereas now we have an agentic tool that does that automatically. Here we go. So we start by first clicking on a report. We choose the appropriate occupational lease report.

**[04:07](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=247s)** It then is gonna ask us to upload some documents. In this case, I've uploaded both a deed and a lease. One I think has about thirty pages, the other has about seventy pages, so about a hundred pages in total.

**[04:18](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=258s)** It first starts to OCR all these documents because they have handwritten and typed text, so they need to be OCR'd and structured before they can actually start with the real heavy lifting.

**[04:28](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=268s)** And here it goes. So on the left-hand side there, you can see the agentic system has sort of created a plan, broken that plan down into many subtasks. Each one of those subtasks are its own agentic system with multiple LLM calls.

**[04:42](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=282s)** It's been given an objective to find the date of the lease or the current annual rent, and it's reading all of these le-- legal documents that you see on the right, uh, to find the appropriate answers.

**[04:53](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=293s)** And as you can see, each of them going green here. Uh, we'll wait until the last one completes, and then a final report can then be manually reviewed much more quickly by a lawyer because all of the necessary information has been extracted.

**[05:06](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=306s)** And as you can see here, the citations can be clicked on very easily so that a licensed real estate lawyer can kind of go back to the ground truth.

**[05:16](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=316s)** And then the final step was downloading the Word report, uh, to get stored in the system and ultimately sent to a client in order to progress the transaction.

**[05:27](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=327s)** Okay, so that agentic system, how has it actually performed over time? Well, let's rewind back to when that blog post was written. We commercialized our agentic agent eighteen months ago.

**[05:37](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=337s)** We were basically only burning less than a billion tokens. We're now within touching distance eighteen months later, almost consuming twenty billion tokens every month on the behalf of, uh, real estate lawyers who are working on the behalf of their clients to process these real estate transactions.

**[05:56](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=356s)** So twenty billion tokens worth of work that was usually done manually by lawyers is now done automatically by our agentic product. We've also gone from eighteen months ago doing exactly zero in revenue- We've scaled that aggressively too to now doing sort of multiple seven figures in revenue, um, of annual recurring revenue over time, and that continues to

**[06:19](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=379s)** scale, and we're immensely proud of that. So

**[06:23](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=383s)** where have we got to? Or where did we start and where have we got to? We started on GPT-3.5. We had all these system one models that we went through.

**[06:31](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=391s)** One of my personal all-time favorites was GPT-4 32K. Um, radically expensive, but it enabled for the first time an agentic system because of that increased context window. We then migrated to 4 Turbo, 4o.

**[06:45](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=405s)** We're now using 4.1, 4.1, and we also went to the system two models, going from o1-preview when it first came out all the way to the latest sort of o4-mini and everything in between.

**[06:56](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=416s)** We've had to make some decisions along the way for better or worse, and I wanna articulate three of them. The one was to optimize for prompting over fine-tuning. The reason for that is we wanted to maximize the speed of development.

**[07:11](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=431s)** We got feedback from users, we adjusted a prompt, and those prompts were pulled in real time into the agentic system, and so changes could much more easily get incorporated into the product, especially in the early days when we were finding product market fit.

**[07:25](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=445s)** And now, once we've had it, we can continue to ship features at a blistering pace, uh, by just simply adjusting prompts over time. The second was this heavy reliance on domain experts.

**[07:37](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=457s)** These are private practice real estate lawyers who worked in law firms who've come to work for Orbital. They have decades' worth of experience, and they are effectively writing many of the prompts that take the experience that they've learnt over many decades and essentially teach an AI system about that expertise, so it has it itself.

**[07:57](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=477s)** And the third, um, and probably most controversial one, given how eval systems are all the rage, is we've elected to go for vibes over evals. Um, we very much would like an eval system.

**[08:07](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=487s)** It's always sort of just within touching re-- distance on the roadmap, but it's pretty incredible seeing the growth we've had, both in terms of tokens, both in terms of revenue, both in terms of user feedback, that we've come all this way in eighteen months on pretty much vibes alone.

**[08:22](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=502s)** And by vibes, I mean not a rigorous evaluation system that's, uh, objective, but more human beings, usually the domain experts, uh, testing out a system prior to its release.

**[08:35](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=515s)** Sometimes just getting a more subjective feel, sometimes logging things down in spreadsheets and figuring out if things have regressed, uh, from, um, prior, uh, model changes, but nothing that's terribly comprehensive and much more open to subjectivity.

**[08:53](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=533s)** So our prompts can be broken down into two areas. The one, agentic prompts. These are pretty much owned by AI engineers. These are system prompts. They're in-- prompts that, um, deal with helping the model choose what tools to use and when.

**[09:09](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=549s)** And then more domain-specific prompts used by our real estate lawyers, um, that teach the system, uh, its expertise in the real estate domain. So this is the number of domain-specific prompts over time.

**[09:23](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=563s)** Uh, we've gone from near zero in the early days to well over one thousand prompts, uh, now. The challenge with this is that more prompts equals more prompt tax, and I'll dig into why this matters fairly shortly.

**[09:38](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=578s)** So when a new AI model drops, what we do? We experiment with it rigorously in the week, whether that's the AI engineers or the domain experts. Ultimately, what we're experimenting for is we often have features that we've envisioned.

**[09:51](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=591s)** We wanna unlock those features with new capabilities, and we wanna see whether the models are now fit for purpose. Or we could get inspired with new ideas, um, based on our experimentation.

**[10:03](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=603s)** We then also need to figure out how much prompt tax is actually required to migrate the prompts we have to this new model, as well as there's this inherent fear that exists.

**[10:13](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=613s)** We don't know exactly what will happen if we ship this new AI model. Um, there's a lot of unknown unknowns, and so that inherently creates a bunch of fear, and it's our job to sort of pinpoint where that's coming from.

**[10:26](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=626s)** Is it rational? Can we mitigate it? If not, let's ship.

**[10:32](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=632s)** I wanna stress that prompt tax, at least for me, is not technical debt. If I think about technical debt, often you're optimizing for shipping quickly, um, and you may fix later.

**[10:42](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=642s)** By that, um, the feature that you ship may never end up finding product market fit, and you may just delete it. Or that little prototype that you thought was just gonna stay a prototype becomes the core part of the product and needs to be fundamentally rebuilt as you scale.

**[10:58](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=658s)** Prompt tax, however, there's this desire to upgrade now. New models often unlock new capability, and baking them into your agentic product is immensely valuable. The problem is of-- because of these unknowns, you don't know exactly what it's going to improve and what it's gonna break.

**[11:16](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=676s)** And so it's this idea of, can we fix things on the fly? Is there an optimal way to release this new model to sets of users, figure out from them, get their feedback on what's working well and what's not, fix that as quickly as you can, um, and then roll it out to as many people as possible?

**[11:35](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=695s)** That way, you maximize the benefits of the new AI model while mitigating, hopefully, as many of the downside risks of the model, uh, regressing any prior functionality that users have relied on.

**[11:50](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=710s)** Okay, third section. Let's spend some time on some of the advice that is in the form of battle-tested tactics that my team and I have discovered over the last eighteen months.

**[12:03](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=723s)** When we've migrated from system one models like GPT-4o to system two models like o1-preview, there's sort of, um, three things we've come across. This idea that in system one models, we often had to be very specific about how to accomplish tasks.

**[12:18](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=738s)** With system two models- We didn't need to do that. We needed to strip all that out and just specify what to do. Related, the second point of making them leaner, but specifically system one models, you often needed to repeat a lot of the instructions to make sure it followed those instructions as closely as possible.

**[12:36](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=756s)** With system two models, those could also be removed. And then the other idea is just fundamentally unblocking the model. System two models don't like to be given too many constraints.

**[12:47](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=767s)** They like to be given a clear objective and then given time to sort of think through all of the permutations and rationalize and reason about the context you've given them in order to find the appropriate plan and ultimate end result to feed back to you.

**[13:05](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=785s)** We often-- you know, we love system two models, but system one models can be really helpful. They're often cheaper, they're often faster, but one extra piece is that they often have thought tokens that either we emit those thought tokens to users because especially in our domain, real estate lawyers would like the added explainability of understanding sometimes how

**[13:27](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=807s)** the model has thought about a complex legal matter. Or second, we use them for debugging that when something isn't working based on our own, uh, experimentation or based on feedback from users, we can then dig into those thought tokens and see what might have gone wrong.

**[13:44](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=824s)** The other piece is software developers have been really aware of feature flags over time to sort of progressively roll out new functionality to mitigate risk. Uh, the same concept can be applied to rolling out new upgrades to AI models.

**[13:59](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=839s)** But I think there's the change aversion bias, the change aversion bias, this idea that, um, there is inherently more anxiety to the system you're moving to than the system you were at.

**[14:13](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=853s)** Just because the system you were at, people knew it. Even if it had substantial downsides, you were aware of those. But when you move to a new system, it could have the same downsides, it could have other ones, but there's a net-- a, a natural anxiety that's heightened by moving to one of these new models.

**[14:30](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=870s)** There's this idea of sort of poking the bear. Um, you may end up being fine if nobody knew that you were moving to a new model, but simply by articulating that there is a new model that you're moving to, everybody's on a heightened state of awareness to try to look out for issues, and those issues can sometimes

**[14:48](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=888s)** outweigh the positives of moving to the new model.

**[14:54](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=894s)** We created a team mantra about betting on the model. A lot of people have talked about this. Do not build SaaS software today for features that will only exist today.

**[15:03](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=903s)** Try to imagine where AI models are gonna be three, six, twelve months from now, and bet that they're gonna get smarter, cheaper, faster, and have more capabilities. If you bet right, you can build features that as AI models become more capable, they make your product better, and you're not stagnating by building stuff today, but you're growing with

**[15:23](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=923s)** those models over time. And so by creating this mo-mantra, we were able to talk about it in terms of meetings to just sort of short-circuit some of the thinking to be like, "Hold on.

**[15:34](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=934s)** Are we actually thinking correctly about this product feature, and can we think about it a bit differently if we think into the future as opposed to the now?"

**[15:43](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=943s)** The other i-- hack we have is using system two models to help us migrate prompts. A lot of the prompts have been created for a world with prior models, but when the latest model comes out, it knows itself.

**[15:55](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=955s)** It's often better than prior models, and by feeding that domain-specific prompt into the new model, it can help us migrate those, uh, prompts and radically, uh, decrease the amount of manual human effort required.

**[16:11](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=971s)** We also need to make some pretty tough calls. Life is uncertain. You don't know what exactly is going to happen with this probabilistic model with new capabilities. Uh, your users are going to feed it the same things they've always, uh, fed your system.

**[16:26](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=986s)** They're gonna feed it new use cases and new prompts. And so ultimately, there's a lot of uncertainty embedded in moving from model to model. Ultimately, we found that you need a person, a team that is able to take on that risk, that there will be positives and negatives of moving to the new model.

**[16:46](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1006s)** But you need to make that call, you need to ship, and then deal with the consequences after shipping. Obviously, mitigate a number of the risks along the way, but there's this inherent anxiety, as I mentioned before, that you need to get over, and sometimes that just takes a little bravery to say, "Let's ship.

**[17:04](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1024s)** It's gonna be all right. Let's go." It also really helps to make sure that you have a strong feedback loop, whether this is manually given to you from your users, whether you can bake this into the product's UX via a simple sort of thumbs up, thumbs down feedback.

**[17:19](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1039s)** Get that feedback in the hands of your AI engineers and your domain experts as soon as possible. We've built a system today that feedback comes to us through the product.

**[17:30](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1050s)** It immediately gets sent to a domain expert, and that domain expert evaluates it, figures out what prompt needs to get changed, makes that change, and then ships that into production to not only fix that for that user who gave us the feedback, but also fix it for any other user who is on the system.

**[17:48](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1068s)** And we can do that sometimes in minutes or hours, as opposed to the days or weeks-long cycles that are sometimes more traditional, uh, with bugs coming in.

**[17:58](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1078s)** Demis Hassabis, the chief exec of Google DeepMind, uh, put his finger on something that I think is really important in the Hard Fork podcast the other day, and I'll, I'll let him talk through it in his own words here

**[18:15](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1095s)** Um, one of the challenges I think of this space is obviously the underlying tech is moving unbelievably fast. And I think that's quite different even from the other big revolutionary techs, internet and mobile.

**[18:26](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1106s)** At some point you get some sort of stabilization of the tech stack so that then the pro-- you know, the focus can be on product, right? Or, or exploiting that tech stack.

**[18:35](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1115s)** And what we've got here, which I think is very unusual, but also quite exciting from a researcher perspective, is that the, the tech stack itself is, uh, evolving incredibly fast, as you guys know.

**[18:45](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1125s)** So I think that makes it uniquely challenging actually on the product side. Um, not just for us at Google and DeepMind, but for startups, for, for anyone really. Any, any, any, uh, company, small and large, is where do you-- what do you bet on right now when that could be a hundred percent better, uh, in a year,

**[19:03](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1143s)** as we've seen? And, and so you've got, you've got this interesting thing where you need kind of fairly, um, deeply technical sort of product people, product designers and managers, I think, to-- in order to sort of intercept where the technology may be in a year.

**[19:17](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1157s)** So there's things it can't do today, and you wanna design a product that's gonna come out in a year. So you've got to kind of put-- you've got a pretty deep understanding of the tech and where it might go to, to sort of work out what features you can rely on.

**[19:28](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1168s)** And so it's, it's, it's, uh, an interesting one. I think that's what you're seeing so many different things being tried out, and then if something works, we've got to really double down quick.

**[19:40](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1180s)** I think there's a real opportunity here for the AI engineering community. We used to talk about this with software engineers, that there were sort of product engineers and then engineers.

**[19:49](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1189s)** And if you could be a product engineer who sort of understood the customer problem, it was incredibly powerful to sort of connect those dots, both the technical and the user need.

**[19:58](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1198s)** And I think AI engineers who are more sort of product AI engineers, the sort of bottoms-up understanding what capabilities these models have and turning them into, uh, product features that solve very real user problems.

**[20:13](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1213s)** That connective tissue, the least amount of people, if it's embedded within one single AI engineer or a team of them, I find that to be an incredibly promising proposition for the future of the AI engineering community.

**[20:28](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1228s)** Last section, let's talk about paying the prompt tax. Or actually, given that this tension exists, maybe we should just ship now. Let me dig into it with a series of questions.

**[20:37](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1237s)** Ultimately, the meta question I have is what gives us more confidence to ship at the frontier of this AI?

**[20:45](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1245s)** As AI is moving faster and faster, more functionality is coming out, everybody's agentic product surface area is getting bigger and bigger. Having more confidence over time is going to enable us to continue to innovate.

**[21:01](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1261s)** We've built our product for the last eighteen months, mostly on vibes, but I'm well aware of this idea of will vibes ultimately scale as the product surface area increases?

**[21:13](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1273s)** At the moment, it's doing well between a combination of domain experts and user feedback that comes in real time and that we have tooling to act on it very quickly.

**[21:23](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1283s)** That's scaling incredibly well. But at some point, I can imagine that becomes harder or breaks down. And so the question is, is an eval system the answer to that?

**[21:34](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1294s)** Maybe. Maybe it alleviates that, maybe it bends the curve down and allows us to sort of push even further. But given all the edge cases, given the randomness or the sort of underlying probabilistic nature of these LLMs, um, and in our case, in real estate legal, we have not only the correctness of the answer, we have the

**[21:55](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1315s)** style of that answer, we have the conciseness, and we have all of the correctness of all of the citations. That is quite a complex number of things to embed in an eval system for all of the different prompts and use cases that real estate lawyers throw at our system.

**[22:10](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1330s)** And I can imagine your own agentic systems, if you had to evaluate all of the different edge cases as opposed to just the happy paths, it becomes prohibitively expensive, prohibitively slow, and it might even be a bit of an impossible task to create that many evals as your product velocity is growing over time.

**[22:30](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1350s)** The progressive delivery, maybe that's the way forward. Back to the prompt tax idea, uh, upgrade now and fix on the fly. Maybe fixing on the fly can be done by rolling this out internally first, then to a limited number of sort of progressive users and scaling that up to fifty or a hundred percent of users over time.

**[22:50](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1370s)** Maybe it's calibrated based on the amount of feedback that comes in. You just incrementally turn it on for more and more users up until your own internal teams get swamped with too much feedback, and then you dial it back, and you play that game all the way until you get to a hundred percent and feedback is fairly

**[23:07](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1387s)** minimal that needs to end up changing the product over time.

**[23:13](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1393s)** There's probably a myriad of other tactics I either haven't covered here or that you've experienced yourself, and I guess this is a, a, a call out to the AI engineering community of just what other battle-tested tactics are there?

**[23:25](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1405s)** Which ones can we add here? Feel free to reach out to me and let me know, um, and maybe we can collaborate together with them on a future presentation and share them with the wider community.

**[23:37](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1417s)** So for me, the central thesis of this presentation, this idea of buy now, if you wanna stay on the edge of the AI frontier, if you wanna maximize the opportunity from all of the capabilities that these ne-new models enable, you need to ship.

**[23:53](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1433s)** You need to get that in the hands of your agentic product. You need to get that in the hands of users. Um, and that anxiety may not be real.

**[24:03](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1443s)** You may not have to pay for any of, uh, the downside risk that doesn't occur. Or maybe you do. Maybe that progressive, uh, tactic of sort of incrementally rolling it out, fixing some feedback for one or two users before it rolls out to hundreds of thousands or tens of thousands is the way forward.

**[24:22](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1462s)** But very much for me, my emphasis, I wanna stay on the frontier. It means I need to buy now, and whether I pay for it or not later is still to be determined on a case-by-case basis.

**[24:37](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1477s)** So that's the end of my presentation. Big thank you to my team. Many of these, these ideas come straight from them, so thank you very much. And finally, I'm Andrew Thompson, CTO of Orbital.

**[24:48](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1488s)** Feel free to email me or reach out to me on LinkedIn. Um, I'd love any feedback about this talk, good or bad, um, and continue the discussion. And maybe, just maybe, once we've built our eval system, we roll that out, I will have a-another presentation all about the trials and tribulations of that process and whether it solved

**[25:07](https://www.youtube.com/watch?v=Bf71xMwd-Y0&t=1507s)** a number of the things I've raised here today.
