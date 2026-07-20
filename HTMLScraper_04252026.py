import requests
from bs4 import BeautifulSoup
from readability import Document
from docx import Document as DocxDocument
import tkinter as tk
from tkinter import messagebox

def scrape_to_docx():
    url = url_entry.get().strip()

    if not url:
        messagebox.showerror("Error", "Please enter a URL")
        return

    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers)

        if response.status_code != 200:
            messagebox.showerror("Error", "Failed to fetch page")
            return

        # Extract clean content
        doc = Document(response.text)
        clean_html = doc.summary()

        soup = BeautifulSoup(clean_html, "html.parser")
        text = soup.get_text(separator="\n")

        # Clean up text
        text = "\n".join(line.strip() for line in text.splitlines() if line.strip())

        # Create Word document
        word_doc = DocxDocument()
        word_doc.add_heading(doc.title(), 0)

        for line in text.split("\n"):
            word_doc.add_paragraph(line)

        filename = "scraped_output.docx"
        word_doc.save(filename)

        messagebox.showinfo("Success", f"Saved as {filename}")

    except Exception as e:
        messagebox.showerror("Error", str(e))

# GUI setup
root = tk.Tk()
root.title("Website to Word Scraper")
root.geometry("400x200")

label = tk.Label(root, text="Enter URL:")
label.pack(pady=10)

url_entry = tk.Entry(root, width=50)
url_entry.pack(pady=5)

scrape_button = tk.Button(root, text="Scrape to Word", command=scrape_to_docx)
scrape_button.pack(pady=20)

root.mainloop()