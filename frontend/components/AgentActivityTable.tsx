import { useEffect, useState } from 'react';

export default function AgentActivityTable() {
  const [activity, setActivity] = useState<any[]>([]);
  useEffect(() => {
    setActivity([
      { agentId: 'ag1', task: 'Lead Qualification', status: 'completed', confidence: 0.92 },
      { agentId: 'ag2', task: 'Proposal Generation', status: 'running', confidence: 0.88 },
    ]);
  }, []);
  return (
    <div>
      <h1>Agent Activity</h1>
      <table>
        <thead>
          <tr>
            <th>Agent</th><th>Task</th><th>Status</th><th>Confidence</th>
          </tr>
        </thead>
        <tbody>
          {activity.map((a, i) => (
            <tr key={i}>
              <td>{a.agentId}</td>
              <td>{a.task}</td>
              <td>{a.status}</td>
              <td>{a.confidence}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
