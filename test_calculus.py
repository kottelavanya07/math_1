import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from math_solvers import solve_limit, solve_definite_integral, solve_indefinite_integral

cases = [
    ("limit1", "lim sin(x)/x as x->0"),
    ("limit2", "limit 1/x as x->infinity"),
    ("def1", "integrate x**2 from 0 to 1"),
    ("def2", "integrate sin(x) from 0 to pi"),
    ("def3", "integrate x**2 dx from 0 to 1"),
    ("def4", "integrate exp(x) from 0 to 1"),
    ("ind1", "integrate x**3"),
    ("ind2", "integrate 1/x"),
]

for name,q in cases:
    print('CASE:', name, 'Q:', q)
    if name.startswith('limit'):
        steps, ans = solve_limit(q)
    elif name.startswith('def'):
        steps, ans = solve_definite_integral(q)
    else:
        steps, ans = solve_indefinite_integral(q)
    for s in steps:
        print('  ', s)
    print('  ANSWER:', ans)
    print('---')
