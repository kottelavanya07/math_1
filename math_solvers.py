from sympy import symbols, integrate, simplify, diff, solve, limit, Matrix, factorial, sin, cos, tan, pi, oo
from sympy.parsing.sympy_parser import parse_expr
from sympy import sympify
import re
import math

x, y = symbols('x y')

def to_json_serializable(obj):
    """Convert SymPy objects to JSON-serializable format"""
    if obj is None:
        return None
    if isinstance(obj, bool):
        return obj
    if isinstance(obj, (int, float)):
        return float(obj) if isinstance(obj, float) else int(obj)
    if isinstance(obj, (list, tuple)):
        return [to_json_serializable(item) for item in obj]
    if isinstance(obj, dict):
        return {str(k): to_json_serializable(v) for k, v in obj.items()}
    # Convert SymPy objects to string
    try:
        simplified = simplify(obj)
        return str(simplified)
    except:
        return str(obj)

# ============ EQUATION SOLVER ============
def solve_equation(question):
    """Solve linear, quadratic, or polynomial equations"""
    from utils import preprocess_expression
    question = preprocess_expression(question)
    
    try:
        x = symbols('x')
        # Extract equation parts
        eq_match = re.search(r'(.+)=([^=]+)', question)
        if not eq_match:
            return ["Error: No equation found"], "No equation format found (use x=value)"
        
        eq_str = eq_match.group(0)
        # ensure this is an equation in variable x (avoid matching parameter lists like a=2 d=3)
        if 'x' not in eq_str and 'y' not in eq_str:
            return ["Error: Not an equation in variable x"], "Not an equation in variable x"
        lhs, rhs = eq_str.split("=")

        lhs = parse_expr(lhs.strip())
        rhs = parse_expr(rhs.strip())
        expr = lhs - rhs

        steps = []
        steps.append(f"Step 1: Equation: {lhs} = {rhs}")
        steps.append(f"Step 2: Rearrange to: {expr} = 0")

        # Check if quadratic
        poly = expr.as_poly(x)
        if poly and poly.degree() == 2:
            coeffs = poly.all_coeffs()
            a, b, c = coeffs[0], coeffs[1], coeffs[2]

            steps.append(f"Step 3: Coefficients: a={a}, b={b}, c={c}")
            
            D = b**2 - 4*a*c
            steps.append(f"Step 4: Discriminant: D = b²-4ac = {D}")

            sol = solve(expr, x)
            steps.append("Step 5: Apply quadratic formula")
            return steps, to_json_serializable(sol)

        else:
            # Linear or polynomial
            sol = solve(expr, x)
            steps.append("Step 2: Solve")
            return steps, to_json_serializable(sol)
            
    except Exception as e:
        error_msg = str(e)
        return [f"Error solving equation: {error_msg}"], error_msg

# ============ DERIVATIVE SOLVER ============
def solve_derivative(question):
    """Find derivative of an expression"""
    from utils import preprocess_expression
    question = preprocess_expression(question)
    
    try:
        x = symbols('x')
        # match longest keywords first to avoid partial matches (e.g. 'diff' in 'differentiate')
        expr_str = re.sub(r'(differentiate|derivative|d/dx|derive|diff)(?:\s+of\s+)?\s*', '', question, flags=re.IGNORECASE)
        
        try:
            expr = parse_expr(expr_str)
        except Exception:
            try:
                expr = sympify(expr_str)
            except Exception:
                # try stripping outer parentheses and retry
                s = expr_str.strip()
                if s.startswith('(') and s.endswith(')'):
                    s2 = s[1:-1].strip()
                    expr = parse_expr(s2)
                else:
                    raise

        result = diff(expr, x)
        result_simplified = simplify(result)

        steps = [
            f"Step 1: Expression: {expr}",
            f"Step 2: Apply derivative rules",
            f"Step 3: d/dx({expr}) = {result_simplified}"
        ]

        return steps, to_json_serializable(result_simplified)
    except Exception as e:
        error_msg = str(e)
        return [f"Error computing derivative: {error_msg}"], error_msg

