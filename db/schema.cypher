CREATE CONSTRAINT IF NOT EXISTS FOR (a:Account) REQUIRE a.accountId IS UNIQUE;
CREATE CONSTRAINT IF NOT EXISTS FOR (l:Lead) REQUIRE l.leadId IS UNIQUE;
CREATE CONSTRAINT IF NOT EXISTS FOR (o:Opportunity) REQUIRE o.opportunityId IS UNIQUE;
CREATE CONSTRAINT IF NOT EXISTS FOR (p:Product) REQUIRE p.productId IS UNIQUE;
CREATE CONSTRAINT IF NOT EXISTS FOR (pr:Proposal) REQUIRE pr.proposalId IS UNIQUE;
CREATE CONSTRAINT IF NOT EXISTS FOR (u:User) REQUIRE u.userId IS UNIQUE;
CREATE CONSTRAINT IF NOT EXISTS FOR (ag:Agent) REQUIRE ag.agentId IS UNIQUE;
CREATE CONSTRAINT IF NOT EXISTS FOR (in:Interaction) REQUIRE in.interactionId IS UNIQUE;
CREATE CONSTRAINT IF NOT EXISTS FOR (rm:ROIModel) REQUIRE rm.roiModelId IS UNIQUE;
CREATE CONSTRAINT IF NOT EXISTS FOR (t:Tenant) REQUIRE t.tenantId IS UNIQUE;

MERGE (tenant_siq:Tenant {tenantId: 'siq'})
  ON CREATE SET tenant_siq.name = 'SalesIQ', tenant_siq.region = 'US';

MERGE (account_acme:Account {accountId: 'acme001'})
  ON CREATE SET account_acme.name = 'Acme Corp', account_acme.industry = 'Manufacturing', account_acme.region = 'NA';

MERGE (lead_jane:Lead {leadId: 'lead123'})
  ON CREATE SET lead_jane.name = 'Jane Smith', lead_jane.email = 'jane@example.com', lead_jane.status = 'New';

MERGE (oppty_opp500:Opportunity {opportunityId: 'opp500'})
  ON CREATE SET oppty_opp500.stage = 'Proposal', oppty_opp500.value = 200000.0, oppty_opp500.closeDate = date('2024-07-01');

MERGE (prod_skuxyz:Product {productId: 'sku-xyz'})
  ON CREATE SET prod_skuxyz.name = 'Sales Accelerator', prod_skuxyz.sku = 'sku-xyz', prod_skuxyz.price = 50000.0;

MERGE (proposal_p1001:Proposal {proposalId: 'p1001'})
  ON CREATE SET proposal_p1001.createdAt = date('2024-06-11'), proposal_p1001.status = 'Draft', proposal_p1001.amount = 200000.0;

MERGE (user_rep:User {userId: 'u123'})
  ON CREATE SET user_rep.name = 'Alice Rep', user_rep.role = 'Sales Representative', user_rep.email = 'alice@acme.com';

MERGE (ag_leadqual:Agent {agentId: 'ag1'})
  ON CREATE SET ag_leadqual.type = 'AI Lead Qualifier', ag_leadqual.name = 'Lead Qualifier Agent';

MERGE (interaction_int001:Interaction {interactionId: 'int001'})
  ON CREATE SET interaction_int001.type = 'Email', interaction_int001.timestamp = datetime('2024-06-10T15:10:00'), interaction_int001.channel = 'Email';

MERGE (roi_model_1:ROIModel {roiModelId: 'roi1'})
  ON CREATE SET roi_model_1.version = 'v1.0', roi_model_1.modelBlob = 'https://models.salesiq.example.com/roi/v1', roi_model_1.validated = true;

// Belongs to Tenant
MATCH (account_acme:Account {accountId:'acme001'}), (tenant_siq:Tenant {tenantId:'siq'})
MERGE (account_acme)-[:BELONGS_TO]->(tenant_siq);

MATCH (user_rep:User {userId:'u123'}), (tenant_siq:Tenant {tenantId:'siq'})
MERGE (user_rep)-[:BELONGS_TO]->(tenant_siq);

MATCH (ag_leadqual:Agent {agentId:'ag1'}), (tenant_siq:Tenant {tenantId:'siq'})
MERGE (ag_leadqual)-[:BELONGS_TO]->(tenant_siq);

// Lead/Application Relationships
MATCH (account_acme:Account {accountId:'acme001'}), (lead_jane:Lead {leadId:'lead123'})
MERGE (account_acme)-[:HAS_LEAD]->(lead_jane);

MATCH (account_acme:Account {accountId:'acme001'}), (oppty_opp500:Opportunity {opportunityId:'opp500'})
MERGE (account_acme)-[:OWNS_OPPORTUNITY]->(oppty_opp500);

MATCH (oppty_opp500:Opportunity {opportunityId:'opp500'}), (prod_skuxyz:Product {productId:'sku-xyz'})
MERGE (oppty_opp500)-[:HAS_PRODUCT {quantity: 4, unitPrice: 50000.0}]->(prod_skuxyz);

MATCH (ag_leadqual:Agent {agentId:'ag1'}), (proposal_p1001:Proposal {proposalId:'p1001'})
MERGE (ag_leadqual)-[:GENERATED]->(proposal_p1001);

MATCH (proposal_p1001:Proposal {proposalId:'p1001'}), (oppty_opp500:Opportunity {opportunityId:'opp500'})
MERGE (proposal_p1001)-[:FOR_OPPORTUNITY]->(oppty_opp500);

MATCH (oppty_opp500:Opportunity {opportunityId:'opp500'}), (user_rep:User {userId:'u123'})
MERGE (oppty_opp500)-[:OWNED_BY {role:'Sales Representative'}]->(user_rep);

MATCH (user_rep:User {userId:'u123'}), (interaction_int001:Interaction {interactionId:'int001'})
MERGE (user_rep)-[:PARTICIPATED_IN]->(interaction_int001);

MATCH (interaction_int001:Interaction {interactionId:'int001'}), (ag_leadqual:Agent {agentId:'ag1'})
MERGE (interaction_int001)-[:BY_AGENT]->(ag_leadqual);

MATCH (roi_model_1:ROIModel {roiModelId:'roi1'}), (account_acme:Account {accountId:'acme001'})
MERGE (roi_model_1)-[:FOR_ACCOUNT]->(account_acme);
