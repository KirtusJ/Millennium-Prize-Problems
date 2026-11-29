#!/usr/bin/env python3
"""Exact finite indexing control for the frozen closed-link geometry cases.

Prepared for Director B4. This file has deliberately not been run by its author.
It checks finite geometry only: it proves neither reflection positivity nor a
universal theorem, and makes no assertion about a physical probability measure.

Run without arguments to emit one JSON object and return status 0 on success.
Any failed required check or unexpectedly passing applicable negative control
produces status 1. The cases cannot be changed through command-line arguments.
All arithmetic is integer arithmetic; no random sampling or third-party modules
are used.
"""

from __future__ import annotations

from collections import Counter
from itertools import combinations, product
import json
import sys


FROZEN_CASES = (
    (2, 4),
    (4, 6),
    (2, 4, 6),
    (4, 6, 8),
    (2, 4, 4, 6),
    (4, 4, 4, 6),
)


def integer_product(values):
    result = 1
    for value in values:
        result *= value
    return result


def sites(lengths):
    return product(*(range(length) for length in lengths))


def alternating_sign(integer):
    return -1 if integer % 2 else 1


def midpoint(lower_endpoint, axis):
    """Doubled midpoint 2*x + e_axis, already in its canonical torus range."""
    return tuple(2 * value + int(i == axis)
                 for i, value in enumerate(lower_endpoint))


def reflect_doubled(point, normal, plane, lengths):
    """Original site plane x_normal=plane acts by y_normal -> 4*plane-y."""
    result = list(point)
    result[normal] = (4 * plane - point[normal]) % (2 * lengths[normal])
    return tuple(result)


def proposed_reflected_lower(lower_endpoint, axis, normal, plane, lengths):
    """The lower-endpoint formula under audit, independent of midpoint inversion."""
    result = list(lower_endpoint)
    displacement = 1 if axis == normal else 0
    result[normal] = (
        2 * plane - lower_endpoint[normal] - displacement
    ) % lengths[normal]
    return tuple(result)


class Checks:
    def __init__(self):
        self.predicates = {}
        self.failures = []

    def check(self, name, condition, witness):
        counts = self.predicates.setdefault(
            name, {"checked": 0, "passed": 0, "failed": 0}
        )
        counts["checked"] += 1
        counts["passed" if condition else "failed"] += 1
        if not condition:
            self.failures.append({"predicate": name, "witness": witness})


