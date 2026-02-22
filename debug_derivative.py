import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from app import preprocess_expression
import re

questions = [
    'differentiate sin(x**2)',
    'differentiate   sin(x**2)',
    'differentiate\nsin(x**2)'
]
pattern = re.compile(r'(differentiate|derivative|d/dx|derive|diff)(?:\s+of\s+)?\s*', flags=re.IGNORECASE)
for q in questions:
    print('RAW:', repr(q))
    q2 = preprocess_expression(q)
    print('PRE:', repr(q2))
    s = pattern.sub('', q2)
    print('AFTER SUB:', repr(s))
    print('---')
