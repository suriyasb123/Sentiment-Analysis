import joblib
from  preprocess import process_review
from flask import Flask, request, jsonify

app=Flask(__name__)

model=joblib.load('model.joblib')

@app.route("/predict", methods=["POST"])
def predict():

    data=request.get_json()

    reviews=data['reviews']

    process_rev=process_review(reviews)

    prediction=model.predict([process_rev])

    return jsonify({"prediction":"positive" if prediction[0]==1 else "negative"})

@app.route("/health", methods=["GET"])
def health():

    return jsonify({"status":"Server is running!"})

if __name__=="__main__":
    import os
    app.run(host="0.0.0.0", port = int(os.environ.get("PORT", 5000)), debug=True)
