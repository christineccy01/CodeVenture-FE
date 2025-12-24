import reflex as rx
from .base import State
from CodeVenture_FE.enum import UserRoleEnum
import requests

class LeaderboardState(State):
    """The state for the leaderboard page to be updated."""

    students: list[dict] = requests.get("http://127.0.0.1:5000/getUsersByRole", json={"role": UserRoleEnum.STUDENT.value}).json()

    def retrieveStudents(self):
        """Retrieves all students from the database."""
        return requests.get("http://127.0.0.1:5000/getUsersByRole", json={"role": UserRoleEnum.STUDENT.value}).json()

    def goToLeaderboard(self):
        """Go to the leaderboard page."""
        self.students = self.retrieveStudents()
        self.students = sorted(self.students, key=lambda d: d['totalExperiencePoints'], reverse=True) 
        return rx.redirect("./leaderboard")

