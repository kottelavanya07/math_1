from math_solvers import solve_equation
from utils import detect_type, preprocess_expression

question = "solve x**2-5*x+6=0"
question = preprocess_expression(question)
qtype = detect_type(question)
print(f"Type: {qtype}")

steps, answer = solve_equation(question)
print(f"Steps: {steps}")
print(f"Answer: {answer}")
print(f"Answer type: {type(answer)}")
