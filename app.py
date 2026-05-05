from flask import Flask, request, send_file
import os

# ✅ FIRST create app
app = Flask(__name__)

CONFIG_DIR = "configs"

if not os.path.exists(CONFIG_DIR):
    os.makedirs(CONFIG_DIR)

# ✅ THEN define routes

@app.route('/')
def home():
    return "VPN Generator Running 🚀"


@app.route('/generate')
def generate():
    user = request.args.get('user')

    if not user:
        return "User parameter is required ❌"

    filename = f"{CONFIG_DIR}/{user}.conf"

    config_data = f"""
client
dev tun
proto udp
remote vpn-server.com 1194
<user>{user}</user>
"""

    with open(filename, "w") as f:
        f.write(config_data)

    return {
        "user": user,
        "file": f"{user}.conf",
        "status": "created"
    }


@app.route('/download')
def download():
    user = request.args.get('user')

    if not user:
        return "User required ❌"

    filename = f"{CONFIG_DIR}/{user}.conf"

    if os.path.exists(filename):
        return send_file(filename, as_attachment=True)
    else:
        return "File not found ❌"


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)