def check_case(lengths):
    dimension = len(lengths)
    volume = integer_product(lengths)
    doubled_lengths = tuple(2 * length for length in lengths)
    doubled_volume = integer_product(doubled_lengths)
    reflection_parameters = tuple(
        (normal, plane)
        for normal, length in enumerate(lengths)
        for plane in range(length)
    )
    checks = Checks()
    checks.check(
        "positive_even_torus_lengths",
        dimension >= 2 and all(length > 0 and length % 2 == 0
                               for length in lengths),
        {"lengths": lengths},
    )

    # Construct the midpoint set from links and independently classify every
    # doubled site by its parity pattern.
    link_midpoints = {
        midpoint(lower_endpoint, axis)
        for lower_endpoint in sites(lengths)
        for axis in range(dimension)
    }
    one_odd_sites = set()
    dummy_sites = set()
    for point in sites(doubled_lengths):
        if sum(coordinate % 2 for coordinate in point) == 1:
            one_odd_sites.add(point)
        else:
            dummy_sites.add(point)
    checks.check(
        "midpoint_set_equals_exactly_one_odd_coordinate_sites",
        link_midpoints == one_odd_sites,
        {
            "missing_midpoints": sorted(one_odd_sites - link_midpoints),
            "extra_midpoints": sorted(link_midpoints - one_odd_sites),
        },
    )
    checks.check(
        "midpoint_count_is_dimension_times_volume",
        len(link_midpoints) == dimension * volume,
        {"actual": len(link_midpoints), "expected": dimension * volume},
    )
    checks.check(
        "dummy_count_is_complement",
        len(dummy_sites) == ((1 << dimension) - dimension) * volume
        and not one_odd_sites.intersection(dummy_sites)
        and len(one_odd_sites) + len(dummy_sites) == doubled_volume,
        {"one_odd": len(one_odd_sites), "dummy": len(dummy_sites),
         "doubled_volume": doubled_volume},
    )

    link_reflections = 0
    normal_link_reflections = 0
    tangent_link_reflections = 0
    omitted_parity_detected = 0
    omitted_parity_unexpected_passes = 0

    for lower_endpoint in sites(lengths):
        for axis in range(dimension):
            original_midpoint = midpoint(lower_endpoint, axis)
            for normal, plane in reflection_parameters:
                link_reflections += 1
                reflected_midpoint = reflect_doubled(
                    original_midpoint, normal, plane, lengths
                )
                candidate_lower = proposed_reflected_lower(
                    lower_endpoint, axis, normal, plane, lengths
                )
                # This inverse is obtained from the geometrically reflected
                # midpoint, not from the proposed lower-endpoint formula.
                inferred_lower = tuple(
                    (coordinate - int(i == axis)) // 2
                    for i, coordinate in enumerate(reflected_midpoint)
                )
                witness = {
                    "lower_endpoint": lower_endpoint,
                    "axis": axis,
                    "reflection_normal": normal,
                    "reflection_plane": plane,
                    "candidate_lower": candidate_lower,
                    "midpoint_inferred_lower": inferred_lower,
                    "reflected_doubled_midpoint": reflected_midpoint,
                }
                checks.check(
                    "reflected_lower_endpoint_formula",
                    candidate_lower == inferred_lower,
                    witness,
                )
                checks.check(
                    "coordinates_other_than_reflection_normal_unchanged",
                    all(candidate_lower[i] == lower_endpoint[i]
                        for i in range(dimension) if i != normal),
                    witness,
                )
                checks.check(
                    "reflected_midpoint_matches_candidate_modulo_doubled_lengths",
                    all(
                        (reflected_midpoint[i]
                         - (2 * candidate_lower[i] + int(i == axis)))
                        % doubled_lengths[i] == 0
                        for i in range(dimension)
                    ),
                    witness,
                )
                checks.check(
                    "reflection_preserves_midpoint_axis_parity",
                    all(reflected_midpoint[i] % 2 == int(i == axis)
                        for i in range(dimension)),
                    witness,
                )

                physical_orientation_sign = -1 if axis == normal else 1
                original_sign = alternating_sign(lower_endpoint[axis])
                reflected_sign = alternating_sign(inferred_lower[axis])
                checks.check(
                    "alternating_orientation_intertwines_physical_sign",
                    reflected_sign == physical_orientation_sign * original_sign,
                    dict(witness,
                         original_alternating_sign=original_sign,
                         reflected_alternating_sign=reflected_sign,
                         physical_orientation_sign=physical_orientation_sign),
                )
                if axis == normal:
                    normal_link_reflections += 1
                    # Deliberately wrong replacement: drop (-1)^x_axis and
                    # use the constant sign +1 at both endpoints. A normal
                    # reflection must expose the omitted orientation reversal.
                    wrong_equation_passes = (1 == physical_orientation_sign * 1)
                    if wrong_equation_passes:
                        omitted_parity_unexpected_passes += 1
                    else:
                        omitted_parity_detected += 1
                    checks.check(
                        "negative_omitted_parity_exponent_is_detected",
                        not wrong_equation_passes,
                        witness,
                    )
                else:
                    tangent_link_reflections += 1

    one_odd_site_reflections = 0
    dummy_site_reflections = 0
    for normal, plane in reflection_parameters:
        for point in one_odd_sites:
            reflected = reflect_doubled(point, normal, plane, lengths)
            one_odd_site_reflections += 1
            checks.check(
                "exactly_one_odd_coordinate_sites_preserved",
                reflected in one_odd_sites,
                {"site": point, "image": reflected,
                 "reflection_normal": normal, "reflection_plane": plane},
            )
        for point in dummy_sites:
            reflected = reflect_doubled(point, normal, plane, lengths)
            dummy_site_reflections += 1
            checks.check(
                "dummy_sites_preserved",
                reflected in dummy_sites,
                {"site": point, "image": reflected,
                 "reflection_normal": normal, "reflection_plane": plane},
            )

    dissemination_results = []
    wrong_face_count_applicable = 0
    wrong_face_count_detected = 0
    wrong_face_count_unexpected_passes = 0
    for first_axis, second_axis in combinations(range(dimension), 2):
        in_plane = (first_axis, second_axis)
        transverse = tuple(axis for axis in range(dimension)
                           if axis not in in_plane)
        faces = Counter()
        for block_index in sites(lengths):
            # The seed lies at transverse face coordinates zero. Closing each
            # cube disseminates it to t_i + parity(t_i) in transverse axes;
            # in-plane lower coordinates are the block indices themselves.
            face_lower = tuple(
                block_index[axis] if axis in in_plane
                else (block_index[axis] + block_index[axis] % 2) % lengths[axis]
                for axis in range(dimension)
            )
            faces[face_lower] += 1

        expected_faces = set(product(*(
            range(lengths[axis]) if axis in in_plane
            else range(0, lengths[axis], 2)
            for axis in range(dimension)
        )))
        expected_multiplicity = 1 << (dimension - 2)
        expected_distinct = volume // expected_multiplicity
        multiplicity_histogram = Counter(faces.values())
        orientation_witness = {
            "axes": in_plane,
            "distinct_faces": len(faces),
            "expected_distinct_faces": expected_distinct,
            "expected_multiplicity": expected_multiplicity,
            "multiplicity_histogram": dict(sorted(multiplicity_histogram.items())),
        }
        checks.check(
            "closed_cube_expected_distinct_face_count_is_integral",
            volume % expected_multiplicity == 0,
            orientation_witness,
        )
        checks.check(
            "closed_cube_face_set_equals_even_transverse_grid",
            set(faces) == expected_faces,
            dict(orientation_witness,
                 missing_faces=sorted(expected_faces - set(faces)),
                 extra_faces=sorted(set(faces) - expected_faces)),
        )
        checks.check(
            "closed_cube_distinct_faces_are_volume_over_transverse_factor",
            len(faces) == expected_distinct,
            orientation_witness,
        )
        checks.check(
            "closed_cube_every_face_has_transverse_multiplicity",
            all(count == expected_multiplicity for count in faces.values()),
            orientation_witness,
        )
        checks.check(
            "closed_cube_total_face_copies_equal_volume",
            sum(faces.values()) == volume,
            orientation_witness,
        )

        wrong_count_control = {
            "applicable": dimension >= 3,
            "deliberately_wrong_distinct_count": volume,
        }
        if dimension >= 3:
            wrong_face_count_applicable += 1
            wrong_count_passes = len(faces) == volume
            if wrong_count_passes:
                wrong_face_count_unexpected_passes += 1
            else:
                wrong_face_count_detected += 1
            checks.check(
                "negative_wrong_distinct_face_count_volume_is_detected",
                not wrong_count_passes,
                orientation_witness,
            )
            wrong_count_control["detected"] = not wrong_count_passes
        else:
            wrong_count_control["detected"] = None
            wrong_count_control["reason"] = (
                "In dimension two there are no transverse axes, so V is correct."
            )

        dissemination_results.append({
            "axes": in_plane,
            "transverse_axes": transverse,
            "seed_transverse_coordinates": [0 for _ in transverse],
            "block_indices_enumerated": volume,
            "distinct_faces": len(faces),
            "expected_distinct_faces": expected_distinct,
            "expected_multiplicity": expected_multiplicity,
            "multiplicity_histogram": [
                {"copies_per_face": copies, "number_of_faces": number}
                for copies, number in sorted(multiplicity_histogram.items())
            ],
            "total_face_copies": sum(faces.values()),
            "negative_wrong_distinct_count": wrong_count_control,
        })

    expected_link_reflections = dimension * volume * sum(lengths)
    expected_normal_reflections = volume * sum(lengths)
    checks.check(
        "all_positive_links_and_all_site_reflections_enumerated",
        link_reflections == expected_link_reflections
        and normal_link_reflections == expected_normal_reflections
        and tangent_link_reflections == (dimension - 1) * expected_normal_reflections,
        {"actual_all": link_reflections, "expected_all": expected_link_reflections,
         "actual_normal": normal_link_reflections,
         "expected_normal": expected_normal_reflections,
         "actual_tangent": tangent_link_reflections},
    )
    checks.check(
        "all_doubled_sites_and_all_site_reflections_enumerated",
        one_odd_site_reflections == len(one_odd_sites) * sum(lengths)
        and dummy_site_reflections == len(dummy_sites) * sum(lengths),
        {"one_odd_site_reflections": one_odd_site_reflections,
         "dummy_site_reflections": dummy_site_reflections,
         "reflection_parameters": len(reflection_parameters)},
    )
    checks.check(
        "omitted_parity_negative_control_is_nonvacuous",
        normal_link_reflections > 0
        and omitted_parity_detected == normal_link_reflections
        and omitted_parity_unexpected_passes == 0,
        {"tested": normal_link_reflections,
         "detected": omitted_parity_detected,
         "unexpected_passes": omitted_parity_unexpected_passes},
    )
    if dimension >= 3:
        checks.check(
            "wrong_face_count_negative_control_is_nonvacuous",
            wrong_face_count_applicable == dimension * (dimension - 1) // 2
            and wrong_face_count_detected == wrong_face_count_applicable
            and wrong_face_count_unexpected_passes == 0,
            {"tested": wrong_face_count_applicable,
             "detected": wrong_face_count_detected,
             "unexpected_passes": wrong_face_count_unexpected_passes},
        )

    return {
        "lengths": lengths,
        "dimension": dimension,
        "volume": volume,
        "doubled_lengths": doubled_lengths,
        "doubled_volume": doubled_volume,
        "site_reflection_parameter_count": len(reflection_parameters),
        "positive_link_count": dimension * volume,
        "midpoint_site_count": len(one_odd_sites),
        "dummy_site_count": len(dummy_sites),
        "link_reflections_checked": link_reflections,
        "normal_link_reflections_checked": normal_link_reflections,
        "tangent_link_reflections_checked": tangent_link_reflections,
        "one_odd_site_reflections_checked": one_odd_site_reflections,
        "dummy_site_reflections_checked": dummy_site_reflections,
        "predicates": checks.predicates,
        "closed_cube_disseminations": dissemination_results,
        "negative_controls": {
            "omitted_parity_exponent": {
                "applicable": True,
                "normal_reflections_tested": normal_link_reflections,
                "wrong_equation_failures_detected": omitted_parity_detected,
                "wrong_equation_unexpected_passes": omitted_parity_unexpected_passes,
            },
            "wrong_distinct_face_count_volume": {
                "applicable": dimension >= 3,
                "orientations_tested": wrong_face_count_applicable,
                "wrong_count_failures_detected": wrong_face_count_detected,
                "wrong_count_unexpected_passes": wrong_face_count_unexpected_passes,
            },
        },
        "failures": checks.failures,
        "passed": not checks.failures,
    }


