from fastapi import FastAPI 

app=FastAPI() 

@app.get('/') 
def main():
    return {"txt":'text'}

@app.get('/adres') 
def main2():
    return {'new text':'txt'}