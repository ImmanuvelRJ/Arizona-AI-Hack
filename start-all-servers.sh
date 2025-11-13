#!/bin/bash

echo "🚀 Starting CalmSteps - Full System"
echo "===================================="
echo ""

# Check Python
if ! command -v python3 &> /dev/null && ! command -v python &> /dev/null; then
    echo "❌ Python not found"
    exit 1
fi

PYTHON=$(command -v python3 || command -v python)
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "✅ Starting Resume Analyzer (port 5050)..."
$PYTHON "$SCRIPT_DIR/resume_analyzer_backend.py" &
RESUME_PID=$!

sleep 2

echo "✅ Starting Jobs API (port 5051)..."
$PYTHON "$SCRIPT_DIR/jobs_api.py" &
JOBS_PID=$!

sleep 2

echo "✅ Starting Frontend (port 8000)..."
cd "$SCRIPT_DIR"
$PYTHON -m http.server 8000 &
FRONTEND_PID=$!

sleep 1

echo ""
echo "===================================="
echo "✅ All Systems Running!"
echo "===================================="
echo ""
echo "📊 Resume Analyzer: http://localhost:5050"
echo "💼 Jobs API:        http://localhost:5051"
echo "🌐 Frontend:        http://localhost:8000"
echo ""
echo "👉 Open: http://localhost:8000/CalmSteps-Website.html"
echo ""
echo "Press Ctrl+C to stop all servers"
echo ""

cleanup() {
    echo ""
    echo "🛑 Stopping all servers..."
    kill $RESUME_PID $JOBS_PID $FRONTEND_PID 2>/dev/null
    echo "✅ Stopped!"
    exit 0
}

trap cleanup INT TERM
wait
