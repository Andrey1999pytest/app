from fastapi import FastAPI 

import random
from datetime import date

def rnd ():
    return random.randint(1, 10)

def today ():
    return date.today()





app=FastAPI() 

@app.get('/') 
def main():
    return {"Текст":'text', 'случайное число': rnd(), 'Сегодняшняя дата': today()}

@app.get('/adres') 
def main2():
    return {'new text':'txt'}