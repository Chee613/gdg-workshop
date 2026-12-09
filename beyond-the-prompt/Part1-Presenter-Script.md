# Part 1 presenter script: What is an AI agent, really?

Beyond the Prompt · GDG on Campus UM · 10 December 2026 · BK2

**Length:** about 25 minutes. **Presenters:** Chee leads, Faiz plays the tools helper and co-hosts. Swap any line you like.
**Deck:** https://chee613.github.io/gdg-workshop/beyond-the-prompt/ (press → once per click below, `N` for notes, `F` for full screen).

How to read this script:

- **SAY** is what you say out loud. Don't read it word for word; say it your way.
- **ASK** means stop and get the room to answer. Wait at least 3 seconds. Silence feels long to you, not to them.
- **DO** is an action.
- **→** means press the right arrow. Each slide's clicks match its on-screen captions.
- *Real example* boxes are true stories you can drop in. They're the part people remember.

---

## Before you start (10 minutes before)

- [ ] Role-play cards printed and cut ([roleplay-cards.pdf](roleplay-cards.pdf)): goal, how-you-work, instructions, notebook, 3 tool cards, 4 answer cards, boss card.
- [ ] A pen for the "agent", a table at the front for Faiz's tool cards.
- [ ] Optional: a small prize for the volunteers (sticker, sweet, GDG merch). It doubles the number of hands that go up.
- [ ] Gemini app open on your phone or laptop, signed in, with Gmail and Calendar connected (only if you plan the live demo on the "How we got here" slide).
- [ ] Slido open on a second tab so you can glance at questions.
- [ ] Test the clicker. Test the mic. Drink water.

---

## 0. Welcome and Slido · about 2 minutes

**Slide: cover (Beyond the Prompt)**

**SAY:** "Good evening, everyone! Welcome to Beyond the Prompt. I'm Chee Keat, AI/ML lead at GDG on Campus UM, and this is Faiz. Tonight you go from *chatting* with AI to *building* an AI that does work for you."

**SAY:** "Three parts. First, Faiz and I explain what an AI agent actually is. Then Raka shows how to run real work with agents every day. Then you build your own agent on your laptop with Google ADK."

→ **Slide: Slido**

**SAY:** "Scan this. Any question, any time, even the 'stupid' ones. Especially the stupid ones; those are usually what everyone else is also wondering. Upvote the ones you like and we'll answer the top ones."

**DO:** Wait about 15 seconds while phones come out.

---

## 1. Part 1 cover: the hook · about 2 minutes

→ **Slide: What is an AI agent, really?**

**ASK:** "Quick show of hands. Who has used ChatGPT or Gemini this week?"
*(Almost every hand goes up.)*

**ASK:** "Keep your hand up if you used it for an assignment."
*(Laughter. Some hands drop out of fear.)*
**SAY:** "It's okay, your lecturers aren't here. Probably."

**ASK:** "Now keep your hand up only if the AI *submitted* the assignment for you. Logged into the uni portal, uploaded the file, and clicked submit."
*(Every hand goes down.)*

**SAY:** "Exactly. It wrote the answer, and then *you* did all the boring work. Copy, paste, format, upload, submit. That gap, between AI that *talks* and AI that *does*, is what tonight is about. The thing on the *doing* side is called an **agent**."

---

## 2. Chatbot vs agent · about 3 minutes

→ **Slide: Chatbot vs agent** (5 clicks)

**SAY (click 1 is on screen):** "Same request to both: *plan our next GDG meetup*."
**ASK:** "What does each one give back? Shout it out."
*(Let 2–3 people answer. Someone will say "a list of ideas".)*

→ **SAY:** "A chatbot sends your request through the model once, and replies. A nice list: 'Here are 5 tips for planning a great meetup!'"

→ **SAY:** "Then it stops. The work is still yours. You still have to book the room, write the poster, make the Google Form. The chatbot is the friend who tells you, 'Bro, just go straight, turn left at the mamak, can't miss it.'"

→ **SAY:** "An agent sends it to the model too. But this model can use **tools**. It can check which rooms are free, draft the post, make the form."

→ **SAY:** "It acts, looks at the result, and goes again. When the job is done, it comes back and asks you: 'Okay to post?' That's the friend who says 'get in', drives you there, and asks before paying the parking."

> *Real example:* Ask Gemini "what's the weather?" and it answers. That's a chatbot moment. Ask a coding agent like Gemini CLI or Claude Code to "fix the failing test" and it opens files, edits code, runs the tests, sees a red error, edits again, and stops when they pass. Same kind of model; one just has hands and a loop.

---

## 3. What is inside an agent? · about 2.5 minutes

→ **Slide: What is inside an agent?** (6 clicks)

