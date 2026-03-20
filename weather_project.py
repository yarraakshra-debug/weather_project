import pandas as pd
import matplotlib.pyplot as plt

# Create data
data = {
    "Day": ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"],
    "Temperature": [30,32,31,29,33,34,35],
    "Humidity": [60,65,55,70,68,72,75]
}

df = pd.DataFrame(data)

# Show data
print(df)

# Analysis
print("Average Temp:", df["Temperature"].mean())

# Graph
plt.plot(df["Day"], df["Temperature"])
plt.title("Weekly Temperature")
plt.xlabel("Day")
plt.ylabel("Temperature")

# Save image
plt.savefig("weather.png")

plt.show()