import reflex as rx
from .base import State
from CodeVenture_FE.enum import UserRoleEnum
import requests

    
class UserProfileState(State):
    """The state for the user profile page to be updated."""

    users: list = requests.get("http://127.0.0.1:5000/getAllUsers").json()
    editModalShow: bool = False
    confirmModalShow: bool = False
    deleteModalShow: bool = False

    currentPassword: str = None
    newFirstName: str = ""
    newLastName: str = ""
    newEmail: str = ""
    newUsername: str = ""
    newPassword: str = None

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
    
    @rx.var
    def isUsernameExist(self) -> bool:
        """Check if the username already exists."""
        if self.logged_in:
            return True if self.newUsername != self.user["username"] and self.getUserByUsername(self.newUsername) else False
    
    @rx.var
    def isEmailExist(self) -> bool:
        """Check if the email already exists."""
        if self.logged_in:
            return True if self.newEmail != self.user["email"] and self.getUserByEmail(self.newEmail) else False
    
    @rx.var
    def checkOldPassword(self) -> bool:
        """Check if the old password is correct."""
        if self.logged_in:
            return self.currentPassword == self.user["password"]
    
    @rx.var
    def notOldPassword(self) -> bool:
        """Check if the old password is not correct."""
        if self.currentPassword is None:
            return False 
        return not self.checkOldPassword

    def populateEditModal(self):
        """Populate the edit modal."""
        if self.logged_in:
            self.newFirstName = self.user["firstName"]
            self.newLastName = self.user["lastName"]
            self.newUsername = self.user["username"]
            self.newEmail = self.user["email"]

    def resetState(self):
        """Reset the state."""
        self.newFirstName = ""
        self.newLastName = ""
        self.newUsername = ""
        self.newEmail = ""
        self.newPassword = None
        self.currentPassword = None

    def showEditModal(self):
        """Show the edit modal."""
        self.populateEditModal()
        self.editModalShow = True
    
    def closeEditModal(self):
        """Close the edit modal."""
        self.resetState()
        self.editModalShow = False

    def showConfirmModal(self):
        """Show the confirmation modal."""
        if not (self.newFirstName == self.user["firstName"] \
                and self.newLastName == self.user["lastName"] \
                    and self.newEmail == self.user["email"] \
                        and self.newUsername == self.user["username"] \
                            and (self.newPassword is None or self.newPassword == "")):
            self.confirmModalShow = True
        else:
            self.closeEditModal()
    
    def closeConfirmModal(self):
        """Close the confirmation modal."""
        self.confirmModalShow = False

    def showDeleteModal(self):
        """Show the delete modal."""
        self.deleteModalShow = True

    def closeDeleteModal(self):
        """Close the delete modal."""
        self.deleteModalShow = False

    def retrieveUsers(self):
        """Retrieve all users from database."""
        return requests.get("http://127.0.0.1:5000/getAllUsers").json()

    def editUser(self, userJson):
        """Edit a user in the database."""
        requests.post("http://127.0.0.1:5000/updateUser", json=userJson)

    def deleteUser(self, userJson):
        """Delete a user in the database."""
        requests.post("http://127.0.0.1:5000/deleteUser", json=userJson)

    @rx.var
    def isInputEmpty(self) -> bool:
        """Check if the input is empty."""
        return True if self.newEmail == "" or self.newFirstName == "" or \
            self.newLastName == "" or self.newUsername == ""else False
    
    def cleanFields(self):
        """Remove trailing empty spaces."""
        self.newEmail = self.newEmail.strip()
        self.newFirstName = self.newFirstName.strip()
        self.newLastName = self.newLastName.strip()
        self.newUsername = self.newUsername.strip()

    @rx.var
    def isSaveDisabled(self) -> bool:
        """Check if the save button is disabled."""
        return not (self.checkOldPassword or self.isInputEmpty)
    
    def saveChanges(self):
        """Save the changes."""
        if self.logged_in:
            self.cleanFields()

            if self.isInputEmpty:
                return rx.window_alert(
                    "Empty fields not allowed! Please try again.")
            
            if not self.isUsernameExist and not self.isEmailExist and self.checkOldPassword:
                newUser = {
                    "bio": self.user["bio"],
                    "email": self.newEmail,
                    "firstName": self.newFirstName,
                    "lastName": self.newLastName,
                    "password": self.newPassword or self.user["password"],
                    "role": self.user["role"],
                    "username": self.newUsername,
                    "oldUsername": self.user["username"],
                    "totalExperiencePoints": self.user["totalExperiencePoints"]
                }

                self.editUser(newUser)
                self.user = newUser
                self.users = self.retrieveUsers()
                self.closeEditModal()
                return rx.window_alert(
                    "Account updated successfully!")
            return rx.window_alert(
                    "Account update failed! Please try again.")
        return
    
    def discardChanges(self):
        """Discard the changes."""
        self.closeEditModal()
        self.closeConfirmModal()

    def deleteAccount(self):
        """Delete the account."""
        if self.logged_in:
            user = {
                "username": self.user["username"]
            }
            self.deleteUser(user)
            self.user.clear()
            self.closeDeleteModal()
            return rx.redirect("/")
        return