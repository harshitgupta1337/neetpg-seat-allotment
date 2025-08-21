#tables = camelot.read_pdf(filepath, pages="2-end", strip_text='\n'
)
#tables = camelot.read_pdf(, pages="all")

# Check how many tables it found
print("Total tables extracted:", len(tables))

# Export each table to CSV
for i, table in enumerate(tables):
    table.to_csv(f"tables/table_{i}.csv")
