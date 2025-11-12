import tkinter as tk
from tkinter import filedialog
from PIL import Image
from pyzbar.pyzbar import decode

# ---------- Pre-assigned compartment data ----------
COMPARTMENT_CODES = {
    1: "123456",
    2: "654321",
    3: "987654",
    4: "111111",
    5: "222222",
    6: "333333",
}
# ---------------------------------------------------

class DynamicCompartmentApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Dynamic Barcode Validation - 6 Compartment Tester")

        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()
        self.root.geometry(f"{int(screen_w*0.8)}x{int(screen_h*0.8)}")
        self.root.minsize(800, 600)
        self.root.config(bg="#222831")

        self.canvas = tk.Canvas(self.root, bg="#222831", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, padx=20, pady=20)

        self.compartment_circles = {}
        self.compartment_labels = {}

        self.status_colors = {
            "idle": "#7e7e7e",
            "pass": "#3ab65c",
            "fail": "#c44545"
        }

        # Controls
        control_frame = tk.Frame(self.root, bg="#222831")
        control_frame.pack(side="bottom", pady=10)

        tk.Label(control_frame, text="Decoded Barcode:", bg="#222831", fg="white", font=("Segoe UI", 12)).pack(side="left", padx=(0,5))
        self.decoded_entry = tk.Entry(control_frame, font=("Segoe UI", 12), width=30, state="readonly", justify="center")
        self.decoded_entry.pack(side="left", padx=(0,20))

        tk.Button(
            control_frame,
            text="Select Barcode Image & Validate",
            command=self.load_and_validate,
            font=("Segoe UI", 12, "bold"),
            bg="#00adb5",
            fg="white",
            relief="raised",
            padx=10, pady=5
        ).pack(side="left")

        # Legend
        tk.Label(
            self.root,
            text="Grey = Idle | Green = Match | Red = Mismatch",
            bg="#222831", fg="#eeeeee", font=("Segoe UI", 10)
        ).pack(side="bottom", pady=5)

        # Draw compartments dynamically
        self.root.bind("<Configure>", self.on_resize)
        self.draw_compartments()

    # ---------------- Drawing Functions ----------------
    def draw_compartments(self):
        self.canvas.delete("all")
        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()

        radius = min(w, h) // 14

        rows, cols = 3, 2  # 3 rows × 2 columns
        spacing_x = w / (cols + 1)
        spacing_y = h / (rows + 1)

        count = 0
        self.compartment_circles.clear()
        self.compartment_labels.clear()

        for row in range(rows):
            for col in range(cols):
                count += 1
                x = (col + 1) * spacing_x
                y = (row + 1) * spacing_y
                circle = self.canvas.create_oval(
                    x - radius, y - radius, x + radius, y + radius,
                    fill=self.status_colors["idle"], outline="white", width=2
                )
                label = self.canvas.create_text(
                    x, y + radius + 20,
                    text=f"Compartment {count}\nCode: {COMPARTMENT_CODES[count]}",
                    fill="#eeeeee",
                    font=("Segoe UI", max(radius//5, 8), "bold"),
                    justify="center"
                )
                self.compartment_circles[count] = circle
                self.compartment_labels[count] = label

    def on_resize(self, event):
        self.draw_compartments()

    def update_circle(self, idx, status):
        color = self.status_colors.get(status, "#7e7e7e")
        self.canvas.itemconfig(self.compartment_circles[idx], fill=color)

    def reset_all(self):
        for i in range(1, 7):
            self.update_circle(i, "idle")

    # ---------------- Barcode Functions ----------------
    def load_and_validate(self):
        file_path = filedialog.askopenfilename(
            title="Select Barcode Image",
            filetypes=[("Image files", "*.png;*.jpg;*.jpeg;*.bmp")]
        )
        if not file_path:
            return

        decoded_data = self.decode_barcode(file_path)
        self.show_decoded_data(decoded_data)

        if decoded_data:
            self.validate_barcode(decoded_data)
        else:
            self.reset_all()

    def decode_barcode(self, image_path):
        try:
            img = Image.open(image_path).convert("RGB")
            decoded_objs = decode(img)
            if decoded_objs:
                return decoded_objs[0].data.decode("utf-8")
        except Exception as e:
            print(f"Error decoding barcode: {e}")
        return None

    def show_decoded_data(self, data):
        self.decoded_entry.config(state="normal")
        self.decoded_entry.delete(0, tk.END)
        self.decoded_entry.insert(0, data if data else "No barcode detected")
        self.decoded_entry.config(state="readonly")

    def validate_barcode(self, data):
        for idx in range(1, 7):
            if data == COMPARTMENT_CODES[idx]:
                self.update_circle(idx, "pass")
            else:
                self.update_circle(idx, "fail")

# ---------------- Utility: Generate barcode image ----------------
def generate_barcode(data, filename="barcode_test"):
    import barcode
    from barcode.writer import ImageWriter
    EAN = barcode.get_barcode_class('code128')
    ean = EAN(data, writer=ImageWriter())
    fullname = ean.save(filename)
    print(f"Barcode image generated: {fullname}")

# ---------------- Run App ----------------
if __name__ == "__main__":
    root = tk.Tk()
    app = DynamicCompartmentApp(root)
    root.mainloop()
