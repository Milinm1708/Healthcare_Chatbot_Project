
## Project Overview / परियोजना अवलोकन

Ye ek complete AI-powered Healthcare Chatbot hai jo Django framework mein bana hai. Is project mein:
- ✅ Beautiful Login Page with authentication
- ✅ Interactive Chatbot Interface 
- ✅ AI-based symptom analysis using healthcare dataset
- ✅ Disease prediction with precautions
- ✅ Modern responsive UI design
- ✅ Real-time chat functionality

---

## 📋 Features

1. **User Authentication System**
   - Secure login/logout functionality
   - Session management
   - User-specific chat history

2. **AI Healthcare Chatbot**
   - Symptom-based disease prediction
   - Multiple disease suggestions with confidence scores
   - Detailed disease descriptions
   - Precautionary measures
   - Interactive chat interface

3. **Modern UI/UX**
   - Beautiful gradient designs
   - Smooth animations
   - Responsive layout
   - Real-time typing indicators
   - Quick suggestion buttons

---

### Step 1: Python Install Karein (if not installed)

**Windows:**
```bash
# Python 3.8+ download karein https://www.python.org/downloads/
# Installation ke time "Add Python to PATH" checkbox check karein
```

**Linux/Mac:**
```bash
sudo apt update
sudo apt install python3 python3-pip
```

---

### Step 2: Project Setup

#### 2.1: Project Folder ko Extract karein
```bash
# Downloaded folder ko extract karein
# Terminal/Command Prompt open karein aur project folder mein jaayen

cd healthcare_chatbot_project
```

#### 2.2: Virtual Environment Create karein (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

---

### Step 3: Dependencies Install karein

```bash
pip install -r requirements.txt
```

Agar koi error aaye toh manually install karein:
```bash
pip install Django==4.2.7
pip install pandas==2.1.3
pip install numpy==1.26.2
```

---

### Step 4: Database Setup

```bash
# Database migrations run karein
python manage.py makemigrations
python manage.py migrate
```

---

### Step 5: Admin User Create karein (Superuser)

```bash
python manage.py createsuperuser
```

**Credentials enter karein:**
- Username: `admin` (ya apni choice ka naam)
- Email: `admin@example.com` (optional)
- Password: `admin123` (strong password use karein)
- Password confirmation: `admin123`

**Important:** Login page pe ye hi credentials use karein!

---

### Step 6: Server Start karein 🎉

```bash
python manage.py runserver
```

Server successfully start hone ke baad output dikhega:
```
Starting development server at http://127.0.0.1:8000/
```

---

### Step 1: Browser Open karein
```
http://127.0.0.1:8000/
```
या
```
http://localhost:8000/
```

### Step 2: Login karein
- Username: admin (jo aapne step 5 mein banaya)
- Password: admin123 (jo aapne step 5 mein set kiya)

### Step 3: Chatbot Use karein
- Login hone ke baad chatbot page open hoga
- "Welcome to AI Healthcare Chatbot" message dikhega
- Quick suggestions use kar sakte hain ya direct symptoms type karein

**Example Messages:**
```
"I have fever and headache"
"I'm experiencing stomach pain and vomiting"
"I have skin rash and itching"
"Help"
```

### Step 4: Response dekhein
- Bot aapke symptoms analyze karega
- Possible diseases suggest karega with confidence percentage
- Disease description aur precautions provide karega

---

## 📁 Project Structure

```
healthcare_chatbot_project/
│
├── healthcare_project/          # Main Django project
│   ├── __init__.py
│   ├── settings.py             # Project settings
│   ├── urls.py                 # Main URL configuration
│   ├── wsgi.py                 # WSGI config
│   └── asgi.py                 # ASGI config
│
├── chatbot/                     # Main chatbot app
│   ├── templates/              # HTML templates
│   │   ├── login.html         # Login page
│   │   └── chatbot.html       # Chatbot interface
│   │
│   ├── data/                   # Healthcare datasets
│   │   ├── dataset.csv
│   │   ├── Symptom-severity.csv
│   │   ├── symptom_Description.csv
│   │   └── symptom_precaution.csv
│   │
│   ├── __init__.py
│   ├── admin.py               # Admin configuration
│   ├── apps.py                # App configuration
│   ├── models.py              # Database models
│   ├── views.py               # View functions
│   ├── urls.py                # App URLs
│   └── healthcare_ai.py       # AI logic for chatbot
│
├── manage.py                   # Django management script
├── requirements.txt            # Python dependencies
├── db.sqlite3                 # Database (auto-generated)
└── README.md                  # This file
```

---



### Problem 1: "Django not found" error
**Solution:**
```bash
pip install Django==4.2.7
```

### Problem 2: "No module named 'pandas'" error
**Solution:**
```bash
pip install pandas numpy
```

### Problem 3: Login credentials not working
**Solution:**
```bash
# Naya superuser create karein
python manage.py createsuperuser
```

### Problem 4: Port already in use (8000)
**Solution:**
```bash
# Different port use karein
python manage.py runserver 8080

# Ya process kill karein
# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID_NUMBER> /F

# Linux/Mac:
lsof -ti:8000 | xargs kill -9
```

