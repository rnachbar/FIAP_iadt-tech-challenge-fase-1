"""Testes do ambiente: bibliotecas instaladas e base original íntegra."""

import hashlib

import pandas as pd

from src.check_environment import PACKAGES, RAW_DATA_PATH, get_package_versions

RAW_DATA_SHA256 = "b242157e40d28f848ccc7c62867d72f0e2908b3b7cc92e01a2ad757034370af8"


def test_packages_are_importable():
    assert get_package_versions().keys() == PACKAGES.keys()


def test_raw_data_is_unchanged():
    assert hashlib.sha256(RAW_DATA_PATH.read_bytes()).hexdigest() == RAW_DATA_SHA256


def test_raw_data_shape_and_target():
    data = pd.read_csv(RAW_DATA_PATH)
    assert data.shape == (918, 12)
    assert data["HeartDisease"].value_counts().to_dict() == {1: 508, 0: 410}
