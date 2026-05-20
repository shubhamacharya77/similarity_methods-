
from fastapi import APIRouter,HTTPException,status,File,UploadFile 
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyMuPDFLoader
from vector import get_db
router= APIRouter()

@router.post("/doc_upload")
async def doc_upload(file:UploadFile=File(...)):
    try:
        path=f"media/{file.filename}"
        with open(path,"wb") as buffer:
            buffer.write(await file.read())
        loader=PyMuPDFLoader(path)
        document=loader.load()
        splitter=RecursiveCharacterTextSplitter(
            chunk_size=100,
            chunk_overlap=10
        )
        #chunks
        chunks=splitter.split_documents(document)
        db=get_db()
        result=[]
        result.append(db.cosine_table(chunks))
        result.append(db.dot_table(chunks))
        result.append(db.euclidean_table(chunks))
        return result
        
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail={
            "error":str(e)
        })