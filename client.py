import time
import os
def client_program():
    print("Client started. Type your messages.")
    while True:
        message = input("You: ")
        with open('client_to_server.txt', 'w') as f:
            f.write(message)
        if message.lower() == 'exit':
            print("Exiting client.")
            break
        # Wait for server reply
        while not os.path.exists('server_to_client.txt'):
            time.sleep(1)

        with open('server_to_client.txt', 'r') as f:
            reply = f.read().strip()
        print(f"Server: {reply}")
        os.remove('server_to_client.txt')
if __name__ == "__main__":
    client_program()