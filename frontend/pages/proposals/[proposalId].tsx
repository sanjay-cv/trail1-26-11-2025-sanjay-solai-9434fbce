import React from 'react';
import ProposalDetailPanel from '../../src/components/ProposalDetailPanel';
import { useRouter } from 'next/router';

export default function ProposalDetailPage() {
  const router = useRouter();
  const { proposalId } = router.query;
  if (!proposalId) return null;
  return <ProposalDetailPanel proposalId={proposalId as string} />;
}
