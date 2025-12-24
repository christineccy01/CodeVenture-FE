"""Welcome to Reflex! This file outlines the steps to create a basic app."""
import reflex as rx

from .pages import LoginPage, RegisterPage, ForgotPasswordPage, StudentDashboardPage, UserProfilePage, ModulePage, \
    TutorialPage, QuizPage, ChallengePage, TeacherDashboardPage, LeaderboardPage
from .styles.colors import ColorEnum
from .styles.typography import TypographyEnum
from .states.base import State

APP_STYLE = {
    "font_family": "Futura",
    "color": ColorEnum.PURPLE_100.value,
    **TypographyEnum.HEADING_6_MEDIUM.value
}

# Page Renderings
def loginPage():
    """Renders the login page."""
    return LoginPage().renderPage()

def registerPage():
    """Renders the register page."""
    return RegisterPage().renderPage()

def forgotPasswordPage():
    """Renders the forgot password page."""
    return ForgotPasswordPage().renderPage()

def studentDashboardPage():
    """Renders the student dashboard page."""
    return StudentDashboardPage().renderPage()

def modulePage():
    """Renders the module page."""
    return ModulePage().renderPage()

def userProfilePage():
    """Renders the user profile page."""
    return UserProfilePage().renderPage()

def tutorialPage():
    return TutorialPage().renderPage()

def quizPage():
    """Renders the quiz page."""
    return QuizPage().renderPage()

def challengePage():
    """Renders the challenge page."""
    return ChallengePage().renderPage()

def leaderboardPage():
    """Renders the leaderboard page."""
    return LeaderboardPage().renderPage()

def teacherDashboardPage():
    """Renders the teacher dashboard page."""
    return TeacherDashboardPage().renderPage()

app = rx.App(state=State, 
             stylesheets=[
                "fonts/futura.css",
                "animations/animations.css"
            ],
            style=APP_STYLE, 
            )

# add pages
app.add_page(loginPage, route="/")
app.add_page(registerPage, route="/register")
app.add_page(forgotPasswordPage, route="/forgot-password")
app.add_page(studentDashboardPage, route="/student-dashboard")
app.add_page(modulePage, route="/module")
app.add_page(userProfilePage, route="/user-profile")
app.add_page(tutorialPage, route="/tutorial")
app.add_page(quizPage, route="/quiz")
app.add_page(challengePage, route="/challenge")
app.add_page(leaderboardPage, route="/leaderboard")
app.add_page(teacherDashboardPage, route="/teacher-dashboard")
app.compile()
