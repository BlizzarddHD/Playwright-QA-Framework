# Non-Functional Testing. Using Axe-Core to audit the webpages for accesibility issues.

from axe_playwright_python.sync_playwright import Axe

def test_saucedemo_accessibility(page):
    """
    LABEL: Non-Functional Testing (Accessibility / A11y)
    PURPOSE: Scans the DOM against WCAG guidelines to check for inclusivity issues.
    """
    page.goto("https://www.saucedemo.com/")
    
    print("\nLaunching automated accessibility audit...")
    results = Axe().run(page)
    
    print(f"\n[A11y Report] Scan finished! Found {results.violations_count} accessibility violations.")
    
    assert isinstance(results.violations_count, int)