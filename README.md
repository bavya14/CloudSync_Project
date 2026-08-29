# ☁️ CloudSync

### Intelligent File Synchronization Across Cloud Platforms

CloudSync is a Flask-based cloud file synchronization and backup system designed to demonstrate how files can be uploaded, synchronized across multiple storage locations, backed up automatically, and protected using file integrity and conflict detection mechanisms.

---

## 📌 Project Overview

CloudSync provides a centralized dashboard for managing files and synchronizing them across multiple simulated cloud storage environments.

The project demonstrates important concepts used in cloud computing such as:

- File synchronization
- Distributed storage
- Backup management
- Data integrity
- Conflict detection
- Duplicate content detection
- Storage monitoring concepts
- Activity logging

> **Note:** Cloud A and Cloud B are simulated local cloud storage environments for this academic project. No AWS or paid cloud service is required.

---

## ✨ Features

### 📤 File Upload

Users can upload supported files through the CloudSync dashboard.

### ☁️ Multi-Cloud Synchronization

Uploaded files are automatically synchronized to:

- Cloud A
- Cloud B
- Backup Storage

### 💾 Automatic Backup

A backup copy is created automatically whenever a file is successfully synchronized.

### ⬇️ File Download

Users can download synchronized files from the dashboard.

### 🗑️ File Deletion

Deleting a file removes it from:

- Main storage
- Cloud A
- Cloud B
- Backup storage

### ⚠️ Smart Conflict Detection

CloudSync detects when a file with the same filename already exists and prevents accidental overwriting.

### 🔐 SHA-256 File Integrity

CloudSync calculates the SHA-256 hash of files to verify file content.

This helps detect duplicate files even when they have different filenames.

### 📜 Sync Activity History

The system records important activities such as:

- Successful synchronization
- File deletion
- Filename conflicts
- Duplicate content detection

### 📊 Dashboard

The dashboard displays:

- Total files
- Cloud A files
- Cloud B files
- Backup files
- Synchronization status
- File activity history

---

## 🏗️ System Architecture

```text
                    ┌──────────────────────┐
                    │      User            │
                    │   Web Dashboard      │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │      Flask App       │
                    │      app.py          │
                    └──────────┬───────────┘
                               │
              ┌────────────────┼────────────────┐
              │                │                │
              ▼                ▼                ▼
        ┌───────────┐    ┌───────────┐    ┌───────────┐
        │  Cloud A  │    │  Cloud B  │    │  Backup   │
        │  Storage  │    │  Storage  │    │  Storage  │
        └───────────┘    └───────────┘    └───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │   Sync History       │
                    │   + SHA-256 Check    │
                    └──────────────────────┘
                    🛠️ Technologies Used
Technology	Purpose
Python	Application development
Flask	Web framework
HTML5	Frontend structure
CSS3	Dashboard styling
JavaScript	Frontend interactions
SHA-256	File integrity checking
JSON	Activity history storage
Git	Version control
GitHub	Source code hosting
📂 Project Structure
CloudSync_Project/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   └── js/
│
├── services/
│
├── uploads/
│
├── cloud_storage/
│   ├── cloud_a/
│   ├── cloud_b/
│   └── backup/
│
├── sync_history.json
│
└── venv/
⚙️ Installation
1. Clone the repository
git clone YOUR_GITHUB_REPOSITORY_URL
2. Open the project
cd CloudSync_Project
3. Create a virtual environment
python -m venv venv
4. Activate the virtual environment
Windows
venv\Scripts\activate
5. Install dependencies
pip install -r requirements.txt
6. Run the application
python app.py
7. Open the dashboard

Open your browser and visit:

http://127.0.0.1:5000
🧪 Testing

The following tests have been implemented:

Test 1 — File Upload

Upload a supported file.

Expected result:

File uploaded successfully.
Test 2 — Synchronization

Verify that the file appears in:

cloud_storage/cloud_a/
cloud_storage/cloud_b/
cloud_storage/backup/
Test 3 — Conflict Detection

Upload the same filename again.

Expected result:

Conflict detected.
File was not overwritten.
Test 4 — Duplicate Content Detection

Upload the same file content using a different filename.

Expected result:

Duplicate content detected.
Upload skipped.
Test 5 — File Deletion

Delete a synchronized file.

Expected result:

File removed from all storage locations.
Test 6 — Activity History

Verify that synchronization and conflict activities appear in the dashboard.

🔐 Security and Reliability

CloudSync uses several mechanisms to improve reliability:

Secure filenames using Werkzeug
SHA-256 file hashing
Duplicate content detection
Conflict prevention
Automatic backup
Activity logging
Restricted file extensions
☁️ Cloud Computing Concept

This project demonstrates the concept of multi-cloud file synchronization.

In a real cloud deployment, Cloud A and Cloud B could represent different cloud providers such as:

Cloud A → Amazon S3
Cloud B → Google Cloud Storage
Backup  → Azure Blob Storage

For this academic implementation, these cloud environments are simulated using local folders so that the complete project can be developed and demonstrated without requiring paid cloud services.

🚀 Future Enhancements

Possible future improvements include:

User authentication
Database integration
Real AWS S3 integration
Google Cloud Storage integration
Azure Blob Storage integration
Cloud storage usage monitoring
File versioning
Scheduled backups
Email notifications
Encryption
REST API
Docker deployment
Cloud-based deployment
AI-based storage optimization
🎯 Project Objectives

The main objectives of CloudSync are:

To demonstrate multi-cloud file synchronization.
To provide automatic file backup.
To prevent accidental file overwriting.
To detect duplicate file content.
To verify file integrity using SHA-256.
To maintain synchronization activity history.
To provide a simple cloud management dashboard.
👩‍💻 Project Type

Academic Cloud Computing Project

Project Name: CloudSync

Technology: Python + Flask

Cloud: Simulated Multi-Cloud Environment

📜 License

This project is created for educational and academic purposes.