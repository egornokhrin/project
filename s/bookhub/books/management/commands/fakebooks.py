import random
from django.core.management.base import BaseCommand
from books.models import Book
from django.utils import timezone
from datetime import timedelta

titles = [
    'Война и мир', 'Мастер и Маргарита', 'Преступление и наказание', '1984', 'Улисс', 'Анна Каренина',
    'Гарри Поттер и философский камень', 'Властелин колец', 'Три товарища', 'Тихий Дон',
    'Над пропастью во ржи', 'Записки из подполья', 'Доктор Живаго', 'Портрет Дориана Грея',
    'Великий Гэтсби', 'Шерлок Холмс', 'Дюна', 'Сто лет одиночества', 'Пикник на обочине', 'Айвенго',
]
authors = [
    'Лев Толстой', 'Михаил Булгаков', 'Фёдор Достоевский', 'Джордж Оруэлл', 'Джеймс Джойс',
    'Лев Толстой', 'Джоан Роулинг', 'Дж. Р. Р. Толкин', 'Эрих Мария Ремарк', 'Михаил Шолохов',
    'Джером Сэлинджер', 'Фёдор Достоевский', 'Борис Пастернак', 'Оскар Уайльд', 'Фрэнсис Скотт Фицджеральд',
    'Артур Конан Дойл', 'Фрэнк Герберт', 'Габриэль Гарсиа Маркес', 'Аркадий и Борис Стругацкие', 'Вальтер Скотт',
]
descriptions = [
    'Величайшее произведение мировой литературы.',
    'Книга, раскрывающая тайны человеческой души.',
    'Классика, которую стоит прочитать каждому.',
    'Захватывающий роман, не отпускающий до последней страницы.',
    'Роман о борьбе смысла и абсурда.',
    'История о любви, чести и предательстве.',
    'Магия, приключения и взросление в одном томе.',
    'Эпическая сага о дружбе и борьбе со злом.',
    'Произведение о молодости, надежде и разочарованиях.',
    'Глубокий психологический роман.',
]

class Command(BaseCommand):
    help = 'Создать тестовые книги для BookHub'

    def handle(self, *args, **options):
        Book.objects.all().delete()
        base_date = timezone.now().date() - timedelta(days=365*10)
        for i in range(30):
            title = random.choice(titles) + f' (Том {random.randint(1,4)})'
            author = random.choice(authors)
            description = random.choice(descriptions)
            published_date = base_date + timedelta(days=random.randint(0, 365*10))
            Book.objects.create(
                title=title,
                author=author,
                description=description,
                published_date=published_date
            )
        self.stdout.write(self.style.SUCCESS('Добавлено 30 тестовых книг!'))


