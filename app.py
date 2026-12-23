from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/membership')
def membership():
    plans = [
        {"name": "Basic", "price": "Rs 500 / Month",
         "features": ["Borrow up to 3 Books", "Access to Reading Halls", "Library Catalog Access", "1 Event / Month", "Free Wi-Fi"]},
        {"name": "Standard", "price": "Rs 1,000 / Month",
         "features": ["Borrow up to 8 Books", "Access to Reading Halls", "Library Catalog Access", "4 Events / Month", "Free Wi-Fi", "Study Room Reservation (4 hrs/month)", "Digital Library Access"]},
        {"name": "Premium", "price": "Rs 1,500 / Month",
         "features": ["Borrow up to 15 Books", "Access to Reading Halls", "Library Catalog Access", "Unlimited Events", "Free Wi-Fi", "Study Room Reservation (10 hrs/month)", "Digital Library Access", "Priority Book Reservations"]}
    ]
    return render_template('membership.html', plans=plans)

if __name__ == '__main__':
    app.run(debug=True)