from ttkbootstrap import Frame, Button, Treeview, Entry, Toplevel, Combobox

from Common.enums.role_enum import Role
from Presentation.Desktop.UiComponents.back_btn import BackBtn
from ttkbootstrap.dialogs import Messagebox


class EmployeeManagement(Frame):
    def __init__(self, parent, manager,logic,current_employee):
        super().__init__(parent)

        self.manager = manager
        self.employee_business = logic
        self.current_employee = current_employee

        self.columnconfigure((1,2,3,4),weight=1)

        self.rowconfigure((0,1,2),weight=0)
        self.rowconfigure(4,weight=1)

        self.information_table = Treeview(self,selectmode="extended",columns =(
            "FullName",
            "UserName",
            "Role",
            "DateJoined",
            "EmailAddress",
            "PhoneNumber",
            "Status",
        ))
        self.information_table.grid(row =4 ,column=1,columnspan=4,padx=20, pady=(0,10), sticky="news")

        self.information_table.heading("#0",text="NO",anchor="w")
        self.information_table.column("#0",width=60)
        self.information_table.heading("#1",text="FullName",anchor="w")
        self.information_table.heading("#2",text="UserName",anchor="w")
        self.information_table.heading("#3",text="Role",anchor="w")
        self.information_table.heading("#4",text="DateJoined ",anchor="w")
        self.information_table.heading("#5",text="EmailAddress",anchor="w")
        self.information_table.heading("#6",text="PhoneNumber",anchor="w")
        self.information_table.heading("#7",text="Status",anchor="w")


        back_btn = BackBtn(self,command=self.back_button_func)
        back_btn.grid(row=0,column=0,padx=10,pady=10,ipadx=30)

        self.search_entry = Entry(self, bootstyle="primary")
        self.search_entry.grid(row=2, column=1,columnspan=4,padx=20, pady=20, sticky="ew")

        self.accept_register = Button(self, text="Accept Register",bootstyle="success-outline",command=self.accept_register_func)
        self.accept_register.grid(row=3, column=1, padx=20, pady=(0,10), ipady =3, sticky="ew")

        self.delete_account= Button(self, text="Deactivate Account",bootstyle="danger-outline",command=self.dele_account_func)
        self.delete_account.grid(row=3, column=2, padx=(0,20), pady=(0,10), ipady =3, sticky="ew")

        self.change_role_to_banker = Button(self, text="Change Role to banker",bootstyle="info-outline",command=lambda :self.change_role_func(Role.Banker.value))
        self.change_role_to_banker.grid(row=3, column=3, padx=(0,20) , pady=(0,10), ipady =3, sticky="ew")

        self.change_role_to_admin =Button(self, text="Change Role to admin",bootstyle="info-outline",command=lambda :self.change_role_func(Role.Admin.value))
        self.change_role_to_admin.grid(row=3, column=4, padx=(0,20) , pady=(0,10), ipady =3, sticky="ew")
        self.refresh_table(self.get_data())

        self.search_entry.bind("<KeyRelease>",self.search)

    def back_button_func(self):
        self.manager.home_page_frame()
        self.destroy()

    def check_selection(self):
        return self.information_table.selection()

    def get_data(self):
        response = self.employee_business.get_employee_list()
        if not response.success:
            Messagebox.show_error(title="Error",message=response.message)
            self.after(1,self.destroy)
            self.manager.home_page_frame()
            return False
        else:
            employee_list = response.data
            return employee_list

    def search(self,e=None):
        term  =self.search_entry.get()
        employee_list = self.get_data()
        filtered_rows = []
        for  employee in employee_list:
            if any(term in str(value) for value in [
                employee.full_name(),
                employee.username,
                employee.role.name,
                employee.date_joined,
                employee.email,
                employee.number,
                employee.status.name,
            ]):
                filtered_rows.append(employee)
        self.refresh_table(filtered_rows)



    def refresh_table(self, data_list):
        self.information_table.delete(*self.information_table.get_children())
        for i,employee in enumerate(data_list):
            self.information_table.insert("", "end", text=str(i+1),
                                          iid=employee.id,
                                          values=(employee.full_name(),
                                                  employee.username,
                                                  employee.role.name,
                                                  employee.date_joined,
                                                  employee.email,
                                                  employee.number,
                                                  employee.status.name,))

    def accept_register_func(self):
        answer = Messagebox.yesno(title="Accept Register",message="Are you sure you want to Accept register?")
        if answer=="Yes":
            selected_employee = self.check_selection()[0]
            result = self.employee_business.accept_register(selected_employee)
            if result:
                Messagebox.show_info(title="Info",message=result.message)
                self.refresh_table(self.get_data())

    def dele_account_func(self):
        answer = Messagebox.yesno(title="Delete Account",message="Are you sure you want to delete this account?")
        if answer=="Yes":
            selected_employee = self.check_selection()[0]
            result = self.employee_business.delete_account(selected_employee)
            if result.success:
                Messagebox.show_info(title="Info",message=result.message)
                self.refresh_table(self.get_data())
            else:
                Messagebox.show_error(title="Error",message=result.message)

    def change_role_func(self,role):
        employee_id = self.check_selection()[0]
        if str(employee_id) == str(self.current_employee.id):
            Messagebox.show_error(title="Error",message="You can't change your role!")
            return

        result = self.employee_business.change_role(employee_id,role)
        if result.success:
            Messagebox.show_info(title="Change Role",message=result.message)
            self.refresh_table(self.get_data())
        else:
            Messagebox.show_error(title="Error",message=result.message)
