import math
from ttkbootstrap import Frame, Button, Entry, Treeview, Label

from Common.enums.bank_account_status import BackAccountStatus
from Presentation.Desktop.UiComponents.back_btn import BackBtn
from ttkbootstrap.dialogs import Messagebox
from Common.enums.SearchEnums.account_search_type import AccountSearchType


class AccountManagement(Frame):
    def __init__(self, parent, manager,logic,current_employee):
        super().__init__(parent)

        self.manager = manager
        self.account_business = logic

        self.current_page = 1
        self.page_size = 2

        self.employee = current_employee

        self.columnconfigure((1,2,3,4,5),weight=1)

        self.rowconfigure(3,weight=1)

        self.information_table = Treeview(self,selectmode="extended",columns =(
            "account_number",
            "account_type_id",
            "opening_date",
            "is_active",
            "owner"))
        self.information_table.grid(row =3 ,column=1,columnspan=4,padx=20, pady=(0,10), sticky="news")

        self.information_table.heading("#0",text="NO",anchor="w")
        self.information_table.column("#0",width=60)
        self.information_table.heading("#1",text="Account Number",anchor="w")
        self.information_table.heading("#2",text="Account Type",anchor="w")
        self.information_table.heading("#3",text="Opening Date ",anchor="w")
        self.information_table.heading("#4",text="Status",anchor="w")
        self.information_table.heading("#5",text="Owner",anchor="w")

        back_btn = BackBtn(self,command=self.back_btn)
        back_btn.grid(row=0,column=0,padx=5,pady=5,ipadx=10)

        self.search_entry = Entry(self,bootstyle="primary")
        self.search_entry.grid(row=1, column=1,columnspan=3,padx=20, pady=20, sticky="ew")

        self.search_btn = Button(self,bootstyle="primary",text="Search",command=self.search_btn)
        self.search_btn.grid(row=1,column=4,padx=(0,20), pady=(0,10),sticky="ew")

        self.create_account = Button(self, text="Create Account",bootstyle="success-outline",command=self.create_account_btn_clicked)
        self.create_account.grid(row=2, column=1, padx=20, pady=(0,10), sticky="ew",)

        self.edit_account = Button(self, text="Edit Account",bootstyle="warning-outline",command=self.edit_account_btn_clicked)
        self.edit_account.grid(row=2, column=2, padx=(0,20), pady=(0,10), sticky="ew")

        self.delete_account = Button(self, text="Delete Account",bootstyle="danger-outline",command=self.delete_account_btn_clicked)
        self.delete_account.grid(column=3,row=2, padx=(0,20) , pady=(0,10), sticky="ew")

        self.see_transaction_button = Button(self, text="See Transaction",bootstyle="info-outline"
                                             ,command=self.transaction_frame)
        self.see_transaction_button.grid(row=2, column=4, padx=(0,20) , pady=(0,10), sticky="ew")

        self.page_label = Label(self, text="1",bootstyle="secondary")
        self.page_label.grid(row=4,column=3,padx=(0,20), pady=(0,10), sticky="w")

        self.next_page_button = Button(self, text="Next Page",bootstyle="secondary",command=self.next_page)
        self.next_page_button.grid(row=4,column=3,padx=(0,20), pady=(0,10), sticky="e")

        self.previous_page_button = Button(self, text="Previous Page",bootstyle="secondary",command=self.previous_page)
        self.previous_page_button.grid(row=4,column=2,padx=(0,20), pady=(0,10), sticky="w")

        self.information_table.bind("<<TreeviewSelect>>",self.btn_access)

        self.refresh_table(self.get_data(None,self.current_page,self.page_size))

        self.btn_access(None)

    def get_data(self,term,page_number,page_size):
        response = self.account_business.get_account_list(term,page_number,page_size)
        if not response.success:
            Messagebox.show_error(title="Error",message=response.message)
            self.manager.home_page_frame()
            self.after(1,self.destroy)
            return
        else:
            self.total_page = math.ceil(response.data["total_count"] / self.page_size)
            account_list = response.data["account_list"]
            self.set_page_number_label()
            # self.refresh_table(account_list)
            return account_list


    def search_btn(self):
        term  =self.search_entry.get()
        filtered_accounts = self.get_data(term,1,self.page_size)
        self.refresh_table(filtered_accounts)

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
            self.delete_account.configure(state="normal")
        elif len(selection) > 1 :
            self.edit_account.configure(state="disabled")
            self.delete_account.configure(state="normal")
        else:
            self.edit_account.configure(state="disabled")
            self.delete_account.configure(state="disabled")

    def back_btn(self):
        self.manager.home_page_frame()
        self.destroy()

    def transaction_frame(self):
        account = []
        selected_account  =self.selection_checker()[0]
        account.append(selected_account)
        row_values = self.information_table.item(selected_account,"values")
        for v in row_values:
            account.append(v)

        self.manager.set_account(account)
        self.manager.transaction_frame()

    def next_page(self):
        self.current_page += 1
        data = self.get_data(None,self.current_page,self.page_size)
        self.refresh_table(data)
        self.btn_access(None)

    def previous_page(self):
        self.current_page -= 1
        data = self.get_data(None,self.current_page,self.page_size)
        self.refresh_table(data)
        self.btn_access(None)

    def create_account_btn_clicked(self):
        self.manager.create_customer_account_frame(None,False)

    def edit_account_btn_clicked(self):
        row_id = self.selection_checker()[0]
        values = self.information_table.item(row_id,"values")
        full_name = values[4].split()
        if values[3] == BackAccountStatus.DEACTIVE.name:
            Messagebox.show_error(title="Edit Account",message=" Cant edit a deactivated account")
            return
        self.manager.create_customer_account_frame(full_name,True)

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