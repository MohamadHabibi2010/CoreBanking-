from ttkbootstrap import Frame, Button, Treeview, Entry, Toplevel, Combobox,Label,Labelframe
from Common.enums.employee_role import EmployeeRole
from Common.enums.employee_status import Status
from ttkbootstrap.dialogs import Messagebox
from Common.DTO.SearchFilter.employee_search_filter import EmployeeSearchFilter
from Common.CustomException.main_exception import ApplicationException


class EmployeeManagement(Frame):
    def __init__(self, parent, vm,employee_business,current_employee):
        super().__init__(parent)

        self.view_manager = vm
        self.employee_business = employee_business
        self.current_employee = current_employee

        self.initial_search_filter = EmployeeSearchFilter()
        self.role_map = {
            "All":None,
            "Admin":EmployeeRole.Admin.value,
            "Banker":EmployeeRole.Banker.value,
        }

        self.account_status_map = {
            "All":None,
            "Active":Status.Active.value,
            "Inactive":Status.Inactive.value,
            "Pending":Status.Pending.value,
        }

        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        Label(self,text="Employee Management",font=("Segoe UI", 18, "bold")).grid(row=0,column=0,pady=20,sticky="n")


        self.card = Frame(self)
        self.card.grid(row=1, column=0,sticky="news")
        self.card.grid_rowconfigure(2, weight=1)
        self.card.grid_columnconfigure(0, weight=1)

        self.set_up_search_frame()
        self.set_up_table_frame()
        self.refresh_button.invoke()

    def set_up_search_frame(self):

        search_label = Frame(self.card)
        search_label.grid(row=0, column=0, sticky="we")

        search_label_frame = Labelframe(search_label,text="Search")
        search_label_frame.grid(row=0, column=0, pady=20, sticky="we")

        Label(search_label_frame,text="UserName").grid(row=0,column=0,pady=5,padx=5)
        self.user_name_entry = Entry(search_label_frame)
        self.user_name_entry.grid(row=0,column=1,pady=5,padx=5)

        role_values = ["All","Admin","Banker"]
        Label(search_label_frame,text="Role").grid(row=0,column=2,pady=5,padx=5)
        self.role_combo = Combobox(search_label_frame,values=role_values,state="readonly")
        self.role_combo.grid(row=0,column=3,pady=5,padx=5)
        self.role_combo.current(0)

        status_values = ["All","Active","Inactive","Pending"]
        Label(search_label_frame,text="Status").grid(row=0,column=4,pady=5,padx=5)
        self.status_combo = Combobox(search_label_frame,values=status_values,state="readonly")
        self.status_combo.grid(row=0,column=5,pady=5,padx=5)
        self.status_combo.current(0)

        self.refresh_button = Button(search_label_frame,text="Refresh",
                                     bootstyle="secondary",
                                     command=lambda :self.refresh_table(self.get_data(self.initial_search_filter)))
        self.refresh_button.grid(row=0,column=6,pady=5,padx=5)

        Button(search_label_frame,text="Clear",bootstyle="warning-outline",command=self.clear).grid(row=0,column=7,pady=5,padx=5)
        Button(search_label_frame,text="Search",bootstyle="primary-outline",command=self.search).grid(row=0,column=8,pady=5,padx=5)

    def set_up_table_frame(self):

        buttons_frame = Frame(self.card)
        buttons_frame.grid(row=1,column=0,sticky="w")
        buttons_frame.grid_columnconfigure(0,weight=1)

        self.edit_btn = Button(buttons_frame,text="Edit",width=22,bootstyle="warning-outline",command=self._open_edit_dialog)
        self.edit_btn.grid(row=0,column=0,pady=5,padx=5,sticky="we")

        table_frame = Frame(self.card)
        table_frame.grid(row=2,column=0,sticky="news")
        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)

        self.employee_table = Treeview(table_frame,selectmode="extended",columns=(
            "FullName",
            "UserName",
            "Role",
            "DateJoined",
            "EmailAddress",
            "gender",
            "Status"
        ))

        self.employee_table.grid(row=0,column=0,pady=5,padx=5,sticky="news")

        self.employee_table.column("#0",width=60)
        self.employee_table.heading("#0",text="NO",anchor="w")
        self.employee_table.heading("#1",text="FullName",anchor="w")
        self.employee_table.heading("#2",text="UserName",anchor="w")
        self.employee_table.heading("#3",text="Role",anchor="w")
        self.employee_table.heading("#4",text="DateJoined ",anchor="w")
        self.employee_table.heading("#5",text="EmailAddress",anchor="w")
        self.employee_table.heading("#6",text="Gender",anchor="center")
        self.employee_table.column("#6",anchor="center")
        self.employee_table.heading("#7",text="Status",anchor="w")

        self.employee_table.bind("<<TreeviewSelect>>",self.btn_access)
        self.btn_access()


    def get_data(self,search_filter:EmployeeSearchFilter):
        try:
            result = self.employee_business.get_employee_list(search_filter)
            return result.data["employee_list"]

        except ApplicationException as e:
            Messagebox.show_error(title="Error",message=str(e))
            return None

    def search(self):
        username = self.user_name_entry.get().strip()
        role_id = self.role_map[self.role_combo.get()]
        status_id = self.account_status_map[self.status_combo.get()]
        search_filter =  EmployeeSearchFilter(username=username,
                                              role_id=role_id,
                                              account_status_id=status_id)
        self.refresh_table(self.get_data(search_filter))


    def clear(self):
        self.role_combo.current(0)
        self.status_combo.current(0)
        self.user_name_entry.delete(0,"end")
        self.refresh_button.invoke()


    def refresh_table(self, data_list):
        self.employee_table.delete(*self.employee_table.get_children())
        if data_list:
            for i,employee in enumerate(data_list):
                self.employee_table.insert("", "end", text=str(i+1),
                                              iid=employee.employee_id,
                                              values=(employee.full_name,
                                                      employee.username,
                                                      employee.role.name,
                                                      employee.date_joined,
                                                      employee.email,
                                                      employee.gender,
                                                      employee.account_status.name,))

    def btn_access(self,e=None):
        selection = self.employee_table.selection()
        if len(selection) == 1:
            self.edit_btn.configure(state="normal")
        else:
            self.edit_btn.configure(state="disabled")

    def _open_edit_dialog(self):
        selection_id = self.employee_table.selection()[0]
        if int(selection_id) == int(self.current_employee.employee_id) :
            return

        employee_values = self.get_data(EmployeeSearchFilter(employee_id=int(selection_id)))[0]
        self.top = Toplevel(self)
        self.top.geometry("400x300")

        Label(self.top, text="FullName").grid(row=0,column=0,padx=5,pady=10,sticky="w")
        full_name_entry = Entry(self.top)
        full_name_entry.grid(row=0,column=1,pady=10,padx=5,sticky="we")
        full_name_entry.insert(0,employee_values.full_name)
        full_name_entry.configure(state="readonly")

        Label(self.top,text="Account Status ").grid(row=1,column=0,padx=5,pady=10,sticky="w")
        status_combo = Combobox(self.top,values=["Active","Inactive","Pending"],state="readonly")
        status_combo.grid(row=1,column=1,pady=10,padx=5,sticky="we")
        status_combo.set(employee_values.account_status.name)

        Label(self.top,text="Role").grid(row=2,column=0,padx=5,pady=10,sticky="w")
        role_combo = Combobox(self.top,values=["Admin","Banker"],state="readonly")
        role_combo.grid(row=2,column=1,pady=10,padx=5,sticky="we")
        role_combo.set(employee_values.role.name)

        Button(self.top,text="Submit",bootstyle="warning-outline",command=
            lambda : self.update_employee_response(employee_values.full_name,employee_values.username,employee_values.email,
                                                self.role_map[role_combo.get()],self.account_status_map[status_combo.get()],
                                                employee_values.employee_id)

               ).grid(row=3,column=1,pady=5,padx=5,sticky="e")

    def update_employee_response(self,fullname,username,email,role_id,status_id,user_id):
        try:
            result = self.employee_business.update_user(fullname,username,email,role_id,status_id,user_id)
            if result.success:
                Messagebox.show_info(title="Success",message=result.message)
                self.top.destroy()
                return self.refresh_button.invoke()

            else:
                Messagebox.show_error(title="Error",message=result.message)

        except ApplicationException as e:
            Messagebox.show_error(title="Error",message=str(e))
