import pytest

from src.core.cadence_generator import CadenceGenerator, step_length_mm
from src.core.models import GenerationConfig, StrideRangeError


def test_custom_stride_bounds_match_exported_speed_and_cadence():
    speeds = [2.235, 2.67, 2.775, 3.041, 3.12]
    generator = CadenceGenerator(random_seed=42, stride_range_cm=(90, 100))

    cadences = generator.generate_cadence_profile(len(speeds), speeds)

    for speed, cadence in zip(speeds, cadences):
        assert cadence % 2 == 0
        assert 900 <= step_length_mm(round(speed, 2), cadence // 2) <= 1000


def test_custom_stride_includes_exact_boundary():
    generator = CadenceGenerator(random_seed=42, stride_range_cm=(90, 90))
    assert generator.generate_cadence_profile(1, [2.7]) == [180]


def test_unrepresentable_stride_range_reports_speed_conflict():
    generator = CadenceGenerator(random_seed=42, stride_range_cm=(90, 90))
    with pytest.raises(StrideRangeError, match="请放宽范围"):
        generator.generate_cadence_profile(1, [2.78])


@pytest.mark.parametrize("kwargs", [
    {"stride_range_cm": (100, 90)},
    {"stride_range_cm": (0, 90)},
    {"stride_range_cm": (90, 656)},
    {"stride_range_cm": [90, 100.5]},
    {"stride_range_cm": (90, 100), "include_track": False},
    {"stride_range_cm": (90, 100), "enable_cadence": False},
    {"stride_range_cm": (90, 100), "output_format": "tcx"},
])
def test_invalid_stride_range_config(kwargs):
    with pytest.raises(StrideRangeError):
        GenerationConfig(**kwargs)
