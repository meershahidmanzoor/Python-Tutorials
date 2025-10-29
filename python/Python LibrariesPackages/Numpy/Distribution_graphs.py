from numpy import *                  #importing numpy module
import matplotlib.pyplot as plt      #importing matplotlib.pyplot
import seaborn as sns                #importing seaborn
x=random.randint(100,size=(10))


#visualise different disributions through graphs:->>
sns.distplot(random.normal(loc=5,scale=2,size=(100)),hist=False,label='normal')
sns.distplot(random.binomial(n=100,p=0.1,size=100),hist=False,label='binomial')
sns.distplot(random.poisson(lam=2,size=(100)),hist=False,label='poisson')
sns.distplot(random.uniform(low=0,high=100,size=(100)),hist=False,label='uniform')
sns.distplot(random.logistic(loc=3,scale=1.5,size=(100)),hist=False,label='logistic')
sns.distplot(random.multinomial(n=5,pvals=[1/5,1/5,1/5,1/5,1/5]),hist=False,label='multinomial')
sns.distplot(random.exponential(scale=2,size=10),hist=False,label='exponential')
sns.distplot(random.chisquare(df=2,size=10),hist=False,label='chisquare')
sns.distplot(random.rayleigh(scale=5,size=10),hist=False,label='rayleigh')
sns.distplot(random.pareto(a=10,size=(2,2)),hist=False,label='pareto')
sns.distplot(random.zipf(a=50,size=(1000)),kde=False,label='zipf')
plt.show()