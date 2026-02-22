import re
from sympy.parsing.sympy_parser import parse_expr

questions = [
    'limit 1/x as x->infinity',
    'limit 1/x as x->inf',
    'lim 1/x as x->infty',
    'limit sin(x)/x as x->0',
]

for q in questions:
    print('QUESTION:', q)
    expr_str = re.sub(r'(limit|lim)\s*', '', q, flags=re.IGNORECASE)
    print(' after remove limit:', repr(expr_str))
    m = re.search(r'(?:as\s+)?x\s*(?:->|→)\s*(-?inf|infinity|-?\d+\.?\d*)', q, re.IGNORECASE)
    print(' m:', m)
    if m:
        print('  group1:', repr(m.group(1)))
        print('  full match repr:', repr(q[m.start():m.end()]))
    expr_str2 = re.sub(r'(?:as\s+)?x\s*(?:->|→)\s*(-?inf|infinity|-?\d+\.?\d*)', '', expr_str, flags=re.IGNORECASE)
    print(' after remove x-> fragment:', repr(expr_str2))
    try:
        e = parse_expr(expr_str2)
        print(' parsed:', e)
    except Exception as ex:
        print(' parse error:', ex)
    print('---')
