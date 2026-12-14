---
name: research-figures
description: Design figures, charts, and diagrams for a research post so each one makes one claim a reader can see at a glance. Use when adding any plot, diagram, or interactive visual to a research writeup.
---

# Research figures

A figure is an argument the reader checks with their eyes. Each figure carries one claim.

## Write the takeaway first

Before you make a figure, write its caption title as a full sentence that says what the reader should see: "Failures grow with context length and drop when stale outputs are removed." If you cannot write that sentence, the post does not need the figure.

The caption body says what is plotted, the n, and what the error bars mean. The figure and caption must make sense without the body text.

## Pick the form from the claim

| Claim | Form |
|---|---|
| A beats B | dot or bar plot with intervals, sorted, key pair adjacent |
| X changes with Y | line plot, Y on the x-axis |
| An intervention works | paired before and after plot on the same items |
| How it works | mechanism diagram, few boxes, arrows labeled with what flows |
| What it looks like | real, unedited examples: inputs, outputs, traces, images |
| How values spread | histogram or strip plot, never a mean alone |

Pair each aggregate with a raw example. A bar chart says how often. One real trace says what it means.

## Make the claim visible

- Highlight the comparison that carries the claim. Gray out the rest.
- Label lines and points directly instead of using a legend.
- Show uncertainty with intervals or individual seeds. State n.
- Put compared things on the same axes, in the same panel, at the same scale.
- Label axes with units. No 3D, no decorative color, no gridline clutter.
- Give each concept one color across every figure in the post. If "with fix" is blue in figure 2, it is blue in figure 5.
- Use a colorblind-safe palette and never encode meaning by color alone.

## The first figure

The first figure carries the post. A reader who sees only the title and this figure should get the main claim. Spend the most effort here. It is often a simplified version of a detailed figure that appears later.

## Diagrams

Draw a diagram when the reader must hold a structure in mind: a pipeline, a mechanism, a model component. Use the same names the text uses. Show the running example passing through it when you can. Delete every box the argument does not use.

## Interactive figures

Make a figure interactive only when the reader needs to explore a dimension you cannot fix in advance, such as a parameter sweep or a set of examples to browse. Set the default view to the one that shows the claim. A static figure that makes the point beats an interactive one that makes the reader hunt.

## Check before you ship

Render every figure and look at the image yourself. Then:

- Squint test. Blur your eyes. The difference that matters should still stand out.
- Standalone test. Give a fresh agent only the image and caption and ask what it shows. Compare its answer with your takeaway sentence.
- Every number in the figure matches the ledger and the text.
- Text stays readable at the size the reader will see it, phone included.

If the `dataviz` skill is installed, follow it for palette and mark specs.
