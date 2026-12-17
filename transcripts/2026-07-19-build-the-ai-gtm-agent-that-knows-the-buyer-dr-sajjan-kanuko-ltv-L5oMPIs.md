---
title: "Build the AI GTM Agent That Knows the Buyer - Dr. Sajjan Kanukolanu, Position2 (Position Squared)"
video_id: "ltv-L5oMPIs"
url: "https://www.youtube.com/watch?v=ltv-L5oMPIs"
upload_date: "2026-07-19"
date_precision: "exact"
duration: "26:27"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3987
---

# Build the AI GTM Agent That Knows the Buyer - Dr. Sajjan Kanukolanu, Position2 (Position Squared)

[Watch on YouTube](https://www.youtube.com/watch?v=ltv-L5oMPIs) · uploaded 2026-07-19 · 26:27 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/ltv-L5oMPIs-build-ai-gtm-agent-that-knows-buyer))

## Transcript

**[00:01](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1s)** Hello. We know that the modern B2B selling has evolved significantly. The uncomfortable truth is that by the time the buyer reaches you, the decision is mostly made. They've researched, compared, and probably shortlisted vendors or partners that they want to work with.

**[00:20](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=20s)** That may include you or your competitors. This talk is about the architecture that lets GTM teams know the buyer more than they today.

**[00:32](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=32s)** My name is Sajjan Kanukolanu. I have twenty-plus years' experience across product, technology, and marketing. At Position² as the VP of Global Operations and Strategy, I lead the services teams and our AI native transformation from vision to positionings to deployment, where I work closely with our technology team.

**[00:54](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=54s)** We have launched seventy-five-plus AI agents specifically for our clients, eighteen-plus vertical knowledge bases that power these agents, and we've had eight hundred-plus runs per month, and this is data as of month to date June twenty twenty-six.

**[01:11](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=71s)** By the time we get to the end of the year, I expect these numbers to increase significantly.

**[01:18](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=78s)** The interesting thing about GTM and AI is that many GTM teams try to bolt AI onto their existing stack or existing processes and workflows, and therein lies the problem.

**[01:33](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=93s)** That approach itself is hindrance to scale. The interesting thing, though, is there are three different problems that GTM leaders and GTM teams have to solve in order to be successful in this AI era.

**[01:50](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=110s)** And these three are, number one, AI. By just bolting AI onto your existing systems, AI doesn't really and cannot really find out

**[02:01](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=121s)** who your buyer is. It doesn't understand their role. It doesn't understand their history. It doesn't understand their intent standalone.

**[02:10](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=130s)** That's number one. Number two is the integration itself. The old GTM stacks may not necessarily be best positioned to capture all the intent signals and the data, the CRM context, context that the AI captures on its own and bring that all together.

**[02:27](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=147s)** So the systems today, as they stand, may be broken. By putting AI on top of it is not gonna help solve a problem. The third is the architecture.

**[02:38](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=158s)** The underlying architecture has to evolve with AI at the core, and I'll talk about what I mean by that in a little bit. But the fundamental concept here is that with AI bolted on to your existing GTM systems, processes, and workflows, you will not be able to scale.

**[03:00](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=180s)** And most GTM deployments do not solve for all these three problems simultaneously. You could accomplish one and two, but if three is not accomplished or you don't solve for number three, then you still have a problem.

**[03:14](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=194s)** So it is important that all these three problems are solved together, and I will show you an architecture diagram in just a bit that's gonna walk you through how we do it at Position².

**[03:24](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=204s)** Another problem that we face is that with the buyer. The buyers are constantly evolving,

**[03:32](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=212s)** and what I mean by that is by the time the buyer reaches out to you in today's world, they are not early stage. They're actually late stage.

**[03:42](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=222s)** Here are some stats to prove that point. Ninety-four percent of buyers use GenAI as a primary research,

**[03:49](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=229s)** and these platforms are almost like a black box where we don't know what they consumed, what they read about, who they have investigated, if your organization is on top of that list or not.

**[04:02](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=242s)** And that is information that is from the Forrester twenty twenty-six research. The second stat is about sixty-seven percent of B2B buyers prefer a rep-free experience. They don't want to talk to people as they make their decision.

**[04:18](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=258s)** Eighty percent of deals, very interesting statistic. Eighty percent of deals go to the vendors who are part of the pre-contact list, so essentially buyers have already made up their mind.

**[04:31](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=271s)** And the fourth and very vital stat here is only seventeen percent, only seventeen percent of the total buying time is spent talking with potential vendors. What all these numbers tell us is the buyers do their research thoroughly.

**[04:46](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=286s)** They use various tools, including the GenAI platforms, and by the time they come talk with you or come to your website, they have made up their mind.

**[04:55](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=295s)** Now imagine a situation where the buyer does that research, comes to your website, and you have a chat window for them to engage with so they can converse with your very intelligent AI system that is now responsible for telling them about what you have to offer and how they can buy your services or product.

**[05:15](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=315s)** But many GTM systems that are bolted with AI would essentially start off with a conversation that would be something like this: "How can I help you?

**[05:27](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=327s)** What is it that you would like to... What is it that you would like to know today?"

**[05:32](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=332s)** But these are questions that actually move you backwards. They don't move you forward as an organization. The buyer has done their research, and when some basic questions are asked to them, they're actually walking out of the system.

**[05:46](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=346s)** They're not continuing their conversation. So it is very important that as a seller, you know what the buyer's needs are, you know who the buyer is, you know who the buyer is, who-- what their buying needs are, and you're able to cater to those as they engage on your site.

**[06:04](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=364s)** So what does this really mean when it comes to implementing an architecture? How does one accomplish an architecture or a system where the buyer information is known as soon as they come to your site?

**[06:19](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=379s)** There are essentially three architectural layers behind an intelligent system and running an intelligent GTM. The first is signals. This includes all the communication and information coming from your CRM systems, which includes your information about the deals, your contacts, who the owner or the sales rep is for that, who are you conversing with.

**[06:43](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=403s)** It also includes an enrichment system where you have the right information pulled out of these anonymous visitors that are hitting your site.

**[06:53](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=413s)** This system is going to work as long as that information is accurate. If you're off on the enrichment, your data is off and so is your communication.

**[07:04](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=424s)** And one of the things that we find really helpful and really useful, very important, is signals coming out of social media platforms, especially LinkedIn. What we find is the engagement, the job changes are huge signals for you to capture as an organization, which we do as ourselves, and I'll show you what, what I mean by that.

**[07:25](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=445s)** And these, these signals really help identify how and who you should target and when. So, for example, if you have an exec sponsor at your current account and that individual is leaving the organization and moving into another account, and that company is not part of your list, given that you have this exec sponsor currently as your contact,

**[07:50](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=470s)** you ought to make sure that the company that they're moving to next is part of your account list, and they become your new exec sponsor, your champion in that organization.

**[08:00](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=480s)** That's the power of social signals, and it's very important that these are captured, and not many companies leverage this in a automated, systematic way, and I'll talk about how to, how to do that in just a second.

**[08:12](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=492s)** The second layer is that of buyer intelligence.

**[08:15](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=495s)** This is about making sure you have the right information about the buyer. It all starts with, for us, at least at Position² and we believe, uh, this is how it should be for a lot of organizations,

**[08:28](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=508s)** is through a knowledge base. A knowledge base is a repository of context that you have about your product, your buyers, the ICPs, the personas, the different titles, different playbooks, different criterias of success.

**[08:46](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=526s)** Everything that makes you successful sits in a knowledge base. It also has visitor identity information, de-anonymized information sitting in your buyer intelligence database. The ICP scoring. What defines a score?

**[09:01](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=541s)** Uh, uh, what score defines a fit, and w-what score defines a buying stage versus someone who's a research mode? All these are things you have to codify within your buyer intelligence system.

**[09:13](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=553s)** Then you have a context builder. All the signals that you have need to form a context graph that I'll talk about next.

**[09:22](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=562s)** And then you need to have a routing logic. This is where you would define what message goes to who when. So if someone were to e-engage with you on LinkedIn, do they get a LinkedIn outreach or do they get a email or should they be shown a ad?

**[09:41](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=581s)** Um, these are the insights or inputs that actually go as part of your routing logic.

**[09:47](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=587s)** The third layer is that of action. Once you have the signals and the information and the intelligence from the first two layers, now it's time for action, which basically means now you have...

**[09:58](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=598s)** when user lands on your, uh, page or your website, the chat window that popped up earlier that I talked about shouldn't ask generic questions like, "What can I help you with?

**[10:09](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=609s)** What are you looking for? What's your name?" That's not the communication at this point. The communication is personalized, and I'll show you an example of what I mean by that.

**[10:16](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=616s)** It needs to identify the user, address them by name,

**[10:21](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=621s)** and talk about where they potentially left off last time they were on your site. Or based on the intent signals, the chat needs to offer them specific content.

**[10:31](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=631s)** The action also based on these signals should be about sending the right alerts and information to the rep. Too many, you lose the, the rep, the sales rep, and too few, you're not helping them hit their, hit their numbers, um, and, and get revenue for the organization.

**[10:52](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=652s)** The third piece here is that of updating the CRM. The CRM system cannot just be an update about the contacts that the sales had. It needs to be about the context on-- A-about the account that the first two layers drive for you.

**[11:09](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=669s)** And finally, the sequence trigger. The actions need to determine what type of outreach sequence need to be sent out at what time. What outreach is triggered when to who.

**[11:22](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=682s)** Without all these three layers running in tandem,

**[11:27](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=687s)** the GTM model is still obsolete, is old school, and it's not set for the AI era that we are talking about.

**[11:39](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=699s)** And here's an example of context graph. All the signals we just talked about roll into this connected record, which is per buyer. The persona, account, and deal, these are all signals and actions that are logged for every touch point across the account for every single person.

**[12:03](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=723s)** A person's signals link to their account The accounts have multiple people in them, so the buying committee information surfaces for the account based on the signals coming by person and for each account.

**[12:21](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=741s)** Then you have deal-level information here, which is very specific to sales and marketing activities. So has sales and has marketing already reached out to this individual or people, the buying committee at this account?

**[12:38](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=758s)** And all these together, with all those signals and data points and touch points, become a context graph.

**[12:46](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=766s)** The reason why a context graph is important is because without it, you don't know which account is a priority and which one is not. And therefore, when you have this information, you're able to prioritize the high-intent accounts and contacts within those accounts for your sales team and marketing to pursue.

**[13:08](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=788s)** Now, having covered the architecture and the importance of a con-- a context graph, I want to walk you through

**[13:17](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=797s)** how we implement this architecture and what that flow looks like, followed by a quick demo of what our system shows us when it comes to all the details that I just talked about, and how our system helps us identify key accounts and key stakeholders that we need to reach out to.

**[13:34](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=814s)** This is how the three-layered architecture I just talked about looks like as connected agents. When a user lands on our site, at that moment, we don't know who they are.

**[13:45](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=825s)** They're anonymous. And that is when that visit kicks off the first job, which is the identification job.

**[13:54](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=834s)** And as you'll notice, I'm using more than one source here running together, and that's because no single tool catches every visitor.

**[14:02](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=842s)** We pull the information provided by these tools, consolidate them, and dedupe them, and send it over to the next layer, which is the enrichment phase.

**[14:14](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=854s)** These tools change all the time for us, but not necessarily the architecture as such.

**[14:20](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=860s)** Once these contacts are enriched, the next layer, which is the intelligence layer, kicks in.

**[14:32](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=872s)** Here you'll notice that our ICP filter agent kicks in, which is referencing information from the knowledge base. What this does at this stage is it's looking back at the knowledge base and making sure that the contacts that come in are part of the criteria we've defined in our knowledge base.

**[14:54](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=894s)** Anything that doesn't fit, such as wrong industry or wrong geo, wrong size, wrong persona, are weeded out.

**[15:04](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=904s)** Those contacts and information are, are deleted. What fits our criteria and what's relevant

**[15:12](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=912s)** moves into a clean table of qualified accounts.

**[15:17](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=917s)** After this, the match agent kicks in. It checks for people against our CRM. Have we talked to them? Are they warm? Are they hot? That's the evaluation that happens at this stage.

**[15:32](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=932s)** Finally, the action agent kicks in. This agent decides what happens next per person.

**[15:42](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=942s)** And this could include one person from an account, or if there's a buying committee, the actions are decided for the entire buying committee per account.

**[15:56](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=956s)** Here, the action agent decides different alerts that the sales reps have to get on Slack with the right context and a draft of an email that they can possibly send.

**[16:10](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=970s)** This agent also decides if an email has to be fired up and sent over to the contacts we have. It also decides if we need to use LinkedIn for an outreach.

**[16:21](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=981s)** And this is how the workflow works, from the three-layered architecture to how we implement GTM agents today at Position².

**[16:34](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=994s)** Now let me walk you through how the system actually looks in the back end. So we saw the three-layered architecture. We saw the agents working together. Now what does the output look like is what I'll show next.

**[16:50](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1010s)** Here's a view of our system at Position², which is called Intelligence.

**[16:57](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1017s)** What you see here is as soon as I land, the system is able to understand who I am, and I see a personalized message

**[17:06](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1026s)** coming up here as part of our chat interface.

**[17:09](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1029s)** Instead of just asking me generic questions, it's actually pointing me to one of the conversations that I had with it earlier and prompting me or asking me if I want to continue there.

**[17:17](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1037s)** And if I were to say yes, it pulls up a link or gives me a link here, which I can click on and go to the specific conversation that I was, uh, part of earlier.

**[17:26](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1046s)** What you see here is a culmination of all the signals, information, and all the data that we collected as part of the user that is reflected here in a chat.

**[17:38](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1058s)** So as opposed to having a generic greeting for me, this is more personalized.

**[17:44](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1064s)** Let me now take you to our internal dashboard

**[17:49](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1069s)** and show you how this data actually is projected to us when we look at the accounts that we

**[17:58](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1078s)** are pursuing. Here's a view of the interface that gets us into a dashboard. What you have here is two key sections that we have built. One is for GTM, the other is organic.

**[18:09](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1089s)** For our conversation today, I'll be walking you through what happens when we go to our GTM dashboard.

**[18:16](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1096s)** Once you enter the dashboard, what you see are multiple cards. And for the conversation today, I will be focusing on the anonymous visitors and the LinkedIn intelligence sections. What you see here is when I click on the anonymous visitors, it takes us to a dashboard where

**[18:32](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1112s)** the flow of agents and the architecture that I showed you earlier is de-anonymizing the users. It's identifying the users that come onto our website, and it's categorizing them into multiple sections.

**[18:42](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1122s)** What you see here is we have-- Our system has identified about three thousand odd people or visitors coming in from about two hundred and eighty different accounts. And the system tells us that information technology is one of the key verticals or key industries that's visiting our site.

**[19:01](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1141s)** And this is, in fact, one of the verticals that we focus on. What you also see is the industry breakdown as well as hot signals, and this is information of people

**[19:10](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1150s)** from different companies that are being categorized as hot contacts or hot accounts at this point. This is a combination of different signals, including the conversations that have happened within HubSpot.

**[19:22](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1162s)** For the sake of the conversation here, I have changed the names, although the titles are accurate. If I were to scroll down, I have more information about these users, about the contacts, the companies they belong to, the location, as well as the industry type.

**[19:43](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1183s)** All this information is, uh, or, or can be sorted. All this information can be sorted

**[19:53](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1193s)** based on industry, seniority, different types of engagements they've had with us,

**[19:59](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1199s)** and we can also look at the companies that visit our site.

**[20:05](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1205s)** The second part to this is if I were to go to the LinkedIn intelligence, and this is a part that many GTM teams miss. LinkedIn has a wealth of information that is very useful.

**[20:17](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1217s)** What you see here is over the last few days, about a hundred people visited our site through LinkedIn from seventy-three different companies, and they've engaged with eight different posts that we put out recently.

**[20:30](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1230s)** It has a list of all the folks that have engaged and the type of engagement they've had with us. We can actually sort them out by C-suite, VPs, directors, managers, and individual contributors.

**[20:41](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1241s)** Those are the categories that we use, and you have a list of companies where they belong to. By clicking on each of these, we can actually go into very specific details about their overall engagement with us.

**[20:56](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1256s)** This level of detail really helps us bring in the right level of intelligence into our system. Now that we have looked at the architecture, let me walk you through what does tend to break when it comes to building these types of systems, and I want to focus on four key areas.

**[21:15](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1275s)** The first is the ICP drift, and this is real. Your ICPs evolve over time. For example, today you focus on a twenty million dollar ARR organization from a sort of vertical, and if you were to close a fifty million dollar or a hundred million dollar ARR firm from a different vertical, then you might realize that that is

**[21:31](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1291s)** a new area for you to focus on and for you to pursue. And that information is critical to enter into your knowledge base. Without that, your agents are working off of the old information, always giving you wrong in- wrong data that you might not want.

**[21:45](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1305s)** What this means is you need to retrain your models, to retrain your agents every quarter

**[21:53](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1313s)** with your closed won or closed lost opportunities, and this is critical. Without this, your agents are looking at wrong information, pointing you to the wrong accounts and the wrong people.

**[22:07](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1327s)** The second point is alert fatigue. If everything is flagged as hot to a sales rep, they would stop acting because it's, it just gets overwhelming for them.

**[22:21](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1341s)** And at that moment, they stop trusting the system, and the system's dead.

**[22:26](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1346s)** So it's important to use the knowledge base and the context graph to cut through the noise and focus on the alerts.

**[22:33](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1353s)** Focus on alerts from the accounts and contacts that do actually matter for the salespeople to act upon.

**[22:43](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1363s)** The third item is identity ceiling, and this is a limit that exists with tools today. A lot of these platforms, when it comes to identifying the anonymous visitors, they're almost seventy percent, a little more than seventy percent accurate when it comes to company identification.

**[23:01](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1381s)** They're only about fifteen to twenty percent accurate when it comes to individual identification, and this is a structural limit and a structural issue with these systems. The only way to truly maximize this is to keep testing different systems till you hit on one that gives you a much better numbers than what you already have.

**[23:22](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1402s)** But most important thing here is to keep these metrics in mind as you plan your GTM outreach.

**[23:30](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1410s)** And finally, the human bottleneck. The minute the approval queue feels like a chore, it's going to become backlogged. It's going to be ignored, and the system is not gonna be trusted anymore.

**[23:45](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1425s)** What this means is you need to make sure that you shrink the friction between,

**[23:52](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1432s)** let's say, a draft email that's ready to be sent to that being sent. And what I mean is if your draft email is in a spot where it's almost ready to go with very minor edit,

**[24:05](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1445s)** and you're able to kick it out with just one click, then that's a system that's gonna sustain. But if the time taken to edit an email that the AI writes

**[24:16](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1456s)** is, let's say, longer than... We look at thirty seconds. If it's longer than thirty seconds- then this is a dead initiative because

**[24:27](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1467s)** the sales would then rather focus on drafting their own email as opposed to trusting what the system gives them. Finally, I want to leave you with four key takeaways.

**[24:37](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1477s)** One, you have to start with the identity.

**[24:40](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1480s)** Not being able to identify visitors who s- who land on your site

**[24:45](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1485s)** is as good as a dead GTM project. What you need is a system that's put in place, just like what I showed you earlier or something similar to that, that is robust enough to identify the visitors coming to your website

**[24:58](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1498s)** and has a feedback mechanism where that information is able to go back into your knowledge base and vice versa. The second is the score fit and intent needs to be looked at separately.

**[25:09](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1509s)** Conflating them is going to send the wrong message to the wrong person.

**[25:14](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1514s)** The third is you need to have a policy engine that is auditable and adjustable. What it means is you need to have a system where if it doesn't work, you have a way to audit which agent or what part of the workflow, for example, like the one that I just showed you, is broken and you have a

**[25:32](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1532s)** way to go fix it, as opposed to going after a developer to help you come fix it. So you need to build a system where, as a GTM leader or a GTM team member, you are able to control the system and fix it when needed, because things do break quite frequently when it comes to AI and managing

**[25:50](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1550s)** the output from AI. Finally, you need to let the flywheel compound. What I mean by that is every send, every reply, and every closed deal should make the model smarter, should make your system smarter.

**[26:07](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1567s)** What it means is any information about wins, losses, deferred sales, all that needs to go back into your knowledge base, and your agents need to be able to capture that information to make the right decision for the future.

**[26:23](https://www.youtube.com/watch?v=ltv-L5oMPIs&t=1583s)** That's all I have for you today. Thank you very much for your time
