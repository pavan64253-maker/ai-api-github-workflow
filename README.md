# AI API VS Code Assignment

A beginner-friendly Python project demonstrating modular project structure, utility functions, calling a public REST API with `requests`, and Git/GitHub workflows in VS Code on Windows.

## Project Structure

```text
ai-api-vscode-assignment/
│
├── src/
│   ├── main.py         # Application entry point
│   ├── api_client.py   # Public API client using requests
│   └── utils.py        # Helper and topic formatting functions
│
├── requirements.txt    # Python dependencies
├── .gitignore          # Files and folders ignored by Git
└── README.md           # Project documentation
```

## Features

- **Modular Python code** organized under `src/` (`utils.py`, `api_client.py`, `main.py`).
- **Public API integration** calling `https://jsonplaceholder.typicode.com/posts/1` via `requests.get(..., timeout=10)`.
- **Graceful error handling** for HTTP errors (`raise_for_status()`) and network failures (`requests.RequestException`).

## Setup & Run (Windows)

1. **Install dependencies** from the project root:
   ```powershell
   pip install -r requirements.txt
   ```

2. **Navigate to `src/` and run the application:**
   ```powershell
   cd src
   python main.py
   ```

## Example Output

```text
Welcome to the AI API VS Code Assignment

Topics in this project:
Learning topic: Prompt Engineering
Learning topic: LLMs
Learning topic: Embeddings
Learning topic: AI APIs

Making a sample API call...

API Response:
{'userId': 1, 'id': 1, 'title': '...', 'body': '...'}
```
