"""Shared auth layout."""
import reflex as rx
from .formWrapper import formWrapper
from ..styles.colors import ColorEnum

def authWrapper(*children):
    """The shared layout for the login and sign up pages."""

    return rx.box(
        formWrapper(
            *children,
            padding="4em",
            border_radius="24px",
            background=f"{ColorEnum.NEUTRAL_500.value}99",
            border=f"1px solid {ColorEnum.NEUTRAL_300.value}",
            box_shadow="0px 10px 80px 0px rgba(88, 125, 255, 0.60)",
            backdrop_filter="blur(2px)",
            width="664px",
        ),
        display="flex",
        justify_content="center",
        align_items="center",
        min_height="100vh",
        background="url(space_background.jpg)",
        background_repeat="no-repeat",
        background_size="cover",
    )
