import firebase_admin
from firebase_admin import credentials
from firebase_admin import firestore
from google.cloud.firestore_v1.base_query import FieldFilter, Or, And


cred = credentials.Certificate("firebase_helper/murburnconcept-61a60-firebase-adminsdk-58g33-b12f5cd86b.json")
firebase_admin.initialize_app(cred)
 

def createEntryRelations(name: str, email: str, message: str, phone: str, subject: str):
    db = firestore.client()
    try:
        doc_ref = db.collection("user-queries").document()
        data = {"name": name, "email": email, "message": message, "phone": phone, 'subject': subject}
        doc_ref.set(data)
        return True
    except:
        return False
  

# def receivedRequests(amrita_id):
#     db = firestore.client()
#     try:
#         doc_ref = db.collection('requested')
#         query = doc_ref.where(filter=FieldFilter("to", "==", amrita_id))
#         return [i.to_dict()["from"] for i in query.stream()]
#     except:
#         return

if __name__ == "__main__":
    # createEntryRelations("Amrit", "amritsubramanian.c@gmail.com", "Aum", "9003724367", "Lesee")
    pass