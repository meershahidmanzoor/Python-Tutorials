import requests
#Get is used to get something from URL
#Get some data or any info from HTTPS
r=requests.get('https://httpbin.org/get')
print(r.text)
print(r.url)
print(r.status_code)

'''
The post() method sends a POST request to the specified url.
The post() method is used when you want to send some data to the server.
'''
url='https://httpbin.org/get'
mydata={1:'Shahid'}
x=requests.post(url,data=mydata,)
print(x.text)