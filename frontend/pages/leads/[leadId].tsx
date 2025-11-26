import { useRouter } from 'next/router';
import LeadDetailPanel from '../../components/LeadDetailPanel';

export default function LeadDetailPage() {
  const router = useRouter();
  const { leadId } = router.query;
  if (!leadId) return null;
  return <LeadDetailPanel leadId={leadId as string} />;
}
