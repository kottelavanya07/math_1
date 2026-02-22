from math_solvers import *
from utils import detect_type, get_hint, preprocess_expression

print("=== Structured Math Solver (Version A) ===")

question = input("\nEnter your question:\n")
question = preprocess_expression(question)
print("DEBUG QUESTION:", question)
q_type = detect_type(question)

try:
    if q_type == "functional_integral":
        steps, answer = solve_functional_integral(question)
    elif q_type == "definite_integral":
        steps, answer = solve_definite_integral(question)
    elif q_type == "indefinite_integral":
        steps, answer = solve_indefinite_integral(question)
    elif q_type == "derivative":
        steps, answer = solve_derivative(question)
    elif q_type == "limit":
        steps, answer = solve_limit(question)
    elif q_type == "determinant":
        steps, answer = solve_determinant(question)
    elif q_type == "equation":
        steps, answer = solve_equation(question)
    elif q_type == "ap":
        steps, answer = solve_ap(question)
    elif q_type == "gp":
        steps, answer = solve_gp(question)
    elif q_type == "probability":
        steps, answer = solve_probability(question)
    elif q_type == "trigonometry":
        steps, answer = solve_trigonometry(question)
    else:
        raise NotImplementedError(f"Question type '{q_type}' is not yet supported.")

    if steps:
        print("\nHint / Steps:")
        for s in steps:
            print(s)
    print("\nFinal Answer:", answer)

except NotImplementedError as nie:
    print("⚠", nie)
except Exception as e:
    print("⚠ Error solving the question:", e)
    exit()