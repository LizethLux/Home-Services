from flask import Flask, render_template, request, session, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash
from db import get_connection

app = Flask(__name__)
app.secret_key = "hom1e"

def login_required():
    if "user_id" not in session:
        return redirect(url_for("login"))
    return None

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/services/<service_name>")
def service_page(service_name):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    query = """
    SELECT
        s.service_id,
        sp.business_name AS name,
        sp.Bio AS description,
        sp.service_area,
        s.price
    FROM service s
    JOIN service_provider sp
    ON s.provider_id = sp.provider_id
    WHERE Lower(s.service_name) LIKE LOWER(%s)
    """
    
    cursor.execute(query, (f"%{service_name}%",))
    providers = cursor.fetchall()


    cursor.close()
    connection.close()

    return render_template(
          "service.html",
          service_name=service_name,
          providers=providers)


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        query = "SELECT * FROM users WHERE email = %s"
        cursor.execute(query, (email,))

        user = cursor.fetchone()
        cursor.close()
        connection.close()

        if user and check_password_hash(user["password"], password):
            session["user_id"] = user["user_id"]
            session["first_name"] = user["first_name"]
            return redirect(url_for("home"))
        else:
            return "Invalid email or password."

    return render_template("login.html")    
            


@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        first_name = request.form["first_name"]
        last_name = request.form["last_name"]
        email = request.form["email"]
        phone = request.form["phone"]
        password = generate_password_hash(request.form["password"])

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT user_id FROM users WHERE email = %s",
            (email,)
        )

        existing_user = cursor.fetchone()

        if existing_user:
            cursor.close()
            connection.close()
            return "An account with this email already exists."

        query = """
            INSERT INTO users (first_name, last_name, email, phone, password)
            VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(query, (first_name, last_name, email, phone, password))
        connection.commit()

        cursor.close()
        connection.close()

        return "Account created successfully! You can now log in."

    return render_template("signup.html")

@app.route("/book/<int:service_id>", methods=["GET", "POST"])
def book_service(service_id):
    if "user_id" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        service_date = request.form["service_date"]

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT client_id FROM client WHERE user_id = %s",
            (session["user_id"],)
        )

        client = cursor.fetchone()

        if not client:
            cursor.execute(
                "INSERT INTO client (user_id) VALUES (%s)",
                (session["user_id"],)
            )
            connection.commit()
            client_id = cursor.lastrowid
        else:
            client_id = client[0]

        query = """
            INSERT INTO booking
            (client_id, service_id, booking_date, service_date, status)
            VALUES (%s, %s, NOW(), %s, %s)
        """

        cursor.execute(
            query,
            (client_id, service_id, service_date, "Pending")
        )

        connection.commit()
        cursor.close()
        connection.close()

        return "Booking submitted successfully!"

    return render_template("booking.html")



@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


if __name__ == "__main__":
        app.run(debug=True)