from fastapi import FastAPI
from document import router as doc_upload_router
from search import router as search_router
app=FastAPI(title="search_methods")
app.include_router(doc_upload_router)
app.include_router(search_router)
@app.get("/")
def health_check():
    return{
        "message":"server is running !"
    }