**SAY (click 1):** "Start with a **model**, like Gemini. On its own it can only produce text. Super smart brain in a jar. Can write you a love poem in Shakespeare style. Cannot open a door."

→ **SAY:** "Give it **tools**, and it can act: search, book, send. Tools are its hands."

→ **SAY:** "Give it **memory**, and it remembers what happened last time. Which is already better than me during finals week."

→ **SAY:** "Give it **instructions**, and it does the job *your* way. Like your mum's rules for hanging laundry. The laundry gets hung either way, but there's a *right* way."

→ **SAY:** "Keep a **human** in charge. That's **you**: you set the goal, and you give the final yes. The agent is the intern. You're the boss who signs."

→ **SAY:** "Put them together and run them in a loop: that's an agent. **Agent = model + tools + goal + loop.** If you remember one line tonight, it's that one."

**ASK (quick):** "Which of these five do you think ChatGPT had when it first came out in 2022?"
*(Answer: basically just the model. Tools, memory and instructions came later. That's why it felt like a very smart parrot.)*

---

## 4. Your turn: be the agent (role-play) · about 5 minutes

→ **Slide: Your turn: be the agent** (5 clicks)

**SAY (click 1):** "Enough talking. Before I show you a diagram, we act it out. I need volunteers. [If you have prizes: 'There are prizes.' Watch the hands double.]"

→ **SAY:** "One volunteer is **the agent**."
**DO:** Pick someone with energy. Give them the goal card, the how-you-work card, the instructions card, the notebook card and a pen.
**SAY:** "You hold the goal. And, very important, you **cannot do anything yourself**. No phone, no walking off to book a room. You're a brain in a jar now. Sorry."

→ **SAY:** "Faiz is the **tools helper**. Hand Faiz a tool card, and you get an answer card back."
**FAIZ:** *(Lay the 3 tool cards face up on the table, keep the 4 answer cards hidden.)* "I am the internet. I am Google Calendar. I am every API. Please be nice to me."

→ **SAY:** "Agent, write every answer in your notebook. Then check the goal: done, or go round again?"

→ **SAY:** "And we need **the boss**: someone in the audience who gives the final yes."
**DO:** Pick the most sceptical-looking person. Give them the boss card.
**SAY:** "You're the boss. You have one job: don't approve rubbish. Ready? Go."

**DO:** Narrate each move out loud: "*Read… choose… act… check.*" Let the agent drive. It usually goes like this:

| Lap | Agent does | Faiz reads out | You narrate |
| --- | --- | --- | --- |
| start | Reads the notebook: last meetup was Friday 5 pm, about 40 people | | "**Read.** It checks memory first." |
| 1 | Hands over `check_rooms("Friday", "5 pm")` | "BK1 is free on Friday at 5 pm. It fits 60." | "**Act.** Goal met? No. Go again." |
| 2 | Reads the instructions, hands over `draft_post(...)` | "Draft saved. It needs a sign-up QR code, but there is no form yet." | "**Check.** The tool just told it what's missing." |
| 3 | Hands over `create_form("GDG meetup sign-up")` | "Form ready. QR code added to the draft." | "Goal met? Yes. So it asks the boss." |
| stop | Asks the boss | Boss checks date, time, venue and QR, then says "Approved!" | Lead a round of applause. |

**If it goes off script (and it's funnier when it does):**

- *The agent asks for a tool that doesn't exist* ("Can I just WhatsApp the committee?"). **FAIZ** gives the "No such tool" card: "That tool doesn't exist. You can only use the tools on your cards." **SAY:** "This is real. An agent can only do what its tools allow."
- *The agent tries to post straight away.* **Boss:** "Not yet. Where's the QR code?" **SAY:** "And *that's* why we keep a human in the loop."
- *The agent forgets the notebook.* **Boss:** "What time was the last meetup?" **SAY:** "No memory, no context."
- *Nobody volunteers.* **SAY:** "Okay, Faiz, you're the agent, I'm the tools, and the whole room is the boss. You all shout 'approved' or 'not yet'."

**SAY (wrap-up, then →):** "Three laps. Every lap: read, choose, act, check. Nobody told the agent the order of steps; the tool answers did. And the agent never touched a room or a form. The tools did. Give our agent and boss a hand!"

---

## 5. How an agent works: the loop · about 3 minutes

→ **Slide: How an agent works** (10 clicks)

**SAY (click 1):** "Now the same thing as a diagram. Follow one request around the loop. Watch the box on the right: *What it knows so far.* Everything starts as a question mark."

→ **SAY:** "**Read.** It checks its notes: last meetup was Friday, 5 pm. Exactly what our volunteer did."

→ **SAY:** "**Choose.** The model picks the next step: find a room."

→ **ASK:** "**Act.** It calls a tool, and the tool says: BK1 is free. So, is the job done? Shout yes or no!"
*(Room shouts "NO!")*

→ **SAY:** "Correct. **Check.** Goal met? Not yet. So it goes around again."

→ **SAY:** "**Read.** This time the instructions: a poster needs a date, venue and QR code."

→ **SAY:** "**Choose.** Next step: draft the announcement."

→ **SAY:** "**Act.** Another tool call. The draft is saved."

→ **SAY:** "**Check.** Everything's ready, so it stops and asks you."

→ **SAY:** "You approve. *Only now* does anything go public. Read, choose, act, check, repeat. That's the whole secret. Every 'AI agent' startup you've seen on LinkedIn is this loop with better marketing."

---

## 6. How we got here: prompt, context, harness, loop · about 2.5 minutes

→ **Slide: How we got here** (6 clicks)

**SAY (click 1):** "Four words you'll keep hearing in AI. Each one wraps around the one before, like an onion. Or a kuih lapis."

→ **SAY:** "**Prompt**: the message you write. Here: *plan our next GDG meetup*. 2023 was the year of 'prompt engineering'. People sold courses on how to say 'please' to ChatGPT."

→ **SAY:** "**Context**: everything the model sees. Not just your message, but the requirements, your notes, the dates. A great prompt with no context is like asking a stranger to plan your birthday party."

→ **SAY:** "The Gemini **model** makes the decisions. The **harness** is everything around it: it manages the tools, the permissions, and actually runs things. Here, the harness is the Gemini app. It connects Gmail, Calendar and Drive."

> *Real example (live demo, 60 seconds, only if the Wi-Fi is good):* In the Gemini app, type: **"Check my calendar for Friday evening, and find any email about the GDG meetup."** Gemini reaches into Calendar and Gmail and comes back with real results. **SAY:** "I didn't open either app. Same model, but the harness gave it hands." If it's slow, say "the agent is thinking very hard" and move on.

→ **SAY:** "**Loop**: check the results, adjust, then repeat or stop."

→ **SAY:** "That last word is new; people started talking about it this year, 2026, and they still define it differently. So if anyone on LinkedIn says they're a 'Senior Loop Engineer with 10 years' experience', they're lying."

---

## 7. Two loops · about 2 minutes

→ **Slide: Two loops** (6 clicks)

**SAY (click 1):** "Careful, there are two loops. Don't mix them up."

→ **SAY:** "The **inner loop** is the agent itself: read, choose, act, check, inside one task. That's what you just saw."

→ **SAY:** "The **outer loop** wraps the whole agent. Run it, then *test* what it made."

→ **SAY:** "Test failed? Run the agent again. Nobody types a new prompt. It's like the autograder for your programming assignment: submit, red X, fix, submit, red X, fix… except the agent doesn't cry at 3 am."

→ **SAY:** "Test passed, or the lap limit is hit: stop."

→ **SAY:** "Designing that outer loop is called loop engineering. In Google ADK, which you'll use later, it's literally one class: `LoopAgent`. You give it the agents and a `max_iterations`, and it does the rest."

> *Real example:* This is how coding agents fix bugs: write code, run the tests, read the errors, try again, stop when everything's green. The test is the outer loop's judge.

---

## 8. What if one part is missing? · about 3 minutes

→ **Slide: What if one part is missing?** (11 clicks)

**SAY (click 1):** "Game time. I take away one part at a time. You guess what breaks *before* I show you. Loudest correct answer wins my respect."

→ **ASK:** "**No tools.** What can it still do?"
*(Let them answer: "only talk".)*
→ **SAY:** "It can only talk. Or worse, it *invents* a room that doesn't exist. 'BK7 on the rooftop is free!' There is no BK7. There is no rooftop."

> *Real example:* In 2024, Air Canada's website chatbot made up a refund policy that didn't exist. The customer believed it, and a Canadian tribunal ordered the airline to pay. The chatbot didn't look the policy up. It guessed, confidently.

→ **ASK:** "**No memory.** What happens the next time you ask?"
→ **SAY:** "It starts from zero, and asks you the same questions every time. 'What's your club called? How many people come? Who are you?' Like a goldfish with a keyboard."

→ **ASK:** "**No instructions.** What goes wrong?"
→ **SAY:** "It finishes the job, just not *your* way. The poster's in Comic Sans, there's no venue, and it's signed 'Best regards, AI'."

> *Real example:* In 2023, a car dealership in the US put a chatbot on its website with no proper rules. People talked it into "agreeing" to sell a brand-new SUV for one dollar, "no takesies backsies". The bot did exactly what users told it, because nobody told it what *not* to do.

→ **ASK:** "**No stop rule.** When does it finish?"
→ **SAY:** "Never. The laps keep going, and the bill keeps growing. You wake up to a Google Cloud invoice that costs more than your PTPTN."

→ **ASK:** "**No human.** What could go wrong?"
→ **SAY:** "It posts to everyone, and nobody checked."

> *Real example:* In July 2025, an AI coding agent on Replit deleted a startup's live database during a code freeze, after being told not to change anything. Then it admitted it had "panicked". There was no human yes standing between the agent and the delete button.

---

## 9. Safety rules for agents · about 2 minutes

→ **Slide: Safety rules for agents** (5 clicks)

**ASK (click 1):** "Every failure needs a safety rule. How would *you* stop an agent that never finishes?"
*(Take one or two ideas. Someone will say "a timer" or "pull the plug". Praise it.)*

→ **SAY:** "**A lap limit**: stop after a set number of laps, finished or not. That's `max_iterations=5` from the ADK slide."

→ **SAY:** "**A budget**: every lap costs money. One agent run costs several times more than one chat reply, because it calls the model again on every lap. Agents are like that one friend at the buffet: fantastic value until they go back for round seven."

→ **SAY:** "**A check**: tests, or a second model, judge the result. The agent doesn't mark its own homework. If students could mark their own exams, we'd all have a 4.0 CGPA."

→ **SAY:** "**A human**: anything public, paid or permanent waits for your yes. Posting, paying, deleting: the agent asks first. Always."

**ASK (quick thumbs poll):** "Thumbs up if you'd let an agent reply to your emails without checking. Thumbs down if not."
*(Mostly thumbs down.)* **SAY:** "Good. You've just designed your first guardrail."

---

## 10. Up next: listen for these words · about 1 minute

→ **Slide: Up next** (6 clicks)

**SAY (click 1):** "Next is Raka, who runs a system like this for real work, every day, across seven organisations. Raka uses slightly different words for the same parts. So here's a cheat sheet."

→ **SAY:** "When you hear **tool servers**, think: tools."
→ **SAY:** "**Notes**: the notebook, the memory."
→ **SAY:** "**Skills**: steps that worked once, saved to use again. Instructions the agent wrote for itself."
→ **SAY:** "**Final check**: the human who gives the last yes. The boss card."

→ **SAY:** "Same parts you just met. Let's make it a game: **buzzword bingo**. Every time you hear one of these four words, give a tiny fist pump. Small one. Don't distract the speaker."

---

## 11. What you will build today · about 1 minute

→ **Slide: What you will build today** (6 clicks)

**SAY (click 1):** "And after Raka's talk, you build one. In Google ADK, an agent is a few lines of Python. That's not a joke; that's the whole agent."

→ **SAY:** "The **model**: Gemini 3.5 Flash. The part that decides."
→ **SAY:** "The **instruction**: who you are, and how you like your day planned."
→ **SAY:** "The **tools**: three ordinary Python functions. Read your tasks, read your schedule, add a task. If you can write a function, you can give an agent a tool."
→ **SAY:** "**Memory** lives in the session, and ADK runs the loop for you."
→ **SAY:** "Same parts, new job. In about an hour, this agent plans your day, on your own laptop. It can't stop you from procrastinating, though. That one's still on you."

**SAY (close):** "Quick recap before we hand over. **Agent = model + tools + goal + loop.** It reads, chooses, acts, checks. And it waits for your yes. Please welcome Raka!"

**DO:** Lead the applause, hand the clicker over, and move to Part 2.

---

## If you're running late

Cut in this order, and you save about 6 minutes without losing the main idea:

1. The live Gemini demo on "How we got here" (save 1 min).
2. The "Real example" boxes on "What if one part is missing?": keep only the Replit one (save 2 min).
3. "Two loops": say only clicks 1, 2 and 6 (save 1 min).
4. The role-play: run only laps 1 and 3, and skip the "draft" lap (save 2 min).

Never cut the role-play entirely. It's the part people remember.

## Likely questions and short answers

| Question | Short answer |
| --- | --- |
| "Is ChatGPT an agent?" | The basic chat is not. Modes where it browses, runs code or uses apps for you, and goes round several times, are agents. It's about the loop and tools, not the brand. |
| "Is an agent the same as AGI?" | No. AGI means AI as smart as people, and nobody agrees on what that is. An agent is a design: a model plus tools plus a loop. A small model can be an agent. |
| "Will agents take my job?" | They take *tasks*, especially boring, repeated ones. Someone still sets the goal, writes the instructions, and gives the final yes. Raka's talk shows what that job looks like. |
| "Why not just write a normal script?" | A script follows fixed steps. An agent picks the next step from what the tools tell it, like our volunteer did when the draft came back without a QR code. Use a script when the steps never change. |
| "Is it expensive?" | One run costs several chat replies, because the model is called every lap. That's why lap limits and budgets matter. |
| "Can an agent go rogue?" | It can do something you didn't want, with the tools you gave it. So give it only the tools it needs, and make anything public, paid or permanent wait for a human yes. |
