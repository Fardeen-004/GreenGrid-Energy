import os
import logging
from flask import Flask, jsonify, render_template

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

APP_VERSION = os.getenv("APP_VERSION", "1.0.0")

facilities = [
    {
        "name": "Coimbatore Solar Park",
        "generation": 480,
        "target": 500,
        "status": "Operational"
    },
    {
        "name": "Madurai Solar Park",
        "generation": 210,
        "target": 350,
        "status": "Warning"
    },
    {
        "name": "Tirunelveli Solar Park",
        "generation": 0,
        "target": 400,
        "status": "Offline"
    }
]


@app.route("/")
def dashboard():
    total_generation = sum(
        facility["generation"] for facility in facilities
    )

    offline_count = sum(
        facility["status"] == "Offline"
        for facility in facilities
    )

    logger.info("Dashboard accessed")

    return render_template(
        "index.html",
        facilities=facilities,
        total_facilities=len(facilities),
        total_generation=total_generation,
        offline_count=offline_count,
        version=APP_VERSION
    )


@app.route("/health")
def health():
    if os.getenv("SIMULATE_FAILURE") == "true":
        logger.error("Simulated application failure")
        return jsonify({"status": "unhealthy"}), 503

    return jsonify({
        "status": "healthy",
        "version": APP_VERSION
    }), 200


@app.route("/api/facilities")
def get_facilities():
    return jsonify(facilities)


@app.route("/api/summary")
def get_summary():
    return jsonify({
        "total_facilities": len(facilities),
        "total_generation": sum(
            f["generation"] for f in facilities
        ),
        "offline_facilities": sum(
            f["status"] == "Offline" for f in facilities
        )
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)