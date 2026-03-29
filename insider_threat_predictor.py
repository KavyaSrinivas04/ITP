import ttkbootstrap as tb
from ttkbootstrap.constants import *
from tkinter import ttk
from windows_log_reader import get_latest_events
from usb_monitor import monitor_usb
import threading
from datetime import datetime

# ---------------- Configuration ----------------
WINDOW_WIDTH = 1300
WINDOW_HEIGHT = 750

RISK_THRESHOLD = 20
UPDATE_INTERVAL = 3000

USERS = {
    "Local_User": {"role": "System User", "risk": 0}
}

# ================= Splash Screen =================
class SplashScreen(tb.Window):
    def __init__(self):
        super().__init__(themename="darkly")
        self.overrideredirect(True)
        self.center_window()
        self.progress_value = 0

        container = tb.Frame(self)
        container.pack(expand=True, fill=BOTH)

        tb.Label(
            container,
            text="INSIDER THREAT PREDICTOR",
            font=("Segoe UI", 30, "bold"),
            bootstyle=INFO
        ).pack(pady=(200, 20))

        tb.Label(
            container,
            text="Real-Time UEBA Security Monitoring Tool",
            font=("Segoe UI", 14)
        ).pack()

        tb.Separator(container).pack(fill=X, padx=350, pady=30)

        self.status = tb.Label(
            container,
            text="Initializing security modules...",
            font=("Segoe UI", 12)
        )
        self.status.pack(pady=15)

        self.progress = tb.Progressbar(
            container,
            length=500,
            maximum=100,
            bootstyle=INFO
        )
        self.progress.pack(pady=10)

        self.after(200, self.animate)

    def center_window(self):
        self.update_idletasks()
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        x = (sw // 2) - (WINDOW_WIDTH // 2)
        y = (sh // 2) - (WINDOW_HEIGHT // 2)
        self.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}+{x}+{y}")

    def animate(self):
        self.progress_value += 2
        self.progress["value"] = self.progress_value

        if self.progress_value < 40:
            self.status.config(text="Loading event collectors...")
        elif self.progress_value < 70:
            self.status.config(text="Initializing risk engine...")
        elif self.progress_value < 95:
            self.status.config(text="Preparing dashboard...")
        else:
            self.status.config(text="Launching dashboard...")
            self.after(1200, self.launch_dashboard)
            return

        self.after(120, self.animate)

    def launch_dashboard(self):
        self.destroy()
        InsiderThreatDashboard().mainloop()

# ================= Dashboard =================
class InsiderThreatDashboard(tb.Window):
    def __init__(self):
        super().__init__(themename="darkly")
        self.title("Insider Threat Predictor Dashboard")
        self.center_window()

        self.running = False
        self.incident_count = 0
        self.stop_usb = threading.Event()

        self.protocol("WM_DELETE_WINDOW", self.on_close)
        self.build_ui()

    def center_window(self):
        self.update_idletasks()
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        x = (sw // 2) - (WINDOW_WIDTH // 2)
        y = (sh // 2) - (WINDOW_HEIGHT // 2)
        self.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}+{x}+{y}")

    def build_ui(self):
        header = tb.Frame(self)
        header.pack(fill=X, padx=20, pady=15)

        tb.Label(
            header,
            text="Insider Threat Predictor Dashboard",
            font=("Segoe UI", 20, "bold")
        ).pack(side=LEFT)

        self.stats = tb.Label(
            header,
            text="High-Risk Users: 0 | Incidents: 0",
            font=("Segoe UI", 11)
        )
        self.stats.pack(side=RIGHT)

        controls = tb.Frame(self)
        controls.pack(fill=X, padx=20, pady=10)

        tb.Button(
            controls,
            text="▶ Start Monitoring",
            bootstyle=SUCCESS,
            width=20,
            command=self.start
        ).pack(side=LEFT, padx=5)

        tb.Button(
            controls,
            text="■ Stop Monitoring",
            bootstyle=DANGER,
            width=20,
            command=self.stop
        ).pack(side=LEFT, padx=5)

        user_frame = tb.LabelFrame(self, text="User Risk Overview")
        user_frame.pack(fill=X, padx=20, pady=10)

        self.user_table = ttk.Treeview(
            user_frame,
            columns=("User", "Role", "Risk"),
            show="headings",
            height=2
        )

        for c in ("User", "Role", "Risk"):
            self.user_table.heading(c, text=c)
            self.user_table.column(c, anchor=CENTER)

        self.user_table.pack(fill=X, padx=10, pady=10)

        tabs = tb.Notebook(self)
        tabs.pack(fill=BOTH, expand=True, padx=20, pady=15)

        log_tab = tb.Frame(tabs)
        alert_tab = tb.Frame(tabs)

        tabs.add(log_tab, text="Activity Log")
        tabs.add(alert_tab, text="Incident Alerts")

        self.log_table = ttk.Treeview(
            log_tab,
            columns=("Time", "User", "Event ID", "Activity", "Risk"),
            show="headings"
        )

        for c in ("Time", "User", "Event ID", "Activity", "Risk"):
            self.log_table.heading(c, text=c)
            self.log_table.column(c, anchor=CENTER)

        self.log_table.pack(fill=BOTH, expand=True, padx=10, pady=10)

        self.alert_table = ttk.Treeview(
            alert_tab,
            columns=("Time", "User", "Alert", "Total Risk"),
            show="headings"
        )

        for c in ("Time", "User", "Alert", "Total Risk"):
            self.alert_table.heading(c, text=c)
            self.alert_table.column(c, anchor=CENTER)

        self.alert_table.pack(fill=BOTH, expand=True, padx=10, pady=10)

        self.refresh_users()

    # ---------------- Logic ----------------
    def start(self):
        if self.running:
            return

        self.running = True
        self.stop_usb.clear()

        threading.Thread(
            target=monitor_usb,
            args=(self.on_usb_inserted, self.stop_usb),
            daemon=True
        ).start()

        self.monitor()

    def stop(self):
        self.running = False
        self.stop_usb.set()

    def monitor(self):
        if not self.running:
            return

        for event in get_latest_events(5):
            t = event["time"]
            eid = event["event_id"]
            act = event["activity"]
            risk = event["risk"]

            USERS["Local_User"]["risk"] += risk
            self.log_table.insert("", 0, values=(t, "Local_User", eid, act, risk))

            if eid in (4625, 4672):
                self.raise_alert(t, act)

        self.refresh_users()
        self.after(UPDATE_INTERVAL, self.monitor)

    def on_usb_inserted(self, drive):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        USERS["Local_User"]["risk"] += 25

        self.log_table.insert(
            "", 0,
            values=(now, "Local_User", "USB", f"USB Inserted ({drive})", 25)
        )

        self.raise_alert(now, f"USB DEVICE INSERTED ({drive})")

    def raise_alert(self, t, msg):
        self.incident_count += 1
        self.alert_table.insert(
            "", 0,
            values=(t, "Local_User", msg, USERS["Local_User"]["risk"])
        )

    def refresh_users(self):
        for r in self.user_table.get_children():
            self.user_table.delete(r)

        high = 0
        for u, d in USERS.items():
            if d["risk"] >= RISK_THRESHOLD:
                high += 1
            self.user_table.insert("", END, values=(u, d["role"], d["risk"]))

        self.stats.config(
            text=f"High-Risk Users: {high} | Incidents: {self.incident_count}"
        )

    def on_close(self):
        self.running = False
        self.stop_usb.set()
        self.destroy()

# ================= Entry =================
if __name__ == "__main__":
    SplashScreen().mainloop()
