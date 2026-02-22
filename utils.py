import re

def preprocess_expression(expr):
    """Clean and prepare the expression for parsing"""
    if not expr:
        return expr
    
    # Remove extra spaces
    expr = expr.strip()
    
    # Handle superscripts (like ² -> **2, ³ -> **3)
    expr = expr.replace('²', '**2')
    expr = expr.replace('³', '**3')
    
    # Handle common math notations
    expr = expr.replace('^', '**')
    
    return expr

def detect_type(question):
    """Detect the type of math question"""
    question = question.lower()

    # Detect AP/GP parameter-style inputs like 'a=2 d=3 n=5' or 'a=3 r=2 n=4'
    if re.search(r'\ba\s*=\s*-?[\d\.]+', question) and re.search(r'\bn\s*=\s*-?[\d\.]+', question) and (re.search(r'\bd\s*=\s*-?[\d\.]+', question) or re.search(r'\br\s*=\s*-?[\d\.]+', question)):
        # prefer AP if 'd=' present, else GP if 'r=' present
        if re.search(r'\bd\s*=\s*-?[\d\.]+', question):
            return "ap"
        if re.search(r'\br\s*=\s*-?[\d\.]+', question):
            return "gp"

    # Equations should have next priority (contain '=' or 'solve')
    if '=' in question or question.strip().startswith('solve'):
        return "equation"

    # Calculus related
    if 'integrate' in question or '∫' in question:
        if 'from' in question and 'to' in question:
            return "definite_integral"
        return "indefinite_integral"
    if 'derivative' in question or 'differentiate' in question or 'd/dx' in question:
        return "derivative"
    if 'limit' in question or 'lim' in question:
        return "limit"

    # Other specific types
    if 'determinant' in question or 'det' in question:
        return "determinant"
    if 'ap' in question or 'arithmetic progression' in question:
        return "ap"
    if 'gp' in question or 'geometric progression' in question:
        return "gp"
    if 'probability' in question or 'chance' in question:
        return "probability"
    if 'sin' in question or 'cos' in question or 'tan' in question:
        return "trigonometry"

    return "unknown"

def get_hint(qtype):
    """Get a hint for the question type"""
    hints = {
        "equation": "Rearrange to standard form and solve for x",
        "derivative": "Apply derivative rules (power, product, chain)",
        "definite_integral": "Integrate and evaluate at bounds",
        "indefinite_integral": "Find antiderivative and add +C",
        "limit": "Substitute or use L'Hôpital's rule if needed",
        "determinant": "For 2x2: ad - bc",
        "ap": "Use nth term: a+(n-1)d, Sum: n/2[2a+(n-1)d]",
        "gp": "Use nth term: ar^(n-1), Sum: a(1-r^n)/(1-r)",
        "probability": "Probability = favorable outcomes / total outcomes",
        "trigonometry": "Use trigonometric ratios (SOH CAH TOA)"
    }
    return hints.get(qtype, "No hint available")