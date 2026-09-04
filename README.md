# Courier Parcel Service Application
This is a Python program that is designed for nationwide courier logistics to classify parcel weights and calculate shipping fees accurately. 

* **Key Features:**
* **Dynamic Weight Classification:** Categorizes packages into 'Small', 'Medium', or 'Large' tiers based on input weight. 
* **Input Validation & Error Handling:** Uses `try-except` blocks and positive-value checks to prevent runtime crashes from non-numeric or invalid inputs.
* **Formatted Output:** Displays clean order summaries formatted with standard currency formatting (`R0.00`).
* **Logic Protection:** Normalizes casing and whitespace (`.strip().capitalize()`) for string matching resilience.

---

## 🛠️ Built With

* **Language:** Python 3.x
* **Paradigm:** Functional Programming & Defensive Design

---

## 🚀 Usage Instructions

### Prerequisites
Ensure you have Python installed on your local machine:
```bash
python --version
```

### Running the Program

1. Clone the repository:
   ```bash
   git clone [https://github.com/Eude06/parcel-service.git](https://github.com/Eude06/parcel-service.git)
   ```

   ---

## 📋 Example Terminal Output

```text
Enter parcel weight in kg (e.g., 2.5): 3.5

--- Order Summary ---
Parcel Type: Medium
Shipping Cost: R80.00