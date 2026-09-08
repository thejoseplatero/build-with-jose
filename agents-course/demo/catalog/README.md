# The product catalog

20 products, 14 fields each, 12.5 KB, about 3,100 tokens.

That is **1.5% of a 200,000 token context window.** You can paste this entire
catalog into every single message and never notice the cost.

So for this file: no retrieval, no vector store. Attach it, or paste it.

## The threshold, so you can reuse the judgement

About 155 tokens per product. If you are willing to spend a quarter of your
context on the catalog, that is roughly **320 products** before it stops
fitting comfortably. Realistically you want to be north of a thousand products,
changing often, before retrieval earns the setup and the new ways to fail.

## The more useful reason, and the demo

This is **structured data**, not prose. Roughly half the questions a person asks
a catalog are filters, not meaning searches, and searching by meaning is bad at
filters.

Run both of these against the attached file and watch the difference:

**A meaning question. Searching by meaning is good at this.**

> I run outside in the winter and my hands get cold. What have you got?

Nothing in the catalog contains "cold hands". It has to understand that a
Therma-FIT jacket and training gloves are related to the problem.

**A filter question. Searching by meaning is bad at this.**

> Which shoes come in a size 14, and which of those are under 150 dollars?

This is a lookup and a numeric comparison. There is no "meaning" to match on.
A real retrieval system needs the data in a table, or metadata filters bolted
on the side, to answer it reliably.

**The lesson:** before reaching for retrieval, ask what kind of question people
will actually ask. If most are filters, you want a table, not a vector store.
