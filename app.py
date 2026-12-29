import csv
import io
from flask import Flask, render_template, request, send_file, flash, redirect, url_for
from main import clean_records

app = Flask(__name__)
app.secret_key = "data-cleaning-project"

@app.route("/", methods=["GET", "POST"])
def index():
    stats = None
    cleaned_csv = None

    if request.method == "POST":
        uploaded_file = request.files.get("file")

        if not uploaded_file or not uploaded_file.filename.endswith(".csv"):
            flash("Please upload a valid CSV file.")
            return redirect(url_for("index"))

        try:
            content = uploaded_file.read().decode("utf-8-sig")
            reader = csv.DictReader(io.StringIO(content))

            required = {"Name", "Age", "Marks", "City"}

            if not reader.fieldnames or not required.issubset(reader.fieldnames):
                flash("CSV must contain Name, Age, Marks and City columns.")
                return redirect(url_for("index"))

            rows = list(reader)
            cleaned, duplicates, invalid_age, invalid_marks = clean_records(rows)

            valid_marks = [
                float(row["Marks"]) for row in cleaned
                if row["Marks"] != ""
            ]

            stats = {
                "original": len(rows),
                "cleaned": len(cleaned),
                "duplicates": duplicates,
                "invalid_age": invalid_age,
                "invalid_marks": invalid_marks,
                "average": round(sum(valid_marks) / len(valid_marks), 2) if valid_marks else 0,
                "highest": max(valid_marks) if valid_marks else 0,
                "lowest": min(valid_marks) if valid_marks else 0
            }

            output = io.StringIO()
            writer = csv.DictWriter(
                output,
                fieldnames=["Name", "Age", "Marks", "City"]
            )
            writer.writeheader()
            writer.writerows(cleaned)
            cleaned_csv = output.getvalue()

        except Exception as error:
            flash(f"Error: {error}")

    return render_template(
        "index.html",
        stats=stats,
        cleaned_csv=cleaned_csv
    )


@app.route("/download")
def download():
    content = request.args.get("data", "")
    file = io.BytesIO(content.encode("utf-8"))
    return send_file(
        file,
        mimetype="text/csv",
        as_attachment=True,
        download_name="cleaned_data.csv"
    )


if __name__ == "__main__":
    app.run(debug=True)