from Common.enums.SearchEnums.customer_search_type import CustomerSearchEnum
from Common.repository.ICustomerRepository import ICustomerRepository
import pyodbc
from Common.Entities.customer import Customer


class CustomerDatabaseAccess(ICustomerRepository):
    def __init__(self,db_name,db):
        self.database= db_name
        self.server = db

    def connect(self):
        connection_string = (
            "Driver={SQL Server};"
            f"Server={self.server};"
            f"Database={self.database};"
            f"Trusted_Connection=yes;"
            )
        return pyodbc.connect(connection_string)

    def insert(self,f_name,l_name,email,national_code):
        with self.connect() as connection:
            cursor = connection.cursor()
            cursor.execute("""
            INSERT INTO customer (FirstName,LastName,Email,NationalCode)
            VALUES (?,?,?,?)
            """,(f_name,l_name,email,national_code))
            connection.commit()
            return self.get_customer(CustomerSearchEnum.BY_EMAIL,email)

    def get_customer(self,search_type,search_value):
        if search_type == CustomerSearchEnum.BY_FULL_NAME:
            query  = ("SELECT ID, FirstName, LastName, Email, NationalCode FROM Customer"
                      " WHERE FirstName = ? AND LastName=?")
            params = (search_value[0],search_value[1])

        elif search_type == CustomerSearchEnum.BY_EMAIL:
            query = ("SELECT ID, FirstName, LastName, Email, NationalCode FROM Customer"
                     " WHERE Email = ?")
            params = (search_value,)
        else:
            raise ValueError(f"Search type {search_type} not supported")

        with self.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query,params)

            data=cursor.fetchone()
            if data:
                customer = Customer(*data)
                return customer
            return None

    def update_customer(self,customer_id,first_name,last_name,email,national_code):
        with self.connect() as connection:
            cursor = connection.cursor()
            cursor.execute("""
            UPDATE Customer
            SET FirstName = ?,  LastName = ?, Email = ?, NationalCode = ?
            WHERE ID = ? """,(first_name,last_name,email,national_code,customer_id))

            connection.commit()
    def email_exists(self,email):
        with self.connect() as connection:
            cursor = connection.cursor()
            cursor.execute("""
            SELECT COUNT(*) FROM Customer WHERE Email = ?""",(email,))

            return cursor.fetchone()[0] > 0

    def national_code_exists(self,national_code):
        with self.connect() as connection:
            cursor = connection.cursor()
            cursor.execute("""
            SELECT COUNT(*) FROM Customer WHERE NationalCode = ?""",(national_code,))

            return cursor.fetchone()[0] > 0
