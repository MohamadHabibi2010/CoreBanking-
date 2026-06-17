from ttkbootstrap import Entry, Button, Label, Frame
from Presentation.Desktop.UiComponents.confirm_code import ConfirmCode
from Presentation.Desktop.UiComponents.countdown_timer import Timer
from Presentation.Desktop.UiComponents.back_btn import BackBtn
from Presentation.Desktop.UiComponents.password import RegisterPassEntry
from ttkbootstrap.dialogs import Messagebox


class MyProfile(Frame):
    def __init__(self,parent,manager,employee,logic):
        super().__init__(parent)
        self.manager = parent
        self.employee = employee
        self.employee_business = logic
        self.manager = manager

        self.ai_code= ""

        self.columnconfigure((0,3),weight=1)
        self.columnconfigure((1,2),weight=2)

        # Label(self.top_bar,text="Your Profile",font=("Arial",16)).grid(row=0,columnspan=2,column=2,sticky="we")

        self.back_btn = BackBtn(self,command=self.back_btn)
        self.back_btn.grid(row=0,column=0,padx=5,pady=5,ipadx=5,sticky="w")

        Label(self,text="FullName",foreground="gray").grid(row=1,column=1,pady=5,padx=10,sticky="w")
        self.full_name = Entry(self,bootstyle="primary")
        self.full_name.grid(row=2,column=1,pady=(0,20),padx=10,sticky="we")

        Label(self, text="UserName", foreground="gray").grid(row=3, column=1, pady=5,padx=10, sticky="w")
        self.username = Entry(self,bootstyle="primary")
        self.username.grid(row=4,column=1,pady=(0,20),padx=10,sticky="we")

        Label(self, text="Email", foreground="gray").grid(row=5, column=1, pady=5,padx=10, sticky="w")
        self.email = Entry(self,bootstyle="primary")
        self.email.grid(row=6,column=1,pady=(0,20),padx=10,sticky="we")


        Label(self, text="DateJoined", foreground="gray").grid(row=1, column=2,padx=10, pady=5, sticky="w")
        self.date_joined = Entry(self,bootstyle="primary")
        self.date_joined.grid(row=2,column=2,pady=(0,20),padx=10,sticky="we")

        Label(self,text="Phone Number",foreground="gray").grid(row=7, column=1, pady=5,padx=10, sticky="w")
        self.number = Entry(self,bootstyle="primary")
        self.number.grid(row=8,column=1,pady=(0,20),padx=10,sticky="we")

        self.password = RegisterPassEntry(self)

        self.edit_btn = Button(self,text="Edit",bootstyle="warning-outline",command=self.edit_btn_clicked)
        self.edit_btn.grid(row=4,column=2,pady=(0,20),padx=(0,10),ipadx=20,sticky="e")

        self.send_code_btn = Button(self,text="Send Code",bootstyle="primary-outline",command=self.send_code)

        self.submit_btn = Button(self,text="Submit",bootstyle="success-outline",command=self.code_logic_response)

        self.timer = Timer(self,self.send_code_btn)

        self.confirm_code = ConfirmCode(self)


        self.insert_employee()

    def set_employee(self,employee):
        self.employee = employee

    def insert_employee(self):
        full_name = self.employee.full_name()
        date_joined = self.employee.date_joined.split(" ")[0]
        self.full_name.insert(0,full_name)
        self.username.insert(0,self.employee.username)
        self.email.insert(0,self.employee.email)
        self.date_joined.insert(0,date_joined)
        self.number.insert(0,self.employee.number)

        self.full_name.config(state="readonly")
        self.username.config(state="readonly")
        self.date_joined.config(state="readonly")
        self.email.config(state="readonly")
        self.number.config(state="readonly")


    def edit_btn_clicked(self):
        self.edit_btn.grid_forget()
        self.send_code_btn.grid(row=4,column=2,pady=(0,20),padx=(0,10),ipadx=1,sticky="e")
        self.send_code()

    def code_sent_to_user(self):
        self.confirm_code.grid(row=4,column=2,pady=(0,20),padx=10,sticky="w")

        self.submit_btn.grid(row=6,column=2,ipadx=15,pady=(0,0),padx=10,sticky="e")
        self.timer.grid(row=6, column=2, pady=(0,0),padx=10,sticky="w")

        self.timer.start()

    def send_code(self):
        result = self.employee_business.send_code(self.employee.email)
        if not result.success:
            Messagebox.show_error(title="Error",message=result.message)
        else:
            self.code_sent_to_user()
            Messagebox.show_info(title="Success",message=result.message)


    def code_logic_response(self):
        result = self.employee_business.code_match_check(self.confirm_code.get(),self.employee.email)
        if result.success:
            self.destroy()
            self.manager.edit_frame()
            Messagebox.show_info(title="operation successful",message=result.message)
        else:
            Messagebox.show_error(title="Error",message=result.message)

    def back_btn(self):
        self.manager.home_page_frame()
        self.destroy()


