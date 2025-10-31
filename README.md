# Beautiful Flask App with Sky Green Theme 🌊✨

A stunning Flask application with beautiful animations and a sky-green color scheme featuring user registration and feedback forms.

## Features ✨

- **Beautiful Sky Green Theme**: Gradient backgrounds with soothing sky-green colors
- **Smooth Animations**: Form inputs, buttons, and page transitions with elegant animations
- **Registration Form**: User registration with validation (username, email, password)
- **Feedback Form**: Simple feedback submission form
- **Flash Messages**: Animated success and error messages
- **Responsive Design**: Works perfectly on all devices
- **Form Validation**: Built with Flask-WTF and WTForms

## Installation 🚀

1. **Navigate to the Flask App folder**:
   ```bash
   cd "Flask App"
   ```

2. **Install required dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application 🏃

Run the Flask application:
```bash
python app.py
```

The application will start on `http://127.0.0.1:5000/`

## How to Use 📝

1. **Home Page**: Visit `http://127.0.0.1:5000/` - redirects to registration form
2. **Registration**: Fill in username (4-25 chars), email, and password (min 6 chars)
3. **Feedback**: Visit `http://127.0.0.1:5000/feedback` to submit feedback
4. **Thank You Page**: After submission, see a beautiful animated success message

## Project Structure 📁

```
Flask App/
│
├── app.py                  # Main Flask application
├── form.py                 # Flask-WTF forms (RegistrationForm)
├── requirements.txt        # Python dependencies
│
├── static/
│   └── style.css          # Beautiful sky-green themed CSS with animations
│
└── templates/
    ├── base.html          # Base template with header and footer
    ├── register.html      # Registration form page
    ├── feedback.html      # Feedback form page
    └── thankyou.html      # Success page with animated checkmark
```

## Color Scheme 🎨

- **Sky Green**: #87CEEB
- **Light Sky Green**: #B0E0E6
- **Dark Sky Green**: #4682B4
- **Accent Green**: #5FD3BC

## Animations Included 🎭

- Gradient background shift
- Slide-down header
- Fade-in form containers
- Input focus scaling
- Button hover effects with ripple
- Animated flash messages
- Bouncing success checkmark
- Shimmer effects

## Technologies Used 💻

- Flask 3.0.0
- Flask-WTF 1.2.1
- WTForms 3.1.1
- Email Validator 2.1.0
- HTML5 & CSS3

## Notes 📌

- Default secret key is set in `app.py` - change it for production
- Debug mode is enabled - disable for production deployment
- Forms include client-side and server-side validation

Enjoy your beautiful Flask application! 🎉

