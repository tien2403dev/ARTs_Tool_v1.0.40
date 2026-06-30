from PyQt5.QtCore import QTime
from PyQt5.QtWidgets import *
from services.mail_database import MailDatabase
from PyQt5.QtWidgets import QCheckBox, QWidget, QHBoxLayout

from ui.mail.receiver_manager import ReceiverManager
from ui.mail.sender_manager import SenderManager
from services.mail_service import MailService
class MailConfiguration(QWidget):

    def __init__(self):
        super().__init__()

        self.db = MailDatabase()
        self.mail_service = MailService()
        self.init_ui()

        self.init_manager()

        self.init_signal()

        self.load_data()

    def init_manager(self):
        self.sender_manager = SenderManager(self)

        self.receiver_manager = ReceiverManager(self)

    def init_signal(self):
        # ===== Sender =====

        self.btn_add_sender.clicked.connect(
            self.sender_manager.add
        )

        self.btn_edit_sender.clicked.connect(
            self.sender_manager.edit
        )

        self.btn_delete_sender.clicked.connect(
            self.sender_manager.delete
        )

        # ===== Receiver =====

        self.btn_add_receiver.clicked.connect(
            self.receiver_manager.add
        )

        self.btn_edit_receiver.clicked.connect(
            self.receiver_manager.edit
        )

        self.btn_delete_receiver.clicked.connect(
            self.receiver_manager.delete
        )

        #=====CONFIGURATION\
        self.btn_save_configuration.clicked.connect(
            self.save_configuration
        )
        #===== TEST LOGIN
        self.btn_test_login.clicked.connect(
            self.test_login
        )
        #=====TEST SEND MAIL
        self.btn_test_send.clicked.connect(
            self.test_send_mail
        )


    def save_configuration(self):
        self.sender_manager.save_config()

        self.receiver_manager.save_config()

        self.save_scheduler()
        self.mail_service.clear_session()

        QMessageBox.information(
            self,
            "Success",
            "Configuration saved."
        )

    def set_button_style(self, button, color):
        button.setFixedSize(120, 32)

        button.setStyleSheet(f"""
            QPushButton {{
                background-color: {color};
                color: white;
                border: none;
                border-radius: 4px;
                font-weight: bold;
            }}

            QPushButton:hover {{
                background-color: {self.lighten_color(color)};
            }}

            QPushButton:pressed {{
                background-color: {self.darken_color(color)};
            }}
        """)

    def lighten_color(self, color):
        mapping = {
            "#28a745": "#34c759",
            "#ffc107": "#ffcd39",
            "#dc3545": "#e55361",
            "#007bff": "#3395ff",
            "#6c757d": "#868e96",
            "#17a2b8": "#3fc3d9"
        }

        return mapping.get(color, color)

    def darken_color(self, color):
        mapping = {
            "#28a745": "#218838",
            "#ffc107": "#d39e00",
            "#dc3545": "#bd2130",
            "#007bff": "#0069d9",
            "#6c757d": "#5a6268",
            "#17a2b8": "#138496"
        }

        return mapping.get(color, color)

    def init_ui(self):

        self.sender_enable_cache = {}
        main_layout = QVBoxLayout()

        title = QLabel("MAIL CONFIGURATION")
        title.setStyleSheet("font-size: 16px; font-weight: bold;")
        main_layout.addWidget(title)

        # ================= SENDER =================
        self.sender_table = QTableWidget()
        self.sender_table.setColumnCount(4)
        self.sender_table.setHorizontalHeaderLabels(["ID", "User ID", "Name", "Enable"])

        self.btn_add_sender = QPushButton("Add")
        self.btn_edit_sender = QPushButton("Edit")
        self.btn_delete_sender = QPushButton("Delete")

        sender_box = QVBoxLayout()
        sender_label = QLabel("SENDER")
        sender_label.setStyleSheet("font-weight: bold;")

        sender_box.addWidget(sender_label)
        sender_box.addWidget(self.sender_table)

        sender_btn = QHBoxLayout()
        sender_btn.addWidget(self.btn_add_sender)
        sender_btn.addWidget(self.btn_edit_sender)
        sender_btn.addWidget(self.btn_delete_sender)

        sender_box.addLayout(sender_btn)

        sender_widget = QWidget()
        sender_widget.setFixedWidth(435)
        sender_widget.setLayout(sender_box)

        # ================= RECEIVER =================
        self.receiver_table = QTableWidget()
        self.receiver_table.setColumnCount(5)
        self.receiver_table.setHorizontalHeaderLabels([
            "ID",
            "User ID",
            "Name",
            "Department",
            "Enable"
        ])

        self.btn_add_receiver = QPushButton("Add")
        self.btn_edit_receiver = QPushButton("Edit")
        self.btn_delete_receiver = QPushButton("Delete")

        receiver_box = QVBoxLayout()
        receiver_label = QLabel("RECEIVER")
        receiver_label.setStyleSheet("font-weight: bold;")
        receiver_box.addWidget(receiver_label)
        receiver_box.addWidget(self.receiver_table)

        receiver_btn = QHBoxLayout()
        receiver_btn.addWidget(self.btn_add_receiver)
        receiver_btn.addWidget(self.btn_edit_receiver)
        receiver_btn.addWidget(self.btn_delete_receiver)

        receiver_box.addLayout(receiver_btn)

        receiver_widget = QWidget()
        receiver_widget.setFixedWidth(535)
        receiver_widget.setLayout(receiver_box)

        # ================= SCHEDULER =================
        self.chk_auto = QCheckBox("Enable Auto Mail")

        self.time_edit = QTimeEdit()
        self.time_edit.setDisplayFormat("HH:mm")
        self.time_edit.setFixedWidth(120)

        self.btn_save_configuration = QPushButton("Save Configuration")

        scheduler_box = QVBoxLayout()

        title = QLabel("SCHEDULER")
        title.setStyleSheet("font-weight: bold;")

        scheduler_box.addWidget(title)

        scheduler_box.addSpacing(20)

        scheduler_box.addWidget(self.chk_auto)

        scheduler_box.addSpacing(15)

        scheduler_box.addWidget(QLabel("Send Time"))

        scheduler_box.addWidget(self.time_edit)

        # Đẩy nút Save xuống đáy
        scheduler_box.addStretch()

        scheduler_box.addWidget(self.btn_save_configuration)

        scheduler_widget = QWidget()
        scheduler_widget.setFixedWidth(300)
        scheduler_widget.setLayout(scheduler_box)

        # ================= TOP ROW (3 CỘT) =================
        top_layout = QHBoxLayout()
        top_layout.addWidget(sender_widget)
        top_layout.addWidget(receiver_widget)
        top_layout.addWidget(scheduler_widget)
        top_layout.addStretch()

        # ================= HISTORY TABLE =================
        self.history_table = QTableWidget()
        self.history_table.setColumnCount(6)
        self.history_table.setHorizontalHeaderLabels([
            "ID", "Time", "Sender", "Receiver", "Result", "Detail"
        ])

        history_label = QLabel("MAIL HISTORY")
        history_label.setStyleSheet("font-size: 14px; font-weight: bold;")

        # ================= FINAL =================
        main_layout.addLayout(top_layout)


        # ================= ACTION BUTTON =================
        action_layout = QHBoxLayout()

        self.btn_test_login = QPushButton("Test Login")
        self.btn_test_send = QPushButton("Test Send Mail")
        self.btn_preview = QPushButton("Preview")
        self.btn_send_mail = QPushButton("Send Mail")

        action_layout.addWidget(self.btn_test_login)
        action_layout.addWidget(self.btn_test_send)
        action_layout.addWidget(self.btn_preview)
        action_layout.addWidget(self.btn_send_mail)

        # Đẩy phần trống sang bên phải
        action_layout.addStretch()

        main_layout.addLayout(action_layout)

        main_layout.addSpacing(10)
        # Test Login
        self.set_button_style(
            self.btn_test_login,
            "#17a2b8"  # Cyan
        )

        # Test Send Mail
        self.set_button_style(
            self.btn_test_send,
            "#ffc107"  # Orange
        )

        # Preview
        self.set_button_style(
            self.btn_preview,
            "#6c757d"  # Gray
        )

        # Send Mail
        self.set_button_style(
            self.btn_send_mail,
            "#28a745"  # Green
        )


        main_layout.addWidget(history_label)
        main_layout.addWidget(self.history_table)
        # ===== Button Style =====

        # Sender
        self.set_button_style(self.btn_add_sender, "#28a745")  # Green
        self.set_button_style(self.btn_edit_sender, "#ffc107")  # Orange
        self.set_button_style(self.btn_delete_sender, "#dc3545")  # Red

        # Receiver
        self.set_button_style(self.btn_add_receiver, "#28a745")
        self.set_button_style(self.btn_edit_receiver, "#ffc107")
        self.set_button_style(self.btn_delete_receiver, "#dc3545")



        # Save Configuration
        self.set_button_style(self.btn_save_configuration, "#007bff")
        self.setLayout(main_layout)



    def load_data(self):

        self.sender_manager.load()
        self.receiver_manager.load()

        self.load_scheduler()
    def load_scheduler(self):
        config = self.db.get_scheduler()

        if not config:
            return

        enable, send_time = config

        self.chk_auto.setChecked(bool(enable))

        h, m = map(int, send_time.split(":"))

        self.time_edit.setTime(
            QTime(h, m)
        )

    def save_scheduler(self):
        enable = 1 if self.chk_auto.isChecked() else 0

        send_time = self.time_edit.time().toString("HH:mm")

        self.db.update_scheduler(
            enable,
            send_time
        )

    #====TEST LOGIN
    def test_login(self):

        sender = self.db.get_enable_sender()

        if not sender:
            QMessageBox.warning(
                self,
                "Warning",
                "Please enable one sender."
            )
            return

        user_id, name, password = sender

        success, result = self.mail_service.login(
            user_id,
            password
        )

        if success:

            QMessageBox.information(
                self,
                "Success",
                f"Login successful.\n\n"
                f"User : {result['name_vn']}"
            )

        else:

            QMessageBox.critical(
                self,
                "Failed",
                result
            )

    def test_send_mail(self):

        sender = self.db.get_enable_sender()

        if not sender:
            QMessageBox.warning(

                self,

                "Warning",

                "Please enable one sender."

            )

            return

        receivers = self.db.get_enable_receivers()

        if not receivers:
            QMessageBox.warning(

                self,

                "Warning",

                "Please enable receiver."

            )

            return

        user_id, name, password = sender

        success, msg = self.mail_service.ensure_login(

            user_id,

            password

        )

        if not success:
            QMessageBox.critical(

                self,

                "Login",

                str(msg)

            )

            return

        success, msg = self.mail_service.send_mail(

            receivers,

            subject="Python Test",

            html="<p>Hello test Python</p>",

            text="Hello test Python"

        )

        if success:

            QMessageBox.information(

                self,

                "Success",

                "Mail sent successfully."

            )

        else:

            QMessageBox.critical(

                self,

                "Error",

                str(msg)

            )