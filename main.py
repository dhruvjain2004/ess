from flask import Flask
from payment_routes import payment_bp
from flask_jwt_extended import JWTManager
from auth import auth_bp
app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = "PaymentAPISecretKey"
jwt = JWTManager(app)
app.register_blueprint(payment_bp)
app.register_blueprint(auth_bp)
@app.route("/")
def home():
    return {
        "message" : "Payment API Running"
    }
if __name__ == "__main__":
    app.run(host='0.0.0.0',debug=True)