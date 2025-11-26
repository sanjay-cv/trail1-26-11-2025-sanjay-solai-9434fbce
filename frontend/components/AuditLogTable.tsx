import { useEffect, useState } from 'react';

export default function AuditLogTable() {
  const [logs, setLogs] = useState<any[]>([]);
  useEffect(() => {
    setLogs([
      { actor: 'u123', action: 'Lead qualified', timestamp: '2024-06-11T10:00Z', context: {} },
      { actor: 'ag1', action: 'Proposal generated', timestamp: '2024-06-11T09:00Z', context: {} },
    ]);
  }, []);
  return (
    <div>
      <h1>Audit Log</h1>
      <table>
        <thead>
          <tr>
            <th>Actor</th><th>Action</th><th>Timestamp</th><th>Context</th>
          </tr>
        </thead>
        <tbody>
          {logs.map((log, i) => (
            <tr key={i}>
              <td>{log.actor}</td>
              <td>{log.action}</td>
              <td>{log.timestamp}</td>
              <td>{JSON.stringify(log.context)}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
