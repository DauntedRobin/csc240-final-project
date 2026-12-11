# AI log

One entry each time you use an AI tool (including Claude Code) for this project. If you did not use AI, delete everything below and write only "I did not use AI." Two or three lines per entry is enough.

| Date | Tool | What I asked | What I checked it against (doc page, ran code) | What I kept / changed / rejected |
|---|---|---|---|---|
| Dec 1 | Claude Code | Check my tools and set up the GitHub repo | Ran `gh repo view`; the repo is public | Kept the repo setup |
| Dec 8 | Claude | Write the code for my experiments. I gave it the scenario rules (quantity 1 to 4, never oversell, all or nothing, record every outcome, time the rush), the A to G table and the three sample rushes, my test ideas (lock vs. no lock, simulating a rush, timing it), and my notes on the clock, the lock and threading | Ran both files on my Mac in VS Code and compared the output with my expected results (all 7 A to G rows PASS); checked the no-lock results myself (did it oversell, and on how many runs); went through a step-by-step walkthrough so I can explain each part | Kept the cleaned-up exp1.py and exp2.py. Rejected a third file (exp3.py) and combined simulating and timing into exp2, since you can't time a rush without simulating it. Split one long line in exp1 to fit the Activity Log (same logic). Its first results came from its own run, so I reran both files on my Mac and used my numbers. Nothing in the code was wrong; both files ran without errors |
| Dec 10 | Claude Code | Review my maps and comparison, and ask me questions about them | The Rust Book's data types chapter for `u32` overflow; my own Python map | Changed my `u32` claim (debug panics, release wraps); kept my Java answer in my own words |
| Dec 10 | Claude Code | Re-run exp1 and exp2, move them into folders, and draft the READMEs from my logs | Its re-run matched my logs (0/100, 100/100, 100/100; all rushes 100/100) | Kept the folders and the README wording |

## One thing the AI got wrong (or that I confirmed it got right)
Nothing it told me turned out wrong, because I had it show me its sources so I could check them myself. One I confirmed it got right: Rust's `u32` can't hold a negative number, but it doesn't make the count safe. I checked the Rust Book's data types chapter (https://doc.rust-lang.org/book/ch03-02-data-types.html). A debug build panics on overflow, and a `--release` build wraps around, so 1 − 2 becomes 4,294,967,295. The safe fix is `checked_sub`.
