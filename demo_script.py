"""
Demo script for presentation - Quick classification examples
"""
import sys
sys.path.append("D:/projects/mrc ai/src")

from classify_script import classify_ticket

# Demo tickets for presentation
demo_tickets = [
    "My laptop won't connect to WiFi",
    "Forgot my password",
    "Printer not printing",
    "Software keeps crashing",
    "Need access to SharePoint"
]

print("=" * 60)
print("IT HELPDESK TICKET CLASSIFIER - DEMO")
print("=" * 60)

for ticket in demo_tickets:
    result = classify_ticket(ticket)
    
    if "error" not in result:
        print(f"\nTicket: \"{ticket}\"")
        print(f"Predicted: {result['predicted_category']}")
        print(f"Confidence: {result['confidence']:.2%}")
    else:
        print(f"Error: {result['error']}")

print("\n" + "=" * 60)
print("DEMO COMPLETE")
print("=" * 60)