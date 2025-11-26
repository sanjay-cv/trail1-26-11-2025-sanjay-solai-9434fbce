import React, { useEffect, useState } from 'react';
import { Box, Typography, Table, TableHead, TableRow, TableCell, TableBody, Button, Chip } from '@mui/material';
import Link from 'next/link';
import axios from 'axios';

export default function ProposalsTable() {
  const [proposals, setProposals] = useState<any[]>([]);

  useEffect(() => {
    // For demo, fetch a few proposals
    axios.get('/api/proposals/p1001').then(res => setProposals([res.data]));
  }, []);

  return (
    <Box p={3}>
      <Typography variant="h5" gutterBottom>Proposals</Typography>
      <Table>
        <TableHead>
          <TableRow>
            <TableCell>Proposal ID</TableCell>
            <TableCell>Status</TableCell>
            <TableCell>Amount</TableCell>
            <TableCell>Opportunity</TableCell>
            <TableCell>Created</TableCell>
            <TableCell>Actions</TableCell>
          </TableRow>
        </TableHead>
        <TableBody>
          {proposals.map((pr) => (
            <TableRow key={pr.proposalId}>
              <TableCell>
                <Link href={`/proposals/${pr.proposalId}`}>{pr.proposalId}</Link>
              </TableCell>
              <TableCell><Chip label={pr.status} /></TableCell>
              <TableCell>${pr.amount.toLocaleString()}</TableCell>
              <TableCell>{pr.opportunityId}</TableCell>
              <TableCell>{pr.createdAt}</TableCell>
              <TableCell>
                <Link href={`/proposals/${pr.proposalId}`}><Button size="small">View</Button></Link>
              </TableCell>
            </TableRow>
          ))}
        </TableBody>
      </Table>
    </Box>
  );
}
