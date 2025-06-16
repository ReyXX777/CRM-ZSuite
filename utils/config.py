# restaurant_crm/utils/config.py

import json
import os

CONFIG_DIR = "config" # Directory where config files will be stored
CONFIG_FILE_NAME = "app_settings.json" # Name of the settings file
CONFIG_FILE_PATH = os.path.join(CONFIG_DIR, CONFIG_FILE_NAME)

def _ensure_config_dir():
    """Ensures the config directory exists."""
    if not os.path.exists(CONFIG_DIR):
        os.makedirs(CONFIG_DIR)

def load_config():
    """Loads application settings from the configuration file."""
    _ensure_config_dir()
    if not os.path.exists(CONFIG_FILE_PATH):
        # Return default settings if file doesn't exist
        return {
            "dark_mode": False,
            "notifications_enabled": True,
            "language": "English"
        }
    try:
        with open(CONFIG_FILE_PATH, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError) as e:
        print(f"Error loading config file: {e}. Returning default settings.")
        return {
            "dark_mode": False,
            "notifications_enabled": True,
            "language": "English"
        }

def save_config(settings: dict):
    """Saves application settings to the configuration file."""
    _ensure_config_dir()
    try:
        with open(CONFIG_FILE_PATH, 'w') as f:
            json.dump(settings, f, indent=4)
        print(f"Settings saved to {CONFIG_FILE_PATH}")
    except IOError as e:
        print(f"Error saving config file: {e}")

# Example usage (for testing config.py directly)
if __name__ == "__main__":
    print("--- Testing config.py ---")
    
    # Load initial settings
    current_settings = load_config()
    print(f"Current settings: {current_settings}")

    # Modify and save settings
    current_settings["dark_mode"] = not current_settings.get("dark_mode", False)
    current_settings["language"] = "Hindi" if current_settings.get("language") == "English" else "English"
    save_config(current_settings)

    # Load again to verify
    reloaded_settings = load_config()
    print(f"Reloaded settings: {reloaded_settings}")
    
    # Clean up (optional, for testing)
    # import shutil
    # if os.path.exists(CONFIG_DIR):
    #     shutil.rmtree(CONFIG_DIR)
    #     print(f"Cleaned up {CONFIG_DIR}")