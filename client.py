import socket
import threading
import time

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('localhost', 12345))

# Get username from user
username = input("Enter your username: ")
print(f"Connected as: {username}")

# Send username to server
client.send(f"USERNAME:{username}".encode())

# Wait a moment for server to process
time.sleep(0.1)

print("Chat Client Ready!")
print("Type your messages (type 'quit' to exit):")
print("-" * 50)

def receive_messages():
    while True:
        try:
            message = client.recv(1024).decode()
            if message:
                print(message)
        except:
            print("\nConnection lost!")
            break

# Start receiving messages in background
receive_thread = threading.Thread(target=receive_messages)
receive_thread.daemon = True
receive_thread.start()

# Main loop for sending messages
try:
    while True:
        message = input()
        
        if message.lower() == 'quit':
            print("Disconnecting...")
            break
        
        # Send message with username
        full_message = f"{username}: {message}"
        client.send(full_message.encode())
        
except KeyboardInterrupt:
    print("\nDisconnecting...")
except Exception as e:
    print(f"\nError: {e}")

client.close() 