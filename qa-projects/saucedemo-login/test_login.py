"""Run three independent login checks against the public Sauce Demo shop."""
import os
import unittest

from playwright.sync_api import expect, sync_playwright

HOME = "https://www.saucedemo.com/"
DEMO_PASSWORD = "secret_sauce"  # Published on the practice site's login screen.


class LoginTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        driver = sync_playwright().start()
        cls.addClassCleanup(driver.stop)
        proxy = os.getenv("QA_PROXY")
        cls.browser = driver.chromium.launch(
            executable_path=os.getenv("CHROMIUM_PATH"),
            proxy={"server": proxy} if proxy else None,
            headless=os.getenv("SHOW_BROWSER") != "1",
        )
        cls.addClassCleanup(cls.browser.close)

    def setUp(self):
        # Give each user a fresh session so a previous login cannot affect the result.
        context = self.browser.new_context()
        self.addCleanup(context.close)
        self.page = context.new_page()
        self.page.goto(HOME, wait_until="domcontentloaded")

    def login(self, username, password):
        self.page.get_by_placeholder("Username").fill(username)
        self.page.get_by_placeholder("Password").fill(password)
        self.page.get_by_role("button", name="Login").click()

    def check_refusal(self, message):
        alert = self.page.get_by_role("alert")
        expect(alert).to_be_visible()
        expect(alert).to_have_text(message)
        expect(self.page).to_have_url(HOME)
        expect(self.page.get_by_role("button", name="Login")).to_be_visible()

    def test_standard_user_can_see_products(self):
        self.login("standard_user", DEMO_PASSWORD)
        expect(self.page).to_have_url(HOME + "inventory.html")
        expect(self.page.get_by_text("Products", exact=True)).to_be_visible()
        expect(self.page.get_by_role("button", name="Add to cart").first).to_be_visible()

    def test_locked_user_gets_lockout_message(self):
        self.login("locked_out_user", DEMO_PASSWORD)
        self.check_refusal("Epic sadface: Sorry, this user has been locked out.")

    def test_wrong_password_gets_mismatch_message(self):
        self.login("standard_user", "incorrect_demo_password")
        self.check_refusal(
            "Epic sadface: Username and password do not match any user in this service"
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
