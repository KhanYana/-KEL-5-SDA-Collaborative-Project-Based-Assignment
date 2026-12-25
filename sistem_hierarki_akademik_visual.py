# CARA BACA FILE INI
# - Baris kode asli tidak diubah. Selain komentar, ada fitur gambar [TAMBAHAN].
# - Komentar berlabel [DOSEN] = bagian yang rawan ditanya.
# - Komentar berlabel [CATATAN] = hal yang perlu diperhatikan (tidak diperbaiki).
#
# PETA PROGRAM
#   Node            : bentuk satu "kotak" data di Tree
#   find_by_id      : cari kotak berdasarkan ID (dipakai hampir semua fitur)
#   insert_node     : tambah data
#   search_*        : cari berdasarkan ID atau nama
#   update_node     : ubah data
#   delete_node     : hapus data beserta semua di bawahnya
#   display_tree    : tampilkan pohon bertingkat
#   trace_path      : telusuri dari bawah ke universitas
#   count_*         : hitung dosen atau mahasiswa di satu cabang
#   main            : buat root, lalu jalankan menu berulang
# PROGRAM STRUKTUR DATA TREE - ORGANISASI AKADEMIK

# [TAMBAHAN] Library untuk menggambar. Pasang dulu: pip install matplotlib
# Bagian berlabel [TAMBAHAN] TIDAK ada di kode asli laporan.
import textwrap
import matplotlib.pyplot as plt


# 3.4.1 STRUKTUR DATA (NODE)
# ====================================================================
# BAGIAN 1 - STRUKTUR DATA
# Node itu ibarat satu kotak di bagan organisasi.
# ====================================================================
class Node:
    # __init__ otomatis jalan setiap kali Node baru dibuat.
    # extra=None dan parent=None artinya boleh tidak diisi (ada nilai default).
    def __init__(self, id, name, level, extra=None, parent=None):
        # id     : kode unik (contoh: FST, TIF, D001, M001)
        self.id = id
        # name   : nama yang ditampilkan
        self.name = name
        # level  : tingkat 1-5 (Universitas sampai Mahasiswa)
        self.level = level
        # extra  : info tambahan. Prodi = jenjang (S1), Mahasiswa = semester
        self.extra = extra
        # [DOSEN] parent : penunjuk ke atasan. Dipakai trace_path dan delete_node.
        self.parent = parent
        # [DOSEN] children : list berisi anak-anak node. Pakai list karena
        # jumlah anak boleh berapa saja (General Tree, bukan Binary Tree).
        self.children = []

# root = puncak pohon. Masih kosong, baru diisi di main().
root = None

# Kamus (dictionary) untuk mengubah angka level menjadi nama tingkat.
LEVEL_LABELS = {
    1: "University",
    2: "Faculty",
    3: "Study Program",
    4: "Lecturer",
    5: "Student"
}

# 3.4.3 FINDBYID
# ====================================================================
# BAGIAN 2 - PENCARIAN BERDASARKAN ID (REKURSIF)
# [DOSEN] Fungsi paling penting. Dipakai insert, update, delete, trace, count.
# ====================================================================
def find_by_id(node, target_id):
    # Pengaman: kalau tidak ada node sama sekali, langsung berhenti.
    if node is None:
        return None

    # Base case berhasil: node ini yang dicari.
    if node.id == target_id:
        return node

    # Kalau bukan, periksa anaknya satu per satu.
    for child in node.children:
        # Rekursi: fungsi memanggil dirinya sendiri untuk tiap anak.
        found = find_by_id(child, target_id)

        # Begitu ketemu, hasilnya langsung diteruskan ke atas (pencarian berhenti).
        if found is not None:
            return found

    # Seluruh cabang ini sudah dicek dan tidak ada yang cocok.
    return None


