---
title: "Climbing the Ladder of Abstraction: Amelia Wattenberger"
video_id: "PAy_GHUAICw"
url: "https://www.youtube.com/watch?v=PAy_GHUAICw"
upload_date: "2023-11-03"
date_precision: "exact"
duration: "16:47"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2860
---

# Climbing the Ladder of Abstraction: Amelia Wattenberger

[Watch on YouTube](https://www.youtube.com/watch?v=PAy_GHUAICw) · uploaded 2023-11-03 · 16:47 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/PAy_GHUAICw-climbing-ladder-abstraction))

## Transcript

**[00:00](https://www.youtube.com/watch?v=PAy_GHUAICw&t=0s)** [upbeat music] I wanna start with a question.

**[00:16](https://www.youtube.com/watch?v=PAy_GHUAICw&t=16s)** Does anybody remember what accounting looked like in the early 1900s?

**[00:22](https://www.youtube.com/watch?v=PAy_GHUAICw&t=22s)** Yeah, me neither. But from what I gather, it was super frustrating and tedious, and it involved a lot of, like, writing letters and numbers, uh, annotating in margins, performing calculations by hand.

**[00:37](https://www.youtube.com/watch?v=PAy_GHUAICw&t=37s)** Um, you can probably look at these pages and sense how frustrating it is by looking at how many things are crossed out and all the ink blots on the page.

**[00:45](https://www.youtube.com/watch?v=PAy_GHUAICw&t=45s)** So thankfully, this isn't how the job's done these days. So in 1979, VisiCalc totally changed the game, and this was the first spreadsheet for personal computers.

**[00:56](https://www.youtube.com/watch?v=PAy_GHUAICw&t=56s)** It became an essential tool for accountants, at least until Lotus 1-2-3 was launched, uh, four years later. And the innovation here wasn't performing the calculations automatically. We already had calculators and computers to do that for us.

**[01:11](https://www.youtube.com/watch?v=PAy_GHUAICw&t=71s)** But instead, the innovation was having the structured interface that stacked those automatic calculations together into formulas, so that when you change the value of a cell or you add a row to your spreadsheet, uh, all of the spreadsheet numbers would be updated live.

**[01:27](https://www.youtube.com/watch?v=PAy_GHUAICw&t=87s)** So instead of spending all day doing calculations or manually updating the rows and columns, accountants could now spend more time, uh, worrying about the actual numbers.

**[01:38](https://www.youtube.com/watch?v=PAy_GHUAICw&t=98s)** Okay. Fortunately or unfortunately, this isn't a spreadsheet conference, so let's get back to talking about AI.

**[01:46](https://www.youtube.com/watch?v=PAy_GHUAICw&t=106s)** So one of the things I'm most interested in is what are the best ways to combine our new AI superpowers with the interfaces that we use today, or more importantly, the interfaces that we wanna use tomorrow.

**[02:00](https://www.youtube.com/watch?v=PAy_GHUAICw&t=120s)** So often when people talk about building interfaces with AI, they refer to these two distinct goals, whether it's automation or augmentation. In essence, automation takes rote tasks and does them for the user, which is really great for anything that's super tedious or boring, like copy and pasting data into a table or doing calculations by hand.

**[02:21](https://www.youtube.com/watch?v=PAy_GHUAICw&t=141s)** And in contrast, augmentation gives the user a new ability or it improves their existing abilities, which is awesome for things that are creative or nuanced, things we don't really trust models with yet, uh, like analyzing data.

**[02:35](https://www.youtube.com/watch?v=PAy_GHUAICw&t=155s)** And I think this contrast often ignores how related these two concepts really are. Um, automation has become a bit of a buzzword, um, or a trigger word where people are worried about their s- jobs being automated.

**[02:52](https://www.youtube.com/watch?v=PAy_GHUAICw&t=172s)** And I think this is a very valid concern, and I kind of wanna reframe this dichotomy. So, uh, instead, I think augmentation is composed of smaller automations. If our end goal is to automate tasks or jobs, we'll still need to automate parts of them.

**[03:10](https://www.youtube.com/watch?v=PAy_GHUAICw&t=190s)** So for example, if the end goal is analyzing data, automating the smaller tasks like aggregating the data into a table or generating visualizations from that table are gonna help focus on your end goal, which is answering the question that motivated the data collection in the first place.

**[03:26](https://www.youtube.com/watch?v=PAy_GHUAICw&t=206s)** So if we go back to our spreadsheet example, we can think of each cell, the calculations that, uh, that create them as having been automated away. And no one really thinks of spreadsheets as taking people's jobs.

**[03:41](https://www.youtube.com/watch?v=PAy_GHUAICw&t=221s)** Instead, uh, Excel, what I'm showing here, which is kinda like the current king of spreadsheets, uh, is an essential tool for people who interact with things like financial data.

**[03:52](https://www.youtube.com/watch?v=PAy_GHUAICw&t=232s)** If we automate these parts behind the scenes, uh, that's the first step towards achieving the goal of augmenting, uh, working with data. So in the future, we can easily imagine having this table aggregated automatically or writing the formulas for us, and having all this work done helps augment us in our greater goal of analyzing and understanding the

**[04:13](https://www.youtube.com/watch?v=PAy_GHUAICw&t=253s)** data. This is one of the reasons why you might hear me say some things like chatbots aren't necessarily the future. Um, I think that these flexible general tools like calculators and chatbots are wonderful, but then adding the structured interface around them makes them so much more powerful for a ton of different use cases.

**[04:34](https://www.youtube.com/watch?v=PAy_GHUAICw&t=274s)** What we want is something where the technology behind chatbots is embedded into the interfaces where we're still driving, but the model's automating away the smaller tasks that we find so frustrating.

**[04:45](https://www.youtube.com/watch?v=PAy_GHUAICw&t=285s)** So what might these interfaces look like? Before answering that question, I wanna introduce one more concept: the ladder of abstraction. So the basic idea here is that the exact same object can be represented at many different levels of detail.

**[05:00](https://www.youtube.com/watch?v=PAy_GHUAICw&t=300s)** So I think maps are a good example of this.

**[05:04](https://www.youtube.com/watch?v=PAy_GHUAICw&t=304s)** Um, we take this interface for granted, but Google Maps and other digital maps are incredibly compelling interfaces. They're so well designed, um, and they help represent different tasks involving navigation and localization at different scales.

**[05:18](https://www.youtube.com/watch?v=PAy_GHUAICw&t=318s)** So here we are at the most zoomed in scale, and we can see all of the different structures within the Monterey Bay Aquarium. We can see individual buildings, the names, the icons for them, maybe routes between the buildings, and this is great for navigat-navigating around the aquarium, but maybe not so great for getting to the aquarium.

**[05:38](https://www.youtube.com/watch?v=PAy_GHUAICw&t=338s)** As we zoom out, all of these buildings get smaller because they're further away, but that's not the only thing that happens. So at these more zoomed out levels, uh, Google Maps actually starts hiding information.

**[05:50](https://www.youtube.com/watch?v=PAy_GHUAICw&t=350s)** So I can't see the buildings inside of the aquarium anymore or their icons or names, but instead I can see city streets and, uh, different restaurants, and this will support a different te- set of tasks, like finding a restaurant or a destination and getting to that place

**[06:08](https://www.youtube.com/watch?v=PAy_GHUAICw&t=368s)** Zooming out even further, we lose those city streets and stores, and instead, we look at highways and terrain. And again, we have a different task here. This level supports longer range travel, getting to and from Monterey.

**[06:21](https://www.youtube.com/watch?v=PAy_GHUAICw&t=381s)** And then if we go all the way out, we're mostly looking at the shape of states or countries. So if we tried to keep all of that information at higher zoom levels, it would be completely incomprehensible.

**[06:34](https://www.youtube.com/watch?v=PAy_GHUAICw&t=394s)** There's really only so much information we can fit in our brains and so many pixels on a screen, and most of that detail isn't relevant for the task we're trying to do anyway.

**[06:45](https://www.youtube.com/watch?v=PAy_GHUAICw&t=405s)** So you could wonder, can we use AI to bring these kinds of principles to other types of interfaces?

**[06:53](https://www.youtube.com/watch?v=PAy_GHUAICw&t=413s)** For example, what would happen if I zoomed out on a book? What would that even look like?

**[07:00](https://www.youtube.com/watch?v=PAy_GHUAICw&t=420s)** Typically, when we, we read a book, we're looking at every single word, but that's not the only level we think about. When remembering books we've read in the past or summarizing a book for a friend, we're more concerned with overall topics and plots than specific wording.

**[07:15](https://www.youtube.com/watch?v=PAy_GHUAICw&t=435s)** And now that we have access to language models, which are amazing at summarizing and transforming text, how can we use them to change the way we read and write?

**[07:26](https://www.youtube.com/watch?v=PAy_GHUAICw&t=446s)** So here's a quick demo I put together of the first five chapters of Peter Pan,

**[07:31](https://www.youtube.com/watch?v=PAy_GHUAICw&t=451s)** and [laughs] there's no tricks here. I'm just scrolling through the first chapter. So if we take this and we use an LLM to zoom out, we can see each paragraph change to a one-sentence summary.

**[07:44](https://www.youtube.com/watch?v=PAy_GHUAICw&t=464s)** And we have a, a mini map to the right, and you can kind of see, uh, how much fewer words there are in the page and how much more quickly I could read this.

**[07:54](https://www.youtube.com/watch?v=PAy_GHUAICw&t=474s)** If we zoom out another level, we can see summaries of, say, 10 paragraphs at once. And again, you can see in the mini map, we have way less text to read.

**[08:04](https://www.youtube.com/watch?v=PAy_GHUAICw&t=484s)** And then finally, at that highest zoom level, we've reduced each chapter in one sentence, and here we can fit five chapters on one page.

**[08:15](https://www.youtube.com/watch?v=PAy_GHUAICw&t=495s)** So if I were writing Peter Pan and I wanted to do something like tweak the pacing or modify the plot structure, viewing the text at this highest zoom level, editing it, and then zooming back in to see how that changed the raw text would be a much nicer workflow than keeping all the parts in your head as

**[08:31](https://www.youtube.com/watch?v=PAy_GHUAICw&t=511s)** you change it word by word. So another way to think about a book at a high level is with a story arc, um, and this describes the mood mapped over an entire story.

**[08:44](https://www.youtube.com/watch?v=PAy_GHUAICw&t=524s)** Uh, you might be familiar with Kurt Vonnegut's graphical representation of the most common story arcs. For example, we have Man in a Hole, uh, where the main character gets in trouble, gets out of it, and ends up better for the experience, um, which you'll see in stories like The Hobbit or The Wizard of Oz or Alice in

**[09:01](https://www.youtube.com/watch?v=PAy_GHUAICw&t=541s)** Wonderland. What if we could, uh, take the sentiment value of all the sections in a book and plot that on a, on a graph? And then if we wanted to edit the story, we could go ahead and tweak parts of that graph and see how the raw texts change.

**[09:22](https://www.youtube.com/watch?v=PAy_GHUAICw&t=562s)** I mainly highlight this because I'm super excited to see how we use AI to innovate on writing tools within the next few years.

**[09:31](https://www.youtube.com/watch?v=PAy_GHUAICw&t=571s)** But first, let's combine the two concepts. Um, so the first concept is augmentation as stacked automations, and the second concept is traversing the ladder of abstraction for different tasks.

**[09:43](https://www.youtube.com/watch?v=PAy_GHUAICw&t=583s)** How might this look in a more general product? So I'm on the design team of a startup here in SF named Adept, and at Adept, we're focused on training AI to use software, read screens, and take actions the way humans do.

**[09:58](https://www.youtube.com/watch?v=PAy_GHUAICw&t=598s)** And our end goal is to make knowledge work easier, so any work on a computer.

**[10:03](https://www.youtube.com/watch?v=PAy_GHUAICw&t=603s)** So after speaking with a lot of people about what they do day to day at their jobs, we found that much of knowledge work involves getting information, transforming or reasoning about it, and then acting on that information.

**[10:15](https://www.youtube.com/watch?v=PAy_GHUAICw&t=615s)** So given this really common workflow, one of the things we've been thinking about is, what might it mean to zoom out on any piece of information? So we have some sketches where we're exploring what that might feel like or what it might enable us to do.

**[10:28](https://www.youtube.com/watch?v=PAy_GHUAICw&t=628s)** I thought it'd be really fun to share one of those with y'all today.

**[10:33](https://www.youtube.com/watch?v=PAy_GHUAICw&t=633s)** All right, so completely hypothetical situation. Let's say I was going to an awesome conference in San Francisco. What I would do first is I would go to Airbnb. I'd find listings near the venue.

**[10:44](https://www.youtube.com/watch?v=PAy_GHUAICw&t=644s)** I'd click into the detail page of one of the listings, and there's all this generic information that should work for everybody. But I have specific criteria that'll help me decide whether or not it's the right thing to book.

**[10:56](https://www.youtube.com/watch?v=PAy_GHUAICw&t=656s)** So I'm gonna be l- digging through this page, looking for things like, how close is it to the venue? Is there a coffee maker? Does it have good Wi-Fi?

**[11:05](https://www.youtube.com/watch?v=PAy_GHUAICw&t=665s)** That kind of thing. This kind of decision would be much easier if I could zoom out just a little, get rid of all the branding and standard information that isn't really important to me right now, and focus on my deciding factors.

**[11:19](https://www.youtube.com/watch?v=PAy_GHUAICw&t=679s)** So to start, I can see the name of the listing, maybe the rating, a quick summary, and the total price. And this is all pretty generic so far, but I know this conference is at the esteemed Hotel Nikko.

**[11:31](https://www.youtube.com/watch?v=PAy_GHUAICw&t=691s)** And I'm typically gonna be looking at a map to find places near that venue. But if I could just, uh, extract the, the walking minutes to the hotel and put that right on the page, that'd be really helpful.

**[11:43](https://www.youtube.com/watch?v=PAy_GHUAICw&t=703s)** And maybe if that's a little bit far, I can figure out what is the closest BART station, uh, to the listing and then add the walk to BART there as well as a backup way to get to the hotel.

**[11:55](https://www.youtube.com/watch?v=PAy_GHUAICw&t=715s)** Another thing that's really important to me is the Wi-Fi speed. Um, I know I'm going to be working on my talk the night before, true story [laughs], so I'm gonna need really fast internet.

**[12:06](https://www.youtube.com/watch?v=PAy_GHUAICw&t=726s)** So I can use AI to pull out the relevant reviews and summarize them as positive or negative to really quickly judge whether the Wi-Fi is gonna work or not.

**[12:15](https://www.youtube.com/watch?v=PAy_GHUAICw&t=735s)** Additionally, usually Airbnb has like fifty vanity photos for any given listing, and I really just want one photo of the bedroom or living room or kitchen. Um, so if I could just pull those out and put them on the page, that would help me a lot.

**[12:31](https://www.youtube.com/watch?v=PAy_GHUAICw&t=751s)** And then most importantly, at this higher zoom level, preserving the ability to act on this information. So directly from this page, I can go ahead and reserve this listing or send a message to the host without going back to Airbnb.

**[12:46](https://www.youtube.com/watch?v=PAy_GHUAICw&t=766s)** That would be really helpful and keep me in control.

**[12:50](https://www.youtube.com/watch?v=PAy_GHUAICw&t=770s)** And I never really know whether staying at an Airbnb or a hotel is gonna be a better deal, so typically, I'll also look at hotel listings. And it's pretty great to be able to see that same elevated view no matter which site I'm looking at.

**[13:05](https://www.youtube.com/watch?v=PAy_GHUAICw&t=785s)** Additionally, if I'm gonna compare the hotel with the Airbnb listing, have these, having these similar views side by side is gonna give me a really easy comparison between the two of them.

**[13:17](https://www.youtube.com/watch?v=PAy_GHUAICw&t=797s)** But what if I wanted to look at fifty listings? Comparing fifty of these individual views would still be a lot of work.

**[13:26](https://www.youtube.com/watch?v=PAy_GHUAICw&t=806s)** Zooming out a level, I can look at a spreadsheet for all fifty listings with my deciding factors all laid out for easy comparison. So I can quickly eyeball the distribution for total price, uh, get a sense of how quick the walks are for each of the listings, how many positive Wi-Fi reviews there are.

**[13:44](https://www.youtube.com/watch?v=PAy_GHUAICw&t=824s)** Importantly, I can still take action on this level. So if I see a listing that's a clear winner, I can go ahead and book it right here instead of going back to Airbnb or Hotels.com.

**[13:55](https://www.youtube.com/watch?v=PAy_GHUAICw&t=835s)** But sometimes the decision isn't so clear-cut or it's more multifaceted than, uh, having the cheapest or the closest listing.

**[14:07](https://www.youtube.com/watch?v=PAy_GHUAICw&t=847s)** So if I zoom out another level, each listing has been abstracted into a circle on a scatter plot, and these are colored by the Wi-Fi reviews. You can see the, the cheapest listings on the left of this plot with the most expensive ones on the right, and the closest ones to the hotel near the bottom.

**[14:25](https://www.youtube.com/watch?v=PAy_GHUAICw&t=865s)** And I can pretty quickly see that there's this cluster of listings, uh, that are the cheapest and the closest, and they also have good Wi-Fi. But I just realized my flight gets in at nine AM.

**[14:38](https://www.youtube.com/watch?v=PAy_GHUAICw&t=878s)** But thankfully, I can still initiate actions from this view. So I can circle these, send a message to all the listings when this-- within this cluster, asking about their policy on early check-ins, and whichever one responds first that I can check in at eleven AM, I'm gonna go ahead and book.

**[14:56](https://www.youtube.com/watch?v=PAy_GHUAICw&t=896s)** All right, so as we saw, there's so many tasks that are best suited by a specific zoom level.

**[15:01](https://www.youtube.com/watch?v=PAy_GHUAICw&t=901s)** And what we're currently doing is we're manually abstracting that information in our heads. So in this example, digging through fifty different Airbnb or hotel listings, uh, we're keeping all of the previous ones in our heads to try to find the best one, and this takes a lot of mental energy.

**[15:19](https://www.youtube.com/watch?v=PAy_GHUAICw&t=919s)** I know I titled my talk Climbing the Ladder of Abstraction. [laughs] That was partially to not rip off Bret Victor, who has a talk titled Up and Down the Ladder of Abstraction.

**[15:30](https://www.youtube.com/watch?v=PAy_GHUAICw&t=930s)** It's a great talk. But I'm not trying to argue that higher levels are better. Instead, what I'm trying to argue is that we can use AI to generate these different levels, glue them together, and make it easy to move between them.

**[15:44](https://www.youtube.com/watch?v=PAy_GHUAICw&t=944s)** And I think this could completely change the way that we work with information.

**[15:50](https://www.youtube.com/watch?v=PAy_GHUAICw&t=950s)** So this is one of the many great explorations we're doing at Adept to make all computer work easier. We're gonna have a lot more to share in the near future.

**[15:57](https://www.youtube.com/watch?v=PAy_GHUAICw&t=957s)** Stay tuned. Um, and then to sum up, there's three things that I would love for you to take away from this talk. The first is augmenting tasks are gonna look a lot like automating smaller, tedious parts.

**[16:09](https://www.youtube.com/watch?v=PAy_GHUAICw&t=969s)** No one's thinking of spreadsheets as taking people's jobs, and digital spreadsheets is exactly the kind of innovation that I wanna see in the next few years. Secondly, we often think about information at different levels of abstraction, and let's make this easier by using AI to generate and act on these different levels.

**[16:25](https://www.youtube.com/watch?v=PAy_GHUAICw&t=985s)** And then lastly, this is the kind of thinking we're doing at Adept. Uh, feel free to follow us, um, or, uh, follow along, check in, uh, and we're at Adept.ai.

**[16:38](https://www.youtube.com/watch?v=PAy_GHUAICw&t=998s)** All right, thanks for listening. [audience clapping] [upbeat music]
