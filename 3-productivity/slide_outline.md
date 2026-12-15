# Slide Outline — AI-Based MCQ Quiz Generator

## Slide 1 — Title
- AI-Based MCQ Quiz Generator from Question Bank
- Individual Generative AI Mini-Project
- Name: [Your Name] | Course: [Your Course]

## Slide 2 — Problem
- Creating quality MCQs manually takes time.
- Questions need four options, one correct answer and a useful explanation.
- Goal: assist question drafting from a prepared question bank.

## Slide 3 — Solution and Technology
- Streamlit user interface
- Python and pandas for data handling and validation
- Groq API for AI-generated questions
- JSON for structured model output

## Slide 4 — AI Workflow
- Upload and validate CSV
- Filter facts
- Send one fact per prompt
- Generate MCQ JSON
- Validate options and answer in Python
- Optional verifier pass; retry and log rejected outputs

## Slide 5 — Testing and Improvement
- Offline tests before improvement: 22 passed (recorded in the original test log)
- Improvement: reject rows with blank `fact_id`
- Added a regression test
- Updated offline suite: 23 passed, 0 failed

## Slide 6 — Responsible AI and Limitations
- Do not upload private or confidential data.
- The model may hallucinate or misinterpret a fact.
- A structurally valid answer may still be factually wrong if the source fact is wrong.
- Human / subject-expert review is required.
- Live Groq tests and expert review remain pending until actually completed.

## Slide 7 — Demonstration and Conclusion
- Demonstrate a valid sample input and generated MCQ.
- Show an invalid CSV row being removed with a warning.
- Explain what was improved and what still needs testing.
