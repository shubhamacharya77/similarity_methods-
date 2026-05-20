import re

from fastapi import status,HTTPException
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv
import os 
load_dotenv()
class Vector_store():
    def __init__(self):
        self.emb_model=HuggingFaceEmbeddings(model_name=os.getenv("huggingface_embedding_model"))
        self.cosine_collection=None
        self.dot_collection=None
        self.euclidean_collection=None

# cosine collection


    def cosine_table(self,chunks):
        try:
            if self.cosine_collection is None:
                self.cosine_collection=Chroma(
                    collection_name="cosine_collection",
                    persist_directory="db",
                    embedding_function=self.emb_model,
                    collection_metadata={"hnsw:space": "cosine"}
                )
            self.cosine_collection.add_documents(
                documents=chunks
            )
            return{
                "message":"document added successfully !"
            }
        except Exception as e:
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail={
                "error":str(e)
            })
        
# dot collection 

    def dot_table(self,chunks):
        try:
            if self.dot_collection is None:
                self.dot_collection=Chroma(
                    collection_name="dot_collection",
                    persist_directory="db",
                    embedding_function=self.emb_model,
                    collection_metadata={"hnsw:space": "ip"}
                )
            self.dot_collection.add_documents(
                documents=chunks
            )
            return{
                "message":"document added successfully !"
            }
        except Exception as e:
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail={
                "error":str(e)
            })
# euclidean_collection

    def euclidean_table(self,chunks):
        try:
            if self.euclidean_collection is None:
                self.euclidean_collection=Chroma(
                    collection_name="euclidean_collection",
                    persist_directory="db",
                    embedding_function=self.emb_model,
                    collection_metadata={"hnsw:space": "l2"}
                )
            self.euclidean_collection.add_documents(
                documents=chunks
            )
            return{
               "message" :"document added successfully !"
            }
        except Exception as e:
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail={
                "error":str(e)
            })



    def search_cosine(self,request:str):
        try:
            chunks=self.cosine_collection.similarity_search_with_score(query=request,k=5)
            return chunks
        except Exception as e :
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail={
                "error":str(e)
            }) 
    def search_dot(self,request:str):
        try:
            chunks=self.dot_collection.similarity_search_with_score(query=request,k=5)
            return chunks
        except Exception as e :
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail={
                "error":str(e)
            })

    def search_euclidean(self,request:str):
        try:
            chunks=self.euclidean_collection.similarity_search_with_score(query=request,k=5)
            return chunks
        except Exception as e :
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail={
                "error":str(e)
            })
store=Vector_store()
def get_db():
    return store