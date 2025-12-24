import reflex as rx
from ..styles.colors import ColorEnum
from .menuBar import menuBar

def pageWrapper(*children, **props):
    """ A wrapper for pages.
    """

    return rx.box(
        rx.vstack(
            menuBar(),
            *children,
            **props,
            padding="2em 0 0 0",
        ),
        display="flex",
        justify_content="center",
        align_items="center",
        min_height="100vh",
        background="url(space_background.jpg)",
        background_repeat="no-repeat",
        background_size="cover",
    )