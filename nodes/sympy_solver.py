from sympy import (
    symbols,
    solve,
    parse_expr,
    Eq
)
import re

x = symbols('x')

def parse_quadratic_from_text(user_input: str):
    """
    Extracts coefficients a, b, c from a quadratic equation string.
    Supports formats:
    - "2x^2 + 3x - 5 = 0"
    - "x**2 - 4x + 4 = 0"
    - "quadratic 1 3 -4"
    - "solve x^2 + 2x + 1"
    """
    text = user_input.lower().strip()
    
    # Try simple coefficient list: "quadratic 1 2 3" or "coeffs 1 2 3"
    match = re.search(r'(?:quadratic|coeffs?)\s+(-?\d+(?:\.\d+)?)\s+(-?\d+(?:\.\d+)?)\s+(-?\d+(?:\.\d+)?)', text)
    if match:
        a = float(match.group(1))
        b = float(match.group(2))
        c = float(match.group(3))
        return a, b, c
    
    # Try equation pattern: something with x^2, x, constant
    # Replace 'x^2' with 'x**2', 'x²' with 'x**2'
    expr_str = re.sub(r'x\^2|x²', 'x**2', text)
    expr_str = expr_str.replace('=', '')  # remove '=' if present
    # Remove words like "solve", "quadratic", "equation"
    expr_str = re.sub(r'(solve|quadratic|equation|find roots)', '', expr_str)
    
    try:
        expr = parse_expr(expr_str)
        # Expand to standard polynomial form
        poly = expr.as_poly(x)
        if poly and poly.degree() == 2:
            coeffs = poly.all_coeffs()
            if len(coeffs) == 3:
                a, b, c = coeffs
                return float(a), float(b), float(c)
    except:
        pass
    
    raise ValueError("Could not parse quadratic equation. Use format like '2x^2 + 3x - 5 = 0' or 'quadratic 1 3 -4'")

def sympy_quadratic_solver(state):
    try:
        # First, try to get a,b,c from state (in case they were pre-parsed)
        a = state.get("a")
        b = state.get("b")
        c = state.get("c")
        
        # If not present, parse from user_input
        if a is None or b is None or c is None:
            user_input = state["user_input"]
            a, b, c = parse_quadratic_from_text(user_input)
        
        # Construct equation
        equation = a * x**2 + b * x + c
        
        # Solve equation
        roots = solve(equation, x)
        
        # Build formatted equation string
        def format_term(coeff, var, power=None):
            if coeff == 0:
                return ""
            sign = "+" if coeff > 0 else "-"
            abs_coeff = abs(coeff)
            if power == 2:
                term = f"{abs_coeff}x²" if abs_coeff != 1 else "x²"
            elif power == 1:
                term = f"{abs_coeff}x" if abs_coeff != 1 else "x"
            else:
                term = f"{abs_coeff}"
            return sign, term
        
        terms = []
        if a != 0:
            sign, term = format_term(a, 'x', 2)
            terms.append(f"{sign} {term}" if sign == '-' else term)
        if b != 0:
            sign, term = format_term(b, 'x', 1)
            if terms:
                terms.append(f"{sign} {term}")
            else:
                terms.append(term if sign == '+' else f"-{term}")
        if c != 0:
            sign, term = format_term(c, '', None)
            if terms:
                terms.append(f"{sign} {term}")
            else:
                terms.append(term if sign == '+' else f"-{term}")
        
        equation_text = " ".join(terms).strip()
        if not equation_text:
            equation_text = "0"
        
        steps = [
            f"Parsed coefficients: a={a}, b={b}, c={c}",
            f"Constructed equation: {equation_text} = 0",
            "Converted equation into symbolic SymPy form",
            "Applied quadratic formula / symbolic solving",
            f"Computed roots: {roots}"
        ]
        
        # Format result nicely
        result_str = "Roots: " + ", ".join(str(r) for r in roots)
        
        return {
            "equation": equation_text,
            "expression": str(equation),
            "result": result_str,
            "steps": steps
        }
        
    except Exception as e:
        return {
            "error": f"Quadratic solver error: {str(e)}"
        }