import redis
from fastapi import FastAPI
from dotenv import load_dotenv
import os 


load_dotenv()

app = FastAPI()

"""Basic connection example.
"""

import redis

r = redis.Redis(
    host=os.getenv('REDIS_HOST'),
    port=os.getenv('REDIS_PORT'),
    decode_responses='False',
    username=os.getenv('REDIS_USERNAME'),
    password=os.getenv('REDIS_PASSWORD'),
)




@app.get('/items/{item_id}')
async def read_item(item_id: int):
    cached_item = r.get(f'item_{item_id}')

    if cached_item:
        print('cached')

        return {'item_id': item_id, "cached": True, 'data': cached_item}
        
    item_data = f"Item data for {item_id}"

    r.set(f"item_{item_id}", item_data)
    print('not cached')

    return {"item_id": item_id, 'cached': False, 'data': item_data}