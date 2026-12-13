"""Local fault classifier and symbolic repair for the PP-001 arithmetic grammar."""
from dataclasses import dataclass
from itertools import product
from random import Random
from math import dist
from statistics import mean
import difflib
import re


@dataclass(frozen=True)
class Example:
    initial: int
    current: int
    rate: int
    observed: int
    expected: int


# Programs are (subtotal operand, discount operand, multiplier).
FIELDS = ('current', 'initial')
GRAMMAR = list(product(FIELDS, FIELDS, (1, 2))) + [(f, 'current', 0) for f in FIELDS]


def calculate(program, row):
    base, basis, multiplier = program
    return getattr(row, base) - multiplier * ((getattr(row, basis)*row.rate+50)//100)


def expression(program):
    base, basis, multiplier = program
    term = f'discount(cart.{basis}, cart.rate)'
    return f'cart.{base}' + (' - ' + ('2 * ' if multiplier==2 else '') + term if multiplier else '')


def features(rows):
    # Scale errors by basket movement so cart size cannot mask a stale operand.
    groups = [[],[],[]]
    for r in rows:
        if r.rate and r.current:
            direction = (r.current > r.initial) - (r.current < r.initial)
            scale = abs(r.current-r.initial) or r.current
            groups[direction+1].append((r.observed-r.expected)/scale)
    if not all(groups):
        raise ValueError('Need discounted examples with a decrease, no change and an increase.')
    return [mean(g) for g in groups]


def simulate(rng, program):
    examples = []
    for factor in (rng.uniform(0.62,0.92), 1, rng.uniform(1.2,2.8)):
        initial = rng.randrange(40,4000)*100
        current = round(initial * factor)
        row = Example(initial,current,10,0,current-(current+5)//10)
        error = rng.randint(-3,3)
        examples.append(Example(initial,current,10,calculate(program,row)+error,row.expected))
    return features(examples)


def train():
    # Fit nearest-centroid classifier to labelled synthetic checkout mutations.
    rng = Random(4107)
    centers = {}
    for program in GRAMMAR:
        samples = [simulate(rng,program) for _ in range(64)]
        centers[program] = [mean(column) for column in zip(*samples)]
    return centers


def infer(rows, source):
    if not any(r.observed != r.expected for r in rows):
        raise ValueError('No failure reproduced. No patch.')
    signature = features(rows)
    centers = train()
    ranking = sorted((dist(signature,center),p) for p,center in centers.items())
    # Never trust nearest-neighbour distance as proof. Require an exact behavioral match.
    models = [p for p in GRAMMAR if all(calculate(p,r)==r.observed for r in rows)]
    if len(models)!=1 or models[0]!=ranking[0][1]:
        raise ValueError('Original observations are ambiguous or outside the trained model.')
    fault = models[0]
    match = re.search(r'function original\(cart\) \{\n  return ([^;\n]+);\n\}',source)
    if not match or match[1]!=expression(fault):
        raise ValueError('Source and browser behavior disagree.')
    alternatives = []
    for p in GRAMMAR:
        if p==fault:
            continue
        loss = sum(abs(calculate(p,r)-r.expected) for r in rows)
        edits = sum(a!=b for a,b in zip(fault,p))
        alternatives.append((loss,edits,p))
    alternatives.sort()
    if alternatives[0][0] or alternatives[1][:2]==alternatives[0][:2]:
        raise ValueError('No unique minimal repair.')
    best = alternatives[0][2]
    changes = [name for name,a,b in zip(['subtotal','discount basis','discount multiplier'],fault,best) if a!=b]
    edited = source[:match.start(1)] + expression(best) + source[match.end(1):]
    patch = ''.join(difflib.unified_diff(source.splitlines(True),edited.splitlines(True),
                        'a/checkout.js','b/checkout.js',n=1))
    return dict(model='Nearest centroid',samples=len(centers)*64,features=signature,
                ranking=[dict(formula=expression(p),distance=d) for d,p in ranking],
                changed=changes,original=expression(fault),replacement=expression(best),
                line=source[:match.start(1)].count('\n')+1,
                search=[dict(formula=expression(p),absoluteError=loss,edits=edits)
                        for loss,edits,p in alternatives],patch=patch)
