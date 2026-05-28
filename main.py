import json
import os
import argparse
from datetime import datetime

EXPENSES_FILE = "expense.json"

def load_expenses():
    if not os.path.exists(EXPENSES_FILE):
        return []
    try:
        with open(EXPENSES_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
            if not isinstance(data, list):
                return []
            return data
    except (json.JSONDecodeError, IOError):
        return []
    

def save_expenses(expenses):
    with open(EXPENSES_FILE, 'w', encoding='utf-8') as f:
        json.dump(expenses, f)


def add(description, amount):
    expenses = load_expenses()

    next_id = max((e.get('id', 0) for e in expenses), default=0) + 1
    new_entry = {
        'id': next_id,
        'description': description,
        'amount': '$' + str(amount),
        'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    expenses.append(new_entry)
    save_expenses(expenses)
    print(f"Expense added successfully (ID: {next_id})")


def show():
    expenses = load_expenses()
    if not expenses:
        print("Нет записей о расходах")
        return
    print(f"{'ID':<4} {'Дата':<20} {'Описание':<10} {'Сумма':<10}")
    for e in expenses:
        print(f"{e['id']:<4} {e['date']:<20} {e['description']:<10} {e['amount']:<10}")


def summary(month=None):
    expenses = load_expenses()
    monthes = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
    if not expenses:
        print("Нет записей")
        return
    total = 0
    for e in expenses:
        amount_str = e['amount']
        amount_value = int(amount_str[1:])
        if month is not None:
            date_part = e['date'].split()[0]
            try:
                exp_month = int(date_part.split('-')[1])
                if exp_month != month:
                    continue
            except (IndexError, ValueError):
                continue
        total += amount_value
    if month is None:
        print(f"Total expenses: ${total}")
    else:
        print(f"Total expenses for {monthes[month-1]}: ${total}")


def delete(entry_id):
    expenses = load_expenses()
    new_expenses = [e for e in expenses if e.get('id') != entry_id]
    if len(new_expenses) == len(expenses):
        print(f"ID {entry_id} doesn't exist")
    else:
        save_expenses(new_expenses)
        print('Expense deleted successfully')


def main():
    parser = argparse.ArgumentParser(description='Expense Tracker')
    subparsers = parser.add_subparsers(dest='command', required=True)

    parser_add = subparsers.add_parser('add', help='Добавить расход')
    parser_add.add_argument('--description', required=True, help='Описание')
    parser_add.add_argument('--amount', required=True, help='Сумма')

    parser_list = subparsers.add_parser('list', help='Просмотреть расходы')

    parser_summary = subparsers.add_parser('summary', help='Сумма расходов')
    parser_summary.add_argument('--month', type=int, help='Номер месяца')

    parser_delete = subparsers.add_parser('delete', help='Удалить запись')
    parser_delete.add_argument('--id', type=int, required=True, help='Номер')

    args = parser.parse_args()

    if args.command == 'add':
        add(args.description, args.amount)
    elif args.command == 'list':
        show()
    elif args.command == 'summary':
        summary(month=args.month if hasattr(args, 'month') else None)
    elif args.command == 'delete':
        delete(args.id)


if __name__ == "__main__":
    main()