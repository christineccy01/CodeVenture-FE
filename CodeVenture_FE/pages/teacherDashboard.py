import reflex as rx
from .page import Page
from ..components import pageWrapper
from .styles import teacherDashboard as style
from ..styles.colors import ColorEnum
import requests
from CodeVenture_FE.states import TeacherDashboardState, ModuleState, UserProfileState


class TeacherDashboardPage(Page):
    """ A class for the Teacher Dashboard Page
    """

    def __init__(self):
        super().__init__()
        self.learning_modules = requests.get("http://127.0.0.1:5000/getAllLearningModules").json()
        self.tutorials = requests.get("http://127.0.0.1:5000/getAllTutorials").json()
        self.tutorial_quizzes = requests.get("http://127.0.0.1:5000/getAllTutorialQuizzes").json()

    def __renderHeading(self):
        """
        Private Function to render page heading
        """
        return rx.box(
                rx.span("Welcome back, ", style=style.heading_def, margin_right="12px"),
                rx.hstack(
                    rx.span(
                        TeacherDashboardState.user["firstName"], 
                        style=style.heading_color
                        ),
                    rx.span(
                        TeacherDashboardState.user["lastName"], 
                        style=style.heading_color
                        ),
                ),
                rx.span("!", style=style.heading_def),
                style=style.heading_wrapper,
            )
        
    def __renderOptions(self):
        """
        Private Function to render all options for the teacher
        """
        # buttons to create learning module and class
        return rx.hstack(
            rx.button(
                "+ Create new learning module",
                type_="submit",
                style=style.button,
                on_click=TeacherDashboardState.openCreateModuleModal,
            )
        )
    
    def __renderDetails(self):  
        """
        Private Function to render details of the respective student
        """ 
        # show all learning modules
        module_box = []
        for module in self.learning_modules:
            module_box.append(
                rx.hstack(
                    rx.list_item(
                    rx.text(module["name"], style=style.details_text),
                ),
                rx.button(
                    "Edit",
                    type_="submit",
                    style=style.button,
                    on_click=TeacherDashboardState.editModule(module['id']),
                ),
                justify_content="space-between",
            )
        )
        return rx.flex(
            rx.vstack(
                rx.text("Your Modules", style=style.heading_4),
                rx.list(
                    *module_box, 
                    width="100%", 
                    padding="0em 2.5em"
                ),
                style=style.block_wrapper,
            )
        )
                    
    
    def __renderCreateModule(self):
        """
        Private Function to create module
        """
        return rx.modal(
            rx.modal_overlay(
                rx.modal_content(
                    rx.modal_header(
                        "Create New Learning Module",
                        style=style.modal_heading,
                    ),
                    rx.modal_body(
                        rx.vstack(
                            rx.form_control(
                                rx.form_label(
                                    "Module Name", 
                                    style=style.label,
                                ),
                                rx.input(
                                    id="module_name_input",
                                    type_="text",
                                    style=style.input_field,
                                    on_change=TeacherDashboardState.add_newModuleName,
                                )
                            ),
                            rx.form_control(
                                rx.form_label(
                                    "Module Description", 
                                    style=style.label,
                                ),
                                rx.input(
                                    id="module_desc_input",
                                    type_="text",
                                    style=style.input_field,
                                    on_change=TeacherDashboardState.add_newModuleDesc,
                                )
                            ),
                            rx.form_control(
                                rx.form_label(
                                    "Total Experience Points", 
                                    style=style.label,
                                ),
                                rx.input(
                                    id="module_points_input",
                                    type_="text",
                                    style=style.input_field,
                                    on_change=TeacherDashboardState.add_newModulePoints,
                                )
                            ),
                            gap="1em",
                        ),
                        style=style.modal_content
                    ),
                    rx.modal_footer(
                        rx.hstack(
                            rx.cond(
                                TeacherDashboardState.notSave,
                                rx.button(
                                    "Cancel",
                                    style=style.modal_button_alt,
                                    on_click=TeacherDashboardState.resetAndClose,
                                ),
                            ),
                            rx.cond(
                                TeacherDashboardState.isSave,
                                rx.button(
                                    "Next",
                                    style=style.modal_button,
                                    on_click=TeacherDashboardState.openCreateTutorialModal,
                                    is_disabled=TeacherDashboardState.isModuleSaveDisabled,
                                ),
                                rx.button(
                                    "Save Changes",
                                    style=style.modal_button,
                                    on_click=TeacherDashboardState.saveModuleChanges,
                                    is_disabled=TeacherDashboardState.isModuleSaveDisabled,
                                )
                            ),
                            rx.cond(
                                TeacherDashboardState.pointNotDigit,
                                rx.form_error_message(
                                    "Point should be an integer",
                                    style=style.error_input_field,
                                ),
                            ),
                        ),
                        style=style.modal_content
                    ),
                    style=style.modal
                ),
            ),
            is_open=TeacherDashboardState.createModuleModalShow,
            is_centered=True,
            size="2xl",
        )
    
    def __renderCreateTutorial(self):
        """
        Private Function to render creation of tutorial
        """
        return rx.modal(
            rx.modal_overlay(
                rx.modal_content(
                    rx.modal_header(
                        "Create New Tutorial",
                        style=style.modal_heading,
                    ),
                    rx.modal_body(
                        rx.vstack(
                            rx.form_control(
                                rx.form_label(
                                    "Tutorial Name", 
                                    style=style.label,
                                ),
                                rx.input(
                                    id="tutorial_name_input",
                                    type_="text",
                                    style=style.input_field,
                                    on_change=TeacherDashboardState.add_newTutorialName,
                                )
                            ),
                            rx.form_control(
                                rx.form_label(
                                    "Experience Points", 
                                    style=style.label,
                                ),
                                rx.input(
                                    id="tutorial_points_input",
                                    type_="text",
                                    style=style.input_field,
                                    on_change=TeacherDashboardState.add_newTutorialPoints,
                                )
                            ),
                            gap="1em",
                        ),
                        style=style.modal_content
                    ),
                    rx.modal_footer(
                        rx.hstack(
                            rx.cond(
                                TeacherDashboardState.notSave,
                                rx.button(
                                    "Cancel",
                                    style=style.modal_button_alt,
                                    on_click=TeacherDashboardState.resetAndClose,
                                ),
                            ),
                            rx.cond(
                                TeacherDashboardState.isSave,
                                rx.button(
                                    "Next",
                                    style=style.modal_button,
                                    on_click=TeacherDashboardState.openCreateTutorialContentModal,
                                    is_disabled=TeacherDashboardState.isTutorialSaveDisabled,
                                ),
                                rx.button(
                                    "Save Changes",
                                    style=style.modal_button,
                                    on_click=TeacherDashboardState.saveTutorialChanges,
                                    is_disabled=TeacherDashboardState.isTutorialSaveDisabled,
                                )
                            ),
                        ),
                        style=style.modal_content
                    ),
                    style=style.modal
                ),
            ),
            is_open=TeacherDashboardState.createTutorialModalShow,
            is_centered=True,
            size="2xl",
        )
        
    def __renderTutorialContent(self):
        """
        Private Function to render creation of tutorial content
        """
        return rx.cond(
                TeacherDashboardState.isAddAnotherTuteContent,
                rx.modal(
                rx.modal_overlay(
                    rx.modal_content(
                        rx.modal_header(
                            "Create New Tutorial Content",
                            style=style.modal_heading,
                        ),
                        rx.modal_body(
                            rx.vstack(
                                rx.form_control(
                                    rx.form_label(
                                        "Content Name", 
                                        style=style.label,
                                    ),
                                    rx.input(
                                        id="content_name_input",
                                        type_="text",
                                        style=style.input_field,
                                        on_change=TeacherDashboardState.add_newTuteContentName,
                                    )
                                ),
                                rx.form_control(
                                    rx.form_label(
                                        "Description", 
                                        style=style.label,
                                    ),
                                    rx.input(
                                        id="content_desc_input",
                                        type_="text",
                                        style=style.input_field,
                                        on_change=TeacherDashboardState.add_newTuteContentDesc,
                                    )
                                ),
                                rx.form_control(
                                    rx.form_label(
                                        "Experience Points", 
                                        style=style.label,
                                    ),
                                    rx.input(
                                        id="`content_points_input",
                                        type_="text",
                                        style=style.input_field,
                                        on_change=TeacherDashboardState.add_newTuteContentPoints,
                                    )
                                ),
                                gap="1em",
                            ),
                            style=style.modal_content
                        ),
                        rx.modal_footer(
                            rx.hstack(
                                rx.cond(
                                    TeacherDashboardState.notSave,
                                    rx.button(
                                        "Cancel",
                                        style=style.modal_button_alt,
                                        on_click=TeacherDashboardState.resetAndClose,
                                    ),
                                ),
                                rx.cond(
                                    TeacherDashboardState.isSave,
                                    rx.box(
                                        rx.button(
                                            "Add Another Content",
                                            style=style.modal_button,
                                            on_click=TeacherDashboardState.addAnotherTuteContent,
                                        ),
                                        rx.button(
                                            "Next",
                                            style=style.modal_button,
                                            on_click=TeacherDashboardState.openCreateQuizModal,
                                            is_disabled=TeacherDashboardState.isTutorialContentSaveDisabled,
                                        ),
                                    ),
                                    rx.button(
                                        "Save Changes",
                                        style=style.modal_button,
                                        on_click=TeacherDashboardState.saveTutorialContentChanges,
                                        is_disabled=TeacherDashboardState.isTutorialContentSaveDisabled,
                                    )
                                ),
                            ),
                            style=style.modal_content
                        ),
                        style=style.modal
                    ),
                ),
                is_open=TeacherDashboardState.createTutorialContentModalShow,
                is_centered=True,
                size="2xl",
            )
        )
        
    def __renderQuiz(self):
        """
        Private Function to render creation of quiz
        """ 
        return rx.modal(
            rx.modal_overlay(
                rx.modal_content(
                    rx.modal_header(
                        "Create New Quiz",
                        style=style.modal_heading,
                    ),
                    rx.modal_body(
                        rx.vstack(
                            rx.form_control(
                                rx.form_label(
                                    "Quiz Name", 
                                    style=style.label,
                                ),
                                rx.input(
                                    id="quiz_name_input",
                                    type_="text",
                                    style=style.input_field,
                                    on_change=TeacherDashboardState.add_newQuizName,
                                )
                            ),
                            rx.form_control(
                                rx.form_label(
                                    "Experience Points", 
                                    style=style.label,
                                ),
                                rx.input(
                                    id="quiz_points_input",
                                    type_="text",
                                    style=style.input_field,
                                    on_change=TeacherDashboardState.add_newQuizPoints,
                                )
                            ),
                            gap="1em",
                        ),
                        style=style.modal_content
                    ),
                    rx.modal_footer(
                        rx.hstack(
                            rx.cond(
                                TeacherDashboardState.notSave,
                                rx.button(
                                    "Cancel",
                                    style=style.modal_button_alt,
                                    on_click=TeacherDashboardState.resetAndClose,
                                ),
                            ),
                            rx.cond(
                                TeacherDashboardState.isSave,
                                rx.button(
                                    "Next",
                                    style=style.modal_button,
                                    on_click=TeacherDashboardState.openCreateQuizContentModal,
                                    is_disabled=TeacherDashboardState.isQuizSaveDisabled,
                                ),
                                rx.button(
                                    "Save Changes",
                                    style=style.modal_button,
                                    on_click=TeacherDashboardState.saveQuizChanges,
                                    is_disabled=TeacherDashboardState.isQuizSaveDisabled,
                                )
                            ),
                        ),
                        style=style.modal_content
                    ),
                    style=style.modal
                ),
            ),
            is_open=TeacherDashboardState.createQuizModalShow,
            is_centered=True,
            size="2xl",
        )
    
    def __renderQuizContent(self):
        """
        Private Function to render creation of quiz content
        """ 
        return rx.cond(
            TeacherDashboardState.isAddAnotherQuizContent,
            rx.modal(
                rx.modal_overlay(
                    rx.modal_content(
                        rx.modal_header(
                            "Create New Quiz Content",
                            style=style.modal_heading,
                        ),
                        rx.modal_body(
                            rx.vstack(
                                rx.form_control(
                                    rx.form_label(
                                        "Quiz Content Name", 
                                        style=style.label,
                                    ),
                                    rx.input(
                                        id="quiz_content_name_input",
                                        type_="text",
                                        style=style.input_field,
                                        on_change=TeacherDashboardState.add_newQuizContentName,
                                    )
                                ),
                                rx.form_control(
                                    rx.form_label(
                                        "Description", 
                                        style=style.label,
                                    ),
                                    rx.input(
                                        id="quiz_content_desc_input",
                                        type_="text",
                                        style=style.input_field,
                                        on_change=TeacherDashboardState.add_newQuizContentDesc,
                                    )
                                ),
                                rx.form_control(
                                    rx.form_label(
                                        "Experience Points", 
                                        style=style.label,
                                    ),
                                    rx.input(
                                        id="quiz_content_points_input",
                                        type_="text",
                                        style=style.input_field,
                                        on_change=TeacherDashboardState.add_newQuizContentPoints,
                                    )
                                ),
                                rx.form_control(
                                    rx.form_label(
                                        "Options", 
                                        style=style.label,
                                    ),
                                    rx.input(
                                        id="quiz_content_options_input_1",
                                        type_="text",
                                        style=style.input_field,
                                        on_change=TeacherDashboardState.add_newQuizContentOptions,
                                    ),
                                    rx.input(
                                        id="quiz_content_options_input_2",
                                        type_="text",
                                        style=style.input_field,
                                        on_change=TeacherDashboardState.add_newQuizContentOptions,
                                    ), 
                                    rx.input(
                                        id="quiz_content_options_input_3",
                                        type_="text",
                                        style=style.input_field,
                                        on_change=TeacherDashboardState.add_newQuizContentOptions,
                                    ), 
                                    rx.input(
                                        id="quiz_content_options_input_4",
                                        type_="text",
                                        style=style.input_field,
                                        on_change=TeacherDashboardState.add_newQuizContentOptions,
                                    ), 
                                    style = style.input_field_gap,
                                ),
                                rx.form_control(
                                    rx.form_label(
                                        "Solution", 
                                        style=style.label,
                                    ),
                                    rx.input(
                                        id="quiz_content_solution_input",
                                        type_="text",
                                        style=style.input_field,
                                        on_change=TeacherDashboardState.add_newQuizContentSolution,
                                    )
                                ),
                                gap="1em",
                            ),
                            style=style.modal_content
                        ),
                        rx.modal_footer(
                            rx.hstack(
                                rx.cond(
                                    TeacherDashboardState.notSave,
                                    rx.button(
                                        "Cancel",
                                        style=style.modal_button_alt,
                                        on_click=TeacherDashboardState.resetAndClose,
                                    ),
                                ),
                                rx.cond(
                                    TeacherDashboardState.isSave,
                                    rx.box(
                                        rx.button(
                                            "Add Another Quiz Content",
                                            style=style.modal_button,
                                            on_click=TeacherDashboardState.addAnotherQuizContent,
                                        ),
                                        rx.button(
                                            "Confirm",
                                            style=style.modal_button,
                                            on_click=TeacherDashboardState.confirmAllChanges,
                                            is_disabled=TeacherDashboardState.isQuizContentSaveDisabled,
                                        ),
                                    ),
                                    rx.button(
                                        "Save Changes",
                                        style=style.modal_button,
                                        on_click=TeacherDashboardState.saveQuizContentChanges,
                                        is_disabled=TeacherDashboardState.isQuizContentSaveDisabled,
                                    )
                                ),
                            ),
                            style=style.modal_content
                        ),
                        style=style.modal
                    ),
                ),
                is_open=TeacherDashboardState.createQuizContentModalShow,
                is_centered=True,
                size="2xl",
            )
        )
        
    

    def renderPage(self):
        """
        Driver Function for rendering page
        """
        return pageWrapper(
            rx.vstack(
                self.__renderHeading(),
                self.__renderOptions(),
                self.__renderDetails(),
                self.__renderCreateModule(),
                self.__renderCreateTutorial(),
                self.__renderTutorialContent(),
                self.__renderQuiz(),
                self.__renderQuizContent(),
                style=style.content_wrapper,
            ),
        )