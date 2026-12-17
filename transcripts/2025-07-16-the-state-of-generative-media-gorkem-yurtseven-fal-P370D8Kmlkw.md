---
title: "The State of Generative Media - Gorkem Yurtseven, FAL"
video_id: "P370D8Kmlkw"
url: "https://www.youtube.com/watch?v=P370D8Kmlkw"
upload_date: "2025-07-16"
date_precision: "exact"
duration: "17:14"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2492
---

# The State of Generative Media - Gorkem Yurtseven, FAL

[Watch on YouTube](https://www.youtube.com/watch?v=P370D8Kmlkw) · uploaded 2025-07-16 · 17:14 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/P370D8Kmlkw-state-generative-media-today))

## Transcript

**[00:00](https://www.youtube.com/watch?v=P370D8Kmlkw&t=0s)** [on hold music] It's so [chuckles] nice to see a generative media track in the AI conference, AI engineer conference this year.

**[00:22](https://www.youtube.com/watch?v=P370D8Kmlkw&t=22s)** Um, we... My company, I work at this company called fal.ai. Uh, we call ourselves a generative media platform. Uh, and this is a term that's been around for a while, uh, but we kind of owned it, and we called it, uh, the name, name of our, of our company, Generative Media Platform.

**[00:42](https://www.youtube.com/watch?v=P370D8Kmlkw&t=42s)** Uh, and the way we define it at least is it, it's a generative video, audio, or image and, uh, our company is serving all these kinds of models u-using our inference engine, and we are partnering up with some closed source model providers as well.

**[01:01](https://www.youtube.com/watch?v=P370D8Kmlkw&t=61s)** So I've been doing this for a couple of years, but it is a really, really new market and, uh, throughout the talk, I'm gonna walk you through how we got here and a little bit of the history and what's next.

**[01:18](https://www.youtube.com/watch?v=P370D8Kmlkw&t=78s)** I remember in 2022 when Sam Altman started tweeting, uh, about DALL·E 2, um, I was working at home. It was end of COVID. I know COVID took a little longer in San Francisco, but I, I remember sitting on the floor, could not believe my eyes.

**[01:38](https://www.youtube.com/watch?v=P370D8Kmlkw&t=98s)** People were tweeting at him, and he was tweeting back pretty high definition images of incredible things that people, people were tweeting. Like, looking back to it, obviously it all looks kind of bad quality, but I remember at the time I was ...

**[01:59](https://www.youtube.com/watch?v=P370D8Kmlkw&t=119s)** I thought this was the most incredible technology ever. And I was, I was in the industry. I, I knew what was going on, not as much as today, but I, I thought at that time, OpenAI was so far ahead of anything else, and it's gonna be so, so hard for, uh, normal people to catch up to this

**[02:17](https://www.youtube.com/watch?v=P370D8Kmlkw&t=137s)** technology. Uh, I was, I was... I remember this was one of the biggest WTF moments of my life.

**[02:26](https://www.youtube.com/watch?v=P370D8Kmlkw&t=146s)** But then you can tell me, "Hey, Gorkem, this was, this was all gonna happen." Uh, there was other AI waves before, [chuckles] before th-th-this last big wave. Uh, there was a GAN breakthrough that people did similar things using GANs.

**[02:43](https://www.youtube.com/watch?v=P370D8Kmlkw&t=163s)** Uh, Deep, DeepDream from Google, uh, went through a phase, and then there was even a viral, uh, consumer AI application of it called Prisma. People uploaded their selfies, and they were able to change their avatars.

**[02:57](https://www.youtube.com/watch?v=P370D8Kmlkw&t=177s)** But, uh, the capabilities and the applications of the technology was not nearly as much as what generative media can be used today.

**[03:08](https://www.youtube.com/watch?v=P370D8Kmlkw&t=188s)** Not only the previous AI wave, generative media or being able to create art with computers has been around kind of since the computers has been around. Um, this guy, Harold Cohen, this is a recreation of his project, but basically, he created these massive computers to dr-draw on these huge canvas, uh, to, to

**[03:33](https://www.youtube.com/watch?v=P370D8Kmlkw&t=213s)** create art similar to how a human would draw. And then we have, uh, computer graphics and generative graphics, things like that. Uh, throughout the years, people tried to generate visuals and art using different computing technologies all along.

**[03:52](https://www.youtube.com/watch?v=P370D8Kmlkw&t=232s)** Uh, right after Sam Altman's tweet, uh, playing field evened out really, really quickly. So DALL·E 2 was April 6. Right after that, Midjourney released their f- initial model in beta as, as a Discord bot.

**[04:09](https://www.youtube.com/watch?v=P370D8Kmlkw&t=249s)** And then very quickly after that, uh, Stable Diffusion

**[04:14](https://www.youtube.com/watch?v=P370D8Kmlkw&t=254s)** open sourced their model, which was a huge, huge thing. People now were able to run a technology similar to DALL·E 2 in their homes, in their home GPUs. People started building services around it.

**[04:27](https://www.youtube.com/watch?v=P370D8Kmlkw&t=267s)** And then SDXL came out, and then now there's many different image models, uh, open and closed source, and most recently, FLUX was released, um, early, uh,

**[04:40](https://www.youtube.com/watch?v=P370D8Kmlkw&t=280s)** in, in the, in the, in the summer last year.

**[04:44](https://www.youtube.com/watch?v=P370D8Kmlkw&t=284s)** And with all the, this playing field evening out, the, the marginal cost of creation is approaching zero. And I'm, I'm very careful when I choose my words here. I'm not saying marginal cost of creativity.

**[04:59](https://www.youtube.com/watch?v=P370D8Kmlkw&t=299s)** It's marginal cost of creation. I think the storytelling is still really important. Creativity is still really important. But once, once you have that set up, creating that next new thing is, is approaching zero, and we believe this is gonna have huge impacts on different kinds of industries and, um, markets.

**[05:22](https://www.youtube.com/watch?v=P370D8Kmlkw&t=322s)** So anything from social media, advertising, marketing, fashion, obviously film and movies, gaming, and e-commerce is gonna be transformed by generative media, and this transformation is gonna continue until all content, one way or the other, is, is impacted by AI.

**[05:45](https://www.youtube.com/watch?v=P370D8Kmlkw&t=345s)** Um, so if you've been following, software has been eating media all along. Uh, YouTube, just from Basically ads, uh, is generating more revenue than any other me- media company except Disney.

**[06:00](https://www.youtube.com/watch?v=P370D8Kmlkw&t=360s)** This is, this is pretty remarkable. And with Disney revenue, there is clearly non-media revenue in there. They have parks, they have cruise ships, they have other things. So it's not too hard to say YouTube right now is one of the highest revenue-generating media companies in the world, and it is happening through, through ads.

**[06:18](https://www.youtube.com/watch?v=P370D8Kmlkw&t=378s)** And whenever [chuckles] a ad industry is, is impacted by technology, it usually grows in volume. So we believe the same thing is gonna happen with, with generative media and ads.

**[06:31](https://www.youtube.com/watch?v=P370D8Kmlkw&t=391s)** Uh, we believe ad industry is one of-- is gonna be the first industries to be impacted at a large scale by generative media. We believe the, the size of the industry is gonna increase.

**[06:43](https://www.youtube.com/watch?v=P370D8Kmlkw&t=403s)** So it's really funny. In-- Since 2000, every ad spend has been online. So a- ad industry grew three, three times since 2000, but all that growth happened, happened in software ads.

**[06:58](https://www.youtube.com/watch?v=P370D8Kmlkw&t=418s)** So we believe something similar is gonna happen with AI, uh, driven ads, and ad industry is gonna grow, and most of that growth is gonna come from AI. And there are s- s- several different ways how this can happen.

**[07:14](https://www.youtube.com/watch?v=P370D8Kmlkw&t=434s)** We believe ads themselves are gonna become hyper-personalized, so this might mean, um, you are generating many different versions of the same ad but maybe 10,000 different demographics really quickly, or it can, it can also mean it's targeted towards a certain individual.

**[07:32](https://www.youtube.com/watch?v=P370D8Kmlkw&t=452s)** If you are coming from a certain website, then the ad can be generated on the fly. Uh, and then it could also be, be interactive in, in ways, you know, that, that I just mentioned.

**[07:43](https://www.youtube.com/watch?v=P370D8Kmlkw&t=463s)** Things can be generated on the fly, and that, that might mean many different things, uh, in the, in the industry. One other thing why I think generative media fits the ad industry very well is, uh, the abundance of content.

**[07:56](https://www.youtube.com/watch?v=P370D8Kmlkw&t=476s)** For example, I, I probably won't watch a blockbuster movie every single day. So like even if we have 1,000 more movies this year, I, I probably have to sit down and watch a movie a day to go through all of them, but I probably won't be able to do that.

**[08:13](https://www.youtube.com/watch?v=P370D8Kmlkw&t=493s)** But ads, there can be kind of unlimited content. Every time I'm grabbing my phone, I'm seeing ads. On TV, there are ads all the time. And it doesn't matter if the ad is different.

**[08:25](https://www.youtube.com/watch?v=P370D8Kmlkw&t=505s)** Like maybe there, there needs to be some consistency, but ad industry can, can actually survive with, with a lot more content and things can get a lot creative.

**[08:38](https://www.youtube.com/watch?v=P370D8Kmlkw&t=518s)** So we, we were ahead of the time a little bit. Last year we did a, we did an ad, ad promo with A24 Civil War movie, and it was one of those interactive ideas that I was, I was talking about.

**[08:53](https://www.youtube.com/watch?v=P370D8Kmlkw&t=533s)** So if you've seen the, the, the movie, it's about, uh, a s- imaginary civil war in the US, and they had this campaign of these little green toy soldiers, and they created a live marketing site where you could put a selfie and then, uh, we, we created a little toy soldier o- with your selfie and your description,

**[09:16](https://www.youtube.com/watch?v=P370D8Kmlkw&t=556s)** uh, and they put this on Times Square. People were able to display their own faces on these little, uh, green toy soldiers. So AI is gonna help us create experiences like this that are interactive and personalized.

**[09:32](https://www.youtube.com/watch?v=P370D8Kmlkw&t=572s)** The, the other trend we are watching really closely is e-commerce. Um, if you've been paying attention to it, e-commerce is growing about 1%, uh, every year, getting a percentage of the US retail industry.

**[09:47](https://www.youtube.com/watch?v=P370D8Kmlkw&t=587s)** So this is a trend that's happening with or without AI, and we believe generative media is gonna play a big, big part on e-commerce's growth a- as well. Um, it's, it's already there are many companies trying to redefine how people shop online, and because online shopping is very visual, AI can add a lot of interactivity

**[10:12](https://www.youtube.com/watch?v=P370D8Kmlkw&t=612s)** to the experience. In fact, it's one of the earliest product market fits I've seen in generative media. This has been happening for a couple months, maybe a year, that virtual try-on is, is one of the clearest product market fits that I see in the, in the AI industry.

**[10:31](https://www.youtube.com/watch?v=P370D8Kmlkw&t=631s)** Many different retailers, e-commerce websites are adapting, adapting this technology. Many different startups are being built, uh, on it. So I believe this is gonna be everywhere. Every retailer, every e-commerce website is a potential, uh, generative media user.

**[10:49](https://www.youtube.com/watch?v=P370D8Kmlkw&t=649s)** And then there is video. Um, so when, when Sam Altman tweeted DALL·E 2, I thought OpenAI was so far ahead and no one was able to catch up. People caught up incredibly fast.

**[11:02](https://www.youtube.com/watch?v=P370D8Kmlkw&t=662s)** So this time he did the same trick with Sora when Sora was released a year and a half ago, basically. And this time around, maybe Sora was even more impressive than DALL·E 2 in terms of, uh, how far ahead things look like.

**[11:18](https://www.youtube.com/watch?v=P370D8Kmlkw&t=678s)** But, uh, this time around, I was incredibly excited that researchers at, at OpenAI was able to actually do things like this. And, uh, from, from the past experience and I know that if this is possible in, in one place, uh, eh, people are gonna go be able to do similar things in others.

**[11:37](https://www.youtube.com/watch?v=P370D8Kmlkw&t=697s)** So I was incredibly excited when Sam Altman started tweeting about Sora because I knew very soon, uh, a technology like this was gonna be everywhere. I- in fact, it started happening.

**[11:50](https://www.youtube.com/watch?v=P370D8Kmlkw&t=710s)** So this is a little snapshot of Our company's revenue, which I think is a good proxy of, of the entire market, uh, early this year in October, we barely had any video model, uh, usage in the platform.

**[12:06](https://www.youtube.com/watch?v=P370D8Kmlkw&t=726s)** And in February, this, this went all the way up to eighteen percent. Um, I didn't get time to update it, but I looked yesterday. It's around thirty percent today.

**[12:18](https://www.youtube.com/watch?v=P370D8Kmlkw&t=738s)** So it is growing really fast, even though it's expensive, even though it still doesn't work as well. Uh, video models are gonna completely take over the generative media market.

**[12:30](https://www.youtube.com/watch?v=P370D8Kmlkw&t=750s)** And I have some predictions about how much bigger the video market is gonna be compared to the image market. So rough math, but we believe video models are twenty x more compute intensive.

**[12:45](https://www.youtube.com/watch?v=P370D8Kmlkw&t=765s)** And let's say if it's five x more engaging and it's gonna impact more industries because it's gonna be more useful to the industry, we believe all said and done, the video market is gonna be gen- generative video market is gonna be one hundred x to two hundred fifty x, uh, bigger than the image generation market.

**[13:06](https://www.youtube.com/watch?v=P370D8Kmlkw&t=786s)** Uh, and we are just, just scratching the surface here. I believe the image generation market has a ton of growth that's gonna happen in the, in the next couple of years as well.

**[13:16](https://www.youtube.com/watch?v=P370D8Kmlkw&t=796s)** But video is growing much, much faster than that. And when all said and done, it's gonna be a much bigger, uh, market.

**[13:27](https://www.youtube.com/watch?v=P370D8Kmlkw&t=807s)** And yeah, video models are leveling up as well. Uh, you probably have all seen the, the newest model from DeepMind, from Google, Veo 3. Uh, we keep adding new capabilities, uh, into the video models.

**[13:42](https://www.youtube.com/watch?v=P370D8Kmlkw&t=822s)** First it was consistency and then now with sound, uh, really the things people are generating with it is, is, is incredible. And every time a new capability is added, it unlocks a different use case in the, in the industry.

**[13:59](https://www.youtube.com/watch?v=P370D8Kmlkw&t=839s)** So, um, it's, it's not on our platform yet, but I'm, I'm very curious to see how people are gonna start creating using Veo 3 and what, what different use cases it's gonna unlock in the ad industry or, or, or the e-commerce in- industry.

**[14:15](https://www.youtube.com/watch?v=P370D8Kmlkw&t=855s)** So that is very interesting to see. So where is, where is the video market going? Uh, we believe there is so, so much to improve. Um, we are gonna have faster and cheaper video generation until video generation basically becomes real time.

**[14:36](https://www.youtube.com/watch?v=P370D8Kmlkw&t=876s)** Uh, so generating one second of video in one second. So you, you'll be able to stream generated content, uh, to the user, and this is gonna have very different implications on how people interact with this, this technology.

**[14:52](https://www.youtube.com/watch?v=P370D8Kmlkw&t=892s)** Everything, uh, potentially becomes interactive. The line between games and, and movies, uh, gets blurred. Um, so how is this gonna impact social apps? How it- it's gonna impact live events?

**[15:09](https://www.youtube.com/watch?v=P370D8Kmlkw&t=909s)** Uh, people, like if you play Fortnite or similar games, people are already having live events there. Is it gonna become, uh, more lifelike? Are more norm-- like the-- are parents like, you know, people who are not used to playing video games are gonna be part of this experience?

**[15:27](https://www.youtube.com/watch?v=P370D8Kmlkw&t=927s)** I'm, I'm really curious about the, the future of this technology.

**[15:32](https://www.youtube.com/watch?v=P370D8Kmlkw&t=932s)** And then image models are not that done yet as well. Um, there's, there's been a lot of different, uh, improvements in the past couple of months on the image models as well.

**[15:46](https://www.youtube.com/watch?v=P370D8Kmlkw&t=946s)** Uh, FLUX.1 Kontext and GPT-4o, uh, introduced new editing capabilities, better text rendering capabilities. At, at one point people thought, "Okay, maybe this is as good as image models are gonna get."

**[16:01](https://www.youtube.com/watch?v=P370D8Kmlkw&t=961s)** But with, with these new releases, uh, and new capabilities, it is opening up to more use cases in the industry. Whenever we see a, a, a technological shift like this happening, we see a lot of different, um, more mature players in the industry picking up, uh, th- these technologies.

**[16:22](https://www.youtube.com/watch?v=P370D8Kmlkw&t=982s)** So we believe something similar is gonna happen with FLUX.1 Kontext and GPT-4o, and it's gonna blend into more of the

**[16:33](https://www.youtube.com/watch?v=P370D8Kmlkw&t=993s)** enterprise use cases people are, uh, trying to do. Um, and then this is, this is pretty much it. Um, we, we are hiring, so please visit our website fal.ai/careers.

**[16:48](https://www.youtube.com/watch?v=P370D8Kmlkw&t=1008s)** Uh, we, we are hiring machine learning engineers, inference engineers, product engineers, uh, all sorts of positions. And I'll be hanging around rest of the day today, so find me, talk to me.

**[17:00](https://www.youtube.com/watch?v=P370D8Kmlkw&t=1020s)** Would love to discuss whatever, uh, related to generative media or about the industry in general. Uh, thank you so much. [upbeat music]