# ============ DEFINITE INTEGRAL SOLVER ============
def solve_definite_integral(question):
    """Solve definite integrals with limits"""
    from utils import preprocess_expression
    question = preprocess_expression(question)
    
    try:
        x = symbols('x')
        # Parse limits and expression (allow symbolic or numeric bounds)
        match = re.search(r'integrate\s+(.+?)\s+from\s+([^\s]+)\s+to\s+([^\s]+)', question, re.IGNORECASE)
        if not match:
            match = re.search(r'∫\s*(.+?)\s+from\s+([^\s]+)\s+to\s+([^\s]+)', question, re.IGNORECASE)
        if not match:
            return ["Error: Format should be 'integrate expr from a to b'"], "Invalid format for definite integral"

        expr_str, lower_str, upper_str = match.groups()
        # remove differential like 'dx'
        expr_str = re.sub(r"\b(?:dx|d\s*x)\b", "", expr_str, flags=re.IGNORECASE).strip()

        # parse bounds with sympy to allow symbolic bounds like pi or oo
        try:
            lower_val = parse_expr(lower_str)
        except Exception:
            try:
                lower_val = float(lower_str)
            except Exception:
                lower_val = parse_expr(lower_str)
        try:
            upper_val = parse_expr(upper_str)
        except Exception:
            try:
                upper_val = float(upper_str)
            except Exception:
                upper_val = parse_expr(upper_str)

        expr = parse_expr(expr_str)

        result = integrate(expr, (x, lower_val, upper_val))
        result_simplified = simplify(result)

        steps = [
            f"Step 1: Expression: {expr}",
            f"Step 2: Limits: {lower_val} to {upper_val}",
            f"Step 3: Evaluate ∫({expr})dx from {lower_val} to {upper_val}",
            f"Step 4: Result = {result_simplified}"
        ]

        return steps, to_json_serializable(result_simplified)
    except Exception as e:
        error_msg = str(e)
        return [f"Error computing definite integral: {error_msg}"], error_msg

# ============ INDEFINITE INTEGRAL SOLVER ============
def solve_indefinite_integral(question):
    """Solve indefinite integrals"""
    from utils import preprocess_expression
    question = preprocess_expression(question)
    
    try:
        x = symbols('x')
        expr_str = re.sub(r'(integral|integrate|∫)\s+', '', question, flags=re.IGNORECASE)
        # remove differential like 'dx'
        expr_str = re.sub(r"\b(?:dx|d\s*x)\b", "", expr_str, flags=re.IGNORECASE).strip()

        expr = parse_expr(expr_str)
        result = integrate(expr, x)
        result_simplified = simplify(result)

        steps = [
            f"Step 1: Expression: {expr}",
            f"Step 2: Apply integration rules",
            f"Step 3: ∫({expr})dx = {result_simplified} + C"
        ]

        return steps, to_json_serializable(result_simplified)
    except Exception as e:
        error_msg = str(e)
        return [f"Error computing indefinite integral: {error_msg}"], error_msg

# ============ LIMIT SOLVER ============
def solve_limit(question):
    """Find limit of expression as x approaches 0"""
    from utils import preprocess_expression
    question = preprocess_expression(question)
    
    try:
        x = symbols('x')
        # Try to detect approach point like 'as x->2' or 'x->infinity'
        expr_str = re.sub(r'(limit|lim)\s*', '', question, flags=re.IGNORECASE)

        # detect approach point, accept any token after 'x->'
        m = re.search(r'(?:as\s+)?x\s*(?:->|→)\s*([^\s\)]+)', question, re.IGNORECASE)
        if m:
            pt = m.group(1).lower()
            if 'inf' in pt:
                point = -oo if pt.startswith('-') else oo
            else:
                try:
                    point = float(pt)
                except Exception:
                    point = parse_expr(pt)
        else:
            # default to 0 when not specified
            point = 0

        # remove any 'x->...' fragments from the expression string
        expr_str = re.sub(r'(?:as\s+)?x\s*(?:->|→)\s*([^\s\)]+)', '', expr_str, flags=re.IGNORECASE)

        expr = parse_expr(expr_str)

        result = limit(expr, x, point)
        result_simplified = simplify(result)

        steps = [
            f"Step 1: Expression: {expr}",
            f"Step 2: Find lim(x→0) of {expr}",
            f"Step 3: Result = {result_simplified}"
        ]

        return steps, to_json_serializable(result_simplified)
    except Exception as e:
        error_msg = str(e)
        return [f"Error computing limit: {error_msg}"], error_msg

