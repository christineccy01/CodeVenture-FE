import reflex as rx

from .page import Page
from ..components import pageWrapper
from .styles import module as style
from CodeVenture_FE.states import ModuleState

class ModulePage(Page):
    """ A class for the Module Page"""

    def __init__(self):
        super().__init__()
        self.id = ModuleState.learning_module['id']
        self.name = ModuleState.learning_module['name']
        self.module_tutorial = []
        
    def renderHeading(self):
        """
        render Page Heading
        """
        self.module_tutorial = ModuleState.all_tutorials_quizzes
        flag_links = rx.foreach(
                    ModuleState.all_tutorials_quizzes,
                    lambda all_tutorials_quizzes, index: 
                    self.__render_tutorial_quiz(
                        index, all_tutorials_quizzes
                    ),
                )
                        
        return rx.vstack(
            rx.hstack(
                rx.flex(
                    rx.vstack(
                        rx.text(f"Module {self.id}: {self.name}", style=style.heading_def),
                        rx.text("Attempt all topics, claim the flags, and test your knowledge with the challenge that awaits at the end of the road!", style=style.subheading),
                        align_items="start",
                        width="900px",
                    ),
                    rx.vstack(
                        rx.heading("Experience Gained from Module", style=style.experience_text),
                        rx.progress(
                            value=ModuleState.module_exp_gained,
                            color_scheme="purple",
                            style=style.progress_bar, 
                            width="100%"
                        ),
                        style=style.block_wrapper,
                    ),
                    margin_top="2em", 
                    align_items="start",
                    width="inherit",
                    justify_content="space-between"
                ),
                width="inherit",
            ),
            rx.hstack(
                flag_links,
                rx.cond(
                    ModuleState.challenge_unlocked,
                    rx.image(src="/Challenge_Unlocked.png", 
                             style=style.flag,
                             on_click=ModuleState.showChallengeModal),
                    rx.image(src="/Challenge_Locked.png", style=style.disabled),
                ),
                padding_top="4em",
                justify_content="space-evenly",
                width="inherit"
            ),
            width="inherit",
        )
        
    def __render_tutorial_quiz(self, index, tutorial_quiz):
        """
        Private Function to render respective tutorial quiz pair
        """
        return rx.link(
            rx.cond(
                index % 2 == 0,
                rx.image(src="/Tutorial.png", style=style.flag),
                rx.image(src="/Quiz.png", style=style.flag),
            ),
            on_mouse_over=ModuleState.showTutorialQuizInfo(tutorial_quiz),
            on_mouse_leave=ModuleState.closeTutorialQuizInfo,
            on_click=ModuleState.showConfirmModal(tutorial_quiz),
        )        
        
    def __renderConfirmationModal(self):
        """
        Private Function to render respective modal that shows confirmation
        request
        """
        return rx.modal(
            rx.modal_overlay(
                rx.modal_content(
                    rx.modal_header(
                        ModuleState.current_tutorial_quiz['name'], # Put tutorial name of the flag 
                        style=style.modal_heading,),
                    rx.modal_body(
                        rx.text(
                            "Experience Points to gain: ",
                            rx.cond(
                                ModuleState.is_completed,
                                0,
                                ModuleState.current_tutorial_quiz['experiencePoints'],
                            ),
                            style=style.modal_text
                        ),
                        rx.cond(
                                ModuleState.is_completed,
                                rx.text(
                                    "This journey has already been completed! Do you want to continue anyway?",
                                    style=style.completed_text
                                ),
                                        rx.text(
                                    "Are you sure you want to begin this journey?",
                                    style=style.modal_text
                                ),
                        ),
                        style=style.modal_content,
                    ),
                    rx.modal_footer(
                        rx.hstack(
                            rx.button(
                                "Cancel",
                                style=style.modal_button_alt,
                                on_click=ModuleState.closeConfirmModal,
                            ),
                            rx.button(
                                "Confirm",
                                style=style.modal_button,
                                on_click=ModuleState.proceedConfirmModal,
                            ),
                        ),
                        style=style.modal_content
                    ),
                    style=style.modal,
                ),
            ),
            is_open=ModuleState.confirmModalShow,
            is_centered=True,
            size="3xl",
        )
    
    def __renderPrereqModal(self):
        """
        Private Function to render pre-requisite modal pop-up
        """
        return rx.modal(
            rx.modal_overlay(
                rx.modal_content(
                    rx.modal_header(
                        "Prerequisite not completed!",
                        style=style.modal_heading,),
                    rx.modal_body(
                        rx.text(
                            f"Please complete this quiz's prerequisite before continuing.",
                            style=style.modal_text,
                            ),
                        rx.text(
                            f"Prequisite: {ModuleState.prereq_string}",
                            style=style.error_text,
                        ),
                        style=style.modal_content,
                    ),
                    rx.modal_footer(
                        rx.hstack(
                            rx.button(
                                "Close",
                                style=style.modal_button,
                                on_click=ModuleState.closePrereqModal,
                            ),
                        ),
                        style=style.modal_content
                    ),
                    style=style.modal,
                ),
            ),
            is_open=ModuleState.prereqModalShow,
            is_centered=True,
            size="3xl",
        )
            
    def __renderTutorialQuizInfo(self):
        """
        Private Function to render respective quiz info
        """
        return rx.vstack(
            rx.cond(
                ModuleState.show_tutorial_quiz,
                rx.text(
                    ModuleState.tute_quiz_heading, 
                    style=style.subheading
                    ),
                rx.text(
                    ModuleState.tute_quiz_heading, 
                    style=style.subheading, 
                    visibility="hidden"
                    ),
            ),
            rx.cond(
                ModuleState.show_tutorial_quiz,
                rx.text(
                    ModuleState.tute_quiz_status, 
                    style=style.subheading
                    ),
                rx.text(
                    ModuleState.tute_quiz_status, 
                    style=style.subheading, 
                    visibility="hidden"
                    ),
            ),
        )
    
    def renderPage(self):
        """
        Driver Function to render whole page
        """
        return pageWrapper(
            rx.vstack(
                self.renderHeading(),
                self.__renderConfirmationModal(),
                self.__renderPrereqModal(),
                self.__renderTutorialQuizInfo(),
                style=style.content_wrapper,
                padding_bottom="0",
            ),
            rx.image(
                src="/Moon.png",
                position="relative",
                height="70%",
                width="70%",
                z_index="1",
            ),
            width="100%",
            padding_bottom="0",
            height="100vh",
            overflow="hidden",
        )