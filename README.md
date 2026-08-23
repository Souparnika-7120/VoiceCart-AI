# VoiceCart AI

## Voice Command Shopping Assistant

VoiceCart AI is an intelligent shopping-list assistant that allows users to manage their shopping list using natural language text commands and voice commands.

The system processes user commands, identifies the requested action, extracts the product name, quantity, and unit, categorizes the product, and updates the shopping list accordingly.

The application provides a FastAPI backend, SQLite database, natural-language command processing, product categorization, speech-to-text integration, and a simple web-based frontend.

---

## Features

* Add products to the shopping list
* Remove products from the shopping list
* Update product quantities
* Search for products
* Clear the complete shopping list
* Extract quantities and units from natural-language commands
* Automatically categorize products
* Store shopping-list information using SQLite
* Voice-based shopping-list commands
* Display recognized voice commands
* Web-based shopping-list interface
* REST API using FastAPI

---

## Technology Stack

### Backend

* Python
* FastAPI
* Uvicorn
* Pydantic
* SQLite
* Natural Language Processing
* Faster-Whisper
* SoundDevice

### Frontend

* HTML
* CSS
* JavaScript

---

## System Architecture

```text
                    User
                     |
              Text / Voice Command
                     |
                     v
              Web Frontend
                     |
                     v
             FastAPI Backend
                     |
          +----------+----------+
          |                     |
          v                     v
     Speech-to-Text        NLP Processing
          |                     |
          |              +------+------+
          |              |             |
          |           Intent       Quantity
          |          Detection     Extraction
          |              |             |
          +--------------+-------------+
                         |
                         v
                Product Categorizer
                         |
                         v
                Shopping List Manager
                         |
                         v
                    SQLite DB
                         |
                         v
                  Updated Shopping
                       List
```

---

## Project Structure

```text
VoiceCart-AI/
│
├── backend/
│   ├── categorizer.py
│   ├── database.py
│   ├── main.py
│   ├── nlp.py
│   ├── shopping_list.py
│   ├── speech.py
│   └── test_microphone.py
│
├── frontend/
│   ├── index.html
│   ├── script.js
│   └── style.css
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Description of Components

### `main.py`

The main FastAPI application. It handles API requests and connects the NLP, categorization, shopping-list, and voice-processing modules.

### `nlp.py`

Processes natural-language commands and extracts the user's intent, product name, quantity, and unit.

### `categorizer.py`

Automatically categorizes products into predefined shopping categories.

### `shopping_list.py`

Handles shopping-list operations such as adding, removing, updating, searching, and clearing items.

### `database.py`

Handles SQLite database operations and stores shopping-list information.

### `speech.py`

Handles microphone input and converts spoken commands into text using the speech-to-text system.

### Frontend

The `frontend` folder contains the web interface.

* `index.html` — Provides the shopping-list user interface.
* `script.js` — Handles frontend interactions and communication with the FastAPI backend.
* `style.css` — Provides the styling and layout of the application.

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Souparnika-7120/VoiceCart-AI.git
```

### 2. Open the Project Directory

```bash
cd VoiceCart-AI
```

### 3. Create a Virtual Environment

For Windows:

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

Start the FastAPI backend from the project root:

```bash
uvicorn backend.main:app --reload
```

The backend will run at:

```text
http://127.0.0.1:8000
```

---

## API Documentation

FastAPI provides interactive API documentation at:

```text
http://127.0.0.1:8000/docs
```

### Available Endpoints

| Method | Endpoint         | Description                       |
| ------ | ---------------- | --------------------------------- |
| GET    | `/`              | Checks whether the API is running |
| GET    | `/health`        | Checks API health                 |
| POST   | `/command`       | Processes text-based commands     |
| POST   | `/voice-command` | Processes voice commands          |

---

## Example Commands

### Add an Item

```text
Add 2 packets of biscuits
```

### Remove an Item

```text
Remove biscuits
```

### Update Quantity

```text
Update milk to 3 bottles
```

### Search for an Item

```text
Search milk
```

### Clear the Shopping List

```text
Clear shopping list
```

---

## Voice Command Workflow

VoiceCart AI supports voice-based shopping commands.

The voice-processing workflow is:

```text
Voice Input
     ↓
Audio Recording
     ↓
Speech-to-Text
     ↓
Natural Language Processing
     ↓
Intent Detection
     ↓
Product and Quantity Extraction
     ↓
Product Categorization
     ↓
Shopping List Update
     ↓
Frontend Display
```

---

## Testing

The application was tested for:

* Adding shopping-list items
* Removing shopping-list items
* Updating item quantities
* Searching for items
* Clearing the shopping list
* Product categorization
* Text command processing
* Voice command integration
* Frontend and backend communication
* FastAPI API functionality

### Example

**Command:**

```text
Add 2 packets of biscuits
```

**Result:**

```text
Item added successfully

Item: biscuits
Quantity: 2 packets
Category: groceries
```

---

## Error Handling

The application handles:

* Invalid or unsupported commands
* Missing speech input
* Invalid quantities
* API connection errors
* Items that are not present in the shopping list

---

## Future Enhancements

Possible future improvements include:

* User authentication
* Multiple shopping lists
* Improved product categorization
* Support for additional languages
* Cloud database integration
* Mobile application
* Personalized shopping recommendations
* Integration with online grocery platforms

---

## Project Status

**Completed and Tested**

VoiceCart AI successfully supports text-based and voice-based shopping-list management through a FastAPI backend and web frontend.

---

## Author

**S Souparnika**

B.Tech – Electronics and Communication Engineering (AI & Cybernetics)

VIT Bhopal University
