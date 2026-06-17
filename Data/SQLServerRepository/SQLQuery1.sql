use CoreBanking
Go

Create Table Customer
(		ID				INT Identity		Primary Key
,		FirstName		nvarchar(50)		Not Null
,		LastName		nvarchar(50)		Not Null
,		PhoneNumber		nvarchar(11)		Not Null Unique
,		NationalCode	nvarchar(50)		Not Null Unique
)

Go
Create Table AccountType
(		ID				INT Identity		Primary Key
,		Title			nvarchar(50)		Not NUll Unique

)

Go
Create Table Account
(		ID				INT Identity		Primary Key 
,		AccountNumber	nvarchar(10)		Not Null Unique
,		AccountTyoeId	INT					Not Null References AccountType(ID)
,		OpeningDate		DateTime			Not Null Default GETDATE()
,		IsActive		Bit					Default 1
)

go 
Create Table TransactionType
(		ID				INT Identity		Primary Key
,		Title			nvarchar(50)		Not Null Unique
)

go
Create Table [Transaction]
(		ID					INT Identity	Primary Key
,		Amount				Money			Not Null
,		TransactionTypeID	Int				Not Null References TransactionType(ID)
,		InsertDateTime		DateTime		Not NUll Default GETDATE()
,		AccountID			INT				Not Null References Account(ID)
)



