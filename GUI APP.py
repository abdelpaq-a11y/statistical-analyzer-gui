import tkinter as tk
from tkinter import messagebox
from collections import Counter
def calculate_mean(data):
    return sum(data) / len(data)
def calculate_median(data):
    n = len(data)
    mid = n // 2
    return (data[mid - 1] + data[mid]) / 2 if n % 2 == 0 else data[mid]
def calculate_mode(data):
    count = Counter(data)
    max_count = max(count.values())
    if max_count == 1:
        return "No Mode"
    return sorted([k for k, v in count.items() if v == max_count])
def calculate_midrange(data):
    return (min(data) + max(data)) / 2
def calculate_range(data):
    return max(data) - min(data)
def calculate_mad(data, mean):
    return sum(abs(x - mean) for x in data) / len(data)
def calculate_variance(data, mean):
    return sum((x - mean) ** 2 for x in data) / len(data)
def calculate_sample_variance(data, mean):
    return sum((x - mean) ** 2 for x in data) / (len(data) - 1)
def calculate_std_dev(variance):
    return variance ** 0.5
def calculate_sample_std_dev(variance, data):
    return (variance * (len(data) - 1) / len(data)) ** 0.5
def calculate_cv(std_dev, mean):
    return (std_dev / mean) * 100 if mean != 0 else 0
def calculate_pop_cv(std_dev, mean):
    return (std_dev / mean) * 100 if mean != 0 else 0
def calculate_quartiles(data):
    n = len(data)
    def median(sub):
        l = len(sub)
        m = l // 2
        return (sub[m - 1] + sub[m]) / 2 if l % 2 == 0 else sub[m]
    q1 = median(data[:n // 2])
    q3 = median(data[(n + 1) // 2:]) if n % 2 != 0 else median(data[n // 2:])
    return q1, q3
def calculate_iqr(q1, q3):
    return q3 - q1
def calculate_fences(q1, q3, iqr):
    return q1 - 1.5 * iqr, q3 + 1.5 * iqr
def detect_outliers(data, lower, upper):
    return [x for x in data if x < lower or x > upper]
def calculate_skewness(mean, median, std_dev):
    return (3 * (mean - median)) / std_dev if std_dev != 0 else 0
class StatsGUI:
    def __init__(self, master):
        self.master = master
        master.title("Statistical Analyzer")
        master.geometry("1000x500")
        master.configure(bg="#000000")
        self.main_frame = tk.Frame(master, bg="#000000")
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        self.button_frame = tk.Frame(self.main_frame, bg="#000000")
        self.button_frame.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)
        self.buttons = {}
        self.stats = [
            "Mean", "Median", "Mode", "Range", "Mid-Range",
            "Mean Abs. Dev.", "Pop. Variance", "Sample Variance", "Pop. Std Dev.",
            "Sample Std Dev.", "Pop. CV", "Sample CV", "Sort Numbers", 
            "Save Results", "Clear", "Skewness"
        ]
        for stat in self.stats:
            self.buttons[stat] = tk.Button(
                self.button_frame, text=stat,
                command=lambda s=stat: self.show_stat(s),
                bg="#1C1C1C", fg="#FFD700", font=("Arial", 10, "bold"),
                width=18, pady=5
            )
            self.buttons[stat].pack(pady=2)
        self.right_frame = tk.Frame(self.main_frame, bg="#000000")
        self.right_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.label = tk.Label(self.right_frame, text="Enter numbers separated by spaces:", bg="#000000", fg="#00FFFF", font=("Arial", 12))
        self.label.pack(pady=5)
        self.entry = tk.Entry(self.right_frame, width=60, font=("Arial", 12), bg="#1C1C1C", fg="white", insertbackground="white")
        self.entry.pack()
        self.process_button = tk.Button(self.right_frame, text="Process Sample", command=self.process_sample, bg="#008000", fg="white", font=("Arial", 11, "bold"))
        self.process_button.pack(pady=10)
        self.result = tk.Text(self.right_frame, height=10, width=80, state="disabled", bg="#1C1C1C", fg="#00FF7F", font=("Consolas", 12))
        self.result.pack(pady=10)
        self.data = []
    def process_sample(self):
        try:
            self.data = sorted([int(i) for i in self.entry.get().split()])
            self.mean = calculate_mean(self.data)
            self.median = calculate_median(self.data)
            self.mode = calculate_mode(self.data)
            self.midrange = calculate_midrange(self.data)
            self.range = calculate_range(self.data)
            self.mad = calculate_mad(self.data, self.mean)
            self.pop_variance = calculate_variance(self.data, self.mean)
            self.sample_variance = calculate_sample_variance(self.data, self.mean)
            self.pop_std_dev = calculate_std_dev(self.pop_variance)
            self.sample_std_dev = calculate_sample_std_dev(self.sample_variance, self.data)
            self.pop_cv = calculate_pop_cv(self.pop_std_dev, self.mean)
            self.sample_cv = calculate_cv(self.sample_std_dev, self.mean)
            self.q1, self.q3 = calculate_quartiles(self.data)
            self.iqr = calculate_iqr(self.q1, self.q3)
            self.lower, self.upper = calculate_fences(self.q1, self.q3, self.iqr)
            self.outliers = detect_outliers(self.data, self.lower, self.upper)
            self.skewness = calculate_skewness(self.mean, self.median, self.pop_std_dev)
            self.write_result("✅ Sample processed successfully.\nClick any button to show result.")
        except Exception as e:
            messagebox.showerror("❌ Error", f"Invalid input: {e}")
    def write_result(self, text):
        self.result.config(state="normal")
        self.result.delete(1.0, tk.END)
        self.result.insert(tk.END, text)
        self.result.config(state="disabled")
    def show_stat(self, stat):
        if not self.data:
            messagebox.showwarning("⚠️ Warning", "Please process the sample first.")
            return
        values = {
            "Mean": self.mean,
            "Median": self.median,
            "Mode": self.mode,
            "Range": self.range,
            "Mid-Range": self.midrange,
            "Mean Abs. Dev.": self.mad,
            "Pop. Variance": self.pop_variance,
            "Sample Variance": self.sample_variance,
            "Pop. Std Dev.": self.pop_std_dev,
            "Sample Std Dev.": self.sample_std_dev,
            "Pop. CV": f"{self.pop_cv:.2f}%",
            "Sample CV": f"{self.sample_cv:.2f}%",
            "Sort Numbers": self.data,
            "Skewness": self.skewness
        }
        
        self.write_result(f"{stat}: {values[stat]}")
if __name__ == "__main__":
    root = tk.Tk()
    app = StatsGUI(root)
    root.mainloop()
