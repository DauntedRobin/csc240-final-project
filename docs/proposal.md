# Recommendation: Python for Ticket Sales Under Load

Dec 10, 2026 · Michael Thill · CSC 240

Scenario 3, Ticket Sales Under Load. A theater sells limited seats online, and many people buy at once. A seat sold twice means refunds and angry customers. My recommendation: build it in Python, with a lock around every “check seats and sell” step.

**Why Python.** I compared Rust, Lua and Python. From my reading, Rust is the safest because its compiler blocks unsafe sharing between threads, but it’s the hardest to learn. Lua has no real threads built in. Python has threads, a lock and a precise stopwatch built in, and it reads a lot like Java. It was also the one I was most curious about.

**Python in short.** A general-purpose, easy-to-read language: no type declarations, no braces or semicolons (indentation marks the blocks), and you run files with python3.

**What I tested.** Two experiments, 100 runs each: 1,000 buyers going after 100 seats at once, with and without a lock; and three sample rushes, including mixed 1 to 4 seat orders, with totals checked and each rush timed.

**What I learned.** In 400 rushes with the lock (100 in Test 1, 300 in Test 2), nothing oversold, every order was all-or-nothing, and a 1,000-buyer rush took about a tenth of a second, though run times varied a lot. Without the lock and with a 1 ms pause (like waiting on a payment), every run oversold, up to 467 tickets for 100 seats. The surprises: with no lock and no pause, all 100 runs looked fine, so passing tests don’t prove code is safe, and my sold-plus-remaining check still added up when it oversold. Not tested: real payments, a database, bigger rushes, or real Rust and Lua code.

**Recommendation.** Use Python over something more familiar like Java. A Java team could pick it up quickly, and it got me to a tested version fast. For the hardest need, never overselling, Rust is safer on paper and Lua doesn’t fit, but Python handles it with a lock and my tests back that up. I’m very sure it stays correct, less sure about speed at real scale. Risks: a forgotten lock fails silently, and Python’s threads take turns (the GIL), so huge rushes may be slow. Next: test bigger rushes and the build without the GIL, and take payment outside the lock.

**What it was like.** I liked it. The hardest part was threading: before this, all my code ran one step at a time in loops. Getting used to no braces or semicolons took a while too, and my first run failed because of a space in a folder name. Fun fact: Python is named after Monty Python, not the snake.
