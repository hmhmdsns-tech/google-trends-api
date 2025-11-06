from flask import Flask, request, jsonify
from pytrends.request import TrendReq
import pandas as pd

app = Flask(__name__)

@app.route("/trends", methods=["GET"])
def trends():
    keyword = request.args.get("q", "")
    if not keyword:
        return jsonify({"error": "Please provide a keyword."}), 400

    pytrend = TrendReq(hl="en-US", tz=360)
    pytrend.build_payload([keyword], cat=0, timeframe='today 12-m', geo='', gprop='')

    data = pytrend.interest_over_time()
    if 'isPartial' in data:
        data = data.drop(columns=['isPartial'])

    # Convert to JSON
    result = data.reset_index().to_dict(orient="records")
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
