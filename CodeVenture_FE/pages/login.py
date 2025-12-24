import reflex as rx
from .page import Page
from ..components import authWrapper
from .styles import auth as style
from CodeVenture_FE.states import AuthState

class LoginPage(Page):
    """ A class for the Login Page
    """

    def __init__(self):
        super().__init__()

    def __renderHeading(self):
        """
        Render Page Heading
        """
        return rx.box(
                rx.text(
                    "Login to",
                    style=style.heading_def,
                    margin_right="12px",
                ),
                rx.image(
                    src="/CodeVenture.svg",
                ),
                style=style.heading_wrapper
            )

    def __renderForm(self):
        """
        Render form to input email and password to log into the platform
        """
        return rx.form_control(
                rx.vstack(
                    rx.box(
                        rx.form_label(
                            "Email or Username", 
                            style=style.label
                        ),
                        rx.input(
                            id="email_input",
                            placeholder="Email or Username",
                            type_="text",
                            style=style.input_field,
                            on_blur=AuthState.set_emailOrUsername,
                        ),
                        width="inherit",
                    ),
                    rx.box(
                        rx.form_label(
                            "Password", 
                            style=style.label
                        ),
                        rx.input(
                            id="password_input",
                            placeholder="Password",
                            type_="password",
                            style=style.input_field,
                            margin_bottom="8px",
                            on_blur=AuthState.set_password,
                        ),
                        # rx.link(
                        #     "I forgot my password",
                        #     href="/forgot-password",
                        #     style=style.link
                        # ),
                        width="inherit",
                    ),
                    rx.button(
                        "Login",
                        type_="submit",
                        style=style.button,
                        on_click=AuthState.login,
                    ),
                    
                    rx.flex(
                        rx.text(
                            "Not a member yet?",
                        ),
                        rx.link(
                            "Sign up here!",
                            href="/register",
                            style=style.link,
                        ),
                        gap="8px"
                    ),
                    style=style.input_wrapper,
                ),
                width="inherit",
            )
    
    def renderPage(self):
        """
        Driver Function to render whole page
        """
        return authWrapper(
            rx.vstack(
                self.__renderHeading(),
                self.__renderForm(),
                style=style.content_wrapper,
            )
        )