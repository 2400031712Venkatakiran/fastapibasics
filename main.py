from fastapi import FastAPI
from schema import Person
app=FastAPI()
texts={1:{'name':"kiran",'age':19}}
@app.get('/')
def get_Data():
    return {"message":"Hello World"}
@app.get('/texts/{id}')
def get_texts(id:int):
    return texts.get(id)
@app.post('/post_text')
def post_text(person:Person)->Person:
    new_post={'name':person.name,'age':person.age}
    texts[max(texts.keys())+1]=new_post
    return new_post

