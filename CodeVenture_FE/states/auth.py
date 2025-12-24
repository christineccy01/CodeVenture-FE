import reflex as rx
from .base import State
from .studentDashboard import DashboardState
from CodeVenture_FE.enum import UserRoleEnum
import requests

    
class AuthState(State):
    """The authentication state for sign up and login page."""
    
    users: list = requests.get("http://127.0.0.1:5000/getAllUsers").json()
    modules: list = requests.get("http://127.0.0.1:5000/getAllLearningModules").json()
    email: str = ""
    firstName: str = ""
    lastName: str = ""
    password: str = ""
    role: str = ""
    username: str = ""
    emailOrUsername: str = ""
    isTeacher: bool = False
    isStudent: bool = False
    isParent: bool = False

    def retrieveUsers(self):
        """ retrieve all users from database """
        self.users = requests.get("http://127.0.0.1:5000/getAllUsers").json()

    def addUser(self, userJson):
        """ add a user to database"""
        requests.post("http://127.0.0.1:5000/addUser", json=userJson)

    def getUserByUsername(self, username):
        """Get user by username"""
        for user in self.users:
            if username == user["username"]:
                return user
        return None
        
    def getUserByEmail(self, email):
        """Get user by email"""
        for user in self.users:
            if email == user["email"]:
                return user
        return None
        
    def getUserByUsernameOrEmail(self, emailOrUsername):
        """Get user by username or email"""
        for user in self.users:
            if emailOrUsername == user["username"] or \
                emailOrUsername == user["email"]:
                return user
        return None
        
    def resetState(self):
        """Reset the state."""
        self.email = ""
        self.firstName = ""
        self.lastName = ""
        self.password = ""
        self.role = ""
        self.username = ""
        
    @rx.var
    def isUsernameExist(self) -> bool:
        """Check if username already exists."""
        return True if self.getUserByUsername(self.username) else False
    
    @rx.var
    def isEmailExist(self) -> bool:
        """Check if email already exists."""
        return True if self.getUserByEmail(self.email) else False
    
    @rx.var
    def isInputFilled(self) -> bool:
        """Check if all input fields are filled."""
        return True if self.email != "" and self.firstName != "" and \
            self.lastName != "" and self.password != "" and \
                self.role in ["STUDENT", "TEACHER", "PARENT"] and \
                    self.username != "" else False
    
    def cleanFields(self):
        """Remove trailing empty spaces."""
        self.email = self.email.strip()
        self.firstName = self.firstName.strip()
        self.lastName = self.lastName.strip()
        self.username = self.username.strip()
    
    def signup(self):
        """Sign up a user."""
        self.cleanFields()

        if not (self.isUsernameExist or self.isEmailExist or not self.isInputFilled):
            newUser = {
                "bio": "",
                "email": self.email,
                "firstName": self.firstName,
                "lastName": self.lastName,
                "password": self.password,
                "role": UserRoleEnum[self.role].value,
                "username": self.username,
                "oldUsername": self.username,
                "totalExperiencePoints": 0
            }
            self.addUser(newUser)
            self.retrieveUsers()
            self.resetState()
            return rx.window_alert(
                "Account created successfully!")

        return rx.window_alert("Account creation failed! Please try again.")

    def login(self):
        """Log in a user."""
        self.retrieveUsers()
        user = self.getUserByUsernameOrEmail(self.emailOrUsername)
        if not user:
            return rx.window_alert("Username or email does not exist! Please create an account before logging in.")
        elif user and user["password"] == self.password:
            self.user = user
            # different views for different user types
            if user['role'] == UserRoleEnum.STUDENT.value:
                self.isStudent = True
                # getting tasks
                for module in self.modules:
                    if self.user["username"] not in module["completed"]:
                        self.learning_module = module
                        break
                    
                self.task_list, self.full_module_list, self.total_completed, self.module_exp_gained = self.update_tasks()

                return rx.redirect("/student-dashboard")
            elif user['role'] == UserRoleEnum.TEACHER.value:
                self.isTeacher = True
                return rx.redirect("/teacher-dashboard")
            elif user['role'] == UserRoleEnum.PARENT.value:
                self.isParent = True
                return rx.redirect("/parent-dashboard")
        else:
            return rx.window_alert("Incorrect password! Please try again.")