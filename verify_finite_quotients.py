"""Finite quotient"""

from sage.all import FreeGroup, PSL
from verify_topology import load_exterior


def count_epimorphism_orbits(manifold, target_group):
    fundamental_group = manifold.fundamental_group()
    generator_names = list(fundamental_group.generators())
    assert all(len(name) == 1 and name.islower() for name in generator_names)

    letter_to_integer = {}
    for index, name in enumerate(generator_names, start=1):
        letter_to_integer[name] = index
        letter_to_integer[name.upper()] = -index

    free_group = FreeGroup(names=tuple(generator_names))
    relations = []
    for word in fundamental_group.relators():
        integer_word = [letter_to_integer[letter] for letter in word]
        relations.append(free_group(integer_word))
    presented_group = free_group / relations

    representatives = presented_group.epimorphisms(target_group)
    return len(representatives)


def main():
    EK = load_exterior('EK')
    EJ = load_exterior('EJ')
    Q = PSL(2, 7)

    M_minus_2 = EK.copy()
    M_minus_2.dehn_fill((-2, 1), 0)
    count_M = count_epimorphism_orbits(M_minus_2, Q)
    count_EJ = count_epimorphism_orbits(EJ, Q)
    assert count_M > 0
    assert count_EJ == 0

    print('Epimorphism orbits: M_-2 =', count_M, 'EJ =', count_EJ, flush=True)
    print('ALL FINITE QUOTIENT CHECKS PASSED', flush=True)


if __name__ == '__main__':
    main()
