import reflex as rx
from ..styles.colors import ColorEnum

def formWrapper(*children, **props):
    """ A wrapper for forms.
    """
    props = (
        props or
        dict(
            padding="4em",
            border_radius="24px",
            background=ColorEnum.NEUTRAL_500.value,
        )
    )

    return rx.box(
        *children, 
        **props)