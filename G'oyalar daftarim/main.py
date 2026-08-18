import mysql.connector
from mysql.connector import Error

def db_ulanish():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root", 
            password="abdulaziz_2009",
            database="goyalar_db"
        )
        return connection
    except Error as xato:
        print(f"❌ Bazaga ulanishda xatolik: {xato}")
        return None
def baza_va_jadval_yaratish():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="abdulaziz_2009"
        )
        cursor = connection.cursor()
        cursor.execute("CREATE DATABASE IF NOT EXISTS goyalar_db")
        cursor.close()
        connection.close()
        connection = db_ulanish()
        cursor = connection.cursor()

        jadval_sql = """
        CREATE TABLE IF NOT EXISTS goyalar (
            id INT AUTO_INCREMENT PRIMARY KEY,
            sarlavha VARCHAR(100) NOT NULL,
            matn TEXT NOT NULL,
            turkum VARCHAR(50) NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """
        cursor.execute(jadval_sql)
        connection.commit()
        cursor.close()
        connection.close()
        print("✅ Baza va jadval tayyor!\n")

    except Error as xato:
        print(f"❌ Jadval yaratishda xatolik: {xato}")
def goya_qoshish():
    print("\n--- YANGI G'OYA QO'SHISH ---")
    sarlavha = input("G'oya sarlavhasini kiriting: ").strip()
    matn = input("G'oya matnini kiriting: ").strip()
    turkum = input("Turkumini kiriting (masalan: Biznes, Loyiha, Shaxsiy): ").strip()

    if not sarlavha or not matn or not turkum:
        print("⚠️ Barcha maydonlarni to'ldirish shart!\n")
        return

    connection = db_ulanish()
    if connection is None:
        return

    try:
        cursor = connection.cursor()
        sql = "INSERT INTO goyalar (sarlavha, matn, turkum) VALUES (%s, %s, %s)"
        qiymatlar = (sarlavha, matn, turkum)
        cursor.execute(sql, qiymatlar)
        connection.commit()
        print(f"✅ G'oya muvaffaqiyatli qo'shildi! (ID: {cursor.lastrowid})\n")
    except Error as xato:
        print(f"❌ Qo'shishda xatolik: {xato}")
    finally:
        cursor.close()
        connection.close()

def goyalarni_korish():
    print("\n--- BARCHA G'OYALAR ---")
    connection = db_ulanish()
    if connection is None:
        return

    try:
        cursor = connection.cursor()
        cursor.execute("SELECT id, sarlavha, matn, turkum, created_at FROM goyalar ORDER BY id")
        natijalar = cursor.fetchall()

        if not natijalar:
            print("📭 Hozircha g'oyalar mavjud emas.\n")
            return

        for row in natijalar:
            id_, sarlavha, matn, turkum, sana = row
            print(f"\n🆔 ID: {id_}")
            print(f"📌 Sarlavha: {sarlavha}")
            print(f"📝 Matn: {matn}")
            print(f"🏷️ Turkum: {turkum}")
            print(f"📅 Sana: {sana}")
        print()
    except Error as xato:
        print(f"❌ Ko'rishda xatolik: {xato}")
    finally:
        cursor.close()
        connection.close()
def goya_qidirish():
    print("\n--- G'OYA QIDIRISH ---")
    print("1. Sarlavha bo'yicha qidirish")
    print("2. Turkum bo'yicha qidirish")
    tanlov = input("Tanlang (1/2): ").strip()

    connection = db_ulanish()
    if connection is None:
        return

    try:
        cursor = connection.cursor()

        if tanlov == "1":
            kalit_soz = input("Qidirilayotgan sarlavha (yoki qismini) kiriting: ").strip()
            sql = "SELECT id, sarlavha, matn, turkum, created_at FROM goyalar WHERE sarlavha LIKE %s"
            cursor.execute(sql, (f"%{kalit_soz}%",))
        elif tanlov == "2":
            turkum = input("Qidirilayotgan turkumni kiriting: ").strip()
            sql = "SELECT id, sarlavha, matn, turkum, created_at FROM goyalar WHERE turkum LIKE %s"
            cursor.execute(sql, (f"%{turkum}%",))
        else:
            print("⚠️ Noto'g'ri tanlov!\n")
            return

        natijalar = cursor.fetchall()

        if not natijalar:
            print("🔍 Hech narsa topilmadi.\n")
            return

        for row in natijalar:
            id_, sarlavha, matn, turkum, sana = row
            print(f"\n🆔 ID: {id_}")
            print(f"📌 Sarlavha: {sarlavha}")
            print(f"📝 Matn: {matn}")
            print(f"🏷️ Turkum: {turkum}")
            print(f"📅 Sana: {sana}")
        print()

    except Error as xato:
        print(f"❌ Qidirishda xatolik: {xato}")
    finally:
        cursor.close()
        connection.close()
def menu():
    print("===== G'OYALAR DAFTARI =====")
    print("1. G'oya qo'shish")
    print("2. G'oyalarni ko'rish")
    print("3. G'oya qidirish")
    print("0. Chiqish")


def asosiy():
    baza_va_jadval_yaratish()

    while True:
        menu()
        tanlov = input("Tanlang: ").strip()

        if tanlov == "1":
            goya_qoshish()
        elif tanlov == "2":
            goyalarni_korish()
        elif tanlov == "3":
            goya_qidirish()
        elif tanlov == "0":
            print("👋 Dastur yakunlandi. Xayr!")
            break
        else:
            print("⚠️ Noto'g'ri tanlov, qaytadan urinib ko'ring.\n")
if __name__ == "__main__":
    asosiy()