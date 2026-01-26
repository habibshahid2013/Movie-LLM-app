"""
This module implements a sandbox for executing untrusted AI actions.
In this case, we are "sandboxing" the output generation to ensure it matches
expected schemas and doesn't return malicious content.
"""
import json
import re

class AgentSandbox:
    def __init__(self):
        # Basic allow-list for characters if we were executing code, 
        # but for JSON data we just want to ensure structure.
        pass

    def validate_and_parse_response(self, raw_response: str) -> list:
        """
        Sandboxes the parsing of the LLM response.
        Ensures the response is valid JSON and strictly adheres to our expected schema.
        Removes any potential script tags or malicious payloads if we were rendering HTML directly.
        """
        try:
            # First layer of defense: strict JSON parsing
            data = json.loads(raw_response)
            
            if not isinstance(data, list):
                # Using a log or creating a specific error type is better in prod
                print("Sandbox Violation: Response is not a list")
                return []
            
            clean_data = []
            for item in data:
                # Second layer: Schema Validation
                # We strip out any keys that we don't know about to prevent 
                # data injection if we were passing this blindly to a frontend.
                clean_item = {
                    "title": self._sanitize_string(item.get("title", "")),
                    "year": str(item.get("year", "N/A")), # Force string
                    "description": self._sanitize_string(item.get("description", "")),
                    "director": self._sanitize_string(item.get("director", "Unknown")),
                    "poster_url": item.get("poster_url") # Allowed to pass through or be added later
                }
                clean_data.append(clean_item)
                
            return clean_data
            
        except json.JSONDecodeError:
            print("Sandbox Violation: Invalid JSON")
            return []
        except Exception as e:
            print(f"Sandbox Error: {e}")
            return []

    def _sanitize_string(self, text: str) -> str:
        """
        Removes any HTML tags or weird characters.
        """
        if not isinstance(text, str):
            return str(text)
        # Simple regex to strip HTML tags
        clean = re.sub('<[^<]+?>', '', text)
        return clean.strip()
