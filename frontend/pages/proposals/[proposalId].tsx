import { useRouter } from 'next/router';
import ProposalDetailPanel from '../../components/ProposalDetailPanel';

export default function ProposalDetailPage() {
  const router = useRouter();
  const { proposalId } = router.query;
  if (!proposalId) return null;
  return <ProposalDetailPanel proposalId={proposalId as string} />;
}
