import json

def generate_executive_snapshot(data):
    """
    Generates an executive snapshot for a client based on their recent data.

    Args:
        data (dict): A dictionary containing client data.

    Returns:
        str: A formatted executive snapshot in Markdown.
    """
    client_name = data.get("client_name", "Valued Client")
    recent_updates = data.get("recent_updates", [])
    key_metrics = data.get("key_metrics", {})
    next_steps = data.get("next_steps", [])

    # Personalized greeting
    greeting = f"Hi {client_name},"

    # Summarize the "Big Win"
    big_win = ""
    if recent_updates:
        # For simplicity, we'll consider the first update as the "Big Win".
        # In a real scenario, this might involve more complex logic to identify the most significant update.
        big_win = f"This week, we saw great progress with the completion of the '{recent_updates[0]}'."

    # Highlight one specific metric
    metric_highlight = ""
    if key_metrics:
        # Highlight the first key metric. This can be customized.
        metric_name, metric_value = next(iter(key_metrics.items()))
        metric_highlight = f"We've achieved **{metric_value}** in {metric_name.replace('_', ' ')}, which is a fantastic result."

    # Conclude with the "One Big Thing"
    one_big_thing = ""
    if next_steps:
        # The next step is the "One Big Thing".
        one_big_thing = f"Looking ahead, the focus for this coming week will be on **{next_steps[0]}**."

    # Combine the parts into the final snapshot
    snapshot = f"""
{greeting}

{big_win} {metric_highlight}

{one_big_thing}

Best regards,

Your Account Manager
"""
    return snapshot.strip()

if __name__ == "__main__":
    # Load client data from the JSON file
    with open('client_data.json', 'r') as f:
        client_data = json.load(f)

    # Generate and print the snapshot
    executive_snapshot = generate_executive_snapshot(client_data)
    print(executive_snapshot)
