import os
import json
import pytest

REPORT_PATH = "/app/report.json"

@pytest.fixture(scope="module")
def report_data():
    assert os.path.exists(REPORT_PATH), f"Criterion 4: File {REPORT_PATH} was not created."
    try:
        with open(REPORT_PATH, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        pytest.fail("Criterion 5: The generated report is not valid JSON.")

def test_total_requests(report_data):
    """Verifies Criterion 1: Calculate the total number of requests."""
    assert "total_requests" in report_data, "Criterion 5: Missing 'total_requests' key."
    assert report_data["total_requests"] == 6, f"Expected 6 total requests, got {report_data['total_requests']}"

def test_unique_ips(report_data):
    """Verifies Criterion 2: Count the total number of unique client IP addresses."""
    assert "unique_ips" in report_data, "Criterion 5: Missing 'unique_ips' key."
    assert report_data["unique_ips"] == 3, f"Expected 3 unique IPs, got {report_data['unique_ips']}"

def test_top_path(report_data):
    """Verifies Criterion 3: Identify the most requested page path."""
    assert "top_path" in report_data, "Criterion 5: Missing 'top_path' key."
    assert report_data["top_path"] == "/index.html", f"Expected '/index.html' as top path, got {report_data['top_path']}"