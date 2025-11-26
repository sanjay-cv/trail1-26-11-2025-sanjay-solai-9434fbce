import { useEffect, useState } from 'react';

export default function ROIModelDetailPanel({ roiModelId }: { roiModelId: string }) {
  const [model, setModel] = useState<any>(null);
  useEffect(() => {
    setModel({ roiModelId, accountId: 'acme001', version: 'v1.0', modelBlob: 'https://models.salesiq.example.com/roi/v1', validated: true });
  }, [roiModelId]);
  if (!model) return <div>Loading...</div>;
  return (
    <div>
      <h2>ROI Model Detail</h2>
      <div>ID: {model.roiModelId}</div>
      <div>Account: {model.accountId}</div>
      <div>Version: {model.version}</div>
      <div>Validated: {model.validated ? 'Yes' : 'No'}</div>
      <a href={model.modelBlob} target="_blank" rel="noopener noreferrer">Download Model</a>
    </div>
  );
}