# 3.4.4 INSERTNODE
# ====================================================================
# BAGIAN 3 - TAMBAH DATA (INSERT)
# Alur: input -> cek satu per satu -> kalau lolos semua baru ditambahkan.
# ====================================================================
def insert_node():
    print("\n=== INSERT NODE ===")

    # .strip() membuang spasi di awal dan akhir input.
    parent_id = input("Parent ID: ").strip()
    new_id = input("New ID: ").strip()
    new_name = input("New name: ").strip()

    # Cek 1: ID dan nama tidak boleh kosong.
    if not new_id or not new_name:
        print("Input must not be empty.")
        return

    # Cek 2: level harus angka. try/except mencegah program crash.
    try:
        new_level = int(input("Level (2-5): "))
    except ValueError:
        print("Level must be an integer.")
        return

    # Default: tidak punya info tambahan.
    extra = None

    # Hanya Prodi (3) dan Mahasiswa (5) yang ditanya info tambahan.
    if new_level in (3, 5):
        extra_input = input(
            "Extra (degree level / semester): "
        ).strip()

        if not extra_input:
            print("Extra value must not be empty.")
            return

        extra = extra_input

    # Cek 3: induknya harus ada.
    parent = find_by_id(root, parent_id)

    if parent is None:
        print("Parent not found.")
        return

    # Cek 4: [DOSEN] level anak harus tepat 1 tingkat di bawah induk.
    # Contoh: mahasiswa (5) tidak boleh langsung di bawah prodi (3),
    # karena 5 tidak sama dengan 3 + 1.
    if new_level != parent.level + 1:
        print("Invalid level for this parent.")
        return

    # Cek 5: ID harus unik, dicari di seluruh pohon mulai dari root.
    existing = find_by_id(root, new_id)

    if existing is not None:
        print("ID already used.")
        return
    # Validasi jenis level sesuai rancangan Tree.
    # [CATATAN] Baris ini hanya berguna kalau induknya Mahasiswa:
    # level 6 lolos cek "induk + 1", lalu ditolak di sini.
    if new_level not in LEVEL_LABELS:
        print("Invalid level.")
        return

    # Extra hanya digunakan untuk Program Studi dan Mahasiswa.
    # [CATATAN] Praktiknya tidak pernah terpicu, karena input extra kosong
    # sudah ditolak di atas.
    if new_level == 3 and not extra:
        print("Degree level is required for Study Program.")
        return

    if new_level == 5:
        # [CATATAN] Ini juga tidak pernah terpicu, alasannya sama.
        if extra is None:
            print("Semester is required for Student.")
            return
        # Ubah semester dari teks menjadi angka.
        # [CATATAN] Angka 0 atau negatif tetap diterima (tidak ada batas).
        try:
            extra = int(extra)
        except ValueError:
            print("Semester must be an integer.")
            return

    # Semua lolos: buat node baru, sekalian catat siapa induknya.
    new_node = Node(new_id, new_name, new_level, extra, parent)
    # [DOSEN] Sambungan dua arah: induk juga mencatat anak barunya.
    parent.children.append(new_node)

    print("Node added successfully.")


# 3.4.5 SEARCHOPERATION DAN SEARCHNODE
# ====================================================================
# BAGIAN 4 - PENCARIAN BERDASARKAN ID ATAU NAMA
# search_node menelusuri SEMUA node, karena nama bisa kembar.
# ====================================================================
def search_node(node, keyword, results):
    # [DOSEN] ID harus persis sama. Nama tidak membedakan huruf besar/kecil
    # karena dua-duanya diubah dulu ke huruf kecil dengan .lower().
    if node.id == keyword or node.name.lower() == keyword.lower():
        # results adalah list yang sama dipakai bersama, jadi hasil terkumpul.
        results.append(node)

    # Lanjut ke semua anak, tidak berhenti walau sudah ada yang cocok.
    for child in node.children:
        search_node(child, keyword, results)


# Fungsi ini yang berinteraksi dengan pengguna.
def search_operation():
    print("\n=== SEARCH NODE ===")

    keyword = input("Enter ID or name: ").strip()

    if not keyword:
        print("Keyword must not be empty.")
        return
    # Siapkan wadah kosong, lalu mulai telusuri dari root.
    results = []
    search_node(root, keyword, results)

    # List kosong berarti tidak ada yang cocok.
    if not results:
        print("Data not found.")
    else:
        print("\nSearch results:")
        # Tampilkan semua hasil yang ditemukan.
        for node in results:
            print(
                f"ID: {node.id} | "
                f"Name: {node.name} | "
                f"Level: {LEVEL_LABELS[node.level]}"
            )



