import networkx as nx
import random
from datetime import datetime, timedelta

# Определяем задачи: 22 задачи
tasks = [
    {'id': 1, 'name': 'Проектирование архитектуры приложения', 'duration': 10},  # дни
    {'id': 2, 'name': 'Дизайн UI/UX (экраны регистрации, главный, настройки)', 'duration': 15},
    {'id': 3, 'name': 'Дизайн UI/UX (экраны платежей, истории, уведомлений)', 'duration': 12},
    {'id': 4, 'name': 'Настройка backend (сервер, БД, auth)', 'duration': 14},
    {'id': 5, 'name': 'Разработка API для аккаунта и регистрации', 'duration': 8},
    {'id': 6, 'name': 'Разработка мобильного UI для регистрации (iOS + Android)', 'duration': 12},
    {'id': 7, 'name': 'Интеграция регистрации (frontend-backend)', 'duration': 6},
    {'id': 8, 'name': 'Разработка API для методов оплаты', 'duration': 10},
    {'id': 9, 'name': 'Разработка мобильного UI для добавления карты', 'duration': 10},
    {'id': 10, 'name': 'Интеграция методов оплаты', 'duration': 7},
    {'id': 11, 'name': 'Разработка API для напоминаний и платежей', 'duration': 18},
    {'id': 12, 'name': 'Разработка мобильного UI для установки и отслеживания платежей', 'duration': 20},
    {'id': 13, 'name': 'Интеграция core функционала платежей', 'duration': 12},
    {'id': 14, 'name': 'Разработка системы уведомлений (push)', 'duration': 15},
    {'id': 15, 'name': 'Интеграция уведомлений', 'duration': 8},
    {'id': 16, 'name': 'Разработка API для истории и подписок', 'duration': 12},
    {'id': 17, 'name': 'Разработка мобильного UI для истории, подписок, уведомлений', 'duration': 18},
    {'id': 18, 'name': 'Интеграция истории и подписок', 'duration': 10},
    {'id': 19, 'name': 'Тестирование core функционала', 'duration': 20},
    {'id': 20, 'name': 'Тестирование дополнительных функций', 'duration': 15},
    {'id': 21, 'name': 'DevOps: настройка CI/CD, deployment', 'duration': 10},
    {'id': 22, 'name': 'Финальное тестирование и багфикс', 'duration': 12},
]

# Специальности (ресурсы): количество доступно (неисчерпаемо, но для scheduling - по 1 на тип, но параллель если разные)
# Типы ресурсов: Backend, Frontend_Mobile (для iOS+Android как один пул для упрощения), UIUX_Designer, QA, DevOps, PM (но PM не привязываем)
resource_types = ['Backend', 'MobileDev', 'Designer', 'QA', 'DevOps']

# Требования ресурсов для каждой задачи (сколько человек каждого типа)
resource_req = {
    1: {'Backend': 1, 'MobileDev': 0, 'Designer': 0, 'QA': 0, 'DevOps': 0},
    2: {'Backend': 0, 'MobileDev': 0, 'Designer': 1, 'QA': 0, 'DevOps': 0},
    3: {'Backend': 0, 'MobileDev': 0, 'Designer': 1, 'QA': 0, 'DevOps': 0},
    4: {'Backend': 1, 'MobileDev': 0, 'Designer': 0, 'QA': 0, 'DevOps': 1},
    5: {'Backend': 1, 'MobileDev': 0, 'Designer': 0, 'QA': 0, 'DevOps': 0},
    6: {'Backend': 0, 'MobileDev': 2, 'Designer': 0, 'QA': 0, 'DevOps': 0},  # 2 для iOS+Android параллель
    7: {'Backend': 1, 'MobileDev': 2, 'Designer': 0, 'QA': 0, 'DevOps': 0},
    8: {'Backend': 1, 'MobileDev': 0, 'Designer': 0, 'QA': 0, 'DevOps': 0},
    9: {'Backend': 0, 'MobileDev': 2, 'Designer': 0, 'QA': 0, 'DevOps': 0},
    10: {'Backend': 1, 'MobileDev': 2, 'Designer': 0, 'QA': 0, 'DevOps': 0},
    11: {'Backend': 1, 'MobileDev': 0, 'Designer': 0, 'QA': 0, 'DevOps': 0},
    12: {'Backend': 0, 'MobileDev': 2, 'Designer': 0, 'QA': 0, 'DevOps': 0},
    13: {'Backend': 1, 'MobileDev': 2, 'Designer': 0, 'QA': 0, 'DevOps': 0},
    14: {'Backend': 1, 'MobileDev': 1, 'Designer': 0, 'QA': 0, 'DevOps': 0},
    15: {'Backend': 1, 'MobileDev': 2, 'Designer': 0, 'QA': 0, 'DevOps': 0},
    16: {'Backend': 1, 'MobileDev': 0, 'Designer': 0, 'QA': 0, 'DevOps': 0},
    17: {'Backend': 0, 'MobileDev': 2, 'Designer': 0, 'QA': 0, 'DevOps': 0},
    18: {'Backend': 1, 'MobileDev': 2, 'Designer': 0, 'QA': 0, 'DevOps': 0},
    19: {'Backend': 0, 'MobileDev': 0, 'Designer': 0, 'QA': 2, 'DevOps': 0},
    20: {'Backend': 0, 'MobileDev': 0, 'Designer': 0, 'QA': 2, 'DevOps': 0},
    21: {'Backend': 0, 'MobileDev': 0, 'Designer': 0, 'QA': 0, 'DevOps': 1},
    22: {'Backend': 1, 'MobileDev': 1, 'Designer': 0, 'QA': 2, 'DevOps': 0},
}

