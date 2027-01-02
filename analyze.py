import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("coffee.db")
df = pd.read_sql_query("SELECT * FROM readings ORDER BY id",conn)
conn.close()

print(df.head())
print("Total rows:",len(df))

#change text into time
df["recorded_at"] = pd.to_datetime(df["recorded_at"]).dt.tz_localize(None)

fig,(ax1,ax2)=plt.subplots(2,1,figsize=(10,6),sharex=True)

ax1.plot(df["recorded_at"],df["temperature"],color="red")
ax1.set_title("Air Temperature")
ax1.set_ylabel("°C")

ax2.plot(df["recorded_at"],df["soil_moisture"],color="blue")
ax2.set_title("Soil Moisture")
ax2.set_ylabel("%")
ax2.set_xlabel("Time(JST)")

fig.autofmt_xdate()
fig.tight_layout()
fig.savefig("sensor_graph.png")
plt.show()