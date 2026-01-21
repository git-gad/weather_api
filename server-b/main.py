from fastapi import FastAPI, Body
from typing import Any
import pandas as pd
import requests

SERVER_C_URI = 'http://server-c:8000/records'

app = FastAPI()

@app.post('/cleaner')
def clean_data(data: Any = Body(...)):
    df = pd.DataFrame(data)
    
    df['temperature_category'] = pd.cut(
        df['temperature'],
        bins=[-50, 18, 25, 50],
        labels=['cold', 'moderate', 'hot'],
        right=True,
        include_lowest=True
    )
    
    df['wind_status'] = pd.cut(
        df['wind_speed'],
        bins=[0, 10, 100],
        labels=['windy', 'calmy']
    )
    
    df = df.rename(columns={
    "wind_status": "wind_category"
    })
    
    json_data = df.to_dict(orient='records')
    
    print(json_data)
    print(type(json_data))
    
    r = requests.post(f'{SERVER_C_URI}', json=json_data)
    
    print(r.status_code)
    print(r.text)
    
    return {
        'mess': 'ok'
    }
    

    
if __name__ == '__main__':
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)