### Problem 5: CSS/Styling not loading
**Solution:**
```bash
# Static files collect karein (production mein)
python manage.py collectstatic
```

### Problem 6: Database errors
**Solution:**
```bash
# Delete existing database and recreate
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

---

## 💡 Important Notes

1. **Development Server:** 
   - Ye server sirf development ke liye hai
   - Production mein use karne ke liye proper hosting setup karein

2. **Security:**
   - `settings.py` mein `SECRET_KEY` change karein production mein
   - `DEBUG = False` set karein production mein
   - Strong passwords use karein

3. **Data Privacy:**
   - User data database mein store hota hai
   - Chat history saved rehti hai

4. **Medical Disclaimer:**
   - Ye AI predictions informational purpose ke liye hain
   - Professional medical advice ka substitute nahi hai
   - Serious health issues ke liye doctor se consult karein

---

## 🎯 How the AI Works / AI कैसे काम करता है

1. **Symptom Recognition:**
   - User input ko analyze karta hai
   - Dataset mein available symptoms se match karta hai

2. **Disease Prediction:**
   - Matched symptoms ke basis pe diseases find karta hai
   - Confidence score calculate karta hai
   - Top 3 probable diseases return karta hai

3. **Information Retrieval:**
   - Disease description provide karta hai
   - Precautionary measures suggest karta hai
   - Severity information deta hai

---

## 📊 Dataset Information

Project mein 4 CSV files hain:

1. **dataset.csv** - Diseases with their symptoms (4200+ records)
2. **Symptom-severity.csv** - Symptom severity weights
3. **symptom_Description.csv** - Disease descriptions
4. **symptom_precaution.csv** - Precautionary measures

---

## 🔐 Default Admin Access

**Django Admin Panel:**
```
URL: http://127.0.0.1:8000/admin/
Username: admin
Password: admin123
```

Admin panel mein aap:
- Users manage kar sakte hain
- Chat history dekh sakte hain
- Database entries edit kar sakte hain

---

## 📝 Additional Commands

### Create new user (not admin)
```bash
python manage.py shell
>>> from django.contrib.auth.models import User
>>> User.objects.create_user('username', 'email@example.com', 'password')
>>> exit()
```

### View all users
```bash
python manage.py shell
>>> from django.contrib.auth.models import User
>>> User.objects.all()
>>> exit()
```

### Clear chat history
```bash
python manage.py shell
>>> from chatbot.models import ChatHistory
>>> ChatHistory.objects.all().delete()
>>> exit()
```

---

## 🎨 Customization Tips

### Change Colors:
Edit `chatbot.html` and `login.html` templates:
```css
/* Main gradient colors */
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);

/* Change to your colors */
background: linear-gradient(135deg, #YOUR_COLOR_1 0%, #YOUR_COLOR_2 100%);
```

### Change App Name:
Edit templates and replace "AI Healthcare Chatbot" with your name

### Add More Features:
- Modify `views.py` for new pages
- Update `healthcare_ai.py` for AI improvements
- Add new templates in `templates/` folder

---

## 🆘 Support & Help

**Agar koi problem aaye:**

1. Error message carefully padhein
2. README ke Troubleshooting section check karein
3. Dependencies properly install hain ya nahi verify karein
4. Python version 3.8+ hai ya nahi check karein

**Common Issues:**
- Import errors → Dependencies install karein
- Database errors → Migrations run karein
- Login issues → Superuser create karein
- Server not starting → Port change karein

---

## 📞 Project Information

**Technology Stack:**
- Backend: Django 4.2.7
- Frontend: HTML5, CSS3, JavaScript
- AI/ML: Pandas, NumPy
- Database: SQLite3

**Created by:** Milind Mehta
**Date:** January 2026
**Purpose:** AI Healthcare Chatbot Demo Project

---

## ✅ Quick Start Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment created & activated
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Migrations run (`python manage.py migrate`)
- [ ] Superuser created (`python manage.py createsuperuser`)
- [ ] Server started (`python manage.py runserver`)
- [ ] Browser opened at http://127.0.0.1:8000/
- [ ] Successfully logged in
- [ ] Chatbot working properly

---

## 🎉 Congratulations!

Agar aapne successfully project setup kar liya hai, toh ab aap:
- Healthcare chatbot use kar sakte hain
- Symptoms analyze kar sakte hain
- Disease predictions dekh sakte hain
- Code ko customize kar sakte hain

**Happy Coding! 🚀**

---

## 📄 License

This project is for educational purposes only. 
Dataset credit: Kaggle Healthcare Dataset

---

## 🔮 Future Enhancements (Optional)

Agar aap project ko improve karna chahte hain:

1. **Add More Features:**
   - Medicine recommendations
   - Appointment booking
   - Health tips
   - BMI calculator

2. **Improve AI:**
   - Machine learning models
   - Natural language processing
   - Better symptom matching

3. **Better UI:**
   - Dark mode
   - Multiple languages
   - Voice input
   - Chat export

4. **Database:**
   - PostgreSQL for production
   - Cloud storage for files
   - Redis for caching

---


**Thank you for using AI Healthcare Chatbot! 🏥**
