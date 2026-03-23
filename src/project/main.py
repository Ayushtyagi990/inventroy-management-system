from  fastapi import FastAPI,Depends,HTTPException
from sqlmodel import Session, select
from sqlalchemy.orm import selectinload
from .model import Address, Product, Category, Subcategory, Supplier, Customer, Order, Stock, Payment
from .database import get_session

app = FastAPI()

@app.post("/address/")
def create_Address(Address : Address, session : Session = Depends(get_session) ):
    session.add(Address)
    session.commit()
    session.refresh(Address)
    return Address

@app.post("/Product/")
def create_Product(Product : Product, session : Session = Depends(get_session) ):
    session.add(Product)
    session.commit()
    session.refresh(Product)
    return Product

@app.get("/get-product")
def read_products(session: Session = Depends(get_session)):
    products = session.exec(
        select(Product).options(selectinload(Product.supplier)).where(Product.supplier_id == 1)
    ).all()
    result = []
    for pro in products:
        pro_data = pro.dict()
        print(pro_data)
        if pro.supplier:
            pro_data["supplier"] = pro.supplier.dict()
        result.append(pro_data)
        return result


@app.delete("/product/{address_id}")
def get_product_by_id(product_id : int, session : Session = Depends(get_session)):
    product =  session.get(Product, product_id)
    if not product:
        raise HTTPException(status_code = 404, details = "product not found")
    session.delete(product)
    session.commit()
    return {"details" : f"product{product_id} deleted"}
    
@app.delete("/product", status_code = 204)
def delete_product(session : Session = Depends(get_session)):
    product = session.exec(select(Product)).all()
    for product in product:
        session.delete(product)
    session.commit()
    return {"details": "All product deleted"}


@app.post("/Category/")
def create_Category(Category : Category, session : Session = Depends(get_session) ):
    session.add(Category)
    session.commit()
    session.refresh(Category)
    return Category

@app.post("/Subcategory/")
def create_Subcategory(Subcategory : Subcategory, session : Session = Depends(get_session) ):
    session.add(Subcategory)
    session.commit()
    session.refresh(Subcategory)
    return Subcategory

@app.get("/get-subcategory")
def read_subcategorys(session: Session = Depends(get_session)):
    Subcategorys = session.exec(
        select(Subcategory).options(selectinload(Subcategory.category)).where(Subcategory.category_id == 1)
    ).all()
    result = []
    for sub in Subcategorys:
        sub_data = sub.dict()
        print(sub_data)
        if sub.Subcategory:
            sub_data["Subcategory"] = sub.subcategory.dict()
        result.append(sub_data)
        return result
@app.post("/Supplier/")
def create_Supplier(Supplier : Supplier, session : Session = Depends(get_session) ):
    session.add(Supplier)
    session.commit()
    session.refresh(Supplier)
    return Supplier

@app.get("/get-supplier")
def read_supplier(session: Session = Depends(get_session)):
    suppliers = session.exec(
        select(Supplier).options(selectinload(Supplier.address)).where(Supplier.address_id == 1)
    ).all()
    result = []
    for sup in suppliers:
        sup_data = sup.dict()
        print(sup_data)
        if sup.address:
            sup_data["address"] = sup.address.dict()
        result.append(sup_data)
        return result
@app.post("/Customer/")
def create_Customer(Customer : Customer, session : Session = Depends(get_session) ):
    session.add(Customer)
    session.commit()
    session.refresh(Customer)
    return Customer
@app.get("customer")
def get_customer(session : Session = Depends(get_session)):
    customer = session.exec(select(Customer)).all()
    return customer
@app.delete("customer",status_code = 204)
def delete_customer(session : Session = Depends(get_session)):
    customer = session.exec(select(Customer)).all()
    if not customer:
        raise HTTPException(status_code = 404, details = "customer not found")
    return {"details" : "customer not found"}

@app.post("/Order")
def create_Order(Order : Order, session : Session = Depends(get_session) ):
    session.add(Order)
    session.commit()
    session.refresh(Order)
    return Order