# Предшественники (связи)
predecessors = {
    1: [],
    2: [1],
    3: [2],
    4: [1],
    5: [4],
    6: [2],
    7: [5, 6],
    8: [4, 7],
    9: [2],
    10: [8, 9],
    11: [4, 7],
    12: [3],
    13: [11, 12, 10],
    14: [11],
    15: [14, 13],
    16: [11],
    17: [3],
    18: [16, 17, 13],
    19: [13, 15],
    20: [18, 19],
    21: [4],
    22: [20, 21],
}

# Создаем граф
G = nx.DiGraph()
for task in tasks:
    G.add_node(task['id'], duration=task['duration'])
for task_id, preds in predecessors.items():
    for pred in preds:
        G.add_edge(pred, task_id)

# CPM для critical path
def calculate_cpm():
    # EST, EFT, LST, LFT
    for node in nx.topological_sort(G):
        est = max([G.nodes[p]['eft'] for p in G.predecessors(node)] or [0])
        G.nodes[node]['est'] = est
        G.nodes[node]['eft'] = est + G.nodes[node]['duration']

    critical_duration = max(G.nodes[n]['eft'] for n in G.nodes)

    for node in reversed(list(nx.topological_sort(G))):
        successors = list(G.successors(node))
        lft = min([G.nodes[s]['lst'] for s in successors] or [critical_duration])
        G.nodes[node]['lft'] = lft
        G.nodes[node]['lst'] = lft - G.nodes[node]['duration']
        G.nodes[node]['slack'] = G.nodes[node]['lft'] - G.nodes[node]['eft']  # total slack

    return critical_duration

critical_days = calculate_cpm()
print(f"Критический путь: {critical_days} рабочих дней")

# Эвристики приоритета
heuristics = {
    'SLK': lambda j: G.nodes[j]['slack'],  # по возрастанию slack (меньше slack - выше приоритет)
    'FREE': lambda j: min([G.nodes[i]['est'] for i in list(G.successors(j))] or [float('inf')]) - G.nodes[j]['eft'] if list(G.successors(j)) else 0,  # грубо, по возрастанию free slack
    'LST': lambda j: G.nodes[j]['lst'],
    'LFT': lambda j: G.nodes[j]['lft'],
    'LSTLFT': lambda j: G.nodes[j]['lst'] + G.nodes[j]['lft'],
    'GRPW': lambda j: G.nodes[j]['duration'] + sum(G.nodes[i]['duration'] for i in nx.descendants(G, j)),
    'LPT': lambda j: -G.nodes[j]['duration'],  # убывание
    'MIS': lambda j: -len(list(G.successors(j))),
    'GRD': lambda j: -G.nodes[j]['duration'] * sum(resource_req[j].values()),
    'GRWC': lambda j: -sum(resource_req[j].values()),
    'GCRWC': lambda j: - (sum(resource_req[j].values()) + sum(sum(resource_req[i].values()) for i in nx.descendants(G, j))),
    'ROT': lambda j: - (sum(resource_req[j].get(rt,0) for rt in resource_types) / G.nodes[j]['duration']) if G.nodes[j]['duration'] > 0 else 0,
}

def priority_heuristic(j, rule='SLK', ascending=True):
    val = heuristics[rule](j)
    return val if not ascending else -val if rule in ['LPT', 'MIS', 'GRD', 'GRWC', 'GCRWC', 'ROT'] else val

