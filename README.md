# ElevenLabs FastAPI Backend

This project contains a backend for an ElevenLabs agent, built with FastAPI, and a simple frontend to interact with it.

## How to run the project

### 1. Backend

1.  **Navigate to the `backend` directory:**
    ```bash
    cd backend
    ```

2.  **Set up your ElevenLabs API Key:**
    Create a `.env` file in the `backend` directory and add your ElevenLabs API key:
    ```
    ELEVENLABS_API_KEY=your_api_key
    ```

3.  **Run the backend server:**
    Make sure you have the virtual environment activated.
    ```bash
    uvicorn main:app --reload
    ```
    The backend will be running at `http://127.0.0.1:8000`.

### 2. Frontend

1.  **Open the `index.html` file in your browser:**
    You can open the `frontend/index.html` file directly in your web browser.

2.  **Start chatting:**
    Type a message in the input field and press Enter or click the "Send" button to chat with the ElevenLabs agent.
