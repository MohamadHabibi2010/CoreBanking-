from ttkbootstrap import  Frame ,Button , Checkbutton ,BooleanVar
from ttkbootstrap.dialogs import Messagebox
from Presentation.Desktop.UiComponents.password import PassEntry
from Presentation.Desktop.UiComponents.username import UserName
from Presentation.Desktop.UiComponents.captcha import Captcha
from Presentation.Desktop.UiComponents.frame_switches import LoginSwitch


class Login(Frame):
    def __init__(self, master,logic,ViewManager):
        super().__init__(master)
        self.columnconfigure((0,1,2), weight=1)
        self.remember_var = BooleanVar()
        self.logic = logic
        self.manager = ViewManager

        self.username_entry = UserName(self)
        self.username_entry.grid(row=0, column=1,sticky="we",pady=(40,20))

        self.password_entry = PassEntry(self)
        self.password_entry.grid(row=1, column=1,sticky="we",pady=(0,20))

        self.captcha_entry = Captcha(self)
        self.captcha_entry.grid(row=2, column=1,sticky="we",pady=(0,20))

        self.check_button = Checkbutton(self,text= "remember me",variable=self.remember_var,bootstyle="primary")
        self.check_button.grid(row=3,column=1,sticky="w",pady=(0,20),padx=10)

        self.login_button = Button(self,bootstyle="primary_outline",text="login",command=self.logic_response)
        self.login_button.grid(row=3, column=1,ipadx=40,sticky="e",pady=(0,20))

        self.register_button = LoginSwitch(self,command=self.manager.register_frame)
        self.register_button.grid(row=4,column=1,sticky="e")

        self.get_last_username()
        self.captcha_entry.refresh_captcha()

        self.entries= [
            self.username_entry.user_entry,
            self.password_entry.pass_entry,
            self.captcha_entry.captcha_entry
        ]

        for entry in self.entries:
            entry.bind("<Return>",lambda e: self.focus_next(e))

    def get_last_username(self):
        response = self.logic.get_last_login()
        (self.username_entry.
         add_last_username(response.data))


    def focus_next(self,event):
        current = event.widget

        if current in self.entries:
            index = self.entries.index(current)

            if index < len(self.entries)-1:
                self.entries[index+1].focus_set()
            else:
                self.login_button.invoke()

    def logic_response(self):
        user_name = self.username_entry.get()
        password = self.password_entry.get()
        captcha_value = self.captcha_entry.get_captcha()
        captcha_entry = self.captcha_entry.get()
        remember_btn = self.remember_var.get()

        result = self.logic.login_value_checker(user_name,password,captcha_entry,captcha_value,remember_btn)

        if result.success:
            self.manager.set_current_employee(result.data)
            self.manager.home_page_frame()
        else:
            Messagebox.show_error(title="Login Failed",message=result.message)
            self.captcha_entry.refresh_captcha()

