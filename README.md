#  Enhanced ASCII Art Generator

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)](https://www.python.org/) 
![License](https://img.shields.io/badge/License-MIT-green) 
![Topics](https://img.shields.io/badge/Tags-ascii--art%2C%20tkinter%2C%20pillow%2C%20image--processing%2C%20color--ascii-orange)

Transform your images into stunning **black-and-white** or **colorful ASCII art** using a modern Tkinter GUI.  
This project supports **brightness & contrast adjustment**, multiple **character sets**, and even **HTML-to-PNG conversion** for colorful outputs.

---

##  Features
- 🖼 **Image to ASCII**: Convert images into ASCII art with detailed, simple, or block ramps.  
- 🌈 **Color Mode**: Generate colorful ASCII art in HTML format.  
- 🔧 **Custom Settings**: Adjust **width**, **brightness**, and **contrast** for perfect results.  
- ⚫ **Invert Option**: Switch character ramps for dark backgrounds.  
- 💾 **Export Options**:  
  - Save black-and-white ASCII as `.txt`.  
  - Save colorful ASCII as `.html`.  
  - Auto-convert colorful ASCII to `.png` (requires `imgkit` + `wkhtmltoimage`).  
-  **User-Friendly GUI**: Simple drag-and-click workflow with live output windows.

---

## 🛠 Installation
1. **Clone the Repository**  
   ```bash
   git clone https://github.com/YourUsername/ascii-art-generator.git
   cd ascii-art-generator
   ```
2. **Install Dependencies**  
   ```bash
   pip install pillow imgkit tkinterweb
   ```
3. **Install wkhtmltopdf/wkhtmltoimage**  
   - **Linux**:  
     ```bash
     sudo apt-get install wkhtmltopdf
     ```  
   - **Windows / macOS**: [Download wkhtmltopdf](https://wkhtmltopdf.org/downloads.html) and add it to your PATH.

---

## ▶ Usage
1. Run the application:  
   ```bash
   python ascii_gui.py
   ```
2. Adjust settings (width, brightness, contrast, etc.).  
3. Click **Choose Image**, select your file, and view ASCII art in a new window.  
4. Save your results as `.txt`, `.html`, or `.png`.  

---

##  Screenshots  
*(Add your screenshots here — e.g., GUI preview and ASCII output samples)*

---

##  Dependencies
- [Python 3.8+](https://www.python.org/)  
- [Pillow](https://pillow.readthedocs.io/)  
- [Tkinter (built-in with Python)](https://docs.python.org/3/library/tkinter.html)  
- [tkinterweb (optional for color preview)](https://pypi.org/project/tkinterweb/)  
- [imgkit (optional for PNG export)](https://pypi.org/project/imgkit/)  
- [wkhtmltopdf](https://wkhtmltopdf.org/)  

---

##  Author
Created by **Kartik Swami**  
- GitHub: [NotYourBr0](https://github.com/NotYourBr0)  
- Email: ks806425@gmail.com  

---

##  License
This project is licensed under the MIT License – feel free to modify and share.
