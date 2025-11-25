from sqlalchemy.orm import Session
from fastapi import HTTPException
from models.product import Product
from middlewares.validationSchemas.product_schema import ProductCreate, ProductData,DeleteProduct
from uuid import UUID

def add_product(product: ProductCreate,auth,db: Session):
    user = auth.user  

    if not user.is_admin:
        raise HTTPException(status_code=403, detail="Only admin users can add products")

    existing_product = db.query(Product).filter(Product.name == product.name).first()
    if existing_product:
        raise HTTPException(status_code=400, detail="Product with this name already exists")

    new_product = Product(
        name=product.name.strip(),
        description=product.description.strip() if product.description else None,
        price=product.price,
        stock=product.stock
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return ProductData(
        id=new_product.id,
        name=new_product.name,
        description=new_product.description,
        price=new_product.price,
        stock=new_product.stock,
        created=str(new_product.created),
        updated=str(new_product.updated)
    )


def get_products( db: Session):

    products = db.query(Product).all()

    return [
        ProductData(
            id=str(p.id),
            name=p.name,
            description=p.description,
            price=p.price,
            stock=p.stock,
            created=str(p.created),
            updated=str(p.updated)
        )
        for p in products
    ]


def get_product(product_id:str, db: Session):
    try:
        parsed_id = UUID(product_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid UUID")
    
    product = db.query(Product).filter(Product.id == product_id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    return ProductData(
        id=str(product.id),
        name=product.name,
        description=product.description,
        price=product.price,
        stock=product.stock,
        created=product.created,
        updated=product.updated
    )


def delete_product(product_id: str, auth, db: Session):
    user = auth.user
    if not user.is_admin:
        raise HTTPException(status_code=403, detail="Only admin users can delete products")

    try:
        parsed_id = UUID(product_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid UUID")

    product = db.query(Product).filter(Product.id == parsed_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    db.delete(product)
    db.commit()

    return DeleteProduct(
        status=200,
        message="Product deleted successfully"

    )


