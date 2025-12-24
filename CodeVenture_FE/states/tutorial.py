import reflex as rx

from .base import State
    
class TutorialState(State):
    """The state for the tutorial page to be updated."""
    index: int = 0
    tutorial_length: int = 0

    tutorial_content: list = []
    current_options: list[dict] = []

    def showTutorial(self):
        """Show the tutorial."""
        self.is_start = True
        self.index = 0
        self.populateContent()

    def populateContent(self):
        """Populate the content."""
        self.tutorial_content = self.retrieveContentsById(self.tutorial)
        self.tutorial_length = len(self.tutorial_content) - 1
        self.current_content = self.tutorial_content[self.index]
        self.current_options = self.current_content["options"]

    def prevContent(self):
        """Go to the previous content."""
        if self.index > 0:
            self.index -= 1
            self.current_content = self.tutorial_content[self.index]
            self.current_options = self.current_content["options"]

    def nextContent(self):
        """Go to the next content."""
        if self.index < self.tutorial_length:
            self.index += 1
            self.current_content = self.tutorial_content[self.index]
            self.current_options = self.current_content["options"]

    def endTutorial(self):
        """End the tutorial."""
        if self.user["username"] not in self.tutorial["completed"]:
            self.tutorial["completed"].append(self.user["username"])

            for content in self.tutorial_content:
                if self.user["username"] not in content["completed"]:
                    content["completed"].append(self.user["username"])
                    self.current_content = content
                    self.current_content["description"] = self.current_content["description"].replace("\n", "\\n")
                    self.updateContent()
                    self.user["totalExperiencePoints"] += self.current_content["experiencePoints"]

            self.updateTutorial()
            self.updateUser()
            self.task_list, self.full_module_list, self.total_completed, self.module_exp_gained = self.update_tasks()
        else: 
            self.not_first_attempt = True

        self.is_complete = True

    def returnToDashboard(self):
        """Return to the dashboard."""
        self.resetState()
        return rx.redirect("/student-dashboard")
    