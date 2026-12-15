# AI-made Summary — QuizForge AI / MCQ Quiz Generator

## Purpose
The project helps a student or trainer turn a structured question bank into multiple-choice practice questions. It uses a CSV dataset as the source of facts and a Groq-hosted language model to draft each question.

## Workflow
1. Upload a CSV containing `fact_id`, `subject`, `topic`, `fact` and `difficulty`.
2. Validate and clean the rows with Python and pandas.
3. Filter facts by subject, topic and difficulty.
4. Send one fact at a time to the language model with a structured prompt.
5. Parse and validate the returned JSON: one question, four unique options, one matching correct answer and a short explanation.
6. Optionally ask a second model pass to check whether the fact supports the answer.
7. Retry rejected outputs, record rejection reasons and allow the user to practise and review results.

## Main technologies
Python, Streamlit, pandas, Groq API and JSON.

## What I verified
- The bundled dataset contains 105 rows across 7 subjects (as documented in the project README).
- The offline validation suite was run locally after the CSV-validation fix: 23 tests passed.
- Live Groq generation is not claimed as verified in this summary; it requires a valid API key and completion of the live test log.

## Limitations
The model can produce incorrect content, and a verifier can also make mistakes. The validator checks the structure and whether an answer is supported by the supplied fact; it cannot prove that the source fact itself is true. A subject expert should review questions before they are used in a real assessment.