# Простой resource constrained scheduling с priority list
def schedule_with_priority(rule='SLK', ascending=True):
    time = 0
    completed = set()
    active = set()
    est_dict = {t['id']: 0 for t in tasks}  # initial
    start_times = {}
    finish_times = {}

    available_resources = {rt: float('inf') for rt in resource_types}  # неисчерпаемы, но для симуляции ограничиваем параллелизм? Нет, неисчерпаемы - значит unlimited
    # Поскольку ресурсы неисчерпаемы, scheduling сводится к CPM, длительность = critical
    # Но задача требует resource requirements, но поскольку unlimited, нет констрейнтов
    # Чтобы было интересно, предположим количество по фазе 3: Backend 1, Mobile (iOS+Android как 2), Designer 1, QA 1, DevOps 0.5~1
    # Ограничим реалистично

    available_resources = {'Backend': 1, 'MobileDev': 2, 'Designer': 1, 'QA': 2, 'DevOps': 1}  # на основе фазы 3

    current_usage = {rt: 0 for rt in resource_types}

    while len(completed) < len(tasks):
        # Eligible tasks: predecessors completed, not started
        eligible = [j for j in range(1, len(tasks)+1) if j not in completed and j not in active and all(p in completed for p in predecessors.get(j, []))]

        if not eligible:
            # advance time if no eligible
            if active:
                min_finish = min(finish_times[t] for t in active)
                time = min_finish
                # complete those finished
                newly_completed = [t for t in active if finish_times[t] <= time]
                for t in newly_completed:
                    for rt in resource_types:
                        current_usage[rt] -= resource_req[t].get(rt, 0)
                    completed.add(t)
                    active.remove(t)
                continue
            else:
                break

        # Sort eligible by priority
        if rule.startswith('random'):
            priority_list = sorted(eligible, key=lambda j: random.random())
        else:
            priority_list = sorted(eligible, key=lambda j: priority_heuristic(j, rule, ascending), reverse=False if ascending else True)  # higher priority first

        scheduled_this_step = False
        for j in priority_list:
            req = resource_req[j]
            can_start = all(current_usage[rt] + req.get(rt,0) <= available_resources[rt] for rt in resource_types)
            if can_start:
                est = max([finish_times[p] for p in predecessors.get(j, []) if p in completed] or [time])
                start = max(time, est)
                start_times[j] = start
                finish_times[j] = start + tasks[j-1]['duration']
                for rt in resource_types:
                    current_usage[rt] += req.get(rt, 0)
                active.add(j)
                scheduled_this_step = True

        if not scheduled_this_step and active:
            # advance to next event
            min_finish = min(finish_times[t] for t in active)
            time = min_finish
            newly_completed = [t for t in active if finish_times[t] <= time]
            for t in newly_completed:
                for rt in resource_types:
                    current_usage[rt] -= resource_req[t].get(rt, 0)
                completed.add(t)
                active.remove(t)
        else:
            time += 1  # day by day if something scheduled

    project_duration = max(finish_times.values()) if finish_times else 0
    return project_duration, start_times, finish_times

# Тестируем разные эвристики
rules = list(heuristics.keys()) + ['random1', 'random2', 'random3', 'random4', 'random5']

best_duration = float('inf')
best_rule = None
best_schedules = None

for rule in rules:
    random.seed(42 + rules.index(rule))  # reproducible
    duration, starts, finishes = schedule_with_priority(rule if rule not in heuristics else rule, ascending=True)
    print(f"Rule {rule}: duration {duration} days")
    if duration < best_duration:
        best_duration = duration
        best_rule = rule
        best_schedules = (starts, finishes)

print(f"Best rule: {best_rule} with {best_duration} working days")

# Натяжка на календарь: 8ч/день, 5 дней/неделя
start_date = datetime(2026, 1, 12)  # предположим старт понедельник после новогодних (текущая дата 26.12.2025)

def working_days_to_calendar(days):
    current = start_date
    working_added = 0
    while working_added < days:
        if current.weekday() < 5:  # Mon-Fri
            working_added += 1
        if working_added >= days:
            break
        current += timedelta(days=1)
    return current

project_end = working_days_to_calendar(best_duration)

print(f"Project start: {start_date.strftime('%Y-%m-%d')}")
print(f"Project end: {project_end.strftime('%Y-%m-%d')}")

# Этапы (группировка)
stages = {
    'Дизайн': max(best_schedules[1].get(3,0), best_schedules[1].get(2,0)) + max(tasks[2-1]['duration'], tasks[1]['duration']),  # approx
    'Core разработка': best_schedules[1].get(13,0) + tasks[12]['duration'],
    'Тестирование': best_schedules[1].get(22,0) + tasks[21]['duration'],
}

print("Этапы approx ends:", stages)
