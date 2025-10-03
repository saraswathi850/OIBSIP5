import time
import os
def server_program():
    print("Server started. Waiting for messages...")
    while True:
        if os.path.exists('client_to_server.txt'):
            with open('client_to_server.txt', 'r') as f:
                message = f.read().strip()
            if message:
                print(f"Client: {message}")
                if message.lower() == 'exit':
                    print("Client exited. Server shutting down.")
                    break
                reply = input("You: ")
                with open('server_to_client.txt', 'w') as f:
                    f.write(reply)
            os.remove('client_to_server.txt')
        time.sleep(1)
if __name__ == "__main__":
    server_program()