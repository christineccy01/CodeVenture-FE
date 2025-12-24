import reflex as rx
from ..styles.colors import ColorEnum
from ..styles.typography import TypographyEnum
from ..enum import UserRoleEnum
from CodeVenture_FE.states import AuthState


def menuBar():
    """Renders the menu bar for the application.
    """

    return rx.cond(
        AuthState.isStudent,
        __renderMenuBar(1),
        rx.cond(
            AuthState.isTeacher,
            __renderMenuBar(2),
            rx.cond(
                AuthState.isParent,
                __renderMenuBar(3),
                None
            )
        )
    )


    
def __renderMenuBar(role):
    if str(role) == str(UserRoleEnum.STUDENT.value):
        mainPage = "/student-dashboard"
    elif str(role) == str(UserRoleEnum.PARENT.value):
        mainPage = "/parent-dashboard"
    elif str(role) == str(UserRoleEnum.TEACHER.value):
        mainPage = "/teacher-dashboard"
    else: 
        mainPage = "/"
        
    return rx.hstack(
        rx.box(
            rx.link(
                rx.image(
                    src="/CodeVenture.svg",
                    height="40px",
                    cursor="pointer",
                ),
                href=mainPage,
            ),
        ),
        rx.avatar(
            rx.link(
                rx.image(
                    src="/temp_dp.jpg",
                    border=f"2px solid {ColorEnum.PURPLE_300.value}",
                    border_radius="50%"
                ),
                href="/user-profile",
            ),
        ),
        padding="0 2em", 
        min_width="100vw",
        display="flex",
        justify_content="space-between",
        align_items="center",
    )