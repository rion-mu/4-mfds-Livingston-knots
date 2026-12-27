"""Planar diagram and peripheral markings"""

import random
from pathlib import Path
import snappy


if not __debug__ or snappy.__version__ != '3.3.2':
    raise RuntimeError('Use SnapPy 3.3.2 without -O or PYTHONOPTIMIZE.')


FOLDER = Path(__file__).resolve().parent
IDENTITY = [[1, 0], [0, 1]]
SIGNATURES = {
    'EK': 'jLLLLQQccfhhfgiiilnawgsobjk_BbaB',
    'EJ': 'hvLAQkcdegffggorwtaxaj_abBd',
}


# PD code
FIRST = [
    (15, 20, 16, 21), (22, 12, 23, 11), (10, 22, 11, 21),
    (6, 20, 7, 19), (16, 2, 17, 1), (5, 2, 6, 3),
    (25, 12, 0, 13), (9, 0, 10, 1), (29, 25, 30, 24),
    (32, 17, 33, 18), (30, 13, 31, 14), (31, 9, 32, 8),
    (33, 5, 34, 4), (23, 29, 24, 28), (18, 35, 19, 26),
    (14, 27, 15, 28), (7, 27, 8, 26), (3, 35, 4, 34),
]


def set_seed(number):
    snappy.set_rand_seed(number)
    random.seed(number)


def marked_signature(manifold):
    return manifold.triangulation_isosig(
        decorated=True,
        ignore_orientation=False,
        ignore_cusp_ordering=False,
        ignore_curve_orientations=False,
    )


def peripheral_matrices(isomorphism):
    matrices = []
    for matrix in isomorphism.cusp_maps():
        rows = []
        for row in matrix:
            rows.append([int(entry) for entry in row])
        matrices.append(rows)
    return matrices


def check_pd_interpretation():
    link = snappy.Link(FIRST)
    assert len(link.link_components) == 2
    offset = 0
    for component, size in zip(link.link_components, (26, 10)):
        labels = [int(strand.strand_label()) for strand in component]
        assert len(labels) == size
        expected = [
            offset + (labels[0] - offset + i) % size
            for i in range(size)
        ]
        assert labels == expected
        offset += size

 
def load_exterior(name):
    exterior = snappy.Manifold(str(FOLDER / f'Livingston_{name}.tri'))
    assert marked_signature(exterior) == SIGNATURES[name]
    assert exterior.num_cusps() == 1
    assert exterior.cusp_info('is_complete') == [True]
    return exterior


def check_exterior(name, filled_cusp):
    set_seed(20261122 + filled_cusp)
    link_exterior = snappy.Link(FIRST).exterior()
    saved_exterior = load_exterior(name)

    for attempt in range(500):
        partial_filling = link_exterior.copy()
        partial_filling.dehn_fill((0, 1), filled_cusp)
        candidate = partial_filling.filled_triangulation(
            [filled_cusp]
        ).with_hyperbolic_structure()

        for retry in range(10):
            for isomorphism in candidate.isomorphisms_to(saved_exterior):
                if peripheral_matrices(isomorphism) == [IDENTITY]:
                    assert marked_signature(candidate) == SIGNATURES[name]
                    print(name, 'exact marked bridge:', SIGNATURES[name])
                    return saved_exterior
            candidate.randomize()

        link_exterior.randomize()

    raise RuntimeError('No exact exterior bridge: ' + name)


def main():
    set_seed(20261202)
    check_pd_interpretation()

    check_exterior('EK', filled_cusp=1)
    check_exterior('EJ', filled_cusp=0)
    print('ALL MARKED EXTERIOR CHECKS PASSED', flush=True)


if __name__ == '__main__':
    main()
