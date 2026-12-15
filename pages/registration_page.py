from playwright.sync_api import Page, expect
from pages.base_page import BasePage
from components.authentication.registration_form_component import RegistrationFormComponent
from elements.button import Button
from elements.link import Link


class RegistrationPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

        self.registration_form_component = RegistrationFormComponent(page)

        self.button_registration = Button(page, 'registration-page-registration-button', 'Registration')
        self.registration_link = Link(page, 'registration-page-login-link','Link')

    def click_login_button(self):
        self.button_registration.click()

    def click_registration_link(self):
        self.registration_link.click()



