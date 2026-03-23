from pydantic import BaseModel
from sqlmodel import SQLModel, Field , Relationship
from datetime import datetime,date


class Address(SQLModel, table = True):
    id : int | None = Field(default = None, primary_key = True)
    city : str | None = Field(default  = None)
    state : str | None = Field(default  = None)
    country : str | None = Field(default  = None)
    pincode : str | None = Field(default  = None)
    latitude : float | None = Field(default  = None)
    longitude : float |  None = Field(default = None)

class Supplier(SQLModel, table  = True):
     id : int | None = Field(default = None, primary_key = True)
     name :  str | None = Field(default  =  None)
     email : str | None = Field(default  =  None)
     phone : str | None = Field(default  =  None)
     address : int | None = Field(default  = None, foreign_key = "address_id")
     address : Address | None = Relationship()

class Product(SQLModel, table = True):
    id : int | None = Field(default = None, primary_key = True)
    name :  str | None = Field(default  =  None)
    supplier : int | None = Field(default = None, foreign_key = "supplier_id")
    supplier : Supplier| None = Relationship()
    purchase_Price : int | None  = Field(default = None)
    selling_Price  : int | None  = Field(default = None)
    quantity_In_Stock : int | None  = Field(default = None)
    reorder_Level : int | None   = Field(default  =  None)
    expiry_Date : date  | None  = Field(default = None)

class Category(SQLModel, table = True):
     id : int | None = Field(default = None, primary_key = True)
     name :  str | None = Field(default  =  None)


class Subcategory(SQLModel, table = True):
     id : int | None = Field(default = None, primary_key = True)
     name :  str | None = Field(default  =  None)
     category : int  | None = Field(default = None, foreign_key = "category_id")
     category : Category | None = Relationship()




class Customer(SQLModel, table  = True):
      id : int | None = Field(default = None, primary_key = True)
      name :  str | None = Field(default  =  None)
      email : str | None = Field(default  =  None)
      phone : str | None = Field(default  =  None)
      city : str | None = Field(default  =  None)
      state : str | None = Field(default  =  None)
      pincode  : str | None = Field(default  =  None)
      country : str | None = Field(default  =  None)
      customer_type : str | None = Field(default  =  None)


class Order(SQLModel, table = True):
      id : int | None = Field(default = None, primary_key = True)
      product : int | None = Field(default  = None, foreign_key = "product_id")
      product : Product | None  = Relationship()
      customer : int | None = Field(default = None, foreign_key = "customer_id")
      customer : Customer | None   = Relationship()
      Quantity : int | None = Field(default = None)
      Total_Price : int | None = Field(default = None)
      Order_Date : date | None  = Field(default = None)


class Stock(SQLModel, table = True):
      id : int | None = Field(default = None, primary_key = True)
      product : int | None = Field(default  = None, foreign_key = "product_id")
      product : Product | None  = Relationship()
      Stock_In : int | None = Field(default = None)
      stock_Out : int | None = Field(default = None)
      current_Stock : int | None = Field(default = None)
      last_Updated : datetime | None   = Field(default = None)


class Payment(SQLModel, table = True):
      id : int | None  = Field(default = None, primary_key = True)
      product : int | None = Field(default  = None, foreign_key = "product_id")
      products :  Product | None = Relationship()
      amount : int| None = Field(default =None)
      payment_Date : date| None = Field(default  = None)
      payment_Method :  date| None = Field(default  = None)
      status :  str | None = Field(default  = None)





     
     
     

