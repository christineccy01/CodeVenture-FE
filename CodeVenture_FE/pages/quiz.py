import reflex as rx
from .page import Page
from ..components import pageWrapper
from .styles import tutorial as style
from CodeVenture_FE.states import QuizState
from ..enum import ContentTypeEnum

class QuizPage(Page):
    """ A class for the Quiz Page"""""

    def __init__(self):
        super().__init__()
    
    def __renderStartPage(self):
        """
        Private Function to render quiz start page
        """
        return rx.vstack(
            rx.box(
                rx.box(
                    rx.text(
                        "Welcome to ",
                        QuizState.quiz["name"],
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
                    on_click=QuizState.showQuiz,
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
                        QuizState.index != 0,
                        rx.button(
                            "Back",
                            style=style.button_alt,
                            on_click=QuizState.prevContent,
                        ),
                        rx.button(
                            "Back",
                            style=style.button_alt,
                            visibility="hidden"
                        )
                    ),
                    rx.cond(
                        QuizState.index != QuizState.quiz_length,
                        rx.button(
                            "Next",
                            style=style.button,
                            on_click=QuizState.nextContent,
                            is_disabled=~QuizState.is_answered,
                        ),
                        rx.button(
                            "Finish",
                            style=style.button,
                            on_click=QuizState.endQuiz,
                            is_disabled=~QuizState.is_answered,
                        )
                    ),
                    width="inherit",
                    align_items="end",
                    justify_content="space-between",
                )
    
    def __renderOptions(self, index, option):
        """
        Private Function to render options for the respective quiz
        """
        return rx.cond(
            QuizState.user_answers_index[QuizState.index] == index,
            rx.button(
                option, 
                style=style.option_button_selected,
                on_click=QuizState.selectAnswer(index, option)
            ),
            rx.button(
                option, 
                style=style.option_button,
                on_click=QuizState.selectAnswer(index, option)
            ),
        )
    
    def __renderFeedback(self, index, option):
        """
        Private Function to render feedback provided by teacher
        """
        return rx.cond(
            ~QuizState.correct_answers_bool[index],
            rx.text(
                f"Question {index + 1}: ",
                option, 
                style=style.example_text
            )
        )
    
    def __renderQuiz(self):
        """
        Private Function to render quiz
        """
        return rx.vstack(
                    rx.cond(
                        QuizState.current_content["contentType"] == ContentTypeEnum.SHORT_ANSWER.value,
                        rx.box(
                            rx.box(
                                rx.text(
                                    QuizState.current_content["description"],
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
                                    QuizState.current_content["description"],
                                    style=style.heading_color,
                                ),
                                style=style.heading_wrapper,
                            ),
                            rx.vstack(
                                rx.foreach(
                                    QuizState.current_options,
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
        Private Function to render completion end page
        """
        return rx.vstack(
            rx.cond(
                QuizState.is_all_correct,
                rx.box(
                    rx.box(
                        rx.text(
                            "Congratulations on completing ",
                            QuizState.quiz["name"],
                            "!",
                            style=style.heading_color,
                        ),
                        style=style.heading_wrapper,
                    ),
                    rx.cond(
                        QuizState.not_first_attempt,
                        rx.text(
                            "You have completed your journey once again. Great job and keep on adventuring!",
                            style=style.subheading,
                        ),
                        rx.text(
                            "You have gained all of the ",
                            QuizState.quiz["experiencePoints"],
                            " experience points within this module. Great job and keep on adventuring!",
                            style=style.subheading,
                        ),
                    ),
                    rx.button(
                        "Return to Dashboard",
                        style=style.button,
                        on_click=QuizState.returnToDashboard,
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
                            QuizState.gained_exp_points,
                            style=style.subheading,
                        ),
                        rx.text(
                            "Feedback on your questions are as follows:",
                            style=style.subheading,
                        ),
                        rx.foreach(
                            QuizState.correct_answers,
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
                            on_click=QuizState.retry,
                        ),
                        rx.button(
                            "Return to Dashboard",
                            style=style.button,
                            on_click=QuizState.returnToDashboard,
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
                    QuizState.is_start,
                    rx.cond(
                        QuizState.is_complete,
                        self.__renderEndPage(),
                        self.__renderQuiz(),
                    ),
                    self.__renderStartPage(),
                ),
                style=style.content_wrapper,
            )
        )
