from flask import (
    Flask,
    render_template,
    request,
    jsonify,
    send_file
)

from io import BytesIO

from pricing.calculator import generate_quote
from pdf_generator import generate_pdf
from database import init_db, save_quote, get_all_quotes

app = Flask(__name__)

# Initialize Database
init_db()


# =====================================
# HOME PAGE
# =====================================

@app.route("/")
def home():
    return render_template("index.html")


# =====================================
# QUOTATION PAGE
# =====================================

@app.route("/quotation")
def quotation():
    return render_template("quotation.html")


# =====================================
# GENERATE QUOTE API
# =====================================

@app.route("/api/quote", methods=["POST"])
def quote():

    try:

        data = request.get_json()

        if not data:
            return jsonify({
                "success": False,
                "message": "No data received."
            }), 400

        quotation = generate_quote(data)

        # Save quotation to database
        db_id = save_quote(quotation)

        # Professional Quote ID
        quotation["quote_id"] = f"QC-{db_id:05d}"

        return jsonify({
            "success": True,
            "quotation": quotation
        })

    except Exception as e:

        return jsonify({
            "success": False,
            "message": str(e)
        }), 500


# =====================================
# DOWNLOAD PDF
# =====================================

@app.route("/download-pdf", methods=["POST"])
def download_pdf():

    try:

        quotation = request.get_json()

        pdf = generate_pdf(quotation)

        return send_file(
            BytesIO(pdf),
            as_attachment=True,
            download_name=f"{quotation['quote_id']}.pdf",
            mimetype="application/pdf"
        )

    except Exception as e:

        return jsonify({
            "success": False,
            "message": str(e)
        }), 500


# =====================================
# ADMIN DASHBOARD
# =====================================

@app.route("/admin")
def admin():

    quotes = get_all_quotes()

    total_quotes = len(quotes)

    total_revenue = sum(q["total"] for q in quotes)

    avg_quote = (
        total_revenue / total_quotes
        if total_quotes else 0
    )

    urgent_quotes = sum(
        1
        for q in quotes
        if q["urgency"] == "Urgent"
    )

    return render_template(
        "admin.html",
        quotes=quotes,
        total_quotes=total_quotes,
        total_revenue=total_revenue,
        avg_quote=avg_quote,
        urgent_quotes=urgent_quotes
    )


# =====================================
# API TO FETCH ALL QUOTES (Optional)
# =====================================

@app.route("/api/quotes")
def api_quotes():

    quotes = get_all_quotes()

    data = []

    for quote in quotes:

        data.append({

            "id": f"QC-{quote['id']:05d}",

            "client": quote["client"],

            "project": quote["project"],

            "pages": quote["pages"],

            "urgency": quote["urgency"],

            "timeline": quote["timeline"],

            "complexity": quote["complexity"],

            "subtotal": quote["subtotal"],

            "gst": quote["gst"],

            "total": quote["total"],

            "created_at": quote["created_at"]

        })

    return jsonify(data)


# =====================================
# RUN APPLICATION
# =====================================

if __name__ == "__main__":
    app.run(debug=True)