import reflex as rx
from .page import Page
from ..components import pageWrapper
from .styles import studentDashboard as style
from CodeVenture_FE.states import DashboardState, ModuleState, LeaderboardState
import requests
from ..enum import ModuleEnum


class StudentDashboardPage(Page):
    """ A class for the Student Dashboard Page"""

    def __init__(self):
        super().__init__()
        self.learning_modules = requests.get("http://127.0.0.1:5000/getAllLearningModules").json()
        self.tutorials = requests.get("http://127.0.0.1:5000/getAllTutorials").json()
        self.tutorial_quizzes = requests.get("http://127.0.0.1:5000/getAllTutorialQuizzes").json()

        self.task_list = DashboardState.task_list
        self.full_module_list = DashboardState.full_module_list

    def __renderHeading(self):
        """
        Private Function to render page heading
        """
        return rx.hstack(
                    rx.box(
                        rx.span("Welcome back, ", style=style.heading_def, margin_right="12px"),
                        rx.hstack(
                            rx.span(
                                DashboardState.user["firstName"], 
                                style=style.heading_color
                                ),
                            rx.span(
                                DashboardState.user["lastName"], 
                                style=style.heading_color
                                ),
                        ),
                        rx.span("!", style=style.heading_def),
                        style=style.heading_wrapper,
                    ),
                    rx.button(
                        rx.text("Go to Leaderboard"),
                        rx.icon(
                            tag="chevron_right",
                            style=style.progress_icon,
                        ),
                        style=style.button,
                        on_click=LeaderboardState.goToLeaderboard
                    ),
                    justify_content="space-between",
                    align_items="end",
                    width="inherit",
                )

    def __renderModule(self):
        """
        Private function to render learning modules
        """        
        module_content = []
        for index, module in enumerate(self.learning_modules):
            module_name = module.get("name", "Module Name")

            if index == 0:
                module_content.append(
                rx.vstack(
                        rx.image(src="/Location.svg", style=style.pointer),
                        rx.link(
                            rx.image(src="/Planet.svg", style=style.planet_image),
                            on_click=ModuleState.goToModule(module["id"]),
                        ),
                        rx.text(f"Module {index + 1}", 
                                style=style.heading_5, 
                                padding_top="1em"),
                        rx.text(module_name, 
                                style=style.heading_5, 
                                height="80px"),
                        z_index="2"
                    ),
                )   

            else:
                module_content.append(
                    rx.vstack(
                        rx.image(src="/Location.svg", style=style.pointer, visibility="hidden"),
                        rx.link(
                            rx.image(src="/Planet.svg", style=style.planet_disabled),
                            # on_click=ModuleState.goToModule(module["id"]),
                        ),
                        rx.text(f"Module {index + 1}", 
                                style=style.heading_5, 
                                padding_top="1em",
                                visibility="hidden",),
                        rx.text(module_name, 
                                style=style.heading_5,
                                height="80px",
                                visibility="hidden"),
                        z_index="2"
                    ),
                )

        return rx.hstack(
                *module_content,
                rx.image(src="/SolarLine.svg", style=style.line),
                style=style.hr_wrapper,
                position="relative",
                width="inherit",
                overflow="scroll"
        )
    
    def __renderDetails(self):
        """
        Private Function to render details of the respective student
        """  
        tasks = rx.foreach(
                    self.task_list, 
                    render_fn=self.__renderTask,
                )
        
        progress = rx.list(
            rx.foreach(
                self.full_module_list, 
                render_fn=self.__renderProgressBar,
            ),
            width="inherit", 
            padding="0 0 0 5.25em", 
            display="flex",
            flex_direction="column", 
            gap="1em"
        )

        module_content = []
        for index, module in enumerate(self.learning_modules):
            module_name = module.get("name", "Module Name")

            if index == 0:
                progress_value = DashboardState.total_completed

                module_content.append(
                    rx.vstack(
                        rx.hstack(
                            rx.cond(
                                ~DashboardState.progressBarsShow,
                                rx.icon(
                                    tag="chevron_right",
                                    style=style.progress_icon,
                                    on_click=DashboardState.toggleProgressBars,
                                ),
                                rx.icon(
                                    tag="chevron_down",
                                    style=style.progress_icon,
                                    on_click=DashboardState.toggleProgressBars,
                                ),
                            ),
                            rx.text(f"Module {index + 1}: {module_name}", style=style.progress_heading),
                            rx.vstack(
                                rx.text(f"{progress_value}%", style=style.progress_text),
                                rx.progress(value=progress_value,
                                    color_scheme="purple",
                                    style=style.progress_bar, 
                                    width="inherit"
                                ),
                                width="inherit",
                                display="flex",
                                align_items="end",
                            ),
                            width="inherit"
                        ),
                    rx.cond(
                        DashboardState.progressBarsShow,
                        progress,
                    ),
                    width="inherit",
                )
            )   

            else:
                module_content.append(
                    rx.cond(
                        ~DashboardState.progressBarsShow,
                        rx.hstack(
                            rx.icon(tag="chevron_right", font_size="24px"),
                            rx.text(f"Module {index + 1}: {module_name}", style=style.progress_heading),
                            rx.vstack(
                                rx.text("0%", style=style.progress_text),
                                rx.progress(value=0,
                                    color_scheme="purple",
                                    is_animated=True,
                                    style=style.progress_bar, 
                                    width="inherit"
                                ),
                                width="inherit",
                                display="flex",
                                align_items="end",
                            ),
                            width="inherit",
                            opacity="0.6",
                        ),
                    ) 
                )  

        return rx.flex(
            rx.vstack(
                rx.text("Your tasks", style=style.heading_4),
                rx.list(tasks, 
                        width="100%", 
                        padding="0em 2.5em"),
                style=style.block_wrapper,
            ),
            rx.spacer(),
            rx.vstack(
                rx.text("Your progress", style=style.heading_4),
                rx.list(*module_content, 
                        width="100%", 
                        padding="0.5em 2.5em"),
                style=style.block_wrapper,
            ),
            width="inherit"
        )
    
    def __renderConfirmationModal(self):
        """
        Private Function to render confirmation modal
        """
        tute_or_quiz = rx.cond(
                        DashboardState.current_tutorial_quiz["type"] == ModuleEnum.TUTORIAL.value,
                        "Tutorial #",
                        "Quiz #"
                        ) 

        return rx.modal(
            rx.modal_overlay(
                rx.modal_content(
                    rx.modal_header(
                        rx.text(
                            DashboardState.current_tutorial_quiz['name'],
                        ),
                        style=style.quizModal_heading,),
                    rx.modal_body(
                        rx.text(
                            "Experience Points to gain: ",
                            DashboardState.current_tutorial_quiz['experiencePoints'] ,
                            style=style.modal_text
                        ),
                        rx.text(
                            "Are you sure you want to accept this challenge?",
                            style=style.modal_text
                        ),
                        style=style.quizModal_content,
                    ),
                    rx.modal_footer(
                        rx.hstack(
                            rx.button(
                                "Cancel",
                                style=style.quizModal_button_alt,
                                on_click=DashboardState.closeConfirmModal,
                            ),
                            rx.button(
                                "Confirm",
                                style=style.quizModal_button,
                                on_click=DashboardState.proceedConfirmModal,
                            ),
                        ),
                        style=style.quizModal_content
                    ),
                    style=style.quizModal,
                ),
            ),
            is_open=DashboardState.confirmModalShow,
            is_centered=True,
            size="3xl",
        )
        
    def __renderTask(self, tutorial, *args, **kwargs):
        """
        Private Function to render tasks of the student
        """
        tutorial_name = tutorial['name']

        tutorial_item = rx.hstack(
            rx.list_item(
                rx.text(tutorial_name, style=style.details_text),
            ),
            rx.button(
                "Attempt",
                type_="submit",
                style=style.button,
                on_click=DashboardState.attemptTutorialQuiz(tutorial),
            ),
            width="inherit",
            justify_content="space-between"
        )

        return rx.vstack(
            tutorial_item,
            rx.divider(style=style.divider),
            width="inherit"
        )
        
    def __renderProgressBar(self, tutorial, *args, **kwargs):
        """
        Private Function to render progress bar of the student
        """
        tutorial_name = tutorial['name']

        tutorial_bar = rx.hstack(
            rx.text(tutorial_name, style=style.progress_text, width="200px"),
            rx.vstack(
                rx.cond(
                    tutorial['isComplete'],
                    rx.text("100%", style=style.progress_text),
                    rx.text("0%", style=style.progress_text)
                ),
                rx.cond(
                    tutorial['isComplete'],
                    rx.progress(value=100,
                        color_scheme="purple",
                        style=style.progress_bar, 
                        width="inherit"
                    ),
                    rx.progress(value=0,
                        color_scheme="purple",
                        style=style.progress_bar, 
                        width="inherit"
                    ),
                ),
                width="inherit",
                display="flex",
                align_items="end",
            ),
            width="inherit",
            align_items="end"
        )

        return tutorial_bar

    def renderPage(self):
        """
        Driver Function to render page
        """
        return pageWrapper(
            rx.vstack(
                self.__renderHeading(),
                self.__renderModule(),
                self.__renderDetails(),
                self.__renderConfirmationModal(),
                style=style.content_wrapper,
            ),
            width="100%",
        )