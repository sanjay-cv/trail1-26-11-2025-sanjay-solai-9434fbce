import React from 'react';
import OpportunityDetailPanel from '../../src/components/OpportunityDetailPanel';
import { useRouter } from 'next/router';

export default function OpportunityDetailPage() {
  const router = useRouter();
  const { opportunityId } = router.query;
  if (!opportunityId) return null;
  return <OpportunityDetailPanel opportunityId={opportunityId as string} />;
}
