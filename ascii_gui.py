import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image, ImageOps, ImageEnhance
import colorsys
import os # Import os module for file path operations

# Enhanced character ramps for better detail
SIMPLE_RAMP = "@%#*+=-:. "
DETAILED_RAMP = "$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\\|()1{}[]?-_+~<>i!lI;:,\"^`'. "
BLOCK_RAMP = "█▓▒░ "

class ASCIIArtGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Enhanced ASCII Art Generator")
        self.root.geometry("400x350")

        self.setup_ui()

    def setup_ui(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Title
        title = ttk.Label(main_frame, text="ASCII Art Generator", font=("Arial", 16, "bold"))
        title.grid(row=0, column=0, columnspan=2, pady=10)

        # Width setting
        ttk.Label(main_frame, text="Width (characters):").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.width_var = tk.IntVar(value=100)
        width_spin = ttk.Spinbox(main_frame, from_=20, to=200, textvariable=self.width_var, width=15)
        width_spin.grid(row=1, column=1, sticky=tk.W, pady=5)

        # Character set selection
        ttk.Label(main_frame, text="Character Set:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.charset_var = tk.StringVar(value="detailed")
        charset_combo = ttk.Combobox(main_frame, textvariable=self.charset_var, width=13, state="readonly")
        charset_combo['values'] = ('simple', 'detailed', 'blocks')
        charset_combo.grid(row=2, column=1, sticky=tk.W, pady=5)

        # Brightness adjustment
        ttk.Label(main_frame, text="Brightness:").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.brightness_var = tk.DoubleVar(value=1.0)
        brightness_scale = ttk.Scale(main_frame, from_=0.5, to=2.0, variable=self.brightness_var,
                                     orient=tk.HORIZONTAL, length=150)
        brightness_scale.grid(row=3, column=1, sticky=tk.W, pady=5)

        # Contrast adjustment
        ttk.Label(main_frame, text="Contrast:").grid(row=4, column=0, sticky=tk.W, pady=5)
        self.contrast_var = tk.DoubleVar(value=1.0)
        contrast_scale = ttk.Scale(main_frame, from_=0.5, to=2.0, variable=self.contrast_var,
                                   orient=tk.HORIZONTAL, length=150)
        contrast_scale.grid(row=4, column=1, sticky=tk.W, pady=5)

        # Color option
        self.color_var = tk.BooleanVar(value=False)
        color_check = ttk.Checkbutton(main_frame, text="Generate in Color", variable=self.color_var)
        color_check.grid(row=5, column=0, columnspan=2, pady=10)

        # Invert option
        self.invert_var = tk.BooleanVar(value=False)
        invert_check = ttk.Checkbutton(main_frame, text="Invert (for dark backgrounds)",
                                       variable=self.invert_var)
        invert_check.grid(row=6, column=0, columnspan=2, pady=5)

        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=7, column=0, columnspan=2, pady=20)

        choose_btn = ttk.Button(button_frame, text="Choose Image", command=self.choose_file)
        choose_btn.pack(side=tk.LEFT, padx=5)

        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)

    def get_character_ramp(self):
        charset = self.charset_var.get()
        if charset == "simple":
            ramp = SIMPLE_RAMP
        elif charset == "detailed":
            ramp = DETAILED_RAMP
        else:  # blocks
            ramp = BLOCK_RAMP

        if self.invert_var.get():
            ramp = ramp[::-1]

        return ramp

    def adjust_image(self, img):
        """Apply brightness and contrast adjustments"""
        # Apply brightness
        brightness_enhancer = ImageEnhance.Brightness(img)
        img = brightness_enhancer.enhance(self.brightness_var.get())

        # Apply contrast
        contrast_enhancer = ImageEnhance.Contrast(img)
        img = contrast_enhancer.enhance(self.contrast_var.get())

        return img

    def image_to_ascii_bw(self, image_path, width):
        """Convert image to black and white ASCII art"""
        img = Image.open(image_path)
        img = ImageOps.exif_transpose(img)  # Fix rotated images

        img = self.adjust_image(img)

        gray = img.convert("L")

        aspect_ratio = gray.height / gray.width
        new_height = int(aspect_ratio * width * 0.55)
        gray = gray.resize((width, new_height), Image.Resampling.LANCZOS)

        ramp = self.get_character_ramp()
        ramp_length = len(ramp)

        pixels = gray.getdata()
        ascii_str = ""
        for pixel in pixels:
            index = int(pixel * (ramp_length - 1) / 255)
            ascii_str += ramp[index]

        ascii_lines = [ascii_str[i:i + width] for i in range(0, len(ascii_str), width)]
        return "\n".join(ascii_lines)

    def image_to_ascii_color(self, image_path, width):
        """Convert image to colored ASCII art with HTML"""
        img = Image.open(image_path)
        img = ImageOps.exif_transpose(img)

        img = self.adjust_image(img)

        rgb_img = img.convert("RGB")

        aspect_ratio = img.height / img.width
        new_height = int(aspect_ratio * width * 0.55)
        rgb_img = rgb_img.resize((width, new_height), Image.Resampling.LANCZOS)

        gray = rgb_img.convert("L")

        ramp = self.get_character_ramp()
        ramp_length = len(ramp)

        html_lines = []
        # Basic HTML structure, assuming black background as default
        html_lines.append('<!DOCTYPE html>')
        html_lines.append('<html><head>')
        html_lines.append('<title>Colored ASCII Art</title>')
        html_lines.append('<style>')
        html_lines.append('body { background-color: black; font-family: monospace; line-height: 1.0; letter-spacing: 0.1em; white-space: pre; }') # Use white-space: pre for correct spacing
        html_lines.append('</style>')
        html_lines.append('</head><body>')

        for y in range(new_height):
            line = ""
            for x in range(width):
                r, g, b = rgb_img.getpixel((x, y))
                gray_value = gray.getpixel((x, y))

                index = int(gray_value * (ramp_length - 1) / 255)
                char = ramp[index]

                if char == ' ':
                    line += ' '
                else:
                    hex_color = f"#{r:02x}{g:02x}{b:02x}"
                    # Ensure we don't add style for space characters
                    line += f'<span style="color: {hex_color};">{char}</span>'
            
            html_lines.append(line)
        
        html_lines.append('</body></html>')
        return "\n".join(html_lines)

    def choose_file(self):
        file_path = filedialog.askopenfilename(
            title="Choose an image",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.bmp *.gif *.tiff *.webp"),
                ("All files", "*.*")
            ]
        )
        if file_path:
            try:
                width = self.width_var.get()

                if self.color_var.get():
                    ascii_art_html = self.image_to_ascii_color(file_path, width)
                    self.show_color_output(ascii_art_html, file_path) # Pass file_path for saving
                else:
                    ascii_art_bw = self.image_to_ascii_bw(file_path, width)
                    self.show_bw_output(ascii_art_bw, file_path) # Pass file_path for saving

            except Exception as e:
                messagebox.showerror("Error", f"Failed to convert image:\n{e}")

    def show_bw_output(self, ascii_art, original_file_path):
        """Show black and white ASCII output"""
        output_window = tk.Toplevel(self.root)
        output_window.title("ASCII Art Output")
        output_window.geometry("800x600")

        menubar = tk.Menu(output_window)
        output_window.config(menu=menubar)

        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)

        def save_ascii():
            # Suggest a filename based on original image name
            suggested_filename = os.path.splitext(os.path.basename(original_file_path))[0] + ".txt"
            file_path = filedialog.asksaveasfilename(
                initialfile=suggested_filename,
                defaultextension=".txt",
                filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
            )
            if file_path:
                try:
                    with open(file_path, 'w', encoding='utf-8') as f:
                        f.write(ascii_art)
                    messagebox.showinfo("Success", "ASCII art saved successfully!")
                except Exception as e:
                    messagebox.showerror("Save Error", f"Failed to save file:\n{e}")

        file_menu.add_command(label="Save as...", command=save_ascii)
        file_menu.add_separator()
        file_menu.add_command(label="Close", command=output_window.destroy)

        text_frame = ttk.Frame(output_window)
        text_frame.pack(expand=True, fill='both', padx=5, pady=5)

        text_area = tk.Text( # Use tk.Text for better control over styling with inversion
            text_frame,
            wrap=tk.NONE,
            font=("Courier New", 8), # Courier New is often more monospaced
            bg="white" if not self.invert_var.get() else "black",
            fg="black" if not self.invert_var.get() else "white",
            insertbackground="black" if not self.invert_var.get() else "white" # Cursor color
        )
        text_area.pack(expand=True, fill='both')
        text_area.insert(tk.END, ascii_art)
        text_area.config(state=tk.DISABLED) # Make it read-only

        h_scrollbar = ttk.Scrollbar(text_frame, orient=tk.HORIZONTAL, command=text_area.xview)
        h_scrollbar.pack(side=tk.BOTTOM, fill=tk.X)
        text_area.config(xscrollcommand=h_scrollbar.set)

    def show_color_output(self, html_content, original_file_path):
        """Show colored ASCII output in a web view or text widget"""
        output_window = tk.Toplevel(self.root)
        output_window.title("Colored ASCII Art Output")
        output_window.geometry("800x600")

        # --- Attempt to use tkinterweb ---
        try:
            from tkinterweb import HtmlFrame
            frame = HtmlFrame(output_window)
            frame.load_html(html_content)
            frame.pack(expand=True, fill='both')

            # Add save as HTML option for tkinterweb window too
            menubar = tk.Menu(output_window)
            output_window.config(menu=menubar)
            file_menu = tk.Menu(menubar, tearoff=0)
            menubar.add_cascade(label="File", menu=file_menu)

            def save_html_direct():
                suggested_filename = os.path.splitext(os.path.basename(original_file_path))[0] + ".html"
                file_path = filedialog.asksaveasfilename(
                    initialfile=suggested_filename,
                    defaultextension=".html",
                    filetypes=[("HTML files", "*.html"), ("All files", "*.*")]
                )
                if file_path:
                    try:
                        with open(file_path, 'w', encoding='utf-8') as f:
                            f.write(html_content)
                        messagebox.showinfo("Success", "Colored ASCII art saved as HTML!")
                    except Exception as e:
                        messagebox.showerror("Save Error", f"Failed to save HTML file:\n{e}")

            file_menu.add_command(label="Save as HTML...", command=save_html_direct)
            file_menu.add_separator()
            file_menu.add_command(label="Close", command=output_window.destroy)

        except ImportError:
            # --- Fallback if tkinterweb is not installed ---
            msg_frame = ttk.Frame(output_window, padding="20")
            msg_frame.pack(expand=True)

            ttk.Label(msg_frame, text="Colored ASCII Art Generated!",
                     font=("Arial", 14, "bold")).pack(pady=10)
            ttk.Label(msg_frame,
                     text="Install 'tkinterweb' for direct viewing.\n"
                          "Otherwise, save as HTML and open in a web browser.",
                     justify=tk.CENTER).pack(pady=10)

            # Save HTML function for fallback
            def save_html_fallback():
                suggested_filename = os.path.splitext(os.path.basename(original_file_path))[0] + ".html"
                file_path = filedialog.asksaveasfilename(
                    initialfile=suggested_filename,
                    defaultextension=".html",
                    filetypes=[("HTML files", "*.html"), ("All files", "*.*")]
                )
                if file_path:
                    try:
                        with open(file_path, 'w', encoding='utf-8') as f:
                            f.write(html_content)
                        messagebox.showinfo("Success", "Colored ASCII art saved as HTML!")

                        # Attempt PNG conversion if imgkit is available
                        try:
                            import imgkit
                            # Create a temporary HTML file to pass to imgkit if needed, or better,
                            # directly pass string content if imgkit supports it (it doesn't directly).
                            # For simplicity, let's save and then convert.
                            temp_html_path = file_path # Use the saved file directly
                            png_filename = os.path.splitext(file_path)[0] + ".png"

                            # Check if wkhtmltoimage is installed
                            # A basic check (not foolproof, but better than nothing)
                            try:
                                # Try to call a simple command to check if wkhtmltoimage is in PATH
                                # This might still fail if wkhtmltoimage is not in PATH but installed elsewhere
                                # A more robust check would involve finding the executable directly.
                                import subprocess
                                subprocess.run(['wkhtmltoimage', '--version'], check=True, capture_output=True)
                                
                                imgkit.from_file(temp_html_path, png_filename)
                                messagebox.showinfo("PNG Saved",
                                                    f"HTML saved. PNG version also created:\n{png_filename}")
                            except FileNotFoundError:
                                messagebox.showwarning("PNG Conversion Warning",
                                                     "wkhtmltoimage not found. PNG conversion failed.\n"
                                                     "Please install wkhtmltoimage and add it to your system's PATH to enable PNG conversion.\n"
                                                     f"HTML saved at: {file_path}")
                            except Exception as e_imgkit:
                                messagebox.showwarning("PNG Conversion Failed",
                                                        f"HTML saved, but PNG conversion failed:\n{e_imgkit}\n"
                                                        "Ensure wkhtmltoimage is installed and in your PATH.")

                        except ImportError:
                            messagebox.showinfo("Info", "Install 'imgkit' and 'wkhtmltoimage' to convert HTML to PNG.")
                        except Exception as e: # Catch other potential errors during conversion setup
                            messagebox.showwarning("PNG Conversion Error", f"An unexpected error occurred during PNG conversion setup:\n{e}")


                    except Exception as e:
                        messagebox.showerror("Save Error", f"Failed to save HTML file:\n{e}")

            # Add buttons to the fallback window
            save_button_frame = ttk.Frame(msg_frame)
            save_button_frame.pack(pady=10)
            ttk.Button(save_button_frame, text="Save as HTML", command=save_html_fallback).pack(side=tk.LEFT, padx=5)
            ttk.Button(msg_frame, text="Close", command=output_window.destroy).pack(pady=10)


if __name__ == "__main__":
    root = tk.Tk()
    app = ASCIIArtGenerator(root)
    root.mainloop()