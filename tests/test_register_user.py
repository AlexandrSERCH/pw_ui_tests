import time

from faker.proxy import Faker

from conftest import register_page


class TestRegisterUser:

    def test_register_user(self, register_page):
        faker = Faker()

        register_page.enter_email(faker.email())
        register_page.enter_password(faker.password())
        register_page.click_register_button()

        time.sleep(4)