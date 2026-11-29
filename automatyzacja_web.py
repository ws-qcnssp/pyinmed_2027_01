from playwright.sync_api import sync_playwright
from playwright.sync_api import Page, Playwright, Browser, BrowserContext
from time import sleep
import os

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

def test_login(strona: Page):
    # przejscie do strony
    strona.goto(URL)
    strona.get_by_role('link', name='Form Authentication').click()
    strona.locator('input[id=username]').fill('tomsmith')
    # to jest miejsce na użycie zmiennej środowiskowej w rzeczywistym użyciu
    strona.locator('input[id=password]').fill('SuperSecretPassword!')
    strona.locator('button[type=submit]').click()
    alert = strona.locator('div[id=flash]')
    alert.wait_for(state='visible')
    if 'You logged into a secure area!' in alert.inner_text():
        print('Test logowania -> sukces!')
    strona.locator('a[href*=logout]').click()
    if 'You logged out of the secure area!' in alert.inner_text():
            print('Test wylogowania -> sukces!')
    sleep(3)


def test_pobieranie(strona: Page):
    strona.goto(URL+'/download')
    with strona.expect_download() as download_info:
        strona.locator('a[href*=txt]').nth(0).click()
        download = download_info.value
        download.save_as('probka.txt')
    if os.path.exists('probka.txt'):
        print('Test pobierania = sukces!')
    

def main():
    with sync_playwright() as pw:
        przegladarka, kontekst = start_pw(pw)
        strona = kontekst.new_page()
        # wykonujemy zadania
        test_login(strona)
        test_pobieranie(strona)
        stop_pw(przegladarka, kontekst)

if __name__ == '__main__':
    main()