# main_multiagent_runner.py

from Agent1_feedback import detect_sentiment, generate_reply
from Agent2_sentiment import visualize_sentiments
import csv
from datetime import date, datetime
import os

CSV_FILE = 'dataset/Reviews.csv'

# ------------------------------
# Function to append feedback to CSV
# ------------------------------
def append_to_csv(review_text, sentiment):
    # Create folder if it doesn't exist
    os.makedirs(os.path.dirname(CSV_FILE), exist_ok=True)
    
    # Check if file exists
    file_exists = os.path.isfile(CSV_FILE)
    
    with open(CSV_FILE, 'a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        # Write header if file is new
        if not file_exists:
            writer.writerow(['Review', 'Sentiment', 'Date'])
        writer.writerow([review_text, sentiment, date.today()])

# ------------------------------
# Function to validate date input
# ------------------------------
def get_date_input(prompt_text):
    while True:
        user_input = input(prompt_text).strip()
        # Replace dots or slashes with dashes
        user_input = user_input.replace('.', '-').replace('/', '-')
        try:
            parsed_date = datetime.strptime(user_input, "%Y-%m-%d").date()
            return parsed_date
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD (dots or slashes will be auto-corrected).")

# ------------------------------
# Main loop
# ------------------------------
def main():
    while True:
        print("\n=== SteamNoodles Feedback Agent ===")
        print("1. Add new customer feedback (Agent 1)")
        print("2. Visualize sentiment trends (Agent 2)")
        print("3. Exit")
        choice = input("Select an option (1-3): ").strip()

        if choice == '1':
            feedback = input("\nEnter customer feedback: ").strip()
            if feedback.lower() == 'exit':
                print("Exiting feedback input...")
                continue
            sentiment = detect_sentiment(feedback)
            reply = generate_reply(feedback, sentiment)
            print(f"\nSentiment: {sentiment}")
            print(f"Reply: {reply}")
            append_to_csv(feedback, sentiment)
            print("Feedback saved successfully!")

        elif choice == '2':
            start_date = get_date_input("\nEnter start date (YYYY-MM-DD): ")
            end_date = get_date_input("Enter end date (YYYY-MM-DD): ")
            visualize_sentiments(start_date, end_date)

        elif choice == '3':
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")

# ------------------------------
# Entry point
# ------------------------------
if __name__ == '__main__':
    main()
