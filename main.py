from fastapi import FastAPI, File, UploadFile, HTTPException
from pydantic import BaseModel
from PIL import Image
import io
import numpy as np
import shutil

app = FastAPI()


#No Parameter
@app.get("/root")
async def root():
    return{"message": "Hello NTI"}


#Parameter
@app.get("/home")
async def home(name:str):
    return{"message": "Hello NTI", "name":name}

#Path Parameter
@app.get("/home/{home_id}")
async def user(home_id: int):
    return {"message":"Hello NTI","home_id": home_id}

class features_data(BaseModel):

    x1:str
    x2:str

@app.post("/items")
async def read_item(item:features_data):
    return{"message":"Welcome","firstname":item.x1,"lastname":item.x2}



@app.post("/image-dimensions")
async def get_image_dimensions(file: UploadFile = File(...)):

    
    try:
        # Read uploaded file into memory
        contents = await file.read()

        # Open image using Pillow
        image = Image.open(io.BytesIO(contents))

        width, height = image.size  # (width, height)

        return {
            "filename": file.filename,
            "width": width,
            "height": height,
            "format": image.format,
            "mode": image.mode
        }
        
    

    except Exception:
        raise HTTPException(status_code=400, detail="Invalid image file")
