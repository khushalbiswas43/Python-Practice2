import tkinter as tk
from tkinter import filedialog, messagebox
from pypdf import PdfWriter


class PdfMergerApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("PDF Merger")
        self.geometry("520x420")
        self.resizable(False, False)

        self.pdf_list = []
        self._build_ui()

    def _build_ui(self):
        frame = tk.Frame(self, padx=12, pady=12)
        frame.pack(fill="both", expand=True)

        label = tk.Label(frame, text="Selected PDF files:", font=(None, 11, "bold"))
        label.pack(anchor="w")

        self.listbox = tk.Listbox(frame, height=12, selectmode="extended", activestyle="none")
        self.listbox.pack(fill="both", expand=True, pady=(4, 0))

        button_frame = tk.Frame(frame)
        button_frame.pack(fill="x", pady=10)

        add_button = tk.Button(button_frame, text="Add PDFs", width=12, command=self.add_pdfs)
        add_button.pack(side="left", padx=(0, 6))

        remove_button = tk.Button(button_frame, text="Remove Selected", width=14, command=self.remove_selected)
        remove_button.pack(side="left", padx=(0, 6))

        clear_button = tk.Button(button_frame, text="Clear List", width=10, command=self.clear_list)
        clear_button.pack(side="left", padx=(0, 6))

        merge_button = tk.Button(frame, text="Merge to PDF", bg="#4caf50", fg="white", font=(None, 10, "bold"), command=self.merge_pdfs)
        merge_button.pack(fill="x", pady=(6, 0))

        self.status_label = tk.Label(frame, text="Choose PDF files to merge.", anchor="w", fg="#333333")
        self.status_label.pack(fill="x", pady=(10, 0))

    def add_pdfs(self):
        files = filedialog.askopenfilenames(
            title="Select PDF files",
            filetypes=[("PDF files", "*.pdf")],
            defaultextension=".pdf"
        )
        if not files:
            return

        for file_path in files:
            if file_path not in self.pdf_list:
                self.pdf_list.append(file_path)
                self.listbox.insert("end", file_path)

        self.status_label.config(text=f"{len(self.pdf_list)} file(s) selected.")

    def remove_selected(self):
        selected_indexes = list(self.listbox.curselection())
        if not selected_indexes:
            messagebox.showinfo("Remove PDF", "Please select one or more files to remove.")
            return

        for index in reversed(selected_indexes):
            self.listbox.delete(index)
            self.pdf_list.pop(index)

        self.status_label.config(text=f"{len(self.pdf_list)} file(s) remaining.")

    def clear_list(self):
        self.pdf_list.clear()
        self.listbox.delete(0, "end")
        self.status_label.config(text="List cleared. Add PDF files to merge.")

    def merge_pdfs(self):
        if not self.pdf_list:
            messagebox.showwarning("No PDFs", "No PDF files selected. Please add at least one PDF.")
            return

        output_path = filedialog.asksaveasfilename(
            title="Save merged PDF as",
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf")],
            initialfile="merged.pdf"
        )
        if not output_path:
            return

        try:
            writer = PdfWriter()
            for pdf_path in self.pdf_list:
                writer.append(pdf_path)

            with open(output_path, "wb") as output_file:
                writer.write(output_file)

            messagebox.showinfo("Merge Complete", f"Merged PDF created:\n{output_path}")
            self.status_label.config(text=f"Successfully wrote {output_path}")
        except Exception as exc:
            messagebox.showerror("Merge Failed", f"An error occurred while merging PDFs:\n{exc}")
            self.status_label.config(text="Failed to merge PDFs.")


if __name__ == "__main__":
    app = PdfMergerApp()
    app.mainloop()