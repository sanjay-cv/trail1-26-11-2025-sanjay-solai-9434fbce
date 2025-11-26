import React, { useEffect, useState } from 'react';
import { Box, Typography, Grid, Paper } from '@mui/material';
import axios from 'axios';

export default function Dashboard() {
  const [kpis, setKpis] = useState({
    qualifiedLeads: 0,
    proposalsInProgress: 0,
    conversionRate: 0,
    agenticActions: 0,
  });
  const [activity, setActivity] = useState<any[]>([]);

  useEffect(() => {
    // Fetch KPIs and activity (dummy for now)
    setKpis({ qualifiedLeads: 12, proposalsInProgress: 3, conversionRate: 0.21, agenticActions: 15 });
    setActivity([
      { id: 1, type: 'LeadQualified', actor: 'Agent', time: '2024-06-11T10:00:00Z' },
      { id: 2, type: 'ProposalApproved', actor: 'Manager', time: '2024-06-11T09:30:00Z' },
    ]);
  }, []);

  return (
    <Box p={3}>
      <Typography variant="h4" gutterBottom>Dashboard</Typography>
      <Grid container spacing={2}>
        <Grid item xs={6} md={3}>
          <Paper elevation={2} sx={{ p: 2 }}>
            <Typography variant="h6">Qualified Leads</Typography>
            <Typography variant="h4">{kpis.qualifiedLeads}</Typography>
          </Paper>
        </Grid>
        <Grid item xs={6} md={3}>
          <Paper elevation={2} sx={{ p: 2 }}>
            <Typography variant="h6">Proposals In Progress</Typography>
            <Typography variant="h4">{kpis.proposalsInProgress}</Typography>
          </Paper>
        </Grid>
        <Grid item xs={6} md={3}>
          <Paper elevation={2} sx={{ p: 2 }}>
            <Typography variant="h6">Conversion Rate</Typography>
            <Typography variant="h4">{(kpis.conversionRate * 100).toFixed(1)}%</Typography>
          </Paper>
        </Grid>
        <Grid item xs={6} md={3}>
          <Paper elevation={2} sx={{ p: 2 }}>
            <Typography variant="h6">Agentic Actions</Typography>
            <Typography variant="h4">{kpis.agenticActions}</Typography>
          </Paper>
        </Grid>
      </Grid>
      <Box mt={4}>
        <Typography variant="h6">Recent Activity</Typography>
        <ul>
          {activity.map((a) => (
            <li key={a.id}>{a.type} by {a.actor} at {new Date(a.time).toLocaleString()}</li>
          ))}
        </ul>
      </Box>
    </Box>
  );
}
