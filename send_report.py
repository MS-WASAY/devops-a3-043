import json
import os
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
import requests


def build_report_from_junit(xml_path: str = "results.xml") -> dict:
    tree = ET.parse(xml_path)
    root = tree.getroot()
    testsuite = root if root.tag == "testsuite" else root.find("testsuite")

    tests = []
    passed = 0
    failed = 0

    for testcase in testsuite.findall("testcase"):
        name = testcase.attrib.get("name", "unknown_test")
        failure = testcase.find("failure")
        error = testcase.find("error")

        if failure is not None or error is not None:
            err_node = failure if failure is not None else error
            msg = err_node.attrib.get("message") or (err_node.text or "").strip()
            tests.append({
                "name": name,
                "result": "FAILED",
                "failure_message": msg,
            })
            failed += 1
        else:
            tests.append({
                "name": name,
                "result": "PASSED",
                "failure_message": None,
            })
            passed += 1

    total = passed + failed
    overall_status = "PASSED" if failed == 0 and total > 0 else "FAILED"

    return {
        "student_reg_no": "SP23-BCS-043",
        "job_name": os.getenv("JOB_NAME", "sp23-bcs-043-assignment-pipeline"),
        "build_number": os.getenv("BUILD_NUMBER", "local"),
        "node_name": os.getenv("NODE_NAME", "sp23-bcs-043-linux"),
        "repository": os.getenv("GIT_URL", "https://github.com/MS-WASAY/devops-a3-043"),
        "branch": os.getenv("GIT_BRANCH", "main"),
        "commit_sha": os.getenv("GIT_COMMIT", "local"),
        "execution_timestamp": datetime.now(timezone.utc).isoformat(),
        "overall_status": overall_status,
        "summary": {
            "total": total,
            "passed": passed,
            "failed": failed,
        },
        "tests": tests,
    }


def send_to_localhost(report: dict):
    webhook_url = os.getenv("LOCAL_RECEIVER_URL", "http://host.docker.internal:5001")
    target_endpoint = f"{webhook_url.rstrip('/')}/report"
    try:
        resp = requests.post(
            target_endpoint,
            json=report,
            timeout=15,
        )
        print(f"Sent report to {target_endpoint} -> Status: {resp.status_code}")
    except Exception as e:
        print(f"Failed to send report to {target_endpoint}: {e}")


if __name__ == "__main__":
    report_data = build_report_from_junit("results.xml")
    with open("test-report.json", "w", encoding="utf-8") as f:
        json.dump(report_data, f, indent=2)
    print("Generated test-report.json locally.")
    send_to_localhost(report_data)