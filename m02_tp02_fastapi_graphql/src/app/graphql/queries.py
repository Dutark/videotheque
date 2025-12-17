import strawberry

# Note : l'énoncé demande d'importer la V1 à l'étape 3, puis la V2 à l'étape 6
# L'import ci-dessous correspond à l'étape 6.
from app.graphql.resolvers.analyze_movie_v2 import analyze_movie_by_id
from app.graphql.types.movie_analysis import MovieAnalysis


@strawberry.type
class Query:
    """
    Point d'entrée pour toutes les requêtes GraphQL de type 'query'.
    """

    # TODO : (Étape 3) L'énoncé vous demande d'implémenter ce champ
    # en important et en utilisant 'analyze_movie_v1'
    analyzeMovie: MovieAnalysis = strawberry.field(
        resolver=analyze_movie_by_id,
        description="Analyse un film en utilisant l'IA (version 1 statique).")

    # (Étape 6) L'énoncé vous demande ensuite de basculer vers 'analyze_movie_v2'
    # La configuration ci-dessous correspond à l'étape 6.
    analyzeMovie: MovieAnalysis = strawberry.field(
        resolver=analyze_movie_by_id,  # 'analyze_movie_by_id' est importé depuis v2
        description="Analyse un film en utilisant l'IA."
    )
