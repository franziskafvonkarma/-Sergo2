class ScheduleManager:
    """Класс для управления расписанием дня"""
    
    def __init__(self):
        """Инициализация расписания"""
        self.schedule = {
            1: {
                "title": "Утро",
                "tasks": ["Проснуться", "Почистить зубы", "Зарядка", "Завтрак"]
            },
            2: {
                "title": "Полдень", 
                "tasks": ["Уборка", "Стирка"]
            },
            3: {
                "title": "День",
                "tasks": ["Досуг", "Прогулка", "Обед"]
            },
            4: {
                "title": "Вечер",
                "tasks": ["Подготовка ко сну", "Душ", "Просмотр сериала/фильма"]
            },
            5: {
                "title": "Ночь",
                "tasks": ["Сон"]
            }
        }
    
    def show_all_schedule(self):
        """Показать всё расписание"""
        print("=" * 50)
        print("ПОЛНОЕ РАСПИСАНИЕ ДНЯ".center(50))
        print("=" * 50)
        
        for key, value in self.schedule.items():
            print(f"\n{value['title'].upper()}:")
            for i, task in enumerate(value['tasks'], 1):
                print(f"  {i}. {task}")
        
        total_tasks = sum(len(value['tasks']) for value in self.schedule.values())
        print(f"\nВсего задач на день: {total_tasks}")
        print("=" * 50)
    
    def add_task(self, time_key, task):
        """Добавить задачу в указанное время дня"""
        if time_key in self.schedule:
            self.schedule[time_key]['tasks'].append(task)
            print(f"✓ Задача '{task}' добавлена в '{self.schedule[time_key]['title']}'")
            return True
        else:
            print(f"✗ Ошибка: Время с ключом {time_key} не существует")
            return False
    
    def remove_task(self, time_key, task_index):
        """Удалить задачу по индексу из указанного времени дня"""
        if time_key in self.schedule:
            if 0 <= task_index < len(self.schedule[time_key]['tasks']):
                removed_task = self.schedule[time_key]['tasks'].pop(task_index)
                print(f"✓ Задача '{removed_task}' удалена из '{self.schedule[time_key]['title']}'")
                return True
            else:
                print(f"✗ Ошибка: Задачи с индексом {task_index} не существует")
                return False
        else:
            print(f"✗ Ошибка: Время с ключом {time_key} не существует")
            return False
    
    def get_recommendation(self, time_key):
        """Получить рекомендацию для указанного времени дня"""
        recommendations = {
            1: "Начните день с позитивным настроем!",
            2: "Включите музыку, чтобы уборка была веселее!",
            3: "Не забывайте пить воду в течение дня!",
            4: "Избегайте яркого света перед сном!",
            5: "Спите 7-8 часов для хорошего самочувствия!"
        }
        
        return recommendations.get(time_key, "У вас всё отлично! Продолжайте в том же духе!")
    
    def count_tasks(self):
        """Посчитать общее количество задач в расписании"""
        return sum(len(value['tasks']) for value in self.schedule.values())
    
    def find_task(self, task_name):
        """Найти задачу в расписании"""
        results = []
        for key, value in self.schedule.items():
            for task in value['tasks']:
                if task_name.lower() in task.lower():
                    results.append((key, value['title'], task))
        
        return results


