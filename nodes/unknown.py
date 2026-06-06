def unknown_solver(state):
    user_input = state.get("user_input", "")
    return {
        "result": f"Sorry, I couldn't classify your problem: '{user_input}'. Please try a different phrasing or use explicit keywords like 'quadratic', 'differentiate', 'integrate', 'determinant', 'mean', etc.",
        "steps": ["Classification failed", "No valid solver found for this input"]
    }