# PROGRAM STRUKTUR DATA TREE - ORGANISASI AKADEMIK


# 7.1 STRUKTUR DATA (NODE)
class Node:
    def __init__(self, id, name, level, extra=None, parent=None):
        self.id = id
        self.name = name
        self.level = level
        self.extra = extra
        self.parent = parent
        self.children = []

root = None

LEVEL_LABELS = {
    1: "University",
    2: "Faculty",
    3: "Study Program",
    4: "Lecturer",
    5: "Student"
}

# 7.3 FINDBYID
def find_by_id(node, target_id):
    if node is None:
        return None

    if node.id == target_id:
        return node

    for child in node.children:
        found = find_by_id(child, target_id)

        if found is not None:
            return found

    return None


# 7.4 INSERTNODE
def insert_node():
    print("\n=== INSERT NODE ===")

    parent_id = input("Parent ID: ").strip()
    new_id = input("New ID: ").strip()
    new_name = input("New name: ").strip()

    if not new_id or not new_name:
        print("Input must not be empty.")
        return

    try:
        new_level = int(input("Level (2-5): "))
    except ValueError:
        print("Level must be an integer.")
        return

    extra = None

    if new_level in (3, 5):
        extra_input = input(
            "Extra (degree level / semester): "
        ).strip()

        if not extra_input:
            print("Extra value must not be empty.")
            return

        extra = extra_input

    parent = find_by_id(root, parent_id)

    if parent is None:
        print("Parent not found.")
        return

    if new_level != parent.level + 1:
        print("Invalid level for this parent.")
        return

    existing = find_by_id(root, new_id)

    if existing is not None:
        print("ID already used.")
        return

    # Validasi jenis level sesuai rancangan Tree.
    if new_level not in LEVEL_LABELS:
        print("Invalid level.")
        return

    # Extra hanya digunakan untuk Program Studi dan Mahasiswa.
    if new_level == 3 and not extra:
        print("Degree level is required for Study Program.")
        return

    if new_level == 5:
        if extra is None:
            print("Semester is required for Student.")
            return
        try:
            extra = int(extra)
        except ValueError:
            print("Semester must be an integer.")
            return

    new_node = Node(new_id, new_name, new_level, extra, parent)
    parent.children.append(new_node)

    print("Node added successfully.")


# 7.5 SEARCHOPERATION DAN SEARCHNODE
def search_node(node, keyword, results):
    if node.id == keyword or node.name.lower() == keyword.lower():
        results.append(node)

    for child in node.children:
        search_node(child, keyword, results)


def search_operation():
    print("\n=== SEARCH NODE ===")

    keyword = input("Enter ID or name: ").strip()

    if not keyword:
        print("Keyword must not be empty.")
        return

    results = []
    search_node(root, keyword, results)

    if not results:
        print("Data not found.")
    else:
        print("\nSearch results:")
        for node in results:
            print(
                f"ID: {node.id} | "
                f"Name: {node.name} | "
                f"Level: {LEVEL_LABELS[node.level]}"
            )



# 7.6 UPDATENODE
def update_node():
    print("\n=== UPDATE NODE ===")

    target_id = input("Enter ID to update: ").strip()
    node = find_by_id(root, target_id)

    if node is None:
        print("Node not found.")
        return

    new_name = input("New name: ").strip()

    if not new_name:
        print("Name must not be empty.")
        return

    new_extra = node.extra

    # Extra hanya diminta untuk level yang memiliki atribut tambahan.
    if node.level in (3, 5):
        extra_input = input("New extra value: ").strip()

        if not extra_input:
            print("Extra value must not be empty.")
            return

        if node.level == 5:
            try:
                new_extra = int(extra_input)
            except ValueError:
                print("Semester must be an integer.")
                return
        else:
            new_extra = extra_input

    node.name = new_name
    node.extra = new_extra

    print("Node updated successfully.")


# 7.7 DELETENODE
def delete_node():
    print("\n=== DELETE NODE ===")

    target_id = input("Enter ID to delete: ").strip()
    node = find_by_id(root, target_id)

    if node is None:
        print("Node not found.")
        return

    if node is root:
        print("Root cannot be deleted.")
        return

    # Melepaskan node dari daftar children milik parent.
    # Seluruh keturunan ikut terlepas dari Tree.
    node.parent.children.remove(node)
    node.parent = None

    print("Node and all its descendants deleted.")


# 7.8 DISPLAYTREE
def display_tree(node, depth):
    if node is None:
        return

    indentation = " " * (depth * 2)
    level_label = LEVEL_LABELS[node.level]

    details = (
        f"{indentation}{level_label}: "
        f"{node.id} - {node.name}"
    )

    if node.extra is not None:
        details += f" (Extra: {node.extra})"

    print(details)

    for child in node.children:
        display_tree(child, depth + 1)


# 7.9 TRACEPATH
def trace_path():
    print("\n=== TRACE PATH ===")

    target_id = input("Enter ID: ").strip()
    node = find_by_id(root, target_id)

    if node is None:
        print("Node not found.")
        return

    current = node

    print("\nPath from selected node to university:")

    while current is not None:
        level_label = LEVEL_LABELS[current.level]
        print(f"{level_label}: {current.name}")
        current = current.parent


# 7.10 COUNTMEMBERS DAN COUNTBYLEVEL
def count_by_level(node, target_level):
    total = 0

    if node.level == target_level:
        total = 1

    for child in node.children:
        total += count_by_level(child, target_level)

    return total


def count_members():
    print("\n=== COUNT MEMBERS ===")

    target_id = input("Enter parent ID: ").strip()

    try:
        target_level = int(
            input("Count level (4 = Lecturer, 5 = Student): ")
        )
    except ValueError:
        print("Target level must be an integer.")
        return

    node = find_by_id(root, target_id)

    if node is None:
        print("Node not found.")
        return

    if (
        (target_level != 4 and target_level != 5)
        or target_level <= node.level
    ):
        print("Invalid count target.")
        return

    total = count_by_level(node, target_level)

    print(
        f"Total {LEVEL_LABELS[target_level]} "
        f"under {node.name}: {total}"
    )


# 7.2 PROGRAM UTAMA
def main():
    global root

    university_name = input("Enter university name: ").strip()

    while not university_name:
        print("University name must not be empty.")
        university_name = input("Enter university name: ").strip()

    # Membuat root dengan level 1.
    root = Node(
        university_name,
        university_name,
        1,
        None,
        None
    )

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Insert Node")
        print("2. Search Node")
        print("3. Update Node")
        print("4. Delete Node")
        print("5. Display Tree")
        print("6. Trace Path")
        print("7. Count Members")
        print("0. Exit")
        print("================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            insert_node()

        elif choice == "2":
            search_operation()

        elif choice == "3":
            update_node()

        elif choice == "4":
            delete_node()

        elif choice == "5":
            print("\n=== TREE STRUCTURE ===")
            display_tree(root, 0)

        elif choice == "6":
            trace_path()

        elif choice == "7":
            count_members()

        elif choice == "0":
            print("Program finished.")
            break

        else:
            print("Invalid choice.")


# Menjalankan program utama.
if __name__ == "__main__":
    main()