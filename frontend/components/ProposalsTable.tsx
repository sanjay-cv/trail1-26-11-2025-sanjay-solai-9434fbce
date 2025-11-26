import { useEffect, useState } from 'react';
import Link from 'next/link';

export default function ProposalsTable() {
  const [proposals, setProposals] = useState<any[]>([]);
  useEffect(() => {
    setProposals([
      { proposalId: 'p1001', opportunityId: 'opp500', createdAt: '2024-06-11', status: 'Draft', amount: 200000 },
    ]);
  }, []);
  return (
    <div>
      <h1>Proposals</h1>
      <table>
        <thead>
          <tr>
            <th>ID</th><th>Status</th><th>Amount</th><th>Opportunity</th><th>Created</th><th>Action</th>
          </tr>
        </thead>
        <tbody>
          {proposals.map(p => (
            <tr key={p.proposalId}>
              <td>{p.proposalId}</td>
              <td>{p.status}</td>
              <td>{p.amount}</td>
              <td>{p.opportunityId}</td>
              <td>{p.createdAt}</td>
              <td><Link href={`/proposals/${p.proposalId}`}>View</Link></td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
