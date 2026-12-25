import requests

# endpoint = "https://httpbin.org/status/200"
# endpoint = "https://httpbin.org/anything"
# endpoint = "https://httpbin.org/anything"
endpoint = "http://localhost:8000/api/" #local endpoint
get_response = requests.get(endpoint, json = {"query":"Hello World"})# Http request 
print(get_response.text)#print row text response

print(get_response.json())
# print(get_response.status_code)