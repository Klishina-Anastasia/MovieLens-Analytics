
# Movie Ratings Project

Проект работает с датасетами фильмов, оценок и тегов (`ratings.csv`, `movies.csv`, `tags.csv`, `links.csv`).  
Классы для работы: `Ratings`, `Tags`, `Movies`, `Links`.  
Тесты написаны с использованием `pytest`.

## Установка

Убедитесь, что установлен Python 3.  
Установите зависимости:

```bash
pip install jupyter pytest
```

## Запуск в Jupyter Notebook

1. Запустите Jupyter:

```bash
jupyter notebook
```

2. В ноутбуке импортируйте классы:

```python
from main import Ratings, Tags, Movies, Links
```

3. Создайте объекты классов с указанием пути к CSV файлам:

```python
ratings = Ratings('ml-latest-small/ratings.csv')
movies = Movies('ml-latest-small/movies.csv')
tags = Tags('ml-latest-small/tags.csv')
links = Links('ml-latest-small/links.csv')
```

4. Используйте методы классов для анализа данных, например:

```python
ratings.get_average_rating()
movies.movies_by_genre('Comedy')
tags.most_common_tags(10)
links.get_imdb_id(1)
```

## Запуск тестов

В терминале:

```bash
pytest main.py -v
```
