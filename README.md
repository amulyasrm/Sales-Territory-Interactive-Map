# Sales Territory Interactive Map

## Project Overview
This project involves designing an interactive map to visualize sales performance across geographic territories. The dashboard allows users to analyze sales data by region, view performance tiers, and drill down into specific metrics like Total Sales and Growth Percentage.

## Technologies
- **Tableau** (Target Visualization Tool)
- **MySQL** (Data Source)

## Deliverables
1.  **Data Source**:
    - `data/sales_data.csv`: A generated dataset containing sales records with latitude, longitude, and performance metrics.
    - `data/schema.sql`: SQL script to create the table structure in your MySQL database.

2.  **Dashboard Design**:
    - `dashboard_map_view`: A high-fidelity mockup of the proposed dashboard design (see Artifacts).

## Setup Instructions

### 1. Database Setup
To set up the MySQL database:
1.  Use the `data/schema.sql` file to create the `sales_territories` table.
2.  Import the `data/sales_data.csv` file into the table using the `LOAD DATA INFILE` command or your database client's import wizard.

### 2. Tableau Connection
1.  Open Tableau Desktop.
2.  Connect to **MySQL**.
3.  Enter your server details.
4.  Select the `sales_territories` table.
5.  Go to **Sheet 1**.
6.  Drag `Longitude` to Columns and `Latitude` to Rows.
7.  Drag `Region Name` to Detail.
8.  Drag `Performance Tier` (calculated field based on Sales Amount) to Color.
9.  Add `Total Sales` and `Growth Percentage` to Tooltip.

## Design Specifications

### Visuals
- **Map Layer**: Dark mode map for high contrast.
- **Color Palette**:
    - **High Performance**: Green (#00C853)
    - **Medium Performance**: Yellow (#FFAB00)
    - **Low Performance**: Red (#D50000)

### Interactivity
- **Filters**: Date Range, Region, Performance Tier.
- **Tooltips**: Hover over a region to see:
    - Region Name
    - Total Sales ($)
    - Growth (%)
