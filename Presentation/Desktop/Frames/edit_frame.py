from ttkbootstrap import Frame,Label,Button,Entry
from Presentation.Desktop.UiComponents.back_btn import BackBtn
from ttkbootstrap.dialogs import Messagebox



class EditFrame(Frame):
    def __init__(self,parent,manager,logic,employee):
        super().__init__(parent)

        self.columnconfigure((0,3),weight=1)
        self.columnconfigure((1,2),weight=2)

        self.employee = employee
        self.manager = manager
        self.logic = logic

        self.back_btn = BackBtn(self,command=self.back_btn)
        self.back_btn.grid(row=0,column=0,padx=5,pady=5,ipadx=5,sticky="w")

        Label(self,text="FirstName",foreground="gray").grid(row=1,column=1,pady=5,padx=10,sticky="w")
        self.f_name = Entry(self,bootstyle="primary")
        self.f_name .grid(row=2,column=1,pady=(0,20),padx=10,sticky="we")

        Label(self,text="LastName",foreground="gray").grid(row=3,column=1,pady=5,padx=10,sticky="w")
        self.l_name  = Entry(self, bootstyle="primary")
        self.l_name .grid(row=4, column=1, pady=(0, 20), padx=10, sticky="we")

        Label(self, text="UserName", foreground="gray").grid(row=5, column=1, pady=5,padx=10, sticky="w")
        self.username = Entry(self,bootstyle="primary")
        self.username.grid(row=6,column=1,pady=(0,20),padx=10,sticky="we")

        Label(self, text="Email", foreground="gray").grid(row=7, column=1, pady=5,padx=10, sticky="w")
        self.email = Entry(self,bootstyle="primary")
        self.email.grid(row=8,column=1,pady=(0,20),padx=10,sticky="we")

        Label(self,text="Phone Number",foreground="gray").grid(row=1, column=2, pady=5,padx=10, sticky="w")
        self.number = Entry(self,bootstyle="primary")
        self.number.grid(row=2,column=2,pady=(0,20),padx=10,sticky="we")

        Label(self, text="Enter a new password", foreground="gray").grid(row=3, column=2, pady=5, padx=10, sticky="w")
        self.password = Entry(self, bootstyle="primary")
        self.password.grid(row=4, column=2, pady=(0, 20), padx=10, sticky="we")

        Label(self, text="Confirm your Password", foreground="gray").grid(row=5, column=2, pady=5, padx=10, sticky="w")
        self.confirm_password = Entry(self, bootstyle="primary")
        self.confirm_password.grid(row=6, column=2, pady=(0, 20), padx=10, sticky="we")

        self.submit_btn = Button(self,text="Submit",bootstyle="primary-outline",command=self.logic_response)
        self.submit_btn.grid(row=8, column=2, pady=(0, 20), padx=10, sticky="e")

        self.insert_employee_info()


    def insert_employee_info(self):

        self.f_name.insert(0,self.employee.f_name)
        self.l_name.insert(0,self.employee.l_name)
        self.username.insert(0,self.employee.username)
        self.email.insert(0,self.employee.email)
        self.number.insert(0,self.employee.number)


    def back_btn(self):
        self.destroy()
        self.manager.profile_frame()

    def logic_response(self):
        f_name, l_name = self.f_name.get(), self.l_name.get()
        user_name = self.username.get()
        email = self.email.get()
        password = self.password.get()
        confirm_password = self.confirm_password.get()
        number = self.number.get()

        result = self.logic.validate(f_name, l_name, user_name, email, password, confirm_password, number, self.employee.id)

        if result.success:
            self.manager.set_current_employee(result.data)
            Messagebox.show_info(title="Edit Successful",message=result.message)
            self.manager.profile_frame()
            self.destroy()
        else:
            Messagebox.show_error(title="Error",message=result.message)