from flask import Blueprint, jsonify , request
from db import get_connection
from logger_config import logger
from flask_jwt_extended import jwt_required
payment_bp = Blueprint("payment_bp", __name__)
@payment_bp.route("/api/payments/all", methods=["GET"])
#@jwt_required()
def get_all_payments():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""SELECT PAYMENT_ID,CUSTOMER_ID,AMOUNT,CURRENCY,REFERENCE,STATUS FROM payments""")
    rows = cursor.fetchone()
    payments = []

    for row in rows:
        payments.append({
            "payment_id": row[0],
            "customer_id": row[1],
            "amount": float(row[2]),
            "currency": row[3],
            "reference": row[4],
            "status": row[5]
        })

    cursor.close()
    conn.close()

    return jsonify(payments)
@payment_bp.route("/api/payments", methods=["POST"])
@jwt_required()
def create_payment():

    try:
        data = request.get_json()
        logger.info(
            f"POST /api/payments Request: {data}"
        )

        customer_id = data.get("customer_id")
        amount = data.get("amount")
        currency = data.get("currency")
        idempotency_key = data.get("idempotency_key")

        if not customer_id:
            return {"message": "customer_id required"}, 400
        if amount is None:
            return {"message": "amount required"}, 400
        if amount <= 0:
            return {"message": "amount must be greater than 0"}, 400
        if not currency:
            return {"message": "currency required"}, 400
        if not idempotency_key:
            return {"message": "idempotency_key required"}, 400

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT PAYMENT_ID
            FROM PAYMENTS
            WHERE IDEMPOTENCY_KEY = :1
            """,
            (idempotency_key,)
        )
        existing_payment = cursor.fetchone()
        if existing_payment:
            logger.warning(
                f"Duplicate Payment Attempt: {idempotency_key}"
            )
            cursor.close()
            conn.close()

            return {
                "message": "Payment already processed"
            }, 409

        cursor.execute(
            "SELECT PAYMENT_SEQ.NEXTVAL FROM DUAL"
        )

        seq = cursor.fetchone()[0]
        reference = f"PAY{seq}"

        cursor.execute(
            """
            INSERT INTO PAYMENTS(CUSTOMER_ID,AMOUNT,CURRENCY,REFERENCE,IDEMPOTENCY_KEY)VALUES(:1,:2,:3,:4,:5)
            """,( customer_id,amount,currency,reference,idempotency_key)
        )
        conn.commit()
        logger.info(
            f"Payment Created Successfully Reference={reference}"
        )
        cursor.close()
        conn.close()

        return {
            "message": "Payment Created",
            "reference": reference
        }, 201
    except Exception as e:

        logger.error(
            f"Error: {str(e)}"
        )
        return {
            "message": "Internal Server Error"
        }, 500

@payment_bp.route("/api/payments/spec/<int:payment_id>", methods=["GET"])
#@jwt_required()
def get_payment_by_id(payment_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT PAYMENT_ID,
               CUSTOMER_ID,
               AMOUNT,
               CURRENCY,
               REFERENCE,
               STATUS
        FROM PAYMENTS
        WHERE PAYMENT_ID = :1
        """,
        (payment_id,)
    )

    row = cursor.fetchone()

    cursor.close()
    conn.close()

    if not row:
        return {
            "message":"Payment Not Found"
        },404

    return {
        "payment_id": row[0],
        "customer_id": row[1],
        "amount": float(row[2]),
        "currency": row[3],
        "reference": row[4],
        "status": row[5]
    },200

@payment_bp.route("/api/payments/spec/<int:payment_id>", methods=["PUT"])
@jwt_required()
def update_payment(payment_id):

    data = request.get_json()

    amount = data.get("amount")
    currency = data.get("currency")
    status = data.get("status")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE PAYMENTS
        SET AMOUNT=:1,
            CURRENCY=:2,
            STATUS=:3
        WHERE PAYMENT_ID=:4
        """,
        (
            amount,
            currency,
            status,
            payment_id
        )
    )

    conn.commit()

    if cursor.rowcount == 0:

        cursor.close()
        conn.close()

        return {
            "message":"Payment Not Found"
        },404

    cursor.close()
    conn.close()

    return {
        "message":"Payment Updated"
    },200

@payment_bp.route("/api/payments/spec/<int:payment_id>", methods=["DELETE"])
@jwt_required()
def delete_payment(payment_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM PAYMENTS
        WHERE PAYMENT_ID=:1
        """,
        (payment_id,)
    )

    conn.commit()

    if cursor.rowcount == 0:

        cursor.close()
        conn.close()

        return {
            "message":"Payment Not Found"
        },404

    cursor.close()
    conn.close()

    return {
        "message":"Payment Deleted"
    },200