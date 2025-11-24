# 📝 Django To-Do API  
A clean and modular **Task Management API** built using Django REST Framework (DRF) with Task–Priority–Reminder relationships.

---

## 🚀 Features
- Create, update, delete Tasks  
- Assign Priority to tasks  
- Add Reminders to tasks  
- Clean API structure using APIViews + ViewSets  
- DRF Browsable API  
- Router-based endpoints for ViewSets  
- Fully relational models (Task ↔ Priority ↔ Reminder)

---

## 📁 Project Structure
django_api_project/  
│  
├── todo_app/  
│   ├── models.py  
│   ├── serializers.py  
│   ├── views.py  
│   ├── urls.py  
│   └── admin.py  
│  
├── django_api_project/  
│   ├── settings.py  
│   ├── urls.py  
│  
└── manage.py  

---

# 🧠 Understanding the Relationships

### Task Model
- Main activity item  
- Linked to Priority (ForeignKey)  
- Can have multiple reminders  

### Priority Model
- Defines High, Medium, Low levels  
- Can be assigned to multiple tasks  

### Reminder Model
- Stores reminder date & message  
- Linked to Task  

---

# 📘 Models You Created

### Task Model Fields
- title  
- description  
- is_completed  
- created_at  
- updated_at  
- priority (ForeignKey to Priority)  

### Priority Model Fields
- name  
- level (1=High, 2=Medium, 3=Low)  

### Reminder Model Fields
- remind_at  
- message  
- task (ForeignKey to Task)  

---

# 🔧 Serializers
You created:
- TaskSerializer  
- PrioritySerializer  
- ReminderSerializer  
These convert Model objects ↔ JSON for API responses.

---

# 👁 Views Used in Project

### APIViews
- TaskListCreateAPIView  
- TaskRetrieveUpdateDeleteAPIView  

### ViewSets
- PriorityViewSet  
- ReminderViewSet  

APIViews = more control  
ViewSets = automatic CRUD routes  

---

# 🌐 API URLs

### Task API (Manual URLs)
/api/tasks/ → GET, POST  
/api/tasks/<id>/ → GET, PUT, PATCH, DELETE  

### Priority API (Router)
/api/priority/ → GET, POST  
/api/priority/<id>/ → GET, PUT, PATCH, DELETE  

### Reminder API (Router)
/api/reminders/ → GET, POST  
/api/reminders/<id>/ → GET, PUT, PATCH, DELETE  

---

# 🛠 Steps Completed

1. Created models — Task, Priority, Reminder  
2. Linked Task with Priority  
3. Linked Reminder with Task  
4. Created all serializers  
5. Created APIViews + ViewSets  
6. Added manual URLs + router URLs  
7. Registered app URLs in the main project  
8. Added tasks using Django shell  
9. Assigned priority to tasks  
10. Added reminders  
11. Verified relationships (task → priority → reminders)  

---

# 🧪 Testing Your API

Run the local server:

Test in browser:
- http://127.0.0.1:8000/api/tasks/  
- http://127.0.0.1:8000/api/priority/  
- http://127.0.0.1:8000/api/reminders/  

---

# 🖼 Sample API Output (Priority API)

---

# 💡 How Backend Connects With Frontend
- Frontend (React, Angular, Vue, Android) sends HTTP requests  
- Django API returns clean JSON  
- Frontend renders UI and interacts with your API  
- Backend handles:  
  - Business logic  
  - Database  
  - Validation  
  - Security  
  - Serializing data  

---

# 📌 Future Enhancements
- JWT Auth  
- User-specific tasks  
- Pagination  
- Search & filters  
- Email/SMS reminders  
- Activity logs  

---

# ✅ Summary  
This project demonstrates complete CRUD operations and real relationships:
- Priority → Task  
- Task → Reminder  

It is clean, modular, API-ready, and suitable for your portfolio.

