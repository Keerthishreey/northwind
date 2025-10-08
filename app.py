from flask import Flask, jsonify, request
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app)

db_config = {
    "host": "localhost",
    "user": "root",
    "password": "Sep25SQL@2025",
    "database": "northwind"
}

# ----------------------------
# Get all products
# ----------------------------
@app.route('/all_products', methods=['GET'])
def all_products():
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT p.ProductID, p.ProductName, p.UnitPrice, c.CategoryName
        FROM product p
        JOIN category c ON p.CategoryID = c.CategoryID
        ORDER BY p.ProductID;
    """)
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(data)

# ----------------------------
# Search products by name or category
# ----------------------------
@app.route('/search', methods=['GET'])
def search_products():
    query = request.args.get('q', '')
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT p.ProductID, p.ProductName, p.UnitPrice, c.CategoryName
        FROM product p
        JOIN category c ON p.CategoryID = c.CategoryID
        WHERE p.ProductName LIKE %s OR c.CategoryName LIKE %s;
    """, (f"%{query}%", f"%{query}%"))
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)
