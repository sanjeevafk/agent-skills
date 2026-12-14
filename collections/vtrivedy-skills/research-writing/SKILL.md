---
name: research-writing
description: Write a technical research post that explains one finding clearly and deeply, in the spirit of Distill and Goodfire research posts. Use when turning experiments, a ledger, or notes into a writeup for human readers.
---

# Research writing

A research post moves one idea from your head into the reader's at the lowest cost to them. You explain once. Every reader pays to understand. Spend your effort so they spend less.

Your default is to report everything you did. Readers want three things: what you learned, why they should believe it, and where it stops being true.

## Before you write

Write these three sentences. If you cannot, the research is not finished. Go back to the `research-depth` skill.

1. The claim, scoped, in words a researcher in a nearby field understands.
2. Why it matters: what someone would build, believe, or test differently.
3. The single strongest piece of evidence. It becomes the first figure.

Then fix the reader. Default: a sharp ML researcher who does not work on your problem, reading for ten minutes, with no access to your code, notebooks, or this session. Write for what they know.

## Structure

- The title states the finding. "Agents overwrite their own edits as context grows", not "Investigating long-horizon agent failures".
- The first paragraph gives the claim, the scope, and the headline number. Background comes later, and only what the reader needs.
- The first figure shows the strongest evidence. A reader who stops there should leave with the right idea.
- Setup gives only what the reader needs to read the evidence: task, model, metric, n. Everything else goes to an appendix.
- Evidence follows the order of the argument. One section per supporting claim from the ledger. Each heading states the claim its section supports.
- Mechanism: why it happens, and the test that rules out the rival explanation.
- Limits: where the result fails, what you did not test, and what could still prove you wrong. Name specifics.
- Close with the one or two questions this result opens. Not a list of ten.

Carry one running example through the whole post. Introduce it early and return to it in every section. A reader who tracks one concrete case can follow the abstraction.

## Go deep, cut wide

- Every paragraph supports the main claim. Deletion test: if the reader would not miss it, delete it.
- Spend words on the hard step. Find where a reader is most likely to get lost and explain it twice: once in words, once with an example or a figure. Move fast through the easy parts.
- No tour of related work. Cite the two or three papers your result builds on or contradicts, at the point where they matter.
- No catalog of everything you tried. Mention a dead end only when the reader would try it too and you can say why it fails.
- Results that do not support the main claim go in a short appendix or nowhere.
- Look for the right abstraction. If an idea takes three paragraphs, look for a name, a diagram, or a notation that makes it one sentence. Define it once and use only that name after.

## Calibrate every claim

Match the words to the ledger:

| Evidence | Phrasing |
|---|---|
| Measured on many samples, spread known | state it plainly, with the number |
| Measured on a small or narrow set | "on these 30 tasks, ..." |
| Supported by a mechanism test | "this suggests", "our working hypothesis is" |
| Anecdotal | "in the traces we read", "we suspect" |

Scope every claim to what you tested: model, size, data, setting. The summary never claims more than the body shows. Report n and spread with every number. Put a raw example next to each aggregate.

## Sentences

- Use "we" and the past tense for what you did. Use the present tense for what is true. "We removed stale tool outputs. The failure rate fell from 40% to 12%."
- Show the reasoning: what you expected, what you saw, what that rules out. This is how the reader learns to trust you.
- Give the number, not the adjective. "3.2x faster over 500 runs", not "significantly faster".
- One name per thing. Never swap in a synonym for variety.
- One idea per sentence. Vary sentence length.
- Plain words: "use", not "leverage". Skip "delve", "crucial", "landscape", "novel", "robust", "comprehensive", "it is worth noting".
- No em dashes. No "not just X, but Y". No forced groups of three. No final paragraph that repeats the introduction.
- If the `unslop` skill is installed, run it on the draft.

## Revise in three passes

1. Argument. Read only the title, headings, and figure captions. They should state the whole argument in order. Fix structure here before touching prose.
2. Cold read. Give a fresh agent only the post. Ask for the main claim, the evidence, and the biggest weakness. If its answers differ from your three sentences, the post is unclear. Fix it and repeat.
3. Cut. Remove a fifth of the words. Then check every number in the text against the ledger.

## Example opening

Numbers are illustrative.

Before: "Large language model agents have become increasingly capable across a wide range of tasks. However, long-horizon tasks remain challenging. In this post, we explore several factors that may contribute to these failures, including context length, tool design, and model choice."

After: "Our coding agent fails 40% of tasks longer than 50 steps. In most failed traces, it re-opens a file it already edited and overwrites its own change. Removing stale tool outputs from context cuts failures to 12% on the same tasks. We show why this happens and where the fix stops working."

The first version promises breadth. The second states a finding, its evidence, and the depth the post will go to.

For figures, use the `research-figures` skill.
