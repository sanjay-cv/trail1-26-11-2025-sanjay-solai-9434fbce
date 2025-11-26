import { useEffect, useState } from 'react';
import Link from 'next/link';

export default function ROIModelsTable() {
  const [models, setModels] = useState<any[]>([]);
  useEffect(() => {
    setModels([
      { roiModelId: 'roi1', accountId: 'acme001', version: 'v1.0', modelBlob: 'https://models.salesiq.example.com/roi/v1', validated: true },
    ]);
  }, []);
  return (
    <div>
      <h1>ROI Models</h1>
      <table>
        <thead>
          <tr>
            <th>ID</th><th>Account</th><th>Version</th><th>Validated</th><th>Action</th>
          </tr>
        </thead>
        <tbody>
          {models.map(m => (
            <tr key={m.roiModelId}>
              <td>{m.roiModelId}</td>
              <td>{m.accountId}</td>
              <td>{m.version}</td>
              <td>{m.validated ? 'Yes' : 'No'}</td>
              <td><Link href={`/roi-models/${m.roiModelId}`}>View</Link></td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
