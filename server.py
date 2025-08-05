import socket
import threading
import datetime
import json

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('localhost', 12345))
server.listen(5)

clients = []
usernames = []
client_sockets = {}  # username -> socket mapping

def get_timestamp():
    return datetime.datetime.now().strftime("%H:%M:%S")

def broadcast(message, connection=None, message_type="message"):
    timestamp = get_timestamp()
    
    if message_type == "message":
        formatted_message = f"[{timestamp}] {message.decode()}"
    elif message_type == "join":
        formatted_message = f"[{timestamp}] {message} joined the chat!"
    elif message_type == "leave":
        formatted_message = f"[{timestamp}] {message} left the chat!"
    elif message_type == "typing":
        formatted_message = f"[{timestamp}] {message} is typing..."
    elif message_type == "userlist":
        formatted_message = f"[{timestamp}] Connected users: {', '.join(usernames)}"
    
    print(f"Broadcasting: {formatted_message}")
    
    for client in clients:
        if client != connection:
            try:
                client.send(formatted_message.encode())
            except:
                pass

def send_user_list():
    if usernames:
        user_list_msg = f"Connected users: {', '.join(usernames)}"
        broadcast(user_list_msg.encode(), message_type="userlist")

def handle_client(client, addr):
    username = None
    try:
        # Get username from client
        username_msg = client.recv(1024).decode()
        if username_msg.startswith("USERNAME:"):
            username = username_msg.split(":", 1)[1]
            usernames.append(username)
            client_sockets[username] = client
            clients.append(client)
            
            print(f"User '{username}' connected from {addr}")
            print(f"Total users: {len(usernames)}")
            
            # Broadcast join message
            broadcast(username, client, "join")
            
            # Send current user list to all clients
            send_user_list()
            
            # Send welcome message to new user
            welcome_msg = f"[{get_timestamp()}] Welcome to the chat, {username}!"
            client.send(welcome_msg.encode())
            
    except Exception as e:
        print(f"Error getting username from {addr}: {e}")
        return
    
    while True:
        try:
            message = client.recv(1024)
            if message:
                decoded_msg = message.decode()
                
                # Handle typing indicator
                if decoded_msg == "TYPING":
                    broadcast(username, client, "typing")
                    continue
                
                # Handle regular message
                print(f"Message from {username}: {decoded_msg}")
                broadcast(message, client)
                
            else:
                break
        except Exception as e:
            print(f"Error with client {username}: {e}")
            break
    
    # Handle client disconnection
    if username and username in usernames:
        usernames.remove(username)
        if username in client_sockets:
            del client_sockets[username]
        if client in clients:
            clients.remove(client)
        
        print(f"User '{username}' disconnected")
        print(f"Total users: {len(usernames)}")
        
        # Broadcast leave message
        broadcast(username, message_type="leave")
        
        # Update user list
        send_user_list()
    
    client.close()

print("Enhanced Chat Server started on localhost:12345")
print("Features: Timestamps, User List, Typing Indicators, Join/Leave Notifications")
print("Waiting for connections...")

while True:
    try:
        client, addr = server.accept()
        
        # Start thread for this client
        client_thread = threading.Thread(target=handle_client, args=(client, addr))
        client_thread.daemon = True
        client_thread.start()
        
    except KeyboardInterrupt:
        print("\nServer shutting down...")
        break
    except Exception as e:
        print(f"Error accepting connection: {e}")

server.close() 