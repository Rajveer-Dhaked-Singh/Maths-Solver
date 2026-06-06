from typing import TypedDict


class MathState(TypedDict):

    # Original user query
    user_input: str

    # Classified category
    problem_type: str

    # Parsed mathematical expression
    expression: str

    # Formatted equation
    equation: str

    # Quadratic discriminant
    discriminant: float

    # Final answer
    result: str

    # Step-by-step reasoning
    steps: list[str]

    # Long explanation
    explanation: str

    # Conversation history
    history: list[str]

    # Persistent memory
    memory: dict

    # Error messages
    error: str