import math
from ttkbootstrap import Frame, Button, Entry, Treeview, Label, Labelframe, Combobox, DateEntry
from Common.enums.bank_account_status import BackAccountStatus
from ttkbootstrap.dialogs import Messagebox
from Common.enums.SearchEnums.account_search_type import AccountSearchType
from Common.DTO.SearchFilter.account_search_filter import AccountSearchFilter
from Common.CustomException.main_exception import ApplicationException
from Common.enums.account_type import AccountType


class AccountManagement(Frame):
    def __init__(self, parent, vm,account_business,current_employee):
        super().__init__(parent)

        self.view_manager = vm
        self.account_business = account_business
        self.employee = current_employee
        self.initial_search_filter = AccountSearchFilter()

        self.category_map = {
            "All":None,
            "Credit":AccountType.Credit.value,
            "Debit":AccountType.Debit.value,
            "Currency":AccountType.Currency.value,
        }

        self.status_map = {
            "All":None,
            "Active": 1,
            "Inactive": 0,
        }

        self.current_page = 1
        self.page_size = 2

        self.grid_rowconfigure(0,weight=1)
        self.grid_columnconfigure(0,weight=1)

        self.card = Frame(self)
        self.card.grid(row=0,column=0,sticky="nsew")
        self.card.grid_columnconfigure(0,weight=1)
        self.card.grid_rowconfigure(3,weight=1)

        Label(self.card,text="Account Management",font=("Segoe UI", 18, "bold")).grid(row=0,column=0,pady=20,sticky="n")

        self._set_up_search_frame()
        self._set_up_buttons_frame()
        self._set_up_table_frame()

    def _set_up_search_frame(self):
        search_frame = Labelframe(self.card,text="Search Account")
        search_frame.grid(row=1,column=0,pady=10,sticky="we")

        Label(search_frame,text="Account Number").grid(row=0,column=0,pady=5,padx=5,sticky="w")
        self.account_number_entry = Entry(search_frame)
        self.account_number_entry.grid(row=0,column=1,pady=5,padx=5,sticky="ew")

        Label(search_frame,text="Category").grid(row=0,column=2,pady=5,padx=5,sticky="w")
        self.account_type_combo = Combobox(search_frame,values=["All","Credit","Debit","Currency"],state="readonly")
        self.account_type_combo.grid(row=0,column=3,pady=5,padx=5,sticky="ew")
        self.account_type_combo.current(0)

        Label(search_frame,text="Status").grid(row=0,column=4,pady=5,padx=5,sticky="w")
        self.account_status_combo = Combobox(search_frame,values=["Active","Inactive"],state="readonly")
        self.account_status_combo.grid(row=0,column=5,pady=5,padx=5,sticky="ew")
        self.account_status_combo.current(0)

        Button(search_frame,text="Clear",bootstyle="warning-outline",command=self.clear).grid(row=0,column=6,pady=5,padx=5,sticky="ew")

        self.refresh_btn = Button(search_frame,text="Refresh",bootstyle="secondary",
                    command=lambda:self.refresh_table(self.get_data(self.initial_search_filter,self.current_page,self.page_size)))
        self.refresh_btn.grid(row=0,column=7,pady=5,padx=5,sticky="ew")

        Button(search_frame,text="Search",bootstyle="primary-outline",command=self.search).grid(row=0,column=8,pady=5,padx=5,sticky="ew")


    def _set_up_buttons_frame(self):
        buttons_frame = Frame(self.card)
        buttons_frame.grid(row=2,column=0,pady=10,sticky="we")

        self.create_account = Button(buttons_frame, text="Create Account",bootstyle="success-outline",command=None)
        self.create_account.grid(row=0, column=0, padx=20, pady=(0,10), sticky="ew",)

        self.edit_account = Button(buttons_frame, text="Edit Account",bootstyle="warning-outline",command=None)
        self.edit_account.grid(row=0, column=1, padx=(0,20), pady=(0,10), sticky="ew")

        self.see_transaction_button = Button(buttons_frame, text="See Transaction",bootstyle="info-outline",command=self.transaction_frame)
        self.see_transaction_button.grid(row=0, column=2, padx=(0,20) , pady=(0,10), sticky="ew")


    def _set_up_table_frame(self):

        table_frame = Frame(self.card)
        table_frame.grid(row=3,column=0,pady=10,sticky="news")
        table_frame.grid_rowconfigure(0,weight=1)
        table_frame.grid_columnconfigure(0,weight=1)

        self.information_table = Treeview(table_frame,selectmode="extended",columns =(
            "account_number",
            "account_type_id",
            "opening_date",
            "is_active",
            "owner"))
        self.information_table.grid(row =0 ,column=0,padx=20, pady=(0,10), sticky="news")

        self.information_table.heading("#0",text="NO",anchor="w")
        self.information_table.column("#0",width=60)
        self.information_table.heading("#1",text="Account Number",anchor="w")
        self.information_table.heading("#2",text="Account Type",anchor="w")
        self.information_table.heading("#3",text="Opening Date ",anchor="w")
        self.information_table.heading("#4",text="Status",anchor="w")
        self.information_table.heading("#5",text="Owner",anchor="w")

        self.page_label = Label(table_frame, text="1",bootstyle="secondary")
        self.page_label.grid(row=2,column=3,padx=(0,20), pady=(0,10), sticky="w")

        self.next_page_button = Button(table_frame, text="Next Page",bootstyle="secondary",command=self.next_page)
        self.next_page_button.grid(row=2,column=4,padx=(0,20), pady=(0,10), sticky="e")

        self.previous_page_button = Button(table_frame, text="Previous Page",bootstyle="secondary",command=self.previous_page)
        self.previous_page_button.grid(row=2,column=1,padx=(0,20), pady=(0,10), sticky="w")

        self.information_table.bind("<<TreeviewSelect>>",self.btn_access)
        self.refresh_btn.invoke()

    def get_data(self,search_filter:AccountSearchFilter,page_number,page_size):
        try:
            response = self.account_business.get_account_list(search_filter,page_number,page_size)
            self.total_page = math.ceil(response.data["total_count"] / self.page_size)
            self.total_page = 1 if self.total_page == 0 else self.total_page
            account_list = response.data["account_list"]
            self.set_page_number_label()
            return account_list


        except ApplicationException as e:
            Messagebox.show_error(title="Loading Error!",message=str(e))
            return None

    def search(self):
        account_number = int(self.account_number_entry.get()) if self.account_number_entry.get().strip() else None
        account_type_id = self.category_map[self.account_type_combo.get()]
        account_status = self.status_map[self.account_status_combo.get()]
        search_filter = AccountSearchFilter(
                account_number=account_number,
                account_status=account_status,
                account_type_id=account_type_id
                )
        self.refresh_table(self.get_data(search_filter,1,self.page_size))

    def clear(self):
        self.account_number_entry.delete(0,"end")
        self.account_type_combo.current(0)
        self.account_status_combo.current(0)
        self.current_page = 1
        self.refresh_btn.invoke()

    def set_page_number_label(self):
        self.page_label.configure(text=f"{self.current_page}/{self.total_page}")

    def refresh_table(self,data_list):

        self.information_table.delete(*self.information_table.get_children())

        row_counter = 1

        for account in data_list:
            self.information_table.insert("", "end", text=row_counter,
                                          iid=account.id,
                                          values=(account.account_number,
                                                  account.account_type.name,
                                                  account.opening_date,
                                                  account.is_active.name,
                                                  account.owner))
            row_counter += 1
        self.btn_access(None)

    def selection_checker(self):
        return self.information_table.selection()

    def btn_access(self,event):
        selection = self.selection_checker()

        if len(selection) !=1 :
            self.see_transaction_button.configure(state="disabled")
        else:
            self.see_transaction_button.configure(state="normal")

        if self.current_page ==1 :
            self.previous_page_button.configure(state="disabled")
        else:
            self.previous_page_button.configure(state="normal")

        if self.current_page == self.total_page:
            self.next_page_button.configure(state="disabled")
        else:
            self.next_page_button.configure(state="normal")

        if len(selection) == 1:
            self.edit_account.configure(state="normal")

        elif len(selection) > 1 :
            self.edit_account.configure(state="disabled")

        else:
            self.edit_account.configure(state="disabled")

    def transaction_frame(self):
        account = []
        selected_account  =self.selection_checker()[0]
        account.append(selected_account)
        row_values = self.information_table.item(selected_account,"values")
        for v in row_values:
            account.append(v)

        self.view_manager.show_frame("TransactionFrame",account)

    def next_page(self):
        self.current_page += 1
        data = self.get_data(self.initial_search_filter,self.current_page,self.page_size)
        self.refresh_table(data)

    def previous_page(self):
        self.current_page -= 1
        data = self.get_data(self.initial_search_filter,self.current_page,self.page_size)
        self.refresh_table(data)

    def _show_crate_account_dialog(self):
        pass

    def _show_edit_account_dialog(self):
        row_id = self.selection_checker()[0]
        values = self.information_table.item(row_id,"values")
        full_name = values[4].split()
        if values[3] == BackAccountStatus.DEACTIVE.name:
            Messagebox.show_error(title="Edit Account",message=" Cant edit a deactivated account")
            return
        self.view_manager.create_customer_account_frame(full_name,True)

    def delete_account_btn_clicked(self):
        result = Messagebox.yesno(title="Delete Account",message="Are you sure you want to delete this account?")
        if result == "Yes":
            row_id = self.selection_checker()[0]
            result =self.account_business.delete_account(AccountSearchType.BY_ID,row_id)
            if result.success :
                self.refresh_table(self.get_data(True,self.current_page,self.page_size))
                Messagebox.show_info(title="Delete Account",message=result.message)
            else:
                Messagebox.show_info(title="Delete Account",message=result.message)