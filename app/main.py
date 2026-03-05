# from fastapi import FastAPI
# import time

# import psycopg2
# from psycopg2.extras import RealDictCursor


# while True:
#     try:
#         conn=psycopg2.connect(host='localhost',database='aiquest',user='postgres',password='525252',cursor_factory=RealDictCursor)
#         cursor=conn.cursor()
#         print('succesfuly database connected ')
#     except Exception as error:
#         print('database connection fail ')
#         print("Error : ",error)
#         time.sleep(2)
     

# app=FastAPI()

# @app.get("/")
# def aiquest():
#     data=cursor.execute(""" SELECT * FROM course""")
#     return {"Data":data}


# @app.get("/course")
# def studymart():
#     return {"course":"Django Fast api with Studymart"}






from fastapi import FastAPI,HTTPException,status,Response,Depends
import psycopg2
from psycopg2.extras import RealDictCursor

from .import models,schemas,utils
from sqlalchemy.orm import Session
from .database import engine,get_db
from typing import List

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

# try:
#     conn = psycopg2.connect(
#         host='localhost',
#         database='aiquest',
#         user='postgres',
#         password='525252',
#         cursor_factory=RealDictCursor
#     )
#     cursor = conn.cursor()
#     print("Successfully database connected")
# except Exception as error:
#     print("Database connection failed")
#     print("Error:", error)


# Post


# @app.post("/post",response_model=schemas.CourseResponse)
# def create_post(post:schemas.CourseCreate):
#     cursor.execute("INSERT INTO course(name,instructor,duration,website) VALUES(%s,%s,%s,%s) RETURNING *",(post.name,post.instructor,post.duration,str(post.website)))
#     new_post=cursor.fetchone()
#     conn.commit()
#     return {"data":new_post}

# post grsql

# @app.get("/")
# def aiquest():
#     cursor.execute("SELECT * FROM course")
#     data = cursor.fetchall()
#     return {"Data": data}

# # specific id ar data
# @app.get("/course/{id}")
# def get_course(id:int):
#     cursor.execute("SELECT * FROM course WHERE id=%s ",(str(id)))
#     course=cursor.fetchone()
#     if not course:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail=f"Course with id :{id} was not found "
#         )
#     return {"Course details :":course}


# #Delete
# @app.delete('/course/{id}',status_code=status.HTTP_204_NO_CONTENT)
# def delete_course(id:int):
#     cursor.execute("DELETE FROM course WHERE id=%s RETURNING*",(str(id)))
#     deleted_course=cursor.fetchone()
#     conn.commit()
#     if deleted_course ==None:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"course {id} is not exist")
#     return Response(status_code=status.HTTP_404_NOT_FOUND)


# #update
# @app.put('/course/{id}')
# def update_course(id:int,course:Course):
#     cursor.execute("UPDATE course SET name=%s,instructor=%s,duration=%s,website=%s WHERE id=%s RETURNING*",(course.name,course.instructor,course.duration,str(course.website),str(id)))
#     updated_course=cursor.fetchone()
#     conn.commit()
#     if updated_course == None:
#         raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=f"in course id: {id} does not exsists")
#     return {"data":updated_course}




# data base releated 
#############################





from fastapi import FastAPI
from .routers import user, course

app = FastAPI()

app.include_router(course.router)
app.include_router(user.router)




