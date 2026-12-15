
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import cv2
import numpy as np


class ImageProcessingApp:

    def __init__(self, root):

        self.root = root
        self.root.title("Digital Image Processing")
        self.root.geometry("1400x850")
        self.root.minsize(900, 600)
        self.root.configure(bg="#202020")

        self.original_image = None
        self.processed_image = None

        # ================= SCROLLABLE WINDOW =================

        self.canvas = tk.Canvas(
            root,
            bg="#202020",
            highlightthickness=0
        )
        self.canvas.pack(side="left", fill="both", expand=True)

        scrollbar = tk.Scrollbar(
            root,
            orient="vertical",
            command=self.canvas.yview
        )
        scrollbar.pack(side="right", fill="y")

        self.canvas.configure(yscrollcommand=scrollbar.set)

        # Main content frame
        self.content_frame = tk.Frame(
            self.canvas,
            bg="#202020"
        )

        self.canvas_window = self.canvas.create_window(
            (0, 0),
            window=self.content_frame,
            anchor="nw"
        )

        # Automatically update scroll area
        self.content_frame.bind(
            "<Configure>",
            self.update_scroll_region
        )

        self.canvas.bind(
            "<Configure>",
            self.update_canvas_width
        )

        # Mouse wheel scrolling
        self.canvas.bind_all(
            "<MouseWheel>",
            self.mouse_scroll
        )

        # ================= TITLE =================

        title = tk.Label(
            self.content_frame,
            text="DIGITAL IMAGE PROCESSING",
            font=("Arial", 24, "bold"),
            bg="#202020",
            fg="white"
        )
        title.pack(pady=20)

        # ================= UPLOAD BUTTON =================

        upload_btn = tk.Button(
            self.content_frame,
            text="UPLOAD IMAGE",
            font=("Arial", 13, "bold"),
            bg="#059669",
            fg="white",
            width=20,
            height=2,
            command=self.upload_image,
            cursor="hand2"
        )
        upload_btn.pack(pady=10)

        # ================= IMAGE DISPLAY =================

        image_frame = tk.Frame(
            self.content_frame,
            bg="#202020"
        )
        image_frame.pack(
            pady=15,
            fill="both",
            expand=True
        )

        # Original image panel

        original_frame = tk.Frame(
            image_frame,
            bg="#303030",
            width=620,
            height=570
        )
        original_frame.pack(
            side="left",
            padx=15,
            pady=10,
            expand=True,
            fill="both"
        )
        original_frame.pack_propagate(False)

        tk.Label(
            original_frame,
            text="ORIGINAL IMAGE",
            font=("Arial", 14, "bold"),
            bg="#303030",
            fg="white"
        ).pack(pady=10)

        self.original_label = tk.Label(
            original_frame,
            text="Upload an image",
            font=("Arial", 13),
            bg="#303030",
            fg="gray"
        )
        self.original_label.pack(
            expand=True,
            fill="both",
            padx=10,
            pady=10
        )

        # Processed image panel

        result_frame = tk.Frame(
            image_frame,
            bg="#303030",
            width=620,
            height=570
        )
        result_frame.pack(
            side="right",
            padx=15,
            pady=10,
            expand=True,
            fill="both"
        )
        result_frame.pack_propagate(False)

        tk.Label(
            result_frame,
            text="PROCESSED IMAGE",
            font=("Arial", 14, "bold"),
            bg="#303030",
            fg="white"
        ).pack(pady=10)

        self.result_label = tk.Label(
            result_frame,
            text="Processed image will appear here",
            font=("Arial", 13),
            bg="#303030",
            fg="gray"
        )
        self.result_label.pack(
            expand=True,
            fill="both",
            padx=10,
            pady=10
        )

        # ================= OPERATIONS =================

        tk.Label(
            self.content_frame,
            text="SELECT IMAGE PROCESSING OPERATION",
            font=("Arial", 16, "bold"),
            bg="#202020",
            fg="white"
        ).pack(pady=10)

        button_frame = tk.Frame(
            self.content_frame,
            bg="#202020"
        )
        button_frame.pack(pady=10)

        operations = [
            ("1. Point Operation", self.point_operation),
            ("2. Digital Negative", self.digital_negative),
            ("3. Bitplane Slicing", self.bitplane_slicing),
            ("4. Intensity Level Slicing", self.intensity_slicing)
        ]

        for i, (text, command) in enumerate(operations):

            tk.Button(
                button_frame,
                text=text,
                font=("Arial", 12, "bold"),
                bg="#047857",
                fg="white",
                width=25,
                height=2,
                command=command,
                cursor="hand2"
            ).grid(
                row=i // 2,
                column=i % 2,
                padx=12,
                pady=8
            )

        # ================= STATUS =================

        self.status = tk.Label(
            self.content_frame,
            text="Please upload an image to begin.",
            font=("Arial", 11),
            bg="#202020",
            fg="#10B981"
        )
        self.status.pack(pady=15)

    # ================= SCROLL FUNCTIONS =================

    def update_scroll_region(self, event=None):

        self.canvas.configure(
            scrollregion=self.canvas.bbox("all")
        )

    def update_canvas_width(self, event):

        self.canvas.itemconfig(
            self.canvas_window,
            width=event.width
        )

    def mouse_scroll(self, event):

        self.canvas.yview_scroll(
            int(-1 * (event.delta / 120)),
            "units"
        )

    # ================= UPLOAD IMAGE =================

    def upload_image(self):

        file_path = filedialog.askopenfilename(
            title="Select Your Image",
            filetypes=[
                ("Image Files", "*.jpg *.jpeg *.png *.bmp *.tif *.tiff")
            ]
        )

        if file_path:

            try:

                image = Image.open(file_path).convert("RGB")

                self.original_image = cv2.cvtColor(
                    np.array(image),
                    cv2.COLOR_RGB2BGR
                )

                self.show_image(
                    self.original_image,
                    self.original_label
                )

                self.result_label.config(
                    image="",
                    text="Processed image will appear here"
                )

                self.result_label.image = None
                self.processed_image = None

                self.status.config(
                    text="Image uploaded successfully!"
                )

            except Exception as e:

                messagebox.showerror(
                    "Upload Error",
                    str(e)
                )

    # ================= DISPLAY IMAGE =================

    def show_image(self, image, label):

        if len(image.shape) == 2:

            display = Image.fromarray(image)

        else:

            rgb_image = cv2.cvtColor(
                image,
                cv2.COLOR_BGR2RGB
            )

            display = Image.fromarray(rgb_image)

        # Large image preview
        display.thumbnail(
            (600, 510),
            Image.Resampling.LANCZOS
        )

        photo = ImageTk.PhotoImage(display)

        label.config(
            image=photo,
            text=""
        )

        label.image = photo

    # ================= CHECK IMAGE =================

    def check_image(self):

        if self.original_image is None:

            messagebox.showwarning(
                "Warning",
                "Please upload an image first!"
            )

            return False

        return True

    # ================= 1. POINT OPERATION =================

    def point_operation(self):

        if not self.check_image():
            return

        result = cv2.convertScaleAbs(
            self.original_image,
            alpha=1.5,
            beta=40
        )

        self.display_result(
            result,
            "Point Operation"
        )

    # ================= 2. DIGITAL NEGATIVE =================

    def digital_negative(self):

        if not self.check_image():
            return

        result = 255 - self.original_image

        self.display_result(
            result,
            "Digital Negative"
        )

    # ================= 3. BITPLANE SLICING =================

    def bitplane_slicing(self):

        if not self.check_image():
            return

        gray = cv2.cvtColor(
            self.original_image,
            cv2.COLOR_BGR2GRAY
        )

        bit_plane = (gray >> 7) & 1

        result = bit_plane * 255

        self.display_result(
            result,
            "Bitplane Slicing (7th Bit)"
        )

    # ================= 4. INTENSITY LEVEL SLICING =================

    def intensity_slicing(self):

        if not self.check_image():
            return

        gray = cv2.cvtColor(
            self.original_image,
            cv2.COLOR_BGR2GRAY
        )

        lower = 100
        upper = 200

        result = np.zeros_like(gray)

        result[
            (gray >= lower) & (gray <= upper)
        ] = 255

        self.display_result(
            result,
            "Intensity Level Slicing"
        )

    # ================= DISPLAY RESULT =================

    def display_result(self, result, operation):

        self.processed_image = result

        self.show_image(
            result,
            self.result_label
        )

        self.status.config(
            text=operation + " applied successfully!"
        )


# ================= MAIN PROGRAM =================

if __name__ == "__main__":

    root = tk.Tk()

    app = ImageProcessingApp(root)

    root.mainloop()
