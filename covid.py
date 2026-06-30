
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv(r"C:\\Users\\bhava\\Downloads\\WHO-COVID-19-global-daily-data.csv")
df = df[['Date_reported', 'Country', 'New_cases', 'Cumulative_cases','Cumulative_deaths']]
df.columns = ['Date_reported', 'Country', 'New_cases', 'Cumulative_cases','Cumulative_deaths']
print(df.head())
print(df.describe())

sns.barplot(x='Country', y='Cumulative_deaths' ,data=df,hue="Country")
plt.xticks(rotation= 45)
plt.savefig("covid analysis.png")
plt.show()