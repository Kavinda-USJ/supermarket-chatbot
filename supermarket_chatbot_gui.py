import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import nltk
import re
from datetime import datetime
from collections import defaultdict
import threading
import time

class SupermarketChatbotGUI:
    def __init__(self):
        """Initialize the GUI chatbot"""
        self.setup_nltk()
        self.product_database = self.load_product_database()
        self.current_shopping_list = []
        
        # Create main window
        self.root = tk.Tk()
        self.root.title("🛒 Supermarket Assistant Chatbot")
        self.root.geometry("800x700")
        self.root.configure(bg='#f0f0f0')
        
        # Configure styles
        self.setup_styles()
        
        # Create GUI elements
        self.create_widgets()
        
        # Add welcome message
        self.add_bot_message("Welcome! I can help you find shelf locations for your shopping items.\nJust tell me what you want to buy in natural language!")
        self.add_bot_message("Try saying: 'I want to buy apples, milk, and detergent'")
    
    def setup_nltk(self):
        """Download required NLTK data"""
        try:
            nltk.download('punkt', quiet=True)
            nltk.download('averaged_perceptron_tagger', quiet=True)
            nltk.download('stopwords', quiet=True)
            nltk.download('wordnet', quiet=True)
        except:
            print("Warning: Could not download NLTK data. Some features may not work.")
    
    def load_product_database(self):
        """Load the product-shelf mapping database"""
        return {
            # Fresh Produce - Shelf 1
            'apples': 1, 'apple': 1, 'bananas': 1, 'banana': 1, 'oranges': 1, 'orange': 1,
            'tomatoes': 1, 'tomato': 1, 'onions': 1, 'onion': 1, 'carrots': 1, 'carrot': 1,
            'potatoes': 1, 'potato': 1, 'lettuce': 1, 'spinach': 1,
            
            # Dairy Products - Shelf 2
            'milk': 2, 'cheese': 2, 'butter': 2, 'yogurt': 2, 'yoghurt': 2, 'eggs': 2, 'egg': 2,
            'cream': 2, 'curd': 2,
            
            # Beverages - Shelf 3
            'water': 3, 'juice': 3, 'soda': 3, 'coffee': 3, 'tea': 3, 'beer': 3, 'wine': 3,
            'cola': 3, 'pepsi': 3, 'coke': 3,
            
            # Snacks & Confectionery - Shelf 4
            'chips': 4, 'cookies': 4, 'chocolate': 4, 'candy': 4, 'biscuits': 4, 'crackers': 4,
            'nuts': 4, 'popcorn': 4,
            
            # Cleaning & Household - Shelf 5
            'detergent': 5, 'soap': 5, 'shampoo': 5, 'toothpaste': 5, 'tissues': 5,
            'toilet paper': 5, 'bleach': 5, 'dishwasher': 5,
            
            # Canned Goods - Shelf 6
            'beans': 6, 'soup': 6, 'tuna': 6, 'corn': 6, 'sauce': 6, 'paste': 6,
            
            # Bread & Bakery - Shelf 7
            'bread': 7, 'rolls': 7, 'bagels': 7, 'muffins': 7, 'cake': 7, 'pastry': 7,
            
            # Frozen Foods - Shelf 8
            'pizza': 8, 'ice cream': 8, 'frozen vegetables': 8, 'frozen chicken': 8,
            'frozen fish': 8, 'peas': 8,
            
            # Meat & Seafood - Shelf 9
            'chicken': 9, 'beef': 9, 'pork': 9, 'fish': 9, 'salmon': 9, 'shrimp': 9,
            
            # Grains & Cereals - Shelf 10
            'rice': 10, 'pasta': 10, 'cereal': 10, 'flour': 10, 'oats': 10, 'quinoa': 10
        }
    
    def setup_styles(self):
        """Configure GUI styles"""
        # Configure ttk styles
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure button styles
        style.configure('Send.TButton', 
                       background='#4CAF50', 
                       foreground='white',
                       borderwidth=0,
                       focuscolor='none')
        
        style.map('Send.TButton',
                 background=[('active', '#45a049')])
        
        style.configure('Action.TButton',
                       background='#2196F3',
                       foreground='white',
                       borderwidth=0,
                       focuscolor='none')
        
        style.map('Action.TButton',
                 background=[('active', '#1976D2')])
    
    def create_widgets(self):
        """Create GUI elements"""
        # Header frame
        header_frame = tk.Frame(self.root, bg='#4CAF50', height=60)
        header_frame.pack(fill='x', padx=0, pady=0)
        header_frame.pack_propagate(False)
        
        # Header label
        header_label = tk.Label(header_frame, 
                               text="🛒 Supermarket Assistant Chatbot",
                               bg='#4CAF50', fg='white',
                               font=('Arial', 16, 'bold'))
        header_label.pack(expand=True)
        
        # Main chat frame
        chat_frame = tk.Frame(self.root, bg='#f0f0f0')
        chat_frame.pack(fill='both', expand=True, padx=10, pady=(10, 0))
        
        # Chat display area
        self.chat_display = scrolledtext.ScrolledText(chat_frame,
                                                     wrap=tk.WORD,
                                                     width=70,
                                                     height=25,
                                                     bg='white',
                                                     fg='black',  
                                                     font=('Arial', 10),
                                                     state=tk.DISABLED,
                                                     borderwidth=1,
                                                     relief='solid')
        self.chat_display.pack(fill='both', expand=True, pady=(0, 10))
        
        # Configure text tags for different message types (added fg='black')
        self.chat_display.tag_configure('user', 
                                       background='#E3F2FD',
                                       foreground='black',
                                       relief='raised',
                                       borderwidth=1,
                                       justify='right',
                                       rmargin=20,
                                       font=('Arial', 10))
        
        self.chat_display.tag_configure('bot', 
                                       background='#F1F8E9',
                                       foreground='black',
                                       relief='raised',
                                       borderwidth=1,
                                       justify='left',
                                       lmargin1=20,
                                       font=('Arial', 10))
        
        self.chat_display.tag_configure('shelf_result',
                                       background='#E8F5E8',
                                       foreground='black',
                                       relief='raised',
                                       borderwidth=1,
                                       justify='left',
                                       lmargin1=30,
                                       font=('Arial', 10, 'bold'))
        
        self.chat_display.tag_configure('summary',
                                       background='#FFF3E0',
                                       foreground='black',
                                       relief='raised',
                                       borderwidth=1,
                                       justify='center',
                                       font=('Arial', 9))
        
        # Input frame
        input_frame = tk.Frame(self.root, bg='#f0f0f0')
        input_frame.pack(fill='x', padx=10, pady=(0, 10))
        
               # Input entry
        self.input_var = tk.StringVar()
        self.input_entry = tk.Entry(
            input_frame,
            textvariable=self.input_var,
            font=('Arial', 12),
            relief='solid',
            borderwidth=1,
            fg='black',          # text color
            bg='white',          # background color
            insertbackground='black'  # cursor color
        )
        self.input_entry.pack(side='left', fill='x', expand=True, padx=(0, 10))

        # Send button
        self.send_button = ttk.Button(input_frame,
                                     text="Send",
                                     style='Send.TButton',
                                     command=self.send_message)
        self.send_button.pack(side='right')
        
        # Bind Enter key to send message
        self.root.bind('<Return>', lambda event: self.send_message())
        
        # Action buttons frame
        action_frame = tk.Frame(self.root, bg='#f0f0f0')
        action_frame.pack(fill='x', padx=10, pady=(0, 10))
        
        # Action buttons
        ttk.Button(action_frame, text="📋 Show Products", 
                  style='Action.TButton',
                  command=self.show_products).pack(side='left', padx=(0, 5))
        
        ttk.Button(action_frame, text="💾 Save List",
                  style='Action.TButton', 
                  command=self.save_shopping_list).pack(side='left', padx=(0, 5))
        
        ttk.Button(action_frame, text="🗑️ Clear Chat",
                  style='Action.TButton',
                  command=self.clear_chat).pack(side='left', padx=(0, 5))
        
        ttk.Button(action_frame, text="❌ Exit",
                  command=self.root.quit).pack(side='right')
        
        # Focus on input
        self.input_entry.focus()
    
    def add_message(self, message, sender, tag=None):
        """Add a message to the chat display"""
        self.chat_display.config(state=tk.NORMAL)
        
        # Add timestamp
        timestamp = datetime.now().strftime("%H:%M")
        
        if sender == 'user':
            prefix = f"You ({timestamp}):\n"
            self.chat_display.insert(tk.END, prefix, 'user')
            self.chat_display.insert(tk.END, f"{message}\n\n", 'user')
        else:
            prefix = f"Assistant ({timestamp}):\n"
            self.chat_display.insert(tk.END, prefix, 'bot')
            if tag:
                self.chat_display.insert(tk.END, f"{message}\n\n", tag)
            else:
                self.chat_display.insert(tk.END, f"{message}\n\n", 'bot')
        
        self.chat_display.config(state=tk.DISABLED)
        self.chat_display.see(tk.END)
    
    def add_user_message(self, message):
        """Add user message to chat"""
        self.add_message(message, 'user')
    
    def add_bot_message(self, message, tag=None):
        """Add bot message to chat"""
        self.add_message(message, 'bot', tag)
    
    def send_message(self):
        """Handle sending a message"""
        message = self.input_var.get().strip()
        if not message:
            return
        
        # Add user message to chat
        self.add_user_message(message)
        
        # Clear input
        self.input_var.set("")
        
        # Show typing indicator
        self.show_typing()
        
        # Process message in a separate thread to avoid freezing GUI
        thread = threading.Thread(target=self.process_message, args=(message,))
        thread.daemon = True
        thread.start()
    
    def show_typing(self):
        """Show typing indicator"""
        self.add_bot_message("🤔 Thinking...", 'bot')
        self.root.update()
        time.sleep(0.5)  # Brief pause for realism
    
    def process_message(self, message):
        """Process user message and generate response"""
        # Remove typing indicator
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.delete("end-3l", "end-1l")
        self.chat_display.config(state=tk.DISABLED)
        
        # Handle special commands
        if message.lower() in ['help', 'show products']:
            self.show_products()
            return
        
        if message.lower() in ['clear', 'clear chat']:
            self.clear_chat()
            return
        
        # Extract items using NLP
        items = self.extract_items_nlp(message)
        
        if not items:
            self.add_bot_message("❌ Sorry, I couldn't find any items from our inventory in your request.\nTry clicking 'Show Products' to see available items or rephrase your request.")
            return
        
        # Process found items
        results = []
        for item in items:
            shelf = self.find_shelf_location(item)
            if shelf:
                results.append({
                    'item': item.capitalize(),
                    'shelf': shelf
                })
        
        if results:
            # Update current shopping list
            self.current_shopping_list = results
            
            # Show shelf locations
            self.add_bot_message("🔍 SHELF LOCATIONS FOUND:")
            
            shelf_text = ""
            for result in results:
                shelf_text += f"📦 {result['item']} → Shelf {result['shelf']}\n"
            
            self.add_bot_message(shelf_text.strip(), 'shelf_result')
            
            # Generate summary
            summary = self.generate_shopping_summary(results)
            self.add_bot_message(summary, 'summary')
            
        else:
            self.add_bot_message("❌ Sorry, I couldn't find any matching items in our inventory.")
    
    def extract_items_nlp(self, text):
        """Extract product items from user input using NLP techniques"""
        # Convert to lowercase for processing
        text = text.lower()
        
        # Remove common phrases and clean text
        cleaning_phrases = ['i want to buy', 'i need', 'i would like', 'can i get', 'give me', 'i want']
        for phrase in cleaning_phrases:
            text = text.replace(phrase, '')
        
        # Tokenize the text
        try:
            tokens = nltk.word_tokenize(text)
            
            # Remove stopwords and punctuation
            stopwords = set(nltk.corpus.stopwords.words('english'))
            tokens = [token for token in tokens if token.lower() not in stopwords and token.isalpha()]
            
            # POS tagging to identify nouns (likely to be products)
            pos_tags = nltk.pos_tag(tokens)
            
            # Extract nouns and potential product names
            potential_items = []
            for word, pos in pos_tags:
                if pos.startswith('NN') or pos.startswith('JJ'):
                    potential_items.append(word.lower())
            
        except:
            tokens = re.findall(r'\b[a-zA-Z]+\b', text.lower())
            potential_items = [token for token in tokens if len(token) > 2]
        
        # Match with known products
        found_items = []
        for item in potential_items:
            if item in self.product_database:
                found_items.append(item)
        
        # Also check for compound words
        text_clean = re.sub(r'[^\w\s]', ' ', text)
        for product in self.product_database.keys():
            if ' ' in product and product in text_clean:
                found_items.append(product)
        
        return list(set(found_items))
    
    def find_shelf_location(self, item):
        """Find the shelf location for a given item"""
        item_lower = item.lower()
        return self.product_database.get(item_lower, None)
    
    def generate_shopping_summary(self, results):
        """Generate a formatted shopping summary"""
        if not results:
            return "No items found."
        
        shelf_groups = defaultdict(list)
        for result in results:
            shelf_groups[result['shelf']].append(result['item'])
        
        summary = "📋 SHOPPING SUMMARY\n"
        summary += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        summary += "ITEMS BY SHELF LOCATION:\n"
        summary += "─" * 30 + "\n"
        
        shelf_names = {
            1: "Fresh Produce", 2: "Dairy Products", 3: "Beverages",
            4: "Snacks & Confectionery", 5: "Cleaning & Household",
            6: "Canned Goods", 7: "Bread & Bakery", 8: "Frozen Foods",
            9: "Meat & Seafood", 10: "Grains & Cereals"
        }
        
        for shelf in sorted(shelf_groups.keys()):
            items = ", ".join(shelf_groups[shelf])
            shelf_name = shelf_names.get(shelf, f"Shelf {shelf}")
            summary += f"🏷️ Shelf {shelf} ({shelf_name}):\n   {items}\n\n"
        
        return summary.strip()
    
    def show_products(self):
        """Display available products in a popup window"""
        popup = tk.Toplevel(self.root)
        popup.title("📋 Available Products")
        popup.geometry("600x500")
        popup.configure(bg='white')
        
        text_widget = scrolledtext.ScrolledText(popup, 
                                               wrap=tk.WORD,
                                               font=('Arial', 10),
                                               bg='white',
                                               fg='black')  
        text_widget.pack(fill='both', expand=True, padx=10, pady=10)
        
        shelf_products = defaultdict(list)
        for product, shelf in self.product_database.items():
            if ' ' not in product:
                shelf_products[shelf].append(product.capitalize())
        
        shelf_names = {
            1: "Fresh Produce", 2: "Dairy Products", 3: "Beverages",
            4: "Snacks & Confectionery", 5: "Cleaning & Household",
            6: "Canned Goods", 7: "Bread & Bakery", 8: "Frozen Foods",
            9: "Meat & Seafood", 10: "Grains & Cereals"
        }
        
        products_text = "📋 AVAILABLE PRODUCTS BY SHELF\n"
        products_text += "=" * 50 + "\n\n"
        
        for shelf in sorted(shelf_products.keys()):
            products = sorted(shelf_products[shelf])
            shelf_name = shelf_names.get(shelf, f"Shelf {shelf}")
            products_text += f"🏷️ Shelf {shelf} - {shelf_name}:\n"
            products_text += f"   {', '.join(products)}\n\n"
        
        text_widget.insert(tk.END, products_text)
        text_widget.config(state=tk.DISABLED)
        
        self.add_bot_message("📋 Check the popup window for all available products!\nYou can also try these examples:\n• 'I want apples, milk, and bread'\n• 'I need chicken, rice, and ice cream'\n• 'Can I get cookies and chips?'")
    
    def save_shopping_list(self):
        """Save the current shopping list to a file"""
        if not self.current_shopping_list:
            messagebox.showwarning("No List", "No shopping list to save! Please search for some items first.")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            title="Save Shopping List"
        )
        
        if filename:
            try:
                summary = self.generate_shopping_summary(self.current_shopping_list)
                
                file_content = "=" * 50 + "\n"
                file_content += "    SUPERMARKET SHOPPING GUIDE\n"
                file_content += "=" * 50 + "\n\n"
                file_content += summary.replace("📋 SHOPPING SUMMARY", "SHOPPING SUMMARY")
                file_content += "\n\n" + "=" * 50 + "\n"
                file_content += "Thank you for shopping with us!\n"
                file_content += "=" * 50 + "\n"
                
                with open(filename, 'w') as f:
                    f.write(file_content)
                
                self.add_bot_message(f"✅ Shopping list saved successfully to:\n{filename}")
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save file: {str(e)}")
    
    def clear_chat(self):
        """Clear the chat display"""
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.delete(1.0, tk.END)
        self.chat_display.config(state=tk.DISABLED)
        
        self.add_bot_message("Chat cleared! Ready to help you find your shopping items.")
        self.current_shopping_list = []
    
    def run(self):
        """Start the GUI application"""
        self.root.mainloop()


def main():
    """Main function to run the GUI chatbot"""
    app = SupermarketChatbotGUI()
    app.run()


if __name__ == "__main__":
    main()