def main():
    case_results = [check_case(lengths) for lengths in FROZEN_CASES]
    failures = [
        {"lengths": case["lengths"], **failure}
        for case in case_results
        for failure in case["failures"]
    ]
    result = {
        "schema": "b4-closed-link-finite-geometry-control-v1",
        "scope": (
            "Exact enumeration of frozen finite indexing cases only. "
            "This is not a reflection-positivity test, a universal theorem, "
            "or a physical probability assertion."
        ),
        "arithmetic": "integers only",
        "sampling": "exhaustive within each frozen finite case",
        "frozen_cases": FROZEN_CASES,
        "cases": case_results,
        "totals": {
            "cases": len(case_results),
            "positive_links": sum(case["positive_link_count"] for case in case_results),
            "link_reflections": sum(case["link_reflections_checked"]
                                    for case in case_results),
            "one_odd_site_reflections": sum(case["one_odd_site_reflections_checked"]
                                            for case in case_results),
            "dummy_site_reflections": sum(case["dummy_site_reflections_checked"]
                                          for case in case_results),
            "required_checks": sum(
                predicate["checked"]
                for case in case_results
                for predicate in case["predicates"].values()
            ),
            "failed_checks": len(failures),
        },
        "failures": failures,
        "passed": not failures and all(case["passed"] for case in case_results),
    }
    json.dump(result, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
