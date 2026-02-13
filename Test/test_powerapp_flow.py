from playwright.sync_api import Page, expect
import os


def test_power_app_flow(page: Page):
    page.goto(
        "https://apps.powerapps.com/play/e/4d750f69-e41e-eef2-9f2d-0a1a538a9c00/"
        "a/fcc3ef5c-bc5c-4a8a-9805-e2931139bbbc"
        "?tenantId=16532572-d567-4d67-8727-f12f7bb6aed3&hint=39c10ab4-aac6-4714-9a08-ce03b01e6137&sourcetime=1759308243659&source=portal",
        wait_until="domcontentloaded"
    )

    frame = page.frame_locator("iframe[name='fullscreen-app-host']")

    # ---------- BEGIN ----------
    begin_btn = frame.get_by_role("button", name="Begin", exact=True)
    expect(begin_btn).to_be_visible(timeout=90000)
    begin_btn.click(force=True)

    # ---------- AGREE ----------
    agree_btn = frame.get_by_role("button", name="Agree", exact=True)
    expect(agree_btn).to_be_visible(timeout=60000)
    agree_btn.click(force=True)

    # ---------- ATTACH FILE ----------
    attach_btn = frame.get_by_role("button", name="Attach file")
    expect(attach_btn).to_be_visible(timeout=60000)
    attach_btn.click(force=True)

    # ---------- UPLOAD FILE ----------
    file_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "control_mapping_test_scrubbed.xlsx"))
    frame.locator("input[type='file']").set_input_files(file_path)

    # Stay on the same screen for 60 seconds
    page.wait_for_timeout(40000)

    # ---------- CHECK ALL COMPLIANCE CHECKBOXES ----------
    compliance_checkboxes = frame.locator("input[type='checkbox']")
    count = compliance_checkboxes.count()
    for i in range(count):
        checkbox = compliance_checkboxes.nth(i)
        try:
            checkbox.scroll_into_view_if_needed()
            if not checkbox.is_checked():
                try:
                    checkbox.check()
                except Exception:
                    handle = checkbox.element_handle()
                    if handle:
                        handle.evaluate("el => { el.checked = true; el.dispatchEvent(new Event('change', {bubbles:true})); }")
        except Exception:
            pass
        page.wait_for_timeout(500)

    # ---------- TAP CHARGEBACK MODEL CHECKBOX ----------
    chargeback_checkbox = frame.get_by_label("I agree to the TAP chargeback model")
    try:
        chargeback_checkbox.scroll_into_view_if_needed()
        if not chargeback_checkbox.is_checked():
            try:
                chargeback_checkbox.check()
            except Exception:
                handle = chargeback_checkbox.element_handle()
                if handle:
                    handle.evaluate("el => { el.checked = true; el.dispatchEvent(new Event('change', {bubbles:true})); }")
    except Exception:
        pass
    page.wait_for_timeout(1000)

    # Optionally, add assertion for product name or result validation here
    # result = frame.locator("selector-for-product-name").inner_text()
    # assert result == "Expected Product Name"