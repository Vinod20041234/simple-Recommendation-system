movies = {
    "Inception": "sci-fi",
    "Interstellar": "sci-fi",
    "The Dark Knight": "action",
    "Avengers": "action",
    "Titanic": "romance",
    "The Notebook": "romance",
    "The Conjuring": "horror",
    "Insidious": "horror"
}

def recommend(genre):
    recs = [m for m,g in movies.items() if g == genre]
    return recs if recs else ["No recommendations found"]

print("Welcome to Movie Recommendation System!")
print("Available genres: sci-fi, action, romance, horror")

user_genre = input("Enter your favorite genre: ").lower()
print("\nRecommended Movies for you:")
for m in recommend(user_genre):
    print("-", m)
