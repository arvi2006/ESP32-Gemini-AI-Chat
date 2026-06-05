# ESP32 Gemini AI Chat

A simple AI chat system using an ESP32 and Google's Gemini API. The ESP32 connects to Wi-Fi, sends user prompts to Gemini, and returns AI-generated responses. A Python Tkinter desktop application provides a chat interface over Serial communication.

## Features

* ESP32 Wi-Fi connectivity
* Google Gemini API integration
* Desktop chat interface using Python Tkinter
* Copy AI responses
* Save chat history
* Serial communication between PC and ESP32

## Requirements

### Hardware

* ESP32 Development Board
* USB Cable
* Computer running Windows/Linux

### Software

* Arduino IDE
* Python 3.9+
* ESP32 Board Package
* ArduinoJson Library

## Python Dependencies

```bash
pip install pyserial
```

## Setup

### 1. Configure Wi-Fi

Edit the ESP32 source file:

```cpp
const char* ssid = "YOUR_WIFI_NAME";
const char* password = "YOUR_WIFI_PASSWORD";
```

### 2. Configure Gemini API Key

```cpp
const char* GEMINI_API_KEY = "YOUR_API_KEY";
```

### 3. Upload ESP32 Code

* Select the correct ESP32 board.
* Select the correct COM port.
* Upload the sketch.

### 4. Configure Python Application

Edit:

```python
PORT = "COM3"
```

Replace `COM3` with your ESP32 serial port.

### 5. Run the Application

```bash
python esp32_chat.py
```

## Project Structure

```
project/
│
├── esp32_gemini.ino
├── esp32_chat.py
└── README.md
```

## How It Works

1. User enters a message in the desktop application.
2. Message is sent to the ESP32 through Serial.
3. ESP32 sends the prompt to Gemini API.
4. Gemini generates a response.
5. ESP32 sends the response back through Serial.
6. The desktop application displays the answer.

## Notes

* Keep your API key private.
* Do not upload API keys to GitHub.
* Add sensitive files to `.gitignore`.

## License

This project is provided for educational and learning purposes.
