# core/app_shell.py
from PyQt5.QtWidgets import QStackedWidget
from ui.login_view import LoginView
from ui.admin_view import AdminView
from ui.student_view import StudentView
from ui.teacher_view import TeacherView
from services.auth_service import AuthService
from presenters.login_presenter import LoginPresenter

class AppShell(QStackedWidget):

    PAGE_LOGIN = 0
    PAGE_ADMIN = 1
    PAGE_STUDENT = 2
    PAGE_TEACHER = 3

    def __init__(self):
        super().__init__()

        # Crear vistas UNA sola vez
        self.login_view = LoginView()
        self.admin_view = AdminView()
        self.student_view = StudentView()
        self.teacher_view = TeacherView()

        # Servicio
        self.auth_service = AuthService()

        # Presenter
        self.login_presenter = LoginPresenter(
            view=self.login_view,
            auth=self.auth_service,
            on_success=self._go_view
        )

        # Agregar vistas al stacked
        self.addWidget(self.login_view)      # índice 0
        self.addWidget(self.admin_view)      # índice 1
        self.addWidget(self.student_view)    # índice 2
        self.addWidget(self.teacher_view)    # índice 3

        self.setCurrentIndex(self.PAGE_LOGIN)
        self.resize(640, 400)

    def _go_view(self, username: str, role: str):

     match role:
        case "admin":
            self.admin_view.set_welcome(username)
            self.setCurrentIndex(self.PAGE_ADMIN)

        case "student":
            self.student_view.set_welcome(username)
            self.setCurrentIndex(self.PAGE_STUDENT)

        case "teacher":
            self.teacher_view.set_welcome(username)
            self.setCurrentIndex(self.PAGE_TEACHER)

        case _:
            print("Rol no válido")