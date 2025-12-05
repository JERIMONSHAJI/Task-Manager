import sqlite3
DB="todo.db"
conn = sqlite3.connect(DB)
c = conn.cursor()

def database() :
    c.execute('''CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task TEXT NOT NULL,
    status INTEGER DEFAULT 0
    )''')

def addtask() :
    task = input("Enter task: ")
    c.execute("""INSERT INTO tasks (task)
    values (?)""",(task,))
    conn.commit()

def viewtask() :
    tasks = c.execute('SELECT * FROM tasks').fetchall()
    if not tasks:
        print("No tasks found")
        return tasks
    print(f"{'ID':<3} {'Task':<25} {'Status':<10}")
    print("-"*50)
    for task in tasks :
        status ="Finished" if task[2]==1 else "Pending"
        print(f"{task[0]:<3} {task[1][:25]:<25} {status:<10}")
    print("-"*50)
    return tasks

def complete() :
    tasks = viewtask()
    if not tasks:
        return
    for task in tasks :
        if task[2]==1 :
            count=1
        else :
            count=0
            break
    if count==0 :
        ch = int(input("Enter the id of the task to mark as complete:"))
        for task in tasks :
            if ch==task[0] and task[2]!=1:
                c.execute("""UPDATE tasks SET status=1 WHERE id=?""", (ch,))
                conn.commit()
                print("Task marked as complete")
                break
            else :
                continue
        else :
            print("Invalid task ID or the task is already complete")
    else :
        print("Every task is completed")

def delete() :
    tasks = viewtask()
    if not tasks:
        return
    ch=int(input("Enter the id of the task to delete:"))
    for task in tasks :
        if ch==task[0]:
            c.execute("""DELETE FROM tasks WHERE id=?""",(ch,))
            conn.commit()
            print("Task deleted")
            break
        else :
            continue
    else :
        print("Invalid task ID")

def main():
    database()
    while True:
        print("1. Add task")
        print("2. View tasks")
        print("3. Complete tasks")
        print("4. Delete task")
        print("5. Exit")
        choice = int(input("Enter choice:"))
        if choice==1 :
            addtask()
        elif choice==2 :
            viewtask()
        elif choice==3 :
            complete()
        elif choice==4 :
            delete()
        elif choice==5 :
            exit()
        else:
            print("Invalid choice")
if __name__ == "__main__":
    main()