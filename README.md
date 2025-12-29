# 🛒 Supermarket Assistant Chatbot


A Python-based intelligent chatbot that helps supermarket customers find shelf locations for their shopping items using Natural Language Processing techniques.

---

## 🎯 Project Overview

This chatbot application can be used on a desktop or placed at supermarket entrances to assist customers in locating products. Users can input their shopping lists in natural language, and the system extracts item names using NLP techniques and provides corresponding shelf numbers.

---

## 🚀 Features

- **Natural Language Understanding**: Uses NLTK to process customer requests
- **Product Recognition**: Extracts product names from natural language input
- **Shelf Location Mapping**: Maps products to predefined shelf locations
- **Interactive GUI**: Chat-based interface built with Tkinter
- **Shopping List Saving**: Export shopping lists as text files
- **Clear Chat Functionality**: Reset chat history for a new session
- **Realistic Interaction**: Typing indicator for chatbot responses

---

## 🛠 Technical Stack

- **Language**: Python 3.8+
- **GUI**: Tkinter
- **NLP Library**: NLTK
- **Data Storage**: In-memory product database (dictionary)
- **File Handling**: Standard Python file I/O

---

## 📦 Installation & Setup

### Prerequisites

- Python 3.8 or higher
- Pip package manager
- Internet connection (for NLTK downloads)

### Quick Start

1. **Download the project files**

supermarket-chatbot/
├── supermarket_chatbot_gui.py
└── README.md


2. **Install dependencies**

```bash
pip install nltk

###Run the chatbot

python3 supermarket_chatbot_gui.py


Basic Usage
Start the Application
The Tkinter GUI window opens with a welcome message.
Input Your Shopping List
Type your items in natural language.
Example inputs:
"I need apples, milk, and bread"
"Where can I find tomatoes and cheese?"
"I want to buy eggs, rice, and shampoo"
View Results
Shelf locations for each item are displayed in the chat window.
Items are grouped and summarized by shelf.
Save Shopping List
Click 💾 Save List to export the shopping list as a .txt file.
Other Actions
📋 Show Products: View all products in the database.
🗑️ Clear Chat: Reset the conversation.
❌ Exit: Close the application.

🗃 Product Database
The system recognizes 50+ products across 10 shelf categories:
Shelf 1: Fresh Produce (apples, bananas, tomatoes, onions, carrots, potatoes, lettuce, spinach)
Shelf 2: Dairy Products (milk, cheese, butter, yogurt, eggs, cream, curd)
Shelf 3: Beverages (water, juice, soda, coffee, tea, beer, wine, cola)
Shelf 4: Snacks & Confectionery (chips, cookies, chocolate, candy, biscuits, crackers, nuts, popcorn)
Shelf 5: Cleaning & Household (detergent, soap, shampoo, toothpaste, tissues, toilet paper, bleach, dishwasher)
Shelf 6: Canned Goods (beans, soup, tuna, corn, sauce, paste)
Shelf 7: Bread & Bakery (bread, rolls, bagels, muffins, cake, pastry)
Shelf 8: Frozen Foods (pizza, ice cream, frozen vegetables, frozen chicken, frozen fish, peas)
Shelf 9: Meat & Seafood (chicken, beef, pork, fish, salmon, shrimp)
Shelf 10: Grains & Cereals (rice, pasta, cereal, flour, oats, quinoa)

### NLP Implementation

Techniques Used
Tokenization: Breaking input text into individual words
POS Tagging: Identifying nouns/adjectives likely to be product names
Stop Word Removal: Filtering out common words like "I", "need", "and"
Text Normalization: Converting to lowercase and cleaning punctuation
Compound Word Detection: Recognizes products like "ice cream"

###NLP Pipeline

User Input → Tokenization → POS Tagging → Stopword Removal → Product Matching → Shelf Lookup → Response Generation

### User Interface

Features
Clean, Modern Design: Color-coded chat messages for user and bot
Chat Interface: Conversational interaction style
Popup Windows: View all products
Real-time Processing: Threaded responses to avoid GUI freeze
Visual Feedback: Typing indicator for realism

Accessibility
Keyboard navigation supported
Clear typography and color contrast
Scrollable chat area

### File Structure
supermarket-chatbot/
├── supermarket_chatbot_gui.py    # Main Python chatbot script
└── README.md                     # This documentation

### Testing
Manual Testing Scenarios
Basic Product Search
Input: "apples and milk"
Expected: Shelf locations displayed correctly
Natural Language Variations
Input variations like "I want...", "I need...", "Can I get..."
All should produce correct shelf outputs
Multiple Items
Test with 2-10 items in one request
Verify correct mapping for all items
Unknown Items
Input items not in database
Chatbot should indicate "not found"
Save Shopping List
Export and check contents of .txt file

### Troubleshooting
Common Issues
NLTK Data Missing
Ensure NLTK datasets are downloaded (see Installation)
Products Not Recognized
Verify product exists in database
Use simpler or correctly spelled input

### Developer

Developer: H.M.K.V. Herath (22/ENG/049)
Assignment: CO3251 Natural Language Processing - Assignment 2
Topic: Supermarket Assistant Chatbot using Python Tkinter
Technology: Python 3, Tkinter, NLTK

 



