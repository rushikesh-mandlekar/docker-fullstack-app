const express = require('express');
const axios = require('axios');
const path = require('path');

const app = express();
const PORT = 3000;
const BACKEND_URL = process.env.BACKEND_URL || 'http://localhost:5000';

app.set('view engine', 'ejs');
app.set('views', path.join(__dirname, 'views'));
app.use(express.urlencoded({ extended: true }));
app.use(express.json());

// Render the form page
app.get('/', (req, res) => {
  res.render('index', { message: null, error: null });
});

// Handle form submission and forward to Flask backend
app.post('/submit', async (req, res) => {
  const { name, email, message } = req.body;
  try {
    const response = await axios.post(`${BACKEND_URL}/api/submit`, {
      name,
      email,
      message
    });
    res.render('index', {
      message: response.data.message || 'Data submitted successfully to Flask backend!',
      error: null
    });
  } catch (err) {
    console.error('Error connecting to backend:', err.message);
    res.render('index', {
      message: null,
      error: 'Failed to connect to Flask backend: ' + err.message
    });
  }
});

app.listen(PORT, '0.0.0.0', () => {
  console.log(`Express frontend running on http://0.0.0:${PORT}`);
});