# 3.4.6 UPDATENODE
# ====================================================================
# BAGIAN 5 - UBAH DATA (UPDATE)
# Yang diubah hanya nama dan extra. ID, level, dan posisi tetap.
# ====================================================================
def update_node():
    print("\n=== UPDATE NODE ===")

    # Cari dulu node yang mau diubah.
    target_id = input("Enter ID to update: ").strip()
    node = find_by_id(root, target_id)

    if node is None:
        print("Node not found.")
        return

    # Nama baru wajib diisi.
    new_name = input("New name: ").strip()

    if not new_name:
        print("Name must not be empty.")
        return

    # Simpan nilai extra lama, supaya tidak hilang kalau tidak perlu diubah.
    new_extra = node.extra

    # Extra hanya diminta untuk level yang memiliki atribut tambahan.
    if node.level in (3, 5):
        extra_input = input("New extra value: ").strip()

        if not extra_input:
            print("Extra value must not be empty.")
            return

        # Semester harus angka, jenjang boleh teks.
        if node.level == 5:
            try:
                new_extra = int(extra_input)
            except ValueError:
                print("Semester must be an integer.")
                return
        else:
            new_extra = extra_input

    # [DOSEN] Data baru disimpan setelah SEMUA input lolos pengecekan.
    node.name = new_name
    node.extra = new_extra

    print("Node updated successfully.")


# 3.4.7 DELETENODE
# ====================================================================
# BAGIAN 6 - HAPUS DATA (DELETE)
# [DOSEN] Cukup putus sambungan di satu titik, satu cabang ikut hilang.
# ====================================================================
def delete_node():
    print("\n=== DELETE NODE ===")

    target_id = input("Enter ID to delete: ").strip()
    node = find_by_id(root, target_id)

    if node is None:
        print("Node not found.")
        return

    # Root dilindungi, kalau dihapus seluruh pohon hilang.
    if node is root:
        print("Root cannot be deleted.")
        return

    # Melepaskan node dari daftar children milik parent.
    # Seluruh keturunan ikut terlepas dari Tree.
    # Coret node dari daftar anak milik induknya.
    node.parent.children.remove(node)
    # Putus juga penunjuk ke atas.
    node.parent = None

    print("Node and all its descendants deleted.")


# 3.4.8 DISPLAYTREE
# ====================================================================
# BAGIAN 7 - TAMPILKAN POHON (TRAVERSAL)
# Urutannya: tampilkan diri sendiri dulu, baru anak-anaknya (preorder).
# ====================================================================
def display_tree(node, depth):
    if node is None:
        return

    # [DOSEN] Spasi = kedalaman x 2. Makin dalam, makin menjorok.
    indentation = " " * (depth * 2)
    level_label = LEVEL_LABELS[node.level]

    # Susun teks: tingkat, ID, dan nama.
    details = (
        f"{indentation}{level_label}: "
        f"{node.id} - {node.name}"
    )

    # Tambahkan info extra kalau ada.
    if node.extra is not None:
        details += f" (Extra: {node.extra})"

    print(details)

    # Rekursi ke anak dengan kedalaman ditambah 1.
    for child in node.children:
        display_tree(child, depth + 1)


# 3.4.9 TRACEPATH
# ====================================================================
# BAGIAN 8 - TELUSURI JALUR (TRACE PATH)
# Jalan dari node terpilih naik ke universitas lewat parent.
# ====================================================================
def trace_path():
    print("\n=== TRACE PATH ===")

    target_id = input("Enter ID: ").strip()
    node = find_by_id(root, target_id)

    if node is None:
        print("Node not found.")
        return

    # current = posisi saat ini.
    current = node

    print("\nPath from selected node to university:")

    # [DOSEN] Berhenti saat current = None, yaitu setelah root,
    # karena root tidak punya parent.
    while current is not None:
        level_label = LEVEL_LABELS[current.level]
        print(f"{level_label}: {current.name}")
        # Naik satu tingkat.
        current = current.parent


# 3.4.10 COUNTMEMBERS DAN COUNTBYLEVEL
# ====================================================================
# BAGIAN 9 - HITUNG ANGGOTA (COUNT)
# [DOSEN] Menghitung node pada tingkat tertentu di satu cabang.
# ====================================================================
def count_by_level(node, target_level):
    # Mulai hitungan dari 0.
    total = 0

    # Kalau node ini termasuk yang dihitung, nilainya 1.
    if node.level == target_level:
        total = 1

    # Jumlahkan dengan hasil hitungan dari tiap anak.
    for child in node.children:
        total += count_by_level(child, target_level)
    # Kirim total ke pemanggilnya (induk).
    return total


