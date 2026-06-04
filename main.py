import streamlit as st
import requests

api_key = "QZMGfh2hLnq0pNl8RVmLU0wkhVL71Eo8WEnXirr3"
url = "https://api.nasa.gov/planetary/apod?"\
       f"api_key={api_key}"

#get the response1
response1 = requests.get(url)
content = response1.json()

#get the image response2
image_url = content["url"]
response2 = requests.get(image_url)
image_content = response2.content
with open("img.jpg","wb") as file:
    file.write(image_content)
#Title and Description Storing in variable
title = content["title"]
description = content["explanation"]

#Web page design
st.title(title)
st.image("img.jpg")
st.write(description)

