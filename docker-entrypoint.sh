#!/bin/sh

set -u

RUN_ID="$(date -u +%Y%m%dT%H%M%SZ)-$(cat /proc/sys/kernel/random/uuid | cut -c1-6)"

RUN_DIR="/app/artifacts/runs/${RUN_ID}"
RESULTS_DIR="${RUN_DIR}/allure-results"
REPORT_DIR="${RUN_DIR}/allure-report"

mkdir -p "$RESULTS_DIR"

echo "========================================"
echo "Starting test run: ${RUN_ID}"
echo "========================================"

pytest \
    -p no:cacheprovider \
    --base-url="${URL:-https://www.saucedemo.com/}" \
    --alluredir="$RESULTS_DIR" \
    "$@"

TEST_EXIT_CODE=$?

echo "========================================"
echo "Pytest exit code: ${TEST_EXIT_CODE}"
echo "========================================"

if [ -n "$(find "$RESULTS_DIR" -type f -print -quit)" ]; then

    echo "Generating Allure HTML report..."

    if allure generate "$RESULTS_DIR" \
        --clean \
        -o "$REPORT_DIR"; then

        echo "Allure report generated successfully."

        if [ -f "$REPORT_DIR/index.html" ]; then
            echo "Report index.html exists."
        else
            echo "ERROR: Allure report index.html is missing."
        fi

    else
        echo "ERROR: Allure report generation failed."
    fi

else
    echo "WARNING: No Allure results found."
fi

echo "========================================"
echo "RUN ID: ${RUN_ID}"
echo "RESULTS: ${RESULTS_DIR}"
echo "REPORT: ${REPORT_DIR}"
echo "========================================"

exit "$TEST_EXIT_CODE"
