from collections import Counter
from importlib.resources import path
import pytest
import csv

class Ratings:

    def __init__(self, path, limit=1000):

        self.data = self._read_file(path, limit)

    def _read_file(self, path, limit):

        data = []
        with open(path, encoding='utf-8') as f:
            next(f) 
            for i, line in enumerate(f):
                if i >= limit:
                    break
                userId, movieId, rating, timestamp = line.strip().split(',')
                data.append({
                    'userId': int(userId),
                    'movieId': int(movieId),
                    'rating': float(rating),
                    'timestamp': int(timestamp)
                })
        return data

    def get_ratings(self):

        return [item['rating'] for item in self.data]

    def get_movies_by_user(self, user_id):

        return sorted(
            item['movieId']
            for item in self.data
            if item['userId'] == user_id
        )

    def get_average_rating(self):

        ratings = self.get_ratings()
        return sum(ratings) / len(ratings) if ratings else 0.0

    def get_top_movies(self, n=10):

        movie_ratings = {}
        for item in self.data:
            movie_ratings.setdefault(item['movieId'], []).append(item['rating'])

        avg_ratings = [
            (movie_id, sum(ratings) / len(ratings))
            for movie_id, ratings in movie_ratings.items()
        ]

        avg_ratings.sort(key=lambda x: (-x[1], x[0]))
        return avg_ratings[:n]


class Tags:

    def __init__(self, path, limit=1000):

        self.data = self._read_file(path, limit)

    def _read_file(self, path, limit):

        data = []
        with open(path, encoding='utf-8') as f:
            next(f)
            
            for i, line in enumerate(f):
                if i >= limit:
                    break
                userId, movieId, tag, timestamp = line.strip().split(',', 3)
                data.append({
                    'userId': int(userId),
                    'movieId': int(movieId),
                    'tag': tag.strip(),
                    'timestamp': int(timestamp)
                })
        return data

    def get_tags(self):

        return [item['tag'] for item in self.data]

    def get_tags_by_movie(self, movie_id):

        return sorted(
            item['tag']
            for item in self.data
            if item['movieId'] == movie_id
        )

    def most_common_tags(self, n=10):

        counter = Counter(self.get_tags())
        return counter.most_common(n)


class Movies:

    def __init__(self, path, limit=1000):

        self.data = self._read_file(path, limit)

    def _read_file(self, path, limit):
        data = []
        with open(path, encoding='utf-8') as f:
            reader = csv.reader(f)
            next(reader)

            for i, row in enumerate(reader):
                if i >= limit:
                    break

                movieId, title, genres = row

                data.append({
                    'movieId': int(movieId),
                    'title': title,
                    'genres': genres.split('|')
                })
        return data

    def get_titles(self):

        return sorted(item['title'] for item in self.data)

    def get_genres(self):

        genres = set()
        for item in self.data:
            for genre in item['genres']:
                genres.add(genre)
        return sorted(genres)

    def movies_by_genre(self, genre):

        return sorted(
            item['title']
            for item in self.data
            if genre in item['genres']
        )

    def genre_distribution(self):

        counter = Counter()
        for item in self.data:
            for genre in item['genres']:
                counter[genre] += 1
        sorted_genres = dict(
            sorted(
            counter.items(),
            key=lambda x: x[1],
                reverse=True)
        )

        return sorted_genres


class Links:

    def __init__(self, path, limit=1000):

        self.data = self._read_file(path, limit)

    def _read_file(self, path, limit):

        data = []
        with open(path, encoding='utf-8') as f:
            next(f)
            for i, line in enumerate(f):
                if i >= limit:
                    break
                movieId, imdbId, tmdbId = line.strip().split(',')
                data.append({
                    'movieId': int(movieId),
                    'imdbId': imdbId,               
                    'tmdbId': int(tmdbId) if tmdbId else None
                })
        return data

    def get_imdb_id(self, movie_id):

        for item in self.data:
            if item['movieId'] == movie_id:
                return item['imdbId']
        return None

    def get_tmdb_id(self, movie_id):
        
        for item in self.data:
            if item['movieId'] == movie_id:
                return item['tmdbId']
        return None

