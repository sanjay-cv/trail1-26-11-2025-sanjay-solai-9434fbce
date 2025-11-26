import { useRouter } from 'next/router';
import ROIModelDetailPanel from '../../components/ROIModelDetailPanel';

export default function ROIModelDetailPage() {
  const router = useRouter();
  const { roiModelId } = router.query;
  if (!roiModelId) return null;
  return <ROIModelDetailPanel roiModelId={roiModelId as string} />;
}
