import reflex as rx
from .page import Page
from ..components import pageWrapper, formWrapper
from .styles import userProfile as style
from CodeVenture_FE.styles.colors import ColorEnum
from CodeVenture_FE.states import UserProfileState, State

class UserProfilePage(Page):
    """ A class for the User Profile Page"""

    def __init__(self):
        super().__init__()

    def __renderUserProfile(self):
        """
        Private Function to render respective user profile
        """
        return formWrapper(
            rx.vstack(
                rx.image(
                    src="/temp_dp.jpg",
                    border=f"8px solid {ColorEnum.PURPLE_300.value}",
                    border_radius="50%",
                    height="180px",
                ),
                rx.vstack(
                    rx.vstack(
                        rx.hstack(
                            rx.text(
                                UserProfileState.user["firstName"], 
                                style=style.main), 
                            rx.text(
                                UserProfileState.user["lastName"],
                                style=style.main),
                        ),
                        rx.text(
                            UserProfileState.user["username"],
                            style=style.username),
                        rx.text(
                            UserProfileState.user["email"],
                            style=style.email),
                    ),
                    rx.button(
                        "Edit Profile",
                        style=style.button,
                        on_click=UserProfileState.showEditModal,
                    ),
                    style=style.column_wrapper
                ),
                rx.span(
                    style=style.line
                ),
                rx.vstack(
                    rx.text("Class",
                            style=style.main),
                    rx.hstack(
                        rx.image(
                            src="/temp_dp.jpg",
                            style=style.class_img
                        ),
                    ),
                ),
                rx.span(
                    style=style.line
                ),
                rx.button(
                    "Log Out",
                    style=style.button_alt,
                    on_click=State.logout,
                ),
                rx.button(
                    "Delete Account",
                    style=style.button_del,
                    on_click=UserProfileState.showDeleteModal,
                ),
                style=style.column_wrapper
            ),
            style=style.form
        )

    def __renderModal(self):
        """
        Private Function to render Modal
        """
        return rx.modal(
            rx.modal_overlay(
                rx.modal_content(
                    rx.modal_header(
                        "Edit User Profile",
                        style=style.modal_heading,
                    ),
                    rx.modal_body(
                        rx.vstack(
                            rx.hstack(
                                rx.box(
                                    rx.form_label(
                                        "First Name", 
                                        style=style.label,
                                    ),
                                    rx.input(
                                        default_value=UserProfileState.newFirstName,
                                        id="fname_input",
                                        type_="text",
                                        style=style.input_field,
                                        on_change=UserProfileState.set_newFirstName,
                                    ),
                                    width="inherit",
                                ),
                                rx.box(
                                    rx.form_label(
                                        "Last Name", 
                                        style=style.label,
                                    ),
                                    rx.input(
                                        default_value=UserProfileState.newLastName,
                                        id="lname_input",
                                        type_="text",
                                        style=style.input_field,
                                        on_change=UserProfileState.set_newLastName,
                                    ),
                                    width="inherit",
                                ),
                                width="inherit",
                                gap="12px",
                            ),
                            rx.form_control(
                                rx.form_label(
                                    "Username", 
                                    style=style.label,
                                ),
                                rx.input(
                                    default_value=UserProfileState.newUsername,
                                    id="username_input",
                                    type_="text",
                                    style=style.input_field,
                                    on_change=UserProfileState.set_newUsername,
                                ),
                                rx.cond(
                                    True,
                                    rx.form_error_message(
                                        "Username is already taken! Please enter another username.",
                                        style=style.error_input_field,
                                    ),
                                ),
                                is_invalid=UserProfileState.isUsernameExist,
                                width="inherit",
                            ),
                            rx.form_control(
                                rx.form_label(
                                    "Email", 
                                    style=style.label,
                                ),
                                rx.input(
                                    default_value=UserProfileState.newEmail,
                                    id="email_input",
                                    type_="text",
                                    style=style.input_field,
                                    on_change=UserProfileState.set_newEmail,
                                ),
                                rx.cond(
                                    True,
                                    rx.form_error_message(
                                        "Email is already taken! Please enter another email.",
                                        style=style.error_input_field,
                                    ),
                                ),
                                is_invalid=UserProfileState.isEmailExist,
                                width="inherit",
                            ),
                            rx.form_control(
                                rx.form_label(
                                    "Enter your old password to confirm changes", 
                                    style=style.label,
                                ),
                                rx.input(
                                    id="old_password_input",
                                    type_="password",
                                    style=style.input_field,
                                    on_change=UserProfileState.set_currentPassword,
                                ),
                                rx.cond(
                                    True,
                                    rx.form_error_message(
                                        "Incorrect password! Please try again.",
                                        style=style.error_input_field,
                                    ),
                                ),
                                is_invalid=UserProfileState.notOldPassword,
                                width="inherit",
                            ),
                            rx.box(
                                rx.form_label(
                                    "New Password (Optional)", 
                                    style=style.label,
                                ),
                                rx.input(
                                    id="new_password_input",
                                    type_="password",
                                    style=style.input_field,
                                    on_change=UserProfileState.set_newPassword,
                                ),
                                width="inherit",
                            ),
                            width="inherit",
                            gap="1em",
                        ),
                        style=style.modal_content
                    ),
                    rx.modal_footer(
                        rx.hstack(
                            rx.button(
                                "Cancel",
                                style=style.modal_button_alt,
                                on_click=UserProfileState.showConfirmModal,
                            ),
                            rx.button(
                                "Save Changes",
                                style=style.modal_button,
                                on_click=UserProfileState.saveChanges,
                                is_disabled=UserProfileState.isSaveDisabled,
                            ),
                        ),
                        style=style.modal_content
                    ),
                    style=style.modal
                ),
            ),
            is_open=UserProfileState.editModalShow,
            is_centered=True,
            size="2xl",
        )
    
    def __renderConfirmationModal(self):
        """
        Private Function to render confirmation modal
        """
        return rx.modal(
            rx.modal_overlay(
                rx.modal_content(
                    rx.modal_header(
                        "Discard Changes",
                        style=style.modal_heading,),
                    rx.modal_body(
                        rx.text(
                            "Are you sure you want to discard all of your changes? All unsaved changes will be lost.",
                        ),
                        style=style.modal_content,
                    ),
                    rx.modal_footer(
                        rx.hstack(
                            rx.button(
                                "Cancel",
                                style=style.modal_button_alt,
                                on_click=UserProfileState.closeConfirmModal,
                            ),
                            rx.button(
                                "Confirm",
                                style=style.modal_button,
                                on_click=UserProfileState.discardChanges,
                            ),
                        ),
                        style=style.modal_content
                    ),
                    style=style.modal,
                ),
            ),
            is_open=UserProfileState.confirmModalShow,
            is_centered=True,
            size="xl",
        )
    
    def __renderDeleteModal(self):
        """
        Private Function to delete modal
        """
        return rx.modal(
            rx.modal_overlay(
                rx.modal_content(
                    rx.modal_header(
                        "Delete Account",
                        style=style.modal_heading,),
                    rx.modal_body(
                        rx.text(
                            "Are you sure you want to delete your account? This action is irreversible.",
                        ),
                        style=style.modal_content,
                    ),
                    rx.modal_footer(
                        rx.hstack(
                            rx.button(
                                "Cancel",
                                style=style.modal_button_alt,
                                on_click=UserProfileState.closeDeleteModal,
                            ),
                            rx.button(
                                "Confirm",
                                style=style.modal_button,
                                on_click=UserProfileState.deleteAccount,
                            ),
                        ),
                        style=style.modal_content
                    ),
                    style=style.modal,
                ),
            ),
            is_open=UserProfileState.deleteModalShow,
            is_centered=True,
            size="xl",
        )
    
    def renderPage(self):
        """
        Driver Function to render page
        """
        return pageWrapper(
            self.__renderUserProfile(),
            self.__renderModal(),
            self.__renderConfirmationModal(),
            self.__renderDeleteModal(),
        )