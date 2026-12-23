from ttkbootstrap import Frame,Button,Label
from ttkbootstrap.dialogs import Messagebox
from Presentation.Desktop.UiComponents.password import Password

from Common.CustomException.main_exception import ApplicationException


class ChangePassFrame(Frame):
    def __init__(self,parent,vm,employee_business,current_employee):
        super().__init__(parent)

        self.view_manager = vm
        self.employee_business = employee_business
        self.current_employee = current_employee

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.container = Frame(self)
        self.container.grid(row=0,column=0)

        Label(self.container,text="Change your password",font=("Segoe UI", 18, "bold")).grid(row=0,column=0,pady=20,columnspan=2,sticky="n")
        Label(self.container,text="Current password ").grid(row=1,column=0,pady=10,padx=10,sticky="w")
        self.current_password = Password(self.container)
        self.current_password.grid(row=1,column=1,pady=10,padx=10,sticky="we")

        Label(self.container,text="New password ").grid(row=2,column=0,pady=10,padx=10,sticky="w")
        self.new_password = Password(self.container)
        self.new_password.grid(row=2,column=1,pady=10,padx=10,sticky="we")

        Label(self.container,text="Confirm password ").grid(row=3,column=0,pady=10,padx=10,sticky="w")
        self.confirm_password = Password(self.container)
        self.confirm_password.grid(row=3,column=1,pady=10,padx=10,sticky="we")

        self.submit_btn = Button(self.container,text="Submit",bootstyle="success-outline",command=self.change_password_response)
        self.submit_btn.grid(row=4,column=1,pady=10,padx=10,sticky="e")

    def change_password_response(self):
        self.submit_btn.config(state="disabled")
        try:
            result = self.employee_business.change_password(
                self.current_password.get(),
                self.new_password.get(),
                self.confirm_password.get(),
                self.current_employee.username
            )
            if result.success:
                Messagebox.show_info(title="Success!",message=result.message)
                self.view_manager.parent.show_frame("HomePageFrame")
                return
            else:
                Messagebox.show_error(title="Error!",message=result.message)
                self.submit_btn.config(state="normal")

        except ApplicationException as e:
            Messagebox.show_error(title="Error!",message=str(e))
            self.submit_btn.config(state="normal")
