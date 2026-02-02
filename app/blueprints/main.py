import json
from typing import Dict

from flask import Blueprint, Response, current_app, render_template, request

from ..functions import check_passwd

bp = Blueprint("main", __name__)


@bp.route("/", methods=["GET", "POST"])
def main():
    ssid = current_app.config["SSID"]
    template = current_app.config["TEMPLATE"]

    if passwd := request.args.get("passwd"):
        dct: Dict = {}
        r: Response = Response(headers={"Content-Type": "application/json"})

        dct["code"] = 0 if check_passwd(passwd, ssid) else 1

        r.response = json.dumps(dct)
        r.status_code = 200

        return r
    elif request.args.get("loading"):
        return render_template(f"{template}/loading.html", ssid=ssid)

    return render_template(f"{template}/main.html", ssid=ssid)
