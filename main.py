import camelot

# Extract all tables from a PDF
filepath = "test.pdf"
pages = 9
#filepath = "NEET_PG_SeatAllotment.pdf"
#pages = 1732

start_page = 2
for page in range(start_page, pages+1):
    print(f"Processing page {page}/{pages}")
    tables = camelot.read_pdf(filepath, pages=str(page), strip_text='\n')
    assert len(tables) == 1
    table = tables[0]
    table.to_csv(f"tables/table_{page}.csv")

#tables = camelot.read_pdf(filepath, pages="2-end", strip_text='\n')
#tables = camelot.read_pdf(, pages="all")

# Check how many tables it found
print("Total tables extracted:", len(tables))

# Export each table to CSV
for i, table in enumerate(tables):
    table.to_csv(f"tables/table_{i}.csv")
