from typing import Optional
import reflex as rx
import requests
import json

class State(rx.State):
    """The base state for the app."""
    user: dict = {
        "bio": "",
        "email": "",
        "firstName": "",
        "lastName": "",
        "password": "",
        "role": "",
        "username": "",
        "totalExperiencePoints": 0
    }
    
    learning_module: dict = {
        "challengeId": "",
        "completed": [],
        "description": "",
        "id": "",
        "name": "",
        "tutorials_quizzes": []
    }
    
    tutorial: dict = {
        "completed": [],
        "content": [],
        "experiencePoints": 0,
        "id": "",
        "name": "",
        "prereq": "",
        "type": 0,
    }

    quiz: dict = {
        "completed": [],
        "content": [],
        "experiencePoints": 0,
        "id": "",
        "name": "",
        "prereq": "",
        "type": 0,
    }

    current_content: dict = {
        "id": "",
        "completed": [],
        "Content": "",
        "contentType": "",
        "description": "",
        "experiencePoints": 0,
        "options": [],
        "solutions": []
    }

    task_list: list[dict] = []
    full_module_list: list[dict] = []
    total_completed: int = 0
    module_exp_gained: int = 0
    challenge_unlocked: bool = False

    is_start: bool = False
    is_complete: bool = False
    not_first_attempt: bool = False

    def logout(self):
        """Log out a user."""
        self.reset()
        return rx.redirect("/")

    def check_login(self):
        """Check if a user is logged in."""
        if not self.logged_in:
            return rx.redirect("/")

    @rx.var
    def logged_in(self):
        """Check if a user is logged in."""
        return self.user is not None
    
    def retrieveTutorialQuiz(self, tute_quiz_id):
        """Retrieve tutorial quiz by id"""
        return requests.get("http://127.0.0.1:5000/getTutorialQuizById?id=" + tute_quiz_id).json()

    def retrieveTutorial(self, tute_id):
        """Retrieve tutorial by id"""
        return requests.get("http://127.0.0.1:5000/getTutorialById?id=" + tute_id).json()

    def retrieveQuiz(self, quiz_id):
        """Retrieve quiz by id"""
        return requests.get("http://127.0.0.1:5000/getQuizById?id=" + quiz_id).json()
    
    def retrieveChallenge(self, challenge_id):
        """Retrieve challenge by id"""
        return requests.get("http://127.0.0.1:5000/getChallengeById?id=" + challenge_id).json()
    
    def retrieveLearningModule(self, learning_module_id):
        """Retrieve learning module by id"""
        return requests.get("http://127.0.0.1:5000/getLearningModuleById?id=" + learning_module_id).json()
    
    def updateUser(self):
        """Update user in database"""
        user_snapshot = {
            "bio": self.user["bio"],
            "email": self.user["email"],
            "firstName": self.user["firstName"],
            "lastName": self.user["lastName"],
            "password": self.user["password"],
            "role": self.user["role"],
            "username": self.user["username"],
            "oldUsername": self.user["oldUsername"],
            "totalExperiencePoints": self.user["totalExperiencePoints"]
        }
        requests.post("http://127.0.0.1:5000/updateUser", json=user_snapshot)
    
    def updateTutorial(self):
        """Update tutorial in database"""
        tutorial_snapshot = {
            "completed": json.dumps(list(self.tutorial["completed"])),
            "content": json.dumps(list(self.tutorial["content"])),
            "experiencePoints": self.tutorial["experiencePoints"],
            "id": self.tutorial["id"],
            "name": self.tutorial["name"],
            "type": self.tutorial["type"],
        }
        requests.post("http://127.0.0.1:5000/updateTutorial", json=tutorial_snapshot)

    def updateQuiz(self):
        """Update quiz in database"""
        quiz_snapshot = {
            "completed": json.dumps(list(self.quiz["completed"])),
            "content": json.dumps(list(self.quiz["content"])),
            "experiencePoints": self.quiz["experiencePoints"],
            "id": self.quiz["id"],
            "name": self.quiz["name"],
            "type": self.quiz["type"],
        }
        requests.post("http://127.0.0.1:5000/updateQuiz", json=quiz_snapshot)

    def updateChallenge(self):
        """Update challenge in database"""
        challenge_snapshot = {
            "completed": json.dumps(list(self.quiz["completed"])),
            "content": json.dumps(list(self.quiz["content"])),
            "experiencePoints": self.quiz["experiencePoints"],
            "id": self.quiz["id"],
            "name": self.quiz["name"],
            "type": self.quiz["type"],
        }
        requests.post("http://127.0.0.1:5000/updateChallenge", json=challenge_snapshot)

    def updateContent(self):        
        """Update content in database"""
        content_snapshot = {
            "id": self.current_content["id"],
            "completed": json.dumps(list(self.current_content["completed"])),
            "Content": self.current_content["Content"],
            "contentType": self.current_content["contentType"],
            "description": self.current_content["description"],
            "experiencePoints": self.current_content["experiencePoints"],
            "options": json.dumps(list(self.current_content["options"])),
            "solutions": json.dumps(list(self.current_content["solutions"])),
        }
        requests.post("http://127.0.0.1:5000/updateContent", json=content_snapshot)
    
    def retrieveContentsById(self, module):
        """Retrieve all contents by id"""
        contents = []
        for cont_id in module['content']:
            content_json = requests.get("http://127.0.0.1:5000/getContentById?id=" + str(cont_id)).json()
            content_json["description"] = content_json["description"].replace("\\n", "\n")
            contents.append(content_json)
        return contents
    
    def update_tasks(self):
        """Update task list"""
        task_list = []
        full_module_list = []
        num_completed = 0
        exp_gained = 0
        total_exp = 0

        for tutorial_quiz_id in self.learning_module["tutorials_quizzes"]:
            tutorial_quiz = self.retrieveTutorialQuiz(tutorial_quiz_id)

            tutorial_json = self.retrieveTutorial(tutorial_quiz["tutorialId"])
            if self.user["username"] not in tutorial_json["completed"]:
                task_list.append(tutorial_json)
                full_module_list.append({"isComplete": False, **tutorial_json})
            else:
                full_module_list.append({"isComplete": True, **tutorial_json})
                num_completed += 1
                exp_gained += int(tutorial_json["experiencePoints"])
            total_exp += int(tutorial_json["experiencePoints"])

            quiz_json = self.retrieveQuiz(tutorial_quiz["quizId"])
            prereq_json = self.retrieveTutorial(quiz_json["prereq"])
            if self.user["username"] not in quiz_json["completed"]:
                if self.user["username"] in prereq_json["completed"]:
                    task_list.append(quiz_json)
                full_module_list.append({"isComplete": False, **quiz_json})
            else:
                full_module_list.append({"isComplete": True, **quiz_json})
                num_completed += 1
                exp_gained += int(quiz_json["experiencePoints"])
            total_exp += int(quiz_json["experiencePoints"])
            
        challenge_json = self.retrieveChallenge(self.learning_module["challengeId"])
        if self.user["username"] not in challenge_json["completed"]:
            if len(task_list) == 0:
                self.challenge_unlocked = True
                task_list.append(challenge_json)
            full_module_list.append({"isComplete": False, **challenge_json})
        else:
            full_module_list.append({"isComplete": True, **challenge_json})
            num_completed += 1
            exp_gained += int(challenge_json["experiencePoints"])
        total_exp += int(challenge_json["experiencePoints"])

        total_completed = int(num_completed/(len(self.learning_module["tutorials_quizzes"]) * 2 + 1) * 100)
        total_exp_gained = int(exp_gained/total_exp * 100)

        return task_list, full_module_list, total_completed, total_exp_gained
    
    def resetState(self):
        """Reset the state."""
        self.is_start = False
        self.is_complete = False
    