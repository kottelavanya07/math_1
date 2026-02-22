from math_solvers import solve_derivative

cases = [
    "derivative of x**2",
    "d/dx x**3",
    "differentiate sin(x)",
    "derivative of sin(x**2)",
    "derivative of x*sin(x)",
    "derivative of e**x", 
    "derivative of ln(x)",
    "derivative of (x+1)/(x-1)",
]

for q in cases:
    steps, ans = solve_derivative(q)
    print('QUESTION:', q)
    print('STEPS:')
    for s in steps:
        print('  ', s)
    print('ANSWER:', ans)
    print('---')