# ============ DETERMINANT SOLVER ============
def solve_determinant(question):
    """Calculate determinant of a matrix"""
    from utils import preprocess_expression
    question = preprocess_expression(question)
    
    try:
        match = re.search(r'\[\s*\[(.+?)\]\s*,\s*\[(.+?)\]\s*\]', question)
        
        if not match:
            return ["Error: Matrix format should be [[a,b],[c,d]]"], "Invalid matrix format"
        
        row1_str = match.group(1)
        row2_str = match.group(2)
        
        row1 = [float(x.strip()) for x in row1_str.split(',')]
        row2 = [float(x.strip()) for x in row2_str.split(',')]
        
        steps = [f"Step 1: Matrix = [{row1}, {row2}]"]
        
        if len(row1) == 2 and len(row2) == 2:
            result = row1[0]*row2[1] - row1[1]*row2[0]
            steps.append(f"Step 2: det = ({row1[0]}×{row2[1]}) - ({row1[1]}×{row2[0]})")
        else:
            matrix = Matrix([row1, row2])
            result = matrix.det()
        
        steps.append(f"Step 3: Determinant = {result}")

        return steps, to_json_serializable(result)
    except Exception as e:
        error_msg = str(e)
        return [f"Error computing determinant: {error_msg}"], error_msg

# ============ ARITHMETIC PROGRESSION SOLVER ============
def solve_ap(question):
    """Solve AP: find nth term or sum"""
    from utils import preprocess_expression
    question = preprocess_expression(question)
    
    try:
        # Extract a, d, n from question
        a_match = re.search(r'a\s*=\s*(-?\d+\.?\d*)', question)
        d_match = re.search(r'd\s*=\s*(-?\d+\.?\d*)', question)
        n_match = re.search(r'n\s*=\s*(-?\d+\.?\d*)', question)
        
        if not (a_match and d_match and n_match):
            return ["Error: Need a=value, d=value, n=value"], "Missing AP parameters (need a, d, n)"
        
        a = float(a_match.group(1))
        d = float(d_match.group(1))
        n = float(n_match.group(1))
        
        nth_term = a + (n - 1) * d
        sum_n = (n / 2) * (2 * a + (n - 1) * d)
        
        steps = [
            f"Step 1: First term (a) = {a}",
            f"Step 2: Common difference (d) = {d}",
            f"Step 3: Term number (n) = {n}",
            f"Step 4: nth term = a + (n-1)d = {a} + {int(n-1)}×{d} = {nth_term}",
            f"Step 5: Sum of {int(n)} terms = n/2[2a+(n-1)d] = {sum_n}"
        ]

        answer = {"nth_term": nth_term, "sum": sum_n}
        return steps, to_json_serializable(answer)
    except Exception as e:
        error_msg = str(e)
        return [f"Error solving AP: {error_msg}"], error_msg

# ============ GEOMETRIC PROGRESSION SOLVER ============
def solve_gp(question):
    """Solve GP: find nth term or sum"""
    from utils import preprocess_expression
    question = preprocess_expression(question)
    
    try:
        # Extract a, r, n from question
        a_match = re.search(r'a\s*=\s*(-?\d+\.?\d*)', question)
        r_match = re.search(r'r\s*=\s*(-?\d+\.?\d*)', question)
        n_match = re.search(r'n\s*=\s*(-?\d+\.?\d*)', question)
        
        if not (a_match and r_match and n_match):
            return ["Error: Need a=value, r=value, n=value"], "Missing GP parameters (need a, r, n)"
        
        a = float(a_match.group(1))
        r = float(r_match.group(1))
        n = float(n_match.group(1))
        
        nth_term = a * (r ** (n - 1))
        if r != 1:
            sum_n = a * (1 - r**n) / (1 - r)
        else:
            sum_n = a * n
        
        steps = [
            f"Step 1: First term (a) = {a}",
            f"Step 2: Common ratio (r) = {r}",
            f"Step 3: Term number (n) = {n}",
            f"Step 4: nth term = a×r^(n-1) = {a}×{r}^{int(n-1)} = {nth_term}",
            f"Step 5: Sum of {int(n)} terms = a(1-r^n)/(1-r) = {sum_n}"
        ]

        answer = {"nth_term": nth_term, "sum": sum_n}
        return steps, to_json_serializable(answer)
    except Exception as e:
        error_msg = str(e)
        return [f"Error solving GP: {error_msg}"], error_msg

