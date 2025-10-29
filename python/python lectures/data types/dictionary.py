data={1:'shahid',2:'shanthinath',4:'talib'}
print(data[1])
# print(data[3])
data.get(1)
data.pop(1)
print(data)
data.get(3)
print(data.get(3))
print(data.get(1,'not found'))
keys=['shahid','umar','aadil']
value=['cse','bsc','pharma']
data=dict(zip(keys,value))
print(data)
a=data['shahid']
print(a)
data['talib']='cs'
print(data)
del data['umar']
print(data)
prog={'c':'vs','c++':'dev','python':['pycharm','idle'],'java':{'app':'seasharp','code':'eclipse'}}
print(prog)
a=prog['java']['app']
print(prog['python'][1])
print(prog['python'][0])
print(a)
data={1:'shahid',2:'shanthinath',4:'talib'}
print(data.keys())
print(data.values())
print(data.get(1))
print(data.get(2))
print(data[1])
print(type(data))