import { useEffect, useState } from 'react';
import axios from 'axios';

export default function LeadDetailPanel({ leadId }: { leadId: string }) {
  const [lead, setLead] = useState<any>(null);
  const [qualifying, setQualifying] = useState(false);
  const [escalating, setEscalating] = useState(false);
  const [message, setMessage] = useState('');
  useEffect(() => {
    // Replace with real API call
    setLead({ leadId, name: 'Jane Smith', email: 'jane@example.com', status: 'New', qualificationScore: 0.82 });
  }, [leadId]);
  const qualify = async () => {
    setQualifying(true);
    setMessage('');
    // Dummy API call
    setTimeout(() => {
      setLead({ ...lead, status: 'Qualified', qualificationScore: 0.91 });
      setQualifying(false);
      setMessage('Lead qualified by agent.');
    }, 1000);
  };
  const escalate = async () => {
    setEscalating(true);
    setMessage('');
    setTimeout(() => {
      setLead({ ...lead, status: 'PendingHumanReview' });
      setEscalating(false);
      setMessage('Escalation requested.');
    }, 1000);
  };
  if (!lead) return <div>Loading...</div>;
  return (
    <div>
      <h2>Lead Detail</h2>
      <div>Name: {lead.name}</div>
      <div>Email: {lead.email}</div>
      <div>Status: {lead.status}</div>
      <div>Qualification Score: {lead.qualificationScore}</div>
      <button onClick={qualify} disabled={qualifying}>Qualify by Agent</button>
      <button onClick={escalate} disabled={escalating}>Request Escalation</button>
      {message && <div>{message}</div>}
    </div>
  );
}
