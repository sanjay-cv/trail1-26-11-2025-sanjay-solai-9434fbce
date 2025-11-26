import { useEffect, useState } from 'react';
import Link from 'next/link';
import axios from 'axios';

export default function LeadsTable() {
  const [leads, setLeads] = useState<any[]>([]);
  useEffect(() => {
    // Replace with real API call
    setLeads([
      { leadId: 'lead123', name: 'Jane Smith', email: 'jane@example.com', status: 'New', qualificationScore: 0.82 },
      { leadId: 'lead124', name: 'John Doe', email: 'john@example.com', status: 'Qualified', qualificationScore: 0.91 },
    ]);
  }, []);
  return (
    <div>
      <h1>Leads</h1>
      <table>
        <thead>
          <tr>
            <th>Name</th><th>Email</th><th>Status</th><th>Score</th><th>Action</th>
          </tr>
        </thead>
        <tbody>
          {leads.map(lead => (
            <tr key={lead.leadId}>
              <td>{lead.name}</td>
              <td>{lead.email}</td>
              <td>{lead.status}</td>
              <td>{lead.qualificationScore}</td>
              <td><Link href={`/leads/${lead.leadId}`}>View</Link></td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
