employees = [
    {"name": "Alice", "tasks": [5, 7, 9], "department": "IT"},
    {"name": "Bob", "tasks": [2, 3, 4], "department": "Sales"},
    {"name": "Charlie", "tasks": [8, 7, 6], "department": "IT"},
    {"name": "Diana", "tasks": [9, 8, 10], "department": "Marketing"},
    {"name": "George", "tasks": [2, 7, 6], "department": "IT"},]


avg_employees = list(
    map(
        lambda emp: {
            "name": emp["name"],
            "department": emp["department"],
            "average_tasks": sum(emp["tasks"]) / len(emp["tasks"]),},
        employees,))

sorted_employees = sorted(
    avg_employees,
    key=lambda emp: emp["average_tasks"],
    reverse=True,)

top_employee = max(
    avg_employees,
    key=lambda emp: emp["average_tasks"],)

top_it_employees = list(
    filter(
        lambda emp: emp["department"] == "IT" and emp["average_tasks"] > 6,
        avg_employees,))

def print_rows(title, items):
    print(title)
    for item in items:
        print(f"  {item}")


print_rows("1) Average tasks:", avg_employees)
print_rows("\n2) Sorted (descending):", sorted_employees)
print(f"\n3) Top employee:\n  {top_employee}")
print_rows("\n4) IT with average_tasks > 6:", top_it_employees)