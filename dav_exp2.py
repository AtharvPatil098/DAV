import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
import statsmodels.api as sm

marketing = pd.read_csv("marketing.csv")

marketing = marketing[['Youtube','Sales']]

np.random.seed(100)
train, test = train_test_split(marketing, test_size=0.25, random_state=100)

#Scatter Plot
plt.figure(figsize=(8,5))
#plt.scatter(marketing['Youtube'],marketing['Sales'],color='blue', alpha=0.5)
plt.title('sales vs Youtube')
plt.xlabel('YT Ad Spend(in 1000$)')
plt.ylabel('sales (in units)')
plt.tight_layout()
sns.regplot(x='Youtube', y='Sales', data=marketing)
plt.show()

#Box Plot
bins = [0,10,20,30,40,50,60]
labels = ['0-10','10-20','20-30','30-40','40-50','50-60']

marketing['youtube_binned'] = pd.cut(
    marketing['Youtube'],
    bins=bins,
    labels=labels,
    right=False
)

plt.figure(figsize=(8,5))
sns.boxplot(
    x='youtube_binned',
    y='Sales',
    data=marketing,
    palette='Set2'
)
plt.title('box plot')
plt.xlabel('YT ad spend(binned)')
plt.ylabel('Sales in (units)')
plt.tight_layout()
plt.show()

#linear regression
X_train = train[['Youtube']]
X_train = sm.add_constant(X_train)
y_train = train['Sales']

model = sm.OLS(y_train, X_train).fit()

print('MOdel Summary')
print(model.summary())

#prediction on test data
X_test = test[["Youtube"]]
X_test = sm.add_constant(X_test)
y_test = test['Sales']

pred = model.predict(X_test)

#actual vs predicted
df = pd.DataFrame({
    'Actual': y_test.values,
    'Predicted': pred.values
})

print('\nActual vs Predicted Sales: ')
print(df.head())

#Residual standard error(RSE)
sigma = np.sqrt(model.mse_resid)
rse_percent = (sigma * 100) / marketing['Sales'].mean()
print(f"\nResiduals Standard Error (as % of mean sales): {rse_percent:.2f}%")