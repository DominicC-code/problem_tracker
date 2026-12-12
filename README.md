# Mistake Tracker

A small Flask web app for logging the math and coding problems I get wrong, and seeing why I keep missing them.

I built it as a learning project to practice Flask routes, HTML templates, forms, and saving data to a file.

## What it does

- **Log a problem:** enter a problem name, a topic, how many minutes you spent, and the reason you missed it (didn't know how, rushed, or misread).
- **Saves your entries** to a local `problems.json` file, so they are still there after you restart the app.
- **Stats page:** shows how many problems fell into each reason, plus your total minutes spent.

## Built with

- Python 3
- Flask (routes, forms, Jinja templates with a shared `base.html`)
- HTML and CSS
- JSON file for storage

## How to run it

1. Install Flask:
   ```
   pip install flask
   ```
2. From the project folder, run:
   ```
   python main.py
   ```
3. Open http://127.0.0.1:5000 in your browser.

The first time you log a problem, `problems.json` is created automatically.

## Project structure

```
main.py              Flask app: routes, loading and saving data, stats counting
templates/
    base.html        Shared header, navigation bar, and stylesheet link
    index.html       Home page
    log_problem.html Form for logging a problem
    stats.html       Stats page
static/
    style.css        Styling
```

## Limitations

This is a simple personal project, not a finished product.

- Meant to run locally for one person. There are no accounts or logins.
- Data is stored in a single JSON file. If that file gets corrupted or edited incorrectly, the app will error until you delete it.
- You can't edit or delete entries yet.
- Input checking is basic (the browser's form validation only).
- It runs in Flask's debug mode, which is fine for local use but should not be used on a public server.
- No automated tests.

## Ideas for later

- Show which mistake reason is the most common
- Edit and delete entries
- Track topics and time per problem over time
