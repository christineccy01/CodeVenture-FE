import reflex as rx
from .base import State
from CodeVenture_FE.enum import ModuleEnum

    
class DashboardState(State):
    
    confirmModalShow: bool = False
    confirmModalProceed: bool = False  
    progressBarsShow: bool = False

    current_tutorial_quiz: dict = {
        "id": "",
        "name": "",
        "completed": [],
        "prereq": "",
        "content": "",
        "experiencePoints": 0,
        "type": 0,
    }
    tutorial_quiz_content: list = []
    
    def showConfirmModal(self, tutorial):
        self.current_tutorial_quiz = tutorial
        self.tutorial_quiz_content = self.retrieveContentsById(tutorial)   

        self.confirmModalShow = True

    def attemptTutorialQuiz(self, tutorial):
        self.showConfirmModal(tutorial)
    
    def proceedConfirmModal(self):
        self.confirmModalProceed = True
        self.closeConfirmModal()
        if self.current_tutorial_quiz["type"] == ModuleEnum.TUTORIAL.value:
            self.tutorial = self.current_tutorial_quiz
            self.resetState()
            return rx.redirect("./tutorial")

        elif self.current_tutorial_quiz["type"] == ModuleEnum.QUIZ.value:
            self.quiz = self.current_tutorial_quiz
            self.resetState()
            return rx.redirect("./quiz")
        
        elif self.current_tutorial_quiz["type"] == ModuleEnum.CHALLENGE.value:
            self.quiz = self.current_tutorial_quiz
            self.resetState()
            return rx.redirect("./challenge")
        
        return

    def closeConfirmModal(self):
        self.confirmModalShow = False

    def toggleProgressBars(self):
        self.progressBarsShow = not self.progressBarsShow
 