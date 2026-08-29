# E-Library Dashboard

A Python-based dashboard for analyzing library transaction data with interactive visualizations and reporting capabilities.

## Features

- 📊 **Data Loading & Validation**: Loads and validates CSV data with error handling
- 📈 **Statistical Analysis**: Calculates key metrics like most borrowed books, average duration, and busiest days
- 🔍 **Data Filtering**: Filter transactions by genre, date range, and borrowing duration
- 📊 **Visualizations**: 
  - Top 10 most borrowed books (bar chart)
  - Monthly borrowing trends (line chart)
  - Genre distribution (pie chart)
  - Borrowing activity heatmap by day and month
- 📋 **Report Generation**: Formatted reports with all key insights

## Requirements

- Python 3.7+
- Required packages:
  - pandas
  - numpy
  - matplotlib
  - seaborn

## Installation

1. Clone or download the project
2. Install required packages:
```bash
pip install pandas numpy matplotlib seaborn
```

## Data Format

The dashboard expects a CSV file named `library_transactions.csv` with the following columns:
- `Transaction ID`
- `Date` (YYYY-MM-DD format)
- `User ID`
- `Book Title`
- `Genre`
- `Borrowing Duration (Days)`

Example data structure:
```
Transaction ID,Date,User ID,Book Title,Genre,Borrowing Duration (Days)
T0001,2025-10-16,U015,A Thousand Small Sorrows,Fiction,10
T0002,2024-08-16,U018,The Curious Fox,Children,5
```

## Running the Dashboard

Execute the main script:
```bash
python library_dashboard.py
```

## Menu Options and Example Inputs

### 1. Load Data
```
1
```
**Purpose**: Loads data from the CSV file
**Example**: Select option 1 to load the data

### 2. View Statistics
```
2
```
**Purpose**: Shows key statistics
**Output**:
```
{
    'Most Borrowed Book': 'Letters to You',
    'Average Borrowing Duration (Days)': 13.44,
    'Busiest Day': 'Wednesday'
}
```

### 3. Filter Transactions
```
3
Fiction
2024-01-01
2024-12-31
10
30
```
**Purpose**: Filter transactions by various criteria
**Inputs**:
- Genre (optional): e.g., "Fiction", "Romance", "Science Fiction"
- Start Date (optional): YYYY-MM-DD format
- End Date (optional): YYYY-MM-DD format
- Min Duration (optional): Minimum borrowing days
- Max Duration (optional): Maximum borrowing days

**Example with just genre**:
```
3
Romance
```

### 4. Generate Report
```
4
```
**Purpose**: Generates a formatted report
**Output**:
```
==================================================
e-library data insights
==================================================
Most Borrowed Book: Letters to You
Average Borrowing Duration (Days): 13.44
Busiest Day: Wednesday
==================================================
```

### 5. Top 10 Books Chart
```
5
```
**Purpose**: Shows a bar chart of the top 10 most borrowed books

### 6. Monthly Trends
```
6
```
**Purpose**: Shows a line chart of borrowing activity over time

### 7. Genre Distribution
```
7
```
**Purpose**: Shows a pie chart of book genre distribution

### 8. Borrowing Heatmap
```
8
```
**Purpose**: Shows a heatmap of borrowing activity by day and month

### 9. Exit
```
9
```
**Purpose**: Exits the dashboard

## Complete Example Session

```
1
2
3
Fiction
4
5
6
7
8
9
```

This sequence will:
1. Load the data
2. Show statistics
3. Filter by Fiction genre
4. Generate a report
5. Show top 10 books chart
6. Show monthly trends
7. Show genre distribution
8. Show heatmap
9. Exit

## Available Genres

- Fiction
- Children
- Self-Help
- Romance
- Science Fiction
- Non-Fiction
- Biography
- Horror
- Mystery
- History
- Poetry

## Testing the Dashboard

### Test 1: Basic Data Loading
```bash
python -c "
from library_dashboard import LibraryDashboard
import os
dashboard = LibraryDashboard('library_transactions.csv')
dashboard.load_data()
print('Data loaded successfully')
print(f'Shape: {dashboard.data.shape}')
"
```

### Test 2: Statistics Calculation
```bash
python -c "
from library_dashboard import LibraryDashboard
dashboard = LibraryDashboard('library_transactions.csv')
dashboard.load_data()
stats = dashboard.calculate_statistics()
print('Statistics:', stats)
"
```

### Test 3: Genre Filtering
```bash
python -c "
from library_dashboard import LibraryDashboard
dashboard = LibraryDashboard('library_transactions.csv')
dashboard.load_data()
result = dashboard.filter_transactions(genre='Fiction')
print(f'Fiction transactions: {len(result)} rows')
"
```

### Test 4: All Methods Test
```bash
python -c "
from library_dashboard import LibraryDashboard
dashboard = LibraryDashboard('library_transactions.csv')
dashboard.load_data()
print('Testing all methods...')
dashboard.calculate_statistics()
dashboard.filter_transactions(genre='Romance')
dashboard.generate_report()
print('All methods tested successfully')
"
```

## Error Handling

The dashboard includes comprehensive error handling for:
- Missing CSV files
- Invalid column names
- Date parsing errors
- Missing or invalid data values
- Plotting errors

## Troubleshooting

1. **"File not found" error**: Ensure `library_transactions.csv` is in the same directory
2. **"Missing required column" error**: Check CSV headers match expected names
3. **Date format errors**: Ensure dates are in YYYY-MM-DD format
4. **Plotting issues**: The dashboard uses a non-interactive backend to avoid display errors

## Sample Output Examples

### Statistics Output:
```
{
    'Most Borrowed Book': 'Letters to You',
    'Average Borrowing Duration (Days)': 13.44,
    'Busiest Day': 'Wednesday'
}
```

### Filtered Data Output:
```
   Transaction ID       Date User ID  ... Borrowing Duration (Days)    Month  Day
0          T0001 2025-10-16    U015  ...                        10  2025-10    3
1          T0003 2025-08-27    U055  ...                         5  2025-08    2
2          T0006 2025-08-26    U036  ...                        21  2025-08    1
```

### Report Output:
```
==================================================
e-library data insights
==================================================
Most Borrowed Book: Letters to You
Average Borrowing Duration (Days): 13.44
Busiest Day: Wednesday
==================================================
```

## License

This project is for educational purposes.