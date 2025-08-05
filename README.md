# SpeedCam CSV data to a gpx POI converter

This Python script reads SpeedCam data from a CSV file and generates a GPX POI (Points of Interest) file using a Jinja2 template.

---

## Key Features

- **Command-line CSV input:** The script accepts the path to a CSV file as a required command-line argument using `argparse`.
- **CSV parsing:** It reads the CSV file using Python’s `csv.DictReader`, converting each row into a dictionary keyed by the CSV headers.
- **Jinja2 templating:** The script loads a Jinja2 template file named `PersonalPOIs.j2` from the current directory.
- **GPX file generation:** It renders the template with the CSV data and writes the output to a file named `PersonalPOIs.gpx`.
- **Simple and reusable:** The script separates data input, template rendering, and output writing cleanly for easy customization.

---

## How It Works

1. **Argument parsing:** The script uses `argparse` to get the CSV filename from the command line.
2. **Reading CSV:** It opens the CSV file and reads all rows into a list of dictionaries.
3. **Loading template:** The Jinja2 environment loads the `PersonalPOIs.j2` template from the current directory.
4. **Rendering:** The template is rendered with the CSV data passed as the variable `rows`.
5. **Writing output:** The rendered GPX content is saved to `PersonalPOIs.gpx` with Unix-style newlines.

---

## Usage Example

```powershell
 uv run .\main.py .\SpeedCamOnline.ru_2025-07-31_Radardroid_Rus.txt
```

- Replace `SpeedCamOnline.ru_2025-07-31_Radardroid_Rus.txt` with your actual CSV file path.
- Ensure `PersonalPOIs.j2` template is in the same directory as the script.

---

## Template Expectations

The `PersonalPOIs.j2` template should be designed to generate valid GPX XML content using the data fields from the CSV, such as `X`, `Y`, `NAME`, `TYPE`, `SPEED`, `DirType`, and `Direction`.

---

This script provides a straightforward way to convert CSV SpeedCam data into a GPX POI file using flexible templating with Jinja2. Let me know if you want help creating or customizing the Jinja2 template!
