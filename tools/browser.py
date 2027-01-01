"""Run from the repository root after installing Playwright and Chromium."""
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    browser = pw.chromium.launch()
    page = browser.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(Path("site/index.html").resolve().as_uri())
    page.wait_for_selector("#hero svg")
    page.locator('nav a[href="#figures"]').click()
    assert page.locator("main a.list").count() == 66
    page.locator('a[href="#fig/4"]').first.click()
    page.wait_for_selector("main svg")
    for i in range(1, 67):
        page.evaluate("(i) => figure(i)", i)
        assert page.locator("#view").inner_text().strip(), i
        assert page.locator('a[href="#term/-1"]').count() == 0, i
    page.set_viewport_size({"width":390, "height":844})
    for target in ["home","study/0","fig/6","fig/63","term/19","table/5","about"]:
        page.evaluate("(p) => {location.hash=p;route()}", target)
        assert page.locator("h1").count()==1
    page.fill("#search","PPO")
    assert page.locator("main a.list").count()>0
    assert not errors, errors
    browser.close()
