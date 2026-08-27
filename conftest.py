import pytest
from selenium.common.exceptions import WebDriverException

from utils.config_reader import load_config
from utils.driver_factory import create_driver
from utils.logger import get_logger
from utils.screenshot_helper import capture_screenshot


def _step_text(step):
    keyword = getattr(step, "keyword", "") or ""
    name = getattr(step, "name", "") or getattr(step, "value", "") or str(step)
    text = f"{keyword} {name}".strip()
    return text or "Unnamed step"


@pytest.fixture(scope="session")
def app_config():
    return load_config()


@pytest.fixture(scope="session")
def driver(app_config):
    browser = create_driver(app_config["browser"], app_config["headless"])
    browser.set_page_load_timeout(app_config["page_load_timeout"])
    yield browser
    try:
        browser.quit()
    except WebDriverException:
        get_logger("conftest").warning("Browser session had already ended during teardown")


@pytest.hookimpl(tryfirst=True)
def pytest_bdd_before_scenario(request, feature, scenario):
    feature_name = getattr(feature, "name", "Unknown Feature")
    scenario_name = getattr(scenario, "name", "Unknown Scenario")
    print("\n# ============================================================")
    print("TEST STARTED")
    print(f"Feature : {feature_name}")
    print(f"Scenario: {scenario_name}")
    print(f"Node ID : {request.node.nodeid}")
    print("# ============================================================")
    print(flush=True)


@pytest.hookimpl(tryfirst=True)
def pytest_bdd_before_step(request, feature, scenario, step, step_func):
    print(f"STEP STARTED: {_step_text(step)}", flush=True)


@pytest.hookimpl(tryfirst=True)
def pytest_bdd_after_step(request, feature, scenario, step, step_func, step_func_args):
    print(f"STEP PASSED : {_step_text(step)}", flush=True)


@pytest.hookimpl(tryfirst=True)
def pytest_bdd_step_error(request, feature, scenario, step, step_func, step_func_args, exception):
    failed_step = _step_text(step)
    setattr(request.node, "_rokomari_failed_step", failed_step)
    print(f"STEP FAILED : {failed_step}", flush=True)
    print(f"Failure reason: {exception}", flush=True)


@pytest.hookimpl(tryfirst=True)
def pytest_bdd_after_scenario(request, feature, scenario):
    scenario_name = getattr(scenario, "name", "Unknown Scenario")
    report = getattr(request.node, "rep_call", None)
    if report is not None and getattr(report, "failed", False):
        status = "FAILED"
    elif report is not None and getattr(report, "skipped", False):
        status = "SKIPPED"
    else:
        status = "PASSED"

    print("\n# ============================================================")
    print(f"TEST {status}")
    print(f"Scenario: {scenario_name}")
    failed_step = getattr(request.node, "_rokomari_failed_step", None)
    if failed_step:
        print(f"Failed Step: {failed_step}")
    print("# ============================================================\n")
    print(flush=True)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)
    if (
        report.when == "call"
        and report.failed
        and item.funcargs.get("app_config", {}).get("screenshot_on_failure", False)
        and "driver" in item.funcargs
    ):
        try:
            capture_screenshot(item.funcargs["driver"], item.name.replace(" ", "_"))
        except WebDriverException:
            get_logger("conftest").warning("Unable to capture screenshot because the browser session ended")
