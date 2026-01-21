from api_tools import ingest_weather_for_location
from fastapi import FastAPI
import requests
from fastapi.encoders import jsonable_encoder

SERVER_B_URI = 'http://server-b:8000'

app = FastAPI()

@app.post('/ingest')
def send_weather_data(city: str):
    data = ingest_weather_for_location(city)    
    
    json_data = jsonable_encoder(data)
    
    r = requests.post(f'{SERVER_B_URI}/cleaner', json=json_data)

    print(r.status_code)
    print(r.text)
    
    return {
        'mess': 'ok'
    }
    
if __name__ == '__main__':
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)