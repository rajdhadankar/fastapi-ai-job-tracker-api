from pydantic import BaseModel

class Product(BaseModel):
    product_name: str
    price: int
    in_stock: bool = True

product_details = Product(product_name="Laptop", price="50000", in_stock=False)

print(product_details)
print(product_details.model_dump_json())