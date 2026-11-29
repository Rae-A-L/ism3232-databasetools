# keyword_model.py
# Author: Rae Anthony Lewis


class KeywordModel:
    """A stand-in model that decides with keyword rules. It needs no AI."""

    def decide(self, instructions, history, tools):
        """Return a reply or a tool request, based on the last message."""
        last = history[-1]
        if last["role"] == "tool":
            return {"text": last["content"]}
        text = last["content"].lower()
        if "vpn" in text or "printer" in text or "network" in text:
            return {
                "tool": "find_department",
                "arguments": {"issue_type": "VPN Issues"},
            }

        if (
            "keyboard" in text
            or "mouse" in text
            or "troubleshoot" in text
            or "monitor" in text
        ):
            return {
                "tool": "find_department",
                "arguments": {"issue_type": last["content"]},
            }

        if "assign" in text:
            return {
                "tool": "request_assignment",
                "arguments": {
                    "issue_type": last["content"],
                    "recommended_department": "Networking",
                },
            }

        if "request" in text:
            return {
                "tool": "check_request",
                "arguments": {
                    "number": "1",
                },
            }

        if "hello" in text or "hi" in text:
            return {"text": "Hello! How can I help you with yout IT ticket today?"}
        return {
            "text": "I'm not sure how to help with that. I can find departments, troubleshooting guides, assign tickets, or check request status."
        }
