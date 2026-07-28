#!/usr/bin/env python3
import argparse
import shutil
import sqlite3
import datetime


def store_tasks(task: list) -> None:
    cursor = db.cursor()
    cursor.execute(
        "create table if not exists Tasks(date, id, task_name, priority, complete, notes)"
    )
    cursor.execute(
        "insert into Tasks values (?, ?, ?, ?, ?, ?)",
        (
            datetime.datetime.now().strftime("%H:%M:%S"),
            task[0],
            task[1],
            task[2],
            task[3],
            task[4],
        ),
    )
    db.commit()
    cursor.close()


def get_stored_data() -> list:
    cursor = db.cursor()
    data: list = []

    try:
        for row in cursor.execute("select * from Tasks"):
            for item in range(len(row)):
                data.append(row[item])
        cursor.close()
    except sqlite3.OperationalError:
        print("There is not tasks to show. !")
    return data


def init() -> None:
    global db, parser, header_columns_names, args, cols, rows

    db = sqlite3.connect("tasks.db")
    cols, rows = shutil.get_terminal_size()

    header_columns_names = ["Date", "ID", "Task", "Priority", "Complete", "Notes"]

    parser = argparse.ArgumentParser(description="Todo-list cli app")
    parser.add_argument("--id", default="0", help="Task id.")
    parser.add_argument("--task", help="Task name, but the task between qoutes \"\" or '' ")
    parser.add_argument("--priority", default=1, type=int, help="Priority of task.")
    parser.add_argument(
        "--complete",
        default="❌",
        type=str,
        help="Is the task complete?",
    )
    parser.add_argument("--notes")
    parser.add_argument(
        "--show_tasks",
        action="store_true",
        help="Show all stored tasks.",
    )

    args = parser.parse_args()

    if args.task and not args.show_tasks:
        store_tasks(
            [
                "" if args.id is None else args.id,
                args.task,
                str(args.priority),
                args.complete,
                "None" if args.notes is None else args.notes,
            ]
        )


def divide(items_row: list) -> None:
    global space_between_items

    items_list_length = len(items_row)
    space_between_items = round(cols / items_list_length) - 4

    for i, item in enumerate(items_row):
        print(f"{item}", end="")
        if i == items_list_length - 1:
            print("")
            break
        print(" " * space_between_items, end="")


def fill_tasks(data: list): # Edit the logic by my assistant
    items_per_row = len(header_columns_names)

    for i, item in enumerate(data):
        print(f"{item} ", end="")
        if (i + 1) % items_per_row == 0:
            print("")
        else:
            print(" " * (space_between_items - 1), end="")


def print_tasks() -> None:
    print("-" * cols, end="")
    divide(header_columns_names)
    print("-" * cols, end="")
    fill_tasks(get_stored_data())


if __name__ == "__main__":
    init()
    if args.show_tasks:
        print_tasks()