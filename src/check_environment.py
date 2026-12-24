"""Confere se o ambiente está pronto: bibliotecas instaladas e dados acessíveis.

Uso: python -m src.check_environment
"""

import importlib
import platform
from importlib.metadata import version
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw" / "heart.csv"

# Nome do pacote no pip -> nome do módulo no import
PACKAGES = {
    "numpy": "numpy",
    "pandas": "pandas",
    "scikit-learn": "sklearn",
    "matplotlib": "matplotlib",
    "seaborn": "seaborn",
    "shap": "shap",
}


def get_package_versions() -> dict[str, str]:
    """Importa cada biblioteca e devolve a versão instalada."""
    for module_name in PACKAGES.values():
        importlib.import_module(module_name)
    return {package: version(package) for package in PACKAGES}


def main() -> None:
    """Imprime as versões das bibliotecas e o tamanho da base."""
    print(f"Python {platform.python_version()}")
    for package, package_version in get_package_versions().items():
        print(f"{package} {package_version}")

    rows, columns = pd.read_csv(RAW_DATA_PATH).shape
    print(f"{RAW_DATA_PATH.name}: {rows} linhas, {columns} colunas")
    print("Ambiente pronto.")


if __name__ == "__main__":
    main()
