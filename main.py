import sys
from agent import EmailAgent

def main():
    print("Initializing Email Agent...")
    agent = EmailAgent()
    print("Email Agent Ready! Type 'exit' or 'quit' to stop.")
    print("You can ask me to send emails or just chat.")
    
    while True:
        try:
            user_input = input("\nYou: ").strip()
            if user_input.lower() in ['exit', 'quit']:
                print("Goodbye!")
                break
            
            if not user_input:
                continue
                
            response = agent.chat(user_input)
            print(f"Agent: {response}")
            
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
