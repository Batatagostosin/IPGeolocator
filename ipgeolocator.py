import os
import shutil
import requests
from typing import Any, Dict, Optional
from pystyle import Colorate, Colors

def geolocate_ip(ip_address: str) -> Optional[Dict[str, Any]]:
    url = f"https://ipinfo.io/{ip_address}/json/"
    try: 
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        print("\nIP info:\n")
        for key, value in data.items():
            print(f"{key.capitalize()}: {value}")

        return data

    except requests.exceptions.RequestException as e:
        print(f"\nError occurred while geolocating IP: {e}")
        return None


def main ():
    while True:
            os.system('cls' if os.name == 'nt' else 'clear')

            logo_and_menu = r'''
        ______     ______     ______     __         ______     ______     ______     ______   ______     ______       
    /\  ___\   /\  ___\   /\  __ \   /\ \       /\  __ \   /\  ___\   /\  __ \   /\__  _\ /\  __ \   /\  == \      
    \ \ \__ \  \ \  __\   \ \ \/\ \  \ \ \____  \ \ \/\ \  \ \ \____  \ \  __ \  \/_/\ \/ \ \ \/\ \  \ \  __<      
     \ \_____\  \ \_____\  \ \_____\  \ \_____\  \ \_____\  \ \_____\  \ \_\ \_\    \ \_\  \ \_____\  \ \_\ \_\    
  \/_____/   \/_____/   \/_____/   \/_____/   \/_____/   \/_____/   \/_/\/_/     \/_/   \/_____/   \/_/ /_/                                                                                                      
            '''

            width = shutil.get_terminal_size().columns
            centered_text = "\n".join (line.center(width) for line in logo_and_menu.strip().split('\n'))
            print(Colorate.Horizontal(Colors.red_to_purple, centered_text))

            ip = input("Enter an IP address").strip()
            if ip.lower() == "exit":
                break
            geolocate_ip(ip)
            input("\nPress Enter to clear screen")

if __name__ == "__main__":
    main()