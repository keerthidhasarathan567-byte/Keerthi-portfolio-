# Student Expense Tracker

A simple, polished web app that helps students track their daily spending — bus passes, canteen lunches, notebooks, recharges, and everything in between. See your total spending, this month's total, and a category-wise breakdown at a glance.

**Live demo:** _(add Vercel link here)_

## Features

- **Add expenses** with a title, amount (₹), category, and date
- **9 student-friendly categories** — Food, Transport, Books & Study, Hostel & Rent, Mobile & Internet, Shopping, Entertainment, Health, and Other
- **Summary cards** — total spent, this month's total, and number of entries
- **Category-wise summary** with a bar chart showing how much (and what percentage) goes to each category
- **Filter** the expense list by category, with a running total for the selected filter
- **Delete** any expense with one click
- **Persistent storage** — expenses are saved in the browser with `localStorage`, so they are still there when you come back
- **Sample data** on first load so the app is easy to explore right away
- **Indian number formatting** (₹1,250 style) using `toLocaleString("en-IN")`
- **Fully responsive** — works well on phones and desktops
- **Works offline** — a single HTML file with no external libraries or CDNs

## Tech Stack

- **HTML5** — semantic structure
- **CSS3** — custom navy & gold design, CSS variables, Grid/Flexbox layout, media queries
- **JavaScript (vanilla)** — DOM rendering, form validation, `localStorage` persistence, sorting and filtering

No frameworks, no build step — just open `index.html` in a browser.

## How to Run

1. Download or clone this repository.
2. Open `index.html` in any modern browser.

That's it. To start fresh, clear the site's local storage in your browser settings.

## Project Structure

```
expense-tracker/
├── index.html   # The complete app (HTML + CSS + JavaScript in one file)
└── README.md
```

## Future Improvements

- Monthly budget limit with a warning when spending crosses it
- Edit an existing expense
- Export expenses to CSV
- Charts for month-by-month trends

---

Built by **Keerthika D** · B.Tech AI & Data Science student · Aspiring Data Engineer


**Live demo:** https://keerthika-expense-tracker.vercel.app
