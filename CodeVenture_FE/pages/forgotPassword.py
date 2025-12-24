import reflex as rx
from .page import Page
from ..components import authWrapper
from .styles import auth as style

class ForgotPasswordPage(Page):
    """  A class for Forgot Password Page
    """

    def __init__(self):
        super().__init__()

    def __renderHeading(self):
        """
        Render Page Heading
        """
        return rx.box(
                rx.text(
                    "Reset Password",
                    style=style.heading_def,
                ),
                style=style.heading_wrapper,
            )

    def __renderForm(self):
        """
        Render Form to input change of password
        """
        return rx.form_control(
                rx.vstack(
                    rx.alert(
                        rx.alert_icon(
                            style=style.alert_icon
                        ),
                        rx.alert_title(
                            "Success!"
                                       ),
                        rx.alert_description(
                            "Password reset link has been sent."
                                       ),
                        status="success",
                        style=style.success_alert
                    ),
                    rx.alert(
                        rx.alert_icon(
                            style=style.alert_icon
                        ),
                        rx.alert_title(
                            "Error!"
                                       ),
                        rx.alert_description(
                            "Password reset link could not be sent."
                                       ),
                        status="error",
                        style=style.error_alert
                    ),
                    rx.box(
                        rx.form_label(
                            "Please enter your email", 
                            style=style.label,
                        ),
                        rx.input(
                            id="email_input",
                            placeholder="Email",
                            type_="text",
                            style=style.input_field,
                        ),
                        width="inherit",
                    ),
                    rx.text(
                        "You will receive a link to create a new password through email.",
                    ),
                    rx.button(
                        "Request Password Reset",
                        type_="submit",
                        style=style.button
                    ),
                    rx.link(
                        "Return to Login page",
                        href="/",
                        style=style.link,
                    ),
                    style=style.input_wrapper,
                ),
                width="inherit",
            )

    def renderPage(self):
        """
        Driver Function to render whole Page
        """
        return authWrapper(
            rx.vstack(
                self.__renderHeading(),
                self.__renderForm(),
                style=style.content_wrapper,
            )
        )