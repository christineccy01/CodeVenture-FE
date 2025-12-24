import reflex as rx
from .page import Page
from ..components import authWrapper
from .styles import auth as style
from ..enum import UserRoleEnum
from CodeVenture_FE.states import AuthState

options = [userRole.name for userRole in list(UserRoleEnum)]

class RegisterPage(Page):
    """ A class for the Register Page"""

    def __init__(self):
        super().__init__()

    def __renderHeading(self):
        """
        Private Function to render page heading
        """
        return rx.box(
                rx.text(
                    "Get started",
                    style=style.heading_def,
                    margin_right="12px"
                ),
                rx.text(
                    "Today",
                    style=style.heading_emp,
                ),
                style=style.heading_wrapper,
            )

    def __renderForm(self):
        """
        Private Function to render form to fill in respective details
        """
        return rx.form(
                rx.vstack(
                    rx.hstack(
                        rx.box(
                            rx.form_label(
                                "First Name", 
                                style=style.label,
                            ),
                            rx.input(
                                id="fname_input",
                                placeholder="First Name",
                                type_="text",
                                default_value="",
                                style=style.input_field,
                                on_blur=AuthState.set_firstName,
                            ),
                            width="inherit",
                        ),
                        rx.box(
                            rx.form_label(
                                "Last Name", 
                                style=style.label,
                            ),
                            rx.input(
                                id="lname_input",
                                placeholder="Last Name",
                                type_="text",
                                default_value="",
                                style=style.input_field,
                                on_blur=AuthState.set_lastName,
                            ),
                            width="inherit",
                        ),
                        width="inherit",
                    ),
                    rx.form_control(
                        rx.form_label(
                            "Username", 
                            style=style.label,
                        ),
                        rx.input(
                            id="username_input",
                            placeholder="Username",
                            type_="text",
                            default_value="",
                            style=style.input_field,
                            on_change=AuthState.set_username,
                        ),
                        rx.cond(
                            AuthState.isUsernameExist,
                            rx.form_error_message(
                                "Username is already taken! Please enter another username.",
                                style=style.error_input_field,
                            ),
                        ),
                        is_invalid=AuthState.isUsernameExist,
                        width="inherit",
                    ),
                    rx.form_control(
                        rx.form_label(
                            "Email", 
                            style=style.label,
                        ),
                        rx.input(
                            id="email_input",
                            placeholder="Email",
                            type_="text",
                            default_value="",
                            style=style.input_field,
                            on_change=AuthState.set_email,
                        ),
                        rx.cond(
                            AuthState.isEmailExist,
                            rx.form_error_message(
                                "Email is already taken! Please enter another email.",
                                style=style.error_input_field,
                            ),
                        ),
                        is_invalid=AuthState.isEmailExist,
                        width="inherit",
                    ),
                    rx.box(
                        rx.form_label(
                            "Password", 
                            style=style.label,
                        ),
                        rx.input(
                            id="password_input",
                            placeholder="Password",
                            type_="password",
                            default_value="",
                            style=style.input_field,
                            on_blur=AuthState.set_password,
                        ),
                        width="inherit",
                    ),
                    rx.select(
                        options,
                        placeholder="Sign up as a...",
                        style=style.input_field,
                        on_change=AuthState.set_role,
                    ),
                    rx.button(
                        "Sign Up",
                        style=style.button,
                        on_click=AuthState.signup,
                    ),
                    rx.flex(
                        rx.text(
                            "Already registered?",
                        ),
                        rx.link(
                            "Login here!",
                            href="/",
                            on_click=AuthState.resetState,
                            style=style.link,
                        ),
                        gap="8px"
                    ),
                    style=style.input_wrapper,
                    gap="1em",
                ),
                width="inherit",
            )

    def renderPage(self):
        """
        Driver Function to render page
        """
        return authWrapper(
            rx.vstack(
                self.__renderHeading(),
                self.__renderForm(),
                style=style.content_wrapper,
            )
        )