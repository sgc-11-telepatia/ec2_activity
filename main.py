from multiprocessing import Value
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, field_validator
import boto3
import json
from datetime import datetime
import os

app = FastAPI()

class Person(BaseModel):
    name: str
    age: int
    email: str

    @field_validator('age')
    def age_must_be_positive(cls, v):
        if v <= 0:
            raise ValueError('Age must be positive')
        return v
    
    @field_validator('email')
    def email_valid(cls, v):
        if '@' not in v:
            raise ValueError('Invalid email')
        return v

s3_client = boto3.client('s3')
BUCKET_NAME = os.getenv('BUCKET_NAME')

@app.post('/insert')
async def insert_person(person: Person):
    try:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"person_{timestamp}_{person.name}.json"

        # Upload to s3
        s3_client.put_object(
            Bucket=BUCKET_NAME,
            Key=filename,
            Body=json.dumps(person.dict()),
            ContentType='application/json'
        )

        # Count files in bucket
        response = s3_client.list_objects_v2(Bucket=BUCKET_NAME)
        file_count = response.get('KeyCount', 0)

        return {'message': "Data saved", "total_files": file_count}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


