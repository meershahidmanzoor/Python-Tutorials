'''#get random int no. from 0 to 10
x=random.randint(10)
print(x)

#get float number from 0-1:
y=random.rand()
print(y)

#generate random 1-D int array from 0-100 with size 5:
z=random.randint(100,size=(5))
print(z)

#generate random 2-D int array from 0-100 with size 2*2:
arr=random.randint(100,size=(2,2))
print(arr)

#generate random 1-D float array from 0-1 with size 5
arr2=random.rand(5)
print(arr2)

#generate random 2-D float array from 0-1 with size 2*2
arr3=random.rand(2,2)
print(arr3)

#generate random 1-D int array from array with size 5
arr4=random.choice([1,2,3,4,5,6,7,8,9],size=(5))
print(arr4)

#generate random 2-D int array from array with size 2*3
arr5=random.choice([1,2,3,4,5,6,7,8,9],size=(2,3))
print(arr5)'''


'''#permutations:->>>>
#generate an array from given array with given probablities of each element and size
arr=random.choice([2,4,6,8,10],p=[0.2,0.5,0.2,0.1,0.0],size=(20))
print(arr)
arr1=random.choice([3,5,7,9],p=[0.5,0.3,0.2,0.0],size=(2,2))
print(arr1)
#random arrangement of array elements but original array will be changed
random.shuffle(arr)
print(arr)
#random arrangement of array elements but original array will be changed
print(random.permutation(arr1))'''

#seaborn ,numpy,matplotlib----Data distribution generation and visualisation
'''from numpy import *
import matplotlib.pyplot as plt
import seaborn as sns
sns.distplot([0,1,2,3,4,5],hist=False)
plt.show()'''

#random normal disribution---->>>
'''from numpy import *
x=random.normal(size=(2,3))
print(x)

#random normal disribution with mean=1 and S.D=2 size=2*3
y=random.normal(loc=1,scale=2,size=(2,3))
print(y)'''

#visualise normal distribution--->>>
'''import matplotlib.pyplot as plt
import seaborn as sns
from numpy import *

sns.distplot(random.normal(size=1000),hist=False)
plt.show()'''

#generate random binomial distribution
#n=no.of trials
#p=p(occurance of each trial)
'''from numpy import *
from numpy.random.mtrand import rand
x=random.binomial(n=10,p=0.5,size=10)
print(x)'''

#visualising binomial distribution:
'''import matplotlib.pyplot as plt
from scipy.stats import kde
import seaborn as sns
from numpy import *
sns.distplot(random.binomial(n=10,p=0.5,size=1000),hist=True,kde=False)
plt.show()'''

#normal distribution and binomial graphs:

'''import matplotlib.pyplot as plt
from scipy.stats import kde
import seaborn as sns
from numpy import *
sns.distplot(random.binomial(n=100,p=0.5,size=1000),hist=False,label='binomial')
sns.distplot(random.normal(loc=50,scale=5,size=1000),hist=False,label='normal')
plt.show()'''

#generate random poisson distribution:
'''import matplotlib.pyplot as plt
from numpy.random.mtrand import rand
from scipy.stats import kde
import seaborn as sns
from numpy import *
x=random.poisson(lam=2,size=10)
#visualise generated random poisson distribution
sns.distplot(random.poisson(lam=2,size=1000),kde=False)
plt.show()
print(x)'''

#normal distribution and poisson graphs:
'''import matplotlib.pyplot as plt
import seaborn as sns
from numpy import *
sns.distplot(random.normal(loc=50,scale=7,size=1000),hist=False,label='normal')
sns.distplot(random.poisson(lam=50,size=1000),hist=False,label='poison')
plt.show()'''

#binomial distribution and poisson graphs--->>>>
'''import matplotlib.pyplot as plt
import seaborn as sns
from numpy import *
sns.distplot(random.binomial(n=1000,p=0.01,size=1000),hist=False,label='binomial')
sns.distplot(random.poisson(lam=10,size=1000),hist=False,label='poison')
plt.show()'''

#uniform distribution--->>
#generation
'''from numpy import *
from numpy.random.mtrand import uniform
x=random.uniform(size=(2,3))
print(x)

#visualisation
import matplotlib.pyplot as plt
import seaborn as sns
sns.distplot(random.uniform(size=(10000)),hist=False)
plt.show()'''

#Logistic Distribution
#generation
'''from numpy import *
x=random.logistic(loc=1,scale=2,size=(2,2))
print(x)

#visualisation
import matplotlib.pyplot as plt
import seaborn as sns
sns.distplot(random.logistic(size=(1000)),hist=False)


#difference logistic and normal
sns.distplot(random.normal(scale=2,size=(1000)),hist=False)
plt.show()'''

#generate random Multinomial Distribution 
'''from numpy import *
x=random.multinomial(n=4,pvals=[1/4,1/4,1/4,1/4])
print(x)

from  numpy import *
import matplotlib.pyplot as plt
import seaborn as sns
sns.distplot(random.normal(loc=2,scale=5,size=(100)),hist=False)
plt.show()

#generate random exponential Distribution 
from numpy import *
x=random.exponential(scale=2,size=(10))
print(x)

#visualisation
import matplotlib.pyplot as plt
import seaborn as sns
sns.distplot(x,hist=False)
plt.show()'''

#generate random chi square Distribution 
'''from numpy import *
import matplotlib.pyplot as plt
import seaborn as sns
x=random.chisquare(df=2,size=(2,3))
print(x)
sns.distplot(x,hist=False)


#generate random rayleigh Distribution
y=random.rayleigh(scale=5,size=10)
print(y) 
#visualisation
sns.distplot(y,hist=False)
plt.show()'''

#generate random pareto  Distribution
'''from numpy import *
x=random.pareto(a=10,size=(2,2))
print(x)

#visualisation
import matplotlib.pyplot as plt
import seaborn as sns
sns.distplot(x,hist=False)
plt.show()'''

#generate random zipf distribution
from numpy import *
x=random.zipf(a=2,size=(1000))
print(x)

import matplotlib.pyplot as plt
import seaborn as sns
sns.distplot(x[x<10],kde=False)
plt.show()