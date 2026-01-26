# NetSearch - AI Movie Explorer

NetSearch is a movie discovery application that leverages Generative AI (Google Gemini) to allow users to search for movies using natural language queries (e.g., "Cyberpunk movies from the 80s"). It features a Netflix-style interface built with React and a Python FastAPI backend served via GraphQL.

## Project Structure

- `backend/`: Python FastAPI application + GraphQL schema + LLM integration.
- `frontend/`: React application (Vite) with Apollo Client.

## Prerequisites

- Python 3.8+
- Node.js & npm (for the frontend)
- A Google Gemini API Key

## Setup & Running

### 1. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment and install dependencies:

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file from the example and add your API Key:

```bash
cp .env.example .env
# Edit .env and paste your GEMINI_API_KEY
```

Start the backend server:

```bash
python main.py
```

The backend will run at `http://localhost:8000`.

### 2. Frontend Setup

Navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

The frontend will run at `http://localhost:5173`.

## Deployment

The application is configured for deployment on [Vercel](https://vercel.com).

To deploy:

1. Install Vercel CLI: `npm i -g vercel`
2. Run `vercel deploy` in the root directory.
3. Add your `GEMINI_API_KEY` in the Vercel Project Settings (Environment Variables).

**Deployed Link**: [Insert Vercel Link Here]

## Sandbox Implementation

To satisfy the requirement of sandboxing untrusted LLM actions, the backend implements an `AgentSandbox` class in `backend/sandbox.py`. This sandbox acts as a middleware that:

1. Captures the raw output from the LLM.
2. Validates that the output strictly adheres to the expected JSON schema (list of movie objects).
3. Sanitizes strings to prevent potential injection attacks (e.g. XSS vectors) before passing data to the frontend or processing logic.

## Included Files

- `test_results.txt`: Contains the answer to the interview question and test logs.

## Design Decisions

- **GraphQL**: Chosen for flexible data fetching, allowing the frontend to request exactly what it needs.
- **FastAPI**: Provides high performance and easy async support for LLM calls.
- **Vite/React**: Modern, fast tooling for a responsive UI.
