"""Cricket Auction: open this file in Python IDLE and press F5, or double-click START_CRICKET_AUCTION.bat"""

import os
import sys
import traceback
from pathlib import Path

if sys.version_info < (3, 10):
    raise SystemExit("Cricket Auction needs Python 3.10 or newer. Download it from https://www.python.org/downloads/")

sys.path.insert(0, str(Path(__file__).resolve().parent))
os.chdir(Path(__file__).resolve().parent)


def main():
    import tkinter as tk
    from tkinter import messagebox

    from cricketauction.config import Config, log
    config = Config()
    config.start_logging()
    svc = None
    try:
        from cricketauction.demo import seed
        from cricketauction.service import Service
        from cricketauction.ui.app import run
        svc = Service(config)
        if svc.needs_password() and config.load_demo and not svc.auctions():
            seed(svc)
        elif svc.settings.on("auto_backup") and svc.auctions():
            try:
                svc.db.auto_backup()
            except OSError:
                log.exception("The automatic backup failed")
        run(svc)
    except Exception as exc:
        log.exception("Cricket Auction could not start")
        traceback.print_exc()
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror("Cricket Auction could not start", f"{exc}\n\nDetails were saved in\n{config.log_file}")
        root.destroy()
    finally:
        if svc:
            svc.close()


if __name__ == "__main__":
    main()