def count_members():
    print("\n=== COUNT MEMBERS ===")

    target_id = input("Enter parent ID: ").strip()

    # Target level harus angka.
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

    # Target hanya boleh Dosen (4) atau Mahasiswa (5), dan harus
    # berada di bawah tingkat node yang dipilih.
    if (
        (target_level != 4 and target_level != 5)
        or target_level <= node.level
    ):
        print("Invalid count target.")
        return

    # Panggil fungsi rekursif di atas.
    total = count_by_level(node, target_level)

    print(
        f"Total {LEVEL_LABELS[target_level]} "
        f"under {node.name}: {total}"
    )


# ====================================================================
# [TAMBAHAN] GAMBAR TREE DENGAN MATPLOTLIB
# Data tidak diubah, hanya dibaca lalu digambar.
# ====================================================================
def draw_tree():
    positions = {}
    next_x = 0

    # Tentukan posisi tiap node: y dari level, x dari urutan ujung cabang.
    def set_position(node):
        nonlocal next_x
        if not node.children:
            # Node tanpa anak menempati kolom baru.
            x = next_x
            next_x += 1
        else:
            # Induk diletakkan di tengah anak pertama dan terakhir.
            child_x = [set_position(child) for child in node.children]
            x = (child_x[0] + child_x[-1]) / 2
        positions[node] = (x, -node.level)
        return x

    set_position(root)

    # Lebar gambar mengikuti jumlah kolom.
    plt.figure(figsize=(max(8, next_x * 2.2), 7))

    for node, (x, y) in positions.items():
        # Garis dari node ke setiap anaknya.
        for child in node.children:
            child_x, child_y = positions[child]
            plt.plot([x, child_x], [y, child_y], color="gray", zorder=1)

        # Kotak berisi tingkat, ID, dan nama.
        label = LEVEL_LABELS[node.level] + "\n"
        if node.id != node.name:
            label += node.id + "\n"
        label += textwrap.fill(node.name, 18)
        plt.text(
            x, y, label,
            ha="center", va="center", fontsize=9, zorder=2,
            bbox=dict(boxstyle="round", facecolor="lightblue")
        )

    plt.title("Struktur Organisasi Akademik")
    plt.xlim(-0.7, max(next_x - 1, 0) + 0.7)
    plt.ylim(-5.6, -0.4)
    plt.axis("off")
    plt.tight_layout()

    # Jendela gambar muncul. Tutup jendelanya untuk kembali ke menu.
    plt.show()


# 3.4.2 PROGRAM UTAMA
# ====================================================================
# BAGIAN 10 - PROGRAM UTAMA
# Buat root, lalu tampilkan menu terus sampai pengguna memilih 0.
# ====================================================================
def main():
    # [DOSEN] global: mengisi variabel root di luar fungsi, bukan bikin baru.
    global root

    university_name = input("Enter university name: ").strip()

    # Diulang sampai nama universitas tidak kosong.
    while not university_name:
        print("University name must not be empty.")
        university_name = input("Enter university name: ").strip()

    # Membuat root dengan level 1.
    # [DOSEN] ID root = nama universitas. Jadi saat menambah fakultas,
    # Parent ID harus diisi nama universitas persis (besar/kecil huruf sama).
    root = Node(
        university_name,
        university_name,
        1,
        None,
        None
    )

    # Perulangan tanpa henti, hanya keluar lewat break.
    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Insert Node")
        print("2. Search Node")
        print("3. Update Node")
        print("4. Delete Node")
        print("5. Display Tree")
        print("6. Trace Path")
        print("7. Count Members")
        print("8. Draw Tree")  # [TAMBAHAN]
        print("0. Exit")
        print("================================")

        # Pilihan dibaca sebagai teks, makanya dibandingkan dengan "1", "2", dst.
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

        # [TAMBAHAN] Menu gambar.
        elif choice == "8":
            draw_tree()

        # break menghentikan while, program selesai.
        elif choice == "0":
            print("Program finished.")
            break

        # Selain 0-8 dianggap tidak valid, menu muncul lagi.
        else:
            print("Invalid choice.")


# Menjalankan program utama.
# Artinya: main() hanya jalan kalau file ini dijalankan langsung.
if __name__ == "__main__":

    main()
