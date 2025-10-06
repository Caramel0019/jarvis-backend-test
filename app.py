from flask import Flask, request, jsonify

app = Flask(__name__)

# ---------- 1. Health check ---------- 
@app.route("/", methods=["GET"])
def health_check():
    return jsonify({
        "status": "healthy",
        "service": "akash-cloud-manager",
        "version": "1.0.0",
        "timestamp": "2025-09-01T20:58:00.123456Z"
    })


# ---------- 2. Auth Session ----------
@app.route("/auth/session", methods=["POST"])
def auth_session():
    data = request.json
    return jsonify({
        "token": f"token_{data.get('wallet_address')}_1234567890",
        "expires_in": 3600000,
        "wallet_address": data.get("wallet_address"),
        "created_at": "2025-11-01T20:58:00.123456Z"
    })


# ---------- 3. Auth Refresh ----------
@app.route("/auth/refresh", methods=["POST"])
def auth_refresh():
    return jsonify({
        "token": "token_akash1..._1234567891",
        "expires_in": 3600000,
        "wallet_address": "akash1..."
    })


# ---------- 4. Auth Validate ----------
@app.route("/auth/validate", methods=["GET"])
def auth_validate():
    return jsonify({
        "valid": True,
        "wallet_address": "akash1...",
        "validated_at": "2025-09-01T20:58:00.123456Z"
    })


# ---------- 5. Voice Command ----------
@app.route("/voice/command", methods=["POST"])
def voice_command():
    return jsonify({
        "raw_text": "Deploy nginx with 1 CPU and 512MB memory",
        "command": {
            "action": "deploy",
            "target": "deployment",
            "image": "nginx:latest",
            "cpu": "1",
            "memory": "512MB",
            "storage": "1GB",
            "ports": [80]
        },
        "result": {
            "action": "deploy",
            "deployment_id": "d123456789",
            "status": "initiated",
            "tx_hash": "0x...",
            "lease_id": "l123456789",
            "provider_uri": "https://provider.example.com"
        },
        "timestamp": "2025-09-01T20:58:00.123456Z",
        "wallet_address": "akash1..."
    })


# ---------- 6. Create Deployment ----------
@app.route("/deployments", methods=["POST"])
def create_deployment():
    return jsonify({
        "success": True,
        "deployment_id": "d123456789",
        "tx_hash": "0x...",
        "lease_id": "l123456789",
        "provider_uri": "https://provider.example.com",
        "estimated_cost_uakt": 1000000,
        "timestamp": "2025-09-01T20:58:00.123456Z"
    })


# ---------- 7. Deployment Status ----------
@app.route("/deployments/d123456789/status", methods=["GET"])
def deployment_status():
    return jsonify({
        "deployment_id": "d123456789",
        "status_data": {
            "status": "active",
            "provider": "akash1provider1example",
            "resources": {
                "cpu": 1.0,
                "memory": "512MB",
                "storage": "1GB"
            },
            "last_updated": "2025-09-01T20:58:00.123456Z"
        },
        "wallet_address": "akash1...",
        "timestamp": "2025-09-01T20:58:00.123456Z"
    })


# ---------- 8. List Deployments ----------
@app.route("/deployments", methods=["GET"])
def list_deployments():
    return jsonify({
        "deployments": [
            {
                "deployment_id": "d123456789",
                "status": "active",
                "image": "nginx:latest",
                "created_at": "2025-09-01T20:58:00.123456Z"
            },
            {
                "deployment_id": "d123676789",
                "status": "failed",
                "image": "nginx:latest",
                "created_at": "2025-09-01T20:58:00.123456Z"
            }
        ],
        "page": 1,
        "per_page": 10,
        "wallet_address": "akash1...",
        "timestamp": "2025-09-01T20:58:00.123456Z"
    })


# ---------- 9. Delete Deployment ----------
@app.route("/deployments/d123456789", methods=["DELETE"])
def delete_deployment():
    return jsonify({
        "deployment_id": "d123456789",
        "status": "terminated",
        "timestamp": "2025-09-01T20:58:00.123456Z"
    })


# ---------- 10. Providers ----------
@app.route("/providers", methods=["GET"])
def providers():
    return jsonify({
        "data": {
            "providers": [
                {
                    "address": "akash1provider1example",
                    "name": "Provider 1",
                    "region": "us-west",
                    "available_resources": {
                        "cpu": 100.0,
                        "memory": 200000000000,
                        "storage": 1000000000000
                    },
                    "pricing": {
                        "cpu_per_unit_per_block": 100,
                        "memory_per_byte_per_block": 0.01,
                        "storage_per_byte_per_block": 0.001
                    },
                    "uptime": 0.99,
                    "is_online": True
                }
            ],
            "akt_price_usd": 0.05,
            "total_providers": 1
        },
        "timestamp": "2025-09-01T20:58:00.123456Z"
    })


# ---------- 11. Pricing Estimate ----------
@app.route("/pricing/estimate", methods=["POST"])
def pricing_estimate():
    return jsonify({
        "pricing": {
            "estimated_monthly_cost_uakt": 1000000,
            "estimated_monthly_cost_usd": 50.0,
            "akt_price_usd": 0.05,
            "available_providers": 2,
            "resource_breakdown": {
                "cpu_units": 1.0,
                "memory_bytes": 536870912,
                "storage_bytes": 1073741824
            }
        },
        "timestamp": "2025-09-01T20:58:00.123456Z"
    })


# ---------- 12. Monitoring Metrics ----------
@app.route("/monitoring/metrics", methods=["GET"])
def monitoring_metrics():
    return jsonify({
        "resource_data": {
            "timestamps": ["2025-09-01T20:58:00Z", "..."],
            "cpu": [45.2, 46.1, "..."],
            "memory": [65.3, 66.2, "..."]
        },
        "chart_config": {
            "type": "line",
            "data": {
                "labels": ["2025-09-01T20:58:00Z", "..."],
                "datasets": [
                    {
                        "label": "CPU Usage (%)",
                        "data": [45.2, 46.1, "..."],
                        "borderColor": "#36A2EB",
                        "backgroundColor": "rgba(54, 162, 235, 0.2)",
                        "fill": True,
                        "tension": 0.4
                    },
                    {
                        "label": "Memory Usage (%)",
                        "data": [65.3, 66.2, "..."],
                        "borderColor": "#FF6384",
                        "backgroundColor": "rgba(255, 99, 132, 0.2)",
                        "fill": True,
                        "tension": 0.4
                    }
                ]
            },
            "options": {
                "responsive": True,
                "plugins": {
                    "title": {
                        "display": True,
                        "text": "System Resource Usage Over Time"
                    },
                    "legend": {"position": "top"}
                },
                "scales": {
                    "x": {"title": {"display": True, "text": "Time"}},
                    "y": {"title": {"display": True, "text": "Usage (%)"},
                          "min": 0, "max": 100}
                }
            }
        },
        "timestamp": "2025-09-01T20:58:00.123456Z"
    })


if __name__ == "__main__":
    app.run(debug=True)
