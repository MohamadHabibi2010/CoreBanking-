from ttkbootstrap import Frame , Label, Button


class LoginSwitch(Frame):
    def __init__(self,master,command):
        super().__init__(master)

        self.columnconfigure(0,weight=1)

        Label(self,text="Don't have Account?",bootstyle="secondary").pack(side="left")
        Button(self,text="Sign Up",bootstyle="secondary-outline",command=command).pack(side="left",padx=(5,0))


class RegisterSwitch(Frame):
    def __init__(self,master,command):
        super().__init__(master)

        self.columnconfigure(0,weight=1)

        Label(self,text="Already have an Account?",bootstyle="secondary").pack(side="left")
        Button(self,text="Login",bootstyle="secondary-outline",command=command).pack(side="left",padx=(5,0))
