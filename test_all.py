import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from math_solvers import *
from app import preprocess_expression, detect_type

cases = [
    # Equations
    "x**2-5*x+6=0",
    "2*x+3=7",
    # Derivatives
    "derivative of x**2",
    "differentiate sin(x**2)",
    "d/dx (x*sin(x))",
    # Integrals
    "integrate x**2 from 0 to 1",
    "integrate sin(x) from 0 to pi",
    "integrate x**3",
    "integrate 1/x",
    # Limits
    "lim sin(x)/x as x->0",
    "limit 1/x as x->infinity",
    # Determinant
    "determinant [[1,2],[3,4]]",
    # AP / GP
    "a=2 d=3 n=5",
    "a=3 r=2 n=4",
    # Probability
    "probability 3/8",
    # Trig
    "sin 30",
]

for q in cases:
    print('QUESTION:', q)
    q2 = preprocess_expression(q)
    qt = detect_type(q2)
    print(' detected type:', qt)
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
            # fallback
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
