# CSV Data Analyzer

A polished, single-file web app that analyzes CSV data right in the browser — no installation, no server, and no data ever leaves your device.

**Built by Keerthika D** · B.Tech AI & Data Science student · Aspiring Data Engineer

## Features

- **Paste CSV text** directly into the page, or **upload a `.csv` file** from your device
- **Load sample data** button with a ready-made student marks dataset (Maths, Science, English, Computer) so you can try it instantly
- **Summary cards** — total rows, columns, numeric columns, and total cells
- **Table preview** — the first 20 rows in a clean, readable table (numeric columns right-aligned)
- **Numeric column statistics** — for every numeric column: count, sum, average, minimum, and maximum
- **Bar chart of averages** — a visual comparison of each numeric column's average, built with pure CSS
- **Smart CSV parsing** — supports quoted fields containing commas and line breaks, escaped quotes, CRLF line endings, and ignores blank rows
- **Clear button** to reset everything and start over
- **Mobile responsive** navy-and-gold professional design that works on phones and desktops

## How to use

1. Open `index.html` in any modern web browser.
2. Paste CSV data (first row = column names), upload a `.csv` file, or click **Load sample data**.
3. Click **Analyze Data** and scroll through the summary, preview, statistics, and chart.

## Tech used

- **HTML** — page structure and semantic sections
- **CSS** — navy/gold theme, cards, responsive grid layout, and the CSS bar chart
- **JavaScript** — CSV parser, numeric-column detection, statistics calculation (count, sum, average, min, max), and DOM rendering
- **Data analysis** — descriptive statistics computed client-side from the parsed dataset

Everything is contained in one `index.html` file with no external libraries or CDNs, so it can be hosted anywhere (for example GitHub Pages or Vercel) or simply opened locally.


**Live demo:** https://keerthika-csv-analyzer.vercel.app
