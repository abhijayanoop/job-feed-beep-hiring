"""HTTP access to the fictional fresher job feed."""
from pathlib import Path

from flask import Flask, jsonify, request

from jobfeed.feed import load, search

app = Flask(__name__)
DATA_PATH = Path(__file__).resolve().parent / "data" / "jobs.json"


@app.get("/jobs")
def jobs():
    return jsonify(search(load(DATA_PATH), city=request.args.get("city"), role_contains=request.args.get("q")))
