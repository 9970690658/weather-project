import requests
import matplotlib.pyplot as plt
import seaborn as sns

# ---------- CONFIGURATION ----------
API_KEY = "71f0d7bbc42927c5d27208d726d44ac3"   
CITY = "Delhi"
# -----------------------------------

# API URL
url = f"https://api.openweathermap.org/data/2.5/forecast?q={CITY}&appid={API_KEY}&units=metric"

# Fetch data
response = requests.get(url)
data = response.json()

# Lists for plotting
dates = []
temps = []

# Extract data from API response
for entry in data['list']:
    dates.append(entry['dt_txt'])
    temps.append(entry['main']['temp'])

# Plotting
sns.set(style="darkgrid")
plt.figure(figsize=(12, 5))
plt.plot(dates, temps, marker='o')
plt.xticks(rotation=45)
plt.title(f"Temperature Forecast for {CITY}")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.tight_layout()

# Save output image
plt.savefig("output.png")

# Show plot
plt.show()
