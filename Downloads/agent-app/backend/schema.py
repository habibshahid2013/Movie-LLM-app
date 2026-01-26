import strawberry
from typing import List, Optional
from llm_service import search_movies_with_llm

@strawberry.type
class Movie:
    title: str
    year: str
    description: str
    director: Optional[str] = None
    poster_url: Optional[str] = None

@strawberry.type
class Query:
    @strawberry.field
    def search_movies(self, query: str) -> List[Movie]:
        # Call the LLM service to get movie results
        results = search_movies_with_llm(query)
        
        # Convert dicts to Movie objects
        movies = [
            Movie(
                title=m.get("title", "Unknown"), 
                year=m.get("year", "N/A"), 
                description=m.get("description", ""),
                director=m.get("director"),
                poster_url=m.get("poster_url")
            ) 
            for m in results
        ]
        return movies

schema = strawberry.Schema(query=Query)
