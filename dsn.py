import sqlite3
import matplotlib.pyplot as plt
import random

# Veritabanı yolu
db_path = "sports_league.db"

# Takım adı ve kuruluş yıllarını al
con = sqlite3.connect(db_path)
cur = con.cursor()

cur.execute("SELECT name, founded_year FROM teams WHERE founded_year IS NOT NULL")
teams = cur.fetchall()
con.close()

# Rastgele 10 takım seç
sampled_teams = random.sample(teams, min(10, len(teams)))

# İsim ve yılları ayır
names = [t[0] for t in sampled_teams]
years = [int(t[1]) for t in sampled_teams]

# Grafik çiz
plt.figure(figsize=(10,6))
plt.bar(names, years, color="#1F77B4")
plt.xticks(rotation=45, ha="right")
plt.title("Rastgele Takımların Kuruluş Yılları")
plt.xlabel("Takımlar")
plt.ylabel("Kuruluş Yılı")
plt.tight_layout()

# Dosyaya kaydet
plt.savefig("takimlar_kurulus.jpg")

# Göster
plt.show()
