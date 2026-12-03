import tkinter as tk
from tkinter import messagebox
from database import (
    create_table,
    add_learner,
    get_all,
    update_mark,
    delete_learner
)

create_table()

root = tk.Tk()
root.title("Learner Success Desk")
root.geometry("900x600")
root.resizable(False, False)

//inputs
# Labels and Entry Boxes

tk.Label(root, text="Learner ID").grid(
    row=0, column=0, padx=5, pady=5
)

entry_id = tk.Entry(root)
entry_id.grid(row=0, column=1)

tk.Label(root, text="Learner Name").grid(
    row=1, column=0
)

entry_name = tk.Entry(root)
entry_name.grid(row=1, column=1)

tk.Label(root, text="Programme").grid(
    row=2, column=0
)

entry_programme = tk.Entry(root)
entry_programme.grid(row=2, column=1)

tk.Label(root, text="Quiz Mark").grid(
    row=3, column=0
)

entry_mark = tk.Entry(root)
entry_mark.grid(row=3, column=1)

tk.Label(root, text="Learner Type").grid(
    row=4, column=0
)

entry_type = tk.Entry(root)
entry_type.grid(row=4, column=1)

tk.Label(root, text="Registration Date").grid(
    row=5, column=0
)

entry_date = tk.Entry(root)
entry_date.grid(row=5, column=1)

status_label = tk.Label(
    root,
    text="Ready",
    fg="blue"
)

status_label.grid(
    row=7,
    column=0,
    columnspan=3,
    pady=10
)

record_list = tk.Listbox(
    root,
    width=90,
    height=15
)

record_list.grid(
    row=8,
    column=0,
    columnspan=6,
    padx=10,
    pady=10
)

ef add_record():

    valid, message = validate_inputs()

    if not valid:

        status_label.config(
            text=message,
            fg="red"
        )

        return

    data = (
        entry_id.get(),
        entry_name.get(),
        entry_programme.get(),
        int(entry_mark.get()),
        entry_type.get(),
        entry_date.get()
    )

    try:

        add_learner(data)

        status_label.config(
            text="Learner Added",
            fg="green"
        )

        refresh_records()

    except Exception as e:

        status_label.config(
            text=str(e),
            fg="red"
        )

 def find_record():

    learner_id = entry_id.get()

    found = False

    record_list.delete(0, tk.END)

    for learner in get_all():

        if learner[0] == learner_id:

            record_list.insert(
                tk.END,
                learner
            )

            status_label.config(
                text="Record Found",
                fg="green"
            )

            found = True

    if not found:

        status_label.config(
            text="Learner Not Found",
            fg="red"
        )       

        
def update_record():

    learner_id = entry_id.get()

    try:

        mark = int(
            entry_mark.get()
        )

        update_mark(
            learner_id,
            mark
        )

        refresh_records()

        status_label.config(
            text="Mark Updated",
            fg="green"
        )

    except:

        status_label.config(
            text="Invalid Mark",
            fg="red"
        )

def delete_record():

    learner_id = entry_id.get()

    answer = messagebox.askyesno(
        "Delete",
        "Delete this learner?"
    )

    if answer:

        delete_learner(
            learner_id
        )

        refresh_records()

        status_label.config(
            text="Record Deleted",
            fg="green"
        )

def show_summary():

    records = get_all()

    total = len(records)

    pass_count = 0
    risk_count = 0

    for learner in records:

        mark = learner[3]

        if mark >= 60:
            pass_count += 1
        else:
            risk_count += 1

    messagebox.showinfo(
        "Summary",
        f"""
Total Learners: {total}

PASS: {pass_count}

AT RISK: {risk_count}
"""
    )

tk.Button(
    root,
    text="Add",
    width=12,
    command=add_record
).grid(row=6, column=0)

tk.Button(
    root,
    text="Find By ID",
    width=12,
    command=find_record
).grid(row=6, column=1)

tk.Button(
    root,
    text="Update Mark",
    width=12,
    command=update_record
).grid(row=6, column=2)

tk.Button(
    root,
    text="Delete",
    width=12,
    command=delete_record
).grid(row=6, column=3)

tk.Button(
    root,
    text="Refresh",
    width=12,
    command=refresh_records
).grid(row=6, column=4)

tk.Button(
    root,
    text="Summary",
    width=12,
    command=show_summary
).grid(row=6, column=5    