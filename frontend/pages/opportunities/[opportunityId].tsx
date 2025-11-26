import { useRouter } from 'next/router';
import OpportunityDetailPanel from '../../components/OpportunityDetailPanel';

export default function OpportunityDetailPage() {
  const router = useRouter();
  const { opportunityId } = router.query;
  if (!opportunityId) return null;
  return <OpportunityDetailPanel opportunityId={opportunityId as string} />;
}
