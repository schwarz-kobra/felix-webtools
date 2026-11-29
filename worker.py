import os
import signal
import sys
import time
from datetime import datetime

running = True


def handle_shutdown(signum, frame):
    """Sorgt für ein sauberes Beenden, wenn Render den Worker stoppt."""
    global running
    print(f"[{datetime.now().isoformat()}] Signal {signum} empfangen – Worker wird beendet...", flush=True)
    running = False


signal.signal(signal.SIGTERM, handle_shutdown)
signal.signal(signal.SIGINT, handle_shutdown)


def process_job(job_id: str) -> None:
    """Hier kommt deine eigentliche Hintergrund-Logik rein."""
    print(f"[{datetime.now().isoformat()}] Starte Job {job_id}...", flush=True)
    time.sleep(2)  # Simuliert Arbeit (z. B. API-Call, Datei verarbeiten, DB-Check)
    print(f"[{datetime.now().isoformat()}] Job {job_id} erfolgreich erledigt.", flush=True)


def main() -> None:
    poll_interval = int(os.getenv("POLL_INTERVAL", "10"))
    print(f"[{datetime.now().isoformat()}] Background Worker gestartet (Intervall: {poll_interval}s).", flush=True)

    counter = 1
    while running:
        # Beispiel: In echt würdest du hier z. B. Jobs aus Postgres oder Redis (Key Value) holen
        process_job(f"job-{counter}")
        counter += 1

        # In kleinen Schritten schlafen, damit das Beenden schnell reagiert
        for _ in range(poll_interval):
            if not running:
                break
            time.sleep(1)

    print(f"[{datetime.now().isoformat()}] Worker sauber gestoppt.", flush=True)
    sys.exit(0)


if __name__ == "__main__":
    main()
