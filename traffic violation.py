import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv(r"C:\\Users\\bhava\\Downloads\\Indian_Traffic_Violations.csv")
df = df[['Violation_ID', 'Violation_Type','Fine_Amount', 'License_Validity', 'Vehicle_Type', 'Registration_State']]
df.columns = ['Violation_ID', 'Violation_Type','Fine_Amount', 'License_Validity', 'Vehicle_Type', 'Registration_State']
print(df.head())
print(df.describe())
sns.barplot(x='Violation_Type', y='Registration_State', data=df ,hue="Violation_Type")
plt.xticks(rotation=45)
plt.savefig("Traffic analysis.png")
plt.show()