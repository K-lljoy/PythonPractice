import tkinter as tk
from tkinter import filedialog, messagebox
from playwright.sync_ami import sync_playwright
from bs4 import BeautifulSoup

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def scrape_to_pdf():
    url = url_entry.get().strip()
    filename = file_entry.get().strip()

    if not url:
        messagebox.showerror("Error", "Please enter a URL")
        return
    
    if not filename:
        filename = "scraped_output.pdf"

    if not filename.endswith(".pdf"):
        filename += ".pdf"

    save_path = filedialog.asksaveasfilename(
        defaultextension=".pdf"
        initialfile = filename,
        filetypes = [("PDF File", "*.pdf")]
    )

    if not save_path:
        return
    
    try:
        status_label.config(text="Loading page...")

        #Load JS-Rendered Page
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()

            page.goto(url, timeout=60000)
            page.wait_for_load_state("networkidle")

            html = page.content()
            title = page.title()

            browser.close()

        status_label.config(text="Extracting text...")

        soup = BeautifulSoup(html, "html.parser")

        # Remove junk
        for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
            tag.decompose()

        text = soup.get_text(separator="\n")
        text = "\n".join(line.strip() for line in text.splitlines() if line.strip())

        status_label.config(text="Creating PDF...")

        # Create PDF
        doc = SimpleDocTemplate(save_path)
        styles = getSampleStyleSheet()

        content = []

        # Title
        content.append(Paragraph(f"<b>{title}</b>", styles["Title"]))
        content.append(Spacer(1, 12))

        # Body text
        for line in text.split("\n"):
            content.append(Paragraph(line, styles["Normal"]))
            content.append(Spacer(1, 8))

        doc.build(content)

        status_label.config(text="Done!")
        messagebox.showinfo("Success", f"Saved to:\n{save_path}")

    except Exception as e:
        status_label.config(text="Error")
        messagebox.showerror("Error", str(e))


# GUI Setup
root = tk.Tk()
root.title("Website to PDF Scraper")
root.geometry("500x300")

tk.Label(root, text="Enter URL:").pack(pady=5)
url_entry = tk.Entry(root, width=60)
url_entry.pack(pady=5)

tk.Label(root, text="File Name:").pack(pady=5)
file_entry = tk.Entry(root, width=40)
file_entry.pack(pady=5)
file_entry.insert(0, "scraped_output.pdf")

scrape_btn = tk.Button(root, text="Scrape to PDF", command=scrape_to_pdf)
scrape_btn.pack(pady=20)

status_label = tk.Label(root, text="Idle", fg="blue")
status_label.pack(pady=10)

root.mainloop()