import { useEffect, useState } from 'react';
import axios from 'axios';

export default function Dashboard() {
  const [kpis, setKpis] = useState<any>({});
  const [activity, setActivity] = useState<any[]>([]);
  useEffect(() => {
    // Dummy fetch, replace with real API
    setKpis({
      qualifiedLeads: 12,
      proposalsInProgress: 5,
      conversionRate: '18%',
      agenticActions: 34,
    });
    setActivity([
      { actor: 'ag1', action: 'Lead qualified', timestamp: '2024-06-11T10:00Z' },
      { actor: 'u123', action: 'Proposal approved', timestamp: '2024-06-11T09:00Z' },
    ]);
  }, []);
  return (
    <div>
      <h1>Dashboard</h1>
      <div style={{ display: 'flex', gap: 24 }}>
        <div>KPI: Qualified Leads: {kpis.qualifiedLeads}</div>
        <div>KPI: Proposals in Progress: {kpis.proposalsInProgress}</div>
        <div>KPI: Conversion Rate: {kpis.conversionRate}</div>
        <div>KPI: Agentic Actions: {kpis.agenticActions}</div>
      </div>
      <h2>Recent Activity</h2>
      <ul>
        {activity.map((a, i) => (
          <li key={i}>{a.timestamp} - {a.actor}: {a.action}</li>
        ))}
      </ul>
    </div>
  );
}
