---
title: "You Didn't Ship a Bug. You Just Wrote It for a Human. - Ravi Madabhushi, Scalekit"
video_id: "lMCxVorb9wM"
url: "https://www.youtube.com/watch?v=lMCxVorb9wM"
upload_date: "2026-07-19"
date_precision: "exact"
duration: "12:50"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2228
---

# You Didn't Ship a Bug. You Just Wrote It for a Human. - Ravi Madabhushi, Scalekit

[Watch on YouTube](https://www.youtube.com/watch?v=lMCxVorb9wM) · uploaded 2026-07-19 · 12:50 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/lMCxVorb9wM-you-didnt-ship-bug-you-just-wrote))

## Transcript

**[00:00](https://www.youtube.com/watch?v=lMCxVorb9wM&t=0s)** Hi, thank you so much for tuning in. I'm Ravi. I'm one of the co-founders of Scalekit. Today, I'm going to talk about how you need to think architecturally from the ground up about building your application's APIs, your MCP servers for agents, and how the human-focused architecture doesn't scale well for agents.

**[00:20](https://www.youtube.com/watch?v=lMCxVorb9wM&t=20s)** So a while back, we were looking at our performance and latency numbers, and one thing that kind of jumped out at us was how our latency was spiking every 15 minutes in a rhythmic manner.

**[00:33](https://www.youtube.com/watch?v=lMCxVorb9wM&t=33s)** Nothing harmful, but just a curious thing for us to analyze. What we noticed was very interesting. So in our identity and authentication infrastructure platform, we have this little timestamp that we mark for every user to say, "Hey, when was the user last seen?

**[00:47](https://www.youtube.com/watch?v=lMCxVorb9wM&t=47s)** Or when was the user last active or last acted in our system?" So that we can predictively say, "Hey, this user is an active user. This user is not so active."

**[00:57](https://www.youtube.com/watch?v=lMCxVorb9wM&t=57s)** But one thing that we realized was the system was predominantly built for humans. But when agents started hitting our APIs in the last 12 months or so, we realized that this last seen update is happening 60 times faster than what it would, and that is creating unnecessary pressure in our DB write system.

**[01:19](https://www.youtube.com/watch?v=lMCxVorb9wM&t=79s)** So of course, it's a harmless thing. We were able to fix it very easily. We would just batch the update at a second level and not at every single time we had to update it.

**[01:30](https://www.youtube.com/watch?v=lMCxVorb9wM&t=90s)** That kind of took us down a rabbit hole. So the assumption that broke was how often would our system have to update this timestamp on every row, and that's okay.

**[01:39](https://www.youtube.com/watch?v=lMCxVorb9wM&t=99s)** It's just about speed, it's about latency, et cetera. But what I was worried about is, hey, what if some of our assumptions that we made about authentication and authorization need to be revised and rethought completely when it comes to agents because we would have designed earlier for humans as actors in mind.

**[01:56](https://www.youtube.com/watch?v=lMCxVorb9wM&t=116s)** Now, just to give you a context, I worked on identity and authentication authorization for the last 10 years, building an identity platform at Freshworks, which is being used by millions of daily users, hundreds and thousands of customers all over the world.

**[02:10](https://www.youtube.com/watch?v=lMCxVorb9wM&t=130s)** But this is predominantly human users, right? Or at best, APIs. But the way I think about it is APIs are also accessed by machines that are written by humans.

**[02:22](https://www.youtube.com/watch?v=lMCxVorb9wM&t=142s)** That's not too bad, right? But what I realized is the fundamental picture has changed drastically in the last three, four years or so.

**[02:32](https://www.youtube.com/watch?v=lMCxVorb9wM&t=152s)** We have a unique ringside view to see how developers nowadays are building agents and how they're giving context to these agents with data from third-party applications like Salesforce or, or Databricks or HubSpot or Notion.

**[02:46](https://www.youtube.com/watch?v=lMCxVorb9wM&t=166s)** What we have realized is most of the agents our customers are building have way too many permissions and scopes than the agent's responsibility or the agent's job is. Again, it's not because the developers who are building the agents are careless.

**[03:06](https://www.youtube.com/watch?v=lMCxVorb9wM&t=186s)** But somehow this became a default pattern of giving the agents what they need access to, and the existing primitives that we have don't let us give extremely fine-grained permissions to the agents.

**[03:19](https://www.youtube.com/watch?v=lMCxVorb9wM&t=199s)** Now, I'll tell you how we ended up here, right? We predominantly have two slots, and neither of the slots was built for agents in mind. There's a human who's accessing the application, either a web application or a mobile application or their own little script that they wrote, and they give it their API key so that their program

**[03:37](https://www.youtube.com/watch?v=lMCxVorb9wM&t=217s)** can access data from the application. This is all... The fundamental principle here is it's the same user who is authenticating, and it's the same user who is acting, right?

**[03:48](https://www.youtube.com/watch?v=lMCxVorb9wM&t=228s)** And the second slot is the traditional service account scenario or M-to-M account scenario where you create a service account, you give it certain permissions, and then say, "This machine has its own identity."

**[03:59](https://www.youtube.com/watch?v=lMCxVorb9wM&t=239s)** That's where the likes of SPIFFE and, and OAuth and all of that came into picture. But you would give them certain credentials and say, "Hey, now this machine has access to whatever data that it needs at any single point of time."

**[04:12](https://www.youtube.com/watch?v=lMCxVorb9wM&t=252s)** And this is the existing pattern, right? So the fundamental philosophy that we have always maintained is whoever is authenticating is the one that is acting. Every action the program or the human takes is based on fixed set of permissions that actor was granted at some time.

**[04:30](https://www.youtube.com/watch?v=lMCxVorb9wM&t=270s)** If you take traditional authentication mechanisms for humans, including password, you just say, "Hey, if an identity has the same password that it was set at the time of registration, if they come back and if they present the same password again," then you say, "Okay, this is how I validate the identity.

**[04:45](https://www.youtube.com/watch?v=lMCxVorb9wM&t=285s)** This is how I authenticate the human." And every action subsequently is tied to that human identity. Again, the same is the case with API key or the same is the case with web session tokens or even the same case for service account.

**[04:59](https://www.youtube.com/watch?v=lMCxVorb9wM&t=299s)** You define the permissions at the time of registration, and then every single time it acts based on the registration time, permissions, and scopes.

**[05:09](https://www.youtube.com/watch?v=lMCxVorb9wM&t=309s)** Now, this is okay all this while because for decades the service account and OAuth principle even is working fine even though there are their own problems, but it is still working fine because these machines are

**[05:26](https://www.youtube.com/watch?v=lMCxVorb9wM&t=326s)** using a program in a deterministic way, by the way the human developer wrote that program. So there is absolute guarantees about what the program could or the program won't do, but it is still intentional based on what the human wrote, right?

**[05:44](https://www.youtube.com/watch?v=lMCxVorb9wM&t=344s)** In this particular case, again, if it is using API keys, then the actor and the principal is the same. Then there is some sort of a delegated permission for the program to act based on what consent the user has granted.

**[05:57](https://www.youtube.com/watch?v=lMCxVorb9wM&t=357s)** But the second one is the most important part, which is it's a deterministic program, and it always stays in its own lane. It can never do what it was not programmed to do, and- You could inspect the code to say, "Okay, is the program doing what it is supposed to do?"

**[06:13](https://www.youtube.com/watch?v=lMCxVorb9wM&t=373s)** Even if you apply for a Google developer account and then ask for client ID, and you need to access sensitive scopes, you have to go through a security review.

**[06:19](https://www.youtube.com/watch?v=lMCxVorb9wM&t=379s)** So what they're doing is they're looking at your code base to say, "Are you doing enough checks, the appropriate practices in place?" So these programs are deterministic. These programs behave the exact same way a developer programmed them to work.

**[06:32](https://www.youtube.com/watch?v=lMCxVorb9wM&t=392s)** But agents fundamentally break this assumption, right? First of all, in the case of agents, the principal is not the same as an actor. You need to give delegated access so that the agent can act on behalf of the user, agent can access the user's Gmail, agent can access the user's Salesforce data, whatever the case may be.

**[06:51](https://www.youtube.com/watch?v=lMCxVorb9wM&t=411s)** But again, unfortunately, not a lot of systems, even today, support OAuth. So here again, there is no on-behalf-of principle that is working, so you don't even know if there is a program that is acting on behalf of the user or the user acting by themselves, right?

**[07:08](https://www.youtube.com/watch?v=lMCxVorb9wM&t=428s)** That's a fundamental problem. The second problem is even more dangerous, which is

**[07:13](https://www.youtube.com/watch?v=lMCxVorb9wM&t=433s)** right now the program is not written by a human. There is no determinism baked in to say what the agent will do or won't do. Just because an agent does certain things today, you can't be 100% certain that the agent can do the same or the exact same thing tomorrow, day after, or even if it's the next

**[07:31](https://www.youtube.com/watch?v=lMCxVorb9wM&t=451s)** immediate run, right? Because of this non-deterministic nature of the agent, we usually pick one of the two lanes, right? You give a specific identity to the agent, which is what we call as client ID in the context of OAuth, and then say, "You act on behalf of this particular user," or we go back to the agent acts

**[07:54](https://www.youtube.com/watch?v=lMCxVorb9wM&t=474s)** as the user, which is even worse. The fundamental reason why I'm harping on the same thing is because when an agent is acting on behalf of user one versus user two or user three, the agent needs specific permissions based on the user's context.

**[08:12](https://www.youtube.com/watch?v=lMCxVorb9wM&t=492s)** Now, the OAuth solved this perfectly fine by saying, "Hey, the user will grant specific scopes or permissions to the agent so that the agent is acting on behalf of the user.

**[08:26](https://www.youtube.com/watch?v=lMCxVorb9wM&t=506s)** It can't do everything, but the agent will only do certain things." Now, in the kind of world that we're living in, most of the MCP servers that we've worked with don't actually limit the tool context access to the agent based on which user authorized the agent.

**[08:43](https://www.youtube.com/watch?v=lMCxVorb9wM&t=523s)** They typically surface all the tools that the user has access to or all the tools that the application can even support and then let the agent determine what they can or cannot do.

**[08:57](https://www.youtube.com/watch?v=lMCxVorb9wM&t=537s)** And now the agent ends up picking the wrong tool, doing the wrong things. Maybe there is some runtime check in the application that prevents some of these things, but the agent is still seeing the same surface regardless whom it is acting for.

**[09:10](https://www.youtube.com/watch?v=lMCxVorb9wM&t=550s)** Now, two things that we need to solve for. One is the actor, in this case an agent, has to be bound to the principal at all times, and the agent should have its own identity.

**[09:21](https://www.youtube.com/watch?v=lMCxVorb9wM&t=561s)** Agent should have extremely fine-grained credentials, not the OAuth scopes that we are seeing today. If you inspect the scopes for some of these applications, like even very popular applications like Gmail, it will say, "Can this client send emails on your behalf?"

**[09:36](https://www.youtube.com/watch?v=lMCxVorb9wM&t=576s)** There is no extremely fine-grained scoping to say, "Can this agent act at this hour? Can this agent read emails only from these senders? Can this agent send emails to only these recipients?"

**[09:48](https://www.youtube.com/watch?v=lMCxVorb9wM&t=588s)** The reason why that is important is because, again, we spoke about this earlier, in the context of non-deterministic agent workflows, it's extremely important that the agent should have permissions for limited amount of time that they're operating in, number one.

**[10:04](https://www.youtube.com/watch?v=lMCxVorb9wM&t=604s)** Every agent has a goal, every agent has a job, so you should be able to deterministically say that this agent should have access only to those tools or only to those jobs it has access to.

**[10:15](https://www.youtube.com/watch?v=lMCxVorb9wM&t=615s)** So gone are the days when the broad-scoped OAuth scopes that we defined is okay because in that case, developer was writing a deterministic application, and you can review the code to make sure that he's not doing anything sinister.

**[10:30](https://www.youtube.com/watch?v=lMCxVorb9wM&t=630s)** But in the case of agents, it's extremely non-deterministic. It is probabilistic. Agents are bound to do things, whatever they can get a hold of. So in the context of when you are giving access to the agents, you should be in a position to give extremely fine-grained scopes.

**[10:46](https://www.youtube.com/watch?v=lMCxVorb9wM&t=646s)** It should be at an attribute-level scoping, it should be context-level scoping, it should be principal-level scoping. So all of that is extremely important. Again, I think everyone agrees that agents should be least privileged by default, and they should be able to ask for just-in-time authorization if they want elevated scopes.

**[11:05](https://www.youtube.com/watch?v=lMCxVorb9wM&t=665s)** Now, the reason why we are talking about this is because it's not some futuristic thing. It is happening today. We have seen enough incidents where agents end up doing rogue things.

**[11:13](https://www.youtube.com/watch?v=lMCxVorb9wM&t=673s)** They end up deleting production databases and stuff like that. So how do you put deterministic guardrails in place is an important problem to be solved right now. Again, one of our customers, Ref.tools, they don't even have humans as actors.

**[11:27](https://www.youtube.com/watch?v=lMCxVorb9wM&t=687s)** Their predominant product is about how to give context to coding agents so that they can do their job effectively. So they built the entire OAuth scoping, how do you do things the right way and things like that.

**[11:37](https://www.youtube.com/watch?v=lMCxVorb9wM&t=697s)** So the reason why I give this example is not to say that this is a warning shot, but this is a problem of today and not for tomorrow. Before I go, you have to have absolute visibility into what your agent can do.

**[11:50](https://www.youtube.com/watch?v=lMCxVorb9wM&t=710s)** Every action that's taken in your system, who took it on behalf of whom, and who authorized it? When was the authorization given? What authorization was given? How long is it given for?

**[12:03](https://www.youtube.com/watch?v=lMCxVorb9wM&t=723s)** If you don't have visibility into all these actions at every single time, and if you can't deterministically control what your agent can or cannot do, then you're just praying that agent doesn't end up doing what it's not supposed to do.

**[12:16](https://www.youtube.com/watch?v=lMCxVorb9wM&t=736s)** And praying is not a strategy, as we all know. One last thing to take away. If you architected so far with humans and APIs in mind, you need to start rethinking about how you need to give deterministic guardrails and deterministic authorization controls to the agent.

**[12:34](https://www.youtube.com/watch?v=lMCxVorb9wM&t=754s)** And OAuth is a good place to start, but you need something beyond OAuth to make sure that the agents have extremely fine-grained access controls and agents are always acting by themselves on behalf of certain users.

**[12:46](https://www.youtube.com/watch?v=lMCxVorb9wM&t=766s)** Thank you so much for your time.
