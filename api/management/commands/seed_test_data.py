from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from core.models import Branch, Process, Deal


class Command(BaseCommand):
    help = 'Seed test data: 3 branches, 5 processes, 10 deals'

    def handle(self, *args, **options):
        User = get_user_model()
        client, created = User.objects.get_or_create(
            username='client_user',
            defaults={'email': 'client@example.com', 'is_active': True}
        )
        if created:
            client.set_password('password')
            client.save()

        Deal.objects.all().delete()
        Process.objects.all().delete()
        Branch.objects.all().delete()

        branches = []
        for name, address in [
            ('Центральный филиал', 'ул. Ленина, 10'),
            ('Западный филиал', 'ул. Гагарина, 5'),
            ('Восточный филиал', 'ул. Победы, 15'),
        ]:
            branch = Branch.objects.create(name=name, address=address)
            branches.append(branch)

        processes = []
        process_data = [
            ('Создание сайта', branches[0]),
            ('Поддержка', branches[0]),
            ('Внедрение', branches[1]),
            ('Консалтинг', branches[1]),
            ('Доработка', branches[2]),
        ]
        for name, branch in process_data:
            process, _ = Process.objects.get_or_create(name=name, branch=branch)
            processes.append(process)

        Deal.objects.all().delete()
        deals = []
        deal_titles = [
            'Создание сайта',
            'Доработка дизайна',
            'Настройка CRM',
            'Разработка лендинга',
            'Поддержка проекта',
            'Оптимизация скорости',
            'Мобильная версия',
            'Аудит сайта',
            'Интеграция платежей',
            'Обновление контента',
        ]
        for i, title in enumerate(deal_titles):
            process = processes[i % len(processes)]
            deal, _ = Deal.objects.get_or_create(
                title=title,
                defaults={
                    'amount': 1000 + (i * 250),
                    'process': process,
                    'client': client,
                }
            )
            deals.append(deal)

        self.stdout.write(self.style.SUCCESS('Seeded:'))
        self.stdout.write(f'  Branches: {Branch.objects.count()}')
        self.stdout.write(f'  Processes: {Process.objects.count()}')
        self.stdout.write(f'  Deals: {Deal.objects.count()}')
        self.stdout.write(f'  Client user: {client.username}')
