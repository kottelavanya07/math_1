import json

data = [
  {
      "heading": "Matrices and Determinants",
      "subtopics": [
        { "title": "Transpose of a Matrix", "description": "If A is of order m × n, then Aᵀ is n × m. Transpose flips rows into columns.", "formula": "A = \\begin{bmatrix}1 & 2 & 3 \\\\ 4 & 5 & 6\\end{bmatrix} \\Rightarrow A^T = \\begin{bmatrix}1 & 4 \\\\ 2 & 5 \\\\ 3 & 6\\end{bmatrix}" },
        { "title": "Multiplication of Matrices", "description": "A (m×n) and B (n×p) multiply to AB (m×p). Entry (i,j) is dot product of row i and column j.", "formula": "\\begin{bmatrix}a & b \\\\ c & d\\end{bmatrix} \\begin{bmatrix}e & f \\\\ g & h\\end{bmatrix} = \\begin{bmatrix}ae+bg & af+bh \\\\ ce+dg & cf+dh\\end{bmatrix}" },
        { "title": "Determinant of a 2x2 Matrix", "description": "The determinant gives signed area scaling factor.", "formula": "\\begin{vmatrix}a_1 & b_1 \\\\ a_2 & b_2\\end{vmatrix} = a_1b_2 - a_2b_1" },
        { "title": "Determinant of a 3x3 Matrix", "description": "Expansion by first row using minors.", "formula": "\\begin{vmatrix}a_1 & b_1 & c_1 \\\\ a_2 & b_2 & c_2 \\\\ a_3 & b_3 & c_3\\end{vmatrix} = a_1\\begin{vmatrix}b_2 & c_2 \\\\ b_3 & c_3\\end{vmatrix} - b_1\\begin{vmatrix}a_2 & c_2 \\\\ a_3 & c_3\\end{vmatrix} + c_1\\begin{vmatrix}a_2 & b_2 \\\\ a_3 & b_3\\end{vmatrix}" },
        { "title": "Cofactors", "description": "Cofactor Aᵢⱼ = (-1)^(i+j) × Mᵢⱼ, where Mᵢⱼ is the minor.", "formula": "A_{ij} = (-1)^{i+j} M_{ij}" },
        { "title": "Adjoint of a Matrix", "description": "Adj(A) is the transpose of the cofactor matrix of A.", "formula": "\\text{Adj}(A) = (\\text{Cofactor matrix of } A)^T" },
        { "title": "Inverse of a Matrix", "description": "Exists if |A| ≠ 0. Inverse = Adj(A) / |A|.", "formula": "A^{-1} = \\frac{\\text{Adj}(A)}{|A|}" },
        { "title": "Cramer's Rule", "description": "Solve linear systems using determinants.", "formula": "\\begin{aligned}a_1x+b_1y+c_1z &= d_1 \\\\ a_2x+b_2y+c_2z &= d_2 \\\\ a_3x+b_3y+c_3z &= d_3\\end{aligned} \\quad \\Rightarrow \\quad x=\\frac{\\Delta_1}{\\Delta},\\; y=\\frac{\\Delta_2}{\\Delta},\\; z=\\frac{\\Delta_3}{\\Delta}" },
        { "title": "Elementary Row/Column Transformations", "description": "Operations to simplify matrices: swap, scale, add multiple.", "formula": "R_i \\leftrightarrow R_j,\\; C_i \\leftrightarrow C_j \\\\ R_i \\rightarrow kR_i,\\; C_i \\rightarrow kC_i \\\\ R_i \\rightarrow R_i + kR_j,\\; C_i \\rightarrow C_i + kC_j" }
      ]
    },
    {
      "heading": "Number Theory",
      "subtopics": [
        { "title": "Greatest Common Divisor (GCD)", "description": "GCD of a and b, denoted (a,b), is the largest integer dividing both.", "formula": "(a,b) = \\text{GCD}(a,b)" },
        { "title": "Prime Numbers", "description": "Integer p ≥ 2 with only positive divisors 1 and p.", "formula": "p \\ge 2,\\ \\text{prime} \\iff \\text{positive divisors: } 1, p" },
        { "title": "Co-prime Numbers", "description": "Two integers are co-prime if their GCD is 1. Example: 6 and 35.", "formula": "(a,b) = 1" },
        { "title": "Least Common Multiple (LCM)", "description": "LCM(a,b) = ab / GCD(a,b). Smallest number divisible by both.", "formula": "\\text{LCM}(a,b) = \\frac{ab}{(a,b)}" },
        { "title": "Euclidean Algorithm", "description": "Efficient GCD computation via repeated division.", "formula": "\\begin{aligned}a &= q_1 b + r_1 \\\\ b &= q_2 r_1 + r_2 \\\\ &\\vdots \\\\ r_{n-2} &= q_n r_{n-1} + r_n,\\ r_n = 0 \\\\ \\text{GCD} &= r_{n-1}\\end{aligned}" }
      ]
    },
    {
      "heading": "Theory of Equations",
      "subtopics": [
        { "title": "Quadratic Equation", "description": "Standard form, a ≠ 0.", "formula": "ax^2 + bx + c = 0" },
        { "title": "Discriminant", "description": "Determines nature of roots.", "formula": "D = b^2 - 4ac" },
        { "title": "Nature of Roots", "description": "D > 0 → real distinct; D = 0 → real equal; D < 0 → imaginary.", "formula": "D > 0,\\quad D = 0,\\quad D < 0" },
        { "title": "Quadratic Formula", "description": "Roots formula.", "formula": "x = \\frac{-b \\pm \\sqrt{b^2 - 4ac}}{2a}" },
        { "title": "Equation in Terms of Roots", "description": "If α, β are roots, the equation is (x-α)(x-β)=0.", "formula": "x^2 - (\\alpha+\\beta)x + \\alpha\\beta = 0" },
        { "title": "Cubic Equation", "description": "General cubic with real coefficients: at least one real root.", "formula": "ax^3 + bx^2 + cx + d = 0" }
      ]
    },
    {
      "heading": "Partial Fractions",
      "subtopics": [
        { "title": "Introduction", "description": "Partial fraction decomposition: reverse of combining fractions using LCM.", "formula": "\\frac{3}{x+2} + \\frac{2}{x-1} = \\frac{5x+1}{(x+2)(x-1)}" },
        { "title": "Definition", "description": "Splitting a rational fraction P(x)/Q(x) into simpler fractions based on denominator factors.", "formula": "\\frac{P(x)}{Q(x)}" },
        { "title": "Proper Fraction", "description": "Degree of numerator < degree of denominator.", "formula": "\\deg(f(x)) < \\deg(g(x))" },
        { "title": "Improper Fraction", "description": "Degree of numerator ≥ degree of denominator. Reduce by division.", "formula": "\\deg(f(x)) \\ge \\deg(g(x))" },
        { "title": "Improper Fraction Reduction", "description": "Improper fraction = polynomial + proper fraction.", "formula": "\\frac{f(x)}{g(x)} = \\text{polynomial} + \\frac{r(x)}{g(x)}" },
        { "title": "Type (i): Linear Distinct Factors", "description": "Denominator: (ax+b)(cx+d) → A/(ax+b) + B/(cx+d).", "formula": "\\frac{P(x)}{(ax+b)(cx+d)} = \\frac{A}{ax+b} + \\frac{B}{cx+d}" },
        { "title": "Example – Linear Distinct Factors", "description": "Find constants A, B.", "formula": "\\frac{5x+4}{(2x-1)(x+3)} = \\frac{A}{2x-1} + \\frac{B}{x+3}" },
        { "title": "Another Example – Linear Distinct", "description": "Standard decomposition.", "formula": "\\frac{x+1}{(x+2)(x-3)} = \\frac{A}{x+2} + \\frac{B}{x-3}" },
        { "title": "Type (ii): Linear Repeated Factors", "description": "For (ax+b)^n, include fractions with denominators (ax+b)^1,...,(ax+b)^n.", "formula": "\\frac{P(x)}{(ax+b)^n} = \\frac{A_1}{ax+b} + \\frac{A_2}{(ax+b)^2} + \\cdots + \\frac{A_n}{(ax+b)^n}" },
        { "title": "Example – Repeated Factors", "description": "Denominator contains (x+2)² and distinct linear (x-3).", "formula": "\\frac{x^2-1}{(x+2)^2(x-3)} = \\frac{A}{x+2} + \\frac{B}{(x+2)^2} + \\frac{C}{x-3}" },
        { "title": "Type (iii): Non-Factorizable Quadratic Factors", "description": "For irreducible quadratic ax²+bx+c, numerator Ax+B.", "formula": "\\frac{P(x)}{(ax^2+bx+c)(\\text{linear})} = \\frac{Ax+B}{ax^2+bx+c} + \\frac{C}{\\text{linear}}" },
        { "title": "Example – Quadratic Factor", "description": "Irreducible quadratic x²+4 and linear factor.", "formula": "\\frac{x-1}{(x^2+4)(x-3)} = \\frac{Ax+B}{x^2+4} + \\frac{C}{x-3}" }
      ]
    },
    {
      "heading": "Series Expansions",
      "subtopics": [
        { "title": "Exponential Function", "description": "Maclaurin series of e^x.", "formula": "e^x = \\sum_{n=0}^{\\infty} \\frac{x^n}{n!} = 1 + x + \\frac{x^2}{2!} + \\frac{x^3}{3!} + \\frac{x^4}{4!} + \\cdots" },
        { "title": "Exponential Negative", "description": "Replace x with -x.", "formula": "e^{-x} = \\sum_{n=0}^{\\infty} (-1)^n \\frac{x^n}{n!} = 1 - x + \\frac{x^2}{2!} - \\frac{x^3}{3!} + \\cdots" },
        { "title": "Sine Function", "description": "Odd powers, alternating signs.", "formula": "\\sin x = \\sum_{n=0}^{\\infty} (-1)^n \\frac{x^{2n+1}}{(2n+1)!} = x - \\frac{x^3}{3!} + \\frac{x^5}{5!} - \\frac{x^7}{7!} + \\cdots" },
        { "title": "Cosine Function", "description": "Even powers, alternating signs.", "formula": "\\cos x = \\sum_{n=0}^{\\infty} (-1)^n \\frac{x^{2n}}{(2n)!} = 1 - \\frac{x^2}{2!} + \\frac{x^4}{4!} - \\frac{x^6}{6!} + \\cdots" },
        { "title": "Hyperbolic Cosine", "description": "Even powers, all positive.", "formula": "\\cosh x = \\sum_{n=0}^{\\infty} \\frac{x^{2n}}{(2n)!} = 1 + \\frac{x^2}{2!} + \\frac{x^4}{4!} + \\cdots = \\frac{e^x + e^{-x}}{2}" },
        { "title": "Hyperbolic Sine", "description": "Odd powers, all positive.", "formula": "\\sinh x = \\sum_{n=0}^{\\infty} \\frac{x^{2n+1}}{(2n+1)!} = x + \\frac{x^3}{3!} + \\frac{x^5}{5!} + \\cdots = \\frac{e^x - e^{-x}}{2}" },
        { "title": "Logarithmic Expansion", "description": "Valid for |x| < 1.", "formula": "\\ln(1+x) = \\sum_{n=1}^{\\infty} (-1)^{n+1} \\frac{x^n}{n} = x - \\frac{x^2}{2} + \\frac{x^3}{3} - \\frac{x^4}{4} + \\cdots" },
        { "title": "Binomial Expansion (1+x)^n", "description": "General binomial theorem for any real n.", "formula": "(1+x)^n = 1 + nx + \\frac{n(n-1)}{2!}x^2 + \\frac{n(n-1)(n-2)}{3!}x^3 + \\cdots" },
        { "title": "Binomial Expansion (1-x)^n", "description": "Alternating signs.", "formula": "(1-x)^n = 1 - nx + \\frac{n(n-1)}{2!}x^2 - \\frac{n(n-1)(n-2)}{3!}x^3 + \\cdots" },
        { "title": "(1-x)^(-n)", "description": "Negative binomial expansion.", "formula": "(1-x)^{-n} = 1 + nx + \\frac{n(n+1)}{2!}x^2 + \\frac{n(n+1)(n+2)}{3!}x^3 + \\cdots" },
        { "title": "(1+x)^(-n)", "description": "Alternating negative binomial.", "formula": "(1+x)^{-n} = 1 - nx + \\frac{n(n+1)}{2!}x^2 - \\frac{n(n+1)(n+2)}{3!}x^3 + \\cdots" },
        { "title": "1/(1-x)", "description": "Geometric series, |x|<1.", "formula": "\\frac{1}{1-x} = 1 + x + x^2 + x^3 + \\cdots" },
        { "title": "1/(1+x)", "description": "Alternating geometric series.", "formula": "\\frac{1}{1+x} = 1 - x + x^2 - x^3 + \\cdots" },
        { "title": "(1-x)^(-2)", "description": "Derived from differentiating geometric series.", "formula": "(1-x)^{-2} = 1 + 2x + 3x^2 + 4x^3 + \\cdots" },
        { "title": "(1+x)^(-2)", "description": "Alternating squares.", "formula": "(1+x)^{-2} = 1 - 2x + 3x^2 - 4x^3 + \\cdots" },
        { "title": "(1-x)^(-3)", "description": "Triangular numbers coefficients.", "formula": "(1-x)^{-3} = 1 + 3x + 6x^2 + 10x^3 + \\cdots" },
        { "title": "(1+x)^(-3)", "description": "Alternating triangular numbers.", "formula": "(1+x)^{-3} = 1 - 3x + 6x^2 - 10x^3 + \\cdots" }
      ]
    },
    {
      "heading": "Summation Formulae",
      "subtopics": [
        { "title": "Sum of Natural Numbers", "formula": "\\sum_{k=1}^{n} k = \\frac{n(n+1)}{2}", "description": "Sum of first n natural numbers." },
        { "title": "Sum of Squares", "formula": "\\sum_{k=1}^{n} k^2 = \\frac{n(n+1)(2n+1)}{6}", "description": "Sum of squares of first n natural numbers." },
        { "title": "Sum of Cubes", "formula": "\\sum_{k=1}^{n} k^3 = \\frac{n^2(n+1)^2}{4}", "description": "Sum of cubes equals square of sum of natural numbers." }
      ]
    },
    {
      "heading": "Geometric Series",
      "subtopics": [
        { "title": "Sum of n Terms", "formula": "S_n = \\frac{a(1-r^n)}{1-r}, \\quad r \\neq 1", "description": "Finite geometric series." },
        { "title": "Alternative Form", "formula": "S_n = \\frac{a(r^n-1)}{r-1}", "description": "Used when r > 1." },
        { "title": "Infinite Geometric Series", "formula": "S_{\\infty} = \\frac{a}{1-r}, \\quad |r| < 1", "description": "Converges only when |r| < 1." }
      ]
    },
    {
      "heading": "Algebraic Identities",
      "subtopics": [
        { "title": "(a ± b)^2", "formula": "(a \\pm b)^2 = a^2 \\pm 2ab + b^2", "description": "Square of sum/difference." },
        { "title": "Difference of Squares", "formula": "a^2 - b^2 = (a+b)(a-b)", "description": "Factorization." },
        { "title": "a^2 + b^2 Forms", "formula": "a^2 + b^2 = (a+b)^2 - 2ab = (a-b)^2 + 2ab", "description": "Alternate identity." },
        { "title": "Sum/Difference of Cubes", "formula": "a^3 \\pm b^3 = (a \\pm b)(a^2 \\mp ab + b^2)", "description": "Cubic factorization." },
        { "title": "(a ± b)^3", "formula": "(a \\pm b)^3 = a^3 \\pm 3a^2b + 3ab^2 \\pm b^3", "description": "Cube expansion." },
        { "title": "Special Symmetric Identity", "formula": "a^3 + b^3 + c^3 - 3abc = (a+b+c)(a^2+b^2+c^2 - ab - bc - ca)", "description": "Important factorization." }
      ]
    },
    {
      "heading": "Simple Interest and Compound Interest",
      "subtopics": [
        { "title": "Simple Interest", "description": "Simple interest is calculated on the principal, or the original amount of the loan.", "formula": "I = \\frac{PRT}{100} \\quad \\text{where } P \\text{ is the principal amount, } R \\text{ is the rate of interest and } T \\text{ is the time period.}" },
        { "title": "Compound Interest", "description": "Compound Interest is calculated on the principal amount and previous interest.", "formula": "\\text{C.I.} = P \\left[ \\left(1 + \\frac{r}{100} \\right)^n - 1 \\right] \\\\ \\text{where } P \\text{ is the principal amount, } r \\text{ is the rate of interest compounded annually and } n \\text{ is the number of years.}" },
        { "title": "Total Amount (Compounded Yearly)", "description": "The total amount when the interest is compounded yearly:", "formula": "A = P \\left(1 + \\frac{r}{100} \\right)^n" },
        { "title": "Different Rates for Successive Years", "description": "The total amount when the rates of interest for successive years are different:", "formula": "A = P \\left(1 + \\frac{r_1}{100}\\right) \\left(1 + \\frac{r_2}{100}\\right) \\left(1 + \\frac{r_3}{100}\\right) \\cdots \\\\ \\text{where } r_1, r_2, r_3, \\ldots \\text{ are the rates of interest for the successive years.}" }
      ]
    },
    {
      "heading": "Permutation and Combination",
      "subtopics": [
        { "title": "Factorial", "description": "If n is a positive integer, then factorial n denoted by n! is defined as:", "formula": "n! = n(n-1)(n-2) \\cdots 3 \\cdot 2 \\cdot 1" },
        { "title": "Permutations", "description": "The number of permutations (arrangements) of n objects taken r at a time is determined by:", "formula": "^nP_r = n(n-1)(n-2) \\cdots (n-r+1) = \\frac{n!}{(n-r)!}" },
        { "title": "Combinations", "description": "The number of combinations (selection) of n objects taken r at a time is determined by:", "formula": "^nC_r = \\frac{n(n-1)(n-2) \\cdots (n-r+1)}{r(r-1)(r-2) \\cdots 3 \\cdot 2 \\cdot 1} = \\frac{n!}{r!(n-r)!}" },
        { "title": "Important Identities", "description": "Important properties of combinations:", "formula": "^nC_r = ^nC_{n-r}, \\quad ^nC_n = ^nC_0 = 1" }
      ]
    },
    {
      "heading": "Probability and Statistics",
      "subtopics": [
        { "title": "Probability", "description": "If S is the sample space, A and B are any two events, then:", "formula": "P(A) = \\frac{n(A)}{n(S)}" },
        { "title": "Addition Theorem of Probability", "description": "For any two events A and B:", "formula": "P(A \\text{ or } B) = P(A) + P(B) - P(A \\text{ and } B)" },
        { "title": "Mutually Exclusive Events", "description": "If events are mutually exclusive:", "formula": "P(A \\text{ or } B) = P(A) + P(B)" },
        { "title": "Conditional Probability", "description": "Conditional probability of B given A:", "formula": "P(A \\text{ and } B) = P(A) \\times P(B|A)" },
        { "title": "Independent Events", "description": "If A and B are independent events:", "formula": "P(A \\text{ and } B) = P(A) \\times P(B)" },
        { "title": "Baye's Theorem", "description": "If E₁, E₂, ... , Eₙ are n non-empty events which constitute a partition of sample space S and A is any event, then:", "formula": "P(E_i|A) = \\frac{P(E_i) P(A|E_i)}{\\sum_{j=1}^{n} P(E_j) P(A|E_j)}" },
        { "title": "Mean (Ungrouped Data)", "description": "Mean for a given data x₁, x₂, ..., xₙ:", "formula": "E(X) = \\bar{X} = \\frac{1}{n} \\sum_{i=1}^{n} x_i" },
        { "title": "Variance (Ungrouped Data)", "description": "Variance for a given data x₁, x₂, ..., xₙ:", "formula": "\\sigma^2 = \\frac{1}{n} \\sum_{i=1}^{n} (x_i - \\bar{X})^2" },
        { "title": "Mean (Frequency Distribution)", "description": "For a given data x₁, x₂, ..., xₙ with frequencies f₁, f₂, ..., fₙ:", "formula": "\\bar{X} = \\frac{\\sum_{i=1}^{n} x_i f_i}{N} \\quad \\text{where } N = \\sum_{i=1}^{n} f_i" },
        { "title": "Variance (Frequency Distribution)", "description": "Variance for a frequency distribution:", "formula": "\\sigma^2 = \\frac{\\sum_{i=1}^{n} (x_i - \\bar{X})^2 f_i}{N}" }
      ]
    },
    {
      "heading": "Trigonometry",
      "subtopics": [
        { "title": "Sine ", "description": "sin x = (sin x)/(cos x)", "formula": "\\sin x = \\frac{\\sin x}{\\cos x}" },
        { "title": "Cosine reciprocal", "description": "cos x = 1/sin x ", "formula": "\\cos x = \\frac{1}{\\sin x}" },
        { "title": "Secant ", "description": "sec x = 1/cos x.", "formula": "\\sec x = \\frac{1}{\\cos x}" },
        { "title": "Cotangent ", "description": "cot x = 1/tan x = cos x/sin x.", "formula": "\\cot x = \\frac{1}{\\tan x} = \\frac{\\cos x}{\\sin x}" },
        { "title": "Cosecant ", "description": "cosec x = 1/sin x", "formula": "\\cosec x = \\frac{1}{\\sin x}" },
        { "title": "Pythagorean Identity I", "description": "sin²x + cos²x = 1.", "formula": "\\sin^2 x + \\cos^2 x = 1" },
        { "title": "Pythagorean Identity II", "description": "1 + tan²x = sec²x.", "formula": "1 + \\tan^2 x = \\sec^2 x" },
        { "title": "Pythagorean Identity III", "description": "1 + cot²x = cosec²x.", "formula": "1 + \\cot^2 x = \\cosec^2 x" },
        { "title": "Even-Odd: sine", "description": "sin(-x) = -sin x.", "formula": "\\sin(-x) = -\\sin x" },
        { "title": "Even-Odd: cosine", "description": "cos(-x) = cos x.", "formula": "\\cos(-x) = \\cos x" },
        { "title": "Even-Odd: tangent", "description": "tan(-x) = -tan x.", "formula": "\\tan(-x) = -\\tan x" },
        { "title": "Sum: sin(x+y)", "description": "Sine addition formula.", "formula": "\\sin(x+y) = \\sin x \\cos y + \\cos x \\sin y" },
        { "title": "Difference: sin(x-y)", "description": "Sine subtraction formula.", "formula": "\\sin(x-y) = \\sin x \\cos y - \\cos x \\sin y" },
        { "title": "Sum: cos(x+y)", "description": "Cosine addition formula.", "formula": "\\cos(x+y) = \\cos x \\cos y - \\sin x \\sin y" },
        { "title": "Difference: cos(x-y)", "description": "Cosine subtraction formula.", "formula": "\\cos(x-y) = \\cos x \\cos y + \\sin x \\sin y" },
        { "title": "Sum: tan(x+y)", "description": "Tangent addition formula.", "formula": "\\tan(x+y) = \\frac{\\tan x + \\tan y}{1 - \\tan x \\tan y}" },
        { "title": "Difference: tan(x-y)", "description": "Tangent subtraction formula.", "formula": "\\tan(x-y) = \\frac{\\tan x - \\tan y}{1 + \\tan x \\tan y}" },
        { "title": "Sum: cot(x+y)", "description": "Cotangent addition formula.", "formula": "\\cot(x+y) = \\frac{\\cot x \\cot y - 1}{\\cot x + \\cot y}" },
        { "title": "Difference: cot(x-y)", "description": "Cotangent subtraction formula.", "formula": "\\cot(x-y) = \\frac{\\cot x \\cot y + 1}{\\cot y - \\cot x}" },
        { "title": "tan(π/4 + x)", "description": "Special angle formula.", "formula": "\\tan\\left(\\frac{\\pi}{4} + x\\right) = \\frac{1+\\tan x}{1-\\tan x}" },
        { "title": "tan(π/4 - x)", "description": "Special angle formula.", "formula": "\\tan\\left(\\frac{\\pi}{4} - x\\right) = \\frac{1-\\tan x}{1+\\tan x}" },
        { "title": "Double angle: sin2x", "description": "sin2x = 2 sinx cosx = 2tanx/(1+tan²x).", "formula": "\\sin 2x = 2\\sin x \\cos x = \\frac{2\\tan x}{1+\\tan^2 x}" },
        { "title": "Double angle: cos2x", "description": "cos2x = cos²x - sin²x = 2cos²x -1 = 1-2sin²x = (1-tan²x)/(1+tan²x).", "formula": "\\cos 2x = \\cos^2 x - \\sin^2 x = 2\\cos^2 x - 1 = 1 - 2\\sin^2 x = \\frac{1-\\tan^2 x}{1+\\tan^2 x}" },
        { "title": "Double angle: tan2x", "description": "tan2x formula.", "formula": "\\tan 2x = \\frac{2\\tan x}{1-\\tan^2 x}" },
        { "title": "Power reduction: cos²x", "description": "cos²x = (1+cos2x)/2.", "formula": "\\cos^2 x = \\frac{1+\\cos 2x}{2}" },
        { "title": "Power reduction: sin²x", "description": "sin²x = (1-cos2x)/2.", "formula": "\\sin^2 x = \\frac{1-\\cos 2x}{2}" },
        { "title": "Triple angle: sin3x", "description": "sin3x = 3sinx - 4sin³x.", "formula": "\\sin 3x = 3\\sin x - 4\\sin^3 x" },
        { "title": "Triple angle: cos3x", "description": "cos3x = 4cos³x - 3cosx.", "formula": "\\cos 3x = 4\\cos^3 x - 3\\cos x" },
        { "title": "Triple angle: tan3x", "description": "tan3x formula.", "formula": "\\tan 3x = \\frac{3\\tan x - \\tan^3 x}{1-3\\tan^2 x}" },
        { "title": "Product-to-sum: sinx cosy", "description": "With condition x > y.", "formula": "\\sin x \\cos y = \\frac{1}{2}[\\sin(x+y)+\\sin(x-y)], \\text{ if } x > y" },
        { "title": "Product-to-sum: cosx siny", "description": "With condition x > y.", "formula": "\\cos x \\sin y = \\frac{1}{2}[\\sin(x+y)-\\sin(x-y)], \\text{ if } x > y" },
        { "title": "Product-to-sum: cosx cosy", "description": "No condition.", "formula": "\\cos x \\cos y = \\frac{1}{2}[\\cos(x+y)+\\cos(x-y)]" },
        { "title": "Product-to-sum: sinx siny", "description": "Negative sign included.", "formula": "\\sin x \\sin y = -\\frac{1}{2}[\\cos(x+y)-\\cos(x-y)]" },
        { "title": "Sum-to-product: sin x + sin y", "description": "Sum of sines.", "formula": "\\sin x + \\sin y = 2\\sin\\frac{x+y}{2}\\cos\\frac{x-y}{2}" },
        { "title": "Sum-to-product: sin x - sin y", "description": "Difference of sines.", "formula": "\\sin x - \\sin y = 2\\sin\\frac{x-y}{2}\\cos\\frac{x+y}{2}" },
        { "title": "Sum-to-product: cos x + cos y", "description": "Sum of cosines.", "formula": "\\cos x + \\cos y = 2\\cos\\frac{x+y}{2}\\cos\\frac{x-y}{2}" },
        { "title": "Sum-to-product: cos x - cos y", "description": "Difference of cosines.", "formula": "\\cos x - \\cos y = -2\\sin\\frac{x+y}{2}\\sin\\frac{x-y}{2}" },
        { "title": "Standard Angles Table", "description": "Values of sine, cosine, tangent for standard angles 0°, 15°, 30°, 45°, 60°, 75°, 90°.", "formula": "TABLE_PLACEHOLDER_STD_ANGLES" },
        { "title": "Allied Angles Table", "description": "Trigonometric ratios for allied angles.", "formula": "TABLE_PLACEHOLDER_ALLIED" },
        { "title": "General Solutions – sin x = 0", "description": "If sin x = 0, then x = nπ, n ∈ Z.", "formula": "\\sin x = 0 \\Rightarrow x = n\\pi,\\; n \\in \\mathbb{Z}" },
        { "title": "General Solutions – cos x = 0", "description": "If cos x = 0, then x = (2n+1)π/2, n ∈ Z.", "formula": "\\cos x = 0 \\Rightarrow x = \\frac{(2n+1)\\pi}{2},\\; n \\in \\mathbb{Z}" },
        { "title": "General Solutions – tan x = 0", "description": "If tan x = 0, then x = nπ, n ∈ Z.", "formula": "\\tan x = 0 \\Rightarrow x = n\\pi,\\; n \\in \\mathbb{Z}" },
        { "title": "sin(nπ) = 0", "description": "Sine of integer multiples of π.", "formula": "\\sin(n\\pi) = 0,\\; n \\in \\mathbb{Z}" },
        { "title": "cos(nπ) = (-1)^n", "description": "Cosine of integer multiples of π.", "formula": "\\cos(n\\pi) = (-1)^n,\\; n \\in \\mathbb{Z}" },
        { "title": "sin((2n+1)π/2) = (-1)^n", "description": "Sine of odd multiples of π/2.", "formula": "\\sin(2n+1)\\frac{\\pi}{2} = (-1)^n,\\; n \\in \\mathbb{Z}" },
        { "title": "cos((2n+1)π/2) = 0", "description": "Cosine of odd multiples of π/2.", "formula": "\\cos(2n+1)\\frac{\\pi}{2} = 0,\\; n \\in \\mathbb{Z}" },
        { "title": "General solution – sin x = k", "description": "If sin x = k, then x = nπ + (-1)ⁿ a, n∈Z.", "formula": "x = n\\pi + (-1)^n a,\\; n \\in \\mathbb{Z}" },
        { "title": "General solution – cos x = k", "description": "If cos x = k, then x = 2nπ ± a, n∈Z.", "formula": "x = 2n\\pi \\pm a,\\; n \\in \\mathbb{Z}" },
        { "title": "General solution – tan x = k", "description": "If tan x = k, then x = nπ + a, n∈Z.", "formula": "x = n\\pi + a,\\; n \\in \\mathbb{Z}" },
        { "title": "Secant, Cosecant, Cotangent", "description": "Reciprocal relations.", "formula": "\\sec x = \\frac{1}{\\cos x},\\; \\csc x = \\frac{1}{\\sin x},\\; \\cot x = \\frac{1}{\\tan x} = \\frac{\\cos x}{\\sin x}" }
      ]
    },
    {
      "heading": "Inverse Trigonometric Functions",
      "subtopics": [
        { "title": "Domain and Range Table", "description": "Complete table of inverse trigonometric functions with domain and range", "formula": "TABLE_PLACEHOLDER_INVERSE_DOMAIN" },
        { "title": "Negative Arguments", "description": "Properties of inverse functions with -x", "formula": "\\sin^{-1}(-x) = -\\sin^{-1}x, \\quad \\cos^{-1}(-x) = \\pi - \\cos^{-1}x, \\quad \\tan^{-1}(-x) = -\\tan^{-1}x" },
        { "title": "Negative Arguments (cot, csc, sec)", "description": "Properties for other inverse functions", "formula": "\\cot^{-1}(-x) = \\pi - \\cot^{-1}x, \\quad \\csc^{-1}(-x) = -\\csc^{-1}x, \\quad \\sec^{-1}(-x) = \\pi - \\sec^{-1}x" },
        { "title": "Reciprocal Arguments", "description": "sin⁻¹(1/x) = csc⁻¹x, cos⁻¹(1/x) = sec⁻¹x", "formula": "\\sin^{-1}\\left(\\frac{1}{x}\\right) = \\csc^{-1}x, \\quad \\cos^{-1}\\left(\\frac{1}{x}\\right) = \\sec^{-1}x" },
        { "title": "tan⁻¹(1/x) piecewise", "description": "For x>0 and x<0", "formula": "\\tan^{-1}\\left(\\frac{1}{x}\\right) = \\cot^{-1}x,\\; x > 0 \\quad = -\\pi + \\cot^{-1}x,\\; x < 0" },
        { "title": "Addition Formula", "description": "tan⁻¹x ± tan⁻¹y", "formula": "\\tan^{-1}x \\pm \\tan^{-1}y = \\tan^{-1}\\left(\\frac{x \\pm y}{1 \\mp xy}\\right)" },
        { "title": "Complementary Relations", "description": "π/2 relationships", "formula": "\\sin^{-1}x + \\cos^{-1}x = \\frac{\\pi}{2}, \\quad \\tan^{-1}x + \\cot^{-1}x = \\frac{\\pi}{2}, \\quad \\sec^{-1}x + \\csc^{-1}x = \\frac{\\pi}{2}" },
        { "title": "2tan⁻¹x identities", "description": "Three equivalent forms", "formula": "2\\tan^{-1}x = \\sin^{-1}\\left(\\frac{2x}{1+x^2}\\right) = \\cos^{-1}\\left(\\frac{1-x^2}{1+x^2}\\right) = \\tan^{-1}\\left(\\frac{2x}{1-x^2}\\right)" }
      ]
    },
    {
      "heading": "Complex Numbers",
      "subtopics": [
        { "title": "Definition", "description": "A complex number z is of the form a + ib with a,b∈ℝ, i² = -1.", "formula": "z = a + ib, \\quad i^2 = -1" },
        { "title": "Real and Imaginary Parts", "description": "Real part a, imaginary part b", "formula": "\\Re(z) = a, \\quad \\Im(z) = b" },
        { "title": "Powers of i – Table", "formula": "TABLE_PLACEHOLDER_I_POWERS", "description": "Table of powers of i" },
        { "title": "General Powers of i", "description": "Pattern for i^(4n), i^(4n+1), i^(4n+2), i^(4n+3)", "formula": "i^{4n}=1,\\; i^{4n+1}=i,\\; i^{4n+2}=-1,\\; i^{4n+3}=-i" },
        { "title": "Conjugate", "description": "If z = a+ib, then conjugate is a-ib", "formula": "\\overline{z} = a - ib" },
        { "title": "Modulus", "description": "|z| = √(a² + b²)", "formula": "|z| = \\sqrt{a^2 + b^2}" },
        { "title": "Modulus Property", "description": "z multiplied by its conjugate gives |z|²", "formula": "z\\overline{z} = a^2 + b^2 = |z|^2" },
        { "title": "Polar Form", "description": "z = r(cosθ + i sinθ), r = √(a²+b²), θ = tan⁻¹(b/a)", "formula": "z = r(\\cos\\theta + i\\sin\\theta), \\quad r = \\sqrt{a^2+b^2}, \\quad \\theta = \\tan^{-1}\\left(\\frac{b}{a}\\right)" },
        { "title": "Exponential Form", "description": "Euler form", "formula": "z = a+ib = re^{i\\theta}" },
        { "title": "Trigonometric functions via exponential", "description": "cosθ = (e^{iθ}+e^{-iθ})/2, sinθ = (e^{iθ}−e^{-iθ})/(2i)", "formula": "\\cos\\theta = \\frac{e^{i\\theta}+e^{-i\\theta}}{2}, \\quad \\sin\\theta = \\frac{e^{i\\theta}-e^{-i\\theta}}{2i}" },
        { "title": "Equation of a circle", "description": "Circle centered at A(a) with radius r", "formula": "|z - a| = r" },
        { "title": "De Moivre's Theorem", "description": "Power of complex number in polar form", "formula": "z^n = [r(\\cos\\theta + i\\sin\\theta)]^n = r^n(\\cos n\\theta + i\\sin n\\theta)" }
      ]
    },
    {
      "heading": "Coordinate Geometry",
      "subtopics": [
        { "title": "Slope of a Line (Angle Form)", "description": "The slope of a straight line inclined at an angle θ with the positive x-axis is:", "formula": "m = tan(θ)" },
        { "title": "Slope of a Line (Two Point Form)", "description": "The slope of a straight line passing through the points (x₁, y₁) and (x₂, y₂) is:", "formula": "m = (y₂ - y₁) / (x₂ - x₁)" },
        { "title": "Slope-Intercept Form", "description": "The equation of straight line in slope–intercept form:", "formula": "y = mx + c" },
        { "title": "Point-Slope Form", "description": "The equation of the line in slope–point form:", "formula": "y - y₁ = m(x - x₁)" },
        { "title": "Equation of x-axis", "description": "The equation of x-axis:", "formula": "y = 0" },
        { "title": "Equation of y-axis", "description": "The equation of y-axis:", "formula": "x = 0" },
        { "title": "Line Parallel to x-axis", "description": "The equation of the line parallel to x-axis at a distance c from it:", "formula": "y = c" },
        { "title": "Line Parallel to y-axis", "description": "The equation of the line parallel to y-axis at a distance a from it:", "formula": "x = a" },
        { "title": "Distance Between Two Points (3D)", "description": "The distance between the points A(x₁, y₁, z₁) and B(x₂, y₂, z₂) is:", "formula": "√[(x₂ - x₁)² + (y₂ - y₁)² + (z₂ - z₁)²]" },
        { "title": "Equation of Line Joining Two Points (3D)", "description": "The equation of the straight line joining the points A(x₁, y₁, z₁) and B(x₂, y₂, z₂) is:", "formula": "(x - x₁)/(x₂ - x₁) = (y - y₁)/(y₂ - y₁) = (z - z₁)/(z₂ - z₁)" },
        { "title": "Intercept Form of a Line (3D)", "description": "The equation of the straight line in intercept form is:", "formula": "x/a + y/b + z/c = 1" }
      ]
    },
    {
      "heading": "Vectors",
      "subtopics": [
        { "title": "Unit Vector in the Direction of a Vector", "description": "The unit vector in the direction of a = a1 i + a2 j + a3 k is:", "formula": "a_hat = a / |a|, where |a| = sqrt(a1^2 + a2^2 + a3^2)" },
        { "title": "Scalar (Dot) Product Definition", "description": "The scalar (dot) product of two non-zero vectors a and b is:", "formula": "a . b = |a||b| cos(theta)" },
        { "title": "Dot Product in Component Form", "description": "If a = a1 i + a2 j + a3 k and b = b1 i + b2 j + b3 k then:", "formula": "a . b = a1b1 + a2b2 + a3b3" },
        { "title": "Projection of a Vector", "description": "The projection of a vector a on another vector b is:", "formula": "Projection = (a . b) / |b|" },
        { "title": "Vector (Cross) Product Definition", "description": "The vector (cross) product of two non-zero vectors a and b is:", "formula": "a x b = |a||b| sin(theta) n_hat, where n_hat is a unit vector perpendicular to both a and b" },
        { "title": "Cross Product in Determinant Form", "description": "If a = a1 i + a2 j + a3 k and b = b1 i + b2 j + b3 k then:", "formula": "a x b = det([[i, j, k], [a1, a2, a3], [b1, b2, b3]])" },
        { "title": "Scalar Triple Product", "description": "The scalar triple product of three non-zero vectors a, b and c is:", "formula": "[a b c] = a . (b x c) = det([[a1, a2, a3], [b1, b2, b3], [c1, c2, c3]])" },
        { "title": "Important Dot Product Properties", "description": "Important identities involving dot product:", "formula": "a . b = 0 <=> a perpendicular b ; a . a = |a|^2 ; cos(theta) = (a . b) / (|a||b|)" },
        { "title": "Important Cross Product Properties", "description": "Important identities involving cross product:", "formula": "a x b = 0 <=> a parallel b ; i x j = k ; j x k = i ; k x i = j ; sin(theta) = |a x b| / (|a||b|)" }
      ]
    },
    {
      "heading": "Differentiation",
      "subtopics": [
        { "title": "Definition of Derivative", "description": "", "formula": "f'(x)=\\frac{d}{dx}[f(x)] = \\lim_{h \\to 0} \\frac{f(x+h)-f(x)}{h}" },
        { "title": "Derivative of Constant Multiple", "description": "", "formula": "\\frac{d}{dx}[c f(x)] = c \\frac{d}{dx}[f(x)] = c f'(x)" },
        { "title": "Derivative of Sum/Difference", "description": "", "formula": "\\frac{d}{dx}[f(x) \\pm g(x)] = \\frac{d}{dx}[f(x)] \\pm \\frac{d}{dx}[g(x)]" },
        { "title": "Product Rule", "description": "", "formula": "\\frac{d}{dx}[f(x)g(x)] = g(x)\\frac{d}{dx}[f(x)] + f(x)\\frac{d}{dx}[g(x)]" },
        { "title": "Quotient Rule", "description": "", "formula": "\\frac{d}{dx}\\left(\\frac{f(x)}{g(x)}\\right) = \\frac{g(x)\\frac{d}{dx}f(x) - f(x)\\frac{d}{dx}g(x)}{[g(x)]^2}" },
        { "title": "Chain Rule", "description": "", "formula": "\\frac{dy}{dx} = \\frac{dy}{du} \\cdot \\frac{du}{dx}" },
        { "title": "Derivative of Constant", "description": "", "formula": "\\frac{d}{dx}(c) = 0" },
        { "title": "Power Rule", "description": "", "formula": "\\frac{d}{dx}(x^n) = nx^{n-1}" },
        { "title": "Derivative of e^{ax}", "description": "", "formula": "\\frac{d}{dx}(e^{ax}) = a e^{ax}" },
        { "title": "Derivative of a^x", "description": "", "formula": "\\frac{d}{dx}(a^x) = a^x \\ln a" },
        { "title": "Derivative of ln x", "description": "", "formula": "\\frac{d}{dx}(\\ln x) = \\frac{1}{x}" },
        { "title": "Derivative of log_a x", "description": "", "formula": "\\frac{d}{dx}(\\log_a x) = \\frac{1}{x \\ln a}" },
        { "title": "Derivative of 1/x", "description": "", "formula": "\\frac{d}{dx}\\left(\\frac{1}{x}\\right) = -\\frac{1}{x^2}" },
        { "title": "Derivative of √x", "description": "", "formula": "\\frac{d}{dx}(\\sqrt{x}) = \\frac{1}{2\\sqrt{x}}" },
        { "title": "Derivative of sin(ax)", "description": "", "formula": "\\frac{d}{dx}(\\sin ax) = a \\cos ax" },
        { "title": "Derivative of cos(ax)", "description": "", "formula": "\\frac{d}{dx}(\\cos ax) = -a \\sin ax" },
        { "title": "Derivative of tan(ax)", "description": "", "formula": "\\frac{d}{dx}(\\tan ax) = a \\sec^2 ax" },
        { "title": "Derivative of cot(ax)", "description": "", "formula": "\\frac{d}{dx}(\\cot ax) = -a \\csc^2 ax" },
        { "title": "Derivative of sec(ax)", "description": "", "formula": "\\frac{d}{dx}(\\sec ax) = a \\sec ax \\tan ax" },
        { "title": "Derivative of csc(ax)", "description": "", "formula": "\\frac{d}{dx}(\\csc ax) = -a \\csc ax \\cot ax" },
        { "title": "Derivative of sin⁻¹x", "description": "", "formula": "\\frac{d}{dx}(\\sin^{-1} x) = \\frac{1}{\\sqrt{1-x^2}}" },
        { "title": "Derivative of cos⁻¹x", "description": "", "formula": "\\frac{d}{dx}(\\cos^{-1} x) = -\\frac{1}{\\sqrt{1-x^2}}" },
        { "title": "Derivative of tan⁻¹x", "description": "", "formula": "\\frac{d}{dx}(\\tan^{-1} x) = \\frac{1}{1+x^2}" },
        { "title": "Derivative of cot⁻¹x", "description": "", "formula": "\\frac{d}{dx}(\\cot^{-1} x) = -\\frac{1}{1+x^2}" },
        { "title": "Derivative of sec⁻¹x", "description": "", "formula": "\\frac{d}{dx}(\\sec^{-1} x) = \\frac{1}{x\\sqrt{x^2-1}}" },
        { "title": "Derivative of csc⁻¹x", "description": "", "formula": "\\frac{d}{dx}(\\csc^{-1} x) = -\\frac{1}{x\\sqrt{x^2-1}}" },
        { "title": "Derivative of sinh(ax)", "description": "", "formula": "\\frac{d}{dx}(\\sinh ax) = a \\cosh ax" },
        { "title": "Derivative of cosh(ax)", "description": "", "formula": "\\frac{d}{dx}(\\cosh ax) = a \\sinh ax" },
        { "title": "Derivative of tanh(ax)", "description": "", "formula": "\\frac{d}{dx}(\\tanh ax) = a \\operatorname{sech}^2 ax" },
        { "title": "Derivative of coth(ax)", "description": "", "formula": "\\frac{d}{dx}(\\coth ax) = -a \\operatorname{csch}^2 ax" },
        { "title": "Derivative of sech(ax)", "description": "", "formula": "\\frac{d}{dx}(\\operatorname{sech} ax) = -a \\operatorname{sech} ax \\tanh ax" },
        { "title": "Derivative of csch(ax)", "description": "", "formula": "\\frac{d}{dx}(\\operatorname{csch} ax) = -a \\operatorname{csch} ax \\coth ax" }
      ]
    },
    {
      "heading": "Integration – Standard Formulae",
      "subtopics": [
        { "title": "Integral of Constant", "description": "", "formula": "\\int k\\,dx = kx + c" },
        { "title": "Integral of 1/x", "description": "", "formula": "\\int \\frac{1}{x} dx = \\ln x + c" },
        { "title": "Integral of e^{ax}", "description": "", "formula": "\\int e^{ax} dx = \\frac{1}{a} e^{ax} + c" },
        { "title": "Integral of ln x", "description": "", "formula": "\\int \\ln x\\, dx = x\\ln x - x + c" },
        { "title": "Integral of cos(ax)", "description": "", "formula": "\\int \\cos ax\\, dx = \\frac{\\sin ax}{a} + c" },
        { "title": "Integral of sin(ax)", "description": "", "formula": "\\int \\sin ax\\, dx = -\\frac{\\cos ax}{a} + c" },
        { "title": "Integral of tan(ax)", "description": "", "formula": "\\int \\tan ax\\, dx = \\frac{1}{a} \\ln |\\sec ax| + c" },
        { "title": "Integral of cot(ax)", "description": "", "formula": "\\int \\cot ax\\, dx = \\frac{1}{a} \\ln |\\sin ax| + c" },
        { "title": "Integral of sec(ax)", "description": "", "formula": "\\int \\sec ax\\, dx = \\frac{1}{a} \\ln |\\sec ax + \\tan ax| + c" },
        { "title": "Integral of csc²(ax)", "description": "", "formula": "\\int \\csc^2 ax\\, dx = -\\frac{1}{a} \\cot ax + c" },
        { "title": "Integral of sec(ax)tan(ax)", "description": "", "formula": "\\int \\sec ax \\tan ax\\, dx = \\frac{1}{a} \\sec ax + c" },
        { "title": "Integral of csc(ax)cot(ax)", "description": "", "formula": "\\int \\csc ax \\cot ax\\, dx = -\\frac{1}{a} \\csc ax + c" },
        { "title": "Integral of a^x", "description": "", "formula": "\\int a^x dx = \\frac{a^x}{\\ln a} + c" },
        { "title": "Integral of 1/(x² + a²)", "description": "", "formula": "\\int \\frac{1}{x^2 + a^2} dx = \\frac{1}{a} \\tan^{-1}\\left(\\frac{x}{a}\\right) + c" },
        { "title": "Integral of 1/√(a² − x²)", "description": "", "formula": "\\int \\frac{1}{\\sqrt{a^2 - x^2}} dx = \\sin^{-1}\\left(\\frac{x}{a}\\right) + c" },
        { "title": "Integral of 1/(x√(x² − a²))", "description": "", "formula": "\\int \\frac{1}{x\\sqrt{x^2 - a^2}} dx = \\frac{1}{a} \\sec^{-1}\\left(\\frac{x}{a}\\right) + c" },
        { "title": "Integral of 1/(x² − a²)", "description": "", "formula": "\\int \\frac{1}{x^2 - a^2} dx = \\frac{1}{2a} \\ln \\left| \\frac{x - a}{x + a} \\right| + c" },
        { "title": "Integral of cosec(ax)", "description": "", "formula": "\\int \\csc ax\\, dx = \\frac{1}{a} \\ln|\\csc ax - \\cot ax| + c" },
        { "title": "Integral of sec²(ax)", "description": "", "formula": "\\int \\sec^2 ax\\, dx = \\frac{1}{a} \\tan ax + c" },
        { "title": "Integral of 1/(a² − x²)", "description": "", "formula": "\\int \\frac{1}{a^2 - x^2} dx = \\frac{1}{2a} \\ln\\left|\\frac{a+x}{a-x}\\right| + c" },
        { "title": "Integral of 1/√(x² + a²)", "description": "", "formula": "\\int \\frac{1}{\\sqrt{x^2 + a^2}} dx = \\ln|x + \\sqrt{x^2 + a^2}| + c" },
        { "title": "Integral of 1/√(x² − a²)", "description": "", "formula": "\\int \\frac{1}{\\sqrt{x^2 - a^2}} dx = \\ln|x + \\sqrt{x^2 - a^2}| + c" },
        { "title": "Integral of e^{ax} cos(bx)", "description": "", "formula": "\\int e^{ax} \\cos bx\\, dx = \\frac{e^{ax}}{a^2 + b^2}(a\\cos bx + b\\sin bx) + c" },
        { "title": "Integral of e^{ax} sin(bx)", "description": "", "formula": "\\int e^{ax} \\sin bx\\, dx = \\frac{e^{ax}}{a^2 + b^2}(a\\sin bx - b\\cos bx) + c" },
        { "title": "Integral of f'(x)/f(x)", "description": "", "formula": "\\int \\frac{f'(x)}{f(x)} dx = \\ln|f(x)| + c" },
        { "title": "Integral of f'(x)/(2√f(x))", "description": "", "formula": "\\int \\frac{f'(x)}{2\\sqrt{f(x)}} dx = \\sqrt{f(x)} + c" },
        { "title": "Integral of e^x (f(x)+f'(x))", "description": "", "formula": "\\int e^x (f(x)+f'(x)) dx = e^x f(x) + c" },
        { "title": "Integral of √(x² + a²)", "description": "", "formula": "\\int \\sqrt{x^2 + a^2} dx = \\frac{x\\sqrt{x^2 + a^2}}{2} + \\frac{a^2}{2} \\ln|x + \\sqrt{x^2 + a^2}| + c" },
        { "title": "Integral of √(a² − x²)", "description": "", "formula": "\\int \\sqrt{a^2 - x^2} dx = \\frac{x\\sqrt{a^2 - x^2}}{2} + \\frac{a^2}{2} \\sin^{-1}\\left(\\frac{x}{a}\\right) + c" },
        { "title": "Integral of √(x² − a²)", "description": "", "formula": "\\int \\sqrt{x^2 - a^2} dx = \\frac{x\\sqrt{x^2 - a^2}}{2} - \\frac{a^2}{2} \\ln|x + \\sqrt{x^2 - a^2}| + c" }
      ]
    }
]

# Write to file
with open("static/formulae.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print("✓ formulae.json updated successfully!")
print(f"Total categories: {len(data)}")
print(f"Total file size: {len(json.dumps(data))} bytes")
