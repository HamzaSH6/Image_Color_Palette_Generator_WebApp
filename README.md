## 🎨 Image Colour Palette Generator

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Flask](https://img.shields.io/badge/Flask-Web%20App-green)
![NumPy](https://img.shields.io/badge/NumPy-Array%20Processing-blue)
![Pillow](https://img.shields.io/badge/Pillow-Image%20Processing-orange)
![Tailwind CSS](https://img.shields.io/badge/Tailwind%20CSS-UI-06B6D4)

An **Image Colour Palette Generator web application** that lets users upload an image and automatically extract its **top 10 dominant
colours**.

---

### 🖌️ Features:

- Upload image in a Simple modern web interface
- Extract the **top 10 most frequent colours** from the uploaded image
- Convert RGB pixel values into **hex colour codes**
- Display each colour in a modern table with its:
    - colour preview box
    - hex code
    - appearance count
    - percentage of appearance
- Click any hex code to **instantly copy it**
- Clean and responsive UI built with Tailwind CSS
- Error Handling and Flash Success/Error Messages

---

### ⚙️ Tech Stack / Libraries:

- **Python**: Backend
- **Flask**: Backend web framework
- **NumPy**: Pixel array processing and colour frequency analysis
- **Pillow (PIL)**: Image loading and RGB conversion
- **Tailwind CSS**: Frontend CSS
- **JavaScript**: Copy to clipboard functionality

---

### 📌 Example Screenshots:

#### Index Page:

<img src="screenshots/index_image.png" width="550">

#### Output Example:

<img src="screenshots/output_image.png" width="550">

---

### 🚀 How to Run:

```text
pip install -r requirements.txt
python main.py
```