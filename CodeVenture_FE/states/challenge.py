import reflex as rx
from .quiz import QuizState
    
class ChallengeState(QuizState):
    """The state for the Challenge Page to be updated."""
    
    def showChallenge(self):
        """Show the challenge page."""
        self.is_start = True
        self.index = 0
        self.populateChallenge()

    def populateChallenge(self):
        """Populate the challenge page content."""
        self.quiz_content = self.retrieveContentsById(self.quiz)
        self.quiz_length = len(self.quiz_content) - 1
        self.user_answers = [None] * (self.quiz_length + 1)
        self.user_answers_index = [None] * (self.quiz_length + 1)
        self.correct_answers = self.quiz["feedback"]
        self.correct_answers_bool = [False] * (self.quiz_length + 1)
        self.current_content = self.quiz_content[self.index]
        self.current_options = self.current_content["options"]

    def prevContent(self):
        """Go to the previous content."""
        if self.index > 0:
            self.index -= 1
            self.current_content = self.quiz_content[self.index]
            self.current_options = self.current_content["options"]

    def nextContent(self):
        """Go to the next content."""
        if self.index < self.quiz_length:
            self.index += 1
            if not self.user_answers[self.index]:
                self.is_answered = False
            self.current_content = self.quiz_content[self.index]
            self.current_options = self.current_content["options"]

    def selectAnswer(self, index, answer):
        """Select an answer."""
        self.is_answered = True
        self.user_answers[self.index] = answer
        self.user_answers_index[self.index] = index

    def checkAnswers(self):
        """Check the answers."""""
        gained_exp_points = 0
        
        for index, user_answer in enumerate(self.user_answers):
            content = self.quiz_content[index]
            if user_answer and user_answer == content["solutions"][0]:
                self.correct_answers_bool[index] = True
                
                if self.user["username"] not in content["completed"]:
                    gained_exp_points += content["experiencePoints"]
                    content["completed"].append(self.user["username"])
                    self.current_content = content
                    self.current_content["description"] = self.current_content["description"].replace("\n", "\\n")
                    self.updateContent()
        
        self.user["totalExperiencePoints"] += gained_exp_points
        self.updateUser()

        return gained_exp_points

    def isAllCorrect(self):
        """Check if all answers are correct."""
        for answer in self.correct_answers_bool:
            if not answer:
                return False
        return True

    def endChallenge(self):
        """End the challenge."""
        if self.user["username"] not in self.quiz["completed"]:
            self.gained_exp_points = self.checkAnswers()
            if self.isAllCorrect():
                self.quiz["completed"].append(self.user["username"])
                self.updateChallenge()
                self.task_list, self.full_module_list, self.total_completed, self.module_exp_gained = self.update_tasks()
                self.is_complete = True
                self.is_all_correct = True
            else:
                self.is_complete = True
        else: 
            self.checkAnswers()
            if self.isAllCorrect():
                self.is_complete = True
                self.is_all_correct = True
                self.not_first_attempt = True
            else:
                self.is_complete = True

    def resetState(self):
        """Reset the state."""
        super().resetState()
        self.is_answered = False
        self.is_all_correct = False
        self.gained_exp_points = 0
        self.user_answers = []
        self.user_answers_index = []
        self.correct_answers_bool = []

    def retry(self):
        """Retry the challenge."""""
        self.resetState()
        return rx.redirect("/challenge")

    def returnToDashboard(self):
        """Return to the dashboard."""
        self.resetState()
        return rx.redirect("/student-dashboard")
    