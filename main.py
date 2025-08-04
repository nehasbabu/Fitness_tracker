import requests
from datetime import datetime
USERNAME="*"
TOKEN="*"
GRAPHID="*"
TODAY=datetime.now().strftime("%Y%m%d")
Pixela_endpoint="https://pixe.la/v1/users"
user_params={
    "token":TOKEN,
    "username":USERNAME,
    "agreeTermsOfService":"yes",
    "notMinor":"yes"
}
# response=requests.post(Pixela_endpoint,json=user_params)
# print(response.text)
graph_endpoint=f"{Pixela_endpoint}/{USERNAME}/graphs"
graph_params={
    "id":GRAPHID,
   "name":"Cycling graph",
    "unit":"Km",
    "type":"float",
    "color":"sora"
}
header={
    "X-USER-TOKEN":TOKEN
}
# response=requests.post(url=graph_endpoint,json=graph_params,headers=header)
# print(response.text)
pixel_creation_endpoint= f"{Pixela_endpoint}/{USERNAME}/graphs/{GRAPHID}"
pixel_creation_params={
    "date":TODAY,
    "quantity":"9.5",
}
# response=requests.post(url=pixel_creation_endpoint, json=pixel_creation_params, headers=header)
# print(response.text)
update_pixel_endpoints=f"{Pixela_endpoint}/{USERNAME}/graphs/{GRAPHID}/{TODAY}"
update_pixel_params={
    "quantity":"18"
}
response=requests.delete(url=update_pixel_endpoints, headers=header)
print(response.text)
