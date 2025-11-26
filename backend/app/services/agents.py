def ai_lead_qualifier(lead_data, agent, threshold):
    # Dummy scoring logic
    score = 0.9 if lead_data.get("email") and "@" in lead_data["email"] else 0.5
    trace = [f"Checked email: {lead_data.get('email')}", f"Score: {score}"]
    return score, trace

def proposal_generator(opportunityId, products, templateId, agent):
    # Dummy proposal generation
    proposalId = f"p{opportunityId[-3:]}"
    amount = sum([p.get("quantity", 1) * p.get("unitPrice", 1000) for p in products])
    return {
        "proposalId": proposalId,
        "opportunityId": opportunityId,
        "createdAt": "2024-06-11",
        "status": "Draft",
        "amount": amount,
        "versionHistory": [],
        "generatedBy": agent
    }

def roi_calculation_agent(accountId, inputParams, agent):
    # Dummy ROI calculation
    roiModelId = f"roi{accountId[-2:]}"
    return {
        "roiModelId": roiModelId,
        "accountId": accountId,
        "version": "v1.0",
        "modelBlob": "https://models.salesiq.example.com/roi/v1",
        "validated": True
    }

def invoke_agent(agentType, input, context):
    # Dummy agent invocation
    output = f"Agent {agentType} processed input"
    trace = ["Step 1: Received input", "Step 2: Processed"]
    confidence = 0.95
    return output, trace, confidence

def get_agent_activity():
    # Dummy agent activity
    return [
        {"agentId": "ag1", "task": "Lead Qualification", "status": "completed", "confidence": 0.92},
        {"agentId": "ag2", "task": "Proposal Generation", "status": "running", "confidence": 0.88}
    ]
