import re
def detect_intent(text:str) ->str:
    """
    Detect the user's shopping action.
    """
    text=text.lower().strip()
    remove_patterns=[
        r"\bremove\b",
        r"\bdelete\b",
        r"\btake off\b",
        r"\bdon't need\b"
    ]
    update_patterns=[
        r"\bchange\b",
        r"\bupdate\b",
        r"\bmodify\b",
        r"\bincrease\b",
        r"\bdecrease\b",
        r"\bset\b",
        r"\badd more\b"
    ]
    clear_patterns=[
        r"\bclear\b",
        r"\bempty\b",
        r"\bclear my shopping list\b",
        r"\bempty my shopping list\b"
    ]
    search_patterns=[
        r"\bfind\b",
        r"\bsearch\b",
        r"\blook for\b"
    ]
    add_patterns=[
        r"\badd\b",
        r"\bbuy\b",
        r"\bneed\b",
        r"\bwant to buy\b",
        r"\bget\b"
    ]
    for pattern in remove_patterns:
        if re.search(pattern,text):
            return "remove"
    for pattern in clear_patterns:
        if re.search(pattern,text):
            return "clear"
    for pattern in update_patterns:
        if re.search(pattern,text):
            return "update"
        
    for pattern in search_patterns:
        if re.search(pattern,text):
            return "search"
    for pattern in add_patterns:
        if re.search(pattern,text):
            return "add"
    return "unknown"
#Adding the new function 
def extract_quantity(text:str)->int:
    """
    Extract quantity from numeric or word-based expressions.
    """
    text=text.lower().strip()
    match=re.search(r"\b(\d+)\b",text)
    if match:
        return int(match.group(1))
    number_words={
        "zero":0,
        "one":1,
        "two":2,
        "three":3,
        "four":4,
        "five":5,
        "six":6,
        "seven":7,
        "eight":8,
        "nine":9,
        "ten":10
    }
    for word,number in number_words.items():
        if re.search(rf"\b{word}\b",text):
            return number
    return 1
#Adding the second function here
def extract_unit(text:str)->str:
    """
    Extract the unit associated with the product.
    """
    text=text.lower().strip()
    unit_patterns={
        "bottle":[
            "bottle",
            "bottles",
            "bootle"
        ],
        "packet":[
            "packet",
            "packets",
            "pack",
            "packs"
        ],
        "box":[
            "box",
            "boxes"
        ],
        "kg":[
            "kg",
            "kilogram",
            "kilograms"
        ],
        "gram":[
            "g",
            "gram",
            "grams"
        ],
        "liter":[
            "liter",
            "liters",
            "litres"
        ],
        "ml":[
            "ml",
            "milliliter",
            "milliliters",
            "millilitre",
            "millilitres"
        ],
        "dozen":[
            "dozen"
        ]
    }
    for normalized_unit, variations in unit_patterns.items():
        for variation in variations:
            if re.search(rf"\b{re.escape(variation)}\b",text):
                return normalized_unit
    return "items"
        
    
#Adding the items here
def extract_item(text:str)->str:
    """
    Extract the product name from the user's command.
    """
    text=text.lower().strip()
    #remove common command phrases
    patterns_to_remove=[
        r"\bi want to buy\b",
        r"\bi want\b",
        r"\bi need\b",
        r"\badd\b",
        r"\bbuy\b",
        r"\bget\b",
        r"\bplease\b",
        r"\bremove\b",
        r"\bdelete\b",
        r"\btake off\b",
        r"\bdon't need\b",
        r"\bchange\b",
        r"\bupdate\b",
        r"\bmodify\b",
        r"\bincrease\b",
        r"\bdecrease\b",
        r"\bfind\b",
        r"\bset\b",
        r"\bquantity\b",
        r"\bsearch for\b",
        r"\bsearch\b",
        r"\blook for\b"
    ]
    for pattern in patterns_to_remove:
        text=re.sub(pattern,"",text)
    #Remove quantity
    text=re.sub(r"\b\d+\b","",text)
    number_words=[
        "zero",
        "one",
        "two",
        "three",
        "four",
        "five",
        "six",
        "seven",
        "eight",
        "nine",
        "ten"
    ]
    for number_word in number_words:
        text=re.sub(rf"\b{number_word}\b","",text)
    #Remove units
    units=[
        "bottles",
        "bootle",
        "bottle",

        "packets",
        "packet",
        "packs",
        "pack",

        "boxes",
        "box",

        "kg",
        "kilograms",
        "kilogram",

        "gram",
        "grams",
        "g",

        "liters",
        "litres",
        "liter",
        "litre",

        "ml",
        "milliliters",
        "millilitres",
        "millilitre",

        "dozen"
    ]
    for unit in units:
        text=re.sub(rf"\b{re.escape(unit)}\b","",text)

    connecting_words = [
        r"\bof\b",
        r"\bfor\b",
        r"\bto\b",
        r"\bmy\b"
    ]

    for word in connecting_words:
        text = re.sub(word, "", text)


    # --------------------------------------------------------
    # Remove articles
    # --------------------------------------------------------

    text = re.sub(
        r"\b(a|an|the)\b",
        "",
        text
    )


    # --------------------------------------------------------
    # Remove quantity phrases used in natural speech
    # --------------------------------------------------------

    text = re.sub(
        r"\bone more\b",
        "",
        text
    )


    # --------------------------------------------------------
    # Clean extra spaces
    # --------------------------------------------------------

    text = re.sub(r"\s+", " ", text).strip()


    return text

#Combining four functions 
def parse_command(text:str)->str:
    """
    Convert a natural-language shopping command
    into a structured command.
    """
    intent=detect_intent(text)
    quantity=extract_quantity(text)
    unit=extract_unit(text)
    #Clear command does not need an item
    if intent=="clear":
        item=""
    else:
        item=extract_item(text)
    return{
        "action":intent,
        "item":item,
        "quantity":quantity,
        "unit":unit
    }
#Testing section
if __name__=="__main__":
    test_commands=[
        "Add milk",
        "Add 2 bottles of milk",
        "Buy five apples",
        "I need three packets of biscuits",
        "Add a bottle of shampoo",
        "Add a USB cable",
        "Remove milk",
        "Find organic apples",
        "Update shampoo",
        "Change shampoo quantity to 5",
        "Update shampoo to 3",
        "Set apples quantity to 10",
        "Clear my shopping list",
        "Add 2 boxes of cereal",
        "Buy 500 grams of sugar",
        "Add 2 kg rice",
        "I need two liters of milk",
        "Buy one packet of chips"
    ]
    for command in test_commands:
        result=parse_command(command)
        print("\nCommand:",command)
        print("Parsed Result:",result)
        