def show_schedule():
    """Функция для отображения расписания дня с использованием класса ScheduleManager"""
    
    schedule_manager = ScheduleManager()
    
    print("=" * 40)
    print("РАСПИСАНИЕ ДНЯ".center(40))
    print("=" * 40)
    
    while True:
        print("\nВыберите пункт меню:")
        print("-" * 40)
        print("1. Показать выбранное время дня")
        print("2. Показать полное расписание")
        print("3. Добавить задачу")
        print("4. Удалить задачу")
        print("5. Статистика расписания")
        print("6. Найти задачу")
        print("0. Выход")
        print("-" * 40)
        
        try:
            menu_choice = int(input("Ваш выбор (0-6): "))
            
            if menu_choice == 0:
                print("\nДо свидания! Хорошего дня!")
                break
                
            elif menu_choice == 1:
                # Оригинальный функционал выбора времени дня
                print("\nВыберите время дня:")
                for key, value in schedule_manager.schedule.items():
                    print(f"{key}. {value['title']}")
                print("0. Назад")
                
                time_choice = int(input("Ваш выбор: "))
                
                if time_choice == 0:
                    continue
                elif time_choice in schedule_manager.schedule:
                    selected = schedule_manager.schedule[time_choice]
                    print("\n" + "=" * 40)
                    print(f"{selected['title'].upper()}".center(40))
                    print("=" * 40)
                    print("Задачи:")
                    
                    for i, task in enumerate(selected['tasks'], 1):
                        print(f"  {i}. {task}")
                    
                    print(f"\nРекомендация: {schedule_manager.get_recommendation(time_choice)}")
                    print("=" * 40)
                    
                    input("\nНажмите Enter, чтобы продолжить...")
                else:
                    print("\nОшибка: Неверный выбор!")
                    
            elif menu_choice == 2:
                # Показать полное расписание
                schedule_manager.show_all_schedule()
                input("\nНажмите Enter, чтобы продолжить...")
                
            elif menu_choice == 3:
                # Добавить задачу
                print("\nВ какое время дня добавить задачу?")
                for key, value in schedule_manager.schedule.items():
                    print(f"{key}. {value['title']}")
                
                try:
                    time_key = int(input("Выберите время (1-5): "))
                    if time_key in schedule_manager.schedule:
                        task = input("Введите задачу: ").strip()
                        if task:
                            schedule_manager.add_task(time_key, task)
                        else:
                            print("✗ Ошибка: Задача не может быть пустой")
                    else:
                        print("✗ Ошибка: Неверный выбор времени")
                except ValueError:
                    print("✗ Ошибка: Введите число!")
                    
            elif menu_choice == 4:
                # Удалить задачу
                print("\nИз какого времени дня удалить задачу?")
                for key, value in schedule_manager.schedule.items():
                    print(f"{key}. {value['title']}")
                
                try:
                    time_key = int(input("Выберите время (1-5): "))
                    if time_key in schedule_manager.schedule:
                        print(f"\nЗадачи в '{schedule_manager.schedule[time_key]['title']}':")
                        for i, task in enumerate(schedule_manager.schedule[time_key]['tasks'], 1):
                            print(f"{i}. {task}")
                        
                        task_index = int(input("Введите номер задачи для удаления: ")) - 1
                        schedule_manager.remove_task(time_key, task_index)
                    else:
                        print("✗ Ошибка: Неверный выбор времени")
                except (ValueError, IndexError):
                    print("✗ Ошибка: Введите корректный номер задачи!")
                    
            elif menu_choice == 5:
                # Статистика
                print("\n" + "=" * 40)
                print("СТАТИСТИКА РАСПИСАНИЯ".center(40))
                print("=" * 40)
                
                total_tasks = schedule_manager.count_tasks()
                print(f"Всего задач в расписании: {total_tasks}")
                
                print("\nКоличество задач по времени дня:")
                for key, value in schedule_manager.schedule.items():
                    task_count = len(value['tasks'])
                    print(f"  {value['title']}: {task_count} задач")
                
                print("=" * 40)
                input("\nНажмите Enter, чтобы продолжить...")
                
            elif menu_choice == 6:
                # Поиск задачи
                search_term = input("\nВведите название задачи для поиска: ").strip()
                if search_term:
                    results = schedule_manager.find_task(search_term)
                    if results:
                        print("\nНайденные задачи:")
                        for time_key, time_title, task in results:
                            print(f"  • {task} ({time_title})")
                    else:
                        print("Задачи не найдены")
                else:
                    print("Введите текст для поиска")
                    
                input("\nНажмите Enter, чтобы продолжить...")
                
            else:
                print("\nОшибка: Выберите число от 0 до 6!")
                
        except ValueError:
            print("\nОшибка: Введите число!")


# Запуск программы
if __name__ == "__main__":
    show_schedule()