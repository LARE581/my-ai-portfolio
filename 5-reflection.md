# Reflection — Personal AI Portfolio

## What AI did well
AI assistance helped me structure the MCQ-generation workflow, draft prompt templates, organize the Streamlit project and explain how to validate structured JSON output. It was useful for suggesting test cases and helping document the project clearly.

## Where AI failed or needed checking
An AI-generated solution can look complete while still missing edge cases. During code review I found that the CSV validator checked blank subject, topic and fact values but did not check a blank `fact_id`. I changed the validation rule and added a regression test. The language model can also generate plausible but incorrect questions, and the verifier is not a guarantee of correctness.

## What I learned
- Prompts should define the expected output format and constraints clearly.
- AI output must be parsed and validated by ordinary code.
- Tests should cover invalid files, missing fields, duplicate options, incorrect answers and API failures.
- A second AI check is useful as an additional signal, not as proof.
- Personal and confidential information should not be sent to an external model.
- Test results must be reported honestly; offline tests do not prove that live API generation works.

## What I will do differently
I will test more edge cases before calling a feature complete, keep a record of prompt changes, compare before-and-after results using the same inputs, and ask a subject expert to review generated questions. I will also complete the live Groq test cases and fill in the measured results rather than estimating them.

## Current status
- Offline validation: 23 tests passed after the `fact_id` validation improvement.
- Live Groq test cases: pending my API-key run.
- Subject-expert review: pending.
- Prompt v1/v2 measured comparison: pending.
