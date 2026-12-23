import json
from pathlib import Path
import pytest

CASES = json.loads((Path(__file__).resolve().parents[1] / 'data/cases.json').read_text())


@pytest.mark.smoke
@pytest.mark.p1
def test_valid_login(logged_in):
    assert '/account' in logged_in.driver.current_url


@pytest.mark.regression
@pytest.mark.p2
@pytest.mark.parametrize('email,password', CASES['invalid_login'])
def test_invalid_login(login, email, password):
    login.visit()
    login.login(email, password)
    assert login.text(login.error)
