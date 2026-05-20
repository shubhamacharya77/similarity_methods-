from fastapi import APIRouter,HTTPException,status
from vector import get_db
router=APIRouter()

@router.post("/search_result")
def search_result(request:str):
    try:
        db=get_db()
        result=[]
        result.append(db.search_cosine(request))
        result.append(db.search_dot(request))
        result.append( db.search_euclidean(request))
        return result
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail={
            "error":str(e)
        })