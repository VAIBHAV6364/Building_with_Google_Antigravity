# Google Cloud Tech Conference Website

This is a 1-day technical conference schedule website built with a Python/Flask backend and an HTML/CSS/JS frontend.

## Features
- **Dynamic Schedule:** Schedule data is fetched from the backend API.
- **Search Filtering:** Filter talks instantly by title, category, or speaker name.
- **Modern UI:** Responsive, modern design with glassmorphism and animated entry effects. Dark mode natively styled.

## Tech Stack
- **Backend:** Python 3, Flask
- **Frontend:** Vanilla HTML, CSS, JavaScript

## File Structure
- `app.py`: The Flask server and API endpoint returning schedule data.
- `templates/index.html`: The main page structure.
- `static/style.css`: All styling, animations, and variables.
- `static/script.js`: Search filtering logic and schedule rendering.

## Setup Instructions

1. Ensure you have Python installed.
2. Open a terminal to this directory (`gcp_conf`).
3. Create a virtual environment:
   ```bash
   python -m venv venv
   ```
4. Activate the virtual environment:
   - **Windows:** `.\venv\Scripts\activate`
   - **Mac/Linux:** `source venv/bin/activate`
5. Install Flask:
   ```bash
   pip install flask
   ```
6. Run the application:
   ```bash
   python app.py
   ```
7. Open a web browser and navigate to `http://127.0.0.1:5000`.

## Modifying Data
To add or alter events, open `app.py` and modify the `schedule_data` Python list. The frontend will automatically reflect all changes without needing a restart of any build tools.

## Development Notes
- If adding new fields, make sure to update `script.js` rendering logic in the `renderSchedule` function.
- The default colors and styles are located at the top of `style.css` under the `:root` variables.
