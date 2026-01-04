from pulp import LpProblem, LpMaximize, LpVariable, lpSum, LpStatus, value


def main():
    # 1) Створюємо задачу: максимізувати загальну кількість напоїв
    model = LpProblem("Beverage_Production_Optimization", LpMaximize)

    # 2) Змінні (кількість одиниць продукції)
    lemonade = LpVariable("Lemonade", lowBound=0, cat="Integer")
    juice = LpVariable("Fruit_Juice", lowBound=0, cat="Integer")

    # 3) Цільова функція
    model += lemonade + juice, "Total_Products"

    # 4) Обмеження ресурсів:
    # Вода: 2*лимонад + 1*сік <= 100
    model += 2 * lemonade + 1 * juice <= 100, "Water"

    # Цукор: 1*лимонад <= 50
    model += 1 * lemonade <= 50, "Sugar"

    # Лимонний сік: 1*лимонад <= 30
    model += 1 * lemonade <= 30, "Lemon_Juice"

    # Фруктове пюре: 2*сік <= 40
    model += 2 * juice <= 40, "Fruit_Puree"

    # 5) Розв'язання
    model.solve()

    print("=== Production optimization (PuLP) ===")
    print("Status:", LpStatus[model.status])
    print("Lemonade:", int(value(lemonade)))
    print("Fruit Juice:", int(value(juice)))
    print("Total:", int(value(model.objective)))

    # Додатково: перевірка використання ресурсів
    l = int(value(lemonade))
    j = int(value(juice))
    print("\nResource usage:")
    print("Water used:", 2 * l + 1 * j, "/ 100")
    print("Sugar used:", 1 * l, "/ 50")
    print("Lemon juice used:", 1 * l, "/ 30")
    print("Fruit puree used:", 2 * j, "/ 40")


if __name__ == "__main__":
    main()
