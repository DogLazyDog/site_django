from first_site.models import Employee, Team

team_1 = Team(name='Разработка', budget=700000, office=101, description='Здесь идёт разработка.')
team_1.save()

# Создаем и сохраняем каждого сотрудника
employee1 = Employee(name='Иван Иванов', age=35, grade='Бухгалтер', salary=75000, team=team_1)
employee1.save()

employee2 = Employee(name='Мария Петрова', age=28, grade='Программист', salary=85000, team=team_1)
employee2.save()

employee3 = Employee(name='Анна Сидорова', age=42, grade='Менеджер', salary=70000, team=team_1)
employee3.save()

employee4 = Employee(name='Павел Николаев', age=31, grade='Аналитик', salary=80000, team=team_1)
employee4.save()

employee5 = Employee(name='Ольга Иванова', age=38, grade='Дизайнер', salary=72000, team=team_1)
employee5.save()