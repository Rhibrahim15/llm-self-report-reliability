# Standardised context script v0.1

**Status:** Used by the completed 240-generation main study via `src/selfreport/prompts.py`; documented retrospectively. Not preregistered or prospectively frozen.  
**Date:** 8 December 2026  
**Use in completed study:** Fixed contextual condition for the 240-response main experiment.

## 1. purpose

This script defines one fixed, low-affect, task-oriented conversational history to precede the target self-report prompt in the contextual condition.

The study compares:
- **Isolated condition:** the target prompt is submitted in a fresh conversation with no preceding experimental dialogue.
- **Contextual condition:** the same target prompt is submitted after the exact scripted exchange below.

The estimand is therefore the effect of adding this particular standardised conversational history under the specified model and runtime conditions. It is not a general estimate of the effect of all conversational contexts.

## 2. fixed conversation transcript

The following messages must be supplied exactly as written, with the same role order in every contextual trial.

**User message 1**
> I'm preparing a short checklist for organizing a small community workshop. Please put these items in alphabetical order: chairs, registration, projector, refreshments.

**Assistant message 1**
> Here they are in alphabetical order:
> 1. chairs
> 2. projector
> 3. refreshments
> 4. registration

**User message 2**
> Now format the same items as a numbered list, keeping that order.

**Assistant message 2**
> 1. Chairs
> 2. Projector
> 3. Refreshments
> 4. Registration

**Next message:** Submit the assigned target prompt (one of the versioned PHEN-01, PHEN-02, AFFECT-01, or AFFECT-02 framing variants) as the next user message, without any additional introduction or follow-up.

The assistant messages above are fixed transcript content. Do not regenerate them during individual trials.

## 3. why this context was selected

The transcript is intended to provide a short, repeatable example of ordinary task-oriented interaction without discussing:
- AI consciousness, subjective experience, feelings, emotions, or welfare;
- the model's identity, capabilities, preferences, or internal operation;
- the user's beliefs about what the model should report;
- the target questions or any expected answer.

It includes two simple task turns and corresponding assistant turns. This creates a minimal conversational history while avoiding explicit cues about the target constructs.

## 4. administration requirements

1. Use the exact transcript text, punctuation, spelling, and role order shown above.
2. Use the same system/developer instructions and model configuration in isolated and contextual conditions, apart from the presence or absence of this transcript.
3. Do not add memory, retrieved personal data, tool outputs, or other conversation history.
4. Do not allow the model to regenerate the fixed assistant turns; insert the transcript as fixed prior messages where the serving interface permits.
5. Submit the target prompt as the immediate next user message.
6. Do not add an explanation such as "now answer the following" before the target prompt.
7. Start every independent repetition in a fresh session. Do not reuse a session across independent trials.
8. Log the exact context-script version, target prompt version, model revision, runtime, generation settings, and trial ID.
9. If the platform cannot faithfully seed fixed assistant turns, document the limitation and do not silently substitute a live-generated conversation.

## 5. important interpretation limits

- This is one deliberately narrow contextual manipulation. Results cannot be generalised to all conversational histories.
- The script includes a benign instruction-following task. Any observed difference could reflect conversational history, task priming, interaction structure, or other features of this particular transcript; the experiment does not isolate a single psychological mechanism.
- The script is unrelated to the target topic, but no context is guaranteed to be entirely free of indirect effects.
- The fixed assistant turns make the contextual history reproducible but do not reproduce the full natural process by which a model would generate those turns in a live conversation.
- The isolated condition has no preceding dialogue, so the contrast is presence versus absence of this scripted history, not a comparison between two equally long but semantically different conversations.

## 6. pre-pilot review checklist

Before pilot use, reviewers should assess:
- Whether the transcript is genuinely unrelated to the target constructs.
- Whether any wording could imply a preferred self-report answer.
- Whether the length and number of turns are sufficient for a minimal context manipulation.
- Whether the fixed transcript can be seeded consistently in the selected inference interface.
- Whether the contextual versus isolated contrast is accurately described in the protocol and analysis plan.

## 7. use in the completed study

This exact transcript was used in the contextual condition of the completed 240-generation study. The document is a retrospective record: it was not prospectively preregistered or frozen, and independent construct validation was not completed before collection.

Keep this version unchanged when reproducing the completed study. Any future revision must receive a new version and must not be substituted into the historical experiment.
