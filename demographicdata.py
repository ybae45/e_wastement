import pandas as pd

#census data
df = pd.read_csv("ACSDP1Y2024.DP05_2026-03-25T165513/ACSDP1Y2024.DP05-Data.csv")
df = df.iloc[1:].reset_index(drop=True)

population = int(df["DP05_0001E"].iloc[0])
city_name = df["NAME"].iloc[0]

print(city_name)
print(population)


age_cols = [
    "DP05_0005E",  # Under 5 years
    "DP05_0006E",  # 5 to 9 years
    "DP05_0007E",  # 10 to 14 years
    "DP05_0008E",  # 15 to 19 years
    "DP05_0009E",  # 20 to 24 years
    "DP05_0010E",  # 25 to 34 years
    "DP05_0011E",  # 35 to 44 years
    "DP05_0012E",  # 45 to 54 years
    "DP05_0013E",  # 55 to 59 years
    "DP05_0014E",  # 60 to 64 years
    "DP05_0015E",  # 65 to 74 years
    "DP05_0016E",  # 75 to 84 years
    "DP05_0017E",  # 85 years and over
]


print(df[["NAME"] + age_cols].head())

# age
age_values = df[age_cols].iloc[0].astype(int)

# total
total_age = age_values.sum()

# ratio
age_ratio = age_values / total_age

# overall baltimore age ratio
print("Age distribution ratio:")
print(age_ratio)

# distribute young / middle / old
young = (
    age_values["DP05_0009E"] +  # 20–24
    age_values["DP05_0010E"]    # 25–34
)

middle = (
    age_values["DP05_0011E"] +  # 35–44
    age_values["DP05_0012E"] +  # 45–54
    age_values["DP05_0013E"]    # 55–59
)

old = (
    age_values["DP05_0015E"] +  # 65–74
    age_values["DP05_0016E"] +  # 75–84
    age_values["DP05_0017E"]    # 85+
)

print("Young:", young)
print("Middle:", middle)
print("Old:", old)


device_factor = {
    "young": 1.5,   # use a lot
    "middle": 1.0,  # use average
    "old": 0.6      # use less
}

weighted_population = (
    young * device_factor["young"] +
    middle * device_factor["middle"] +
    old * device_factor["old"]
)

print("Weighted population:", weighted_population)

e_waste_per_person = 20  # kg/year

total_e_waste = weighted_population * e_waste_per_person

print("Total e-waste (kg/year):", total_e_waste)





# smartphone 

population = 568271
smartphone_ownership_rate = 0.91
smartphone_lifespan = 3   # years

smartphone_stock = population * smartphone_ownership_rate
annual_smartphone_disposal = smartphone_stock / smartphone_lifespan

print("Estimated smartphone stock:", round(smartphone_stock))
print("Estimated annual smartphone disposal:", round(annual_smartphone_disposal))


# per smartphone material (grams)
gold_per_phone = 0.034
silver_per_phone = 0.34
copper_per_phone = 15

# Baltimore annual disposal 
phones_per_year = annual_smartphone_disposal

# total materials
total_gold = phones_per_year * gold_per_phone
total_silver = phones_per_year * silver_per_phone
total_copper = phones_per_year * copper_per_phone

print("Gold (g):", total_gold)
print("Silver (g):", total_silver)
print("Copper (g):", total_copper)

# price
gold_price_per_g = 70       # $/g
silver_price_per_g = 0.8    # $/g
copper_price_per_kg = 9     # $/kg

# kg
total_copper_kg = total_copper / 1000   # g → kg

# value
gold_value = total_gold * gold_price_per_g
silver_value = total_silver * silver_price_per_g
copper_value = total_copper_kg * copper_price_per_kg

total_value = gold_value + silver_value + copper_value

# print
print("\n=== VALUE ESTIMATION ===")
print(f"Gold value: ${gold_value:,.0f}")
print(f"Silver value: ${silver_value:,.0f}")
print(f"Copper value: ${copper_value:,.0f}")
print(f"\nTOTAL VALUE: ${total_value:,.0f} per year")

