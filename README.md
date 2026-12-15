# Supplier Delivery Performance Dashboard

Project 26 compares five suppliers using 60 sample purchase orders due between January and March 2025. The aim is to see which suppliers delivered the entire order by its due date.

## Run

Use Python 3.10 or later. No extra packages are needed.

```sh
python analyse.py
python -m unittest test_delivery
```

The script reads the three source CSVs in data/ and writes one row per order to [results.csv](data/results.csv).

## Scoring

On-time rate counts orders with at least one dated receipt by the due date. On-time-in-full (OTIF) counts orders where the quantity received by that date covers the whole order. Both rates use all orders due in the period as their denominator. The score is OTIF percentage. Equal scores share a rank.

## Oracle

In an empty project schema, open sql/run.sql in SQL Developer and use Run Script (F5). The scripts create and load three tables, build two views and return the supplier ranking and partial orders. Run 04_queries.sql alone to repeat the analysis.

## Power BI

Open powerbi/Delivery.pbip in Power BI Desktop and choose Refresh. Keep the adjacent report and model folders together. The model contains a snapshot of results.csv. Filter by due month or supplier and use the bar chart's drill-down control to inspect individual orders. With filters cleared, Arun Paper should rank first. Save as Delivery.pbix for submission.

[Database diagram](docs/schema.png) · [Data checks and findings](docs/notes.md) · [Demo](docs/demo.mp4)
