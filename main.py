from models.transaction import Transaction
from models.category import Category  # Импортируем новый класс

# Пример использования
if __name__ == "__main__":
    t1 = Transaction(100, "Food", "2023-10-25")
    print(t1)

    cat1 = Category("Salary", "income")
    print(cat1)