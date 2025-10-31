# 🚀 Quick Start Guide

## Method 1: Using the Batch File (Windows)
Double-click `run.bat` in the Flask App folder

## Method 2: Using Command Line

### Step 1: Open Terminal/PowerShell
Navigate to the Flask App folder:
```bash
cd "C:\Users\rajve\OneDrive\Desktop\Projects\Flask App"
```

### Step 2: Ensure Dependencies are Installed
```bash
pip install Flask Flask-WTF WTForms email-validator
```

### Step 3: Run the Application
```bash
python app.py
```

### Step 4: Open Your Browser
Visit: `http://127.0.0.1:5000/`

## 🎯 What You'll See

### Home Page (Registration Form)
- Beautiful sky-green gradient background
- Animated registration form
- Fields: Username, Email, Password
- Validation messages if you enter invalid data

### Try These:
1. **Valid Registration**:
   - Username: `john_doe` (4-25 chars)
   - Email: `john@example.com`
   - Password: `password123` (min 6 chars)
   - Click "Register" → See success animation!

2. **Test Validation**:
   - Try username less than 4 characters
   - Try invalid email format
   - Try password less than 6 characters
   - See beautiful error messages!

### Feedback Page
Visit: `http://127.0.0.1:5000/feedback`
- Name field
- Message textarea
- Submit to see thank you page

## 🎨 Features to Notice

1. **Background Animation**: Gradient shifts smoothly
2. **Form Focus**: Click any input field - see the glow!
3. **Button Hover**: Hover over buttons - see ripple effect
4. **Success Page**: Animated checkmark appears
5. **Flash Messages**: Colorful animated notifications
6. **Header/Footer**: Slide in on page load

## 🛑 To Stop the Server
Press `Ctrl + C` in the terminal

## 📝 File Structure
```
Flask App/
├── app.py              ← Main Flask application
├── form.py             ← Form definitions
├── requirements.txt    ← Dependencies
├── run.bat            ← Quick run script
├── static/
│   └── style.css      ← Beautiful CSS with animations
└── templates/
    ├── base.html      ← Base template
    ├── register.html  ← Registration form
    ├── feedback.html  ← Feedback form
    └── thankyou.html  ← Success page
```

## 🔧 Troubleshooting

### Issue: "Module not found: flask"
**Solution**: Install Flask
```bash
pip install Flask Flask-WTF WTForms email-validator
```

### Issue: "No module named 'form'"
**Solution**: Make sure `form.py` exists in the Flask App folder

### Issue: Template not found
**Solution**: Ensure `templates/` folder exists with all HTML files

### Issue: CSS not loading
**Solution**: Ensure `static/style.css` exists

## 🎉 Enjoy!
Your beautiful Flask app with sky-green animations is ready to use!

