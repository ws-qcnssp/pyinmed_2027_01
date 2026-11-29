from playwright.sync_api import sync_playwright
from playwright.sync_api import Page, Playwright, Browser, BrowserContext

URL = 'https://the-internet.herokuapp.com'

def start_pw(pw: Playwright):
    przegladarka = pw.chromium.launch(
        headless=False,
        slow_mo=1000
    )
    kontekst = przegladarka.new_context()
    return przegladarka, kontekst

def stop_pw(przegladarka: Browser, kontekst: BrowserContext):
    kontekst.close()
    if przegladarka:
        przegladarka.close()