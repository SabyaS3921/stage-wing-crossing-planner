
import tkinter as tk
from tkinter import ttk, messagebox
import math

class StageWingCrossingPlanner:

    def __init__(self, root):
        self.root = root
        self.root.title("Stage Wing Crossing Planner")
        self.root.geometry("1200x800")
        self.root.minsize(950, 650)
        self.root.configure(bg="#08152F")

        self.routes = []
        self.colors = [
            "#00E5FF", "#FFB347", "#FF5C8A",
            "#8BE28B", "#C79BFF", "#FFFF66"
        ]

        self.locations = {
            "Left Wing": (100, 200),
            "Stage Left": (300, 200),
            "Stage Center": (550, 200),
            "Stage Right": (800, 200),
            "Right Wing": (1000, 200),
            "Backstage Left": (100, 500),
            "Backstage Center": (550, 500),
            "Backstage Right": (1000, 500)
        }

        self.create_styles()
        self.create_header()
        self.create_main_content()
        self.create_footer()

        self.draw_stage()

    def create_styles(self):
        self.style = ttk.Style()
        self.style.theme_use("clam")

        self.style.configure(
            "TCombobox",
            fieldbackground="#FFFFFF",
            background="#00BDEB",
            foreground="#111111"
        )

    def create_header(self):
        header = tk.Frame(self.root, bg="#08152F")
        header.pack(fill="x", padx=25, pady=18)

        tk.Label(
            header,
            text="STAGE WING CROSSING PLANNER",
            font=("Arial", 25, "bold"),
            fg="#00D9FF",
            bg="#08152F"
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Plan backstage routes and identify performer crossing points",
            font=("Arial", 12),
            fg="#B7C9E8",
            bg="#08152F"
        ).pack(anchor="w", pady=5)

    def create_main_content(self):
        main = tk.Frame(self.root, bg="#08152F")
        main.pack(fill="both", expand=True, padx=20, pady=10)

        self.create_controls(main)
        self.create_map(main)

    def create_controls(self, parent):
        panel = tk.Frame(
            parent,
            bg="#102A59",
            width=270
        )
        panel.pack(side="left", fill="y", padx=(0, 15))
        panel.pack_propagate(False)

        tk.Label(
            panel,
            text="ROUTE CONTROLS",
            font=("Arial", 17, "bold"),
            fg="#00D9FF",
            bg="#102A59"
        ).pack(pady=20)

        self.actor_var = tk.StringVar(value="Performer 1")
        self.start_var = tk.StringVar(value="Left Wing")
        self.end_var = tk.StringVar(value="Right Wing")

        self.add_dropdown(
            panel, "Select Performer",
            self.actor_var,
            [f"Performer {i}" for i in range(1, 7)]
        )

        self.add_dropdown(
            panel, "Starting Point",
            self.start_var,
            list(self.locations.keys())
        )

        self.add_dropdown(
            panel, "Destination",
            self.end_var,
            list(self.locations.keys())
        )

        tk.Button(
            panel,
            text="ADD ROUTE",
            command=self.add_route,
            bg="#00BDEB",
            fg="#06152D",
            font=("Arial", 11, "bold"),
            relief="flat",
            height=2
        ).pack(fill="x", padx=20, pady=12)

        tk.Button(
            panel,
            text="ANALYZE CROSSINGS",
            command=self.analyze_crossings,
            bg="#16B987",
            fg="white",
            font=("Arial", 11, "bold"),
            relief="flat",
            height=2
        ).pack(fill="x", padx=20, pady=8)

        tk.Button(
            panel,
            text="CLEAR ALL ROUTES",
            command=self.clear_routes,
            bg="#E95D69",
            fg="white",
            font=("Arial", 11, "bold"),
            relief="flat",
            height=2
        ).pack(fill="x", padx=20, pady=8)

        tk.Label(
            panel,
            text="ROUTE LEGEND",
            font=("Arial", 14, "bold"),
            fg="#00D9FF",
            bg="#102A59"
        ).pack(pady=(25, 10))

        self.legend = tk.Frame(panel, bg="#102A59")
        self.legend.pack(fill="x", padx=15)

        tk.Label(
            panel,
            text="PLANNER STATUS",
            font=("Arial", 14, "bold"),
            fg="#00D9FF",
            bg="#102A59"
        ).pack(pady=(25, 10))

        self.status_label = tk.Label(
            panel,
            text="Ready to plan routes",
            fg="#FFFFFF",
            bg="#102A59",
            font=("Arial", 10),
            wraplength=220
        )
        self.status_label.pack(padx=15)

    def add_dropdown(self, parent, label, variable, values):
        tk.Label(
            parent,
            text=label,
            fg="white",
            bg="#102A59",
            font=("Arial", 10, "bold")
        ).pack(anchor="w", padx=20, pady=(12, 5))

        combo = ttk.Combobox(
            parent,
            textvariable=variable,
            values=values,
            state="readonly"
        )
        combo.pack(fill="x", padx=20)

    def create_map(self, parent):
        map_panel = tk.Frame(parent, bg="#102A59")
        map_panel.pack(side="left", fill="both", expand=True)

        tk.Label(
            map_panel,
            text="STAGE & BACKSTAGE ROUTE MAP",
            font=("Arial", 18, "bold"),
            fg="#00D9FF",
            bg="#102A59"
        ).pack(pady=12)

        self.canvas = tk.Canvas(
            map_panel,
            bg="#0A2855",
            highlightthickness=2,
            highlightbackground="#00D9FF",
            height=550
        )
        self.canvas.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

    def draw_stage(self):
        self.canvas.delete("all")

        self.canvas.create_rectangle(
            240, 80, 860, 330,
            fill="#123D78",
            outline="#00D9FF",
            width=3
        )

        self.canvas.create_text(
            550, 105,
            text="MAIN STAGE",
            fill="white",
            font=("Arial", 17, "bold")
        )

        self.canvas.create_rectangle(
            35, 80, 190, 330,
            fill="#243F68",
            outline="#FFB347",
            width=2
        )

        self.canvas.create_text(
            112, 110,
            text="LEFT WING",
            fill="#FFB347",
            font=("Arial", 12, "bold")
        )

        self.canvas.create_rectangle(
            910, 80, 1065, 330,
            fill="#243F68",
            outline="#FFB347",
            width=2
        )

        self.canvas.create_text(
            987, 110,
            text="RIGHT WING",
            fill="#FFB347",
            font=("Arial", 12, "bold")
        )

        self.canvas.create_rectangle(
            35, 390, 1065, 560,
            fill="#172C50",
            outline="#8BA8D8",
            width=2
        )

        self.canvas.create_text(
            550, 415,
            text="BACKSTAGE CORRIDOR",
            fill="#8BA8D8",
            font=("Arial", 14, "bold")
        )

        for name, (x, y) in self.locations.items():

            self.canvas.create_oval(
                x - 8, y - 8,
                x + 8, y + 8,
                fill="#FFFFFF",
                outline="#00D9FF"
            )

            self.canvas.create_text(
                x, y + 25,
                text=name,
                fill="white",
                font=("Arial", 9, "bold")
            )

        self.redraw_routes()

    def add_route(self):
        actor = self.actor_var.get()
        start = self.start_var.get()
        end = self.end_var.get()

        if start == end:
            messagebox.showwarning(
                "Invalid Route",
                "Please select different start and destination points."
            )
            return

        if any(route["actor"] == actor for route in self.routes):
            messagebox.showwarning(
                "Duplicate Performer",
                "This performer already has a route. Clear routes before adding another."
            )
            return

        color = self.colors[len(self.routes) % len(self.colors)]

        route = {
            "actor": actor,
            "start": start,
            "end": end,
            "color": color
        }

        self.routes.append(route)

        self.redraw_routes()

        self.status_label.config(
            text=f"{actor}: {start} to {end} added successfully."
        )

        self.update_legend()

    def redraw_routes(self):
        self.canvas.delete("route")

        for route in self.routes:

            x1, y1 = self.locations[route["start"]]
            x2, y2 = self.locations[route["end"]]

            self.canvas.create_line(
                x1, y1, x2, y2,
                fill=route["color"],
                width=5,
                arrow=tk.LAST,
                tags="route"
            )

            self.canvas.create_text(
                (x1 + x2) / 2,
                (y1 + y2) / 2 - 12,
                text=route["actor"],
                fill=route["color"],
                font=("Arial", 9, "bold"),
                tags="route"
            )

    def update_legend(self):
        for widget in self.legend.winfo_children():
            widget.destroy()

        for route in self.routes:

            tk.Label(
                self.legend,
                text=f"● {route['actor']}",
                fg=route["color"],
                bg="#102A59",
                font=("Arial", 10, "bold")
            ).pack(anchor="w", pady=3)

    def segments_intersect(self, p1, p2, p3, p4):
        def orientation(a, b, c):
            return (
                (b[1] - a[1]) * (c[0] - b[0])
                - (b[0] - a[0]) * (c[1] - b[1])
            )

        o1 = orientation(p1, p2, p3)
        o2 = orientation(p1, p2, p4)
        o3 = orientation(p3, p4, p1)
        o4 = orientation(p3, p4, p2)

        return (
            ((o1 > 0 and o2 < 0) or (o1 < 0 and o2 > 0))
            and
            ((o3 > 0 and o4 < 0) or (o3 < 0 and o4 > 0))
        )

    def get_intersection(self, p1, p2, p3, p4):
        x1, y1 = p1
        x2, y2 = p2
        x3, y3 = p3
        x4, y4 = p4

        denominator = (
            (x1 - x2) * (y3 - y4)
            - (y1 - y2) * (x3 - x4)
        )

        if abs(denominator) < 0.000001:
            return None

        determinant1 = x1 * y2 - y1 * x2
        determinant2 = x3 * y4 - y3 * x4

        px = (
            determinant1 * (x3 - x4)
            - (x1 - x2) * determinant2
        ) / denominator

        py = (
            determinant1 * (y3 - y4)
            - (y1 - y2) * determinant2
        ) / denominator

        return px, py

    def analyze_crossings(self):
        if len(self.routes) < 2:
            messagebox.showinfo(
                "Crossing Analysis",
                "Add at least two routes to analyze crossings."
            )
            return

        crossings = []

        for i in range(len(self.routes)):
            for j in range(i + 1, len(self.routes)):

                route1 = self.routes[i]
                route2 = self.routes[j]

                p1 = self.locations[route1["start"]]
                p2 = self.locations[route1["end"]]
                p3 = self.locations[route2["start"]]
                p4 = self.locations[route2["end"]]

                if self.segments_intersect(p1, p2, p3, p4):
                    point = self.get_intersection(
                        p1, p2, p3, p4
                    )

                    if point:
                        crossings.append(
                            (route1["actor"], route2["actor"], point)
                        )

        self.redraw_routes()

        for actor1, actor2, (x, y) in crossings:

            self.canvas.create_oval(
                x - 10, y - 10,
                x + 10, y + 10,
                fill="#FF3030",
                outline="white",
                width=2
            )

            self.canvas.create_text(
                x, y - 20,
                text="CROSSING",
                fill="#FF6060",
                font=("Arial", 9, "bold")
            )

        if crossings:
            details = "\n".join(
                f"{a} crosses {b}"
                for a, b, point in crossings
            )

            self.status_label.config(
                text=f"{len(crossings)} crossing point(s) detected!"
            )

            messagebox.showwarning(
                "Crossing Points Detected",
                f"Potential simultaneous crossings:\n\n{details}\n\n"
                "Red markers show crossing locations."
            )

        else:
            self.status_label.config(
                text="No route crossings detected."
            )

            messagebox.showinfo(
                "Crossing Analysis",
                "No route crossings detected. Routes are clear."
            )

    def clear_routes(self):
        self.routes.clear()
        self.canvas.delete("route")
        self.update_legend()
        self.draw_stage()

        self.status_label.config(
            text="All routes cleared. Ready for new planning."
        )

    def create_footer(self):
        footer = tk.Frame(self.root, bg="#08152F")
        footer.pack(fill="x", padx=25, pady=10)

        tk.Label(
            footer,
            text="STAGE WING CROSSING PLANNER | ROUTE MANAGEMENT SYSTEM",
            fg="#00D9FF",
            bg="#08152F",
            font=("Arial", 10, "bold")
        ).pack(anchor="center")


if __name__ == "__main__":
    root = tk.Tk()
    app = StageWingCrossingPlanner(root)
    root.mainloop()
