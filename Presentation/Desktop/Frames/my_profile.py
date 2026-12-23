from ttkbootstrap import Entry, Button, Label, Frame
from Presentation.Desktop.UiComponents.confirm_code import ConfirmCode
from Presentation.Desktop.UiComponents.countdown_timer import Timer
from ttkbootstrap.dialogs import Messagebox
from Common.CustomException.main_exception import ApplicationException


class MyProfile(Frame):
    def __init__(self,parent,vm,employee_business,current_employee):
        super().__init__(parent)
        self.current_employee = current_employee
        self.employee_business = employee_business
        self.view_manager = vm

        self.grid_rowconfigure(0,weight=0)
        self.grid_rowconfigure(1,weight=1)
        self.grid_columnconfigure(0,weight=1)


        card =Frame(self)
        card.grid(row=1,column=0)

        Label(card,text="My Profile",font=("Segoe UI", 18, "bold")).grid(row=0,column=1,pady=20,sticky="n")

        Label(card,text="FullName",foreground="gray").grid(row=1,column=0,pady=5,padx=10,sticky="e")
        self.full_name = Entry(card,bootstyle="primary")
        self.full_name.grid(row=1,column=1,pady=(0,20),padx=10)

        Label(card, text="UserName", foreground="gray").grid(row=2, column=0, pady=5,padx=10,sticky="e")
        self.username = Entry(card,bootstyle="primary")
        self.username.grid(row=2,column=1,pady=(0,20),padx=10)

        Label(card, text="Email", foreground="gray").grid(row=3, column=0, pady=5,padx=10,sticky="e")
        self.email = Entry(card,bootstyle="primary")
        self.email.grid(row=3,column=1,pady=(0,20),padx=10)

        Label(card, text="DateJoined", foreground="gray").grid(row=4, column=0,padx=10, pady=5,sticky="e")
        self.date_joined = Entry(card,bootstyle="primary")
        self.date_joined.grid(row=4,column=1,pady=(0,20),padx=10)

        Label(card, text="Role", foreground="gray").grid(row=5, column=0,padx=10, pady=5,sticky="e")
        self.role = Entry(card,bootstyle="primary")
        self.role.grid(row=5,column=1,pady=(0,20),padx=10)


        self.edit_btn = Button(card,width=9,text="Edit",bootstyle="warning-outline",command=self.edit_btn_clicked)
        self.edit_btn.grid(row=6,column=1,pady=(0,20),padx=(0,10),ipadx=20,sticky="e")

        self.change_password_btn = Button(card,width=9,text="Change Password",bootstyle="Warning-outline",
                                          command=lambda: self.view_manager.show_frame("ChangePasswordFrame"))
        self.change_password_btn.grid(row=7,column=1,pady=(0,20),padx=(0,10),ipadx=20,sticky="e")

        self.send_code_btn = Button(card,text="Send Code", bootstyle="primary-outline", command=self.send_code_btn_clicked)
        self.submit_btn = Button(card, text="Submit", bootstyle="success-outline", command=self.submit_btn_clicked)
        self.timer = Timer(card, self.send_code_btn)
        self.confirm_code = ConfirmCode(card)


        self.insert_employee()
        self.change_entries_status("readonly")

    def insert_employee(self):
        full_name = self.current_employee.full_name
        date_joined = self.current_employee.date_joined.split(" ")[0]
        self.full_name.insert(0,full_name)
        self.username.insert(0,self.current_employee.username)
        self.email.insert(0,self.current_employee.email)
        self.date_joined.insert(0,date_joined)
        self.role.insert(0,self.current_employee.role.name)

    def change_entries_status(self,status:str):
        self.full_name.config(state=status)
        self.username.config(state=status)
        self.date_joined.config(state=status)
        self.email.config(state=status)
        self.role.config(state=status)

    def edit_btn_clicked(self):
        self.edit_btn.grid_forget()
        self.change_password_btn.grid_forget()
        self.change_entries_status("normal")

        self.send_code_btn.grid(row=6,column=0,pady=5,padx=5,sticky="w")
        self.confirm_code.grid(row=6,column=1,pady=5,padx=5,sticky="we")

        self.timer.grid(row=7,column=0,pady=5,padx=5,sticky="w")
        self.submit_btn.grid(row=7,column=1,pady=5,padx=5,sticky="e")
        self.send_code_btn_clicked()

    def send_code_btn_clicked(self):
        self.employee_business.send_code(self.current_employee.email)
        self.timer.start()

    def submit_btn_clicked(self):
        try:
            code = self.confirm_code.get()
            result = self.employee_business.check_code(code,self.current_employee.email)
            if not result.success:
                Messagebox.show_error(title="Invalid Code",message=result.message)
                return

            insert_result = self.employee_business.update_user(self.full_name.get(),
                                                 self.username.get(),
                                                 self.email.get(),
                                                 self.current_employee.role.value,
                                                 self.current_employee.account_status.value,
                                                 self.current_employee.employee_id)

            Messagebox.show_info(title="Success",message=insert_result.message)
            self.view_manager.set_current_user(insert_result.data)
            self.view_manager.show_frame("ProfileFrame")


        except ApplicationException as e:
            Messagebox.show_error(title="Edit Error",message=str(e))