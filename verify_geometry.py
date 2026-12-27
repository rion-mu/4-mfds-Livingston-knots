"""Verified geometric computations"""

from fractions import Fraction
from math import floor
import snappy
from verify_topology import load_exterior


def verify_volume(manifold):
    for bits_prec in (100, 200, 400):
        verified_interval = manifold.volume(verified=True, bits_prec=bits_prec)
        lower = Fraction(str(verified_interval.lower().exact_rational()))
        upper = Fraction(str(verified_interval.upper().exact_rational()))

        k = floor(lower * 10**6)
        a = Fraction(k, 10**6)
        b = Fraction(k + 1, 10**6)

        if 0 < a < lower <= upper < b:
            return a, b

    raise RuntimeError('Verified volume does not fit strictly inside a single 10^(-6) interval.')


def verify_short_slopes(exterior, length_bound, allowed_coefficients):
    [slopes] = exterior.short_slopes(
        length=length_bound, method='maximal',
        verified=True, bits_prec=100,
    )
    integer_coefficients = set()
    for p, q in slopes:
        if abs(q) == 1:
            integer_coefficients.add(int(p) * int(q))

    assert integer_coefficients <= set(allowed_coefficients)
    print('Short integer slopes:', length_bound,
          sorted(integer_coefficients), flush=True)


def search_verified_volume(triangulation, attempts):
    for attempt in range(attempts):
        if triangulation.solution_type() == 'all tetrahedra positively oriented':
            try:
                return verify_volume(triangulation)
            except Exception:
                pass
        triangulation.randomize()
    return None


def verify_filling(exterior, side, coefficient):
    seed_offset = 0 if side == 'M' else 100
    snappy.set_rand_seed(2026112200 + seed_offset + coefficient)
    filled = exterior.copy()
    filled.dehn_fill((coefficient, 1))

    result = search_verified_volume(filled, 30)
    if result is not None:
        return result

    for attempt in range(150):
        try:
            alternative = filled.filled_triangulation().with_hyperbolic_structure()
        except Exception:
            filled.randomize()
            continue
        result = search_verified_volume(alternative, 15)
        if result is not None:
            return result
        filled.randomize()

    raise RuntimeError(f'{side}_{coefficient}: no certified filling found')


def print_interval(name, interval):
    a, b = interval
    print(f'{name}: ({int(a * 10**6)}/1000000, {int(b * 10**6)}/1000000)',
          flush=True)


def verify_side(exterior, name, side, length_bound, coefficients):
    exterior = exterior.copy()
    exterior_interval = verify_volume(exterior)
    print_interval(name, exterior_interval)
    verify_short_slopes(exterior, length_bound, coefficients)

    for coefficient in coefficients:
        interval = verify_filling(exterior, side, coefficient)
        print_interval(f'{side}_{coefficient}', interval)


def main():
    EK = load_exterior('EK')
    EJ = load_exterior('EJ')

    verify_side(EK, 'EK', 'M', 16, range(-6, 8))
    verify_side(EJ, 'EJ', 'N', 39, range(-27, 23))

    print('ALL GEOMETRY CHECKS PASSED', flush=True)


if __name__ == '__main__':
    main()
