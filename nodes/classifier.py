from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(
    model="llama-3.1-8b-instant"
)


VALID_LABELS = [
    "quadratic",
    "calculus",
    "matrix",
    "statistics",
]


def classify_problem(state):

    try:

        user_input = state["user_input"]

        prompt = f"""
You are a math problem classifier.

Classify the following problem into EXACTLY ONE category.

Categories:
- quadratic
- calculus
- matrix
- statistics

Rules:
- Return ONLY the category name
- No explanation
- No punctuation
- No extra words

Problem:
{user_input}
"""

        response = model.invoke(prompt)

        label = (
            response.content
            .strip()
            .lower()
        )

        # Validation
        if label not in VALID_LABELS:

            label = "general"

        return {

            "problem_type": label
        }

    except Exception as e:

        return {

            "problem_type": "general",

            "error": str(e)
        }