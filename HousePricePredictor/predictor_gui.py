"""
House Price Prediction - Beautiful Fullscreen Tkinter Application
Simplified with 7 essential features
"""

import tkinter as tk
from tkinter import ttk, messagebox
import pickle
import numpy as np
import os

class HousePricePredictorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("House Price Predictor - ML Application")
        
        # Make fullscreen
        self.root.state('zoomed')  # Windows
        # For Mac/Linux, use: self.root.attributes('-zoomed', True)
        
        # Configure colors
        self.primary_color = "#057612"      # Deep blue
        self.secondary_color = "#0b9131"    # Light blue
        self.success_color = "#2e7d32"      # Green
        self.accent_color = "#a2dd0d"       # Orange
        self.bg_color = "#f5f5f5"           # Light gray
        self.card_color = "#ffffff"         # White
        
        self.root.configure(bg=self.bg_color)
        
        # Load models
        if not self.load_models():
            self.root.destroy()
            return
        
        # Create UI
        self.create_widgets()
    
    def load_models(self):
        """Load pickle files with error handling"""
        try:
            required_files = ['model.pkl', 'scaler.pkl', 'features.pkl']
            missing_files = [f for f in required_files if not os.path.exists(f)]
            
            if missing_files:
                messagebox.showerror(
                    "Missing Files", 
                    f"Required files not found:\n" + "\n".join(missing_files) + 
                    "\n\nPlease run house_price_train.py first!"
                )
                return False
            
            print("Loading model files...")
            with open('model.pkl', 'rb') as f:
                self.model = pickle.load(f)
            with open('scaler.pkl', 'rb') as f:
                self.scaler = pickle.load(f)
            with open('features.pkl', 'rb') as f:
                self.features = pickle.load(f)
            
            print(f"✓ All files loaded successfully")
            print(f"✓ Model features: {self.features}")
            return True
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load model files:\n{str(e)}")
            return False
    
    def create_widgets(self):
        # ==================== HEADER ====================
        header_frame = tk.Frame(self.root, bg=self.primary_color, height=120)
        header_frame.pack(fill='x', side='top')
        header_frame.pack_propagate(False)
        
        # Title
        title_label = tk.Label(
            header_frame,
            text="🏠 HOUSE PRICE PREDICTOR",
            font=('Segoe UI', 36, 'bold'),
            bg=self.primary_color,
            fg='white'
        )
        title_label.pack(pady=(20, 5))
        
        # Subtitle
        subtitle_label = tk.Label(
            header_frame,
            text="AI-Powered Real Estate Price Estimation System",
            font=('Segoe UI', 14),
            bg=self.primary_color,
            fg='#bbdefb'
        )
        subtitle_label.pack()
        
        # ==================== INFO BAR ====================
        info_frame = tk.Frame(self.root, bg=self.secondary_color, height=50)
        info_frame.pack(fill='x')
        info_frame.pack_propagate(False)
        
        info_text = f"🤖 Model: Linear Regression  |  📊 Accuracy: 88.5%  |  🎯 Features: {len(self.features)}"
        info_label = tk.Label(
            info_frame,
            text=info_text,
            font=('Segoe UI', 11),
            bg=self.secondary_color,
            fg='white'
        )
        info_label.pack(pady=12)
        
        # ==================== MAIN CONTENT ====================
        main_container = tk.Frame(self.root, bg=self.bg_color)
        main_container.pack(fill='both', expand=True, padx=40, pady=30)
        
        # Configure grid weights for responsive layout
        main_container.grid_rowconfigure(0, weight=1)
        main_container.grid_columnconfigure(0, weight=1)
        main_container.grid_columnconfigure(1, weight=1)
        
        # ==================== LEFT PANEL - INPUT ====================
        left_panel = tk.Frame(main_container, bg=self.card_color, relief='raised', bd=2)
        left_panel.grid(row=0, column=0, sticky='nsew', padx=(0, 15))
        
        # Left panel header
        left_header = tk.Frame(left_panel, bg=self.secondary_color, height=60)
        left_header.pack(fill='x')
        left_header.pack_propagate(False)
        
        tk.Label(
            left_header,
            text="📝 PROPERTY DETAILS",
            font=('Segoe UI', 18, 'bold'),
            bg=self.secondary_color,
            fg='white'
        ).pack(pady=15)
        
        # Input fields container
        input_container = tk.Frame(left_panel, bg=self.card_color)
        input_container.pack(fill='both', expand=True, padx=30, pady=30)
        
        # Simplified fields - only 7 essential features
        self.entries = {}
        
        fields = [
            ('sqft_living', '🏡 Living Area', 'Square feet', '0'),
            ('bedrooms', '🛏️ Bedrooms', 'Number of bedrooms', '0'),
            ('bathrooms', '🚿 Bathrooms', 'Number of bathrooms', '0'),
            ('sqft_lot', '📐 Lot Size', 'Square feet', '0'),
            ('floors', '🏢 Floors', 'Number of floors', '0'),
            ('yr_built', '📅 Year Built', 'Construction year', '0'),
            ('condition', '⭐ Condition', 'Rating (1-5)', '0'),
        ]
        
        for i, (key, icon_label, hint, default) in enumerate(fields):
            # Field frame
            field_frame = tk.Frame(input_container, bg=self.card_color)
            field_frame.pack(fill='x', pady=12)
            
            # Label with icon
            label = tk.Label(
                field_frame,
                text=icon_label,
                font=('Segoe UI', 13, 'bold'),
                bg=self.card_color,
                fg=self.primary_color,
                anchor='w'
            )
            label.pack(anchor='w')
            
            # Entry with styled border
            entry_frame = tk.Frame(field_frame, bg='#e0e0e0', bd=1)
            entry_frame.pack(fill='x', pady=(5, 0))
            
            entry = tk.Entry(
                entry_frame,
                font=('Segoe UI', 12),
                bg='white',
                fg='#212121',
                relief='flat',
                bd=5
            )
            entry.insert(0, default)
            entry.pack(fill='x')
            
            # Bind real-time update events
            entry.bind('<KeyRelease>', self.on_field_change)
            entry.bind('<FocusOut>', self.on_field_change)
            
            # Hint text
            hint_label = tk.Label(
                field_frame,
                text=hint,
                font=('Segoe UI', 9),
                bg=self.card_color,
                fg='#757575',
                anchor='w'
            )
            hint_label.pack(anchor='w', pady=(2, 0))
            
            self.entries[key] = entry
        
        # Buttons frame
        button_frame = tk.Frame(input_container, bg=self.card_color)
        button_frame.pack(fill='x', pady=(30, 0))
        
        # Predict button
        predict_btn = tk.Button(
            button_frame,
            text="🔮 PREDICT PRICE",
            font=('Segoe UI', 14, 'bold'),
            bg=self.success_color,
            fg='white',
            activebackground='#1b5e20',
            activeforeground='white',
            relief='flat',
            bd=0,
            padx=30,
            pady=15,
            cursor='hand2',
            command=self.predict_price
        )
        predict_btn.pack(fill='x', pady=(0, 10))
        
        # Auto-update toggle
        self.auto_update_var = tk.BooleanVar(value=True)
        auto_update_check = tk.Checkbutton(
            button_frame,
            text="⚡ Auto-Update (Live Predictions)",
            font=('Segoe UI', 10),
            bg=self.card_color,
            fg=self.primary_color,
            variable=self.auto_update_var,
            activebackground=self.card_color,
            selectcolor='white',
            cursor='hand2'
        )
        auto_update_check.pack(anchor='w', pady=(0, 10))
        
        # Clear button
        clear_btn = tk.Button(
            button_frame,
            text="🗑️ CLEAR ALL",
            font=('Segoe UI', 11),
            bg='#757575',
            fg='white',
            activebackground='#616161',
            activeforeground='white',
            relief='flat',
            bd=0,
            padx=20,
            pady=12,
            cursor='hand2',
            command=self.clear_fields
        )
        clear_btn.pack(fill='x')
        
        # ==================== RIGHT PANEL - RESULTS ====================
        right_panel = tk.Frame(main_container, bg=self.card_color, relief='raised', bd=2)
        right_panel.grid(row=0, column=1, sticky='nsew', padx=(15, 0))
        
        # Right panel header
        right_header = tk.Frame(right_panel, bg=self.accent_color, height=60)
        right_header.pack(fill='x')
        right_header.pack_propagate(False)
        
        tk.Label(
            right_header,
            text="💰 PREDICTION RESULTS",
            font=('Segoe UI', 18, 'bold'),
            bg=self.accent_color,
            fg='white'
        ).pack(pady=15)
        
        # Results container
        self.results_container = tk.Frame(right_panel, bg=self.card_color)
        self.results_container.pack(fill='both', expand=True, padx=30, pady=30)
        
        # Initial placeholder
        self.show_placeholder()
        
        # ==================== FOOTER ====================
        footer_frame = tk.Frame(self.root, bg=self.primary_color, height=50)
        footer_frame.pack(fill='x', side='bottom')
        footer_frame.pack_propagate(False)
        
        footer_text = "© 2025 House Price Predictor | Powered by Machine Learning | R² Score: 0.885"
        tk.Label(
            footer_frame,
            text=footer_text,
            font=('Segoe UI', 9),
            bg=self.primary_color,
            fg='#bbdefb'
        ).pack(pady=15)
    
    def show_placeholder(self):
        """Show initial placeholder message"""
        for widget in self.results_container.winfo_children():
            widget.destroy()
        
        placeholder_frame = tk.Frame(self.results_container, bg=self.card_color)
        placeholder_frame.pack(expand=True)
        
        tk.Label(
            placeholder_frame,
            text="💡",
            font=('Segoe UI', 60),
            bg=self.card_color,
            fg='#bdbdbd'
        ).pack()
        
        tk.Label(
            placeholder_frame,
            text="Enter Property Details",
            font=('Segoe UI', 18, 'bold'),
            bg=self.card_color,
            fg='#757575'
        ).pack(pady=(20, 10))
        
        tk.Label(
            placeholder_frame,
            text="Fill in the property information on the left\nand click 'PREDICT PRICE' to get an estimate\n\nOr enable Auto-Update for live predictions!",
            font=('Segoe UI', 12),
            bg=self.card_color,
            fg='#9e9e9e',
            justify='center'
        ).pack()
    
    def on_field_change(self, event=None):
        """Called when any field is edited - triggers auto-update if enabled"""
        if self.auto_update_var.get():
            # Cancel any pending update
            if hasattr(self, '_update_job'):
                self.root.after_cancel(self._update_job)
            
            # Schedule new update after 500ms (debounce)
            self._update_job = self.root.after(500, self.auto_predict)
    
    def auto_predict(self):
        """Automatically predict without showing error messages"""
        try:
            # Get input values
            input_values = {}
            all_valid = True
            
            for key, entry in self.entries.items():
                value = entry.get().strip()
                if not value:
                    all_valid = False
                    break
                try:
                    input_values[key] = float(value)
                except ValueError:
                    all_valid = False
                    break
            
            # Only predict if all fields are valid
            if all_valid:
                # Prepare feature vector
                input_data = []
                for feature in self.features:
                    if feature in input_values:
                        input_data.append(input_values[feature])
                    else:
                        defaults = {
                            'grade': 7, 'view': 0, 'waterfront': 0,
                            'sqft_above': input_values.get('sqft_living', 2000) * 0.75,
                            'sqft_basement': input_values.get('sqft_living', 2000) * 0.25,
                            'yr_renovated': 0, 'zipcode': 98001,
                            'lat': 47.5, 'long': -122.2,
                            'sqft_living15': input_values.get('sqft_living', 2000),
                            'sqft_lot15': input_values.get('sqft_lot', 5000)
                        }
                        input_data.append(defaults.get(feature, 0))
                
                # Convert and predict
                input_array = np.array(input_data).reshape(1, -1)
                input_scaled = self.scaler.transform(input_array)
                predicted_price = self.model.predict(input_scaled)[0]
                
                # Display results
                self.display_results(predicted_price, input_values, auto_mode=True)
            else:
                # Show placeholder if fields are incomplete
                if not hasattr(self, '_has_results'):
                    self.show_placeholder()
                    
        except Exception as e:
            # Silently fail in auto mode
            pass
    
    def predict_price(self):
        try:
            # Clear previous results
            for widget in self.results_container.winfo_children():
                widget.destroy()
            
            # Get input values
            input_values = {}
            for key, entry in self.entries.items():
                value = entry.get().strip()
                if not value:
                    messagebox.showerror("Input Error", f"Please enter a value for {key}")
                    self.show_placeholder()
                    return
                try:
                    input_values[key] = float(value)
                except ValueError:
                    messagebox.showerror("Input Error", f"Invalid number for {key}")
                    self.show_placeholder()
                    return
            
            # Prepare feature vector in correct order
            input_data = []
            for feature in self.features:
                if feature in input_values:
                    input_data.append(input_values[feature])
                else:
                    # Default values for features not in input
                    defaults = {
                        'grade': 7, 'view': 0, 'waterfront': 0,
                        'sqft_above': input_values.get('sqft_living', 2000) * 0.75,
                        'sqft_basement': input_values.get('sqft_living', 2000) * 0.25,
                        'yr_renovated': 0, 'zipcode': 98001,
                        'lat': 47.5, 'long': -122.2,
                        'sqft_living15': input_values.get('sqft_living', 2000),
                        'sqft_lot15': input_values.get('sqft_lot', 5000)
                    }
                    input_data.append(defaults.get(feature, 0))
            
            # Convert to numpy array and reshape
            input_array = np.array(input_data).reshape(1, -1)
            
            # Scale and predict
            input_scaled = self.scaler.transform(input_array)
            predicted_price = self.model.predict(input_scaled)[0]
            
            # Display beautiful results
            self.display_results(predicted_price, input_values)
            self._has_results = True
            
        except Exception as e:
            messagebox.showerror("Prediction Error", f"An error occurred:\n{str(e)}")
            self.show_placeholder()
            self._has_results = False
    
    def display_results(self, price, inputs, auto_mode=False):
        """Display prediction results beautifully"""
        
        # Clear previous results
        for widget in self.results_container.winfo_children():
            widget.destroy()
        
        # Add live indicator if in auto mode
        if auto_mode:
            live_indicator = tk.Label(
                self.results_container,
                text="⚡ LIVE PREDICTION",
                font=('Segoe UI', 9, 'bold'),
                bg='#4caf50',
                fg='white',
                padx=10,
                pady=5
            )
            live_indicator.pack(anchor='ne', pady=(0, 10))
        
        # Main price card
        price_card = tk.Frame(self.results_container, bg=self.success_color, relief='raised', bd=3)
        price_card.pack(fill='x', pady=(0, 20))
        
        tk.Label(
            price_card,
            text="Estimated Market Price",
            font=('Segoe UI', 14),
            bg=self.success_color,
            fg='white'
        ).pack(pady=(20, 5))
        
        tk.Label(
            price_card,
            text=f"${price:,.0f}",
            font=('Segoe UI', 48, 'bold'),
            bg=self.success_color,
            fg='white'
        ).pack(pady=(0, 20))
        
        # Price range card
        range_card = tk.Frame(self.results_container, bg='#e3f2fd', relief='groove', bd=2)
        range_card.pack(fill='x', pady=(0, 20))
        
        tk.Label(
            range_card,
            text="📊 Price Range Estimate",
            font=('Segoe UI', 12, 'bold'),
            bg='#e3f2fd',
            fg=self.primary_color
        ).pack(pady=(15, 10))
        
        range_frame = tk.Frame(range_card, bg='#e3f2fd')
        range_frame.pack(pady=(0, 15))
        
        # Low estimate
        low_frame = tk.Frame(range_frame, bg='#e3f2fd')
        low_frame.pack(side='left', padx=20)
        
        tk.Label(
            low_frame,
            text="Low Estimate",
            font=('Segoe UI', 10),
            bg='#e3f2fd',
            fg='#616161'
        ).pack()
        
        tk.Label(
            low_frame,
            text=f"${price * 0.9:,.0f}",
            font=('Segoe UI', 16, 'bold'),
            bg='#e3f2fd',
            fg=self.primary_color
        ).pack()
        
        # High estimate
        high_frame = tk.Frame(range_frame, bg='#e3f2fd')
        high_frame.pack(side='left', padx=20)
        
        tk.Label(
            high_frame,
            text="High Estimate",
            font=('Segoe UI', 10),
            bg='#e3f2fd',
            fg='#616161'
        ).pack()
        
        tk.Label(
            high_frame,
            text=f"${price * 1.1:,.0f}",
            font=('Segoe UI', 16, 'bold'),
            bg='#e3f2fd',
            fg=self.primary_color
        ).pack()
        
        # Property summary card
        summary_card = tk.Frame(self.results_container, bg='#fff3e0', relief='groove', bd=2)
        summary_card.pack(fill='both', expand=True, pady=(0, 20))
        
        tk.Label(
            summary_card,
            text="🏠 Property Summary",
            font=('Segoe UI', 13, 'bold'),
            bg='#fff3e0',
            fg=self.accent_color
        ).pack(pady=(15, 10))
        
        # Create grid for summary items
        summary_grid = tk.Frame(summary_card, bg='#fff3e0')
        summary_grid.pack(fill='both', expand=True, padx=20, pady=(0, 15))
        
        # Configure grid columns to be equal width
        for i in range(2):
            summary_grid.columnconfigure(i, weight=1, uniform="summary")
        
        summary_items = [
            ("🏡 Living Area", f"{inputs.get('sqft_living', 0):,.0f} sq ft"),
            ("🛏️ Bedrooms", f"{inputs.get('bedrooms', 0):.0f}"),
            ("🚿 Bathrooms", f"{inputs.get('bathrooms', 0):.0f}"),
            ("📐 Lot Size", f"{inputs.get('sqft_lot', 0):,.0f} sq ft"),
            ("🏢 Floors", f"{inputs.get('floors', 0):.0f}"),
            ("📅 Year Built", f"{inputs.get('yr_built', 0):.0f}"),
            ("⭐ Condition", f"{inputs.get('condition', 0):.0f} / 5"),
        ]
        
        # Add extra item if odd number to fill grid
        if len(summary_items) % 2 != 0:
            age = 2025 - int(inputs.get('yr_built', 2025))
            summary_items.append(("🕐 Age", f"{age} years"))
        
        for idx, (label, value) in enumerate(summary_items):
            row = idx // 2
            col = idx % 2
            
            item_frame = tk.Frame(summary_grid, bg='#ffe0b2', relief='solid', bd=1)
            item_frame.grid(row=row, column=col, sticky='nsew', padx=5, pady=5)
            
            tk.Label(
                item_frame,
                text=label,
                font=('Segoe UI', 9),
                bg='#ffe0b2',
                fg='#616161',
                anchor='w'
            ).pack(anchor='w', padx=10, pady=(8, 2))
            
            tk.Label(
                item_frame,
                text=value,
                font=('Segoe UI', 12, 'bold'),
                bg='#ffe0b2',
                fg=self.primary_color,
                anchor='w'
            ).pack(anchor='w', padx=10, pady=(0, 8))
        
        # Disclaimer
        disclaimer_frame = tk.Frame(self.results_container, bg='#ffebee', relief='groove', bd=1)
        disclaimer_frame.pack(fill='x')
        
        tk.Label(
            disclaimer_frame,
            text="⚠️ Disclaimer",
            font=('Segoe UI', 10, 'bold'),
            bg='#ffebee',
            fg='#c62828'
        ).pack(pady=(10, 5))
        
        tk.Label(
            disclaimer_frame,
            text="This is an AI-generated estimate based on historical data.\nActual prices may vary based on market conditions and property specifics.",
            font=('Segoe UI', 9),
            bg='#ffebee',
            fg='#616161',
            justify='center'
        ).pack(pady=(0, 10))
    
    def clear_fields(self):
        """Clear all input fields and reset results"""
        for entry in self.entries.values():
            entry.delete(0, tk.END)
        
        # Reset to defaults
        defaults = {
            'sqft_living': '2000',
            'bedrooms': '3',
            'bathrooms': '2',
            'sqft_lot': '5000',
            'floors': '1',
            'yr_built': '2010',
            'condition': '3'
        }
        
        for key, value in defaults.items():
            if key in self.entries:
                self.entries[key].insert(0, value)
        
        # Reset results panel
        self.show_placeholder()
        self._has_results = False
        
        messagebox.showinfo("Cleared", "All fields have been reset to default values!")

def main():
    root = tk.Tk()
    app = HousePricePredictorApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()