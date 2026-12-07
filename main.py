# total bill for each day
# total bill and tip using hue
# tip for each sex
# correlation heatmap for all numerical columns
import seaborn as sns
import matplotlib.pyplot as plt
tips=sns.load_dataset('tips')
#creating subplot
plt.figure(figsize=(10,8))
plt.subplot(2,2,1)
avg_bill=tips.groupby('day')['total_bill'].mean()
#line plot since continous data
plt.plot(avg_bill.index,avg_bill.values,color='red')
plt.title('average bill for each day')
plt.xlabel('day')
plt.ylabel('average bill')

#scatter plot sice coparative
plt.subplot(2,2,2)
plt.scatter(tips['total_bill'],tips['tip'],c=tips['smoker'].map({'yes':'yellow','no':'green'}))
plt.title('total bill and tip using hue')
plt.xlabel('total bill')
plt.ylabel('tip')

#bar plot since category
plt.subplot(2,2,3)
plt.bar(tips['sex'],tips['tip'],color=['blue','pink'])
plt.title('tip by each gender')
plt.xlabel('gender')
plt.ylabel('tip')

#heatmap for correlatio since continous data
plt.subplot(2,2,4)
sns.heatmap(tips.select_dtypes(include='number').corr(),annot=True,cmap='viridis')
plt.title('correlatio heatmap')


plt.tight_layout()
plt.show()
