from models import Product
from fastapi import FastAPI,Depends
from database import session,engine
import database_model
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

database_model.base.metadata.create_all(bind = engine)

@app.get("/")
def Home():
    return ("welcome to the fastapi home page")

products = [
    Product(id=1, name = "laptop",disc = "this is laptop",price=10000,quantity=20),
    Product(id =2,name = "laptop",disc = "this is lineexlaptop",price=20000,quantity=20),
    Product(id =3,name = "laptop",disc = "this is windwolaptop",price=30000,quantity=20),
    Product(id =4,name = "laptop",disc = "this is maclaptop",price=40000,quantity=20)
]

def get_db():
    db = session()
    try :
        yield db
    finally:
        db.close()



@app.get("/products/")
def get_all_products( db : Session = Depends(get_db)):
    db_products = db.query(database_model.Product).all()
    return db_products


@app.get("/products/{id}")
def get_product_by_id(id : int, db : Session = Depends(get_db)):
    db_products = db.query(database_model.Product).filter(database_model.Product.id == id).first()
    if db_products:
            return db_products

    return "product not found"
    

@app.post("/products/")
def add_product(product : Product , db : Session = Depends(get_db)):
    db.add(database_model.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{id}")
def update_product(id : int , product : Product, db : Session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id == id).first()
    if db_product:
        db_product.id = product.id
        db_product.name = product.name
        db_product.disc = product.disc
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return "product updated succesfully"
    else:
        return "product not found"

@app.delete("/products/{id}")
def product_delete(id : int, db : Session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id == id).first()

    if db_product :
        db.delete(db_product)
        db.commit()
        return "product deleted"
    else :
        return "product not found"