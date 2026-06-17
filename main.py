import os, sys
import time
import socket
import argparse
from colorama import Fore, Style, init

def tcp_ping(host, port, watch_mode):
    while True:
        try:
            start = time.time()
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.connect((host, port))
            
            end = time.time()
            latency = (end - start) * 1000 # convert ke milisecond
            sock.close()
            
            if latency < 50:
                color = Fore.GREEN
            elif latency < 200:
                color = Fore.YELLOW
            else:
                color = Fore.RED
            
            if watch_mode:
                if sys.platform == "linux":
                    os.system("clear")               
                else:
                    os.system("cls")
                print(f"Host: %s\n\rPort: %s" % (host, port))         
            
            print(color + f"Ping: {latency:.2f}ms" + Style.RESET_ALL)
        except Exception as e:
            print(Fore.RED + f"Ping Gagal: {e}" + Style.RESET_ALL)
        time.sleep(1)                    


if __name__=="__main__":
    # parser = argparse.ArgumentParser(description="Simple ping latency")

    # parser.add_argument("--host", default="google.com", help="Host untuk di testing")
    # parser.add_argument("--port", type=int, default=443, help="Port yang digunakan")
    # parser.add_argument("-w", "--watch_mode", action="store_true", help="Watch mode untuk simple UI")

    # args = parser.parse_args()
    
    print("Simple Console App for testing latency to a host")
    host = input("Host (default google.com): ")
    port = input("Port (default 443): ")
    watch = input("Watch mode [Y/N]: ")
    
    if not host:
        host = "google.com"
    if not port:
        port = 443
    else:
        try:
            port = int(port)
        except ValueError:
            print("Tidak bisa convert value port")
    
    if watch.lower() == "y":
        watch_mode = True
    else:
        watch_mode = False
        

    tcp_ping(host, port, watch_mode)

