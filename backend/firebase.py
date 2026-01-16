import firebase_admin
from firebase_admin import credentials, firestore
import os

cred = credentials.Certificate("firebase-service-account.json")

firebase_admin.initialize_app(cred, {
    "projectId": os.getenv("FIREBASE_PROJECT_ID")
})

db = firestore.client()
