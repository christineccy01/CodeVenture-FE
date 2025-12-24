import reflex as rx

from CodeVenture_FE.states.userProfile import UserProfileState
from .base import State
from CodeVenture_FE.enum import UserRoleEnum
import requests

    
class TeacherDashboardState(State):
    """The state for the teacher dashboard page to be updated."""
    
    users: list = requests.get("http://127.0.0.1:5000/getAllUsers").json()
    modules: list = requests.get("http://127.0.0.1:5000/getAllLearningModules").json()
    tutorials: list = requests.get("http://127.0.0.1:5000/getAllTutorials").json()
    contents: list = requests.get("http://127.0.0.1:5000/getAllContent").json()
    quizzes: list = requests.get("http://127.0.0.1:5000/getAllQuizzes").json()
    tutorial_quizzes: list = requests.get("http://127.0.0.1:5000/getAllTutorialQuizzes").json()
    createModuleModalShow: bool = False
    createTutorialModalShow: bool = False
    createTutorialContentModalShow: bool = False
    createQuizModalShow: bool = False
    createQuizContentModalShow: bool = False
    isAddAnotherTuteContent: bool = True
    isAddAnotherQuizContent: bool = True
    isAddMoreOption: bool = True
    
    # editModuleModalShow: bool = False
    
    newModuleName: str = ""
    newModuleDesc: str = ""
    newModulePoints: str = ""
    
    newTutorialName: str = ""
    newTutorialPoints: str = ""
    
    newTuteContent: str = ""
    newTuteContentDesc: str = ""
    newTuteContentPoints: str = ""
    
    newQuizName: str = ""
    newQuizPoints: str = ""
    
    newQuizContent: str = ""
    newQuizContentDesc: str = ""
    newQuizContentPoints: str = ""
    newQuizContentOptions: list = []
    newQuizContentSolution: str =""
    
    pointNotDigit: bool = False
    isSave: bool = False
    notSave: bool = True
    
    temp_tuteContentList: list = []
    temp_quizContentList: list = []
    
    current_module = {
        "id": str(len(modules) + 1),
        "name": "",
        "totalExperiencePoints": 0,
        "description": "",
        "tutorial_quizzes": [],
    }
    
    current_tutorial = {
        "id": "",
        "name": "",
        "experiencePoints": 0,
        "content": [],
        "type": 1
    }
    
    current_tute_content = {
        "id": str(len(contents)),
        "Content": "",
        "description": "",
        "experiencePoints": 0,
        "contentType": 1
    }
    
    current_quiz = {
        "id": "",
        "name": "",
        "experiencePoints": 0,
        "content": [],
        "type": 2
    }
    
    current_quiz_content = {
        "id": "",
        "Content": "",
        "description": "",
        "experiencePoints": 0,
        "options": [],
        "solutions": "",
    }
        
    
    def getUserByUsername(self, username):
        """Get the user by username."""
        for user in self.users:
            if username == user["username"]:
                return user
        return None
        
    
    ############ add module ############
    
    def openCreateModuleModal(self):
        """Open the create module modal."""
        self.isSave = False
        self.notSave = True
        self.createModuleModalShow = True
        
        
    def closeCreateModuleModal(self):
        """Close the create module modal."""
        self.resetModule()
        self.isSave = False
        self.notSave = True
        self.createModuleModalShow = False
        
        
    def add_newModuleName(self, name):
        """Add the new module name."""
        self.newModuleName = name
    
    def add_newModuleDesc(self, desc):
        """Add the new module description."""
        self.newModuleDesc = desc
                
    def add_newModulePoints(self, point):
        """Add the new module points."""
        self.newModulePoints = point
        
    def saveModuleChanges(self):
        """Save the module changes."""""
        self.addModule()
        # self.closeCreateModuleModal()
        
    def addModule(self):
        """Add the module."""""
        module_id = str(len(self.modules) + 1)
        if not self.newModulePoints.isdigit():
            self.pointNotDigit = True
        else:
            self.pointNotDigit = False
                    
        if not self.pointNotDigit:
            self.current_module["id"] = module_id
            self.current_module["name"] = self.newModuleName
            self.current_module["description"] = self.newModuleDesc
            self.current_module["totalExperiencePoints"] = int(self.newModulePoints)
            self.isSave = True
            self.notSave = False
        
    def resetModule(self):
        """Reset the module."""
        self.newModuleName = ""
        self.newModuleDesc = ""
        self.newModulePoints = ""
        
        
    ############ add tutorial ############    
        
        
    def openCreateTutorialModal(self):
        """Open the create tutorial modal."""
        self.isSave = False
        self.notSave = True
        self.closeCreateModuleModal()
        self.createTutorialModalShow = True
        print(self.current_module)
        
        
    def closeCreateTutorialModal(self):
        """Close the create tutorial modal."""
        self.resetTutorial()
        self.isSave = False
        self.notSave = True
        self.createTutorialModalShow = False
    
    def add_newTutorialName(self, name):
        """Add the new tutorial name."""
        self.newTutorialName = name
        
    def add_newTutorialPoints(self, point):
        """Add the new tutorial experience points."""
        self.newTutorialPoints = point
        
    def saveTutorialChanges(self):
        """Save the tutorial changes."""
        self.addTutorial()
        # self.closeCreateTutorialModal()
        
    def addTutorial(self):
        """Add the tutorial."""
        tutorial_id = str(len(self.tutorials) + 1)
        
        self.current_tutorial["id"] = tutorial_id
        self.current_tutorial["name"] = self.newTutorialName
        self.current_tutorial["experiencePoints"] = int(self.newTutorialPoints)
        self.isSave = True
        self.notSave = False    
                
    def resetTutorial(self):
        """Reset the tutorial."""
        self.newTutorialName = ""
        self.newTutorialPoints = ""
        
    ############ add tutorial content ############
        
    def openCreateTutorialContentModal(self):
        """Open the create tutorial content modal."""
        self.isSave = False
        self.notSave = True
        self.createTutorialContentModalShow = True  
        self.closeCreateTutorialModal()      
        print(self.current_tutorial)
        self.isAddAnotherTuteContent = True
        
        
    def closeCreateTutorialContentModal(self):
        """Close the create tutorial content modal."""
        # self.resetTutorialContent()
        self.createTutorialContentModalShow = False
    
        
    def add_newTuteContentName(self, name):
        """Add the new tutorial content name."""
        self.newTuteContent = name
        
    def add_newTuteContentDesc(self, desc):
        """Add the new tutorial content description."""
        self.newTuteContentDesc = desc
        
    def add_newTuteContentPoints(self, point):
        """Add the new tutorial content experience points."""
        self.newTuteContentPoints = point
        
    def saveTutorialContentChanges(self):
        """Save the tutorial content changes."""
        self.addTutorialContent()
        
    
    def addAnotherTuteContent(self):
        """Add another tutorial content."""
        self.isAddAnotherTuteContent = True
        self.createTutorialContentModalShow = True
        self.resetTutorialContent()
        self.isSave = False
        self.notSave = True
        
    def addTutorialContent(self):
        """Add the tutorial content."""
        content_id = str(int(self.current_tute_content["id"]) + 1)
        self.current_tute_content["id"] = content_id
        self.current_tute_content["Content"] = self.newTuteContent
        self.current_tute_content["description"] = self.newTuteContentDesc
        self.current_tute_content["experiencePoints"] = int(self.newTuteContentPoints)
        self.current_tute_content["contentType"] = 1
        self.current_tutorial['content'].append(content_id)

        self.isSave = True
        self.notSave = False
        tute_content_json = {
            "id": content_id,
            "Content": self.newTuteContent,
            "description": self.newTuteContentDesc,
            "experiencePoints": int(self.newTuteContentPoints),
            "contentType": 1
        }
        
        self.temp_tuteContentList.append(tute_content_json)
        self.current_quiz_content["id"] = content_id
        print(self.current_quiz_content['id'])
                   
    def resetTutorialContent(self):
        """Reset the tutorial content."""
        self.newTuteContent = ""
        self.newTuteContentPoints = ""
        self.newTuteContentOptions = []
        self.newTuteContentSolution = []
        
    @rx.var
    def isModuleSaveDisabled(self) -> bool:
        """Check if the module save button is disabled."""
        return self.isModuleInputEmpty
    
    @rx.var
    def isModuleInputEmpty(self) -> bool:
        """Check if the module input is empty."""
        return True if self.newModuleName == "" or self.newModuleDesc == "" or self.newModulePoints == "" else False
    
    @rx.var
    def isTutorialSaveDisabled(self) -> bool:
        """Check if the tutorial save button is disabled."""
        return self.isTutorialInputEmpty
    
    @rx.var
    def isTutorialInputEmpty(self) -> bool:
        """Check if the tutorial input is empty."""
        return True if self.newTutorialName == "" or self.newTutorialPoints == "" else False
    
    @rx.var
    def isTutorialContentSaveDisabled(self) -> bool:
        """Check if the tutorial content save button is disabled."""
        return self.isTutorialContentInputEmpty
    
    @rx.var
    def isTutorialContentInputEmpty(self) -> bool:
        """Check if the tutorial content input is empty."""
        return True if self.newTuteContent == "" or self.newTuteContentPoints == "" else False
    
    @rx.var
    def isQuizSaveDisabled(self) -> bool:
        """Check if the quiz save button is disabled."""
        return self.isQuizInputEmpty
    
    @rx.var
    def isQuizInputEmpty(self) -> bool:
        """Check if the quiz input is empty."""
        return True if self.newQuizName == "" or self.newQuizPoints == "" else False
    
    @rx.var
    def isQuizContentSaveDisabled(self) -> bool:
        """Check if the quiz content save button is disabled."""
        return self.isQuizContentInputEmpty
    
    @rx.var
    def isQuizContentInputEmpty(self) -> bool:
        """Check if the quiz content input is empty."""
        return True if self.newQuizContent == "" or self.newQuizContentDesc == "" or self.newQuizContentPoints == "" or self.newQuizContentOptions == [] or self.newQuizContentSolution == "" else False
    
        
    ############ add quiz ############
    
    def openCreateQuizModal(self):
        """Open the create quiz modal."""
        self.isSave = False
        self.notSave = True
        self.closeCreateTutorialContentModal()
        self.createQuizModalShow = True
        print(self.current_tute_content)
        self.isAddAnotherTuteContent = False
        
    def closeCreateQuizModal(self):
        """Close the create quiz modal."""
        # self.resetQuiz()
        self.createQuizModalShow = False
    
    def add_newQuizName(self, name):
        """Add the new quiz name."""
        self.newQuizName = name
        
    def add_newQuizPoints(self, point):
        """Add the new quiz experience points."""
        self.newQuizPoints = point
        
    def saveQuizChanges(self):
        """Save the quiz changes."""
        self.addQuiz()
        
    def addQuiz(self):
        """Add the quiz."""
        quiz_id = str(len(self.quizzes) + 1)
        self.current_quiz["id"] = quiz_id
        self.current_quiz["name"] = self.newQuizName
        self.current_quiz["experiencePoints"] = int(self.newQuizPoints)
        self.current_quiz["type"] = 2
        self.isSave = True
        self.notSave = False
        
    
    def resetQuiz(self):
        """Reset the quiz."""
        self.newQuizName = ""
        self.newQuizPoints = ""

          
    ############ add quiz content ############
    def openCreateQuizContentModal(self):
        """Open the create quiz content modal."""
        self.isSave = False
        self.notSave = True
        self.createQuizContentModalShow = True   
        self.closeCreateQuizModal()     
        print(self.current_quiz)
        
        
    def closeCreateQuizContentModal(self):
        """Close the create quiz content modal."""
        # self.resetQuizContent()
        self.isAddAnotherQuizContent = False
        self.createQuizContentModalShow = False
        
    def resetAndClose(self):
        """Reset and close the modal."""
        self.resetModule()
        self.resetTutorial()
        self.resetTutorialContent()
        self.resetQuiz()
        self.resetQuizContent()
        self.closeCreateModuleModal()
        self.closeCreateTutorialModal()
        self.closeCreateTutorialContentModal()
        self.closeCreateQuizModal()
        self.closeCreateQuizContentModal()
        
        
    def add_newQuizContentName(self, name):
        """Add the new quiz content name."""
        self.newQuizContent = name
        
    def add_newQuizContentDesc(self, desc):
        """Add the new quiz content description."""
        self.newQuizContentDesc = desc
        
    def add_newQuizContentPoints(self, point):
        """Add the new quiz content experience points."""
        self.newQuizContentPoints = point
        
    def add_newQuizContentOptions(self, option):
        """Add the new quiz content options."""
        self.newQuizContentOptions.append(option)
        
    def add_newQuizContentSolution(self, solution):
        """Add the new quiz content solution."""
        self.newQuizContentSolution = solution
    
        
    def saveQuizContentChanges(self):
        """Save the quiz content changes."""
        self.addQuizContent()
        for qc in self.temp_quizContentList:
            print("saveQuizContentChanges", qc["options"])
        
        
    def confirmAllChanges(self):
        """Confirm all changes."""
        self.saveQuizContentChanges()
        self.saveAll()
        self.closeCreateQuizContentModal()
        
    def addAnotherQuizContent(self):
        """Add another quiz content."""
        self.isAddAnotherQuizContent = True
        self.createQuizContentModalShow = True
        self.resetQuizContent()
        self.isSave = False
        self.notSave = True
        
    def addQuizContent(self):
        """Add the quiz content."""
        option = [option for option in self.newQuizContentOptions]
        content_id = str(int(self.current_quiz_content["id"]) + 1)
        self.current_quiz_content["id"] = content_id
        quiz_content_json = {
            "id": content_id,
            "Content": self.newQuizContent,
            "description": self.newQuizContentDesc,
            "experiencePoints": int(self.newQuizContentPoints),
            "options": option,
            "solutions": self.newQuizContentSolution,
            "contentType": 2
        }
        self.temp_quizContentList.append(quiz_content_json)
        self.isSave = True
        self.notSave = False 
        
        
    def resetQuizContent(self):
        """Reset the quiz content."""
        self.newQuizContent = ""
        self.newQuizContentDesc = ""
        self.newQuizContentPoints = ""
        self.newQuizContentOptions = []
        self.newQuizContentSolution = ""
        

    def saveAll(self):
        """Save all the changes into the database."""
        
        tute_quiz_id = str(len(self.tutorial_quizzes) + 1)
        tute_quiz_json = {
            "id": tute_quiz_id,
            "tutorialId": self.current_tutorial["id"],
            "quizId": self.current_quiz["id"]
        }
        self.current_module["tutorial_quizzes"].append(tute_quiz_id)
        
        
        # add tutorial to db
        content = [content_id for content_id in self.current_tutorial["content"]]
        tute_json = {
            "id": self.current_tutorial["id"],
            "name": self.current_tutorial["name"],
            "experiencePoints": self.current_tutorial["experiencePoints"],
            "content": content,
            "type": self.current_tutorial["type"]
        }
        
        # add tutorial content to db
        # for tute_content in self.temp_tuteContentList:
        #     requests.post("http://127.0.0.1:5000/addContent", json=tute_content)
        
        
        # add quiz to db
        content = [content_id for content_id in self.current_quiz["content"]]
        quiz_json = {
            "id": self.current_quiz["id"],
            "name": self.current_quiz["name"],
            "experiencePoints": self.current_quiz["experiencePoints"],
            "content": content,
            "type": self.current_quiz["type"]
        }
        # add quiz content to db
        for quiz_content in self.temp_quizContentList:
            option = []
            print("quiz_content", quiz_content["options"])
            for o in quiz_content["options"]:
                option.append(o)
            print("option", option)
            quiz_content_json = {
                "id": quiz_content["id"],
                "Content": quiz_content["Content"],
                "description": quiz_content["description"],
                "experiencePoints": quiz_content["experiencePoints"],
                "options": option,
                "solutions": quiz_content["solutions"],
                "contentType": quiz_content["contentType"]
            }
            # requests.post("http://127.0.0.1:5000/addContent", json=quiz_content_json)
            
        
        # add module to db
        tute_quiz = [tute_quiz_id for tute_quiz_id in self.current_module["tutorial_quizzes"]]
        module_json = {
            "id": self.current_module["id"],
            "name": self.current_module["name"],
            "totalExperiencePoints": self.current_module["totalExperiencePoints"],
            "description": self.current_module["description"],
            "tutorial_quizzes": tute_quiz
        }
        
        # print(self.current_module)
        # print(self.current_tutorial)
        # print(self.current_tute_content)
        # print(self.current_quiz)
        # print(self.current_quiz_content)
        # print(tute_quiz_json)
        
        # requests.post("http://127.0.0.1:5000/addTutorialQuiz", json=tute_quiz_json)   
        # requests.post("http://127.0.0.1:5000/addTutorial", json=tute_json)
        # requests.post("http://127.0.0.1:5000/addQuiz", json=quiz_json)
        # requests.post("http://127.0.0.1:5000/addLearningModule", json=module_json)
        
        
    ############ edit module ############
    def editModule(self, module_id):
        """Edit the module."""
        self.current_module = requests.get(f"http://127.0.0.1:5000/getLearningModuleById?id={module_id}").json()
        
        
    