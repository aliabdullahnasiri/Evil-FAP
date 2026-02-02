import pathlib
import re
import subprocess

from .extensions.db import db
from .models.password import Password


def __import_all__(path: str) -> None:
    ext = ".py"
    for module in pathlib.Path(path).glob(f"*{ext}"):
        __import__(
            re.sub(
                re.compile(rf"{ext}$"),
                "",
                f"{path.replace(chr(47), chr(46))}{chr(46)}{module.name}",
            )
        )


def check_passwd(passwd: str, ssid: str) -> bool:
    try:
        cap_files = list(pathlib.Path("tmp/hs/").glob("*.cap"))

        if not cap_files:
            return False

        cap_path = cap_files[0]

        cmd = ["sudo", "aircrack-ng", "-w", "-", "-e", ssid, str(cap_path)]

        process = subprocess.run(
            cmd,
            input=f"{passwd}\n",
            capture_output=True,
            text=True,
            check=False,
        )

        if "KEY FOUND!" in process.stdout:
            if not Password.query.filter_by(ssid=ssid, password=passwd).first():
                p = Password()

                p.ssid = ssid
                p.password = passwd

                db.session.add(p)
                db.session.commit()

            return True

    except Exception as e:
        print(f"Error: {e}")

    return False
