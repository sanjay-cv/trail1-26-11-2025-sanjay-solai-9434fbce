import React, { useEffect, useState } from 'react';
import { Box, Typography, Table, TableHead, TableRow, TableCell, TableBody, Button } from '@mui/material';
import axios from 'axios';

export default function ROIModelsTable() {
  const [models, setModels] = useState<any[]>([]);

  useEffect(() => {
    // For demo, fetch a sample ROI model
    axios.get('/api/roi-models/roi1').then(res => setModels([res.data]));
  }, []);

  return (
    <Box p={3}>
      <Typography variant="h5" gutterBottom>ROI Models</Typography>
      <Table>
        <TableHead>
          <TableRow>
            <TableCell>ROI Model ID</TableCell>
            <TableCell>Account</TableCell>
            <TableCell>Status</TableCell>
            <TableCell>Output</TableCell>
            <TableCell>Actions</TableCell>
          </TableRow>
        </TableHead>
        <TableBody>
          {models.map((m) => (
            <TableRow key={m.roiModelId}>
              <TableCell>{m.roiModelId}</TableCell>
              <TableCell>{m.accountId}</TableCell>
              <TableCell>{m.status}</TableCell>
              <TableCell><a href={m.outputUrl}>Download</a></TableCell>
              <TableCell><Button size="small">Validate</Button></TableCell>
            </TableRow>
          ))}
        </TableBody>
      </Table>
    </Box>
  );
}
