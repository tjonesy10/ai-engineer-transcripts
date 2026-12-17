---
title: "How to defend your sites from AI bots — David Mytton, Arcjet"
video_id: "Gi4V8viBGYQ"
url: "https://www.youtube.com/watch?v=Gi4V8viBGYQ"
upload_date: "2025-07-30"
date_precision: "exact"
duration: "20:12"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3548
---

# How to defend your sites from AI bots — David Mytton, Arcjet

[Watch on YouTube](https://www.youtube.com/watch?v=Gi4V8viBGYQ) · uploaded 2025-07-30 · 20:12 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/Gi4V8viBGYQ-defend-your-sites-from-ai-bots))

## Transcript

**[00:00](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=0s)** [upbeat music] Hi, everyone.

**[00:16](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=16s)** So my name is David. I'm the founder of Arcjet. We provide a security SDK for developers. So everything I'm gonna be talking to you about today is what we've been building for the last few years, but how you can do it yourself.

**[00:29](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=29s)** So if you haven't had bots visiting your website and felt the pain, then you might be thinking, "Well, is this really a problem?" Well, as, as you just heard in the introduction, almost fifty percent of web traffic today is automated clients, and that varies depending on the industry.

**[00:47](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=47s)** In gaming, that's almost sixty percent of all traffic is automated, and that's before the agent revolution has really kicked off. This isn't a new problem. It's been going on since the invention of the internet, and there are bots that you want to visit your website, like Googlebot, but there are also a lot of malicious crawlers, and this

**[01:08](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=68s)** causes a problem. The first incident you might experience is around expensive requests. And think through what happens on your website. If it's a static site, then maybe it's not doing much, um, on your infrastructure.

**[01:22](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=82s)** But if you're generating any content from a database or you're reading some dynamic content in some way, um, then each request is gonna cost something. Particularly if you're using a serverless platform, paying per request.

**[01:35](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=95s)** If you have huge numbers of automated clients coming in, making requests, making hundreds of thousands of requests, um, then this starts to build up as a problem, as a cost problem, um, and also, uh, being able to deal with that on your infrastructure.

**[01:48](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=108s)** These clients can also be requesting all the assets, so downloading large files. That's gonna start eating into your bandwidth costs and eating into the available resources you have to serve legitimate users on your site.

**[02:02](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=122s)** This can show up as a denial of service attack, so your service just might not be available to others. And even the largest website doesn't have infinite resources. Serverless means that you don't have to think about that for the most part, but what-- the way you're actually handling it is part of the billing.

**[02:23](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=143s)** This has been a problem for, for decades. And so the real question is: well, is AI making this worse? We see complaints in the media, um, websites talking about the traffic that they're getting, and there's just an automatic assumption this is AI.

**[02:38](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=158s)** And on the face of it, there's no real evidence that that is the case. But when you start looking into the details about the kind of requests that these sites are, are seeing, then AI is making it worse.

**[02:49](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=169s)** So for instance, Diaspora, which is an online, um, online open source community, they saw that twenty-four percent of their traffic was from GPTBot, which is OpenAI's crawler.

**[03:01](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=181s)** And then Read the Docs, which is, uh, an online documentation platform, um, for code, code projects. They found that by blocking all AI crawlers, they reduced their bandwidth from eight hundred gigabytes a day to two hundred gigabytes a day.

**[03:16](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=196s)** And even Wikipedia is having this problem. They're spending up to thirty-five percent of their traffic just serving automated clients, and they're seeing this increasing significantly, um, and attributing that to AI crawlers.

**[03:30](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=210s)** So AI is making this worse. Scrapers are coming onto sites and pulling down the content, and they're not behaving nicely. They're not doing it in a gradual way. Um, they're making hundreds of thousands of requests and just pulling down content without following the rules.

**[03:49](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=229s)** In the old days, we had this idea of good bots and bad bots, and the challenge was always distinguishing between them.

**[03:56](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=236s)** If you want your website to show up in a search index like Google, then Google has to know about your site. It has to visit and understand your site.

**[04:03](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=243s)** But you get a benefit from that because you're gonna appear in the search index and you're gonna get traffic as a result. And so most people consider Google to be a good bot.

**[04:12](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=252s)** And then there's the bad bots, which are obviously bad. Scrapers coming to your site, downloading all the images, downloading all the content, um, downloading files. It's very easy to understand that those are the bad bots.

**[04:24](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=264s)** But in the middle we've got these AI crawlers, and sometimes they're good, sometimes they're bad. It depends on sometimes your philosophical approach to AI, but also what you want from your website.

**[04:36](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=276s)** Because the first kinds of AI bots we were seeing were for training, just to build up the models, and in theory, there's no benefit to the site owner for that because it's just being built into the model.

**[04:46](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=286s)** You're not necessarily getting any traffic. But things have started to change with multiple bots coming from the different AI providers. So for instance, with OpenAI, they have at least four different types of bots.

**[05:01](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=301s)** So the first one is the OAI-SearchBot. This is kind of classic Googlebot-type, um, crawler, which will come to your site. It will understand what's going on, and it will index it so that when someone makes a query into ChatGPT using the search functionality, you show up in OpenAI's index.

**[05:18](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=318s)** Now, in most cases, you're gonna want that. It's going to do the same thing as Google. You're gonna appear in a search index. You're probably gonna get citations. Um, that wasn't the case at the very beginning, but now you're getting citations, and this is becoming a real source of traffic for sites and for services.

**[05:34](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=334s)** People are getting sign-ups as a result. And so there's a win-win. It's, it's the same as, as the old Google crawlers.

**[05:41](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=341s)** Then there's ChatGPT-User, and this is a little more nuanced. It's where ChatGPT may show up to your website as a result of a real-time query that a user is making.

**[05:51](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=351s)** Maybe you drop the actual URL into the chat and ask it to summarize the content. Um, or it's a documentation link and you want to understand how to implement something and it's going out and getting that content.

**[06:02](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=362s)** It's not used for training.

**[06:04](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=364s)** But it may not cite the response. But if you've given it the URL, then perhaps you're a, you're a legitimate user. And so maybe you do want that because it's actually your users making use of, of LLMs.

**[06:17](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=377s)** And then there's GPTBot, which is the one that we saw was taking up a huge amount of, um, of traffic on Wikipedia and Diaspora, and this is the original one that is part of the training.

**[06:27](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=387s)** It doesn't benefit you directly. You're being pou- brought into the model, um, and there's often no citation as a result. These are kind of the three crawler bots that you might see on your site.

**[06:38](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=398s)** And then what we're seeing more of now is the computer use operator-type bots, which are acting on behalf of a real person, possibly with a web browser that's running in a VM, that is taking an action as an agent, an autonomous agent.

**[06:53](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=413s)** And this becomes challenging to understand. Well, do you want that or not? Maybe it's a legitimate use case. Maybe the agent is doing triage of your inbox. Maybe Google would want that if it's Gmail.

**[07:04](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=424s)** But if you've asked an agent to go out and buy 500 concert tickets so you can then go and sell them for a profit, that's probably something you don't want to allow.

**[07:13](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=433s)** And so understanding, being able to detect these is really challenging. The OpenAI crawlers identify themselves as such. You can verify that, and so you can allow or block them.

**[07:24](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=444s)** But something like Operator just shows up as a Chrome browser, and it's much more challenging to understand and detect that.

**[07:33](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=453s)** So let's walk through some of the defenses that you can implement, and to decide as a site owner how you can control which kind of traffic that's coming to your site.

**[07:42](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=462s)** So the first one of these is... It's not really a defense because it's entirely voluntary. Everyone's probably heard of robots.txt. It's how you can describe the structure of your website and tell different crawlers what you want them to do.

**[07:54](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=474s)** You can allow or disallow. You can, um, control particular crawlers, and this gives you a good understanding of your own site to think through the steps that you want to take to allow or disallow, but it's entirely voluntary.

**[08:08](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=488s)** Crawlers don't have to follow it, but the good ones will. Googlebot will follow this, as will all of the search crawlers. OpenAI claims to follow it and does for the most part as well.

**[08:17](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=497s)** But for the types of bots that are causing these problems, they're not following this, and in some cases, they're actually using this to find pages on your site that you've disallowed other bots to go to and deliberately going out and getting that content.

**[08:31](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=511s)** Even so, this is a good place to start because it helps you start to think through what you want different bots to be doing on your site.

**[08:40](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=520s)** Every request that comes into your site is gonna identify itself. This is a required HTTP header, um, and it's just a string. It is a name that the crawler's gonna give itself, and you'll see that in your request logs.

**[08:55](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=535s)** It's just a string because any, uh, any re-- a client can set whatever they like for this. But it's surprising how many will actually just tell you who they are, and you can, uh, you can use open source libraries, um, to detect this and create rules around it.

**[09:10](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=550s)** At Arcjet, we've got a open source project with, um, several thousand different user agents, um, that you can download and use to build your own rules to identify who you want to access your site.

**[09:21](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=561s)** But it's just a string in a HTTP header, and you can set it to whatever you want. And so the bad bots will just change this. They'll pretend to be Google, or they'll pretend to be Chrome.

**[09:30](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=570s)** And so it's not always a good signal about who's actually visiting your site.

**[09:36](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=576s)** So the next thing you can do is to verify that. If a request is made to your site and it claims to be Apple's crawler, Bing, Google, OpenAI, all of these services support verification.

**[09:51](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=591s)** So you can look at the source IP address, and you can query those services using a reverse DNS lookup to check whether it is actually who it claims to be.

**[10:01](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=601s)** So if you see a request coming from Google, you can ask Google, "Is this actually Google?" And they'll give you a response back saying whether it is or not.

**[10:09](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=609s)** And this makes it quite straightforward to use the combination of the user agent string plus IP verification to check whether it is the good bots that are visiting your site and to set up some simple rules to allow those crawlers that you actually want to be on the site.

**[10:27](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=627s)** Things start to get a bit more complicated if those signals don't provide you with sufficient information. Bot detection is not 100% accurate, and so you have to build up these layers.

**[10:39](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=639s)** And so the next thing you can do is looking at IP addresses. The idea is to build up a pattern to understand what is normal from each IP address.

**[10:50](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=650s)** And not just a single IP address, but the, uh, different IP address ranges, how they associate with different networks and different network operators, whether the request is coming from a data center or not, and the country-level information.

**[11:04](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=664s)** And you can get this from various databases. Um, you have to pay for access to most of them, but there are also some free APIs you can use to query the metadata associated with a particular IP address.

**[11:16](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=676s)** MaxMind and IPinfo are two more popular ones. And you want to be looking at things like, well, where's the traffic coming from and what's the association with the network?

**[11:25](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=685s)** Is this coming from a VPN or a proxy? Is it a residential or a mobile IP address? And last year, 12% of all bot traffic that hit the Cloudflare network was from the AWS network.

**[11:40](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=700s)** And so you can start to ask yourself, well, are the normal users of our site and application going to come from a data center? Maybe if you're allowing crawlers on your site, then that's ex- uh, that's expected.

**[11:54](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=714s)** But if you have a sign-up form that you're expecting only humans to submit, then it's unlikely that a request that's coming from a data center IP address is gonna be traffic that you want to accept.

**[12:07](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=727s)** The challenge with looking at geodata, like blocking a single country, for instance, um, is that the geodata's notoriously inaccurate and has become more inaccurate over time as people are using satellite and cellphone connectivity, 5G, because the IP address will be geolocated to the owner of the IP rather than necessarily the u- the user of it.

**[12:29](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=749s)** And also, even when the database is saying that the IP address is coming from a residential network, there are proxy services that you can just buy access to which will route your traffic through those residential, um, networks to appear like it's coming from a home ISP or a mobile device.

**[12:48](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=768s)** So you can't always trust these, and you have to build up signals and build your own database to understand where this traffic is coming from and what the likelihood is that it's an automated client.

**[13:01](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=781s)** CAPTCHAs are the standard thing that we've been using, um, now for, uh, decades to try and distinguish between humans and automated clients, solving puzzles, um, moving things around on the screen.

**[13:13](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=793s)** But it's becoming increasingly easy for AI to solve those. Putting them into an LM or downloading the audio version and transcribing it can be done in just a couple of seconds, and it's trivial and cheap to breach these kinds of defenses.

**[13:32](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=812s)** There are newer approaches to this. Proof of work, which has come from the crypto, um, side of things, means that you require a computer to do certain number of calculations, uh, and provide the answer to a, to a puzzle before they can access the resource.

**[13:49](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=829s)** And this usually takes a certain amount of time. It costs CPU time. And on an individual basis on your laptop or on your phone, it might take a second or two to calculate it, and it makes no real difference to an individual.

**[14:02](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=842s)** But if you have a crawler that's going to tens of thousands or millions of websites and is having to solve this puzzle every single time, it becomes very expensive to do that.

**[14:12](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=852s)** And so deploying these proof of work options on your website can be a way to, um, to prevent those crawlers.

**[14:19](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=859s)** But then it becomes a question of incentives. So if you're crawling millions of websites, then maybe that is a, a good defense. But if we go back to that ticket example, if it costs someone a couple of dollars to solve a CAPTCHA or to solve a proof of work, but they're then going to sell a ticket for

**[14:36](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=876s)** $200 or $300, uh, the profit is still there. And so these may not even be a defense against certain types of, um, of attacks.

**[14:46](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=886s)** You can scale the difficulty, so if you bring in all these different signals and see that something is coming from an unverified IP address and, um, has suspicious, um, suspicious, uh, characteristics, then maybe you could give them a harder puzzle.

**[14:59](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=899s)** But then you start to have accessibility problems, and I'm sure we've all seen those really annoying CAPTCHAs that you can't solve, and you have to keep refreshing. Um, that becomes a problem as well.

**[15:12](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=912s)** There are a couple of interesting open source projects that implement these. Anubis is a good one, uh, Go Away, and Nepenthes. These are all proxies that you can install on the Kubernetes cluster, um, or put them in front of your, your application.

**[15:24](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=924s)** You can run it yourself, and it will implement these proof of work problems and put it in front of the users that it thinks are suspicious.

**[15:34](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=934s)** And there are also some emerging standards around introducing signatures into requests because what we're trying to do is to prove that a particular client is who they say it is and is who you want to be on the website.

**[15:48](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=948s)** Now, Cloudflare has suggested this idea of HTTP message signatures for automated clients, where every request will include a cryptographic signature which you can then verify very quickly, and then you can understand which, um, which client is coming to your site.

**[16:03](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=963s)** This has only just been announced a couple of weeks ago, so it's still being developed. There's some questions around whether it's any better than just verifying the IP address, but it's a way of verifying automated clients.

**[16:15](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=975s)** And then a couple years ago, Apple announced Private Access Tokens, um, and what they called a Privacy Pass, which allowed website owners to verify that a request was coming from a browser that was owned by an iCloud subscriber.

**[16:31](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=991s)** This has been implemented across all Apple devices. Um, if you're using Safari, this is on, um, and it will reduce the number of CAPTCHAs that you might see because you can verify that someone's actually a paying subscriber to iCloud.

**[16:43](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=1003s)** But it's had limited adoption elsewhere. Not many sites are using it, um, and it's only on the Apple ecosystem, even though it's a, a, it's almost an approved standard.

**[16:56](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=1016s)** And then we have to implement fingerprints as well. So fingerprinting is looking at the network requests to generate a hash to be able to identify that client because it's quite trivial to change the IP address that your requests are coming from, and you'll often see crawlers using banks of tens or hundreds of thousands of different IP addresses,

**[17:17](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=1037s)** particularly with IPv6, which means implementing, um, signatures based just on an IP address isn't sufficient. But the client stays the same. The client characteristics stay the same across multiple requests, and you can build up a fingerprint of that.

**[17:33](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=1053s)** This is the open source JA4 hash, which is based on the TLS fingerprint, looking at the network level, um, and looking at the configuration of SSL.

**[17:43](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=1063s)** And then there's a proprietary version on HTTP, which is looking at headers, um, and the different headers that are sent with a client and the characteristics of an HTTP request to build up a fingerprint.

**[17:54](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=1074s)** And then you can use those fingerprints as part of your block rules. So you could look at all the hundreds of thousands of requests coming from a single fingerprint.

**[18:01](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=1081s)** You could just block that fingerprint regardless of how many IP addresses it's coming across.

**[18:10](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=1090s)** And then rate limiting is used in conjunction with a fingerprint. 'Cause once you can fingerprint the client, you can apply quotas or a limit to it. And the key is really important there.

**[18:19](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=1099s)** You can't just rate limit on an IP address, um, because people have different IPs. It changes all the time, and then for malicious crawlers, they can just change them themselves.

**[18:28](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=1108s)** And so keying off user session ID is a good way to do it if the user's logged in and you want to apply your rate limits, or if you've got the, um, the fingerprint, the JA4, um, hash, you can implement rate limits on that.

**[18:45](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=1125s)** So these are the eight defenses. robots.txt is where you start. It's not where you finish though, because it's not going to prevent all the bots. It's a voluntary standard.

**[18:56](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=1136s)** It's where you start because it helps with the, the good bots. At the very least, you need to be looking at user agents. There are various open source options for looking at that and setting up rules, and then verifying that the user agent for clients that you actually want on your site are the ones that are actually

**[19:12](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=1152s)** making the requests. That gets you most of the way. For most sites, that will deal with everything you need. But for the more popular ones or sites with particularly, um, interesting resources or things that m- that people might want to buy lots, lots of numbers of or that are in restricted quantities, you need to go further looking

**[19:31](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=1171s)** at IP reputation, setting up proof of work, considering these experimental HTTP signatures, and certainly the fingerprint side of things is where most people land in combination with the rate limits.

**[19:45](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=1185s)** You can implement all these yourselves in code.

**[19:48](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=1188s)** That's what we do at Arcjet. There's a much more detailed writeup of this talk on, uh, the blog that I just published earlier today. So if you have a look at blog.arcjet.com, there's a full writeup of this talk with much more detailed examples.

**[20:01](https://www.youtube.com/watch?v=Gi4V8viBGYQ&t=1201s)** I'm happy to answer any questions via email, and we also have a booth down in the expo. But thank you very much. [outro music]
