import database
from tools import ITools


def make_tools(tmp_path):
    """Build tools over a fresh database with the sample rows."""
    db_file = tmp_path / "test.db"
    database.create_tables(db_file)
    return ITools(db_file)


def customer(text):
    """Build a history that holds one customer message."""
    return [{"role": "user", "content": text}]


def test_department_from_sentence(tmp_path):
    tools = make_tools(tmp_path)

    reply = tools.run(
        "find_department",
        {"issue_type": "VPN Issues"},
        customer("The user is having VPN Issues."),
    )

    assert "Networking" in reply


def test_assignment_request_waits(tmp_path):
    tools = make_tools(tmp_path)

    reply = tools.run(
        "request_assignment",
        {
            "issue_type": "VPN Issues",
            "recommended_department": "Networking",
        },
        customer("Assign this VPN Issues Ticket."),
    )

    assert "not changed yet" in reply


def test_unknown_tool_refused(tmp_path):
    tools = make_tools(tmp_path)
    reply = tools.run("bad_tool", {}, customer("Help me."))
    assert "There is no tool named" in reply


def test_missing_issue_type_refused(tmp_path):
    tools = make_tools(tmp_path)
    reply = tools.run("find_department", {}, customer("Help me."))
    assert "issue type is missing" in reply


def test_made_up_issue_type_refused(tmp_path):
    tools = make_tools(tmp_path)
    reply = tools.run(
        "find_department",
        {"issue_type": "VPN Issues"},
        customer("My printer is broken. "),
    )
    assert "has not given that issue type" in reply
