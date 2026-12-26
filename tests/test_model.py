
import pytest

from src.model import (
    calculate_cost_per_hire,
    calculate_interview_cost_per_hire,
    calculate_vacancy_cost_per_hire,
    calculate_early_attrition_cost,
    calculate_total_cost
)


def test_cost_per_hire():
    result = calculate_cost_per_hire(
        20000, 10000, 10
    )

    assert result == 3000


def test_interview_cost():
    result = calculate_interview_cost_per_hire(
        20, 70
    )

    assert result == 1400


def test_vacancy_cost():
    result = calculate_vacancy_cost_per_hire(
        50000, 60
    )

    assert result == pytest.approx(11538.461538)


def test_attrition_cost():
    result = calculate_early_attrition_cost(
        0.15, 3000, 4500
    )

    assert result == 1125


def test_total_cost():
    result = calculate_total_cost(
        10, 3000, 1400, 11538.461538,
        4500, 1125
    )

    assert result == pytest.approx(215634.61538)


def test_zero_hires_rejected():
    with pytest.raises(ValueError):
        calculate_cost_per_hire(20000, 10000, 0)
