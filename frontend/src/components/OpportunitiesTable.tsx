import React, { useEffect, useState } from 'react';
import { Box, Typography, Table, TableHead, TableRow, TableCell, TableBody, Button, Chip } from '@mui/material';
import Link from 'next/link';
import axios from 'axios';

export default function OpportunitiesTable() {
  const [opps, setOpps] = useState<any[]>([]);

  useEffect(() => {
    axios.get('/api/opportunities').then(res => setOpps(res.data));
  }, []);

  return (
    <Box p={3}>
      <Typography variant="h5" gutterBottom>Opportunities</Typography>
      <Table>
        <TableHead>
          <TableRow>
            <TableCell>Account</TableCell>
            <TableCell>Stage</TableCell>
            <TableCell>Value</TableCell>
            <TableCell>Close Date</TableCell>
            <TableCell>Owner</TableCell>
            <TableCell>Actions</TableCell>
          </TableRow>
        </TableHead>
        <TableBody>
          {opps.map((op) => (
            <TableRow key={op.opportunityId}>
              <TableCell>{op.accountId}</TableCell>
              <TableCell><Chip label={op.stage} /></TableCell>
              <TableCell>${op.value.toLocaleString()}</TableCell>
              <TableCell>{op.closeDate}</TableCell>
              <TableCell>{op.owner}</TableCell>
              <TableCell>
                <Link href={`/opportunities/${op.opportunityId}`}><Button size="small">View</Button></Link>
              </TableCell>
            </TableRow>
          ))}
        </TableBody>
      </Table>
    </Box>
  );
}
