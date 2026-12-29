"""Browser regression tests for category and account balances.

From the repository root, run
    python -m pip install pytest playwright
    python -m playwright install chromium
    python -m pytest -q tests/test_finora.py
"""

import os
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
        yield browser
        browser.close()


@pytest.fixture
def page(browser):
    # Use an isolated origin and storage for each test. No development server required.
    app = Path(__file__).resolve().parents[1] / "index.html"
    page = browser.new_page(viewport={"width": 1150, "height": 850})
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.route("https://app.test/", lambda route: route.fulfill(path=app))
    page.goto("https://app.test/")
    yield page
    page.close()
    assert not errors, errors


def add(p, a, b, c, status):
    for i, v in enumerate((a, b, c)):
        p.fill("#f" + str(i), v)
    p.select_option("#status", status)
    p.click("#form button")
    assert p.input_value("#f0") == ""


def read(p, sel):
    return p.locator(sel).all_text_contents()


def confirm(p):
    p.once("dialog", lambda d: d.accept())


def test_category_grouping_reclassification_and_deletion(page):
    p = page
    p.click("summary")
    assert "Add a record" in p.inner_text("#categories")
    add(p, "Work", "500", "Work", "Income")
    add(p, "Cab", "100.20", "work", "Expense")
    add(p, "Dinner", "40", "Food", "Expense")
    assert read(p, "#categories h2") == ["Food", "Work"]
    assert read(p, "#categories strong") == ["Balance: -40.00", "Balance: 399.80"]
    p.fill("#search", "Cab")
    p.select_option(".item select", "Income")
    assert read(p, "#categories strong") == ["Balance: -40.00", "Balance: 600.20"]
    confirm(p)
    p.get_by_role("button", name="Delete").click()
    p.reload()
    assert read(p, "#categories strong") == ["Balance: -40.00", "Balance: 500.00"]


def test_account_totals_are_independent_of_search_and_persist(page):
    add(page, "Project", "3000", "Income", "Income")
    add(page, "Train", "130.75", "Travel", "Expense")
    add(page, "Bus", "12.25", "Travel", "Expense")
    expected = ["3", "3000.00", "143.00", "2857.00"]
    page.fill("#search", "Train")
    assert read(page, ".item strong") == ["Train"]
    assert read(page, ".stats strong") == expected
    page.reload()
    assert read(page, ".stats strong") == expected


def test_amount_correction_updates_category_and_balance(page):
    add(page, "Taxi", "190", "Travel", "Expense")
    page.click("text=Edit amount")
    page.fill(".item input", "-50")
    page.click("text=Save")
    assert page.locator(".item input:invalid").count() == 1
    page.click("text=Cancel")
    assert read(page, ".stats strong")[-1] == "-190.00"
    page.click("text=Edit amount")
    page.fill(".item input", "19.50")
    page.press(".item input", "Enter")
    page.reload()
    assert read(page, ".stats strong") == ["1", "0.00", "19.50", "-19.50"]
    assert read(page, "#categories strong") == ["Balance: -19.50"]