class Tests:
    @staticmethod
    def setup_test_data():
        ratings = Ratings('ml-latest-small/ratings.csv')
        tags = Tags('ml-latest-small/tags.csv')
        movies = Movies('ml-latest-small/movies.csv')
        links = Links('ml-latest-small/links.csv')

        return ratings, tags, movies, links
    
    @staticmethod
    def test_ratings_get_ratings():
        ratings, _, _, _ = Tests.setup_test_data()
        result = ratings.get_ratings()

        assert isinstance(result, list), "Должен возвращаться список"

        if result:
            assert all(isinstance(r, float) for r in result)
        if result:
            assert all(0.5 <= r <= 5.0 for r in result)
    
    @staticmethod
    def test_ratings_get_movies_by_user():
        ratings, _, _, _ = Tests.setup_test_data()
        
        if ratings.data:
            user_id = ratings.data[0]['userId']
            result = ratings.get_movies_by_user(user_id)

            assert isinstance(result, list), "Должен возвращаться список"

            if result:
                assert all(isinstance(m, int) for m in result)
            
            assert result == sorted(result)

    @staticmethod
    def test_ratings_get_average_rating():
        ratings, _, _, _ = Tests.setup_test_data()
        result = ratings.get_average_rating()

        assert isinstance(result, float)

        assert 0.0 <= result <= 5.0
    
    @staticmethod
    def test_ratings_get_top_movies():
        ratings, _, _, _ = Tests.setup_test_data()
        result = ratings.get_top_movies()

        assert isinstance(result, list), "Должен возвращаться список"
        
        if result:
            assert all(isinstance(item, tuple) for item in result), "Элементы должны быть кортежами"
            assert all(len(item) == 2 for item in result), "Каждый кортеж должен иметь 2 элемента"
            assert all(isinstance(item[0], int) for item in result), "Первый элемент должен быть int"
            assert all(isinstance(item[1], float) for item in result), "Второй элемент должен быть float"
        
        if len(result) > 1:
            for i in range(len(result) - 1):
                assert result[i][1] >= result[i+1][1], "Список должен быть отсортирован по убыванию рейтинга"

    @staticmethod
    def test_tags_get_tags():
        _, tags, _, _ = Tests.setup_test_data()
        result = tags.get_tags()

        assert isinstance(result, list), "Должен возвращаться список"

        if result:
            assert all(isinstance(t, str) for t in result), "Все элементы должны быть str"

    @staticmethod
    def test_tags_get_tags_by_movie():
        _, tags, _, _ = Tests.setup_test_data()

        if tags.data:
            movie_id = tags.data[0]['movieId']
            result = tags.get_tags_by_movie(movie_id)
            
            assert isinstance(result, list), "Должен возвращаться список"
            
            if result:
                assert all(isinstance(t, str) for t in result), "Все элементы должны быть str"
            
            assert result == sorted(result), "Список должен быть отсортирован"

    @staticmethod
    def test_tags_most_common_tags():
        _, tags, _, _ = Tests.setup_test_data()
        result = tags.most_common_tags(5)
        
        assert isinstance(result, list), "Должен возвращаться список"
        
        if result:
            assert all(isinstance(item, tuple) for item in result), "Элементы должны быть кортежами"
            assert all(len(item) == 2 for item in result), "Каждый кортеж должен иметь 2 элемента"
            assert all(isinstance(item[0], str) for item in result), "Первый элемент должен быть str"
            assert all(isinstance(item[1], int) for item in result), "Второй элемент должен быть int"
        
        if len(result) > 1:
            for i in range(len(result) - 1):
                assert result[i][1] >= result[i+1][1], "Список должен быть отсортирован по убыванию частоты"

    @staticmethod
    def test_movies_get_genres():
        _, _, movies, _ = Tests.setup_test_data()
        result = movies.get_genres()
        
        assert isinstance(result, list), "Должен возвращаться список"

        if result:
            assert all(isinstance(g, str) for g in result), "Все элементы должны быть str"

        assert result == sorted(result), "Список должен быть отсортирован по алфавиту"
    
    @staticmethod
    def test_movies_movies_by_genre():
        """Тест метода movies_by_genre класса Movies."""
        _, _, movies, _ = Tests.setup_test_data()
        
        if movies.data and movies.data[0]['genres']:
            genre = movies.data[0]['genres'][0]
            result = movies.movies_by_genre(genre)
            
            assert isinstance(result, list), "Должен возвращаться список"
            
            if result:
                assert all(isinstance(m, str) for m in result), "Все элементы должны быть str"
            
            assert result == sorted(result), "Список должен быть отсортирован по алфавиту"
    
    @staticmethod
    def test_movies_genre_distribution():
        _, _, movies, _ = Tests.setup_test_data()
        result = movies.genre_distribution()
        
        assert isinstance(result, dict), "Должен возвращаться словарь"

        if result:
            for genre, count in result.items():
                assert isinstance(genre, str), "Ключи должны быть str"
                assert isinstance(count, int), "Значения должны быть int"
    
    @staticmethod
    def test_links_get_imdb_id():
        _, _, _, links = Tests.setup_test_data()
        
        if links.data:
            movie_id = links.data[0]['movieId']
            result = links.get_imdb_id(movie_id)
            
            assert result is None or isinstance(result, str), "Должен возвращаться str или None"
    
    @staticmethod
    def test_links_get_tmdb_id():
        _, _, _, links = Tests.setup_test_data()
        
        if links.data:
            movie_id = links.data[0]['movieId']
            result = links.get_tmdb_id(movie_id)

            assert result is None or isinstance(result, int), "Должен возвращаться int или None"

if __name__ == '__main__':
    pytest.main([__file__, '-v'])
