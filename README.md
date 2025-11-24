# Social AI Agent

An AI-powered social media agent that generates and schedules content for Twitter/X and LinkedIn.

## 🚀 Features

### Backend (FastAPI)
- **Authentication**:
    - User Signup/Login (OAuth2 + JWT)
    - Password hashing with `argon2`
    - Social Account connection with OAuth flows
    
- **AI Content Generation**:
    - Integrated with LangChain & OpenAI
    - Generates posts for X and LinkedIn based on topic and tone
    - **Mock Mode**: Works without an API key for testing
    - AI generation history tracking
    - User preferences for tone and brand voice
    
- **Scheduler**:
    - Real posting to Twitter/X and LinkedIn
    - Schedule posts for future publishing
    - CRUD operations (list, get, update, delete)
    - Automatic status tracking (pending, published, failed)
    - Error logging for failed posts
    
- **Social Media Integration**:
    - OAuth flows for Twitter/X and LinkedIn
    - Encrypted token storage
    - Account management (connect, list, disconnect)
    
- **User Preferences**:
    - Customize default tone (professional, witty, casual, friendly)
    - Set brand voice
    - Configure posting frequency
    - Enable/disable auto-posting

## 🛠️ Setup & Installation

### Prerequisites
- Python 3.11+
- PostgreSQL (optional, defaults to SQLite for local dev)
- Redis (required for Celery scheduler)
- Twitter Developer Account (optional, for real posting)
- LinkedIn Developer Account (optional, for real posting)

### 1. Setup Environment
Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r backend/requirements.txt
```

### 3. Configure Environment Variables
Copy the template and fill in your credentials:
```bash
cp backend/.env backend/.env.local
# Edit .env with your API keys
```

**Required for AI Generation:**
- `OPENAI_API_KEY` - Get from https://platform.openai.com/api-keys

**Required for Twitter/X posting:**
- `TWITTER_API_KEY` and `TWITTER_API_SECRET`
- Or `TWITTER_CLIENT_ID` and `TWITTER_CLIENT_SECRET` for OAuth 2.0

**Required for LinkedIn posting:**
- `LINKEDIN_CLIENT_ID` and `LINKEDIN_CLIENT_SECRET`

**Required for encryption:**
- `ENCRYPTION_KEY` - Will be auto-generated on first run (copy to .env)

### 4. Start Redis (Required for Scheduler)
```bash
# Using Docker
docker run -d -p 6379:6379 redis:latest

# Or install locally
# macOS: brew install redis && brew services start redis
# Ubuntu: sudo apt install redis-server && sudo service redis start
```

### 5. Start Celery Worker (for scheduled posts)
In a separate terminal:
```bash
cd backend
celery -A app.scheduler worker --loglevel=info
```

### 6. Run the Backend
```bash
uvicorn backend.app.main:app --host 0.0.0.0 --port 8000 --reload
```

## 📖 API Documentation

Visit `http://localhost:8000/docs` for interactive Swagger documentation.

### Key Endpoints

**Authentication:**
- `POST /auth/signup` - Create new user
- `POST /auth/login` - Login and get JWT token
- `GET /auth/me` - Get current user info

**Social Accounts:**
- `GET /social/connect/{provider}` - Initiate OAuth flow (x or linkedin)
- `GET /social/callback/{provider}` - OAuth callback handler
- `GET /social/accounts` - List connected accounts
- `DELETE /social/accounts/{provider}` - Disconnect account

**Content Generation:**
- `POST /content/generate` - Generate AI content
- `GET /content/history` - View AI generation history
- `POST /content/generate-and-schedule` - Generate and schedule in one call

**Scheduler:**
- `POST /scheduler/schedule` - Schedule a post
- `GET /scheduler/posts` - List all scheduled posts
- `GET /scheduler/posts/{id}` - Get specific post
- `PATCH /scheduler/posts/{id}` - Update pending post
- `DELETE /scheduler/posts/{id}` - Cancel scheduled post

**Preferences:**
- `GET /preferences` - Get user AI preferences
- `PUT /preferences` - Update AI preferences

## 🧪 Testing Without OAuth Credentials

The system works in **mock mode** by default:
- AI generation works without `OPENAI_API_KEY` (returns mock content)
- OAuth flows work without credentials (returns mock tokens)
- Posting simulates success without real API calls

To test with real credentials, add them to `.env`.

## 🔐 Security Notes

- All social media tokens are encrypted using Fernet encryption
- JWT tokens expire after 30 minutes (configurable)
- Passwords are hashed with Argon2
- CORS is enabled (configure `allow_origins` in production)

## 📝 Example Usage

```bash
# 1. Create account
curl -X POST "http://localhost:8000/auth/signup" \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "password123"}'

# 2. Login
curl -X POST "http://localhost:8000/auth/login" \
  -d "username=user@example.com&password=password123"

# 3. Generate content (use token from login)
curl -X POST "http://localhost:8000/content/generate" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"topic": "AI Innovation", "platform": "x", "tone": "professional"}'

# 4. Schedule the post
curl -X POST "http://localhost:8000/scheduler/schedule" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "content": "Generated content here",
    "platform": "x",
    "scheduled_time": "2025-11-25T14:00:00",
    "ai_generated": true
  }'
```

## 🚧 Development Status

✅ **Completed (M1-M4):**
- Backend setup with FastAPI
- User authentication & JWT
- AI content generation with LangChain
- Database models & migrations
- Twitter/X & LinkedIn integration
- OAuth flows
- Scheduler with Celery
- Post management endpoints
- User preferences system

🔜 **Coming Next (M5-M6):**
- Enhanced analytics & engagement tracking
- Auto-reply to comments/mentions
- Trend analysis integration
- Mobile app (Flutter/React Native)
- Production deployment

## 📄 License

MIT
