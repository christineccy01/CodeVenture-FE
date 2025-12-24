import reflex as rx
from .page import Page
from ..components import pageWrapper
from .styles import tutorial as style
from CodeVenture_FE.states import ChallengeState
from ..enum import ContentTypeEnum

class ChallengePage(Page):
    """ A class for Challenge Page
    """

    def __init__(self):
        super().__init__()
    
    def __renderStartPage(self):
        """
        Render Whole Challenge Start Page
        """
        return rx.vstack(
            rx.box(
                rx.box(
                    rx.text(
                        "Welcome to ",
                        ChallengeState.quiz["name"],
                        style=style.heading_color,
                    ),
                    style=style.heading_wrapper,
                ),
                rx.text(
                    "You can begin your attempt anytime by clicking the button below",
                    style=style.subheading,
                ),
                rx.button(
                    "Start Now",
                    style=style.button,
                    on_click=ChallengeState.showChallenge,
                ),
                style = style.box_wrapper_alt,
            ),
            style=style.block_wrapper,
            position="absolute",
        )
    
    def __renderButtons(self):
        """
        Render all required buttons for the page
        """
        return rx.hstack(
                    rx.cond(
                        ChallengeState.index != 0,
                        rx.button(
                            "Back",
                            style=style.button_alt,
                            on_click=ChallengeState.prevContent,
                        ),
                        rx.button(
                            "Back",
                            style=style.button_alt,
                            visibility="hidden"
                        )
                    ),
                    rx.cond(
                        ChallengeState.index != ChallengeState.quiz_length,
                        rx.button(
                            "Next",
                            style=style.button,
                            on_click=ChallengeState.nextContent,
                            is_disabled=~ChallengeState.is_answered,
                        ),
                        rx.button(
                            "Finish",
                            style=style.button,
                            on_click=ChallengeState.endChallenge,
                            is_disabled=~ChallengeState.is_answered,
                        )
                    ),
                    width="inherit",
                    align_items="end",
                    justify_content="space-between",
                )
    
    def __renderOptions(self, index, option):
        """
        Render Options for the user to select based on the challenge
        """
        return rx.cond(
            ChallengeState.user_answers_index[ChallengeState.index] == index,
            rx.button(
                option, 
                style=style.option_button_selected,
                on_click=ChallengeState.selectAnswer(index, option)
            ),
            rx.button(
                option, 
                style=style.option_button,
                on_click=ChallengeState.selectAnswer(index, option)
            ),
        )
    
    def __renderFeedback(self, index, option):
        """
        Render Feedback provided from the teacher
        """
        return rx.cond(
            ~ChallengeState.correct_answers_bool[index],
            rx.text(
                f"Question {index + 1}: ",
                option, 
                style=style.example_text
            )
        )
    
    def __renderQuiz(self):
        """
        Render Quiz for the user
        """
        return rx.vstack(
                    rx.cond(
                        ChallengeState.current_content["contentType"] == ContentTypeEnum.SHORT_ANSWER.value,
                        rx.box(
                            rx.box(
                                rx.text(
                                    ChallengeState.current_content["description"],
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
                                    ChallengeState.current_content["description"],
                                    style=style.heading_color,
                                ),
                                style=style.heading_wrapper,
                            ),
                            rx.vstack(
                                rx.foreach(
                                    ChallengeState.current_options,
                                    lambda current_options, index: 
                                    self.__renderOptions(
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
        Render end page when student has completed challenge/quiz
        """
        return rx.vstack(
            rx.cond(
                ChallengeState.is_all_correct,
                rx.box(
                    rx.box(
                        rx.text(
                            "Congratulations on completing ",
                            ChallengeState.quiz["name"],
                            "!",
                            style=style.heading_color,
                        ),
                        style=style.heading_wrapper,
                    ),
                    rx.cond(
                        ChallengeState.not_first_attempt,
                        rx.text(
                            "You have completed your journey once again. Great job and keep on adventuring!",
                            style=style.subheading,
                        ),
                        rx.text(
                            "You have gained all of the ",
                            ChallengeState.quiz["experiencePoints"],
                            " experience points within this module. Great job and keep on adventuring!",
                            style=style.subheading,
                        ),
                    ),
                    rx.button(
                        "Return to Dashboard",
                        style=style.button,
                        on_click=ChallengeState.returnToDashboard,
                    ),
                    style = style.box_wrapper_alt,
                ),
                rx.box(
                    rx.box(
                        rx.text(
                            "Oops... It seems that there were some mistakes, don't give up and try again!",
                            style=style.heading_color,
                        ),
                        style=style.heading_wrapper,
                    ),
                    rx.vstack(
                        rx.text(
                            "Experience points gained in this attempt: ",
                            ChallengeState.gained_exp_points,
                            style=style.subheading,
                        ),
                        rx.text(
                            "Feedback on your questions are as follows:",
                            style=style.subheading,
                        ),
                        rx.foreach(
                            ChallengeState.correct_answers,
                            lambda correct_answers, index: 
                            self.__renderFeedback(
                                index, correct_answers
                            ),
                        ),
                        align_items="start",
                        margin_bottom="2em",
                        max_height="40vh",
                        overflow="scroll",
                        width="100%"
                    ),
                    rx.hstack(
                        rx.button(
                            "Retry",
                            style=style.button_alt,
                            on_click=ChallengeState.retry,
                        ),
                        rx.button(
                            "Return to Dashboard",
                            style=style.button,
                            on_click=ChallengeState.returnToDashboard,
                        ),
                        width="inherit",
                        justify_content="end",
                        align_items="end",
                    ),
                    style = style.box_wrapper_alt,
                ),
            ),
            style=style.block_wrapper,
            position="absolute",
        )
    
    def renderPage(self):
        """
        Driver Function to Render all Pages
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
                    ChallengeState.is_start,
                    rx.cond(
                        ChallengeState.is_complete,
                        self.__renderEndPage(),
                        self.__renderQuiz(),
                    ),
                    self.__renderStartPage(),
                ),
                style=style.content_wrapper,
            )
        )
