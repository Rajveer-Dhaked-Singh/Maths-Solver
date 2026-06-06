from sympy import (
    symbols,
    diff,
    integrate,
    limit,
    sympify,
    parse_expr
)

x = symbols('x')

def derivative_solver(expression):
    expr = parse_expr(expression)
    return diff(expr, x)

def integral_solver(expression):
    expr = parse_expr(expression)
    return integrate(expr, x)

def limit_solver(expression, point=0):
    expr = parse_expr(expression)
    return limit(expr, x, point)

def calculus_solver(state):
    query = state["user_input"]
    query_lower = query.lower()

    try:
        # Derivative
        if any(word in query_lower for word in ["differentiate", "derivative", "diff"]):
            # Remove keywords
            expr_str = query
            for kw in ["differentiate", "derivative", "diff"]:
                expr_str = expr_str.replace(kw, "")
            expr_str = expr_str.strip()
            result = derivative_solver(expr_str)
            steps = [
                f"Parsed expression: {expr_str}",
                "Applied symbolic differentiation",
                f"Computed derivative: {result}"
            ]
            return {
                "expression": expr_str,
                "result": f"Derivative: {result}",
                "steps": steps
            }

        # Integral
        elif any(word in query_lower for word in ["integrate", "integration", "integral"]):
            expr_str = query
            for kw in ["integrate", "integration", "integral"]:
                expr_str = expr_str.replace(kw, "")
            expr_str = expr_str.strip()
            result = integral_solver(expr_str)
            steps = [
                f"Parsed expression: {expr_str}",
                "Applied symbolic integration",
                f"Computed integral: {result} + C"
            ]
            return {
                "expression": expr_str,
                "result": f"Integral: {result} + C",
                "steps": steps
            }

        # Limit
        elif "limit" in query_lower:
            # Try to extract point: "limit x**2 at 5" -> point=5
            expr_str = query
            point = 0
            if "at" in query_lower:
                parts = query_lower.split("at")
                expr_str = parts[0].replace("limit", "").strip()
                try:
                    point = float(parts[1].strip().split()[0])
                except:
                    point = 0
            else:
                expr_str = expr_str.replace("limit", "").strip()
            result = limit_solver(expr_str, point)
            steps = [
                f"Parsed expression: {expr_str}",
                f"Applied limit as x → {point}",
                f"Computed limit: {result}"
            ]
            return {
                "expression": expr_str,
                "result": f"Limit: {result}",
                "steps": steps
            }

        else:
            return {"result": "Unknown calculus operation. Use 'differentiate', 'integrate', or 'limit'."}

    except Exception as e:
        return {"error": f"Calculus error: {str(e)}"}