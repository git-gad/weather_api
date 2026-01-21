from fastapi import FastAPI, Body
from typing import Any
import pandas as pd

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
    
    return {
        'mess': 'ok'
    }
    
if __name__ == '__main__':
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)