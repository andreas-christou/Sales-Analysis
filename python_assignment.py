import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import seaborn as sns
import dataframe_image as dfi

csv_file = "finance_liquor_sales.csv"
try:
    data = pd.read_csv(csv_file)
    print("✅ Το αρχείο διαβάστηκε επιτυχώς!\n")
except FileNotFoundError:
    print(f"❌ Το αρχείο '{csv_file}' δεν βρέθηκε. Έλεγξε το path.")
    exit()

#Έλεγχος αν διαβάστηκαν όλες οι γραμμές
with open("finance_liquor_sales.csv", "r") as f:
    lines = f.readlines()
print(f"📄 Το αρχείο περιέχει {len(lines)} συνολικές γραμμές (μαζί με τα headers).")

#Αποθήκευση ως εικόνα για ελεγχο δεδομενων
# try:
#     dfi.export(data, "finance_liquor_sales.png", max_rows=-1)
#     print("\n🖼️ Δημιουργήθηκε η εικόνα: finance_liquor_sales.png")
# except Exception as e:
#     print(f"⚠️ Δεν ήταν δυνατή η δημιουργία εικόνας: {e}")

# Μετατροπή στήλης date σε datetime
data["date"] = pd.to_datetime(data["date"], errors='coerce')

# Φιλτράρισμα για έτη 2016-2019
data = data[(data["date"].dt.year >= 2016) & (data["date"].dt.year <= 2019)]
#Εύρεση του πιο δημοφιλούς προϊόντος ανά ταχυδρομικό κώδικα
data["bottles_sold"] = pd.to_numeric(data["bottles_sold"], errors='coerce').fillna(0)
data["zip_code"] = data["zip_code"].astype(str).str.split(".").str[0]
data["item_number"] = data["item_number"].astype(str).str.split(".").str[0]
grouped = data.groupby(["zip_code", "item_number"], as_index=False)["bottles_sold"].sum()

# Εύρεση πιο δημοφιλούς προϊόντος ανά zip_code
most_popular = grouped.loc[grouped.groupby("zip_code")["bottles_sold"].idxmax()]
most_popular = most_popular.sort_values("zip_code")
pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 200)
pd.set_option('display.max_colwidth', None)
print("\n🏆 Most Popular Item per Zip Code (using item_number):")
print(most_popular)

# διαφορετικό χρώμα για κάθε item_number
plt.style.use('ggplot')
plt.figure(figsize=(15,6))
colors = cm.get_cmap('tab20', len(most_popular["item_number"].unique()))
color_map = {item: colors(idx) for idx, item in enumerate(most_popular["item_number"].unique())}

# Scatter plot
for idx, row in most_popular.iterrows():
    plt.scatter(str(row["zip_code"]), row["bottles_sold"], color=color_map[row["item_number"]], s=100)

    # Προσθήκη item_number πάνω από κάθε κουκίδα
    plt.text(str(row["zip_code"]), row["bottles_sold"] + 0.5, str(row["item_number"]),
             ha='center', va='bottom', fontsize=8, rotation=90)

plt.xlabel("Zip Code")
plt.ylabel("Bottles Sold")
plt.title("Most Popular Item per Zip Code (Scatter Plot)")
plt.xticks(rotation=90)

# Legend
handles = [plt.Line2D([0], [0], marker='o', color='w', markerfacecolor=color_map[item], markersize=10)
           for item in color_map]
plt.legend(handles, color_map.keys(), title="Item Number", bbox_to_anchor=(1.05, 1))
plt.tight_layout()
plt.subplots_adjust(top=0.85, bottom=0.25)
plt.show()

# Καθαρισμός store_name
data["store_name"] = data["store_name"].str.strip().str.upper()

# Καθαρισμός sale_dollars: αφαίρεση $, κόμμα, NaN -> float
data["sale_dollars"] = pd.to_numeric(
    data["sale_dollars"].astype(str).str.replace(r'[^0-9.]', '', regex=True),
    errors='coerce'
)
# Αγνοούμε τα NaN στο sum
data = data.dropna(subset=["sale_dollars"])

# Ομαδοποίηση κατά store και άθροισμα πωλήσεων
store_sales = data.groupby("store_name", as_index=False)["sale_dollars"].sum()

# Υπολογισμός συνολικών πωλήσεων
total_sales = store_sales["sale_dollars"].sum()

# Υπολογισμός ποσοστού πωλήσεων
store_sales["sales_share_pct"] = (store_sales["sale_dollars"] / total_sales) * 100

# Ταξινόμηση και επιλογή top 15
top15 = store_sales.sort_values("sales_share_pct", ascending=False).head(15).sort_values("sales_share_pct", ascending=True)

# Σχεδιασμός Seaborn barplot
plt.figure(figsize=(10, 8))
sns.set_style("darkgrid")
ax = sns.barplot(x="sales_share_pct", y="store_name", data=top15, palette="viridis")

# Προσθήκη ποσοστού δεξιά από κάθε μπάρα
for i, row in enumerate(top15.itertuples()):
    ax.text(row.sales_share_pct + 0.1, i, f"{row.sales_share_pct:.2f}%", va='center')

plt.xlabel("% Sales by Store")
plt.ylabel("Store Name")
plt.title("Top 15 Store Sales Share (%)", fontsize=16)
plt.tight_layout()
plt.show()