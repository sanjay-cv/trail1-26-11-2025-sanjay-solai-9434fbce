import React, { useEffect, useState } from 'react';
import { Box, Typography, Button, Chip, Stack } from '@mui/material';
import axios from 'axios';

export default function LeadDetailPanel({ leadId }: { leadId: string }) {
  const [lead, setLead] = useState<any>(null);
  const [qualifying, setQualifying] = useState(false);
  const [escalating, setEscalating] = useState(false);
  const [qualifyResult, setQualifyResult] = useState<any>(null);
  const [escalateResult, setEscalateResult] = useState<any>(null);

  useEffect(() => {
    axios.get(`/api/leads?leadId=${leadId}`).then(res => {
      const found = res.data.find((l: any) => l.leadId === leadId);
      setLead(found);
    });
  }, [leadId]);

  const handleQualify = async () => {
    setQualifying(true);
    const res = await axios.post(`/api/leads/${leadId}/qualify`, { agentId: 'ag1', confidenceThreshold: 0.8 });
    setQualifyResult(res.data);
    setQualifying(false);
  };

  const handleEscalate = async () => {
    setEscalating(true);
    const res = await axios.post(`/api/leads/${leadId}/escalate`, { reason: 'Manual review requested' });
    setEscalateResult(res.data);
    setEscalating(false);
  };

  if (!lead) return <Box p={3}>Loading...</Box>;

  return (
    <Box p={3}>
      <Typography variant="h5">Lead Detail</Typography>
      <Stack spacing={2} mt={2}>
        <Typography>Name: {lead.name}</Typography>
        <Typography>Email: {lead.email}</Typography>
        <Typography>Status: <Chip label={lead.status} color={lead.status === 'Qualified' ? 'success' : 'default'} /></Typography>
        <Typography>Qualification Score: {lead.qualificationScore ? (lead.qualificationScore * 100).toFixed(1) + '%' : '-'}</Typography>
        <Button variant="contained" onClick={handleQualify} disabled={qualifying}>Qualify by Agent</Button>
        <Button variant="outlined" color="warning" onClick={handleEscalate} disabled={escalating}>Request Escalation</Button>
        {qualifyResult && (
          <Typography color="success.main">Qualified! Score: {(qualifyResult.score * 100).toFixed(1)}%</Typography>
        )}
        {escalateResult && (
          <Typography color="warning.main">Escalation Requested: {escalateResult.status}</Typography>
        )}
      </Stack>
    </Box>
  );
}
