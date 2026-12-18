from utils import format_topic, get_sample_topics
from api_client import fetch_post


def main():
    """Run the AI API sample application."""
    print("Welcome to the AI API VS Code Assignment")
    print()
    print("Topics in this project:")

    topics = get_sample_topics()
    for topic in topics:
        print(format_topic(topic))

    print()
    print("Making a sample API call...")
    print()

    response = fetch_post()
    print("API Response:")
    if "error" in response:
        print(f"Could not fetch data from API. {response['error']}")
    else:
        print(response)


if __name__ == "__main__":
    main()
