import React, { useEffect, useState } from 'react';
import { Box, Typography, Table, TableHead, TableRow, TableCell, TableBody, Button, Chip } from '@mui/material';
import Link from 'next/link';
import axios from 'axios';

export default function LeadsTable() {
  const [leads, setLeads] = useState<any[]>([]);

  useEffect(() => {
    axios.get('/api/leads').then(res => setLeads(res.data));
  }, []);

  return (
    <Box p={3}>
      <Typography variant="h5" gutterBottom>Leads</Typography>
      <Table>
        <TableHead>
          <TableRow>
            <TableCell>Name</TableCell>
            <TableCell>Email</TableCell>
            <TableCell>Status</TableCell>
            <TableCell>Qualification Score</TableCell>
            <TableCell>Actions</TableCell>
          </TableRow>
        </TableHead>
        <TableBody>
          {leads.map((lead) => (
            <TableRow key={lead.leadId}>
              <TableCell>
                <Link href={`/leads/${lead.leadId}`}>{lead.name}</Link>
              </TableCell>
              <TableCell>{lead.email}</TableCell>
              <TableCell>
                <Chip label={lead.status} color={lead.status === 'Qualified' ? 'success' : 'default'} />
              </TableCell>
              <TableCell>{lead.qualificationScore ? (lead.qualificationScore * 100).toFixed(1) + '%' : '-'}</TableCell>
              <TableCell>
                <Link href={`/leads/${lead.leadId}`}><Button size="small">View</Button></Link>
              </TableCell>
            </TableRow>
          ))}
        </TableBody>
      </Table>
    </Box>
  );
}
