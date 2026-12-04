import json
from pathlib import Path
import pytest
from starpago._validate import validate_payment_method, validate_payout_method
from starpago.errors import RequestError

CASES = json.loads((Path(__file__).resolve().parents[1] / "protocol/testdata/methods/002-aggregate.json").read_text())
@pytest.mark.parametrize("case", CASES, ids=lambda case: case["name"])
def test_aggregate_validation(case):
    validate = validate_payment_method if case["direction"] == "payment" else validate_payout_method
    if case["valid"]:
        validate(case["currency"], case["method"])
    else:
        with pytest.raises(RequestError):
            validate(case["currency"], case["method"])
