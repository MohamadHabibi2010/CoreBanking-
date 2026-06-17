from Common.Entities.account import Account
from Common.repository.IAccountRepository import IAccountRepository
import pyodbc
from Common.enums.bank_account_status import BackAccountStatus
from Common.enums.SearchEnums.account_search_type import AccountSearchType



class AccountDatabaseAccess(IAccountRepository):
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

    def get_account(self,search_type,search_value):

        if search_type == AccountSearchType.BY_ID:
            query  = ("""SELECT Account.ID, AccountNumber,AccountTypeId,OpeningDate,
                (Select ISNULL(SUM(IIF(TransactionTypeID=1,Amount,-Amount)),0)
                FROM [Transaction]
                Where [Transaction].AccountID = Account.ID)	As Balance,
                IsActive, FirstName, LastName
                From Account
                join [Customer] ON Account.Owner = [Customer].ID
                WHERE Account.ID = ? """)
            params = (search_value,)

        elif search_type == AccountSearchType.BY_OWNER_FULLNAME:
            query = ("""SELECT Account.ID, AccountNumber,AccountTypeId,OpeningDate,
                    (Select ISNULL(SUM(IIF(TransactionTypeID=1,Amount,-Amount)),0)
                    FROM [Transaction]
                    Where [Transaction].AccountID = Account.ID)	As Balance,
                    IsActive, FirstName, LastName
                    From Account
                    join [Customer] ON Account.Owner = [Customer].ID
                    WHERE [Customer].Firstname = ? AND [Customer].LastName = ? """)
            params = (search_value[0],search_value[1])

        else:
            raise ValueError(f"Search type {search_type} not supported")

        with self.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query,params)

            data = cursor.fetchone()
            if data:
                account = Account(*data)
                return account
            return None

    def get_account_list(self, term, page_num: int, page_size: int):
        account_list = []
        with self.connect() as conn:
            cursor = conn.cursor()

            query = """
            SELECT
                Account.ID,
                AccountNumber,
                AccountTypeId,
                OpeningDate,
                (SELECT ISNULL(SUM(IIF(TransactionTypeID=1, Amount, -Amount)), 0)
                 FROM [Transaction]
                 WHERE [Transaction].AccountID = Account.ID) AS Balance,
                IsActive,
                FirstName,
                LastName
            FROM Account
            JOIN [Customer] ON Account.Owner = [Customer].ID
            WHERE 1=1
            """

            params = []
            if term:
                query += """
                AND (
                    AccountNumber LIKE ? OR
                    FirstName LIKE ? OR
                    LastName LIKE ? OR
                    OpeningDate LIKE ? OR
                    IsActive LIKE ? OR
                    AccountTypeId LIKE ? 
                )
                """
                search_term_like = f"%{term}%"
                params.extend([search_term_like, search_term_like, search_term_like,search_term_like, search_term_like, search_term_like])

            query += """
            ORDER BY Account.ID DESC
            OFFSET ? ROWS
            FETCH NEXT ? ROWS ONLY
            """
            params.extend([(page_size * (page_num - 1)), page_size])

            cursor.execute(query, tuple(params))
            data = cursor.fetchall()

            for row in data:
                account = Account(*row)
                account_list.append(account)
        return account_list

    def get_account_count(self,term)-> int:
        with self.connect() as conn:
            cursor = conn.cursor()
            query = """
                SELECT COUNT(*) 
                FROM Account
                Join [Customer] ON Account.Owner = [Customer].ID
                Where 1=1 """

            params = []
            if term:
                query+= """ AND (
                AccountNumber LIKE ? OR
                FirstName LIKE ? OR
                LastName LIKE ? OR
                OpeningDate LIKE ? OR
                IsActive LIKE ? OR
                AccountTypeId LIKE ? 
                )"""
                search_term_like = f"%{term}%"
                params.extend([search_term_like, search_term_like, search_term_like, search_term_like, search_term_like,
                               search_term_like])

            cursor.execute(query,tuple(params))
            count = cursor.fetchone()[0]
            return count

    def account_exists(self,account_number):
        with self.connect() as conn:
            cursor = conn.cursor()
            cursor.execute("""
            SELECT COUNT(*) 
            FROM Account 
            WHERE AccountNumber = ?""",(account_number,))

            return cursor.fetchone()[0] > 0

    def get_account_id_account_number(self,account_number):
        with self.connect() as conn:
            cursor = conn.cursor()
            cursor.execute("""
            SELECT ID
            FROM Account
            WHERE AccountNumber = ?""",(str(account_number),))
            data = cursor.fetchone()
            return data[0] if data else None

    def create_account(self,account_number,account_owner_id,account_type):
        with self.connect() as conn:
            cursor = conn.cursor()
            cursor.execute("""
            INSERT INTO Account (AccountNumber,AccountTypeId,IsActive,Owner)
            values(?,?,?,?) """,(account_number,account_type,BackAccountStatus.ACTIVE.value,account_owner_id))
            conn.commit()
            return self.get_account_id_account_number(account_number)


    def delete_account(self,account_id):
        with self.connect() as conn:
            cursor = conn.cursor()
            cursor.execute("""
            UPDATE Account
            SET IsActive = ?
            WHERE ID  = ?""",(BackAccountStatus.DEACTIVE.value,account_id))


    def update_account(self,account_id,account_number,account_type):
        with self.connect() as conn:
            cursor = conn.cursor()
            cursor.execute("""
            UPDATE Account 
            SET AccountNumber = ? ,AccountTypeId = ?
            WHERE ID  = ?""",(account_number,account_type,account_id))
            conn.commit()

