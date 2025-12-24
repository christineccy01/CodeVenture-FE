import reflex as rx
from .page import Page
from ..components import pageWrapper
from .styles import tutorial as style
from ..enum import ContentTypeEnum
from CodeVenture_FE.states import TutorialState

class TutorialPage(Page):
    """ A class for the Tutorial Page"""

    def __init__(self):
        super().__init__()
    
    def __renderStartPage(self):
        """
        Private Function to render tutorial start page
        """
        return rx.vstack(
            rx.box(
                rx.box(
                    rx.text(
                        "Welcome to ",
                        TutorialState.tutorial["name"],
                        style=style.heading_color,
                    ),
                    style=style.heading_wrapper,
                ),
                rx.text(
                    "You can begin your journey anytime by clicking the button below",
                    style=style.subheading,
                ),
                rx.button(
                    "Start Now",
                    style=style.button,
                    on_click=TutorialState.showTutorial,
                ),
                style = style.box_wrapper_alt,
            ),
            style=style.block_wrapper,
            position="absolute",
        )
    
    def __renderButtons(self):
        """
        Private Function to render buttons
        """
        return rx.hstack(
                    rx.cond(
                        TutorialState.index != 0,
                        rx.button(
                            "Back",
                            style=style.button_alt,
                            on_click=TutorialState.prevContent,
                        ),
                        rx.button(
                            "Back",
                            style=style.button_alt,
                            visibility="hidden"
                        )
                    ),
                    rx.cond(
                        TutorialState.index != TutorialState.tutorial_length,
                        rx.button(
                            "Next",
                            style=style.button,
                            on_click=TutorialState.nextContent,
                        ),
                        rx.button(
                            "Finish",
                            style=style.button,
                            on_click=TutorialState.endTutorial,
                        )
                    ),
                    width="inherit",
                    align_items="end",
                    justify_content="space-between",
                )
    
    def __renderExample(self, index, example):
        """
        Private Function to render examples
        """
        return rx.text(example, style=style.example_text)
    
    def __renderTutorial(self):
        """
        Private Function to render tutorial entity
        """
        return rx.vstack(
                    rx.cond(
                        TutorialState.current_content["contentType"] == ContentTypeEnum.EXTRACT.value,
                        rx.box(
                            rx.box(
                                rx.text(
                                    TutorialState.current_content["description"],
                                    style=style.heading_color,
                                ),
                                style=style.heading_wrapper,
                            ),
                            self.__renderButtons(),
                            style = style.box_wrapper_alt,
                        ),
                        rx.box(
                            rx.box(
                                rx.text(
                                    TutorialState.current_content["description"],
                                    style=style.heading_color,
                                ),
                                style=style.heading_wrapper,
                            ),
                            rx.vstack(
                                rx.foreach(
                                    TutorialState.current_options,
                                    lambda current_options, index: 
                                    self.__renderExample(
                                        index, current_options
                                    ),
                                ),
                                align_items="start",
                                margin_bottom="2em",
                                max_height="40vh",
                                overflow="scroll",
                                width="100%"
                            ),
                            self.__renderButtons(),
                            style = style.box_wrapper_alt,
                        )
                    ),
                    style=style.block_wrapper,
                    position="absolute",
                ) 
     
    def __renderEndPage(self):
        """
        Private Function to render completion end page
        """
        return rx.vstack(
            rx.box(
                rx.box(
                    rx.text(
                        "Congratulations on completing ",
                        TutorialState.tutorial["name"],
                        "!",
                        style=style.heading_color,
                    ),
                    style=style.heading_wrapper,
                ),
                rx.cond(
                    TutorialState.not_first_attempt,
                    rx.text(
                        "You have completed your journey once again. Great job and keep on adventuring!",
                        style=style.subheading,
                    ),
                    rx.text(
                        "You have gained ",
                        TutorialState.tutorial["experiencePoints"],
                        " experience points. Great job and keep on adventuring!",
                        style=style.subheading,
                    ),
                ),
                rx.button(
                    "Return to Dashboard",
                    style=style.button,
                    on_click=TutorialState.returnToDashboard,
                ),
                style = style.box_wrapper_alt,
            ),
            style=style.block_wrapper,
            position="absolute",
        )
    
    def renderPage(self):
        """
        Driver Function to render page
        """
        return pageWrapper(
            rx.vstack(
                rx.image(
                    src="/Frame.png",
                    width="95vw",
                    height="100vh",
                    position="relative",
                ),
                rx.cond(
                    TutorialState.is_start,
                    rx.cond(
                        TutorialState.is_complete,
                        self.__renderEndPage(),
                        self.__renderTutorial(),
                    ),
                    self.__renderStartPage(),
                ),
                style=style.content_wrapper,
            )
        )
