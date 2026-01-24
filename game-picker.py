import tkinter as tk
from tkinter import messagebox, ttk
import requests
import random
import re

class SteamGamePicker:
    def __init__(self, root):
        self.root = root
        self.root.title("Steam Game Picker")
        self.root.geometry("500x400")
        self.root.resizable(False, False)
        
        self.games = []
        self.current_game = None
        
        self.setup_ui()
    
    def setup_ui(self):
        # Title
        title_label = tk.Label(self.root, text="Steam Game Picker", 
                              font=("Arial", 20, "bold"), pady=20)
        title_label.pack()
        
        # Input frame
        input_frame = tk.Frame(self.root)
        input_frame.pack(pady=10, padx=20, fill="x")
        
        tk.Label(input_frame, text="Steam ID or Profile URL:", 
                font=("Arial", 10)).pack(anchor="w")
        
        self.steam_input = tk.Entry(input_frame, font=("Arial", 10))
        self.steam_input.pack(fill="x", pady=5)
        
        tk.Label(input_frame, text="Enter your Steam ID (e.g., 76561198012345678)\n or profile URL", 
                font=("Arial", 8), fg="gray").pack(anchor="w")
        
        # Load button
        self.load_btn = tk.Button(self.root, text="Load Games", 
                                 command=self.load_games,
                                 font=("Arial", 12), bg="#4CAF50", 
                                 fg="white", padx=20, pady=5)
        self.load_btn.pack(pady=10)
        
        # Game display frame
        self.game_frame = tk.Frame(self.root, bg="#f0f0f0", 
                                   relief="solid", borderwidth=2)
        self.game_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        self.game_label = tk.Label(self.game_frame, text="Load your library first!", 
                                  font=("Arial", 16, "bold"), 
                                  bg="#f0f0f0", wraplength=450)
        self.game_label.pack(expand=True)
        
        # Button frame
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)
        
        self.random_btn = tk.Button(button_frame, text="Pick Random Game", 
                                   command=self.pick_random_game,
                                   font=("Arial", 12), bg="#2196F3", 
                                   fg="white", padx=15, pady=5, state="disabled")
        self.random_btn.pack(side="left", padx=5)
        
        self.exit_btn = tk.Button(button_frame, text="Exit", 
                                 command=self.root.quit,
                                 font=("Arial", 12), bg="#f44336", 
                                 fg="white", padx=15, pady=5)
        self.exit_btn.pack(side="left", padx=5)
    
    def extract_steam_id(self, input_str):
        """Extract Steam ID from input string or URL"""
        input_str = input_str.strip()
        
        # If it's already a numeric Steam ID
        if input_str.isdigit() and len(input_str) == 17:
            return input_str
        
        # Extract from URL patterns
        patterns = [
            r'steamcommunity\.com/profiles/(\d+)',
            r'steamcommunity\.com/id/([^/]+)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, input_str)
            if match:
                id_or_vanity = match.group(1)
                if id_or_vanity.isdigit():
                    return id_or_vanity
                else:
                    # It's a vanity URL, need to resolve it
                    return self.resolve_vanity_url(id_or_vanity)
        
        # Assume it's a vanity URL name
        return self.resolve_vanity_url(input_str)
    
    def resolve_vanity_url(self, vanity_name):
        """Convert vanity URL to Steam ID"""
        return None
    
    def load_games(self):
        # ADD YOUR STEAM API KEY HERE
        API_KEY = "YOUR_API_KEY_HERE"
        
        steam_input = self.steam_input.get().strip()
        
        if not steam_input:
            messagebox.showerror("Error", "Please enter a Steam ID or profile URL")
            return
        
        if API_KEY == "YOUR_API_KEY_HERE":
            messagebox.showerror("Error", "Please add your Steam API key to the code!\n\nGet one free at: steamcommunity.com/dev/apikey")
            return
        
        steam_id = self.extract_steam_id(steam_input)
        
        if not steam_id:
            messagebox.showinfo("Note", "For vanity URLs, you need to enter your numeric Steam ID.\n\nFind it at: steamidfinder.com")
            return
        
        # Fetch games from Steam API
        try:
            url = "https://api.steampowered.com/IPlayerService/GetOwnedGames/v0001/"
            params = {
                'steamid': steam_id,
                'include_appinfo': 1,
                'format': 'json',
                'key': API_KEY
            }
            
            response = requests.get(url, params=params)
            data = response.json()
            
            if 'response' not in data:
                messagebox.showerror("Error", "Invalid API response. Check your API key.")
                return
            
            if 'games' not in data['response']:
                messagebox.showerror("Error", "Could not load games.\n\nMake sure:\n1. Your Steam profile is PUBLIC\n2. Your Game Details privacy is set to PUBLIC\n3. You entered the correct Steam ID")
                return
            
            self.games = [game['name'] for game in data['response']['games']]
            
            if not self.games:
                messagebox.showinfo("Info", "No games found in your library!")
                return
            
            self.game_label.config(text=f"Loaded {len(self.games)} games!\nClick 'Pick Random Game'")
            self.random_btn.config(state="normal")
            
        except requests.RequestException as e:
            messagebox.showerror("Error", f"Network error: {str(e)}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load games: {str(e)}")
    
    def pick_random_game(self):
        if not self.games:
            messagebox.showwarning("Warning", "No games loaded!")
            return
        
        self.current_game = random.choice(self.games)
        self.game_label.config(text=f"🎮 {self.current_game} 🎮", 
                              font=("Arial", 18, "bold"))

if __name__ == "__main__":
    root = tk.Tk()
    app = SteamGamePicker(root)
    root.mainloop()