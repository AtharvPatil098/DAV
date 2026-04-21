"""
CATEGORICAL PLOTS
    Count Plot
    Violin Plot

MATRIX PLOTS
    Heatmap
    Cluster Plot

REGRESSION PLOTS
    Regression Plot
    Residual Plot
"""

import seaborn as sns
import matplotlib.pyplot as plt

tips =sns.load_dataset("tips")
print(tips.head())

#--------------------------------------------------------

#CATEGORICAL PLOTS
#count plot
sns.countplot(x="day", data=tips)
plt.title("Count Plot")
plt.show()

#violin plot
sns.violinplot(x="day", y="total_bill", data=tips)
plt.title("Violin Plot")
plt.show()

#--------------------------------------------------------

#MATRIX PLOTS
#Heatmap
corr = tips.corr(numeric_only = True)
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Heatmap")
plt.show()

#Cluster Map (no plt title)
sns.clustermap(corr, annot=True, cmap="coolwarm")
plt.show()

#--------------------------------------------------------

#REGRESSION PLOTS
#Regression Plot
sns.regplot(x='total_bill', y='tip', data=tips)
plt.title('Regression plot')
plt.show()

#Residual Plot
sns.residplot(x='total_bill', y='tip', data=tips)
plt.title('Residual Plot')
plt.show()
