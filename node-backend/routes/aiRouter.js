const express = require('express');
const axios = require('axios');
const router = express.Router();

// ✅ Agent 1 + 2: Claim Extractor + Legal Classifier
router.post('/analyze', async (req, res) => {
  const { complaintText } = req.body;

  try {
    const claimRes = await axios.post('http://localhost:6001/extract', { complaintText });
    const legalRes = await axios.post('http://localhost:6002/classify', { complaintText });

    res.json({
      claim_analysis: claimRes.data,
      legal_analysis: legalRes.data
    });
  } catch (err) {
    console.error("❌ Error calling AI services:", err.message);
    res.status(500).json({ error: "AI analysis failed" });
  }
});

// ✅ Agent 3: IO Report Evaluator
router.post('/evaluate-report', async (req, res) => {
  const { complaintText, ioReport } = req.body;

  try {
    const response = await axios.post('http://localhost:6003/evaluate', {
      complaintText,
      ioReport,
    });

    res.json(response.data);
  } catch (error) {
    console.error("❌ IO Evaluator error:", error.message);
    res.status(500).json({ error: "Evaluator service failed" });
  }
});

// ✅ Agent 4: Checklist Generator
router.post('/checklist', async (req, res) => {
  const { claims } = req.body;

  if (!Array.isArray(claims) || claims.length === 0) {
    return res.status(400).json({ error: "Invalid or missing claims array" });
  }

  try {
    const response = await axios.post('http://localhost:6004/checklist', { claims });
    res.json(response.data);
  } catch (error) {
    console.error("❌ Checklist Generator error:", error.message);
    res.status(500).json({ error: "Checklist generation failed" });
  }
});

// ✅ Agent 5: Petition Status Decider
router.post('/decide-status', async (req, res) => {
  const { complaintText, ioReport } = req.body;

  if (!complaintText || !ioReport) {
    return res.status(400).json({ error: "Complaint text and IO report are required" });
  }

  try {
    const response = await axios.post('http://localhost:6005/decide-status', {
      complaintText,
      ioReport,
    });

    res.json(response.data);
  } catch (error) {
    console.error("❌ Petition Status Decider error:", error.message);
    res.status(500).json({ error: "Petition status decision failed" });
  }
});

module.exports = router;

