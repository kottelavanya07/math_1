import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from app import preprocess_expression, detect_type
from app import solve_equation, solve_derivative, solve_definite_integral, solve_indefinite_integral, solve_limit, solve_determinant, solve_ap, solve_gp, solve_probability, solve_trigonometry, solve_functional_integral
from app import app

questions = [
    "x**2-5*x+6=0",
    "derivative of x**2",
    "integrate x**2 from 0 to 1",
    "integrate sin(x) from 0 to pi",
    "lim sin(x)/x as x->0",
    "limit 1/x as x->infinity",
    "a=2 d=3 n=5",
    "a=3 r=2 n=4",
    "probability 3/8",
    "sin 30",
    "determinant [[1,2],[3,4]]",
]

for q in questions:
    print('QUESTION:', q)
    # Use app's solve() logic by calling fallback loop manually
    from app import preprocess_expression, detect_type
    q2 = preprocess_expression(q)
    qt = detect_type(q2)
    print(' detected type:', qt)
    # call app.solve by reusing fallbacks
    from app import *
    # direct call to route handler is tricky; instead call solver functions directly based on type
    try:
        if qt == 'equation':
            steps, ans = solve_equation(q2)
        elif qt == 'derivative':
            steps, ans = solve_derivative(q2)
        elif qt == 'definite_integral':
            steps, ans = solve_definite_integral(q2)
        elif qt == 'indefinite_integral':
            steps, ans = solve_indefinite_integral(q2)
        elif qt == 'limit':
            steps, ans = solve_limit(q2)
        elif qt == 'determinant':
            steps, ans = solve_determinant(q2)
        elif qt == 'ap':
            steps, ans = solve_ap(q2)
        elif qt == 'gp':
            steps, ans = solve_gp(q2)
        elif qt == 'probability':
            steps, ans = solve_probability(q2)
        elif qt == 'trigonometry':
            steps, ans = solve_trigonometry(q2)
        else:
            # fallback try
            tried = False
            for fn in [solve_equation, solve_derivative, solve_definite_integral, solve_indefinite_integral, solve_limit, solve_determinant, solve_ap, solve_gp, solve_probability, solve_trigonometry, solve_functional_integral]:
                try:
                    steps, ans = fn(q2)
                    if ans is not None:
                        tried = True
                        break
                except Exception:
                    continue
            if not tried:
                steps, ans = ["No solver matched"], None
        for s in steps:
            print('  ', s)
        print('  ANSWER:', ans)
    except Exception as e:
        print('  ERROR during solve:', e)
    print('---')
