#!/bin/bash
# Start the dashboard with auto-update

echo "🚀 Starting Supply Chain Dashboard..."
echo ""

# Kill any existing processes
pkill -f "python3 -m http.server 8000" 2>/dev/null
pkill -f "watch_excel.py" 2>/dev/null

# Start web server in background
echo "Starting web server on port 8000..."
python3 -m http.server 8000 > /dev/null 2>&1 &
WEB_PID=$!

# Wait a moment for web server to start
sleep 1

# Start file watcher in background
echo "Starting Excel file watcher..."
python3 watch_excel.py &
WATCH_PID=$!

# Open browser
echo "Opening dashboard in browser..."
open http://localhost:8000/supply_chain_dashboard.html

echo ""
echo "✓ Dashboard is running!"
echo "  URL: http://localhost:8000/supply_chain_dashboard.html"
echo "  Watching: Supply_Chain_Dashboard_Data.xlsx"
echo ""
echo "The dashboard will auto-update when you save changes to the Excel file."
echo "Press Ctrl+C to stop..."
echo ""

# Wait for Ctrl+C
trap "echo ''; echo 'Stopping...'; kill $WEB_PID $WATCH_PID 2>/dev/null; exit" INT

# Keep script running
wait
