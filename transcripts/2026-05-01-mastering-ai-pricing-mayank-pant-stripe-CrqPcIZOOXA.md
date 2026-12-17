---
title: "Mastering AI Pricing — Mayank Pant, Stripe"
video_id: "CrqPcIZOOXA"
url: "https://www.youtube.com/watch?v=CrqPcIZOOXA"
upload_date: "2026-05-01"
date_precision: "exact"
duration: "24:19"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3759
---

# Mastering AI Pricing — Mayank Pant, Stripe

[Watch on YouTube](https://www.youtube.com/watch?v=CrqPcIZOOXA) · uploaded 2026-05-01 · 24:19 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/CrqPcIZOOXA-mastering-ai-pricing))

## Transcript

**[00:00](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=0s)** [upbeat music] Hello.

**[00:17](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=17s)** Hi. I am Mayank, I'm from Stripe, and I'm the billing solution architect working in Stripe. And today we want to talk about, uh, AI pricing. So we've got a billing engine and a lot of, uh, nowadays a lot of AI companies come to us talk about how they want to do billing, how we can help them with

**[00:37](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=37s)** their AI pricing. So based on the research that our Stripe team has done on... in the-- over the last two years, and based on our experience, we want to share some of the learnings with you guys.

**[00:51](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=51s)** So as we all know, AI economy is growing at a record pace. They, they are growing 3x faster than traditional SaaS. And based on s- uh, Stripe data, this is what we see, right?

**[01:03](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=63s)** The top hundred AI companies took twenty months to get to twenty million ARR versus the top hundred SaaS companies, which took sixty-five months. So basically, we are growing at a 3x faster rate than what we've seen before.

**[01:21](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=81s)** And though this is great, this is exciting, but this is bringing new challenges. The speed of movement is so great that the companies are now going global faster, they are scaling up faster, and pricing that, uh, pricing AI is becoming incredibly challenging because of the speed that we see.

**[01:43](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=103s)** So we know that earlier it was traditional SaaS pricing. Basically, we had eighty, eighty-five percent gross margins. They were not changing, right? But with AI, it's completely a different thing, right?

**[01:59](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=119s)** The margins are low, and the margins get impacted based on how many users are using your system. So neither pure subscription nor pure usage-based model offer us a complete answer, right?

**[02:13](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=133s)** And the simple reason is we have margin risk from power users. Five to ten percent of your users can use eighty percent of your compute. Uh, external costs are unpredictable.

**[02:25](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=145s)** That is your infrastructure pricing, right? Which can really hurt your margins. Technical pricing may overwhelm users. What we mean by that is, for a product company, talking in terms of tokens, API calls might seem very, uh, normal, but people on the other side do not understand that technical pricing.

**[02:48](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=168s)** For me, for example, if I go into Gamma, I don't really mind how many API calls am I using. I want to see how many slides or how many decks did I, uh, was I able to get out of the price that I'm paying, right?

**[03:03](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=183s)** And pricing is not able to keep up with the product velocity. What might be a premium feature today, in six months may be a standard feature across. So are you able to keep up with that pricing?

**[03:17](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=197s)** Uh, so what we see is thirty-three percent of our AI-powered business cite unpredictable compute costs as their concern. Forty-one percent say that defining the value that is being delivered is, is a concern, right?

**[03:34](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=214s)** And eighty-four percent of them talk about that we are rolling out product faster, but we are-- our pricing is not keeping up with it.

**[03:44](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=224s)** So that is why what we say is iteration is a competitive advantage. The first price that you put in is, is a hypothesis. It is not a commitment because you are bringing in new features every week, every month, and with those new features, and maybe the old premium features are becoming standard.

**[04:04](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=244s)** So the pricing has to evolve with the feature that you put in, right? The frequent pricing change is a signal of growth, right? You build the infras-infrastructure, you put your pricing in the infrastructure that can itere-- that allows you to iterate rapidly, right?

**[04:22](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=262s)** So [sighs] this chart is one of my favorite. It shows that hypergrowth companies which are giving hundred percent pl-plus year-on-year growth, they are changing their pricing three plus times in the last two years.

**[04:34](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=274s)** They are not standing with their pricing. Forty-nine percent is, you know, high growth. They are-- They've changed three plus, and the low growth companies are only twenty-two percent who have changed it.

**[04:47](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=287s)** And that mean that those low growth companies have a static product, right? And that is not where you want to be in today's age.

**[04:57](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=297s)** So now where are these, uh, companies moving, right? If you look at it, hybrid pricing, which was only six percent in twenty twenty-four, is forty-one percent. Outcome-based pricing is five percent, right?

**[05:12](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=312s)** And where has it picked up from? S-seat-based pricing, SaaS pricing, subscription pricing is all declining because the models are changing. So as I said, hybrid pricing, seven x increased, and now fifty-six percent of AI company leaders are using hybrid pricing.

**[05:30](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=330s)** Like we talked to all the, all the companies such as Intercom, Lovable, ElevenLabs, OpenAI, Anthropic, they are all building on Stripe, billing on Stripe, and all of them are using hybrid pricing.

**[05:43](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=343s)** And I've also talked with companies who were SaaS companies so far, which used to, uh, help customer build workflows, and they were in SaaS pricing. But now as soon as they bring, uh, LLM AI into their product, then they are also planning to move on to hybrid pricing, because SaaS pricing then starts eroding their margins, right?

**[06:07](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=367s)** So to-- if, if this is where we are going, then how do we start thinking about pricing? How do we come to a right price? How do we define our price, and how then do we iterate it?

**[06:22](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=382s)** So the-- we've got a five-step, uh, a five-step framework for this, and the step one of that framework is you define your value, right? So what type of value can my product provide?

**[06:38](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=398s)** But not what your product is doing, but what the, what the customer perceives your product to do. Like again, like, uh, I took an example of Gamma. For me as a customer, I need that product to give me my presentation, my decks.

**[06:54](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=414s)** I don't care underneath how many API calls is it making, where is it going. My f- uh, for the, for the customer, it is the quality of the deck and the relevancy of that deck, deck.

**[07:07](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=427s)** So fifty-three percent of hypergrowth companies have offered clear value-based pricing that the customer understands versus just twenty-six percent of low-growth peers.

**[07:20](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=440s)** And the way we look at it is, uh, there are four brave broad frameworks on which the first kind of these companies are the company that are providing automation, like, like I, uh, as a company, I'm helping them to save time.

**[07:36](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=456s)** And as a customer, what they are looking at it is, okay, with the time saved, I'm saving on the cost. Right?

**[07:45](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=465s)** Second is augmentation. The number of people remain the same, but the quality that they come out with is much better. Like they can produce images better. Probably for a campaign provider, they can build in better campaigns more quicker.

**[08:00](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=480s)** So they, uh, those kind of augmentation, the company looks as it is, okay, I have the same number of people, but they are more efficient, they can deliver more value.

**[08:08](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=488s)** Right? Third is the enhanced service. Maybe it gives you an access to a proprietary software or some new, uh, dataset that you wouldn't have access otherwise, right? For example, if you look at a-- look at Stripe and our payment infrastructure, we can, uh, do fraud recognition much better because of the volume that flow through us.

**[08:31](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=511s)** Right? And finally, the fourth kind of one is the, which gives you an improved results. Like for example, a company like Intercom who says, "I will price you based on the number of tickets that I solve without human need."

**[08:47](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=527s)** So that is impacting the direct bottom line. So once we realize how we are helping the customers, how our customers perceive it, that is when we know the value and we know the price that we can command in the market.

**[09:02](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=542s)** Once we've understood this is the value that we are providing, then you define your charge metric. Like what is the billable unit that is best representing my value, right?

**[09:14](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=554s)** And then you build features into a currency that customers understand. For example, is it consumption-based? Like for an infrastructure company, consumption-based might be the right one. Like how many API call did I help you to make, right?

**[09:29](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=569s)** And this aligns to the cost of the company that is providing that service. Second could be the workflow-based. Like how many images did-- was I able to generate? How many documents was I able to summarize?

**[09:43](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=583s)** And this aligns to the product. And the third is the outcome-based, as I said, how many business results did I generate? If, if I am helping the company to hire people, how many, uh, candidate that I have put forward, how many candidates were hired out of those candidates resulting in saving time?

**[10:03](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=603s)** Or how many qualified leads did I generate, right? So this aligns to your customer ROI. So now that you've understood the value that you are providing and you've decided your charge metric against it,

**[10:16](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=616s)** we will, we will see how they change it, right? Like if you move from consumption-based to outcome-based, it is definitely easier to implement. Consumption-based is much easier to implement, but it is harder to align to value.

**[10:29](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=629s)** Like if I, if some company tells me and says, "I allowed you one thousand API calls," I do not know what those one thousand API calls means. I want to see how many decks I generated, as in my previous example.

**[10:43](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=643s)** But if you go from outcome-based to consumption-based, it is easier to sell. Like I can definitely go to a customer and say, "I will increase your outcome. I'll increase your, uh, candidate hired."

**[10:55](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=655s)** But to attribute value is difficult. So that is where the balance has to be made and data is required to satisfy and to make your case.

**[11:09](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=669s)** One of the pro tip is to translate value with credit. Like bundle the features into credit. Say that I am giving you hundred credits for the month, and then beneath, under the hood of the credits, you can have your own models how you get to that.

**[11:25](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=685s)** But that helps the customer to understand, okay, hundred credits and it will translate to, uh, this particular ROI.

**[11:34](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=694s)** Once you've done that, then that is where you pick your pricing model. Now, is it a subscription fee?

**[11:43](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=703s)** The usefulness of subscription fee or SaaS fee is predictable revenue. It gives you a committed customer relationship, right? How-- And then the second could be the usage fee, which scales with customer value, which protects margins.

**[11:58](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=718s)** But the downside, as I said, is for the SaaS fee, uh, your power users might burn your margins. And for a usage fee, uh, the customer might be hesitant in experimenting with your product, like going full deep because they do not know what kind of a invoice will they, uh, expect on this.

**[12:20](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=740s)** So Pure subscription, pure usage-based was a thing of the past. Now, as we saw in the previous slides as well, everybody is moving into the hybrid model.

**[12:34](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=754s)** So what is a hybrid model? A hybrid model will have a base fee and it will have a scaling fee. The base fee basically helps you to establish a relationship with your customer, and the scaling fee or the usage fee on top of it will allow them to experiment as much as they want, and then to pay

**[12:56](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=776s)** for the value that they derive out of your platform. So you are not alienating any of the users, any category of the users.

**[13:07](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=787s)** Once you've established your, uh, pricing, then you build in the guardrails, because a wrong bill can erode a lot of customer trust. You might be doing great for the three, four, five months, but if the, on the sixth month your bill goes wrong, bill goes very high, then the, those customers go, and then you've worked so hard

**[13:30](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=810s)** to retain those customers, but then they, they leave you. So what safety feature do you c-consider? Like, you are giving them flexible pricing, now you're building guardrails around it, right?

**[13:43](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=823s)** As the design principle is fair, it's simple here. Build fair pricing, but then do not surprise.

**[13:52](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=832s)** So what, what we, what we advise people to do is put in usage caps. Like, I paid $20, and then I've been given 100 credits. I say that after 100 credits, I've built in a usage cap.

**[14:08](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=848s)** You either pay more to go ahead, or we will stop and you wait for the next month, so that the, it is the customer that has remained in control of their, uh, usage.

**[14:21](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=861s)** Right? You build an automated notification. You tell them when they've used 50%, 70%, 90% of, uh, of their allocated limits, because this is building trust with the customer. We are not trying to, uh, cheat them.

**[14:38](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=878s)** We are there trying to inform them that this is what you've used. These are the, uh, thing that you can go ahead with now. You can top up, you can do a manual top up, you can do an auto top up, or you can pause and then start the next month when fresh credit gets allocated to you.

**[14:56](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=896s)** And then you set rate limiting so that no wrong code is burning through the limits, right? So this will protect you and your customers both.

**[15:06](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=906s)** Once you've done these step one to four, then the step five is you iterate, right? You keep iterating. 84% agree that fast pricing adaptation is a key competitive advantage.

**[15:22](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=922s)** As I said, your first model is a hypothesis, and you keep building on that pricing as your product keeps evolving.

**[15:30](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=930s)** You prioritize speed. You do not wait for the right price, right price point, and wait for a year before you put it. You put a price point there which you think is the right price point, and then you iterate.

**[15:43](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=943s)** You talk to your customers. Those guys who churn, you talk to them and ask them why they are churning. Is it a product market fit? Which is, then you work on your product.

**[15:54](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=954s)** But is it high price? Then you work on your pricing, right? If they upgrade, you ask the same questions. You run A/B tests on pricing to find the optimum point, but you prioritize speed and you keep iterating.

**[16:09](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=969s)** And then you continuously realign to your value. Now, realigning to the value means as you are rolling out new features, you've already given them hybrid pricing, you've already put in number of credits.

**[16:23](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=983s)** Under the hood, you can keep changing what those credit means. Those-- Do those 100 credit that you've given them means five API calls of a certain category, 10 image generation of a certain category, whatever.

**[16:37](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=997s)** So under the hood, you can keep changing them, but you constantly, uh, realign the value. So this is how all the companies have been thinking about pricing. This is how we've been, uh, trying to help them.

**[16:52](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1012s)** But what is most important in all this is what kind of an infrastructure do you have for your billing, for your pricing that is helping you to do this?

**[17:02](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1022s)** If every change costs you three months, four months and a lot of engineering effort, then it is not worth it. So

**[17:11](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1031s)** that is why it, the infrastructure you choose determine how fast you can iterate.

**[17:17](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1037s)** And, uh, from our side, the most flexible and complete billing solution in market is we've got Stripe, and it is not us that is saying it. 78% of AI companies are building on Stripe, which is a testimony in itself.

**[17:35](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1055s)** Most of the AI companies that you see here are building on Stripe, like I said, Anthropic, OpenAI, Lovable, ElevenLabs, Intercom. They're all launching their billing and pricing. You might have associated, uh, Stripe with payments only, but do-- in the last two, three years, we've, uh, we've invested a lot into AI billing.

**[17:58](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1078s)** So we've got Stripe, Stripe Billing, which allows you to go with subscription pricing, usage pricing, hybrid pricing. And as these companies are so quickly within 10 to 15 months now starting with retail, PLG motion, going to enterprises, we've got Metronome that allows you to build all the, all the dif- difficult and complicated contracts with the enterprises, having

**[18:23](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1103s)** minimum commitments, uh- Pre-commitments, uh, overage prices. So we've got that, and we've got a whole platform that allows you to do, uh, uh, payments, tax, invoicing, revenue recognition on this AI pricing.

**[18:40](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1120s)** So yeah, this is where we are right now, uh, helping all our AI companies in the market. So yeah, this w- this is me. Happy for any questions that you have.

**[18:57](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1137s)** Yes, please.

**[18:58](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1138s)** I think this is super interesting. Um, with the advice around changing your pricing model fairly often, one of the risks is that that can cause frustration for customers and then they might churn because of the, sort of the instability and it's less predictable to them what their cost structure's gonna be.

**[19:13](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1153s)** Have you got any advice around, like, how to-

**[19:15](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1155s)** Yeah. So, so what, what people are doing and what, uh, we also enable them to do is they sell credits, right? But what do those credits mean? Like, you brought in...

**[19:26](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1166s)** Let's say today in January you had one feature that was your premium feature. It was not replicated anywhere in the market, and you had assigned five credits for that feature under the hood, right?

**[19:39](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1179s)** In six months, that feature becomes standard feature. The pricing had dropped, and in the meanwhile you brought in new features because you are also competing in the market, right?

**[19:49](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1189s)** So for the customer, he just see the 100 credits. Under the hood, you are changing these, uh, uh, these calls or permutations, like what feature means how many credits.

**[20:02](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1202s)** So the... It had remained transparent for the customer, it remains fair for the customer, but i- based on your product features, you can keep changing pricing. Plus we can...

**[20:11](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1211s)** We also have features where it allows you to grandfather pricing. Like you bring in a new version. I who have been using it still keeps getting it on the same price, but the new users have to pay more.

**[20:24](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1224s)** Yes, please.

**[20:24](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1224s)** Um, at what ACV do you start to get better rates and more of an enterprise management at Stripe? Like how, how much payment volume do I have to do before I can start to get better discounting?

**[20:33](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1233s)** So again, more on the sales side, but it depends on the volume, like your payment volume and your billing volume. Basically we, like, build... We have a platform. We allow you to use as much of a platform as you want or as little of it as you want, right?

**[20:51](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1251s)** And then depending on the volume that is coming, and we, we bring in all together. Let's say you are using, uh, payment and, uh, billing together, but not using tax.

**[21:01](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1261s)** That is fine. You bring your payment and billing and then our sales people start getting into it. The sticker price, of course, is there for everybody to see. I'm not really sure on what is the threshold that, uh, you know, start bringing the price down because that's more on the sales side.

**[21:17](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1277s)** But do come over to our, uh, uh, booth. We've got some salespeople there. They'll be able to give you a better answer to this. I've explained you the mechanism, but the threshold they'll be able to answer.

**[21:30](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1290s)** Yes, please.

**[21:31](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1291s)** Yeah. Congrats on the presentation. It was really interesting.

**[21:33](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1293s)** Thank you.

**[21:34](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1294s)** Um, one thing I'm wondering, how does, for example, the pricing model of like big AI labs relate to this iterative pricing? I feel like, uh, AI labs often have like multiple plans which have like a very constant pricing, and then like the rollout of features always happen first on the expensive plans and then they trickle down to

**[21:56](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1316s)** like-

**[21:57](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1317s)** That is true

**[21:57](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1317s)** ... lower pricing. Yeah, I don't really see, like, they don't really use like iterative pricing in rates, right?

**[22:04](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1324s)** No, no. They, they use it under the hood. So for them, for you, like even if you go to ElevenLabs, you'll see four kind of plans there, right? Uh, let me call it good, better, best and then enterprise, right?

**[22:18](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1338s)** You will just go for... You go for the best, right? They will keep adding features or rem- moving features from one plan to the other. The pricing will still...

**[22:27](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1347s)** They will try to remain constant with the pricing for you, but inside it, the features will keep moving and that is why they want to give it, give you credits, or we advise that you give credit to the customer so that the, all these features doesn't start interacting with pricing.

**[22:43](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1363s)** Okay. But like the customer-facing prices, they stay constant like linked to which plan?

**[22:48](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1368s)** Yes. They, they... Let me say not the pricing. The customer-facing plan remains constant, right?

**[22:53](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1373s)** Yeah.

**[22:53](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1373s)** Price might change again, but, uh, the features will keep changing because it has been abstracted by credits on the top.

**[23:01](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1381s)** Oh, okay.

**[23:01](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1381s)** Right? That's... Yeah, you had a question. Sorry.

**[23:04](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1384s)** Um, yeah. So my question is, uh, does your platform provide like a way to record every transaction-

**[23:12](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1392s)** Yes

**[23:12](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1392s)** ... basically in the system? Like-

**[23:13](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1393s)** Every transaction

**[23:14](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1394s)** ... every prompt, uh, that, uh, that costs, uh, something and the user, we can track it?

**[23:19](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1399s)** Yeah. So what, what we do is, uh, like if the prompt that you... Like you make a prompt.

**[23:25](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1405s)** Yeah.

**[23:25](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1405s)** The customer is ingesting some LLM calls. You will send those calls to us. You will tell us, like we have all kind of pricing in there, uh, tiered pricing, dynamic pricing, uh, dimension-based pricing.

**[23:37](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1417s)** You tell us what kind of pricing does it go, and then it, it comes in. We are able to rate it and price it for you, and then you can get the whole report on exactly why, why the invoice is what it is, so we can give you all the detailed pricing.

**[23:53](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1433s)** Okay. Thank you.

**[23:54](https://www.youtube.com/watch?v=CrqPcIZOOXA&t=1434s)** Thank you. All right. If you have any other question, then please feel free to come to our booth. Floor three. All right? Thank you so much. [audience applauding] [upbeat music]
