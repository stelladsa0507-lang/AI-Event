# Quick Firebase Setup Guide

## 🔥 Firebase Configuration Steps

### 1. Create Firebase Project
1. Go to https://console.firebase.google.com
2. Click "Create a project"
3. Enter project name: `ai-event-management`
4. Enable Google Analytics (optional)
5. Click "Create project"

### 2. Enable Required Services

#### Enable Authentication:
1. In Firebase Console → Authentication
2. Click "Get started"
3. Go to "Sign-in method" tab
4. Enable "Email/Password"

#### Enable Firestore:
1. In Firebase Console → Firestore Database
2. Click "Create database"
3. Choose "Start in test mode"
4. Select location (closest to you)

### 3. Generate Service Account Key

1. Go to Project Settings (gear icon) → Service accounts
2. Click "Generate new private key"
3. Download the JSON file
4. Rename it to `firebase-service-account.json`
5. Place it in the `backend` folder

### 4. Update .env File

Create `.env` file in backend folder:
```env
FIREBASE_PROJECT_ID=your-project-id-here
DEBUG=True
```

### 5. Deploy Security Rules

In Firebase Console → Firestore → Rules, paste:
```javascript
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /{document=**} {
      allow read, write: if true;
    }
  }
}
```

## 🚀 Quick Test

After setup, restart the server:
```bash
start_server.bat
```

Visit: http://localhost:8000/docs

## 🔧 Troubleshooting

### Error: "No such file or directory: firebase-service-account.json"
- Make sure the JSON file is in the `backend` folder
- Check the filename is exactly `firebase-service-account.json`

### Error: "Permission denied"
- Update Firestore rules to allow read/write
- Check if Firestore is enabled in Firebase Console

### Still having issues?
The server will run in development mode with mock data if Firebase is not configured.
You can test the API endpoints with sample data.

## 📱 Frontend Integration

Once Firebase is configured, update your React app's Firebase config:

```javascript
// firebase.js
import { initializeApp } from 'firebase/app';
import { getAuth } from 'firebase/auth';

const firebaseConfig = {
  apiKey: "your-api-key",
  authDomain: "your-project.firebaseapp.com",
  projectId: "your-project-id",
  // ... other config
};

const app = initializeApp(firebaseConfig);
export const auth = getAuth(app);
```