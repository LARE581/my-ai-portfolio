def validate_question(row):
    required_fields = [
        "fact_id",
        "question",
        "answer"
    ]

    for field in required_fields:
        if not str(row.get(field, "")).strip():
            return False

    return True


# Valid input
valid_question = {
    "fact_id": "Q001",
    "question": "What is Python?",
    "answer": "A programming language"
}

# Invalid input: missing fact_id
invalid_question = {
    "fact_id": "",
    "question": "What is Python?",
    "answer": "A programming language"
}

print("Valid question:", validate_question(valid_question))
print("Invalid question:", validate_question(invalid_question))
