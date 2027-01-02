from pathlib import Path


def test_terraform_workflow_runs_when_python_version_changes():
    workflow = Path(__file__).parents[1] / ".github/workflows/terraform.yaml"
    lines = workflow.read_text().splitlines()

    assert lines.count('      - ".python-version"') == 2
