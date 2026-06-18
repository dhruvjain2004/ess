#from encodings import johab

from flask import Blueprint, jsonify , request
from db import get_connection
from logger_config import logger

# def get_all_payments():
#     conn = get_connection()
#     cursor = conn.cursor()
#     cursor.execute("""SELECT PAYMENT_ID,CUSTOMER_ID,AMOUNT,CURRENCY,REFERENCE,STATUS FROM payments""")
#     rows = cursor.fetchall()
#     #print(row)
#     if rows is None:
#         return {"message" : "None"}
#
#     for row in rows:
#         payments = [{
#                 "payment_id": rows[0],
#                 "customer_id": rows[1],
#                 "amount": float(rows[2]),
#                 "currency": rows[3],
#                 "reference": rows[4],
#                 "status": rows[5]
#             }]
#     #print(payments)
#     cursor.close()
#     conn.close()
#     return payments
#
# print(get_all_payments())

from flask import Blueprint, jsonify , request
from db import get_connection
from logger_config import logger
def get_all_payments():
    #global a
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""SELECT PAYMENT_ID,CUSTOMER_ID,AMOUNT,CURRENCY,REFERENCE,STATUS FROM payments""")
    rows = cursor.fetchall()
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
    #print(payments)
    return payments
    # cursor.close()
    # conn.close()
print(get_all_payments())