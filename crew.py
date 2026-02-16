from crewai import Crew, Process
from agent import emailSender, campaignCreator, supervisorAgent
from tasks import sendEmails, createCampaign, supervisor


pre_crew = Crew(
    agents=[campaignCreator],
    tasks=[createCampaign],
    process=Process.sequential,
    verbose=True
)

# Run the campaign creation task first
campaign_output = pre_crew.kickoff(
    inputs={
        "clientName": "Nike",
        "occasion": "Memorial Day",
        "productName": "shoes",
        "value": "20%"
    }
)

# Step 2️⃣: Run supervisor agent to review the campaign content
supervisor_crew = Crew(
    agents=[supervisorAgent],
    tasks=[supervisor],
    process=Process.sequential,
    verbose=True
)

supervisor_output = supervisor_crew.kickoff(inputs={"content": str(campaign_output)})

# Step 3️⃣: Inject the supervisor-approved body into sendEmails
sendEmails.params = {"body": supervisor_output}

# Step 4️⃣: Run final crew to send emails
main_crew = Crew(
    agents=[emailSender],
    tasks=[sendEmails],
    process=Process.hierarchical,
    manager_agent=supervisorAgent,
    verbose=True
)



result = main_crew.kickoff()
print(result)
#*******************
# Forming the tech-focused crew with some enhanced configurations
# supervisor_output = supervisor.execute()

# sendEmails.params = {"body": supervisor_output}

# workflow = Crew(
#     agents=[campaignCreator, emailSender],
#     tasks=[supervisor, createCampaign, sendEmails],
#     process=Process.hierarchical,
#     manager_agent=supervisorAgent,
#     verbose=True
# )

# ## start the task execution process with enhanced feedback
# result = workflow.kickoff(inputs={"clientName": "Nike", "occasion" : "Memorial Day", "productName":"shoes" , "value":"20%"})
# print(result)

# result = workflow.kickoff()
# print(result)

# print("Sending emails after campaign...")
# send_bulk_emails("contacts.csv")

