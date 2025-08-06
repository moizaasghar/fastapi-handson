# FastAPI Todo List Backend

A simple and efficient Todo List API built with FastAPI, featuring full CRUD operations for managing your tasks.

## Features

- ✅ Create new todo items
- 📋 List all todos
- ✏️ Update existing todos
- 🗑️ Delete todos
- 🔄 Real-time updates with hot reload
- 📝 Automatic API documentation with Swagger UI

## Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

## Setup Instructions

### 1. Clone or Download the Project

If you have git installed:
```cmd
git clone <your-repo-url>
cd fastapi-handson
```

Or simply download the files to your desired directory.

### 2. Create a Virtual Environment (Recommended)

```cmd
python -m venv venv
```

### 3. Activate the Virtual Environment

```cmd
venv\Scripts\activate
```

### 4. Install Dependencies

```cmd
pip install fastapi uvicorn
```

### 5. Run the Application

```cmd
python main.py
```

The server will start on `http://127.0.0.1:8000`

### 6. Access the API Documentation

Once the server is running, you can access:
- **Swagger UI**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/startup` | Welcome message |
| GET | `/todos` | Get all todos |
| POST | `/todos` | Create a new todo |
| PUT | `/todos/{todo_id}` | Update a specific todo |
| DELETE | `/todos/{todo_id}` | Delete a specific todo |

## Data Model

```json
{
  "id": 1,
  "task": "Complete the project",
  "description": "Finish the FastAPI todo application",
  "done": false
}
```

## Usage Examples with curl (Windows)

### 1. Check if the API is running

```cmd
curl http://127.0.0.1:8000/startup
```

**Expected Response:**
```json
{"message":"Welcome to the Todo API"}
```

### 2. Get all todos (initially empty)

```cmd
curl http://127.0.0.1:8000/todos
```

**Expected Response:**
```json
[]
```

### 3. Create a new todo

```cmd
curl -X POST "http://127.0.0.1:8000/todos" ^
  -H "Content-Type: application/json" ^
  -d "{\"id\": 1, \"task\": \"Learn FastAPI\", \"description\": \"Complete the FastAPI tutorial\", \"done\": false}"
```

**Expected Response:**
```json
{
  "id": 1,
  "task": "Learn FastAPI",
  "description": "Complete the FastAPI tutorial",
  "done": false
}
```

### 4. Create another todo

```cmd
curl -X POST "http://127.0.0.1:8000/todos" ^
  -H "Content-Type: application/json" ^
  -d "{\"id\": 2, \"task\": \"Write documentation\", \"description\": \"Create a comprehensive README\", \"done\": false}"
```

### 5. Get all todos (now with data)

```cmd
curl http://127.0.0.1:8000/todos
```

**Expected Response:**
```json
[
  {
    "id": 1,
    "task": "Learn FastAPI",
    "description": "Complete the FastAPI tutorial",
    "done": false
  },
  {
    "id": 2,
    "task": "Write documentation",
    "description": "Create a comprehensive README",
    "done": false
  }
]
```

### 6. Update a todo (mark as completed)

```cmd
curl -X PUT "http://127.0.0.1:8000/todos/1" ^
  -H "Content-Type: application/json" ^
  -d "{\"id\": 1, \"task\": \"Learn FastAPI\", \"description\": \"Complete the FastAPI tutorial\", \"done\": true}"
```

**Expected Response:**
```json
{
  "id": 1,
  "task": "Learn FastAPI",
  "description": "Complete the FastAPI tutorial",
  "done": true
}
```

### 7. Delete a todo

```cmd
curl -X DELETE "http://127.0.0.1:8000/todos/2"
```

**Expected Response:**
```json
{
  "id": 2,
  "task": "Write documentation",
  "description": "Create a comprehensive README",
  "done": false
}
```

## Advanced curl Examples

### Create a todo with minimal data (only required fields)

```cmd
curl -X POST "http://127.0.0.1:8000/todos" ^
  -H "Content-Type: application/json" ^
  -d "{\"id\": 3, \"task\": \"Minimal todo\"}"
```

### Create a todo without description

```cmd
curl -X POST "http://127.0.0.1:8000/todos" ^
  -H "Content-Type: application/json" ^
  -d "{\"id\": 4, \"task\": \"Another task\", \"done\": true}"
```

## Troubleshooting

### Common Issues

1. **Port already in use**
   - Change the port in `main.py` from 8000 to another port (e.g., 8001)
   - Or kill the process using port 8000

2. **Import errors**
   - Make sure you've installed the dependencies: `pip install fastapi uvicorn`
   - Ensure your virtual environment is activated

3. **curl command not found**
   - Install curl for Windows from: https://curl.se/windows/
   - Or use PowerShell's `Invoke-RestMethod` instead

### Alternative to curl (PowerShell)

If you prefer PowerShell, you can use `Invoke-RestMethod`:

```powershell
# Get all todos
Invoke-RestMethod -Uri "http://127.0.0.1:8000/todos" -Method Get

# Create a todo
$body = @{
    id = 1
    task = "Learn FastAPI"
    description = "Complete the FastAPI tutorial"
    done = $false
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://127.0.0.1:8000/todos" -Method Post -Body $body -ContentType "application/json"
```

## Development

### Hot Reload

The application is configured with `reload=True`, so any changes to the code will automatically restart the server.

### Adding New Features

To extend the API:

1. Add new Pydantic models in the file
2. Create new endpoint functions
3. Use appropriate HTTP methods and status codes
4. Update this README with new endpoints

## Project Structure

```
fastapi-handson/
│
├── main.py          # Main application file
├── README.md        # This file
└── __pycache__/     # Python cache files (auto-generated)
```

## License

This project is for educational purposes. Feel free to modify and use as needed.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

---

Happy coding! 🚀