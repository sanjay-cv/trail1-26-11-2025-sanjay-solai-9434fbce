import { useEffect, useState } from 'react';

export default function OpportunityDetailPanel({ opportunityId }: { opportunityId: string }) {
  const [opp, setOpp] = useState<any>(null);
  useEffect(() => {
    setOpp({ opportunityId, accountId: 'acme001', stage: 'Proposal', value: 200000, closeDate: '2024-07-01', owner: 'u123', products: [{ productId: 'sku-xyz', quantity: 4, unitPrice: 50000 }], proposals: ['p1001'] });
  }, [opportunityId]);
  if (!opp) return <div>Loading...</div>;
  return (
    <div>
      <h2>Opportunity Detail</h2>
      <div>Account: {opp.accountId}</div>
      <div>Stage: {opp.stage}</div>
      <div>Value: {opp.value}</div>
      <div>Close Date: {opp.closeDate}</div>
      <div>Owner: {opp.owner}</div>
      <div>Products:
        <ul>
          {opp.products.map((p: any) => (
            <li key={p.productId}>{p.productId} x {p.quantity} @ {p.unitPrice}</li>
          ))}
        </ul>
      </div>
      <div>Proposals: {opp.proposals.join(', ')}</div>
    </div>
  );
}
