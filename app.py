from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from utils import detect_type, get_hint, preprocess_expression
from math_solvers import *
import traceback

app = Flask(__name__, template_folder='templete', static_folder='static')
CORS(app)

@app.route("/")
def index():
    """Serve the main HTML page"""
    return render_template("index.html")

@app.route("/solve", methods=["POST"])
def solve():
    try:
        data = request.get_json()
        question = data.get("question")

        question = preprocess_expression(question)
        qtype = detect_type(question)

        if qtype == "functional_integral":
            steps, answer = solve_functional_integral(question)
        elif qtype == "definite_integral":
            steps, answer = solve_definite_integral(question)
        elif qtype == "indefinite_integral":
            steps, answer = solve_indefinite_integral(question)
        elif qtype == "derivative":
            steps, answer = solve_derivative(question)
        elif qtype == "equation":
            steps, answer = solve_equation(question)
        elif qtype == "limit":
            steps, answer = solve_limit(question)
        elif qtype == "determinant":
            steps, answer = solve_determinant(question)
        elif qtype == "ap":
            steps, answer = solve_ap(question)
        elif qtype == "gp":
            steps, answer = solve_gp(question)
        elif qtype == "probability":
            steps, answer = solve_probability(question)
        elif qtype == "trigonometry":
            steps, answer = solve_trigonometry(question)
        else:
            # Fallback: try all solvers in order until one returns a non-error answer
            solvers = [
                solve_equation, solve_derivative, solve_definite_integral,
                solve_indefinite_integral, solve_limit, solve_determinant,
                solve_ap, solve_gp, solve_probability, solve_trigonometry,
                solve_functional_integral
            ]
            for fn in solvers:
                try:
                    steps, answer = fn(question)
                    # consider successful if answer is not None and not an error string
                    if answer is not None and not (isinstance(answer, str) and answer.lower().startswith('error')):
                        return jsonify({
                            "hint": get_hint(qtype if qtype != 'unknown' else fn.__name__),
                            "steps": steps,
                            "answer": answer
                        })
                except Exception:
                    continue

            return jsonify({"error": "Unsupported question type or could not parse the question"})

        return jsonify({
            "hint": get_hint(qtype),
            "steps": steps,
            "answer": answer
        })
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)