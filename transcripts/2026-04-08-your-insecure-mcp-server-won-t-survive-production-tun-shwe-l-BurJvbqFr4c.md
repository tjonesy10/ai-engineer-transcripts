---
title: "Your Insecure MCP Server Won't Survive Production — Tun Shwe, Lenses"
video_id: "BurJvbqFr4c"
url: "https://www.youtube.com/watch?v=BurJvbqFr4c"
upload_date: "2026-04-08"
date_precision: "exact"
duration: "24:34"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3609
---

# Your Insecure MCP Server Won't Survive Production — Tun Shwe, Lenses

[Watch on YouTube](https://www.youtube.com/watch?v=BurJvbqFr4c) · uploaded 2026-04-08 · 24:34 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/BurJvbqFr4c-your-insecure-mcp-server-wont-survive-production))

## Transcript

**[00:00](https://www.youtube.com/watch?v=BurJvbqFr4c&t=0s)** Hey, folks. Thank you for joining us for this session on why your insecure MCP server won't survive production.

**[00:08](https://www.youtube.com/watch?v=BurJvbqFr4c&t=8s)** My name is Tun Shwe, and I lead AI at Lenses, and day-to-day, I'm an AI engineer, and you can connect with me here on LinkedIn.

**[00:17](https://www.youtube.com/watch?v=BurJvbqFr4c&t=17s)** And I'm Jeremy Frenay. I work on AI engineering at Lenses.

**[00:24](https://www.youtube.com/watch?v=BurJvbqFr4c&t=24s)** First, a quick note on where we work. Lenses is a data operating fabric that sits between your agents and any combination of Apache Kafka. Lenses is the de facto streaming data layer for providing trusted real-time context to agentic AI.

**[00:39](https://www.youtube.com/watch?v=BurJvbqFr4c&t=39s)** Companies work with us because we have governance, security, and large scale at the top of mind.

**[00:47](https://www.youtube.com/watch?v=BurJvbqFr4c&t=47s)** Here are a selection of our customers, which gives us exposure to lots of different industry use cases at large scale.

**[00:55](https://www.youtube.com/watch?v=BurJvbqFr4c&t=55s)** And we are here today, of course, because we have an open source MCP server that we're applying our learnings to from the field. So please give us a star to follow the project.

**[01:06](https://www.youtube.com/watch?v=BurJvbqFr4c&t=66s)** And here's what we'll cover in this session. The takeaways we want you to have are the ways of thinking about designing MCP servers, and in fact, any interface to make it robust for agentic AI systems.

**[01:17](https://www.youtube.com/watch?v=BurJvbqFr4c&t=77s)** And since this is a talk about MCP, we'll ensure you have tips on how to approach securing your MCP servers for production. I'll cover the first few sections, and h-- in his sections, Jeremy will go over the OAuth flows.

**[01:34](https://www.youtube.com/watch?v=BurJvbqFr4c&t=94s)** So let's go straight into why most MCP servers aren't great.

**[01:39](https://www.youtube.com/watch?v=BurJvbqFr4c&t=99s)** I like the way Jeremiah Lowin, who is the creator of FastMCP, put it. Um, he said that agents deserve their own interface that is optimized for their use cases to approach designing for agents through a product engineering lens.

**[01:53](https://www.youtube.com/watch?v=BurJvbqFr4c&t=113s)** I want to take that approach one step further. A badly designed MCP server is also a badly secured one. Poor design and poor security compound each other.

**[02:05](https://www.youtube.com/watch?v=BurJvbqFr4c&t=125s)** Jeremiah put forward three dimensions in how humans and agents differ from one another, and to consider these three dimensions when you're designing for MCP or any agentic interface. The extra layer I wanted to emphasize is security, that each one casts a security shadow.

**[02:24](https://www.youtube.com/watch?v=BurJvbqFr4c&t=144s)** First, there's discovery. When you use the new API, you pull up the docs, you scan through them once, you find the three endpoints that you need, and you never look at those docs again.

**[02:34](https://www.youtube.com/watch?v=BurJvbqFr4c&t=154s)** An agent can't do that. Every time it connects to an MCP server, it enumerates every single tool and reads every single description, and that's expensive in tokens. But here's the security shadow.

**[02:47](https://www.youtube.com/watch?v=BurJvbqFr4c&t=167s)** Every one of those tool descriptions is a surface for tool poisoning. Attackers can embed hidden instructions inside descriptions that are invisible in the UI, but the model will follow them without question.

**[02:58](https://www.youtube.com/watch?v=BurJvbqFr4c&t=178s)** More tools means more surface area for injection.

**[03:03](https://www.youtube.com/watch?v=BurJvbqFr4c&t=183s)** Second is iteration. If your script fails, you run it again. It takes a second. When an agent retries, it sends the full conversation history over the wire.

**[03:15](https://www.youtube.com/watch?v=BurJvbqFr4c&t=195s)** And here's its security shadow. An agent iterating over a poorly scoped MCP server is broadcasting your data with every retry. The full conversation history goes over the wire, including any sensitive data returned by previous tool calls.

**[03:29](https://www.youtube.com/watch?v=BurJvbqFr4c&t=209s)** Each round trip is a chance for data leakage.

**[03:34](https://www.youtube.com/watch?v=BurJvbqFr4c&t=214s)** Third, context. You and I have decades of memories and experiences and intuition. An agent has roughly two hundred thousand tokens, and that's it. The security shadow is detailed in OWASP's MCP Top Ten list, which I recommend you all to go and read.

**[03:51](https://www.youtube.com/watch?v=BurJvbqFr4c&t=231s)** And there it's listed as number ten, context injection and oversharing. If your server dumps unfiltered data into that limited window, you're handing off PII credentials, internal system details to a model that can be tricked into exfiltrating them.

**[04:08](https://www.youtube.com/watch?v=BurJvbqFr4c&t=248s)** An agent has to load all the context in before it can make a decision. It makes it suitable for finding specific things, but it comes at the cost of latency and context bloat.

**[04:19](https://www.youtube.com/watch?v=BurJvbqFr4c&t=259s)** So you think of it as finding a needle in a haystack.

**[04:22](https://www.youtube.com/watch?v=BurJvbqFr4c&t=262s)** If some of that hay is poisoned, the agent just won't notice.

**[04:28](https://www.youtube.com/watch?v=BurJvbqFr4c&t=268s)** So you should think about curation. Curate the MCP tools available to the agent and aim to expose the smallest amount of information.

**[04:37](https://www.youtube.com/watch?v=BurJvbqFr4c&t=277s)** The less you expose, the less can be attacked. And here, less is more.

**[04:43](https://www.youtube.com/watch?v=BurJvbqFr4c&t=283s)** Next, I'll go over what I consider five key rules for secure agentic design, uh, to think with your product engineering hat on and to apply it to MCP servers.

**[04:54](https://www.youtube.com/watch?v=BurJvbqFr4c&t=294s)** The thing I want you to take away from this section is that good MCP design and good MCP security are the same discipline. If you get the design wrong, no amount of OAuth will save you.

**[05:05](https://www.youtube.com/watch?v=BurJvbqFr4c&t=305s)** I've got five principles here, and they all give you protection against the OWASP MCP Top Ten before you write even a single line of auth code.

**[05:15](https://www.youtube.com/watch?v=BurJvbqFr4c&t=315s)** So number one, shrink the attack surface by design. Think in terms of outcomes. The idea here is to squash all the fine-grained operations or underlying API calls into a single coarse-grained operation that produces a desired outcome.

**[05:28](https://www.youtube.com/watch?v=BurJvbqFr4c&t=328s)** Every tool you expose is a door. Don't give the agent access to delete users when all it needs is to check an order. Consolidate related operations behind a single tool call with a well-defined outcome.

**[05:40](https://www.youtube.com/watch?v=BurJvbqFr4c&t=340s)** So you have one permission check, one audit log entry, one place to enforce authorization. So think fewer doors with fewer locks to manage.

**[05:51](https://www.youtube.com/watch?v=BurJvbqFr4c&t=351s)** Number two, constrain your inputs at the schema level. You've got to accept the top-level primitives like the enums. That will be the best approach. Um, dictionaries are also fine as long as they're not nested.

**[06:03](https://www.youtube.com/watch?v=BurJvbqFr4c&t=363s)** And to introduce more strictness, you could use a typing library like Pydantic. The aim is to reject freeform nested payloads to avoid command injection flaws, where the root cause is almost always unconstrained string arguments that get passed downstream to a shell, a query engine, or an API.

**[06:21](https://www.youtube.com/watch?v=BurJvbqFr4c&t=381s)** Constrained inputs are easier to validate and harder to exploit.

**[06:26](https://www.youtube.com/watch?v=BurJvbqFr4c&t=386s)** Number three, treat your documentation as a defensive layer. Tool poisoning is number three on the OWASP MCP guide, and it works by embedding malicious instructions in tool descriptions that are invisible in the UI but executed by the model.

**[06:41](https://www.youtube.com/watch?v=BurJvbqFr4c&t=401s)** If you don't write clear, complete instructions, an attacker-controlled tool description in a neighboring MCP server can shadow yours. If your documentation is complete and unambiguous for every tool, it crowds out the space that a poisoned neighboring server would try to fill.

**[06:58](https://www.youtube.com/watch?v=BurJvbqFr4c&t=418s)** Number four, return only what the agent needs. Oversharing data in tool responses is number ten in OWASP's MCP guide, and it turns the agent's context window into a liability.

**[07:11](https://www.youtube.com/watch?v=BurJvbqFr4c&t=431s)** PII, internal identifiers, credentials, system details, all sitting in the context, it-- they're all just one prompt injection away from exfiltration. So strip your payloads to the minimum. If the agent doesn't need a piece of data for its immediate task, then don't return it.

**[07:29](https://www.youtube.com/watch?v=BurJvbqFr4c&t=449s)** And number five, minimize the blast radius. Scope permissions at the tool and resource level, not the session level. Use the MCP read-only annotation for non-destructive tools so that clients can enforce boundaries.

**[07:43](https://www.youtube.com/watch?v=BurJvbqFr4c&t=463s)** Or if an MCP tool is intended to have read-only access, then consider turning it into an MCP resource. Also, remember that every tool you remove is an attack vector that you eliminate.

**[07:59](https://www.youtube.com/watch?v=BurJvbqFr4c&t=479s)** And you're building an interface, not a tool. So this is the mindset to go in with. An agent will use anything you provide it with confidence, so you have to provide that trust layer.

**[08:11](https://www.youtube.com/watch?v=BurJvbqFr4c&t=491s)** So now you've designed your server well. You followed the five principles. Now you need to actually deploy it, and this is where most teams hit what I call the security cliff.

**[08:21](https://www.youtube.com/watch?v=BurJvbqFr4c&t=501s)** If you're running MCP in standard I/O mode, life is pretty comfortable. It's a local process, a single user, no, no network exposure, no authentication needed. Your MCP host talks directly to the server process on your machine.

**[08:36](https://www.youtube.com/watch?v=BurJvbqFr4c&t=516s)** It's a walled garden, and it works beautifully for single player developer productivity. But production requires something completely different.

**[08:45](https://www.youtube.com/watch?v=BurJvbqFr4c&t=525s)** You need the streamable HTTP transport. Um, this enables remote deployment, multiple clients connecting to the same server. You can horizontally scale, and you can centralize your governance. And this is really where MCP becomes genuinely valuable to an organization, where you go from one developer on one laptop to a shared capability that an entire team or entire fleet

**[09:06](https://www.youtube.com/watch?v=BurJvbqFr4c&t=546s)** of agents can use. MCP becomes the single interface that all clients can use without having to worry about whether they're the latest version of an API or considering the resources needed to scale.

**[09:19](https://www.youtube.com/watch?v=BurJvbqFr4c&t=559s)** The problem is there's no gradual on-ramp. You go from zero security surface to a huge list of concerns all at once. You're suddenly needing OAuth, uh, token management, CORS configuration, TLS, uh, rate limiting, and more, and you need it all at once.

**[09:35](https://www.youtube.com/watch?v=BurJvbqFr4c&t=575s)** So there's no halfway house because you can't do a little bit of production. You're either behind the wall or you're standing out in the open.

**[09:44](https://www.youtube.com/watch?v=BurJvbqFr4c&t=584s)** And you can't just stay local and hope for the best. StackLock ran load tests on standard I/O transport, and the results were brutal. Twenty out of twenty-two requests failed with just twenty simultaneous connections.

**[09:55](https://www.youtube.com/watch?v=BurJvbqFr4c&t=595s)** Standard I/O falls over the moment you add concurrency, so if you want to scale out, you have to cross the chasm.

**[10:03](https://www.youtube.com/watch?v=BurJvbqFr4c&t=603s)** And how do you start crossing that chasm? I'm going to hand it over to Jeremy to continue.

**[10:10](https://www.youtube.com/watch?v=BurJvbqFr4c&t=610s)** Yes. So implementing an OAuth authorization server for MCP isn't that simple. Let's look at the list of RFCs to implement.

**[10:20](https://www.youtube.com/watch?v=BurJvbqFr4c&t=620s)** With the core flow, the OAuth client discovery and metadata, and the management of the token life cycle, we already have more than ten specifications to implement.

**[10:31](https://www.youtube.com/watch?v=BurJvbqFr4c&t=631s)** Now, let's say we read all these RFCs, and I'm ready to implement an authorization server for MCP. What does the enterprise-grade authorization look like?

**[10:44](https://www.youtube.com/watch?v=BurJvbqFr4c&t=644s)** So let's start by reviewing the local versus remote MCP server setups and their respective OAuth flows.

**[10:51](https://www.youtube.com/watch?v=BurJvbqFr4c&t=651s)** Tun talked about the walled garden, the local MCP server running over standard I/O with an API key. Let's look at the flow diagram. The MCP server runs on my machine.

**[11:04](https://www.youtube.com/watch?v=BurJvbqFr4c&t=664s)** The client connects via standard I/O. The user must set the key as a parameter in the MCP client config, and the parameter will be stored as an environment variable passed by the MCP server with its request to the external service.

**[11:24](https://www.youtube.com/watch?v=BurJvbqFr4c&t=684s)** That might be good for local setups, but I need to provision, store, and maintain the key.

**[11:32](https://www.youtube.com/watch?v=BurJvbqFr4c&t=692s)** This key is long-lived, it's rarely rotated, and it isn't scoped to the specific actions that my client perform.

**[11:40](https://www.youtube.com/watch?v=BurJvbqFr4c&t=700s)** Even worse, these keys are often shared across systems.

**[11:45](https://www.youtube.com/watch?v=BurJvbqFr4c&t=705s)** So the key is stored in a config file, an environment variable, and it isn't verified by the MCP server.

**[11:52](https://www.youtube.com/watch?v=BurJvbqFr4c&t=712s)** Now let's look at a remote MCP server.

**[11:57](https://www.youtube.com/watch?v=BurJvbqFr4c&t=717s)** In this case, the MCP server runs on the remote server. The client connects via HTTP. The user must set the key in the HTTP authorization header. Again, we can see the MCP client config here on screen.

**[12:12](https://www.youtube.com/watch?v=BurJvbqFr4c&t=732s)** So phase one is the generation of the token and the configuration of a client.

**[12:19](https://www.youtube.com/watch?v=BurJvbqFr4c&t=739s)** On step two, runtime, we can see the client performing a request, attaching this API key in the authorization header.

**[12:27](https://www.youtube.com/watch?v=BurJvbqFr4c&t=747s)** This API key is validated or not by the MCP server itself and will be passed through to the upstream API, where it will be this time verified. Whether the API key is validated or not, we get a two hundred response or a 401 response, in which case the user will need to rotate the token manually.

**[12:48](https://www.youtube.com/watch?v=BurJvbqFr4c&t=768s)** That's how a majority of remote MCP servers are configured today. The key is long-lived. It isn't scoped to the specific action of my agent either. The key is stored in a config file, and it isn't always verified by the MCP server.

**[13:04](https://www.youtube.com/watch?v=BurJvbqFr4c&t=784s)** Either the key is simply passed through to the API, creating a confused deputy vulnerability where malicious clients obtain authorization without the proper user consent. Or sometimes the key might be mapped to another key and token for the API access itself.

**[13:21](https://www.youtube.com/watch?v=BurJvbqFr4c&t=801s)** Now we have a single shared credential serving many users. That credential is even more powerful, harder to revoke per user, and if leaked, it compromises everyone.

**[13:32](https://www.youtube.com/watch?v=BurJvbqFr4c&t=812s)** This approach works for long-lived, unscoped credential setups, and it still represents more than fifty percent of the MCP servers out there. What we see the ecosystem moving towards is short-lived scoped tokens via OAuth 2.1.

**[13:47](https://www.youtube.com/watch?v=BurJvbqFr4c&t=827s)** We even see token exchange for least privileged access. Traditional OAuth assumes you know your clients up front. You register them in a developer portal, you get a client ID, and you move on.

**[14:00](https://www.youtube.com/watch?v=BurJvbqFr4c&t=840s)** This works when you have five to ten apps connecting to your service. But with MCP, this flow breaks completely. Think about what MCP's architecture actually looks like. Any client, Claude Desktop, Cursor, VS Code, a CLI tool, a random agent, can discover and connect to any MCP server at runtime.

**[14:25](https://www.youtube.com/watch?v=BurJvbqFr4c&t=865s)** Pre-registration requires too much effort in a highly variable setting. It's an unbounded number of clients connected to an unbounded number of servers. You can't ask every developer to manually register their app with every MCP server they might ever want to talk to.

**[14:43](https://www.youtube.com/watch?v=BurJvbqFr4c&t=883s)** So that's where the dynamic client registration comes in.

**[14:47](https://www.youtube.com/watch?v=BurJvbqFr4c&t=887s)** In this case, we still have an MCP server running on a remote server, but now it's protected by an OAuth authorization server.

**[14:57](https://www.youtube.com/watch?v=BurJvbqFr4c&t=897s)** The client can self-register itself against the authorization server and will get a new client ID on every registration.

**[15:07](https://www.youtube.com/watch?v=BurJvbqFr4c&t=907s)** So on phase one, the discovery, our MCP client, in this case Cursor, will perform a request on slash MCP against the MCP server. We can see the MCP server returning a 401 response because we do not have a token to pass yet.

**[15:22](https://www.youtube.com/watch?v=BurJvbqFr4c&t=922s)** But it also passes a WWW-Authenticate header containing the resource metadata that can be used by our client in order to discover the MCP server and its metadata.

**[15:36](https://www.youtube.com/watch?v=BurJvbqFr4c&t=936s)** The document itself looks a bit like this. It describes the resource we're trying to access and the authorization server protecting it. This lets our client point at the authorization server itself and discover this time the metadata exposed by the authorization server itself.

**[15:55](https://www.youtube.com/watch?v=BurJvbqFr4c&t=955s)** Now that our client knows how to authorize itself for an MCP server access, it needs to register itself against the authorization server. That is done via a request, a POST request on /register.

**[16:10](https://www.youtube.com/watch?v=BurJvbqFr4c&t=970s)** As we mentioned earlier, the authorization server will generate and persist on disk a new client ID and return it to the client. Now we know who we're talking to.

**[16:20](https://www.youtube.com/watch?v=BurJvbqFr4c&t=980s)** Next, it's time to authorize our client against the authorization server. And for that, the MCP spec is mandating to use the PKCE, the Proof Key for Code Exchange, protocol.

**[16:33](https://www.youtube.com/watch?v=BurJvbqFr4c&t=993s)** So our MCP client is first generating a code verifier and a code challenge that it does pass through a request to /authorize in order to obtain an authorization code.

**[16:48](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1008s)** Authorization server will validate this request and the code challenge. And since we don't have a running session yet for this user, it will redirect the user to its identity provider.

**[16:59](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1019s)** So that's your single sign-on form in order for the user to log in. Upon successful login, the user will be redirected to a consent page where they can grant different scopes to their client.

**[17:14](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1034s)** Now that we issued a valid authorization code for our client, it's time to use it in order to get a token, an access token. Does that by sending a request on /token and passing the authorization code and the code verifier that we generated for the PKCE protocol earlier.

**[17:33](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1053s)** Authorization server will validate the PKCE challenge and the authorization code, and it will then mint a brand-new token. In this case, we are using JSON web tokens in order to return an access token for our client to now use the MCP server.

**[17:52](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1072s)** So the final step is actually to use the MCP server. This is when your MCP client is gonna perform a tool call, for example. We can see it will pass the access token we just issued in the authorization as the bearer value.

**[18:11](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1091s)** Our MCP server will validate this token, check the valid scopes

**[18:16](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1096s)** And it will now perform the token exchange flow in order to change this delegation token for a session token. This means our MCP server now is actually an OAuth client for a new resource server or API, but it's using the exact same authorization server in order to get a token.

**[18:38](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1118s)** So that is the token exchange flow that is defined in RFC 8693. And as we complete the flow, our MCP server can use this new session token in order to perform an API call, by passing the token in the authorization header.

**[18:55](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1135s)** So DCR solves the self-registration, the dynamic registration of the client, so that our user doesn't have to go and pre-register, pre-generate, uh, static credentials and set it on their client.

**[19:07](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1147s)** But it does have its own problems. First, every time a user connects a client to an MCP server, a new registration is created. Registrations are not portable, so using Claude on Windows and then on macOS creates two distinct client registration.

**[19:27](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1167s)** DCR is vulnerable to phishing attacks because it doesn't provide a reliable way to verify client identities. Anyone can post to that endpoint, the /register endpoint, including attackers.

**[19:40](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1180s)** Finally, the server is just trusting whatever metadata the client self-asserts. It means a malicious client can claim to be Claude, and the server has no way to know otherwise.

**[19:54](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1194s)** So the MCP community had to come up with a better way to let clients self-register.

**[20:00](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1200s)** And that is CIMD, the Client ID Metadata Document. Here in this case, we still have an OAuth authorization server in front of our MCP server, but the client owner exposes the client ID on a public URL.

**[20:16](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1216s)** This will let our MCP server fetching the client ID during the authorization. Let's have a look at the diagram.

**[20:24](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1224s)** So phase one is still the discovery. Our client hits the MCP server without a token, gets a 401 response and, uh, the resource metadata URL. It can follow this URL, discover the MCP server, and it will get to discover the authorization server.

**[20:42](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1242s)** But this time, the authorization server isn't mentioning it needs a /register request.

**[20:50](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1250s)** It means the client, the MCP client, can go straight to the authorization phase.

**[20:56](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1256s)** We generate again the PKCE code verifier, and we perform a /authorize request. But this time, our client passes its unique ID, and we can see it here. It's actually a valid URL where the metadata for the client is being exposed.

**[21:14](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1274s)** This lets authorization server fetch this metadata and register a new client with a unique ID that is the URL that is exposed by the client owner

**[21:27](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1287s)** and we can move to the authentication phase.

**[21:32](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1292s)** Again, the authorization server will redirect to the identity provider, wait for a valid login on our user's side, present a consent screen, uh, for the user to grant some scopes, and we are ready to issue the delegation token and the session token for a token used by the MCP server.

**[21:53](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1313s)** So here, CIMD has no growing database of client registration to maintain, proving that you control https://claude.ai is meaningful, unlike proving that you can post on the registration endpoint.

**[22:10](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1330s)** The redirect URIs that are explicitly bound to the client in its metadata document are making it harder for attackers to sneak in malicious callbacks.

**[22:20](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1340s)** And the authorization server can selectively allow or deny clients.

**[22:26](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1346s)** So in summary, DCR is a good start, but it does create problems.

**[22:32](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1352s)** CIMD is a leap forward, and it is the preferred approach since November twenty twenty-five.

**[22:40](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1360s)** But becoming enterprise-grade requires adding other layers of security and confidence. For permissions, OAuth scopes gets you part of the way there, but it's scoped to the session. True enterprise-grade role-based access control means scoping permissions at the individual tool and resource level, not just the session.

**[23:03](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1383s)** Data masking is how you deal with the PII fields such as email, phone, and national insurance numbers. They may need to be masked before the agent sees them because agents should never be exposed to data that they have no business handling.

**[23:22](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1402s)** You will need to log what's happening in each interaction, which agent called which tool with what parameters and what data was returned. For compliance with regulations such as the EU AI Act, regulators will expect this level of transparency and detail for autonomous AI systems.

**[23:43](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1423s)** Finally, you need to be able to observe the full request. This means the client request, validation, tool execution, data retrieval, and the generated response. If you cannot trace what an agent did end-to-end, you cannot govern it.

**[24:01](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1441s)** Tracing for agentic AI follows the same principles as distributed system observability, but applied to autonomous decision-making.

**[24:11](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1451s)** Thanks very much, Jeremy, and thank you all for tuning in to this session. We'd love to know how your journey with productionizing MCP service is going, so please leave us a comment or send us a message.

**[24:23](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1463s)** You know where to find us, and please do check out our MCP server and give us a star. So hopefully we'll see you again soon. Thanks, and bye.

**[24:31](https://www.youtube.com/watch?v=BurJvbqFr4c&t=1471s)** Thank you.
