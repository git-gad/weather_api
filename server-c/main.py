from fastapi import FastAPI, Depends
import os
from models import WeatherRecord
from dal import get_conn


app = FastAPI()

@app.post('/records')
def post_records(data: list[WeatherRecord], conn=Depends(get_conn)):
    print(data)
    print(type(data))
    
    cursor = conn.cursor(dictionary=True)
    
    records = [item.model_dump() for item in data]
    
    sql = """INSERT INTO 
        weather 
        (
        time_stamp, location_name, country, latitude, longitude,
        temperature, wind_speed, humidity, temperature_category, wind_category
        ) 
        VALUES 
        (
        %(timestamp)s, %(location_name)s, %(country)s, %(latitude)s,
        %(longitude)s, %(temperature)s, %(wind_speed)s, %(humidity)s,
        %(temperature_category)s, %(wind_category)s
        )"""
    
    cursor.executemany(sql, records)
    conn.commit()
    
    return {
        'mess': 'ok'
    }
    
@app.get('/records')
def retrieve_all_records(conn=Depends(get_conn)):
    pass

@app.get('/records/count')
def retrieve_records_count(conn=Depends(get_conn)):
    pass

@app.get('/records/avg-temperature')
def retrieve_avg_temperature(conn=Depends(get_conn)):
    pass

@app.get('/records/max-wind')
def retrieve_max_wind(conn=Depends(get_conn)):
    pass

@app.get('/records/extreme')
def retrieve_extreme_records(conn=Depends(get_conn)):
    pass

if __name__ == '__main__':
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)