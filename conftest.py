import os
import pytest


os.makedirs("capturas", exist_ok=True)

# Hook para capturar el resultado de cada test
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
