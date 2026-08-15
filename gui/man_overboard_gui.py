import tkinter as tk
from tkinter import ttk
from datetime import datetime
from pathlib import Path
import random
import csv


# ============================================================
# MAN OVERBOARD RESCUE MONITORING SYSTEM
# ============================================================
#
# Project:
# Rescue the Overboard Person from Water
#
# Sensors:
#   Heart Rate Sensor
#   Humidity / Water Contact Sensor
#
# Communication:
#   LoRa
#
# Detection:
#   Heart Rate < 40 OR > 140
#   AND
#   Humidity > 90
#
# GUI:
#   Live sensor monitoring
#   Circuit diagram
#   LoRa status
#   Rescue alert
#   Data logging
#   Test scenarios
# ============================================================


# ============================================================
# CONFIGURATION
# ============================================================

LOW_HEART_RATE = 40
HIGH_HEART_RATE = 140
HUMIDITY_THRESHOLD = 90

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
LOG_FILE = DATA_DIR / "sensor_data.csv"

DATA_DIR.mkdir(exist_ok=True)


# ============================================================
# APPLICATION
# ============================================================

class ManOverboardApp:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Man Overboard Rescue Monitoring System"
        )

        self.root.geometry("1450x850")
        self.root.minsize(1100, 700)

        self.root.configure(
            bg="#07111f"
        )

        # ----------------------------------------------------
        # Application state
        # ----------------------------------------------------

        self.monitoring = False
        self.after_id = None

        self.heart_rate = 75
        self.humidity = 65

        self.status = "NORMAL"

        self.animation_position = 0

        self.test_mode = False

        # ----------------------------------------------------
        # Colors
        # ----------------------------------------------------

        self.bg = "#07111f"
        self.panel = "#0d1b2a"
        self.panel2 = "#10243a"

        self.green = "#21d36b"
        self.red = "#ff3b30"
        self.orange = "#ff9f0a"
        self.blue = "#19b5fe"
        self.yellow = "#ffd60a"
        self.white = "#ffffff"
        self.gray = "#91a4b7"

        # ----------------------------------------------------
        # Create interface
        # ----------------------------------------------------

        self.create_styles()
        self.create_header()
        self.create_main_area()
        self.create_bottom_area()

        # ----------------------------------------------------
        # Prepare CSV file
        # ----------------------------------------------------

        self.create_csv_file()

        # ----------------------------------------------------
        # Initial GUI
        # ----------------------------------------------------

        self.update_display()

    # ========================================================
    # STYLES
    # ========================================================

    def create_styles(self):

        style = ttk.Style()

        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure(
            "TButton",
            font=("Segoe UI", 10, "bold"),
            padding=8
        )

        style.configure(
            "TLabel",
            background=self.panel,
            foreground=self.white
        )

    # ========================================================
    # HEADER
    # ========================================================

    def create_header(self):

        header = tk.Frame(
            self.root,
            bg="#06101c",
            height=75
        )

        header.pack(
            fill="x"
        )

        header.pack_propagate(False)

        title = tk.Label(
            header,
            text="⚓  MAN OVERBOARD RESCUE MONITORING SYSTEM  ⚓",
            font=("Segoe UI", 23, "bold"),
            fg=self.blue,
            bg="#06101c"
        )

        title.pack(
            pady=18
        )

    # ========================================================
    # MAIN AREA
    # ========================================================

    def create_main_area(self):

        main = tk.Frame(
            self.root,
            bg=self.bg
        )

        main.pack(
            fill="both",
            expand=True,
            padx=12,
            pady=10
        )

        # ----------------------------------------------------
        # LEFT PANEL
        # ----------------------------------------------------

        left = tk.Frame(
            main,
            bg=self.panel,
            width=290
        )

        left.pack(
            side="left",
            fill="y",
            padx=(0, 8)
        )

        left.pack_propagate(False)

        self.create_sensor_panel(left)
        self.create_status_panel(left)

        # ----------------------------------------------------
        # CENTER PANEL
        # ----------------------------------------------------

        center = tk.Frame(
            main,
            bg=self.panel
        )

        center.pack(
            side="left",
            fill="both",
            expand=True,
            padx=4
        )

        self.create_circuit_panel(center)
        self.create_log_panel(center)

        # ----------------------------------------------------
        # RIGHT PANEL
        # ----------------------------------------------------

        right = tk.Frame(
            main,
            bg=self.panel,
            width=300
        )

        right.pack(
            side="right",
            fill="y",
            padx=(8, 0)
        )

        right.pack_propagate(False)

        self.create_alert_panel(right)
        self.create_control_panel(right)

    # ========================================================
    # SENSOR PANEL
    # ========================================================

    def create_sensor_panel(self, parent):

        title = tk.Label(
            parent,
            text="SENSOR READINGS",
            font=("Segoe UI", 14, "bold"),
            fg=self.yellow,
            bg=self.panel
        )

        title.pack(
            pady=(15, 10)
        )

        # Heart rate

        hr_box = tk.Frame(
            parent,
            bg=self.panel2,
            bd=1,
            relief="solid"
        )

        hr_box.pack(
            fill="x",
            padx=12,
            pady=8
        )

        tk.Label(
            hr_box,
            text="❤️ HEART RATE",
            font=("Segoe UI", 13, "bold"),
            fg=self.green,
            bg=self.panel2
        ).pack(
            anchor="w",
            padx=12,
            pady=(12, 2)
        )

        self.hr_value_label = tk.Label(
            hr_box,
            text="75 BPM",
            font=("Segoe UI", 28, "bold"),
            fg=self.white,
            bg=self.panel2
        )

        self.hr_value_label.pack(
            pady=5
        )

        self.hr_status_label = tk.Label(
            hr_box,
            text="NORMAL",
            font=("Segoe UI", 11, "bold"),
            fg=self.green,
            bg=self.panel2
        )

        self.hr_status_label.pack(
            pady=(2, 12)
        )

        # Humidity

        humidity_box = tk.Frame(
            parent,
            bg=self.panel2,
            bd=1,
            relief="solid"
        )

        humidity_box.pack(
            fill="x",
            padx=12,
            pady=8
        )

        tk.Label(
            humidity_box,
            text="💧 HUMIDITY / WATER",
            font=("Segoe UI", 13, "bold"),
            fg=self.blue,
            bg=self.panel2
        ).pack(
            anchor="w",
            padx=12,
            pady=(12, 2)
        )

        self.humidity_value_label = tk.Label(
            humidity_box,
            text="65 %",
            font=("Segoe UI", 28, "bold"),
            fg=self.white,
            bg=self.panel2
        )

        self.humidity_value_label.pack(
            pady=5
        )

        self.water_status_label = tk.Label(
            humidity_box,
            text="NO WATER",
            font=("Segoe UI", 11, "bold"),
            fg=self.green,
            bg=self.panel2
        )

        self.water_status_label.pack(
            pady=(2, 12)
        )

    # ========================================================
    # STATUS PANEL
    # ========================================================

    def create_status_panel(self, parent):

        title = tk.Label(
            parent,
            text="SYSTEM STATUS",
            font=("Segoe UI", 14, "bold"),
            fg=self.yellow,
            bg=self.panel
        )

        title.pack(
            pady=(15, 10)
        )

        self.status_items = {}

        items = [
            ("❤️", "Heart Rate Sensor"),
            ("💧", "Humidity Sensor"),
            ("🧠", "Microcontroller"),
            ("📡", "LoRa Communication"),
            ("🛟", "Rescue System")
        ]

        for icon, name in items:

            row = tk.Frame(
                parent,
                bg=self.panel
            )

            row.pack(
                fill="x",
                padx=18,
                pady=7
            )

            tk.Label(
                row,
                text=icon,
                font=("Segoe UI", 12),
                bg=self.panel,
                fg=self.white
            ).pack(
                side="left"
            )

            tk.Label(
                row,
                text=name,
                font=("Segoe UI", 10),
                bg=self.panel,
                fg=self.white
            ).pack(
                side="left",
                padx=8
            )

            indicator = tk.Label(
                row,
                text="●",
                font=("Segoe UI", 15),
                bg=self.panel,
                fg=self.green
            )

            indicator.pack(
                side="right"
            )

            self.status_items[name] = indicator

        # LoRa connection

        connection = tk.Label(
            parent,
            text="📡 LoRa CONNECTED",
            font=("Segoe UI", 11, "bold"),
            fg=self.green,
            bg=self.panel
        )

        connection.pack(
            pady=20
        )

    # ========================================================
    # CIRCUIT PANEL
    # ========================================================

    def create_circuit_panel(self, parent):

        title = tk.Label(
            parent,
            text="LIVE CIRCUIT DIAGRAM",
            font=("Segoe UI", 15, "bold"),
            fg=self.yellow,
            bg=self.panel
        )

        title.pack(
            pady=(12, 5)
        )

        self.canvas = tk.Canvas(
            parent,
            bg="#081522",
            highlightthickness=0
        )

        self.canvas.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=5
        )

        self.canvas.bind(
            "<Configure>",
            lambda event: self.draw_circuit()
        )

    # ========================================================
    # DRAW CIRCUIT
    # ========================================================

    def draw_circuit(self):

        canvas = self.canvas

        canvas.delete("all")

        width = canvas.winfo_width()
        height = canvas.winfo_height()

        if width < 500:
            return

        # ----------------------------------------------------
        # Coordinates
        # ----------------------------------------------------

        sensor_x = 80
        hr_y = 95
        humidity_y = 215

        controller_x = width * 0.47
        controller_y = 155

        lora_x = width * 0.70
        lora_y = 155

        rescue_x = width * 0.88
        rescue_y = 155

        box_w = 150
        box_h = 75

        # ----------------------------------------------------
        # Current state
        # ----------------------------------------------------

        hr_bad = (
            self.heart_rate < LOW_HEART_RATE
            or self.heart_rate > HIGH_HEART_RATE
        )

        water_bad = (
            self.humidity > HUMIDITY_THRESHOLD
        )

        emergency = hr_bad and water_bad

        # ----------------------------------------------------
        # Sensor boxes
        # ----------------------------------------------------

        self.draw_box(
            sensor_x,
            hr_y,
            box_w,
            box_h,
            "❤️ Heart Rate",
            f"{self.heart_rate} BPM",
            self.red if hr_bad else self.green
        )

        self.draw_box(
            sensor_x,
            humidity_y,
            box_w,
            box_h,
            "💧 Humidity",
            f"{self.humidity} %",
            self.red if water_bad else self.green
        )

        # ----------------------------------------------------
        # Microcontroller
        # ----------------------------------------------------

        self.draw_box(
            controller_x,
            controller_y,
            box_w,
            box_h,
            "🧠 Microcontroller",
            "ALERT" if emergency else "MONITORING",
            self.red if emergency else self.green
        )

        # ----------------------------------------------------
        # LoRa
        # ----------------------------------------------------

        self.draw_box(
            lora_x,
            controller_y,
            box_w,
            box_h,
            "📡 LoRa Module",
            "TRANSMITTING",
            self.blue
        )

        # ----------------------------------------------------
        # Rescue
        # ----------------------------------------------------

        self.draw_box(
            rescue_x,
            controller_y,
            box_w,
            box_h,
            "🛟 Rescue System",
            "ACTIVE" if emergency else "STANDBY",
            self.red if emergency else self.green
        )

        # ----------------------------------------------------
        # Connections
        # ----------------------------------------------------

        hr_start = (
            sensor_x + box_w,
            hr_y + box_h // 2
        )

        humidity_start = (
            sensor_x + box_w,
            humidity_y + box_h // 2
        )

        controller_hr = (
            controller_x,
            controller_y + 25
        )

        controller_humidity = (
            controller_x,
            controller_y + 55
        )

        lora_start = (
            controller_x + box_w,
            controller_y + box_h // 2
        )

        rescue_start = (
            lora_x + box_w,
            controller_y + box_h // 2
        )

        # Sensor -> controller

        self.draw_connection(
            hr_start,
            controller_hr,
            self.red if hr_bad else self.green
        )

        self.draw_connection(
            humidity_start,
            controller_humidity,
            self.red if water_bad else self.green
        )

        # Controller -> LoRa

        self.draw_connection(
            lora_start,
            (lora_x, controller_y + box_h // 2),
            self.red if emergency else self.green
        )

        # LoRa -> rescue

        self.draw_connection(
            rescue_start,
            (rescue_x, controller_y + box_h // 2),
            self.red if emergency else self.green
        )

        # ----------------------------------------------------
        # Data flow animation
        # ----------------------------------------------------

        if self.monitoring:

            self.draw_animation(
                hr_start,
                (controller_x, controller_y + 25),
                self.red if hr_bad else self.green
            )

            self.draw_animation(
                humidity_start,
                (controller_x, controller_y + 55),
                self.red if water_bad else self.green
            )

            self.draw_animation(
                lora_start,
                (lora_x, controller_y + box_h // 2),
                self.blue
            )

            self.draw_animation(
                rescue_start,
                (rescue_x, controller_y + box_h // 2),
                self.red if emergency else self.green
            )

        # ----------------------------------------------------
        # Detection rule
        # ----------------------------------------------------

        rule_text = (
            "DETECTION RULE\n"
            "Abnormal HR + Water Contact"
        )

        canvas.create_text(
            width / 2,
            height - 50,
            text=rule_text,
            fill=self.red if emergency else self.gray,
            font=("Segoe UI", 11, "bold")
        )

        # ----------------------------------------------------
        # Emergency message
        # ----------------------------------------------------

        if emergency:

            canvas.create_text(
                width / 2,
                35,
                text="🚨 MAN OVERBOARD DETECTED 🚨",
                fill=self.red,
                font=("Segoe UI", 17, "bold")
            )

        else:

            canvas.create_text(
                width / 2,
                35,
                text="SYSTEM MONITORING — NORMAL",
                fill=self.green,
                font=("Segoe UI", 15, "bold")
            )

    # ========================================================
    # DRAW BOX
    # ========================================================

    def draw_box(
        self,
        x,
        y,
        width,
        height,
        title,
        value,
        border_color
    ):

        canvas = self.canvas

        canvas.create_rectangle(
            x,
            y,
            x + width,
            y + height,
            fill="#10243a",
            outline=border_color,
            width=3
        )

        canvas.create_text(
            x + width / 2,
            y + 22,
            text=title,
            fill=self.white,
            font=("Segoe UI", 10, "bold")
        )

        canvas.create_text(
            x + width / 2,
            y + 52,
            text=value,
            fill=border_color,
            font=("Segoe UI", 11, "bold")
        )

    # ========================================================
    # DRAW CONNECTION
    # ========================================================

    def draw_connection(
        self,
        start,
        end,
        color
    ):

        self.canvas.create_line(
            start[0],
            start[1],
            end[0],
            end[1],
            fill=color,
            width=3,
            dash=(10, 5)
        )

    # ========================================================
    # ANIMATION
    # ========================================================

    def draw_animation(
        self,
        start,
        end,
        color
    ):

        x1, y1 = start
        x2, y2 = end

        progress = (
            self.animation_position % 100
        ) / 100

        x = x1 + (
            x2 - x1
        ) * progress

        y = y1 + (
            y2 - y1
        ) * progress

        radius = 5

        self.canvas.create_oval(
            x - radius,
            y - radius,
            x + radius,
            y + radius,
            fill=color,
            outline=""
        )

    # ========================================================
    # LOG PANEL
    # ========================================================

    def create_log_panel(self, parent):

        frame = tk.Frame(
            parent,
            bg=self.panel
        )

        frame.pack(
            fill="x",
            padx=10,
            pady=(5, 10)
        )

        title = tk.Label(
            frame,
            text="LIVE EVENT LOG",
            font=("Segoe UI", 12, "bold"),
            fg=self.yellow,
            bg=self.panel
        )

        title.pack(
            anchor="w",
            pady=4
        )

        self.log_text = tk.Text(
            frame,
            height=7,
            bg="#02070c",
            fg=self.green,
            insertbackground=self.white,
            font=("Consolas", 9),
            relief="flat"
        )

        self.log_text.pack(
            fill="x"
        )

        self.log_text.configure(
            state="disabled"
        )

    # ========================================================
    # ALERT PANEL
    # ========================================================

    def create_alert_panel(self, parent):

        title = tk.Label(
            parent,
            text="SYSTEM ALERT",
            font=("Segoe UI", 14, "bold"),
            fg=self.yellow,
            bg=self.panel
        )

        title.pack(
            pady=(15, 10)
        )

        self.alert_icon = tk.Label(
            parent,
            text="🟢",
            font=("Segoe UI", 55),
            bg=self.panel
        )

        self.alert_icon.pack(
            pady=15
        )

        self.alert_label = tk.Label(
            parent,
            text="SYSTEM NORMAL",
            font=("Segoe UI", 17, "bold"),
            fg=self.green,
            bg=self.panel,
            wraplength=250
        )

        self.alert_label.pack(
            pady=10
        )

        self.rescue_label = tk.Label(
            parent,
            text="Rescue System: STANDBY",
            font=("Segoe UI", 11, "bold"),
            fg=self.gray,
            bg=self.panel
        )

        self.rescue_label.pack(
            pady=10
        )

    # ========================================================
    # CONTROL PANEL
    # ========================================================

    def create_control_panel(self, parent):

        title = tk.Label(
            parent,
            text="CONTROL PANEL",
            font=("Segoe UI", 14, "bold"),
            fg=self.yellow,
            bg=self.panel
        )

        title.pack(
            pady=(20, 10)
        )

        start_button = tk.Button(
            parent,
            text="▶  START MONITORING",
            command=self.start_monitoring,
            bg="#123d25",
            fg=self.white,
            activebackground="#1c6b3d",
            activeforeground=self.white,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=10,
            pady=8
        )

        start_button.pack(
            fill="x",
            padx=15,
            pady=5
        )

        stop_button = tk.Button(
            parent,
            text="■  STOP MONITORING",
            command=self.stop_monitoring,
            bg="#4b1717",
            fg=self.white,
            activebackground="#7b2525",
            activeforeground=self.white,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=10,
            pady=8
        )

        stop_button.pack(
            fill="x",
            padx=15,
            pady=5
        )

        separator = tk.Frame(
            parent,
            height=1,
            bg="#29445d"
        )

        separator.pack(
            fill="x",
            padx=15,
            pady=15
        )

        scenario_title = tk.Label(
            parent,
            text="TEST SCENARIOS",
            font=("Segoe UI", 11, "bold"),
            fg=self.yellow,
            bg=self.panel
        )

        scenario_title.pack(
            pady=5
        )

        # Normal

        self.create_test_button(
            parent,
            "🟢 Normal Condition",
            self.test_normal
        )

        # High HR + Water

        self.create_test_button(
            parent,
            "🚨 High HR + Water",
            self.test_high_hr_water
        )

        # Low HR + Water

        self.create_test_button(
            parent,
            "🚨 Low HR + Water",
            self.test_low_hr_water
        )

        # High HR only

        self.create_test_button(
            parent,
            "❤️ High HR Only",
            self.test_high_hr_only
        )

        # Water only

        self.create_test_button(
            parent,
            "💧 Water Only",
            self.test_water_only
        )

        # Clear

        self.create_test_button(
            parent,
            "🔄 Random Sensor Values",
            self.test_random
        )

    # ========================================================
    # TEST BUTTON
    # ========================================================

    def create_test_button(
        self,
        parent,
        text,
        command
    ):

        button = tk.Button(
            parent,
            text=text,
            command=command,
            bg="#152a40",
            fg=self.white,
            activebackground="#234c70",
            activeforeground=self.white,
            font=("Segoe UI", 9, "bold"),
            relief="flat",
            padx=5,
            pady=7
        )

        button.pack(
            fill="x",
            padx=15,
            pady=3
        )

    # ========================================================
    # BOTTOM AREA
    # ========================================================

    def create_bottom_area(self):

        bottom = tk.Frame(
            self.root,
            bg="#06101c",
            height=45
        )

        bottom.pack(
            fill="x"
        )

        bottom.pack_propagate(False)

        self.footer_label = tk.Label(
            bottom,
            text=(
                "● Real-time Sensor Simulation    "
                "● LoRa Communication    "
                "● False Alarm Reduction    "
                "● Data Logging"
            ),
            font=("Segoe UI", 10, "bold"),
            fg=self.green,
            bg="#06101c"
        )

        self.footer_label.pack(
            pady=12
        )

    # ========================================================
    # CSV
    # ========================================================

    def create_csv_file(self):

        if not LOG_FILE.exists():

            try:

                with open(
                    LOG_FILE,
                    "w",
                    newline="",
                    encoding="utf-8"
                ) as file:

                    writer = csv.writer(file)

                    writer.writerow([
                        "Timestamp",
                        "Heart Rate",
                        "Humidity",
                        "Water Detected",
                        "Abnormal Heart Rate",
                        "Status"
                    ])

            except OSError as error:

                print(
                    "Unable to create CSV file:",
                    error
                )

    # ========================================================
    # SAVE DATA
    # ========================================================

    def save_data(self):

        abnormal = (
            self.heart_rate < LOW_HEART_RATE
            or self.heart_rate > HIGH_HEART_RATE
        )

        water = (
            self.humidity > HUMIDITY_THRESHOLD
        )

        try:

            with open(
                LOG_FILE,
                "a",
                newline="",
                encoding="utf-8"
            ) as file:

                writer = csv.writer(file)

                writer.writerow([
                    datetime.now().strftime(
                        "%Y-%m-%d %H:%M:%S"
                    ),
                    self.heart_rate,
                    self.humidity,
                    "YES" if water else "NO",
                    "YES" if abnormal else "NO",
                    self.status
                ])

        except PermissionError:

            self.add_log(
                "⚠ CSV file is currently unavailable."
            )

        except OSError as error:

            self.add_log(
                f"⚠ Data logging error: {error}"
            )

    # ========================================================
    # LOG MESSAGE
    # ========================================================

    def add_log(self, message):

        timestamp = datetime.now().strftime(
            "%H:%M:%S"
        )

        self.log_text.configure(
            state="normal"
        )

        self.log_text.insert(
            "end",
            f"{timestamp} | {message}\n"
        )

        self.log_text.see(
            "end"
        )

        self.log_text.configure(
            state="disabled"
        )

    # ========================================================
    # DETECTION
    # ========================================================

    def detect_status(self):

        abnormal_hr = (
            self.heart_rate < LOW_HEART_RATE
            or self.heart_rate > HIGH_HEART_RATE
        )

        water_detected = (
            self.humidity > HUMIDITY_THRESHOLD
        )

        if abnormal_hr and water_detected:

            return "MAN OVERBOARD DETECTED"

        return "NORMAL"

    # ========================================================
    # UPDATE DISPLAY
    # ========================================================

    def update_display(self):

        self.status = self.detect_status()

        abnormal_hr = (
            self.heart_rate < LOW_HEART_RATE
            or self.heart_rate > HIGH_HEART_RATE
        )

        water_detected = (
            self.humidity > HUMIDITY_THRESHOLD
        )

        # ----------------------------------------------------
        # Heart rate
        # ----------------------------------------------------

        self.hr_value_label.config(
            text=f"{self.heart_rate} BPM"
        )

        if abnormal_hr:

            self.hr_status_label.config(
                text="ABNORMAL",
                fg=self.red
            )

        else:

            self.hr_status_label.config(
                text="NORMAL",
                fg=self.green
            )

        # ----------------------------------------------------
        # Humidity
        # ----------------------------------------------------

        self.humidity_value_label.config(
            text=f"{self.humidity} %"
        )

        if water_detected:

            self.water_status_label.config(
                text="💧 WATER DETECTED",
                fg=self.red
            )

        else:

            self.water_status_label.config(
                text="NO WATER",
                fg=self.green
            )

        # ----------------------------------------------------
        # System status
        # ----------------------------------------------------

        self.set_indicator(
            "❤️ Heart Rate Sensor",
            self.red if abnormal_hr else self.green
        )

        self.set_indicator(
            "💧 Humidity Sensor",
            self.red if water_detected else self.green
        )

        self.set_indicator(
            "🧠 Microcontroller",
            self.red if self.status != "NORMAL"
            else self.green
        )

        self.set_indicator(
            "📡 LoRa Communication",
            self.blue
        )

        self.set_indicator(
            "🛟 Rescue System",
            self.red if self.status != "NORMAL"
            else self.green
        )

        # ----------------------------------------------------
        # Alert
        # ----------------------------------------------------

        if self.status != "NORMAL":

            self.alert_icon.config(
                text="🚨"
            )

            self.alert_label.config(
                text="MAN OVERBOARD\nDETECTED!",
                fg=self.red
            )

            self.rescue_label.config(
                text="🛟 Rescue System: ACTIVE",
                fg=self.red
            )

        else:

            self.alert_icon.config(
                text="🟢"
            )

            self.alert_label.config(
                text="SYSTEM NORMAL",
                fg=self.green
            )

            self.rescue_label.config(
                text="Rescue System: STANDBY",
                fg=self.gray
            )

        # ----------------------------------------------------
        # Circuit
        # ----------------------------------------------------

        self.draw_circuit()

    # ========================================================
    # INDICATOR
    # ========================================================

    def set_indicator(
        self,
        name,
        color
    ):

        if name in self.status_items:

            self.status_items[name].config(
                fg=color
            )

    # ========================================================
    # START MONITORING
    # ========================================================

    def start_monitoring(self):

        if self.monitoring:

            return

        self.monitoring = True

        self.test_mode = False

        self.add_log(
            "▶ Monitoring started"
        )

        self.monitor_loop()

    # ========================================================
    # STOP MONITORING
    # ========================================================

    def stop_monitoring(self):

        self.monitoring = False

        if self.after_id:

            try:

                self.root.after_cancel(
                    self.after_id
                )

            except tk.TclError:

                pass

            self.after_id = None

        self.add_log(
            "■ Monitoring stopped"
        )

        self.draw_circuit()

    # ========================================================
    # MONITOR LOOP
    # ========================================================

    def monitor_loop(self):

        if not self.monitoring:

            return

        # ----------------------------------------------------
        # Generate sensor readings
        # ----------------------------------------------------

        self.heart_rate = random.randint(
            30,
            160
        )

        self.humidity = random.randint(
            50,
            100
        )

        # ----------------------------------------------------
        # Detect
        # ----------------------------------------------------

        old_status = self.status

        self.status = self.detect_status()

        # ----------------------------------------------------
        # Log changes
        # ----------------------------------------------------

        if self.status != old_status:

            if self.status == "MAN OVERBOARD DETECTED":

                self.add_log(
                    "🚨 MAN OVERBOARD DETECTED | "
                    f"HR={self.heart_rate} | "
                    f"Humidity={self.humidity}%"
                )

            else:

                self.add_log(
                    "✅ Condition returned to NORMAL"
                )

        else:

            self.add_log(
                f"HR={self.heart_rate} BPM | "
                f"Humidity={self.humidity}% | "
                f"{self.status}"
            )

        # ----------------------------------------------------
        # Save
        # ----------------------------------------------------

        self.save_data()

        # ----------------------------------------------------
        # Update GUI
        # ----------------------------------------------------

        self.update_display()

        # ----------------------------------------------------
        # Animation
        # ----------------------------------------------------

        self.animation_position += 10

        self.draw_circuit()

        # ----------------------------------------------------
        # Next reading
        # ----------------------------------------------------

        self.after_id = self.root.after(
            2000,
            self.monitor_loop
        )

    # ========================================================
    # TEST NORMAL
    # ========================================================

    def test_normal(self):

        self.stop_monitoring()

        self.test_mode = True

        self.heart_rate = 75
        self.humidity = 65

        self.status = self.detect_status()

        self.add_log(
            "🟢 TEST: Normal condition"
        )

        self.save_data()
        self.update_display()

    # ========================================================
    # TEST HIGH HR + WATER
    # ========================================================

    def test_high_hr_water(self):

        self.stop_monitoring()

        self.test_mode = True

        self.heart_rate = 152
        self.humidity = 96

        self.status = self.detect_status()

        self.add_log(
            "🚨 TEST: High HR + Water"
        )

        self.save_data()
        self.update_display()

    # ========================================================
    # TEST LOW HR + WATER
    # ========================================================

    def test_low_hr_water(self):

        self.stop_monitoring()

        self.test_mode = True

        self.heart_rate = 35
        self.humidity = 95

        self.status = self.detect_status()

        self.add_log(
            "🚨 TEST: Low HR + Water"
        )

        self.save_data()
        self.update_display()

    # ========================================================
    # TEST HIGH HR ONLY
    # ========================================================

    def test_high_hr_only(self):

        self.stop_monitoring()

        self.test_mode = True

        self.heart_rate = 150
        self.humidity = 60

        self.status = self.detect_status()

        self.add_log(
            "🧪 TEST: High HR only → "
            "No water detected"
        )

        self.save_data()
        self.update_display()

    # ========================================================
    # TEST WATER ONLY
    # ========================================================

    def test_water_only(self):

        self.stop_monitoring()

        self.test_mode = True

        self.heart_rate = 80
        self.humidity = 95

        self.status = self.detect_status()

        self.add_log(
            "🧪 TEST: Water only → "
            "Heart rate normal"
        )

        self.save_data()
        self.update_display()

    # ========================================================
    # RANDOM TEST
    # ========================================================

    def test_random(self):

        self.stop_monitoring()

        self.test_mode = True

        self.heart_rate = random.randint(
            30,
            160
        )

        self.humidity = random.randint(
            50,
            100
        )

        self.status = self.detect_status()

        self.add_log(
            "🔄 Random sensor test"
        )

        self.save_data()
        self.update_display()


# ============================================================
# START APPLICATION
# ============================================================

def main():

    root = tk.Tk()

    app = ManOverboardApp(
        root
    )

    root.mainloop()


if __name__ == "__main__":

    main()
    