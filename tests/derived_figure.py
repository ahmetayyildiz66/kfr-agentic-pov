import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.calculations.formula_engine import FormulaEngine
from src.config.site_formula_loader import (
    load_site_formula_config,
)
from src.models.normalized_value import NormalizedValue


config = load_site_formula_config(
    PROJECT_ROOT / "config" / "sites" / "demo_site_v1.json"
)


formula = config.formulas[
    "discharge_from_withdrawal"
]


withdrawal = NormalizedValue(
    value="10000",
    unit="m3"
)


engine = FormulaEngine()


discharge = engine.calculate(
    input_value=withdrawal,
    formula=formula
)


print(
    discharge.result.value,
    discharge.result.unit.value
)