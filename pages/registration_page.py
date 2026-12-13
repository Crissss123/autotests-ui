from playwright.sync_api import Page, expect
from pages.base_page import BasePage
from components.authentication.registration_form_component import RegistrationFormComponent
class RegistrationPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

        self.registration_form_component = RegistrationFormComponent(page)

        self.button_registration = page.get_by_test_id('registration-page-registration-button')
        self.registration_link = page.get_by_test_id('registration-page-login-link')

    def click_login_button(self):
        self.button_registration.click()

    def click_registration_link(self):
        self.registration_link.click()



