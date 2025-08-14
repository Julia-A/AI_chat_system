# AI Chat System - Django REST API

## 📌 Overview
This project implements a simple AI-powered chat system using **Django** and **Django REST Framework**.  
The system allows users to:
- Register an account
- Login and receive an authentication token
- Chat with a dummy AI (hardcoded responses for now)
- Deduct tokens per message
- Check remaining token balance

Each user starts with **4000 tokens**. Every chat deducts **100 tokens**.


## ⚙️ Installation & Setup

### 1. Clone the repository
```bash
git clone <https://github.com/Julia-A/AI_chat_system.git>
cd AI_chat_system
```

### 2. Create & activate a virtual environment
```bash
python -m venv .venv

# On Windows
.venv\Scripts\activate

# On Mac/Linux
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```
#### If requirements.txt doesn’t exist, you can create one with:
```bash
pip freeze > requirements.txt
```

### 4. Apply database migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Run the development server
```bash
python manage.py runserver
```
Server will start at:
👉 http://127.0.0.1:8000


## 🚀 API Endpoints


| Endpoint         | Method | Description                                |
| ---------------- | ------ | ------------------------------------------ |
| `/api/register/` | POST   | Register a new user                        |
| `/api/login/`    | POST   | Login and get auth token                   |
| `/api/chat/`     | POST   | Send a message to AI (requires auth token) |
| `/api/tokens/`   | GET    | Check token balance (requires auth token)  |


## 📌 Sample Requests & Responses
### 1️⃣ User Registration
#### Request
```
POST /api/register/
Content-Type: application/json
{
  "username": "julia",
  "password": "StrongPass1!"
}
```

#### Successful Response
```
{
  "message": "User registered successfully"
}
```
#### Failure (username already exists)
```
{
  "error": "Username already exists"
}
```
#### Failure (weak password)
```
{
  "error": "Password must be at least 8 characters, include letters and numbers."
}
```


### 2️⃣ User Login
#### Request
```
POST /api/login/
Content-Type: application/json
{
  "username": "julia",
  "password": "StrongPass1!"
}
```

#### Successful Response
```
{
  "token": "af87c3d1e4b94563a1b7..."
}

```
#### Failure (invalid credentials)
```
{
  "error": "Invalid username or password"
}
```


### 3️⃣ Chat with AI
#### Request
```
POST /api/chat/
Authorization: af87c3d1e4b94563a1b7...
Content-Type: application/json
{
  "message": "Hello AI, I'm Julia"
}
```

#### Successful Response
```
{
  "message": "Hello AI, I'm Julia",
  "response": "This is a dummy AI response.",
  "remaining_tokens": 3900
}
```
#### Failure (no tokens left)
```
{
  "error": "Insufficient tokens. Please recharge."
}
```
#### Failure (missing authentication token)
```
{
  "error": "Authentication token required"
}
```

### 4️⃣ Check Token Balance
#### Request
```
GET /api/tokens/
Authorization: af87c3d1e4b94563a1b7...
```

#### Successful Response
```
  {
  "username": "julia",
  "remaining_tokens": 3900
}
```
#### Failure (invalid authentication token)
```
{
  "error": "Authentication token required"
}
```

## ⚠️ Challenges Encountered

- **Switching from Node.js to Django:** Coming from a Node.js/Mongoose background, the Django workflow (migrations, serializers, views) had a learning curve.

- **Authentication design:** Instead of JWT or OAuth2, I built a custom token-based system to keep things simple.

- **Password validation:** Needed to enforce rules for minimum length, digits, and letters.

## 💡 Suggestions for Improvement

- Replace dummy AI responses with a real AI service.

- Add token top-up functionality (e.g., buy/recharge tokens).

- Implement JWT authentication for stronger security.

- Write unit tests for all endpoints.

- Improve password validation with Django’s built-in validators.