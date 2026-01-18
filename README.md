# Supply Chain Dashboard

An interactive, real-time supply chain operations dashboard built with HTML, Tailwind CSS, and Chart.js. The dashboard automatically updates when Excel data is modified.

## Features

- **Real-time KPI Monitoring**: Track on-time delivery, fill rate, inventory turns, and logistics costs
- **Interactive Visualizations**: Charts and graphs powered by Chart.js
- **Multiple Views**: Overview, Inventory, Logistics, Suppliers, and Orders tabs
- **Auto-Refresh**: Dashboard updates automatically when Excel file is saved
- **Modern UI**: Clean, professional interface with Tailwind CSS

## Quick Start

1. **Install Python dependencies**:
   ```bash
   pip3 install openpyxl watchdog
   ```

2. **Start the dashboard**:
   ```bash
   ./start_dashboard.sh
   ```

   This will:
   - Start a local web server on port 8000
   - Launch the file watcher to monitor Excel changes
   - Open the dashboard in your browser

3. **Edit your data**: Make changes to `Supply_Chain_Dashboard_Data.xlsx` and save. The dashboard will auto-update within 30 seconds.

## Manual Commands

**Update data manually**:
```bash
python3 update_dashboard.py
```

**Stop all services**:
```bash
pkill -f "http.server 8000"
pkill -f "watch_excel.py"
```

**Monitor file watcher**:
```bash
tail -f watcher.log
```

## Files

- `supply_chain_dashboard.html` - Main dashboard HTML file
- `Supply_Chain_Dashboard_Data.xlsx` - Excel data source
- `dashboard_data.json` - Auto-generated JSON data
- `watch_excel.py` - File watcher that monitors Excel changes
- `update_dashboard.py` - Manual data conversion script
- `start_dashboard.sh` - Startup script for all services

## Excel Data Structure

The dashboard expects the following sheets in your Excel file:
- **KPI_Monthly_Summary**: Monthly performance metrics
- **Inventory_Regional**: Regional inventory levels and distribution centers
- **Logistics_Performance**: Carrier performance and transit times
- **Supplier_Performance**: Supplier metrics, lead times, and risk levels
- **Order_Fulfillment**: Order details and fulfillment status

## Technologies

- HTML5 & JavaScript
- [Tailwind CSS](https://tailwindcss.com/) - Styling
- [Chart.js](https://www.chartjs.org/) - Data visualization
- [Font Awesome](https://fontawesome.com/) - Icons
- Python - Data processing and file watching

## License

MIT
