def wait_for_text(page, text, timeout=10000):
    page.wait_for_selector(f"text={text}", timeout=timeout)
