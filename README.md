# Enhanced Chat Application

A feature-rich real-time chat application using Python sockets with timestamps, user management, and robust error handling!

## Files

- `server.py` - Enhanced server with advanced features
- `client.py` - Working client with stable threading
- `README.md` - This documentation

## Features

### ✨ **Timestamps**

- All messages show the exact time they were sent
- Format: `[HH:MM:SS] Username: message`

### 👥 **User Management**

- Shows who's currently connected
- Displays "User joined/left" notifications
- Welcome messages for new users
- Real-time user list updates

### 🔧 **Technical Features**

- TCP/IP socket programming
- Multi-threading for concurrent operations
- Robust error handling and connection management
- Clean client disconnection handling

### 📋 **Commands**

- `quit` - Exit the chat cleanly

## How to Use

### 1. Start the Server

```bash
python server.py
```

### 2. Start Clients

In separate terminals:

```bash
python client.py
```

### 3. Chat with Enhanced Features

- **Timestamps**: Every message shows when it was sent
- **Join/Leave Notifications**: See when people join or leave
- **User List**: Know who's currently online
- **Clean Exit**: Type 'quit' to exit properly

## Example Chat Session

```
[14:30:15] Alice joined the chat!
[14:30:15] Connected users: Alice
[14:30:15] Welcome to the chat, Alice!
[14:30:20] Bob joined the chat!
[14:30:20] Connected users: Alice, Bob
[14:30:25] Alice: Hello everyone!
[14:30:27] Bob: Hi Alice! How are you?
[14:30:32] Alice: I'm doing great, thanks!
[14:30:35] Bob left the chat!
[14:30:35] Connected users: Alice
```

## Features Breakdown

### **Server Enhancements:**

- ✅ Timestamp generation for all messages
- ✅ User join/leave tracking and notifications
- ✅ Real-time user list management
- ✅ Welcome messages for new users
- ✅ Robust error handling and connection management
- ✅ Multi-threaded client handling

### **Client Enhancements:**

- ✅ Stable threading implementation
- ✅ Clean user input handling
- ✅ Proper disconnection handling
- ✅ Enhanced user experience
- ✅ Reliable message sending/receiving

## Technical Implementation

### **Network Architecture:**

- **Protocol**: TCP/IP sockets
- **Architecture**: Client-Server
- **Concurrency**: Multi-threading
- **Communication**: Bidirectional real-time messaging

### **Key Components:**

- **Server**: Handles multiple client connections, message broadcasting, user management
- **Client**: Connects to server, sends/receives messages, handles user input
- **Threading**: Separate threads for message sending and receiving

## Requirements

- Python 3.x
- No additional dependencies required (uses only built-in libraries)

## Resume Points

This enhanced version demonstrates:

- **Advanced socket programming** with real-time features
- **User management systems** with join/leave tracking
- **Timestamp and logging** functionality
- **Robust error handling** and connection management
- **Multi-threading** for concurrent operations
- **TCP/IP networking** fundamentals

## Troubleshooting

- Make sure the server is running before starting clients
- Use `quit` command to exit clients cleanly
- If connection fails, check that server is running on port 12345
- Ensure no firewall is blocking the connection

## Project Structure

```
ChatApp/
├── server.py           # Enhanced server with all features
├── client.py          # Stable working client
└── README.md          # Documentation
```

This project demonstrates **real-world networking skills** and **production-ready features** suitable for professional development! 🚀
