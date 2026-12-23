from ttkbootstrap import Frame,Label,Button
from ttkbootstrap.dialogs import Messagebox

from Common.CustomException.main_exception import ApplicationException
from Presentation.Desktop.UiComponents.captcha import Captcha
from Presentation.Desktop.UiComponents.username import UserName


class ResetPassword(Frame):
    def __init__(self,master,vm,employee_business):
        super().__init__(master)

        self.employee_business = employee_business
        self.view_manager = vm

        self.grid_columnconfigure(0,weight=1)
        self.grid_rowconfigure(0,weight=1)

        card = Frame(self)
        card.grid(column=0,row=0,sticky="nsew")
        card = Frame(self)
        card.grid(row=0,column=0)

        Label(card,text="Reset Password",font=("Segoe UI", 18, "bold")).grid(row=0,column=0,pady=20,sticky="n")

        username_entry = UserName(card)
        username_entry.grid(column=0,row=1,padx=10,pady=10,sticky="ew")

        captcha = Captcha(card)
        captcha.grid(column=0,row=2,padx=10,pady=10,sticky="we")
        captcha.refresh_captcha()

        self.submit_btn = Button(card,text="Submit",bootstyle="primary-outline",
                                 command=lambda : self.reset_password_response(username_entry.get(),
                                                                       captcha.get_captcha(),
                                                                        captcha.get()))
        self.submit_btn.grid(column=0,row=3,padx=10,pady=10,sticky="e")

    def reset_password_response(self,username,true_captcha,user_captcha):
        self.submit_btn.config(state="disabled")
        try:
            result = self.employee_business.reset_password(username,true_captcha,user_captcha)
            if result.success:
                Messagebox.show_info(title="Success!",message=result.message)
                self.view_manager.show_frame("LoginFrame")

            else:
                Messagebox.show_info(title="Error!",message=result.message)
                self.submit_btn.config(state="normal")


        except ApplicationException as e:
            Messagebox.show_error(title="Error!",message=str(e))
            self.submit_btn.config(state="normal")
