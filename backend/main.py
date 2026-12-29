from models import Product,UserRegister, UserLogin
from fastapi import FastAPI,Depends,HTTPException
from database import session,engine
import database_model
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
from auth import (hash_password,verify_password,create_access_token,get_current_user)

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

@app.post("/auth/register", status_code=201)
def register(user: UserRegister, db: Session = Depends(get_db)):

    existing_user = db.query(database_model.User).filter(
        database_model.User.email == user.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    new_user = database_model.User(
        username=user.username,
        email=user.email,
        hashed_password=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()

    return {"message": "Registration successful"}


@app.post("/auth/login")
def login(user: UserLogin, db: Session = Depends(get_db)):

    db_user = db.query(database_model.User).filter(
        database_model.User.email == user.email
    ).first()

    if not db_user or not verify_password(
        user.password,
        db_user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    token = create_access_token(
        {"sub": str(db_user.id)}
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }



@app.get("/products/")
def get_all_products( db : Session = Depends(get_db) , current_user: str = Depends(get_current_user)):
    db_products = db.query(database_model.Product).all()
    return db_products


@app.get("/products/{id}")
def get_product_by_id(id : int, db : Session = Depends(get_db),current_user: str = Depends(get_current_user)):
    db_products = db.query(database_model.Product).filter(database_model.Product.id == id).first()
    if db_products:
            return db_products

    return "product not found"
    

@app.post("/products/")
def add_product(product : Product , db : Session = Depends(get_db),current_user: str = Depends(get_current_user)):
    db.add(database_model.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{id}")
def update_product(id : int , product : Product, db : Session = Depends(get_db),current_user: str = Depends(get_current_user)):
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
def product_delete(id : int, db : Session = Depends(get_db),current_user: str = Depends(get_current_user)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id == id).first()

    if db_product :
        db.delete(db_product)
        db.commit()
        return "product deleted"
    else :
        return "product not found"