import pandas as pd
import numpy as np

data = {
    "Urun": ["Elma", "Muz", "Portakal", "Elma", "Muz"],
    "Kategori": ["Meyve", "Meyve", "Meyve", "Meyve", "Meyve"],
    "Fiyat": [5, 8, 6, 5, np.nan],
    "Stok": [100, 150, 120, 80, 60]
}

df = pd.DataFrame(data)

print(df)

print(df.info())

my_series = df["Fiyat"]#zaten bir dataframemimiz var
print(my_series)

print(df.iloc[0])

df.drop("Kategori", axis=1, inplace=True)
print(df)

boolean_frame = df["Fiyat"] > 6
print(df[boolean_frame])

sum_series = df["Stok"] #Toplama işlemi bir Series üzerinden yapılır
print(sum_series.sum())

group_object=df.groupby("Urun")
print(group_object["Fiyat"].mean())

df["Fiyat"].fillna(df["Fiyat"].mean(),inplace=True)
print(df)

print(df)

data2 = {
    "Urun": ["Elma", "Muz"],
    "Fiyat": [7, 9],
    "Stok": [50, 70]
}

df2 = pd.DataFrame(data2,index=["5","6"])

print(pd.concat([df,df2]))

supplier_data = {
    "Urun": ["Elma", "Muz", "Portakal"],
    "Tedarikci": ["A_sirketi", "B_sirketi", "C_sirketi"]

}

supplier_df = pd.DataFrame(supplier_data)

print(pd.merge(df, supplier_df, on="Urun"))