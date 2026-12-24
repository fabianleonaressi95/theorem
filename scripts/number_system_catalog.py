"""Metadata catalog; not arithmetic backends."""
from dataclasses import dataclass
from typing import Literal

Kind = Literal["field", "ring", "division_algebra", "nonassociative_algebra", "semiring", "ideal_structure", "module", "class_field"]

@dataclass(frozen=True)
class Structure:
    symbol: str
    kind: Kind
    commutative: bool | None
    associative: bool | None
    ordered: bool | None
    valuation_or_norm: str | None
    geometry: str
    backend: str = 'catalog-only'

STRUCTURES = (
    Structure('N', 'ring', True, True, True, None, 'discrete arithmetic'),
    Structure('Z', 'ring', True, True, True, None, 'discrete arithmetic'),
    Structure('Q', 'field', True, True, True, 'Archimedean absolute value', 'rational affine geometry'),
    Structure('R', 'field', True, True, True, 'Archimedean absolute value', 'Euclidean metric'),
    Structure('C', 'field', True, True, None, 'complex modulus', 'complex algebraic geometry'),
    Structure('F_q', 'field', True, True, None, 'finite/discrete', 'finite point sets'),
    Structure('Z/nZ', 'ring', True, True, None, None, 'finite ring; may have zero divisors'),
    Structure('K/Q finite', 'field', True, True, None, 'places/valuations', 'algebraic number geometry'),
    Structure('O_K', 'ring', True, True, None, 'prime ideals', 'arithmetic lattices and ideals'),
    Structure('Q_p', 'field', True, True, None, 'p-adic valuation', 'ultrametric geometry'),
    Structure('Z_p', 'ring', True, True, None, 'p-adic valuation', 'p-adic integral geometry'),
    Structure('*R', 'field', True, True, True, 'non-Archimedean order', 'infinitesimal metric model'),
    Structure('No', 'class_field', True, True, True, 'ordered-field structure', 'surreal; set-sized fragments only'),
    Structure('H', 'division_algebra', False, True, None, 'multiplicative norm', '3D rotations and quaternionic norm'),
    Structure('O', 'nonassociative_algebra', False, False, None, 'composition norm', 'octonionic alternative algebra'),
    Structure('Sedenions', 'nonassociative_algebra', False, False, None, 'quadratic form; zero divisors', 'Cayley-Dickson algebra'),
    Structure('SplitC', 'ring', True, True, None, 'indefinite quadratic form', 'hyperbolic plane'),
    Structure('Dual', 'ring', True, True, None, 'nilpotents', 'first-order tangent geometry'),
    Structure('Cl(p,q)', 'ring', False, True, None, 'defining quadratic form', 'geometric product and reflections'),
    Structure('M_n(K)', 'ring', False, True, None, 'operator data', 'linear transformations'),
    Structure('K[[t]]', 'ring', True, True, None, 't-adic valuation', 'formal local geometry'),
    Structure('K((t))', 'field', True, True, None, 't-adic valuation', 'valued-field geometry'),
    Structure('Tropical', 'semiring', True, True, None, 'idempotent valuation', 'tropical geometry'),
    Structure('Ideals of A', 'ideal_structure', None, None, None, 'prime/maximal ideals', 'algebraic varieties V(I)'),
    Structure('Modules over A', 'module', None, None, None, None, 'linear and representation geometry'),
    Structure('Adeles', 'ring', True, True, None, 'family of local absolute values', 'restricted product of completions'),
)

def get_structure(symbol: str) -> Structure:
    for structure in STRUCTURES:
        if structure.symbol == symbol:
            return structure
    raise KeyError(symbol)

def validate_catalog() -> None:
    symbols = [s.symbol for s in STRUCTURES]
    if len(symbols) != len(set(symbols)):
        raise ValueError('duplicate structure symbol')
    for s in STRUCTURES:
        if s.kind == 'field' and s.commutative is False:
            raise ValueError(f'inconsistent commutative field metadata: {s.symbol}')