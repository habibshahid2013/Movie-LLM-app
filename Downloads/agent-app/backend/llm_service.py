import os
import google.generativeai as genai
import json
from typing import List, Optional
from sandbox import AgentSandbox

# Configure the Gemini API
# We need to make sure the API key is set in the environment
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
else:
    print("Warning: GEMINI_API_KEY not found in environment variables.")

def search_movies_with_llm(query: str) -> List[dict]:
    """
    Uses Gemini to search for movies based on a natural language query.
    Returns a list of movie dictionaries.
    """
    if not GEMINI_API_KEY:
        # Fallback mock data if no key provided
        return [
            {"title": "No API Key Found", "year": "2024", "description": "Please set GEMINI_API_KEY in .env file", "director": "System"}
        ]

    try:
        model = genai.GenerativeModel('gemini-pro')
        
        # Craft a prompt to get a structured JSON response
        prompt = f"""
        You are a movie database assistant. 
        User query: "{query}"
        
        Please return a list of 5-10 movies that match this query.
        Format the output correctly as a JSON array of objects. 
        Each object should have these keys: "title", "year", "description", "director".
        Ensure the "year" is a string.
        Do not include any markdown formatting (like ```json), just the raw JSON string.
        """

        response = model.generate_content(prompt)
        content = response.text
        
        # Clean up potential markdown code blocks if the LLM adds them despite instructions
        if content.startswith("```json"):
            content = content[7:]
        if content.endswith("```"):
            content = content[:-3]
            
        # Use simple sandbox to validate response structure
        sandbox = AgentSandbox()
        movies = sandbox.validate_and_parse_response(content.strip())
        return movies

    except Exception as e:
        print(f"Error calling Gemini: {e}")
        # Return empty list or error message in a real app
        return []
