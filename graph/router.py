from typing import Literal

def math_router(state) -> Literal[
    "quadratic_solver",
    "calculus_solver",
    "matrix_solver",
    "statistics_solver",
    "unknown_solver",
]:

    problem = str(
        state.get("problem_type", "unknown")
    ).strip().lower()

    if problem == "quadratic":
        return "quadratic_solver"
    elif problem == "calculus":
        return "calculus_solver"
    elif problem == "matrix":
        return "matrix_solver"
    elif problem == "statistics":
        return "statistics_solver"
    else:
        return "unknown_solver"