# ============ FUNCTIONAL INTEGRAL SOLVER ============
def solve_functional_integral(question):
    """Solve functional integrals with custom limits"""
    from utils import preprocess_expression
    question = preprocess_expression(question)
    
    try:
        x = symbols('x')
        # Parse function and limits
        match = re.search(r'integrate\s+(.+?)\s+from\s+([^\s]+)\s+to\s+([^\s]+)', question, re.IGNORECASE)
        if not match:
            return ["Error: Format should be 'integrate expr from a to b'"], "Invalid format"

        expr_str, lower_str, upper_str = match.groups()
        expr_str = re.sub(r"\b(?:dx|d\s*x)\b", "", expr_str, flags=re.IGNORECASE).strip()

        try:
            lower_val = parse_expr(lower_str)
        except Exception:
            lower_val = float(lower_str)
        try:
            upper_val = parse_expr(upper_str)
        except Exception:
            upper_val = float(upper_str)

        expr = parse_expr(expr_str.strip())
        integral_value = integrate(expr, (x, lower_val, upper_val))
        integral_simplified = simplify(integral_value)
        
        steps = [
            f"Step 1: Function: f(x) = {expr}",
            f"Step 2: Integration limits: {lower_val} to {upper_val}",
            f"Step 3: Integrate: ∫({expr})dx from {lower_val} to {upper_val}",
            f"Step 4: Result = {integral_simplified}"
        ]

        return steps, to_json_serializable(integral_simplified)
    except Exception as e:
        error_msg = str(e)
        return [f"Error computing functional integral: {error_msg}"], error_msg

# ============ PROBABILITY SOLVER ============
def solve_probability(question):
    """Solve basic probability problems"""
    try:
        # Simple probability: P(A) = favorable/total
        match = re.search(r'(\d+)/(\d+)', question)
        if match:
            favorable = float(match.group(1))
            total = float(match.group(2))
            result = favorable / total
            steps = [
                f"Step 1: Favorable outcomes = {favorable}",
                f"Step 2: Total outcomes = {total}",
                f"Step 3: Probability = {favorable}/{total} = {result}"
            ]
            return steps, result
        else:
            return ["Could not parse probability question"], "Format: favorable/total"
    except Exception as e:
        return [f"Error: {e}"], None

# ============ TRIGONOMETRY SOLVER ============
def solve_trigonometry(question):
    """Solve basic trigonometry problems"""
    try:
        question = question.lower()
        steps = []
        result = None
        
        if 'sin' in question:
            match = re.search(r'sin\s*([\+\-]?\d+\.?\d*)', question)
            if match:
                angle = float(match.group(1))
                rad = math.radians(angle)
                result = math.sin(rad)
                steps = [
                    f"Step 1: Calculate sin({angle}°)",
                    f"Step 2: Convert to radians: {angle}° = {rad:.4f} rad",
                    f"Step 3: sin({angle}°) = {result:.4f}"
                ]
                
        elif 'cos' in question:
            match = re.search(r'cos\s*([\+\-]?\d+\.?\d*)', question)
            if match:
                angle = float(match.group(1))
                rad = math.radians(angle)
                result = math.cos(rad)
                steps = [
                    f"Step 1: Calculate cos({angle}°)",
                    f"Step 2: Convert to radians: {angle}° = {rad:.4f} rad",
                    f"Step 3: cos({angle}°) = {result:.4f}"
                ]
                
        elif 'tan' in question:
            match = re.search(r'tan\s*([\+\-]?\d+\.?\d*)', question)
            if match:
                angle = float(match.group(1))
                rad = math.radians(angle)
                result = math.tan(rad)
                steps = [
                    f"Step 1: Calculate tan({angle}°)",
                    f"Step 2: Convert to radians: {angle}° = {rad:.4f} rad",
                    f"Step 3: tan({angle}°) = {result:.4f}"
                ]
        
        if steps and result is not None:
            return steps, result
        return ["Unknown trigonometry question"], None
    except Exception as e:
        return [f"Error: {e}"], None