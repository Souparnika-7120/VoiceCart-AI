CATEGORIES={
    "groceries":[
        "rice","wheat","flour","sugar","salt",
        "dal","lentils","maggi","noodles","pasta","bread","milk","biscuits","cookies","cereal","oil","butter","cheese","curd","yogurt","tea","coffee","juice","water"
    ],
    "fruits_vegetables":[
        "apple","banana","orange","tomato","tomatoes",
        "potato","potatoes","onion","onions","carrot","carrots","cabbage",
        "spinach","beans","peas","cucumber"
    ],
    "personal_care":[
        "shampoo","soap","toothpaste",
        "toothbrush","face wash","facewash","conditioner","body wash",
        "moisturizer","cream","lotion","deodorant"
    ],
    "electronics":[
        "phone","charger","usb","cable",
        "earphones","headphones","mouse","keyboard","laptop",
        "power bank","battery","adapter"
    ],
    "stationery":[
        "pen","pencil","notebook","notebooks",
        "eraser","marker","markers","book","books","paper","stapler","highlighter"
    ]
}
def categorize_product(product_name:str) -> str:
    """
    Categorize a product based on its name.
    """

    product_name=product_name.lower().strip()
    for category,products in CATEGORIES.items():
        for product in products:
            if product in product_name:
                return category
    return "others"

#Testing it independently
if __name__=="__main__":
    test_products=[
        "Maggi",
        "shampoo",
        "USB cable",
        "notebook",
        "apple",
        "biscuits",
        "milk",
        "rice",
        "toothpaste",
        "charger",
        "something unknown"
    ]
    for product in test_products:
        category=categorize_product(product)
        print(f"{product} ->{category}")
        