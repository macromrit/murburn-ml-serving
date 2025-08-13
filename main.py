from fastapi import FastAPI, UploadFile, File #  HTTPException, status, 
from fastapi.middleware.cors import CORSMiddleware

# from search_lib.local_data_bank import searchForThisFile
# from search_lib.rcsb_global_search import download_pdb

from ml_lib.ml_helper import classificationWrapper

# import base64

# from pydantic import ValidationError

# from schema import UserQuery
# from firebase_helper.firebase_helper import createEntryRelations

app = FastAPI()

origins = [
    "*",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Output Mapping
MURZYME_OUTPUT_MAPPING = {0: "Non-Murzyme", 1: "Murzyme"}


# @app.get("/get_all_pdb_details_from_local_bank/")
# def getAllPDBDetailsLocally():
#     return {"similar-chunks": searchForThisFile("")}


# @app.get("/get_pdb_details_from_local_bank/{search_kwd}")
# def getPDBDetailsLocally(search_kwd: str):
#     return {"similar-chunks": searchForThisFile(search_kwd)}

# @app.get("/get_pdb_details_from_rcsb/{pdb_id}")
# def getPDBDetailsGlobally(pdb_id: str):
#     file_content = download_pdb(pdb_id)
#     if file_content == False:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No such id exists")
#     return {"file-content": file_content}


# @app.get("/get_pdb_file_content/{file_path}")
# def getFileContent(file_path: str):
#     "%2F is a replacement for %2F"
#     with open(file_path.replace("%2F", "/"), 'rb') as jammer:
#         return base64.b64encode(jammer.read()).decode("utf-8") # encoded info


@app.get("/health-check")
def health_check():
   return {"status": "ok", "message": "API is running smoothly!"}
   



@app.post("/upload")
def upload_file(file: UploadFile = File(...)):
  """
  Endpoint for uploading a file.

  Args:
      file (UploadFile): File object representing the uploaded file.

  Returns:
      dict: Response dictionary containing information about the uploaded file.
  """
#   # Get the filename
#   filename = file.filename
#   # Get the content type (optional)
#   content_type = file.content_type

  content = file.file.read()
  # Save the uploaded file (replace with your desired logic)
  try:
    # with open(f"{filename}", "wb") as buffer:
    #     buffer.write(content)  # Write the file contents
    string_content = content.decode("utf-8")
    pdb_id = ""
    inpt = ""

    for i in string_content.split('\n'):
        if 'TITLE' in i or 'KEYWDS' in i:
            inpt+=i
        if "HEADER" in i:
           pdb_id = i.split()[-1]
    
    ans = classificationWrapper(inpt)

    return {"type": MURZYME_OUTPUT_MAPPING.get(ans), "PDB-Id": pdb_id}
  except Exception as e:
    return {"error": f"Error uploading file: {str(e)}"}


# @app.post("/store_query")
# def storeUserQuery(request: UserQuery):
#     try:
#         # inserting the data into DB here
#         createEntryRelations(
#             name = request.name,
#             email = request.email,
#             message = request.message,
#             phone = request.phone,
#             subject = request.subject
#         )

#         return {"message": "Uploaded the datapoint successfully!!!"}
#     except:
#         raise HTTPException(
#             status_code=status.HTTP_406_NOT_ACCEPTABLE, 
#             detail="Something went wrong, try again with a proper input"
#             )  # Unprocessable Entity
