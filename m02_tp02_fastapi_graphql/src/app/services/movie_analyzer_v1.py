
async def analyze_movie(movie_id: str) -> dict:
    # TODO : retourner un dictionnaire python statique (chaînes de caractères en dur) avec comme attributs:
    #  id (correspondant à movie_id)
    #  aiSummary (chaîne de caractères arbitraire)
    #  aiOpinionSummary  (chaîne de caractères arbitraire)
    #  aiBestGenre  (chaîne de caractères arbitraire)
    #  aiTags (TABLEAU de chaînes de caractères arbitraire)
    return {
        "id": movie_id,
        "aiSummary": "Ceci est un résumé AI statique.",
        "aiOpinionSummary": "Ceci est un résumé d'opinion AI statique.",
        "aiBestGenre": "Action",
        "aiTags": ["Excitant", "Aventure", "Héroïque"]
    }