@app.get("/order")
def get_order(session : Session = Depends(get_session)):
    orders = session.exec(select(Order)).all()
    return orders
@app.delete("/order",status_code = 204)
def delete_order(session : Session = Depends(get_session)):
    order = session.exec(select(Order)).all()
    if not order:
        raise HTTPException(status_code = 404, detalis = " order not found ")
    session.delete(order)
    session.commit()
    return {"detalis" : "all order deleted"}



@app.get("/get-order")
def read_order(session: Session = Depends(get_session)):
    orders = session.exec(
        select(Order).options(selectinload(Order.customer)).where(Order.customer_id == 1)
    ).all()
    result = []
    for ord in orders:
        ord_data = ord.dict()
        print(ord_data)
        if ord.customer:
            ord_data["customer"] = ord.customer.dict()
        result.append(ord_data)
        return result
    
@app.post("/Stock/")
def create_Stock(Stock : Stock, session : Session = Depends(get_session) ):
    session.add( Stock)
    session.commit()
    session.refresh( Stock)
    return  Stock
@app.get("/stock")
def get_stock(session : Session = Depends(get_session)):
    stock = session.exec(select(Stock)).all()
    return stock
@app.get("/stock{stock_id}")
def get_stock(stock_id : int, session : Session = Depends(get_session)):
    stock = session.get(Stock,stock_id)
    return stock
@app.delete("/stock",status_code = 204)
def delete_stock(session : Session = Depends(get_session)):
    stock = Session.exec(select(Stock)).all()
    if not stock:
        raise HTTPException(status_code = 404, details = "stock is not found")
    session.delete(stock)
    session.commit()
    return {"details" : "stock not found " }
@app.delete("/stock/{stock_id}",status_code = 204)
def delete_stock(stock_id : int, session : Session = Depends(get_session)):
    stock = session.get(Stock,stock_id)
    if not stock:
        raise HTTPException(status_code = 404, details = "stock not found")
    session.delete(stock)
    session.commit()
    return {"details" : "stock {stock_id}  delete"}
@app.get("/get-stock")
def read_stock(session: Session = Depends(get_session)):
    stocks= session.exec(
        select(Stock).options(selectinload(Stock.product)).where(Stock.product_id == 1)
    ).all()
    result = []
    for sto in stocks:
        sto_data = sto.dict()
        print(sto_data)
        if sto.product:
            sto_data["product"] = sto.product.dict()
        result.append(sto_data)
        return result
@app.post("/payment/")
def create_payment(payment : Payment, session : Session = Depends(get_session) ):
    session.add(payment)
    session.commit()
    session.refresh(payment)
    return  payment

@app.get("/payment")
def get_payment(session : Session = Depends(get_session)):
    payment = session.selecte(Payment).all()
    return payment
@app.get("/payment{payment_id}")
def get_payment(payment_id : int,session : Session = Depends(get_session)):
    payment = session.get(Payment,payment_id)
    return payment
@app.delete("/payment",status_code = 204)
def delete_payment(session : Session =  Depends(get_session)):
    payment = session.exec(select(Payment)).all()
    if not payment:
        raise HTTPException(status_code = 404, details = "payment is not found")
    session.delete(payment)
    session.commit()
    return {"details" : "payment not found"}
@app.delete("/payment{payment_id}",status_code = 204)
def delete_payment(payment_id : int, session : Session = Depends(get_session)):
    payment = session.get(Payment,payment_id)
    if not payment:
        raise HTTPException(status_code = 404, details = "payment not found")
    session.delete(payment)
    session.commit()
    return {"details" : "payment not found"}

@app.get("/get-payment")
def read_payment(session: Session = Depends(get_session)):
    payments= session.exec(
        select(Payment).options(selectinload(Payment.product)).where(Payment.product_id == 1)
    ).all()
    result = []
    for pay in payments:
        pay_data = pay.dict()
        print(pay_data)
        if pay.product:
            pay_data["product"] = pay.product.dict()
        result.append(pay_data)
        return result
    

    