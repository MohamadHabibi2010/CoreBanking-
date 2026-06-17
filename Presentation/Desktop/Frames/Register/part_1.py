from ttkbootstrap import Frame,Button,Label

from Presentation.Desktop.UiComponents.email import Email
from Presentation.Desktop.UiComponents.frame_switches import RegisterSwitch
from Presentation.Desktop.UiComponents.password import RegisterPassEntry
from Presentation.Desktop.UiComponents.captcha import Captcha
from Presentation.Desktop.UiComponents.username import UserName
from Presentation.Desktop.UiComponents.full_name import FullName
from Presentation.Desktop.UiComponents.phone_number import Number
from ttkbootstrap.dialogs import Messagebox
from Common.DTO.employee_dto import EmployeeDTO

class Part1(Frame):

    size = (600,700)

    def __init__(self,parent,manager,logic):
        super().__init__(parent)
        self.parent = parent
        self.manager = manager
        self.register = parent
        self.logic = logic

        self.columnconfigure((0, 1, 2), weight=1)

        Label(self, text="Create Account",bootstyle="success").grid(row=0, column=1,pady=(30,0))

        self.full_name = FullName(self)
        self.full_name.grid(row=1,column=1,pady=(40,20),sticky='we')

        self.username_entry = UserName(self)
        self.username_entry.grid(row=2, column=1,sticky="we",pady=(0,20))

        self.password_entry = RegisterPassEntry(self)
        self.password_entry.grid(row=4, column=1,sticky="we",pady=(0,20))

        self.email_entry = Email(self)
        self.email_entry.grid(row=5, column=1,sticky="we",pady=(0,20))

        self.phone_number = Number(self)
        self.phone_number.grid(row=6, column=1,pady=(0,20),sticky="we")

        self.captcha_entry = Captcha(self)
        self.captcha_entry.grid(row=7, column=1,sticky="we",pady=(0,20))

        self.register_button = Button(self, bootstyle="primary-outline", text="register",command = self.logic_response)
        self.register_button.grid(row=8, column=1, ipadx=30,sticky="e", pady=(0, 20))

        self.login = RegisterSwitch(self, command=self.manager.login_frame)
        self.login.grid(row=9, column=1, pady=(20, 0), sticky='w')

        self.username_entry.entry_focusout(None)
        self.entries = [
            self.full_name.f_name,
            self.full_name.l_name,
            self.username_entry.user_entry,
            self.password_entry.pass_entry,
            self.password_entry.confirm_entry,
            self.email_entry.email_entry,
            self.phone_number.number_entry,
            self.captcha_entry.captcha_entry
        ]
        self.captcha_entry.refresh_captcha()


        for entry in self.entries:
            entry.bind("<Return>", lambda e: self.focus_next(e))

    def focus_next(self, event):
        current = event.widget

        if current in self.entries:
            index = self.entries.index(current)

            if index < len(self.entries) - 1:
                self.entries[index + 1].focus_set()
            else:
                self.register_button.invoke()

    def entry_sender(self):
        f_name = self.full_name.get_f_name()
        l_name = self.full_name.get_l_name()
        username = self.username_entry.get()
        password = self.password_entry.pass_entry.get()
        confirm_pass = self.password_entry.confirm_entry.get()
        captcha_value = self.captcha_entry.get_captcha()
        number = self.phone_number.get()
        captcha = self.captcha_entry.get()
        email = self.email_entry.get()
        employee = EmployeeDTO(f_name,l_name,email,username,password,confirm_pass,number)
        return self.logic.validate_register_values(employee,captcha,captcha_value)

    def  logic_response(self):
        result = self.entry_sender()
        if result.success:
            self.register.show("p2")
            self.register.pages["p2"].set_employee_values(result.data)
            self.register.pages["p2"].send_code_to_email()

        else:
            self.captcha_entry.refresh_captcha()
            Messagebox.show_error(title="Error",message=result.message)