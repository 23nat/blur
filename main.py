"""Main Tkinter GUI application for Borneo Cultures Museum (Group 01 - POLYCODE)."""

import tkinter as tk
from tkinter import ttk, messagebox

from exceptions import MuseumG01Error, InvalidAgeError, InvalidTicketError, BookingError
from visitor import Visitor
from tickets import Ticket, SarawakianTicket, StudentTicket, InternationalTicket
from museum_ops import Booking, QrScan, MuseumMap, MuseumSystem


# [R9] User Interface kept separate from model classes
class MuseumGUIApp:
    """Tkinter GUI interface for Group 01 (POLYCODE) - DNA G01-A2B1-K23."""

    GROUP_NAME = "POLYCODE"
    DNA_CODE = "G01-A2B1-K23"

    def __init__(self, root: tk.Tk):
        """Build the main window, banner, controls, and output console."""
        self.root = root
        self.root.title(f"Borneo Cultures Museum | {self.GROUP_NAME} ({self.DNA_CODE})")
        self.root.geometry("950x680")
        self.system = MuseumSystem()

        self._seed_sample_data()
        self._build_widgets()
        self.log(f"Welcome to Borneo Cultures Museum System! Current Day: {self.system.current_day}")

    def _seed_sample_data(self) -> None:
        """Preload initial visitor and ticket so user can test immediately."""
        v1 = Visitor("V001", "Natalia Lanus", "012-3456789", 21)
        self.system.visitors[v1.visitor_id] = v1
        t1 = Ticket.create_ticket("student", "TKT-101", v1.name, self.system.current_day)
        self.system.tickets[t1.pass_id] = t1
        b1 = Booking("B001", v1, t1)
        self.system.bookings.append(b1)

    def _build_widgets(self) -> None:
        """Create GUI layout frames and buttons."""
        # Banner showing Group Name & DNA Code (Section 3.1)
        banner = tk.Frame(self.root, bg="#1b4332", pady=10)
        banner.pack(fill=tk.X)
        tk.Label(
            banner,
            text=f"BORNEO CULTURES MUSEUM SYSTEM  |  GROUP: {self.GROUP_NAME}  |  DNA: {self.DNA_CODE}",
            fg="white",
            bg="#1b4332",
            font=("Arial", 13, "bold"),
        ).pack()

        self.status_var = tk.StringVar(value=f"Current Day: {self.system.current_day} | Visitors: {Visitor.total_visitors} | Tickets: {Ticket.total_tickets_issued}")
        tk.Label(banner, textvariable=self.status_var, fg="#d8f3dc", bg="#1b4332", font=("Arial", 10)).pack()

        # Top Action Bar (OOP Tour + Next Day Time Cycle)
        top_bar = tk.Frame(self.root, pady=8, padx=10)
        top_bar.pack(fill=tk.X)

        tk.Button(
            top_bar,
            text="▶ RUN OOP TOUR (R1-R10 & DNA A2B1)",
            bg="#d97706",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=12,
            pady=5,
            command=self.run_oop_tour,
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            top_bar,
            text="⏭ NEXT DAY (DNA B=1 Time Cycle)",
            bg="#2563eb",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=12,
            pady=5,
            command=self.handle_next_day,
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            top_bar,
            text="Clear Console",
            padx=10,
            pady=5,
            command=self.clear_log,
        ).pack(side=tk.RIGHT, padx=5)

        # Middle Forms Frame
        forms_frame = tk.Frame(self.root, padx=10, pady=5)
        forms_frame.pack(fill=tk.X)

        # 1. Register Visitor Frame
        f_vis = tk.LabelFrame(forms_frame, text="1. Register Visitor", padx=8, pady=8)
        f_vis.grid(row=0, column=0, padx=5, sticky="nsew")

        tk.Label(f_vis, text="ID:").grid(row=0, column=0, sticky="w")
        self.ent_vid = tk.Entry(f_vis, width=14)
        self.ent_vid.insert(0, "V002")
        self.ent_vid.grid(row=0, column=1, pady=2)

        tk.Label(f_vis, text="Name:").grid(row=1, column=0, sticky="w")
        self.ent_vname = tk.Entry(f_vis, width=14)
        self.ent_vname.insert(0, "Grace Jong")
        self.ent_vname.grid(row=1, column=1, pady=2)

        tk.Label(f_vis, text="Phone:").grid(row=2, column=0, sticky="w")
        self.ent_vphone = tk.Entry(f_vis, width=14)
        self.ent_vphone.insert(0, "013-8899001")
        self.ent_vphone.grid(row=2, column=1, pady=2)

        tk.Label(f_vis, text="Age:").grid(row=3, column=0, sticky="w")
        self.ent_vage = tk.Entry(f_vis, width=14)
        self.ent_vage.insert(0, "20")
        self.ent_vage.grid(row=3, column=1, pady=2)

        tk.Button(f_vis, text="Add Visitor", bg="#2d6a4f", fg="white", command=self.handle_add_visitor).grid(
            row=4, column=0, columnspan=2, pady=5, sticky="ew"
        )

        # 2. Book Ticket (Factory) Frame
        f_book = tk.LabelFrame(forms_frame, text="2. Book Ticket (Factory A2)", padx=8, pady=8)
        f_book.grid(row=0, column=1, padx=5, sticky="nsew")

        tk.Label(f_book, text="Booking ID:").grid(row=0, column=0, sticky="w")
        self.ent_bid = tk.Entry(f_book, width=15)
        self.ent_bid.insert(0, "B002")
        self.ent_bid.grid(row=0, column=1, pady=2)

        tk.Label(f_book, text="Visitor ID:").grid(row=1, column=0, sticky="w")
        self.ent_bvid = tk.Entry(f_book, width=15)
        self.ent_bvid.insert(0, "V001")
        self.ent_bvid.grid(row=1, column=1, pady=2)

        tk.Label(f_book, text="Ticket ID:").grid(row=2, column=0, sticky="w")
        self.ent_tid = tk.Entry(f_book, width=15)
        self.ent_tid.insert(0, "TKT-102")
        self.ent_tid.grid(row=2, column=1, pady=2)

        tk.Label(f_book, text="Type:").grid(row=3, column=0, sticky="w")
        self.cmb_ttype = ttk.Combobox(f_book, values=["sarawakian", "student", "international"], width=12, state="readonly")
        self.cmb_ttype.current(0)
        self.cmb_ttype.grid(row=3, column=1, pady=2)

        tk.Button(f_book, text="Book Ticket", bg="#2d6a4f", fg="white", command=self.handle_book_ticket).grid(
            row=4, column=0, columnspan=2, pady=5, sticky="ew"
        )

        # 3. QR Scan & Museum Map Frame
        f_scan = tk.LabelFrame(forms_frame, text="3. Gate Scan & Floor Map", padx=8, pady=8)
        f_scan.grid(row=0, column=2, padx=5, sticky="nsew")

        tk.Label(f_scan, text="Scan Ticket ID:").grid(row=0, column=0, sticky="w")
        self.ent_scan_tid = tk.Entry(f_scan, width=14)
        self.ent_scan_tid.insert(0, "TKT-101")
        self.ent_scan_tid.grid(row=0, column=1, pady=2)

        tk.Button(f_scan, text="Scan QR Gate", bg="#2d6a4f", fg="white", command=self.handle_scan_ticket).grid(
            row=1, column=0, columnspan=2, pady=4, sticky="ew"
        )

        tk.Label(f_scan, text="Go to Floor (1-5):").grid(row=2, column=0, sticky="w")
        self.ent_floor = tk.Entry(f_scan, width=14)
        self.ent_floor.insert(0, "3")
        self.ent_floor.grid(row=2, column=1, pady=2)

        tk.Button(f_scan, text="Move & Show Map", bg="#40916c", fg="white", command=self.handle_show_map).grid(
            row=3, column=0, columnspan=2, pady=4, sticky="ew"
        )

        forms_frame.columnconfigure((0, 1, 2), weight=1)

        # Output Log Box
        log_frame = tk.LabelFrame(self.root, text="System Output & OOP Tour Console", padx=8, pady=8)
        log_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=8)

        self.txt_log = tk.Text(log_frame, wrap=tk.WORD, font=("Consolas", 10), bg="#111827", fg="#f3f4f6")
        self.txt_log.pack(fill=tk.BOTH, expand=True)

    def update_status(self) -> None:
        """Refresh top status bar counters."""
        self.status_var.set(
            f"Current Day: {self.system.current_day} | "
            f"Visitors: {Visitor.total_visitors} | "
            f"Tickets: {Ticket.total_tickets_issued} | "
            f"Scans: {QrScan.total_scans}"
        )

    def log(self, message: str) -> None:
        """Append text to the output box."""
        self.txt_log.insert(tk.END, message + "\n")
        self.txt_log.see(tk.END)

    def clear_log(self) -> None:
        """Clear console text."""
        self.txt_log.delete("1.0", tk.END)

    def handle_add_visitor(self) -> None:
        """Create a Visitor from GUI inputs with exception safety."""
        try:
            vid = self.ent_vid.get().strip()
            name = self.ent_vname.get().strip()
            phone = self.ent_vphone.get().strip()
            age = int(self.ent_vage.get().strip())
            if not vid or not name:
                raise BookingError("Visitor ID and Name cannot be empty.")
            if vid in self.system.visitors:
                raise BookingError(f"Visitor ID '{vid}' already exists.")

            v = Visitor(vid, name, phone, age)
            self.system.visitors[vid] = v
            self.log(f"[OK] Registered Visitor: {v.get_summary()}")
            self.update_status()
        except ValueError:
            messagebox.showerror("Input Error", "Age must be a valid whole number.")
        except MuseumG01Error as err:
            self.log(f"[CAUGHT {type(err).__name__}] {err}")
            messagebox.showerror("Museum System Error", str(err))

    def handle_book_ticket(self) -> None:
        """Create a Ticket via Factory and link to Visitor."""
        try:
            bid = self.ent_bid.get().strip()
            vid = self.ent_bvid.get().strip()
            tid = self.ent_tid.get().strip()
            ttype = self.cmb_ttype.get().strip()

            if vid not in self.system.visitors:
                raise BookingError(f"Visitor ID '{vid}' not found. Register visitor first.")
            if tid in self.system.tickets:
                raise BookingError(f"Ticket ID '{tid}' already issued.")

            visitor = self.system.visitors[vid]
            ticket = Ticket.create_ticket(ttype, tid, visitor.name, self.system.current_day)
            booking = Booking(bid, visitor, ticket)

            self.system.tickets[tid] = ticket
            self.system.bookings.append(booking)
            self.log(f"[OK] {booking.receipt_text()}")
            self.update_status()
        except MuseumG01Error as err:
            self.log(f"[CAUGHT {type(err).__name__}] {err}")
            messagebox.showerror("Booking Error", str(err))

    def handle_scan_ticket(self) -> None:
        """Scan a ticket using QrScan."""
        try:
            tid = self.ent_scan_tid.get().strip()
            ticket = self.system.tickets.get(tid)
            result = self.system.scanner.scan_ticket(ticket)
            self.log(f"[SCAN OK] {result}")
            self.update_status()
        except MuseumG01Error as err:
            self.log(f"[CAUGHT {type(err).__name__}] {err}")
            messagebox.showwarning("Scan Rejected", str(err))

    def handle_show_map(self) -> None:
        """Update MuseumMap floor and display directory."""
        try:
            floor = int(self.ent_floor.get().strip())
            self.system.museum_map.current_floor = floor
            self.log(self.system.museum_map.get_directory_text())
        except ValueError:
            messagebox.showerror("Input Error", "Floor must be an integer (1-5).")
        except MuseumG01Error as err:
            self.log(f"[CAUGHT {type(err).__name__}] {err}")
            messagebox.showerror("Map Error", str(err))

    def handle_next_day(self) -> None:
        """Trigger DNA B=1 Next Day Time Cycle."""
        msg = self.system.advance_next_day()
        self.log(msg)
        self.update_status()

    # [Section 3.2] Compulsory OOP Tour walking through R1-R10 and DNA rules A & B
    def run_oop_tour(self) -> None:
        """Run live scripted demonstration of all OOP requirements and DNA features."""
        self.clear_log()
        self.log("=================================================================")
        self.log(f"   OOP TOUR - GROUP {self.GROUP_NAME} | DNA CODE: {self.DNA_CODE}")
        self.log("=================================================================\n")

        # [R1] & [R2] Classes, Objects & Class Attributes
        demo_v = Visitor("V-TOUR", "Syamimi Izzaty", "011-2233445", 22)
        self.log(f"[R1 & R2] Classes & State - Created Visitor object: {demo_v.get_summary()}")
        self.log(f"          Class Attribute Visitor.total_visitors = {Visitor.total_visitors}\n")

        # [R3] Encapsulation
        self.log("[R3] Encapsulation - Testing @property setter validation on Visitor.age:")
        try:
            demo_v.age = -10
        except InvalidAgeError as e:
            self.log(f"     Rejected invalid age (-10) -> Caught {type(e).__name__}: {e}\n")

        # [R4] & [R5] Abstraction & Inheritance
        self.log("[R4 & R5] Abstraction & 2-Level Inheritance (MuseumPass -> Ticket -> Subclasses):")
        t_swk = SarawakianTicket("T-SWK", "Queenchel", self.system.current_day)
        t_stu = StudentTicket("T-STU", "Syamimi", self.system.current_day)
        t_int = InternationalTicket("T-INT", "Marvellyn", self.system.current_day)
        self.log(f"          Created 3 concrete subclasses of Ticket (abstract parent: MuseumPass).\n")

        # [R6] Polymorphism
        self.log("[R6] Polymorphism - Calling calculate_price() & get_access_perks() in one loop:")
        for t in [t_swk, t_stu, t_int]:
            self.log(f"     {t.__class__.__name__}: {Ticket.format_rm(t.calculate_price())} | {t.get_access_perks()}")
        self.log("")

        # [R7] & [DNA A=2] Classmethod Factory + Staticmethod
        self.log("[R7 & DNA A=2] Registry + Factory (@classmethod) & Formatter (@staticmethod):")
        factory_ticket = Ticket.create_ticket("international", "T-FAC", "Grace Jong", self.system.current_day)
        self.log(f"     Ticket.create_ticket('international', ...) produced -> {factory_ticket.__class__.__name__}")
        self.log(f"     Ticket.format_rm(50) -> {Ticket.format_rm(factory_ticket.calculate_price())}\n")

        # [R8] Custom Exception Hierarchy
        self.log("[R8] Custom Exception Hierarchy (MuseumG01Error -> InvalidTicketError):")
        gate = QrScan("GATE-TOUR")
        self.log("     First scan: " + gate.scan_ticket(t_swk))
        try:
            gate.scan_ticket(t_swk)
        except InvalidTicketError as e:
            self.log(f"     Duplicate scan caught -> {type(e).__name__}: {e}\n")

        # [DNA B=1] Time Cycle
        self.log("[DNA B=1] Time Cycle - Advancing day and checking ticket expiry:")
        t_swk.check_expiry(self.system.current_day + 1)
        self.log(f"     After advancing 1 day, Ticket '{t_swk.pass_id}' is_expired = {t_swk.is_expired}\n")

        # [R9 & R10] GUI & Modular Architecture
        self.log("[R9 & R10] Tkinter GUI separated from 4 modular .py files with docstrings.")
        self.log("=================================================================")
        self.update_status()


if __name__ == "__main__":
    root = tk.Tk()
    app = MuseumGUIApp(root)
    root.mainloop()
