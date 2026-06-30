import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data= pd.read_csv("C:\\Users\\bhava\\Downloads\\India_lpg_dataset.csv")
print(data)
x=data.head()
print(x)
y=data.tail()
print(y)
print(data.describe)

sns.barplot(x='Year',y='Price_to_Crude_Ratio',data=data,hue='Price_to_Crude_Ratio')
plt.savefig("lpg analysis.png")
plt.show()





