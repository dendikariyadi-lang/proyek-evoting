"""
modul/utils.py
Fungsi utilitas untuk sistem e-voting
"""

import json
import os
from datetime import datetime

def clear_screen():
    """Membersihkan layar terminal"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header(title):
    """Mencetak header dengan gaya"""
    print("=" * 60)
    print(f"{title.center(60)}")
    print("=" * 60)

def print_menu(options):
    """Mencetak menu pilihan"""
    print("\n" + "-" * 40)
    for key, value in options.items():
        print(f"  {key}. {value}")
    print("-" * 40)

def get_input(prompt, validator=None, error_msg="Input tidak valid!"):
    """Mengambil input dengan validasi"""
    while True:
        user_input = input(prompt).strip()
        if validator is None or validator(user_input):
            return user_input
        print(error_msg)

def load_json(file_path):
    """Memuat data dari file JSON"""
    try:
        with open(file_path, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []

def save_json(file_path, data):
    """Menyimpan data ke file JSON"""
    with open(file_path, 'w') as file:
        json.dump(data, file, indent=2)

def validate_id(id_str, prefix):
    """Memvalidasi format ID"""
    if not id_str.startswith(prefix):
        return False
    if not id_str[len(prefix):].isdigit():
        return False
    return True

def get_timestamp():
    """Mendapatkan timestamp saat ini"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")