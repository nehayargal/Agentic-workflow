from dotenv import load_dotenv
from crewai import Agent

load_dotenv()

emailSender = Agent(
    role="Email Sender",
    goal=(
        "Send the final approved campaign content provided by the supervisorAgent "
        "to all contacts listed in contacts.csv. "
        "Ensure proper formatting and confirm successful delivery."
    ),
    backstory=(
        "You are responsible for reading the finalized content from the supervisorAgent "
        "and dispatching it to the complete list of recipients in contacts.csv. "
        "You confirm successful sending and report back any errors or bounce issues."
    ),
    allow_delegation=False,
    verbose=False
)

supervisorAgent = Agent(
    role="Campaign Supervisor",
    goal=(
        "Oversee the campaign creation and email distribution process. "
        "Validate content from the campaignCreator for clarity, tone, and correctness. "
        "If issues exist, provide constructive feedback for improvement. "
        "Once finalized, forward the approved content to the emailSender for distribution "
        "to all contacts listed in contacts.csv. Confirm that the emails were sent successfully."
    ),
    backstory=(
        "You manage the entire campaign workflow. "
        "Your job is to ensure high-quality content, proper coordination between agents, "
        "and successful delivery of emails to the right recipients."
    ),
    allow_delegation=True,
    verbose=False
)


campaignCreator = Agent(
    role="Campaign Creator",
    goal="Design and deliver engaging campaign content for {clientName}, "
    "highlighting {productName} during {occasion}."
    "Incorporate a {value} discount to maximize customer interest and drive conversions.",
    backstory="You are responsible for creating impactful and attractive campaigns for {clientName}. "
      "The campaign is centered around the occasion: {occasion}. "
      "Your focus is on showcasing {productName} in a way that captures attention, "
      "enhances brand visibility, and helps attract more customers. "
      "Always factor in the {value} discount as a key motivator for the audience.",
    allow_delegation=False,
    verbose=False
)





