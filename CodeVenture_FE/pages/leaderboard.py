import reflex as rx
from .page import Page
from ..components import pageWrapper
from .styles import leaderboard as style
from ..states import LeaderboardState

class LeaderboardPage(Page):
    """ A class for the Leaderboard Page
    """

    def __renderHeading(self):
        """
        Render Page Heading
        """
        return rx.box(
                rx.span("Welcome to the ", style=style.heading_def, margin_right="12px"),
                rx.span(
                    "Leaderboard", 
                    style=style.heading_color
                ),
                rx.span("!", style=style.heading_def),
                rx.text("See how your perform compared with the rest of your friends.", style=style.subheading),
                style=style.heading_wrapper,
            )
    
    def __renderLeaderboard(self, index, student):
        """
        Render Leaderboard
        """
        return rx.cond(
                student["username"] == LeaderboardState.user["username"],
                rx.hstack(
                        rx.hstack(
                            rx.text(
                                index + 1,
                                ". ",
                                margin_right="1em",
                            ),
                            rx.text(
                                student["firstName"],
                                " ", 
                                student["lastName"], 
                            ),
                        ),
                        rx.text(
                            student["totalExperiencePoints"],
                            " EXP"
                        ),
                        style=style.leaderboard_emp,
                        justify_content="space-between"
                    ),
                    rx.hstack(
                        rx.hstack(
                            rx.text(
                                index + 1,
                                ". ",
                                margin_right="1em",
                            ),
                            rx.text(
                                student["firstName"],
                                " ", 
                                student["lastName"], 
                            ),
                        ),
                        rx.text(
                            student["totalExperiencePoints"],
                            " EXP"
                        ),
                        style=style.leaderboard,
                        justify_content="space-between"
                    )
                )

    def renderPage(self):
        """
        Driver Function to render whole page
        """
        return pageWrapper(
            rx.vstack(
                self.__renderHeading(),
                rx.vstack(
                    rx.foreach(
                        LeaderboardState.students,
                        lambda students, index: 
                        self.__renderLeaderboard(
                            index, students
                        ),
                    ),
                    align_items="center",
                    width="inherit"
                ),
                style=style.content_wrapper,
            ),
        )