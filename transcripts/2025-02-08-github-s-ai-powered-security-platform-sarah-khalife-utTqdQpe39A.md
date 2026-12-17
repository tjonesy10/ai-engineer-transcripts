---
title: "GitHub's AI Powered Security Platform: Sarah Khalife"
video_id: "utTqdQpe39A"
url: "https://www.youtube.com/watch?v=utTqdQpe39A"
upload_date: "2025-02-08"
date_precision: "exact"
duration: "23:45"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4597
---

# GitHub's AI Powered Security Platform: Sarah Khalife

[Watch on YouTube](https://www.youtube.com/watch?v=utTqdQpe39A) · uploaded 2025-02-08 · 23:45 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/utTqdQpe39A-githubs-ai-powered-security-platform))

## Transcript

**[00:00](https://www.youtube.com/watch?v=utTqdQpe39A&t=0s)** [upbeat music] Thank you all for joining today. Thank you for staying if you stayed from the previous session as well.

**[00:18](https://www.youtube.com/watch?v=utTqdQpe39A&t=18s)** I know there were a bunch of GitHub talks, so I'm all, uh ... I'm very excited that you got to hear from all of us from all different places within the company, but also from all different teams.

**[00:28](https://www.youtube.com/watch?v=utTqdQpe39A&t=28s)** Um, so you heard a lot about Copilot. A lot, a lot about Copilot. Copilot today, Copilot tomorrow, Copilot in the next year, maybe in a couple years. So from Workspaces to G- uh, Copilot Enterprise to Copilot Futures, there's so much more going on with Copilot itself.

**[00:45](https://www.youtube.com/watch?v=utTqdQpe39A&t=45s)** But what we really want to actually do within GitHub is not only incorporate some of the new features and capabilities within Copilot only, but we also want to incorporate it as part of the platform.

**[00:55](https://www.youtube.com/watch?v=utTqdQpe39A&t=55s)** So everything within the platform itself will start having AI in it. So today you've heard a lot about Copilot. Uh, obviously we're at an AI conference, so if you didn't, that would've been a bad thing.

**[01:06](https://www.youtube.com/watch?v=utTqdQpe39A&t=66s)** But with collaboration, productivity, and security, those some of our, our, some of our biggest aspects of the GitHub core platform capabilities there, from pull requests, as you heard some of the code review things that were happening earlier on.

**[01:18](https://www.youtube.com/watch?v=utTqdQpe39A&t=78s)** But also from productivity perspective, how do you gain momentum and get more developers excited to do their work across their, um, developer platforms, and especially if they're using GitHub Copilot.

**[01:29](https://www.youtube.com/watch?v=utTqdQpe39A&t=89s)** Uh, how do you get that momentum going from a productivity perspective? And then security. Security, I feel like hasn't been talked about as much in terms of how can we improve AppSec with AI rather than just how do we talk about security around AI.

**[01:44](https://www.youtube.com/watch?v=utTqdQpe39A&t=104s)** Security around AI, around AI is probably something talked about all the time, from legal to privacy to everything in between. Um, but what we want to do at GitHub is to also incorporate AI to make sure that security is also being progressed along with the new capabilities that we're seeing today.

**[02:02](https://www.youtube.com/watch?v=utTqdQpe39A&t=122s)** And everything that GitHub does, we want to do it with scale. We wanna build our integrations and our APIs. So anything that I've talked about today is generally API backed, or there's a third-party integrator that also comes in and helps with a lot of the capabilities.

**[02:15](https://www.youtube.com/watch?v=utTqdQpe39A&t=135s)** There's never one path that solves all the answers, so we want to make sure that all of our customers, you know, have a pathway to a solution, have a path to that solution.

**[02:25](https://www.youtube.com/watch?v=utTqdQpe39A&t=145s)** Today, if you didn't know, actually this might be not the latest numbers actually. [laughs] Um, but I think ex- the numbers are more. I haven't updated the slide in a while.

**[02:34](https://www.youtube.com/watch?v=utTqdQpe39A&t=154s)** But there's over 100 million developers registered on GitHub. There's four million organizations, 90% of the Fortune, um, 100 companies, which sometimes I'm surprised by the numbers because I know everybody uses GitHub, but, like, 90% of the Fortune 100 is mind-blowing.

**[02:50](https://www.youtube.com/watch?v=utTqdQpe39A&t=170s)** I work with customers day in, day out, but this is still mind-blowing to see because that is how we get a lot of our feedback. That's how we get a lot of our community part of the conversation.

**[03:00](https://www.youtube.com/watch?v=utTqdQpe39A&t=180s)** That's how we build a lot of our features. Anything that we do, we incorporate that community back into that conversation.

**[03:08](https://www.youtube.com/watch?v=utTqdQpe39A&t=188s)** Um, by means of introductions, I'm Sarah Khalife. I'm a principal solutions engineer here at GitHub. I've been at GitHub for about four and a half years now, which is a long time [laughs] for GitHub's life.

**[03:20](https://www.youtube.com/watch?v=utTqdQpe39A&t=200s)** Um, and it was pre-Copilot, pre some of the capabilities, pre, almost pre-Actions if you used Actions. So, you know, we've seen the platform grow a lot during the last couple years.

**[03:32](https://www.youtube.com/watch?v=utTqdQpe39A&t=212s)** But like I said, the community is what really makes it the biggest, better platform across the board. Our customers, our vendors, our partners, everybody that is part of that conversation, um, is how we really get into the next iteration of what we're gonna build.

**[03:46](https://www.youtube.com/watch?v=utTqdQpe39A&t=226s)** And I'm lucky enough to work with a lot of customers, so I'm working on the customer side of things. All my customers today are financial services, but over the last four and a half years, I've been working with all types of customers from all different parts of the industries outside, um, in this enterprise world that we live

**[04:01](https://www.youtube.com/watch?v=utTqdQpe39A&t=241s)** in. So I did a quick introduction of what is the GitHub platform today. We talked about Copilot, but that's only one aspect. We talked a little about collaboration. You heard about it earlier on through Christina and Chris's session.

**[04:16](https://www.youtube.com/watch?v=utTqdQpe39A&t=256s)** Um, you also heard a lot about productivity, especially with Copilot being that, in that conversation. But today we're gonna talk about GitHub Advanced Security and how we're incorporating AI into that.

**[04:26](https://www.youtube.com/watch?v=utTqdQpe39A&t=266s)** If you haven't heard of GitHub Advanced Security, don't worry, I'm gonna cover what is GitHub Advanced Security. And then we're gonna t- talk about some of the new features that are coming along that are the AI aspects into Advanced Security.

**[04:37](https://www.youtube.com/watch?v=utTqdQpe39A&t=277s)** And then we'll do a live demo, 'cause as you can see, all of our GitHub teams here love doing live demos, even if they don't work, or if they work better than they expect, which is a very great example of what happened in the earlier session today.

**[04:50](https://www.youtube.com/watch?v=utTqdQpe39A&t=290s)** So we'll be focusing on one aspect of the platform, and then we'll be talking about specifically security. So how can we incorporate security in our day-to-day work, and then how can AI improve that experience for developers?

**[05:04](https://www.youtube.com/watch?v=utTqdQpe39A&t=304s)** Who here has used GitHub Advanced Security? Anybody? Nice. A couple, couple people. So what is GitHub Advanced Security? So Advan- G- uh, GitHub Advanced Security allows you to incorporate, think of it as the, your AppSec aspects into your developer platform day in, day out, and has that GitHub experience.

**[05:22](https://www.youtube.com/watch?v=utTqdQpe39A&t=322s)** So when we talk about Advanced Security, we have code scanning. Code scanning allows you to do SAST and other types of s- code scanning within the developer platform, within the GitHub ecosystem to find vulnerabilities and detect different patterns that are vulnerable to then help remediate them faster.

**[05:37](https://www.youtube.com/watch?v=utTqdQpe39A&t=337s)** With code scanning today, there are two aspects that I would say are the more popular aspects to talk about, and we can talk about a lot more if you wanna come to the GitHub, uh, Microsoft and GitHub booth later on.

**[05:47](https://www.youtube.com/watch?v=utTqdQpe39A&t=347s)** But code scanning today allows you to detect vulnerabilities using CodeQL, which is our internal or proprietary language, I guess. But it's open source, so you can actually build it, your own queries yourself.

**[06:00](https://www.youtube.com/watch?v=utTqdQpe39A&t=360s)** But with code scanning today, it allows you to detect different vulnerable patterns across your code. It'll find the data flow and be able to analyze that data flow to understand where the vulnerability is and what type of source and exploits you have within that vulnerability.

**[06:14](https://www.youtube.com/watch?v=utTqdQpe39A&t=374s)** So that makes it super powerful, especially when we talk about some of the AI aspects that we're adding to it, because we have the context and we have that information in there.

**[06:22](https://www.youtube.com/watch?v=utTqdQpe39A&t=382s)** With CodeQL today, there are more than-

**[06:26](https://www.youtube.com/watch?v=utTqdQpe39A&t=386s)** I don't even know how many query packs that we offer internally or from the GitHub side, but we also bring in that community. So anything that we do is community-backed.

**[06:34](https://www.youtube.com/watch?v=utTqdQpe39A&t=394s)** And sorry, I keep hitting the mic. But anything that we do is community-backed. So when we talk about CodeQL, it's not just our queries, it's Microsoft queries, it's Google's queries, it's Uber's queries, and so forth.

**[06:44](https://www.youtube.com/watch?v=utTqdQpe39A&t=404s)** And we build that aspect of community in even in security, just because we know there's never gonna be GitHub is gonna answer every single question that you may have, especially for the companies that you work for.

**[06:56](https://www.youtube.com/watch?v=utTqdQpe39A&t=416s)** The other aspect of code scanning is to incorporate third-party integrations. So again, this is where our vendor and partnership comes through. So if you're using something like container scanning, code scanning today, CodeQL specifically, is more focused on SAST.

**[07:08](https://www.youtube.com/watch?v=utTqdQpe39A&t=428s)** We're not gonna do container scanning today, at least not in the near future. So why not incorporate some of the results back into your pull request and get that inform- information and feedback sooner than later?

**[07:19](https://www.youtube.com/watch?v=utTqdQpe39A&t=439s)** So that's an aspect of third-party integrations. Code scanning, infrastructure-as-code scanning... Uh, sorry, um, uh, container scanning, infrastructure-as-code scanning, or any other third parties that you want to integrate with, you can do that through SARIF inputs through code scanning.

**[07:33](https://www.youtube.com/watch?v=utTqdQpe39A&t=453s)** The biggest win, which all my customers have loved, and I don't know if you've felt it if you're doing even open source work, is secret scanning. Secret scanning is a lifesaver in many, many cases.

**[07:45](https://www.youtube.com/watch?v=utTqdQpe39A&t=465s)** How many times has somebody accidentally left some, you know, secrets, maybe AWS or Azure keys in their [laughs] in their log file without realizing, and, you know. It happens. You do a test file and you forget to add it to your .gitignore.

**[08:01](https://www.youtube.com/watch?v=utTqdQpe39A&t=481s)** It saves, it saves a lot of Bitcoin miners [laughs] uh, being spun up within your environment. So secret scanning does a full-blown analysis of secrets across your repositories, from API keys to your own custom secrets and using AI, that I'll be talking about in a little bit, on how to detect other types of secrets that are just plain

**[08:22](https://www.youtube.com/watch?v=utTqdQpe39A&t=502s)** text, but really hard to reduce the amount of false positives on them. AI can really help with that. So with secret scanning, it's been the biggest win across all of my customers, and it's been a big, big discussion on how do we prevent things, but also how do we reactively and proactively prevent things?

**[08:38](https://www.youtube.com/watch?v=utTqdQpe39A&t=518s)** So proactively, what we have incorporated was push protection, so it allows you to block any pushes that are coming to the GitHub ecosystem before the secret is being exposed or before it goes into your Git commit history.

**[08:50](https://www.youtube.com/watch?v=utTqdQpe39A&t=530s)** So then you can... You don't have to revoke it at that point. But once it is in your Git commit history, We don't recommend deleting anything in your Git commit history, especially if you work for a regulated industry that goes through audits and has to maintain a lot of historical aspects very, uh, precisely.

**[09:06](https://www.youtube.com/watch?v=utTqdQpe39A&t=546s)** That's where we just recommend, hey, we are able to detect not only your current state, but all your Git history and other issues, pull requests, comments and pull requests and so forth, if there's any secrets in those, and we re- really recommend revoking them.

**[09:21](https://www.youtube.com/watch?v=utTqdQpe39A&t=561s)** And last but not least, supply chain security. If you have maybe heard of it as Dependabot is one of the tools within the supply chain security aspect of it.

**[09:30](https://www.youtube.com/watch?v=utTqdQpe39A&t=570s)** Dependabot allows you to detect dependencies that are vulnerable today. So with Dependabot, it gives you an opportunity to say, "Hey, I found vulnerabilities for these dependents or found that these dependencies are vulnerable, so maybe we need to upgrade to the latest version."

**[09:44](https://www.youtube.com/watch?v=utTqdQpe39A&t=584s)** There's gonna be some additional AI components that are being added to that as well, but that's something that I won't be covering as much today because that's still early- earlier on in the stages there.

**[09:54](https://www.youtube.com/watch?v=utTqdQpe39A&t=594s)** Some of our secret scanning partners that we work with today are very much common vendors that you might be working with throughout the, your day-to-day. But this is where, again, we talk about the community and the vendors and the partners that we work with because what we do is, for secret scanning, is not only incorporate their patterns,

**[10:13](https://www.youtube.com/watch?v=utTqdQpe39A&t=613s)** but we also push them to improve how they're doing their patterns to make sure that their vulnerability, their, their secrets are, in, in general, are not going to create a lot of false positives.

**[10:23](https://www.youtube.com/watch?v=utTqdQpe39A&t=623s)** So we create a, um, kind of like a mechanism for them to add hashes and more kind of more specific information to be able to detect these secrets almost at ninety-nine percent, ninety-nine point nine something percent.

**[10:34](https://www.youtube.com/watch?v=utTqdQpe39A&t=634s)** I don't know the exact average that we have today, but it's pretty high up there, and it reduces the amount of false positives so significantly when you use some of our high, uh, high-fidelity partners that we work with.

**[10:48](https://www.youtube.com/watch?v=utTqdQpe39A&t=648s)** So at any given point in time, GitHub really believes security should be part of the day-to-day responsibilities of everybody. It's a shared responsibility. It's never just AppSec saying, "Hey, you need to fix these, uh, these ten vulnerabilities by tomorrow or else we can't deploy."

**[11:04](https://www.youtube.com/watch?v=utTqdQpe39A&t=664s)** It's never just, uh, you know, the developer trying to figure out how to fix this vulnerability that they've never even heard of or maybe not even understands to then be able to deploy on time.

**[11:14](https://www.youtube.com/watch?v=utTqdQpe39A&t=674s)** So it should be a more of a shared responsibility. So our goal is to bridge that gap and make that conversation a lot easier. So anything that we do with advanced security, anything that we're doing with AI allows you to really add that aspect into it.

**[11:27](https://www.youtube.com/watch?v=utTqdQpe39A&t=687s)** So what can AI do for us? How can we benefit with sec- How can AI benefit security? With AI, there's so much more that you can do, and especially with generative AI, as you can see with Copilot, with all the new customers, vendors, partners that you're seeing here at this conference.

**[11:44](https://www.youtube.com/watch?v=utTqdQpe39A&t=704s)** There's just so many aspects to it. So the first couple things that we've noticed right off the bat is easier identification. How can we help-- How can AI help us identify vulnerabilities or secrets much easier?

**[11:57](https://www.youtube.com/watch?v=utTqdQpe39A&t=717s)** How can we have faster remediation? So when you identify things, if you're not fixing them, then what's the point of identifying them half the time, right? If you're not gonna fix the vulnerabilities, that's where the actual issue is.

**[12:09](https://www.youtube.com/watch?v=utTqdQpe39A&t=729s)** It's easy to find vulnerabilities lately, a lot more easier than they were before, but fixing them is the actual issue, and that's where the productivity aspect also comes into play.

**[12:19](https://www.youtube.com/watch?v=utTqdQpe39A&t=739s)** And last but not least, driving that productivity. The faster you're able to fix vulnerabilities, the faster you're able to be a little more productive, increase your, like, security risk postures of where your company may be today, reduce the amount of, you know, turmoil that you have to hit, uh, you know, by deploying earlier on with the fix

**[12:38](https://www.youtube.com/watch?v=utTqdQpe39A&t=758s)** rather than waiting till, like, production or after production or when a customer is using your product already. But in general, this is where AI-- we see AI really helping introduce a lot more of that, um, cap- more of those capabilities.

**[12:52](https://www.youtube.com/watch?v=utTqdQpe39A&t=772s)** So first but not... The most important, but it is probably the biggest one that we are very excited for, is code scanning autofix. With code scanning autofix, not only are we helping detect vulnerabilities with code scanning, but now we're providing a way to autofix those with AI.

**[13:11](https://www.youtube.com/watch?v=utTqdQpe39A&t=791s)** So in the pull request, as you're working actively, it will actually provide a response back to say, "Hey, maybe you should be fixing this vulnerability this specific way." And it'll give you a suggestion.

**[13:22](https://www.youtube.com/watch?v=utTqdQpe39A&t=802s)** Obviously, it's AI, so it's gonna give you a suggestion of what it thinks based on the context it has. You can always edit it, you can always fix it, or you can commit it and rerun your test and see if it actually fix that-- fixes that vulnerability.

**[13:33](https://www.youtube.com/watch?v=utTqdQpe39A&t=813s)** With code scanning autofix, CodeQL is what's providing a lot of that context. So CodeQL is finding the data flow, uh, of that vulnerability. You're getting information of what that vulnerability common fixes are when you're doing code scanning.

**[13:46](https://www.youtube.com/watch?v=utTqdQpe39A&t=826s)** So providing that context in the way that we are doing our backend system to prompt that request, it's actually providing really, really good autofix result. From our customers and from all of my customers that have tested this today, they found that autofix has been pretty successful for, for, I don't know, maybe seventy percent of their use cases.

**[14:05](https://www.youtube.com/watch?v=utTqdQpe39A&t=845s)** But again, this is gonna only get better as we're working with more customers, as more people are starting to test this out, and it's in public beta today, so you can actually test this out yourself if you're interested.

**[14:18](https://www.youtube.com/watch?v=utTqdQpe39A&t=858s)** Second, uh, to this is the secret scanning improvements. Some of the aspects of creating a custom pattern requires a lot of work. I mean, I don't know, who knows regex to the point where they, they can-- they feel comfort- confident rolling out a regex, uh, scan across all your repositories, right? [laughs]

**[14:38](https://www.youtube.com/watch?v=utTqdQpe39A&t=878s)** I personally cannot claim that I do. Uh, my regex, I mean, it's not bad, but it's not the best that it can be. So why not help AI-- uh, have AI help us custom generate those regexes?

**[14:49](https://www.youtube.com/watch?v=utTqdQpe39A&t=889s)** So with custom pattern generation, you can provide AI, um, capabilities to, uh, maybe suggest a different way to write some of your regexes. So you can provide samples and examples of what you're looking for, and then AI or secret sca- or secret scanning custom pattern generation will generate a custom pattern for you to at least have a

**[15:07](https://www.youtube.com/watch?v=utTqdQpe39A&t=907s)** starting point if you don't think that's the full answer just yet. But it generates that custom pattern, and it makes it so much easier to give more and more examples because the more context it has, the better answer it will provide.

**[15:18](https://www.youtube.com/watch?v=utTqdQpe39A&t=918s)** And it will generate a response back, so you don't have to figure out how to write this nuanced search for this type of regex to find a custom pattern.

**[15:26](https://www.youtube.com/watch?v=utTqdQpe39A&t=926s)** This has simplified the process so much, and a lot of our customers have loved, loved, loved having this capability because they were doing that anyway, probably on ChatGPT or maybe going to Copilot in their IDE, or maybe they were doing this on Google and trying to figure out a cheat sheet with regexes.

**[15:42](https://www.youtube.com/watch?v=utTqdQpe39A&t=942s)** Like, there was so much work that was being done just to generate that. Now you can just have somebody alongside with you, like a copilot, to help you generate that custom secret.

**[15:52](https://www.youtube.com/watch?v=utTqdQpe39A&t=952s)** And last but not least, actually, I think this is one of the most important ones from a secret scanning perspective, is to detect unstructured passwords. How often do you have password equals?

**[16:03](https://www.youtube.com/watch?v=utTqdQpe39A&t=963s)** I mean, very, uh, very often, let me tell you. Let me give you that answer. Very often. How often is that actually vulnerable? Is that a real password? Is that actually being exploited?

**[16:14](https://www.youtube.com/watch?v=utTqdQpe39A&t=974s)** Uh, probably not very often. Uh, [laughs] probably way less often than how often you have password equals somewhere. But there's so many types of unstructured passwords like that where you can define a password of sorts, but never know if it's actually being exploited.

**[16:28](https://www.youtube.com/watch?v=utTqdQpe39A&t=988s)** So what we're doing, we're doing an-- think of it as an AI analysis of the repository to understand if that password is a true positive. So what we're doing is finding passwords, and we label them today as other because they are definitely going to have some false positive in them in the first iteration of this.

**[16:45](https://www.youtube.com/watch?v=utTqdQpe39A&t=1005s)** But it's gonna identify those passwords and make it easier for you to say, "Hey, these are actually vulnerable passwords that we have exposed in our Git history, so we need to revoke them, rotate them, and start storing them in our HashiCorp Vault or Azure Key Vault or wherever we want to."

**[17:00](https://www.youtube.com/watch?v=utTqdQpe39A&t=1020s)** This is going to be such a game changer in terms of, like, passwords that are internal to your company. This is gonna be a game changer for passwords that aren't really very structured in general that allow you to, um, do things that you shouldn't be, [laughs] you shouldn't be storing in a, in a GitHub-- a Git repository.

**[17:17](https://www.youtube.com/watch?v=utTqdQpe39A&t=1037s)** Um, but this is again, where it's a way of AI helping finding and discovering easier, much more easily than you could have before. So the easier re-- uh, easier identification, faster remediation.

**[17:31](https://www.youtube.com/watch?v=utTqdQpe39A&t=1051s)** So the easier you can identify, the faster you can remediate it. But let's go into a demo.

**[17:39](https://www.youtube.com/watch?v=utTqdQpe39A&t=1059s)** So I have about maybe, like, ten minutes left here. So really quickly, I kinda wanna just start off with a GitHub repository here or a GitHub organization here. You can see there's a security tab at the top of your GitHub organization.

**[17:52](https://www.youtube.com/watch?v=utTqdQpe39A&t=1072s)** If you have admin access or if you're a se-- there's a security manager role as well, you'll be able to see the Security tab. If you have GitHub Advanced Security on, it will actually give you a lot more information.

**[18:01](https://www.youtube.com/watch?v=utTqdQpe39A&t=1081s)** If you don't, you'll have some Dependabot information going on here. But this Security tab gives you an overview of all the information that you have across this organization. So in this example here, what you're seeing is that there's so many open alerts.

**[18:14](https://www.youtube.com/watch?v=utTqdQpe39A&t=1094s)** This is our demo repository. This isn't production code. So do not worry, this is not gonna be deployed anywhere in Azure, but, uh, we are, we are safe for today.

**[18:23](https://www.youtube.com/watch?v=utTqdQpe39A&t=1103s)** But nonetheless, seventy-three thousand alerts [laughs] it's, uh, is a lot. But you can identify these alerts and find more patterns of what's going on, um, based on the secrets, if it's, if it's secrets being identified or if it's, uh, vulnerabilities from your SAST scanning, or if it's vulnerabilities from your third-party integrations, or if it's dependency vulnerabilities from Dependabot.

**[18:45](https://www.youtube.com/watch?v=utTqdQpe39A&t=1125s)** So you can see a lot more information and statistics on, hey, what's the age of some of the alerts? These alerts have been living for a long time. What's the remediation timefri- timeline?

**[18:54](https://www.youtube.com/watch?v=utTqdQpe39A&t=1134s)** How often are you remediating these? How often are you actually resolving these? And then you can s- understand the impact analysis of all the different repositories. This is one of the views.

**[19:05](https://www.youtube.com/watch?v=utTqdQpe39A&t=1145s)** So my actual favorite view is the coverage view because- The concern for a lot of customers is like, how do we know what we don't know? So [laughs] in many cases, people believe that they have full coverage of everything, but it's usually done in CI, in, in the CI pipeline.

**[19:22](https://www.youtube.com/watch?v=utTqdQpe39A&t=1162s)** So you're not actually getting coverage unless you're going through a CI pipeline. But there's so many more repositories that probably are just sitting there for just basic automation, something else that you're just running, that it's not going through your CI pipeline, so you're never actually running security scanning across all of those.

**[19:36](https://www.youtube.com/watch?v=utTqdQpe39A&t=1176s)** So in this view here, you can get a true identification of how many of your repositories are actually covered. So you can see secret scanning, code scanning, and Dependabot.

**[19:46](https://www.youtube.com/watch?v=utTqdQpe39A&t=1186s)** In many cases, secret scanning is an easy one-click button on, so obviously there's just a lot more coverage across secret scanning. 99% here. We're hopefully gonna get 100 at one point in time.

**[19:56](https://www.youtube.com/watch?v=utTqdQpe39A&t=1196s)** But for code scanning, it's 57. What do we need to do? Why sh- why is it 57? Does it make sense that should we not be scanning more things with code scanning?

**[20:04](https://www.youtube.com/watch?v=utTqdQpe39A&t=1204s)** And that's where I think this provides really the best value. That's from an organization perspective or an admin or if you're a security manager. As a developer, I want to go into my repository.

**[20:16](https://www.youtube.com/watch?v=utTqdQpe39A&t=1216s)** Similar to your repository, you can see a Security tab here. This Security tab really allows you to understand what's going on across that specific repository. So let's go into one of these here.

**[20:26](https://www.youtube.com/watch?v=utTqdQpe39A&t=1226s)** So I'm in my code scanning repository here. Or sorry, in my repository in the Code Scanning alerts here. I can see all of the alerts listed out where I need to start fixing.

**[20:36](https://www.youtube.com/watch?v=utTqdQpe39A&t=1236s)** So this is a lot more reactive work. We found these vulnerabilities. How can we start fixing them? We have a big backlog. We have some tech debt. This is a place where I am going to go and understand what's going on, so then I can go fix those.

**[20:47](https://www.youtube.com/watch?v=utTqdQpe39A&t=1247s)** So when I go into one of them, for instance... Actually, let's go into this one here. When we go into one of them, for instance, we can see specifically what that vulnerability is.

**[20:56](https://www.youtube.com/watch?v=utTqdQpe39A&t=1256s)** So if we click on Show Paths, you can see from source all the way down to the sink of what that vulnerability is. So as a developer, I can understand that where I need to start fixing these vulnerabilities.

**[21:08](https://www.youtube.com/watch?v=utTqdQpe39A&t=1268s)** But in many cases, there's more than one way to an exploit. There's more than one way to get to that exposure point. So how do we under- identify that and understand that?

**[21:18](https://www.youtube.com/watch?v=utTqdQpe39A&t=1278s)** That's where CodeQL does really well. It identifies all the different paths. So if I go into maybe step eight, it looks like there's a different source, but it's the same sink in this example.

**[21:27](https://www.youtube.com/watch?v=utTqdQpe39A&t=1287s)** So why not actually fix a vulnerability in step seven so then I can find the common denominator across all of those? So that is the more reactive work. What we really want to do with AI is to be more proactive.

**[21:40](https://www.youtube.com/watch?v=utTqdQpe39A&t=1300s)** So now I am in a pull request. I... Not me, but Mr. Left Rife left here actually introduced a vulnerability. In this vulnerability, he-- Let's see what the vulnerability is.

**[21:52](https://www.youtube.com/watch?v=utTqdQpe39A&t=1312s)** Cross-site scripting. So he introduced some cross-site scripting. Easy mistake to make. Very common vulnerability. Usually an easy fix, but as a developer, I never really knew what it was.

**[22:01](https://www.youtube.com/watch?v=utTqdQpe39A&t=1321s)** So I can get a better understanding of what that is. So Dependa-- uh, uh, Advanced Security will actually tell you, "Hey, this is a vulnerability. This is the information around that vulnerability."

**[22:10](https://www.youtube.com/watch?v=utTqdQpe39A&t=1330s)** But the autofix aspect will actually be very specific. So this specific solution is to this vulnerability. So now before you even merge your code into your production main branches, developer branches, you can get results and an answer back on how to resolve that vulnerability.

**[22:27](https://www.youtube.com/watch?v=utTqdQpe39A&t=1347s)** So finding that vulnerability and remediating it all within the pull request, and that's the power of AI in this case. So in this example here, it's a- asking to install the, um, escape-html library and import that in, and actually that resolves your vulnerability fairly easily.

**[22:41](https://www.youtube.com/watch?v=utTqdQpe39A&t=1361s)** But it could have saved me, like, a couple minutes, a couple hours, a couple days, depending on how much I knew about this pull request or how much I knew about the code or how much I understood from this vulnerability to actually make that fix.

**[22:52](https://www.youtube.com/watch?v=utTqdQpe39A&t=1372s)** In this case, it took me just reading through this, and I want to make sure I-- Obviously, I'm still the developer. I still want to do my analysis, understand if I-- if it's the right answer.

**[23:02](https://www.youtube.com/watch?v=utTqdQpe39A&t=1382s)** But I can then decide to commit that fix, and as soon as I commit that fix, it will rerun all the scans so we can see if that vulnerability's actually remediated right off the bat.

**[23:11](https://www.youtube.com/watch?v=utTqdQpe39A&t=1391s)** So that's our AI autofix. And I know we have a f- only, like, one more minute left, but at the end of the day, what we really want to show is how AI can really improve that experience, and this is just one example.

**[23:23](https://www.youtube.com/watch?v=utTqdQpe39A&t=1403s)** And the more examples are if we're d- generating some secrets, I can show that at the Microsoft booth if you wanna stop by later on. Um, generating the secrets with AI, detecting other types of secrets with AI.

**[23:33](https://www.youtube.com/watch?v=utTqdQpe39A&t=1413s)** I can show all of that at the Microsoft booth later on. Awesome. Thank you. [upbeat music]
