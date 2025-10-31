import networkx as nx
import pandas as pd
from statistics import mean

# --- 1. Побудова графа логістичної мережі ---
G = nx.DiGraph()

edges = [
    ("Термінал 1", "Склад 1", 25),
    ("Термінал 1", "Склад 2", 20),
    ("Термінал 1", "Склад 3", 15),
    ("Термінал 2", "Склад 3", 15),
    ("Термінал 2", "Склад 4", 30),
    ("Термінал 2", "Склад 2", 10),
    ("Склад 1", "Магазин 1", 15),
    ("Склад 1", "Магазин 2", 10),
    ("Склад 1", "Магазин 3", 20),
    ("Склад 2", "Магазин 4", 15),
    ("Склад 2", "Магазин 5", 10),
    ("Склад 2", "Магазин 6", 25),
    ("Склад 3", "Магазин 7", 20),
    ("Склад 3", "Магазин 8", 15),
    ("Склад 3", "Магазин 9", 10),
    ("Склад 4", "Магазин 10", 20),
    ("Склад 4", "Магазин 11", 10),
    ("Склад 4", "Магазин 12", 15),
    ("Склад 4", "Магазин 13", 5),
    ("Склад 4", "Магазин 14", 10),
]

# Додаємо пропускні здатності
for u, v, c in edges:
    G.add_edge(u, v, capacity=c)

# --- 2. Додаємо суперджерело та суперсток ---
G.add_edge("Джерело", "Термінал 1", capacity=40)
G.add_edge("Джерело", "Термінал 2", capacity=50)

for i in range(1, 15):
    G.add_edge(f"Магазин {i}", "Сток", capacity=30)

# --- 3. Алгоритм Едмондса-Карпа ---
flow_value, flow_dict = nx.maximum_flow(G, "Джерело", "Сток", flow_func=nx.algorithms.flow.edmonds_karp)

# --- 4. Побудова таблиці результатів ---
rows = []
for terminal in ["Термінал 1", "Термінал 2"]:
    for store in [n for n in G.nodes if "Магазин" in n]:
        total_flow = 0
        for warehouse in [n for n in G.nodes if "Склад" in n]:
            if terminal in flow_dict and warehouse in flow_dict[terminal]:
                if warehouse in flow_dict and store in flow_dict[warehouse]:
                    flow = min(flow_dict[terminal][warehouse], flow_dict[warehouse][store])
                    total_flow += flow
        if total_flow > 0:
            rows.append([terminal, store, total_flow])

df = pd.DataFrame(rows, columns=["Термінал", "Магазин", "Фактичний Потік (од.)"])

# --- 5. Автоматичний аналіз результатів ---
total_by_terminal = df.groupby("Термінал")["Фактичний Потік (од.)"].sum()
lowest_stores = df.groupby("Магазин")["Фактичний Потік (од.)"].sum().nsmallest(3)
average_flow = mean(df["Фактичний Потік (од.)"])

analysis = []
analysis.append(f"🔹 Максимальний потік через систему: {flow_value} одиниць.\n")

# Який термінал забезпечує найбільший потік
max_terminal = total_by_terminal.idxmax()
analysis.append(f"1️⃣ Найбільший потік товарів проходить через {max_terminal} ({total_by_terminal[max_terminal]} од.).")

# Які маршрути — “вузькі місця”
min_edges = sorted(edges, key=lambda x: x[2])[:3]
narrow_links = ", ".join([f"{a} → {b} ({c} од.)" for a, b, c in min_edges])
analysis.append(f"2️⃣ Найвужчі маршрути з найменшою пропускною здатністю: {narrow_links}.")

# Які магазини отримують найменше
lowest_str = ", ".join([f"{i} ({v} од.)" for i, v in lowest_stores.items()])
analysis.append(f"3️⃣ Найменше товарів отримали: {lowest_str}.")

# Висновки
if total_by_terminal["Термінал 2"] > total_by_terminal["Термінал 1"]:
    analysis.append("4️⃣ Термінал 2 є ключовим вузлом мережі, що забезпечує більшість постачань.")
else:
    analysis.append("4️⃣ Термінал 1 має більший сумарний потік і є основним джерелом поставок.")

analysis.append(
    "5️⃣ Для підвищення ефективності логістики варто збільшити пропускну здатність вузьких маршрутів "
    "та розвантажити склади, через які проходить надмірна кількість потоків."
)

# --- 6. Вивід результатів у консоль ---
print("\n=== РЕЗУЛЬТАТИ РОЗРАХУНКУ МАКСИМАЛЬНОГО ПОТОКУ ===\n")
print(df.to_string(index=False))
print("\n=== АНАЛІЗ РЕЗУЛЬТАТІВ ===\n")
for line in analysis:
    print(line)

# --- 7. Збереження у README.txt ---
with open("README.txt", "w", encoding="utf-8") as f:
    f.write("# Логістична мережа: Аналіз максимального потоку\n\n")
    f.write("## Таблиця фактичних потоків:\n\n")
    f.write(df.to_string(index=False))
    f.write("\n\n## Аналітичний висновок:\n\n")
    for line in analysis:
        f.write(line + "\n")

print("\n✅ Звіт збережено у файлі README.txt")