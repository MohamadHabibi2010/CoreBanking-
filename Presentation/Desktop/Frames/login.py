from ttkbootstrap import Frame, Button, Label
from ttkbootstrap.dialogs import Messagebox
from Presentation.Desktop.UiComponents.password import Password
from Presentation.Desktop.UiComponents.username import UserName
from Presentation.Desktop.UiComponents.captcha import Captcha
from Common.CustomException.main_exception import ApplicationException

class Login(Frame):
    def __init__(self, master,vm,login_business):
        super().__init__(master)
        self.login_business = login_business
        self.view_manager = vm

        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)

        card = Frame(self)
        card.grid(row=0, column=0)

        self.username_entry = UserName(card)
        self.username_entry.grid(row=0, column=1,sticky="we",pady=(40,20))
        self.username_entry.user_entry.insert(0,"mmdhabibi01")

        self.password_entry = Password(card)
        self.password_entry.grid(row=1, column=1,sticky="we",pady=(0,20))

        self.captcha_entry = Captcha(card)
        self.captcha_entry.grid(row=2, column=1,sticky="we",pady=(0,20))

        self.login_button = Button(card,bootstyle="primary_outline",text="login",command=self.logic_response)
        self.login_button.grid(row=3, column=1,ipadx=40,sticky="e",pady=(0,20))

        reset_password_label = Label(card,text="Forgot my password",bootstyle="secondary")
        reset_password_label.grid(row=3,column=1,sticky="w",pady=(0,20))
        reset_password_label.bind("<Button-1>",lambda e : self.view_manager.show_frame("ResetPasswordFrame"))

        self.captcha_entry.refresh_captcha()


    def logic_response(self):
        user_name = self.username_entry.get()
        password = self.password_entry.get()
        captcha_value = self.captcha_entry.get_captcha()
        captcha_entry = self.captcha_entry.get()

        try:
            result = self.login_business.validate_login(user_name,password,captcha_entry,captcha_value)

            if result.success:
                self.view_manager.set_current_user(result.data)
                if result.data.is_first_login:
                    self.view_manager.show_frame("ChangePasswordFrame")
                else:
                    self.view_manager.show_frame("HomePageFrame",result.data)
            else:
                Messagebox.show_error(title="Login Failed",message=result.message)
                self.captcha_entry.refresh_captcha()

        except ApplicationException as e:
            Messagebox.show_error(title="Login Failed",message=str(e))
