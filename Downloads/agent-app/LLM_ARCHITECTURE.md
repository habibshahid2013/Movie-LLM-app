# LLM Architecture & Usage

This document explains how the **Movie Search Agent** utilizes Google's Gemini LLM to provide intelligent movie recommendations.

## Core Technology

- **Model**: `gemini-2.0-flash`
  - Selected for its speed and high-quality generation capabilities.
- **SDK**: `google-genai` (Python)
  - The latest official SDK for accessing Google's Generative AI models.
- **Integration**: Server-side integration via FastAPI.

## Architecture Flow

1.  **User Input**: The user types a natural language query into the frontend (e.g., "Scary movies from the 80s").
2.  **GraphQL Request**: The frontend sends this query to the backend via a GraphQL mutation (`searchMovies`).
3.  **LLM Service**: The backend `llm_service.py` constructs a structured prompt.
4.  **Gemini API Call**: The prompt is sent to the Gemini API using the API Key stored in environment variables.
5.  **Response Construction**:
    - The LLM generates a JSON-structured list of movies.
    - **Prompt Engineering**: The prompt strictly enforces a JSON schema containing `title`, `year`, `description`, and `director`.
    - **Image Generation**: The backend automatically enriches the result with a `poster_url` using a smart search proxy strategy (Bing) to visualize the movies without needing a separate paid image API.
6.  **Validation**: A `sandbox.py` utility parses and validates the JSON output to ensure it matches the expected schema before returning it to the client.

## Prompt Engineering

The application uses a **System Instruction** style prompt to define the persona and output format:

````python
prompt = f"""
You are a movie database assistant.
User query: "{query}"

Please return a list of 5-10 movies that match this query.
Format the output correctly as a JSON array of objects.
Each object should have these keys: "title", "year", "description", "director".
Ensure the "year" is a string.
Do not include any markdown formatting (like ```json), just the raw JSON string.
"""
````

## Security & Safety

- **API Key Management**: The `GEMINI_API_KEY` is securely stored in environment variables (`.env` locally, Vercel Secrets in production).
- **Sandboxing**: The `AgentSandbox` class parses the raw text response, stripping potential markdown blocks and validating that the output is a list of dictionaries, preventing injection attacks or malformed data from crashing the frontend.
