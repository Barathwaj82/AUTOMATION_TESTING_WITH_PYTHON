import requests
import pytest
class apitest:
    def __init__(self):
        pass

    def post(self,url,data):
        res=requests.post(url,json=data)
        # print(res.status_code)
        assert res.status_code ==201
        print("created")
        # print(res.reason)

    def get(self,url):
        res=requests.get(url)
        assert res.status_code ==200
        print("OK DONE")

    def put(self,url,id,data):
        res=requests.put(url+"/"+str(id),json=data)
        assert res.status_code ==200
        print("OK DONE")

    def delete(self,url,id):
        res=requests.delete(url+"/"+str(id))
        assert res.status_code ==200 
        print("OK DONE")

def main():

    url = "https://jsonplaceholder.typicode.com/posts"
    data = {
        "title": "book",
        "body": "testing API",
        "userId": 123
    }
    obj=apitest()
    obj.post(url,data)
    obj.get(url+"/1")
    obj.put(url,1,data)
    obj.delete(url,1)


# main()
json_data=[
            {
                "id":"1",
                "title":"book",
                "body":"fdfdfwfe",
                "userId":"123"
            },
            {
                "id":"2",
                "title":"bk",
                "body":"fdffe",
                "userId":"12"
            }

]
json_put=[
    {
        "title":"book",
        "body":"fdfdfwfe",
        "userId":"12322334"

    },
    {
        "title":"bppppk",
        "body":"fdf",
        "userId":"123"
    }
]
idl=["1","2"]
@pytest.mark.parametrize("d",json_data)
def test_post(d):
    obj=apitest()
    url="https://jsonplaceholder.typicode.com/posts"
    obj.post(url,d)

@pytest.mark.parametrize("id",idl)
def test_get(id):
    obj=apitest()
    url="https://jsonplaceholder.typicode.com/posts"
    obj.get(url+"/"+id)

@pytest.mark.parametrize("id,d",list(zip(idl, json_put)))
def test_put(id,d):
    obj=apitest()
    url="https://jsonplaceholder.typicode.com/posts"
    obj.put(url,id,d)
@pytest.mark.parametrize("id",idl)
def test_delete(id):
    obj=apitest()
    url="https://jsonplaceholder.typicode.com/posts"
    obj.delete(url,id)

# # print(response.json())

# url="https://jsonplaceholder.typicode.com/posts"

# response=requests.get(url+"/1")
# print(response.status_code)
# print(response.reason)
# # print(response.json())




# data={
#     "title":"book",
#     "body":"fdfdfwfe",
#     "userId":"123"
# }
# response=requests.post(url,json= data)
# print(response.status_code)
# print(response.reason)
# print(response.json())

# data={
#     "id":"1",
#     "title":"book",
#     "body":"fdfdfwfe",
#     "userId":"123"
# }
# response=requests.put(url+"/1",json= data)
# print(response.status_code)
# print(response.reason)
# print(response.json())

# response=requests.delete(url+"/1")
# print(response.status_code)
# print(response.reason)
# print(response.json())