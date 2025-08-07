const express = require('express');
const router = express.Router();
const Complaint = require('../models/Complaint');

// POST a complaint
router.post('/', async (req, res) => {
  const { complaintText } = req.body;

  // MOCK AI response
  const predictedCategory = "Theft";
  const predictedUrgency = "High";

  const complaint = new Complaint({
    complaintText,
    predictedCategory,
    predictedUrgency
  });

  try {
    const saved = await complaint.save();
    res.json(saved);
  } catch (err) {
    res.status(500).json({ error: err.message });
  }
});

// GET all complaints
router.get('/', async (req, res) => {
  try {
    const complaints = await Complaint.find().sort({ timestamp: -1 });
    res.json(complaints);
  } catch (err) {
    res.status(500).json({ error: err.message });
  }
});

module.exports = router;

