#!/usr/bin/env python3
"""Frozen, exact flat-background control. Standard library only.

This file was authored without running or compiling it. The root reviewer must
read, hash and freeze the exact bytes before the single authorized execution.

Scope:
  1. The specified rational product ceiling.
  2. The specified two positive 2-by-2 matrices and their switched trace.
  3. The finite centered-index panel N=2..12, 25 shifts and three branches.
  4. The specified zero-covariant-momentum counterexample to removing only n=0.

No floats, trigonometry, random draws, pilot arrays, old control imports, or
weighted-window numerical tests are used. Fractions in JSON are exact strings.
A detected negative-control defect is expected evidence, not a failed positive
obligation. Any required failure or missed negative defect makes the exit code 1.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
import json
import sys


PERIODS = tuple(range(2, 13))
ALPHA_COMPONENTS = (
    Fraction(-1),
    Fraction(-1, 2),
    Fraction(0),
    Fraction(1, 2),
    Fraction(1),
)
ALPHA_PAIRS = tuple(product(ALPHA_COMPONENTS, repeat=2))
SIGMAS = (0, 1, -1)
# This is the multiplicity in the frozen six-real-coordinate counting rule.
# No additional physical interpretation of these two labels is asserted here.
REAL_COORDINATE_COPIES = (0, 1)

EXPECTED_PANEL_COUNTS = {
    "periods": 11,
    "alpha_pairs_per_period": 25,
    "branch_shift_panels": 825,
    "spatial_indices": 649,
    "retained_spatial_indices": 94,
    "real_coordinate_labels": 3894,
    "retained_real_coordinate_labels": 564,
    "positive_radius_shells": 36,
    "hard_radius_shells": 25,
    "reality_branch_indices": 1947,
    "index_shift_branch_cases": 48675,
    "retained_index_shift_branch_cases": 7050,
    "hard_coordinate_checks": 41625,
}


def exact_json(value):
    """Convert exact rational values without a floating-point round trip."""
    if isinstance(value, Fraction):
        return {
            "numerator": str(value.numerator),
            "denominator": str(value.denominator),
            "exact": str(value),
        }
    if isinstance(value, dict):
        return {str(key): exact_json(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [exact_json(item) for item in value]
    return value


class Recorder:
    def __init__(self):
        self.check_counts = Counter()
        self.failures = []

    def require(self, category, obligation, condition, actual, expected, context=None):
        self.check_counts[category] += 1
        if not condition:
            self.failures.append(
                {
                    "category": category,
                    "obligation": obligation,
                    "context": {} if context is None else context,
                    "actual": actual,
                    "expected": expected,
                }
            )

    def exception(self, category, error):
        self.failures.append(
            {
                "category": category,
                "obligation": "section_completed_without_exception",
                "context": {},
                "actual": {
                    "exception_type": type(error).__name__,
                    "message": str(error),
                },
                "expected": "normal completion",
            }
        )


def product_ceiling(record):
    raw_numerator = 48 * 4096**2
    raw_denominator = 4095**3
    bound = Fraction(raw_numerator, raw_denominator)
    cross_difference = raw_denominator - 64 * raw_numerator

    record.require(
        "product",
        "specified_cross_multiplied_difference",
        cross_difference == 17129549823,
        cross_difference,
        17129549823,
    )
    record.require(
        "product",
        "nonnegative_B",
        bound >= 0,
        bound,
        ">= 0",
    )
    record.require(
        "product",
        "B_below_one_over_64",
        bound < Fraction(1, 64),
        bound,
        "< 1/64",
    )
    if bound == 1:
        record.require(
            "product", "P_denominator_nonzero", False, 1 - bound, "nonzero"
        )
        return {
            "B": bound,
            "cross_multiplied_difference": cross_difference,
            "P_bound": None,
        }

    partition_bound = 1 / (1 - bound)
    rational_ceiling = Fraction(64, 63)
    ratio_ceiling = rational_ceiling**2
    record.require(
        "product",
        "P_bound_below_64_over_63",
        partition_bound < rational_ceiling,
        partition_bound,
        "< 64/63",
    )
    record.require(
        "product",
        "squared_rational_ceiling_below_two",
        ratio_ceiling < 2,
        ratio_ceiling,
        "< 2",
    )
    return {
        "raw_B_numerator": str(raw_numerator),
        "raw_B_denominator": str(raw_denominator),
        "B": bound,
        "cross_multiplied_difference": cross_difference,
        "P_bound": partition_bound,
        "P_comparison_ceiling": rational_ceiling,
        "ratio_ceiling": ratio_ceiling,
    }


def matrix_product(left, right):
    return tuple(
        tuple(
            sum((left[i][j] * right[j][k] for j in range(2)), Fraction(0))
            for k in range(2)
        )
        for i in range(2)
    )


def trace(matrix):
    return matrix[0][0] + matrix[1][1]


def determinant(matrix):
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def matrix_control(record):
    k0 = (
        (Fraction(257, 272), Fraction(60, 272)),
        (Fraction(60, 272), Fraction(32, 272)),
    )
    k1 = tuple(tuple(k0[1 - i][1 - j] for j in range(2)) for i in range(2))
    expected_k1 = (
        (Fraction(32, 272), Fraction(60, 272)),
        (Fraction(60, 272), Fraction(257, 272)),
    )
    record.require(
        "matrix", "K1_is_specified_basis_swap", k1 == expected_k1, k1, expected_k1
    )

    summaries = {}
    for name, matrix in (("K0", k0), ("K1", k1)):
        for i, j in product(range(2), repeat=2):
            record.require(
                "matrix",
                "strictly_positive_entry",
                matrix[i][j] > 0,
                matrix[i][j],
                "> 0",
                {"matrix": name, "row": i, "column": j},
            )

        tr = trace(matrix)
        det = determinant(matrix)
        squared_trace = trace(matrix_product(matrix, matrix))
        record.require(
            "matrix", "trace", tr == Fraction(17, 16), tr, Fraction(17, 16),
            {"matrix": name},
        )
        record.require(
            "matrix", "determinant", det == Fraction(1, 16), det, Fraction(1, 16),
            {"matrix": name},
        )
        record.require(
            "matrix",
            "symmetric_positive_definite_by_principal_minors",
            matrix[0][1] == matrix[1][0] and matrix[0][0] > 0 and det > 0,
            {
                "symmetric": matrix[0][1] == matrix[1][0],
                "first_principal_minor": matrix[0][0],
                "determinant": det,
            },
            "symmetric, first principal minor > 0, determinant > 0",
            {"matrix": name},
        )
        polynomial_values = []
        for root in (Fraction(1), Fraction(1, 16)):
            value = root**2 - tr * root + det
            polynomial_values.append({"root": root, "value": value})
            record.require(
                "matrix",
                "specified_characteristic_polynomial_root",
                value == 0,
                value,
                Fraction(0),
                {"matrix": name, "root": root},
            )
        record.require(
            "matrix",
            "frozen_square_trace",
            squared_trace == Fraction(257, 256),
            squared_trace,
            Fraction(257, 256),
            {"matrix": name},
        )
        summaries[name] = {
            "entries": matrix,
            "trace": tr,
            "determinant": det,
            "characteristic_polynomial_coefficients": (Fraction(1), -tr, det),
            "root_checks": polynomial_values,
            "trace_of_square": squared_trace,
        }

    switched_trace = trace(matrix_product(k0, k1))
    record.require(
        "matrix",
        "specified_switched_trace",
        switched_trace == Fraction(739, 2312),
        switched_trace,
        Fraction(739, 2312),
    )
    record.require(
        "matrix", "switched_trace_below_one", switched_trace < 1,
        switched_trace, "< 1",
    )
    holder_left = switched_trace**2
    holder_right = (
        summaries["K0"]["trace_of_square"] * summaries["K1"]["trace_of_square"]
    )
    record.require(
        "matrix",
        "Holder_squared_trace_inequality",
        holder_left <= holder_right,
        holder_left,
        {"relation": "<=", "right_side": holder_right},
    )
    return {
        "matrices": summaries,
        "switched_trace": switched_trace,
        "Holder_squared_left": holder_left,
        "Holder_squared_right": holder_right,
    }


def centered_interval(period):
    lower = -((period - 1) // 2)
    upper = period // 2
    return tuple(range(lower, upper + 1))


def centered_representative(index, period):
    lower = -((period - 1) // 2)
    return lower + ((index - lower) % period)


def max_abs(index):
    return max(abs(component) for component in index)


def circular_distance(value, period):
    """Exact dist(value, period*Z), including negative rational value."""
    value = Fraction(value)
    below = value.numerator // (value.denominator * period)
    distance_below = value - below * period
    distance_above = (below + 1) * period - value
    return min(distance_below, distance_above)


def index_control(record):
    counts = Counter()
    counts["alpha_pairs_per_period"] = len(ALPHA_PAIRS)
    per_period = []

    for period in PERIODS:
        counts["periods"] += 1
        interval = centered_interval(period)
        indices = tuple(product(interval, repeat=2))
        index_set = set(indices)
        retained = {index for index in indices if max_abs(index) <= 1}
        shells = Counter(max_abs(index) for index in indices)

        record.require(
            "index_geometry",
            "centered_interval_has_N_representatives",
            len(interval) == period and len({value % period for value in interval}) == period,
            {"interval_length": len(interval), "residue_count": len({value % period for value in interval})},
            {"interval_length": period, "residue_count": period},
            {"N": period},
        )
        record.require(
            "index_geometry",
            "two_dimensional_index_count",
            len(indices) == period**2,
            len(indices),
            period**2,
            {"N": period},
        )
        for radius, count in sorted(shells.items()):
            if radius == 0:
                # The 8m bound is a positive-radius shell bound, not a bound at m=0.
                continue
            counts["positive_radius_shells"] += 1
            if radius >= 2:
                counts["hard_radius_shells"] += 1
            record.require(
                "shell",
                "positive_radius_shell_count_at_most_8m",
                count <= 8 * radius,
                count,
                8 * radius,
                {"N": period, "m": radius},
            )

        labels = {
            (copy, sigma, *index)
            for copy, sigma, index in product(REAL_COORDINATE_COPIES, SIGMAS, indices)
        }
        retained_labels = {
            (copy, sigma, *index)
            for copy, sigma, index in product(REAL_COORDINATE_COPIES, SIGMAS, retained)
        }
        record.require(
            "coordinate_count",
            "six_real_coordinate_count",
            len(labels) == 6 * period**2,
            len(labels),
            6 * period**2,
            {"N": period},
        )
        record.require(
            "coordinate_count",
            "retained_real_coordinate_count_at_most_54",
            len(retained_labels) <= 54,
            len(retained_labels),
            "<= 54",
            {"N": period},
        )

        counts["spatial_indices"] += len(indices)
        counts["retained_spatial_indices"] += len(retained)
        counts["real_coordinate_labels"] += len(labels)
        counts["retained_real_coordinate_labels"] += len(retained_labels)

        # This pairing is alpha-independent, so check each branch/index once.
        for sigma, index in product(SIGMAS, indices):
            counts["reality_branch_indices"] += 1
            paired_index = tuple(
                centered_representative(-component, period) for component in index
            )
            paired_sigma = -sigma
            paired_back = tuple(
                centered_representative(-component, period) for component in paired_index
            )
            context = {"N": period, "n": index, "sigma": sigma}
            record.require(
                "reality",
                "branch_pairing_is_an_involution_on_centered_indices",
                paired_index in index_set
                and paired_sigma in SIGMAS
                and paired_back == index
                and -paired_sigma == sigma,
                {
                    "paired_index": paired_index,
                    "paired_sigma": paired_sigma,
                    "paired_back": paired_back,
                },
                "valid centered branch/index and exact return after two pairings",
                context,
            )
            record.require(
                "reality",
                "branch_pairing_preserves_retained_set",
                (index in retained) == (paired_index in retained),
                {
                    "original_retained": index in retained,
                    "paired_retained": paired_index in retained,
                },
                "equal retained membership",
                context,
            )

        local_counts = Counter()
        for alpha, sigma in product(ALPHA_PAIRS, SIGMAS):
            counts["branch_shift_panels"] += 1
            for index in indices:
                counts["index_shift_branch_cases"] += 1
                local_counts["index_shift_branch_cases"] += 1
                radius = max_abs(index)
                if radius <= 1:
                    counts["retained_index_shift_branch_cases"] += 1
                    local_counts["retained_index_shift_branch_cases"] += 1
                    continue

                # Freeze one maximizing coordinate: the first in index order.
                coordinate = next(
                    i for i, component in enumerate(index) if abs(component) == radius
                )
                shifted = Fraction(index[coordinate]) + sigma * alpha[coordinate]
                distance = circular_distance(shifted, period)
                lower_bound = Fraction(radius - 1)
                counts["hard_coordinate_checks"] += 1
                local_counts["hard_coordinate_checks"] += 1
                record.require(
                    "hard_distance",
                    "maximizing_coordinate_circular_distance_at_least_m_minus_one",
                    distance >= lower_bound,
                    distance,
                    {"relation": ">=", "lower_bound": lower_bound},
                    {
                        "N": period,
                        "n": index,
                        "alpha": alpha,
                        "sigma": sigma,
                        "m": radius,
                        "maximizing_coordinate": coordinate,
                        "shifted_coordinate": shifted,
                    },
                )

        per_period.append(
            {
                "N": period,
                "centered_interval": interval,
                "spatial_index_count": len(indices),
                "shell_counts": [
                    {"m": radius, "count": count}
                    for radius, count in sorted(shells.items())
                ],
                "real_coordinate_count": len(labels),
                "retained_spatial_index_count": len(retained),
                "retained_real_coordinate_count": len(retained_labels),
                "shift_branch_counts": dict(local_counts),
            }
        )

    for name, expected in EXPECTED_PANEL_COUNTS.items():
        record.require(
            "panel_coverage",
            "frozen_exact_count",
            counts[name] == expected,
            counts[name],
            expected,
            {"counter": name},
        )

    return {
        "periods": PERIODS,
        "alpha_components": ALPHA_COMPONENTS,
        "sigma_values": SIGMAS,
        "retention_rule": "max(abs(n_1),abs(n_2)) <= 1",
        "maximizing_coordinate_rule": "first coordinate attaining max(abs(n_i))",
        "reality_pairing": "(n,sigma) -> (centered(-n),-sigma), with fixed alpha",
        "shell_zero_scope": "m=0 is recorded but excluded from the positive-radius 8m bound",
        "counts": dict(counts),
        "expected_counts": EXPECTED_PANEL_COUNTS,
        "per_period": per_period,
    }


def negative_control(record):
    period = 8
    alpha = (Fraction(1), Fraction(0))
    sigma = 1
    index = (-1, 0)
    shifted = tuple(
        Fraction(index[i]) + sigma * alpha[i] for i in range(2)
    )
    ordinary_distances = tuple(circular_distance(component, period) for component in index)
    covariant_distances = tuple(circular_distance(component, period) for component in shifted)
    ordinary_squared = sum((value**2 for value in ordinary_distances), Fraction(0))
    covariant_squared = sum((value**2 for value in covariant_distances), Fraction(0))

    # Every bound covariant_squared >= c * ordinary_squared, c>0, would imply
    # strictly positive covariant_squared here. Test that necessary implication.
    naive_removes_only_zero = index != (0, 0)
    naive_necessary_positive_bound = covariant_squared > 0
    defect_detected = (
        naive_removes_only_zero
        and ordinary_squared > 0
        and shifted == (Fraction(0), Fraction(0))
        and covariant_squared == 0
        and not naive_necessary_positive_bound
    )
    record.require(
        "negative_control",
        "specified_naive_zero_mode_removal_defect_detected",
        defect_detected,
        {
            "ordinary_squared": ordinary_squared,
            "covariant_squared": covariant_squared,
            "shifted_index": shifted,
            "naive_rule_keeps_index": naive_removes_only_zero,
        },
        "nonzero ordinary momentum kept by naive rule, but exactly zero covariant momentum",
        {"N": period, "n": index, "alpha": alpha, "sigma": sigma},
    )
    return {
        "expected_defect": "removing only n=(0,0) leaves a covariant zero mode",
        "claim_refuted": "covariant_squared >= c * ordinary_squared for any c>0",
        "N": period,
        "n": index,
        "alpha": alpha,
        "sigma": sigma,
        "ordinary_circular_distances": ordinary_distances,
        "ordinary_squared": ordinary_squared,
        "shifted_index": shifted,
        "covariant_circular_distances": covariant_distances,
        "covariant_squared": covariant_squared,
        "naive_rule_keeps_index": naive_removes_only_zero,
        "proper_maxabs_le_one_rule_retains_index": max_abs(index) <= 1,
        "naive_necessary_positive_bound_holds": naive_necessary_positive_bound,
        "defect_detected": defect_detected,
    }


def main():
    record = Recorder()
    sections = {}
    section_functions = (
        ("product_ceiling", product_ceiling),
        ("matrix_control", matrix_control),
        ("finite_index_panel", index_control),
        ("negative_control", negative_control),
    )
    # Complete the remaining sections even if one section has an unexpected error.
    for name, function in section_functions:
        try:
            sections[name] = function(record)
        except Exception as error:
            record.exception(name, error)
            sections[name] = {"completed": False, "exception_type": type(error).__name__}

    negative_detected = sections.get("negative_control", {}).get("defect_detected", False)
    if not negative_detected and not any(
        failure["category"] == "negative_control" for failure in record.failures
    ):
        record.require(
            "negative_control", "negative_defect_detection_required", False, False, True
        )

    passed = not record.failures and negative_detected
    result = {
        "schema": "b4.flat_control.v1",
        "scope": "Frozen exact rational, two-matrix, centered-index and specified negative control",
        "arithmetic": "stdlib Fraction and integers only",
        "weighted_window_numerical_tests": False,
        "old_programs_or_production_arrays_accessed": False,
        "required_check_counts": dict(record.check_counts),
        "required_checks_total": sum(record.check_counts.values()),
        "failures": record.failures,
        "failure_count": len(record.failures),
        "negative_defect_detected": negative_detected,
        "passed": passed,
        "sections": sections,
    }
    print(json.dumps(exact_json(result), indent=2, sort_keys=True))
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())

