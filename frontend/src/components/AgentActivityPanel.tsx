import React, { useEffect, useState } from 'react';
import { Box, Typography, Table, TableHead, TableRow, TableCell, TableBody, Chip } from '@mui/material';
import axios from 'axios';

export default function AgentActivityPanel() {
  const [agents, setAgents] = useState<any[]>([]);

  useEffect(() => {
    axios.get('/api/agents/activity').then(res => setAgents(res.data));
  }, []);

  return (
    <Box p={3}>
      <Typography variant="h5" gutterBottom>Agent Activity</Typography>
      <Table>
        <TableHead>
          <TableRow>
            <TableCell>Agent ID</TableCell>
            <TableCell>Type</TableCell>
            <TableCell>Status</TableCell>
          </TableRow>
        </TableHead>
        <TableBody>
          {agents.map((ag) => (
            <TableRow key={ag.agentId}>
              <TableCell>{ag.agentId}</TableCell>
              <TableCell>{ag.type}</TableCell>
              <TableCell><Chip label={ag.status} color={ag.status === 'completed' ? 'success' : 'default'} /></TableCell>
            </TableRow>
          ))}
        </TableBody>
      </Table>
    </Box>
  );
}
