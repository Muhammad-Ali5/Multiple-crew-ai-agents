"""
Main Module - Command line interface
"""

from crew import run_crew
from dotenv import load_dotenv

load_dotenv()


def main():
    print("=" * 70)
    print("🤖 UNIFIED AI ASSISTANT - Multi-Domain Intelligence")
    print("=" * 70)
    print("\nCapabilities:")
    print("  📧 Email Assistant   - Analyze and reply to emails")
    print("  📰 News Research     - Latest technology trends and insights")
    print("  📈 Trading Analysis  - Stock market analysis and recommendations")
    print("=" * 70)
    print("\nTip: Type 'email', 'news', or 'stock' to set mode, or just ask freely!")

    while True:
        print("\n" + "-" * 70)
        print("Enter your request (or 'quit' to exit):")
        user_input = input("> ").strip()

        if user_input.lower() in ['quit', 'exit', 'q']:
            print("\n👋 Goodbye!")
            break

        if not user_input:
            print("⚠️  Please enter a valid request.")
            continue

        print("\n🔄 Processing your request...\n")

        try:
            response = run_crew(user_input)
            print("\n" + "=" * 70)
            print("📝 RESPONSE:")
            print("=" * 70)
            print(response)
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")
            print("💡 Check your API keys in the .env file")


if __name__ == "__main__":
    main()