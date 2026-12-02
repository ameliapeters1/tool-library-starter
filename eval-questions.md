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

### Day 4 — tool-augmented

### Day 5 — hardened
