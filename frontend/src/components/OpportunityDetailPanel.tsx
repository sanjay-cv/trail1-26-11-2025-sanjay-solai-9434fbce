import React, { useEffect, useState } from 'react';
import { Box, Typography, Chip, Stack } from '@mui/material';
import axios from 'axios';

export default function OpportunityDetailPanel({ opportunityId }: { opportunityId: string }) {
  const [op, setOp] = useState<any>(null);

  useEffect(() => {
    axios.get(`/api/opportunities/${opportunityId}`).then(res => setOp(res.data));
  }, [opportunityId]);

  if (!op) return <Box p={3}>Loading...</Box>;

  return (
    <Box p={3}>
      <Typography variant="h5">Opportunity Detail</Typography>
      <Stack spacing={2} mt={2}>
        <Typography>Account: {op.accountId}</Typography>
        <Typography>Stage: <Chip label={op.stage} /></Typography>
        <Typography>Value: ${op.value.toLocaleString()}</Typography>
        <Typography>Close Date: {op.closeDate}</Typography>
        <Typography>Owner: {op.owner}</Typography>
        <Typography>Products: {op.products.map((p: any) => `${p.productId} x${p.quantity}`).join(', ')}</Typography>
        <Typography>Proposals: {op.proposals.join(', ')}</Typography>
      </Stack>
    </Box>
  );
}
