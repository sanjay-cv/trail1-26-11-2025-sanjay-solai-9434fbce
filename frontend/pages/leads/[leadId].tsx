import React from 'react';
import LeadDetailPanel from '../../src/components/LeadDetailPanel';
import { useRouter } from 'next/router';

export default function LeadDetailPage() {
  const router = useRouter();
  const { leadId } = router.query;
  if (!leadId) return null;
  return <LeadDetailPanel leadId={leadId as string} />;
}
