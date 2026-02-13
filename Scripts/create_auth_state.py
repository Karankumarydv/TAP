from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://apps.powerapps.com/play/e/4d750f69-e41e-eef2-9f2d-0a1a538a9c00/a/fcc3ef5c-bc5c-4a8a-9805-e2931139bbbc?tenantId=16532572-d567-4d67-8727-f12f7bb6aed3&hint=39c10ab4-aac6-4714-9a08-ce03b01e6137&sourcetime=1759308243659&source=portal")

    page.get_by_label("Email, phone, or Skype").fill("karan.kumar@protivitiglobal.in")
    page.get_by_role("button", name="Next").click()

    # ✅ WAIT explicitly for password field
    page.wait_for_selector('input[type="password"]', timeout=60000)

    page.locator('input[type="password"]').fill("Global@289")
    page.get_by_role("button", name="Sign in").click()

    # Stay signed in? (optional)
    try:
        page.get_by_role("button", name="Yes").click(timeout=5000)
    except:
        pass

    # Wait until Power Apps loads
    page.wait_for_load_state("networkidle")

    # ✅ SAVE SESSION
    context.storage_state(path="auth.json")

    browser.close()
