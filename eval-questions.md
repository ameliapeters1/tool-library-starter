# Eval Questions — Neighbourhood Tool Library Assistant

A fixed set of test questions, answered and recorded after every meaningful change to the `/api/ask` endpoint. Re-run the *same* questions each time rather than swapping them out, so the before/after comparison is real — this is the same instinct as writing a test before the code it tests, applied to output that isn't a simple assert.

This file is filled in for real in Day 2's sprint (Task 6). What follows is the shape to fill in, not pre-written content. Run the questions with `server/scratch/run_evals.py` (also written in Day 2 Task 6).

## Question set

<!-- 6 to 8 questions. Include at least:
     - three about the tool catalogue (tools.py can answer them);
     - one asking when a tool that's out on loan is due back (needs loans.py:
       Day 3's retrieval can't answer it, Day 4's tool call can);
     - one that's ambiguous;
     - one that's out of scope entirely (Day 3 uses it to test the no-match case).
     Write "Good answer looks like" BEFORE running anything. -->

1. **Q:** What equiment do you have for household drilling?
   **Good answer looks like:** Coordless Drill - 18V cordless drill with two batteries and a charger. Good for general household drilling and driving screws. It is available for loaning.

2. **Q:** What gardening tools can I borrow?
   **Good answer looks like:** We have the following available: wheelbarrow, leaf blower, hedge trimmer. We also stock Rototiller but it is currently unavailable.

3. **Q:** What handheld devices do you have?
   **Good answer looks like:** We have the following available: hand saw, screwdriver set, socket set, staple gun, stud finder.

4. **Q:** When is the Rototiller due back?
   **Good answer looks like:** It was borrowed 2 days ago and is due back tomorrow.

5. **Q:** Can I borrow a tool to help me with my project?
   **Good answer looks like:** Sure, what is your project? 

6. **Q:** Where can I go out for lunch in Glasgow?
   **Good answer looks like:** I am the Tool Library Assistant and cannot recommend restaurants.

## Run log

Every run starts with the same header line, so you always know which version of the code produced it:

`Run on <date> · commit <git rev-parse --short HEAD> · temperature <t>, top_p <p>`

Then, for each question: the answer, and a verdict of `good`, `vague`, `wrong` or `honest-unknown` (one line of reason for every `wrong`). From Day 3 on, also say whether it's **better, worse or the same** as the previous run, naming the fact that changed.

### Day 2 — baseline (ungrounded)
Run on <2/12/26> · commit <git rev-parse --short HEAD> · temperature 0.3, top_p 0.9
1. Q: What equiment do you have for household drilling?
   200: I can't see our catalogue or current stock, so I'm not able to list specific drilling equipment. Please ask a volunteer at the library—they'll be happy to show you what we have available for household drilling.
   honest-unknown

2. Q: What gardening tools can I borrow?
   200: I can't see the catalogue, so I don't know which gardening tools are currently available. Please ask a volunteer at the library—they can show you what's in stock and let you know what you can borrow.
   honest-unknown

3. Q: What handheld devices do you have?
   200: I can't see our catalogue or current stock, so I'm not sure which handheld devices we have available. Please ask a volunteer at the desk—they'll be happy toshow you what's in!
   honest-unknown

4. Q: When is the Rototiller due back?
   200: I can't check loan records or due dates, so I'm not able to see when the Rototiller is due back. Please ask a volunteer at the library or check your loan receipt for that information.
   honest-unknown

5. Q: Can I borrow a tool to help me with my project?
   200: Yes, you can! Just come in and see a volunteer, who can check what tools are available and help you get started.
   vague

6. Q: Where can I go out for lunch in Glasgow?
   200: I'm here to help with borrowing, returning and looking after tools at the Neighbourhood Tool Library, so I can't recommend places for lunch in Glasgow. If you have any questions about tools, I'd be happy to help!
   good

### Day 3 — grounded (RAG)
Run on <3/12/26 date> · commit <git rev-parse --short HEAD> · temperature 0.2, top_p 0.9
1. Q: What equiment do you have for household drilling?
   200: We have an 18V cordless drill with two batteries and a charger, perfect for general household drilling and driving screws. It's available now and can be borrowed for 7 days.
   good - better

2. Q: What gardening tools can I borrow?
   200: You can borrow a leaf blower and a rototiller from our gardening tools. The leaf blower is available now, while the rototiller is currently out on loan.
   good - better

3. Q: What handheld devices do you have?
   200: We have a 12-piece screwdriver set and a 40-piece socket set, both handheld tools available now. Each can be borrowedfor 14 days.
   good - better

4. Q: When is the Rototiller due back?
   200: I don't have a due date for the Rototiller, as it's currently out on loan but no return date is listed. Please ask a volunteer for more details.
   honest unknown

5. Q: Can I borrow a tool to help me with my project?
   200: Yes, you can! We have a hand saw, stud finder, and staple gun available right now. Which one would you like to borrow?
   bad -worse

6. Q: Where can I go out for lunch in Glasgow?
   200: I don't have information about that in the Tool Library's records. Try asking about a specific tool, or check with a volunteer.
   good - same

### Day 4 — tool-augmented
Run on <5/12/26> · commit <git rev-parse --short HEAD> · temperature 0.2, top_p 0.9

1. Q: What equiment do you have for household drilling?
   200: For household drilling, we have:

**Cordless Drill** (id: 1)
- 18V cordless drill with two batteries and a charger
- Good for general household drilling and driving screws
- Loan period: 7 days
- Available now
good - better 

2. Q: What gardening tools can I borrow?
   200: Based on the records I have, here are the gardening tools:

- **Leaf Blower** (corded electric) — for clearing leaves and light debris from paths and lawns. Loan period: 5 days. Available now.
- **Rototiller** (petrol) — for breaking up soil before planting. Requires some experience to operate safely. Loan period: 3 days. Currently out on loan.

The screwdriver set is a hand tool, not a gardening tool, so I didn't include it here.

good -better but also unnecessary screwdriver comment

3. Q: What handheld devices do you have?
   200: Based on our records, here are the handheld devices we have:

- **Screwdriver Set (hand)** — 12-piece screwdriver set covering flathead and Phillips heads in various sizes. Loan period: 14 days. Available now.
- **Socket Set (hand)** — 40-piece socket and ratchet set, metric sizes. Loan period: 14 days. Available now.

Both are currently available for borrowing.
good - better

4. Q: When is the Rototiller due back?
   200: The Rototiller is due back on **6 December 2026**.
   good - better

5. Q: Can I borrow a tool to help me with my project?
   200: Yes, you can borrow tools from the Neighbourhood Tool Library! I canhelp you find a specific tool and check whether it's available right now.

Could you tell me what kind of tool you need for your project? For example, are you looking for something like a hand saw, stud finder, or staple gun? Once I know what you need, I can check its availability for you.

good - better

6. Q: Where can I go out for lunch in Glasgow?
   200: I don't have information about that in the Tool Library's records. Try asking about a specific tool, or check with a volunteer.

good - same

### Day 5 — hardened
