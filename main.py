from fastapi import FastAPI, HTTPException

import uvicorn

app = FastAPI()

users = [
    {'id' : 1 , 'name' : 'Ali' , 'address' : 'Fergana' },
    {'id' : 2 , 'name' : 'Toni' , 'address' : 'Germany' },
    {'id' : 3 , 'name' : 'Vali' , 'address' : 'Fergana' },
    {'id' : 4 , 'name' : 'Avaz' , 'address' : 'Bukhara' },
    {'id' : 5 , 'name' : 'Toxir' , 'address' : 'Tashkent' }
]

@app.get('/users/')
def view_users() -> list[dict]:
    return users  

@app.get("/users/{user_id}/")
def view_one_user(user_id : int):
    for user in users:
        if user.get('id') == user_id :
            return user
    raise HTTPException(404 , "User topilmadi")

@app.get("/users/{user_address}/")
def view_by_address(user_address):
    for address in users:
        if address.get('address') == user_address:
            return address

    raise HTTPException(404 , "Bunday addressli user topilmadi") 

            
if __name__ == '__main__':
    uvicorn.run('main:app' , reload=True)


