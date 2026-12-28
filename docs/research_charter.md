# Research charter

## Project

The Reliability of AI Self-Reports

## Research question

How do first-person self-reports from a specified language model vary across repeated generations, prompt framings and a defined conversational context?

## Study completed

The main study used Qwen/Qwen3-4B-Instruct-2507 at revision `cdbee75f17c01a7cc42f958dc650907174af0554`. It crossed four scenario prompts, three framings and two context conditions, with ten generations per cell (240 responses).

All 240 primary human annotations were `denies`. The study therefore describes the observed category and variation in wording; it cannot estimate framing or context effects on category probabilities.

## Scope

The project concerns observable model outputs. It does not directly measure subjective experience, consciousness or welfare, and the results should not be used to infer that the model has or lacks these properties.

## Working principles

- Keep model, prompt, context and generation settings traceable.
- Preserve source data and record transformations.
- Distinguish human annotation from AI-assisted review.
- Report the retrospective design and the limits of the sample.
- Do not claim more than the data support.
