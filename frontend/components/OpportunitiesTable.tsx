import { useEffect, useState } from 'react';
import Link from 'next/link';

export default function OpportunitiesTable() {
  const [opps, setOpps] = useState<any[]>([]);
  useEffect(() => {
    setOpps([
      { opportunityId: 'opp500', accountId: 'acme001', stage: 'Proposal', value: 200000, closeDate: '2024-07-01', owner: 'u123' },
    ]);
  }, []);
  return (
    <div>
      <h1>Opportunities</h1>
      <table>
        <thead>
          <tr>
            <th>Account</th><th>Stage</th><th>Value</th><th>Close Date</th><th>Owner</th><th>Action</th>
          </tr>
        </thead>
        <tbody>
          {opps.map(o => (
            <tr key={o.opportunityId}>
              <td>{o.accountId}</td>
              <td>{o.stage}</td>
              <td>{o.value}</td>
              <td>{o.closeDate}</td>
              <td>{o.owner}</td>
              <td><Link href={`/opportunities/${o.opportunityId}`}>View</Link></td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
