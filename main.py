from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from backend.nlp import parse_command
from backend.shopping_list import ShoppingListManager
from backend.categorizer import categorize_product


app= FastAPI(
    title="VoiceCart AI",
    description="Voice Command Shopping Assistant",
    version="1.0.0"
)
#Allow the frontend to communicate with FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)
#Create one shopping-list manager for the application
shopping_manager= ShoppingListManager()

class CommandRequest(BaseModel):
    text:str

@app.get("/")
def root():
    return{
        "message":"VoiceCart AI API is running",
        "status":"success"
    }
@app.get("/health")
def health():
    return {
        "status":"healthy"
    }
@app.post("/command")
def process_command(request:CommandRequest):
    #STEP 1: parse the user's comamnd
    result=parse_command(request.text)
    action=result["action"]
    item=result["item"]
    quantity=result["quantity"]
    unit=result["unit"]
    #STEP 2: Categorize the product
    category=categorize_product(item)

    #STEP 3: Handle Add command

    if action=="add":
        added_item=shopping_manager.add_item(
            item,
            quantity,
            unit,
            category
        )
        return{
            "message":"Item added successfully",
            "item":added_item,
            "category":category,
            "shopping_list":shopping_manager.get_items()
        }
    #STEP 4: handle remove command
    elif action=="remove":
        remove_result=shopping_manager.remove_item(item)
        return{
            "message":remove_result["message"],
            "shopping_list":shopping_manager.get_items()
        }
    #STEP 5:Handle Clear command
    elif action=="clear":
        clear_result=shopping_manager.clear_items()
        return{
            "message":clear_result["message"],
            "shopping_list":shopping_manager.get_items()
        }
    #STEP 6: Handles the update command
    elif action=="update":
        update_result=shopping_manager.update_item(
            item,quantity
        )
        return{
            "message":update_result["message"],
            "item":update_result.get("item"),
            "shopping_list":shopping_manager.get_items()
        }
    #STEP 7:Handle search command
    elif action=="search":
        search_result=shopping_manager.search_item(item)
        return{
            "message":search_result["message"],
            "success":search_result["success"],
            "search_item":search_result["item"],
            "shopping_list":shopping_manager.get_items()
            
        }
    
    #STEP 8: Unknown command
    else:
        return{
            "message":"I could not understand the command",
            "action":"unknown"
        }
@app.post("/voice-command")
def process_voice_command():
    from backend.speech import record_audio,speech_to_text
    print("\nVoice command received from frontend.")

    # Record audio from microphone
    audio = record_audio()

    # Convert speech to text
    text = speech_to_text(audio)

    print("Recognized command:", text)

    # Check if speech was detected
    if not text:
        return {
            "success": False,
            "message": "No speech detected.",
            "text": "",
            "shopping_list": shopping_manager.get_items()
        }

    # Send recognized text through existing command processor
    result = process_command(
        CommandRequest(text=text)
    )

    # Add recognized speech to response
    if isinstance(result, dict):
        result["recognized_text"] = text
        result["success"] = True

    return result   
