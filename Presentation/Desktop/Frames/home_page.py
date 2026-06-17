from ttkbootstrap import Frame, Button, Canvas


class HomePage(Frame):
    def __init__(self,master,manager,employee):
        super().__init__(master)

        self.employee = employee
        self.manager = manager

        self.columnconfigure((0,1,2),weight=1)

        self.top_bar = Frame(self)
        self.top_bar.grid(row=0,column=0,sticky='w')

        self.canvas = Canvas(self.top_bar, width=50, height=50, highlightthickness=0)
        self.canvas.grid(row=0, column=0, sticky="w")

        self.circle = self.canvas.create_oval(2, 2, 43, 43, fill="#0d6efd", outline="")
        self.text = self.canvas.create_text(22, 22, text="Profile", fill="white")

        self.logout_btn = Button(self.top_bar,text="Logout",bootstyle="danger",command=self.logout)
        self.logout_btn.grid(row=0, column=1, sticky="e")

        self.account_management_btn= Button(self,text="Account Management",bootstyle="primary",command=self.account_management)
        self.account_management_btn.grid(row=1, column=2,pady=20,padx=15, sticky="e")

        self.employee_management_btn = Button(self,text="Employee Management",bootstyle="info",command=self.employee_management)
        self.employee_management_btn.grid(row=2, column=2,padx=15,pady=(0,20),sticky="e")

        self.canvas.tag_bind(self.circle, "<Button-1>",self.my_profile)
        self.canvas.tag_bind(self.text, "<Button-1>",self.my_profile)


        self.home_page_access()


    def home_page_access(self):

        match self.employee.role:
            case self.employee.role.Admin:
                 self.account_management_btn.grid_forget()
            case self.employee.role.Banker:
                self.employee_management_btn.grid_forget()

    def logout(self,e=None):
        self.manager.login_frame()
        self.destroy()

    def my_profile(self,e=None):
        self.manager.profile_frame()

    def account_management(self):
         self.manager.account_management_frame()

    def employee_management(self):
        self.manager.employee_management_frame()