from llm_service import LLMService
from email_service import EmailService

class EmailAgent:
    def __init__(self):
        self.llm = LLMService()
        self.email_service = EmailService()

    def chat(self, user_input):
        response = self.llm.get_response(user_input)
        
        if response.get("type") == "email_intent":
            to = response.get("to")
            subject = response.get("subject")
            body = response.get("body")
            
            print(f"\n[Agent] I detected an email request.")
            print(f"To: {to}")
            print(f"Subject: {subject}")
            print(f"Body: {body}")
            
            confirm = input("\nDo you want to send this email? (y/n): ").strip().lower()
            if confirm == 'y':
                success = self.email_service.send_email(to, subject, body)
                if success:
                    return "Email sent successfully!"
                else:
                    return "Failed to send email. Check your credentials."
            else:
                return "Email sending cancelled."
        
        elif response.get("type") == "chat":
            return response.get("content")
        
        elif response.get("type") == "error":
            return f"Error: {response.get('content')}"
        
        else:
            return "I'm not sure how to handle that response."
