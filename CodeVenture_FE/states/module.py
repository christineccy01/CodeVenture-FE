import reflex as rx
from .base import State
from CodeVenture_FE.enum import ModuleEnum
import requests

    
class ModuleState(State):
    """The state for the module page to be updated."""
    
    modules: list = requests.get("http://127.0.0.1:5000/getAllLearningModules").json()
    tutorial_quizzes: list = requests.get("http://127.0.0.1:5000/getAllTutorialQuizzes").json()
    all_tutorials_quizzes: list = []

    prereqModalShow: bool = False
    confirmModalShow: bool = False
    show_tutorial_quiz = False
    
    is_completed: bool = False
    prereq_string: str = ""
    tute_quiz_heading: str = "Template String"
    tute_quiz_status: str = "Template String"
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
        
    def goToModule(self, id):  
        """Go to the module page."""
        for module in self.modules:
            if str(module["id"]) == str(id):
                self.learning_module = module
                break

        self.all_tutorials_quizzes = self.getTutorials()
        return rx.redirect("./module")
    
    def getTutorials(self):
        """Get all tutorials and quizzes in a module."""
        index = 0
        self.all_tutorials_quizzes = []

        for tuteQuizId in self.learning_module['tutorials_quizzes']:
            for tute_quiz in self.tutorial_quizzes:
                if tute_quiz['id'] == tuteQuizId:
                    tutorial_json = self.retrieveTutorial(tute_quiz['tutorialId'])
                    self.all_tutorials_quizzes.append(tutorial_json)
                    index += 1

                    quiz_json = self.retrieveQuiz(tute_quiz['quizId'])
                    self.all_tutorials_quizzes.append(quiz_json)
                    index += 1
                    break

        return self.all_tutorials_quizzes
    
    def showTutorialQuizInfo(self, tute):
        """Show the tutorial/quiz info."""
        self.show_tutorial_quiz = True
        tute_id = tute["id"]
        tute_name = tute["name"]
        tute_or_quiz = ""
        status = ""

        if tute["type"] == ModuleEnum.TUTORIAL.value:
            tute_or_quiz = "Tutorial #"

        elif tute["type"] == ModuleEnum.QUIZ.value:
            tute_or_quiz = "Quiz #"

        if tute["prereq"]:
            prereqJson = self.retrieveTutorial(tute["prereq"])
            if self.user["username"] not in prereqJson["completed"]:
                status = "LOCKED"
            else:
                if self.user["username"] not in tute["completed"]:
                    status = "INCOMPLETE"
                else:
                    status = "COMPLETED"
        else:
            if self.user["username"] not in tute["completed"]:
                status = "INCOMPLETE"
            else:
                status = "COMPLETED"

        self.tute_quiz_heading = f"{tute_or_quiz + tute_id}: {tute_name}"
        self.tute_quiz_status = f"Status: {status}"

    def closeTutorialQuizInfo(self):
        """Close the tutorial/quiz info."""
        self.show_tutorial_quiz = False

    def showConfirmModal(self, tute):
        """Show the confirmation pop-up modal."""
        self.current_tutorial_quiz = tute
        self.tutorial_quiz_content = self.retrieveContentsById(tute)      

        if tute["prereq"]:
            prereqJson = self.retrieveTutorial(tute["prereq"])
            if self.user["username"] not in prereqJson["completed"]:
                self.prereq_string = f"{prereqJson['name']}"
                self.prereqModalShow = True
            else:
                if self.user["username"] not in tute["completed"]:
                    self.is_completed = False
                else:
                    self.is_completed = True
                self.confirmModalShow = True
        else:
            if self.user["username"] not in tute["completed"]:
                    self.is_completed = False
            else:
                self.is_completed = True
            self.confirmModalShow = True
    
    def proceedConfirmModal(self):
        """Proceed to the tutorial/quiz/challenge page."""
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
        """Close the confirmation pop-up modal."""
        self.confirmModalShow = False

    def closePrereqModal(self):
        """Close the prerequisite pop-up modal."""""
        self.prereqModalShow = False

    def showChallengeModal(self):
        """Show the challenge pop-up modal."""
        challenge_json = self.retrieveChallenge(self.learning_module["challengeId"])
        self.showConfirmModal(challenge_json)
   