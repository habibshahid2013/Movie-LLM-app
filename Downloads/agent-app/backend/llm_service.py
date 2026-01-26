import os
from google import genai
import json
from typing import List, Optional
from sandbox import AgentSandbox

# Configure the Gemini API
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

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
        client = genai.Client(api_key=GEMINI_API_KEY)
        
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

        response = client.models.generate_content(
            model='gemini-2.0-flash',
            contents=prompt
        )
        content = response.text
        
        # Clean up potential markdown code blocks if the LLM adds them despite instructions
        if content.startswith("```json"):
            content = content[7:]
        if content.endswith("```"):
            content = content[:-3]
            
        # Use simple sandbox to validate response structure
        sandbox = AgentSandbox()
        movies = sandbox.validate_and_parse_response(content.strip())
        
        # Enrich with poster URLs
        import urllib.parse
        for movie in movies:
            encoded_title = urllib.parse.quote(movie.get("title", ""))
            movie["poster_url"] = f"https://tse2.mm.bing.net/th?q={encoded_title}+movie+poster&w=300&h=450&c=7&rs=1&p=0"
            
        return movies

    except Exception as e:
        print(f"Error calling Gemini: {e}")
        # Return empty list or error message in a real app
        return []
