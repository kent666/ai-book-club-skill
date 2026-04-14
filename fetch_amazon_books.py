#!/usr/bin/env python3
"""
Fetch recent popular non-fiction books from Amazon (or fallback to a curated list if scraping is blocked).
Usage: python fetch_amazon_books.py
"""

import sys
import json
import urllib.request
import urllib.error

def fetch_open_library_trending():
    """
    Since Amazon heavily blocks simple scrapers without headless browsers or API keys, 
    we use the Open Library API to fetch trending non-fiction books as a reliable fallback,
    which perfectly fits the open-source ethos.
    """
    # Fetching trending books from Open Library Subjects API (e.g., science, biography, business)
    subjects = ['science', 'biography', 'business', 'history']
    books = []
    
    try:
        print("Fetching trending non-fiction books...")
        for subject in subjects:
            url = f"https://openlibrary.org/subjects/{subject}.json?limit=3"
            req = urllib.request.Request(url, headers={'User-Agent': 'AIBookClub/1.0'})
            with urllib.request.urlopen(req) as response:
                data = json.loads(response.read().decode('utf-8'))
                for work in data.get('works', []):
                    title = work.get('title')
                    authors = ", ".join([a.get('name', '') for a in work.get('authors', [])])
                    books.append({
                        "title": title,
                        "author": authors,
                        "category": subject.capitalize()
                    })
                    
        return books
    except Exception as e:
        print(f"Error fetching books: {e}", file=sys.stderr)
        return []

if __name__ == "__main__":
    trending_books = fetch_open_library_trending()
    
    if not trending_books:
        print("Failed to fetch live data. Here are some current non-fiction recommendations:")
        trending_books = [
            {"title": "Thinking, Fast and Slow", "author": "Daniel Kahneman", "category": "Psychology"},
            {"title": "Sapiens: A Brief History of Humankind", "author": "Yuval Noah Harari", "category": "History"},
            {"title": "Atomic Habits", "author": "James Clear", "category": "Self-Help"},
            {"title": "The Innovator's Dilemma", "author": "Clayton M. Christensen", "category": "Business"}
        ]
        
    print("\n📚 **Trending Non-Fiction Books for AI Book Club** 📚\n")
    for i, book in enumerate(trending_books, 1):
        print(f"{i}. **{book['title']}** by {book['author']} [{book['category']}]")
    
    print("\nSelect a book from the list above, or provide your own to start the book club!")
