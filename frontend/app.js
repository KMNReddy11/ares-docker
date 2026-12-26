const express = require('express');
const app = express();

app.set('view engine', 'ejs');

const url = process.env.BACKEND_URL || 'http://127.0.0.1:8000/api';

app.get('/', async function (req, res) {
    try {
        // Fetch data from Flask backend
        const response = await fetch(url);

        if (!response.ok) {
            throw new Error(`Flask API error: ${response.status}`);
        }

        const data = await response.json();

        console.log('API Data:', data);

        // Render EJS template
        res.render('index', data);

    } catch (err) {
        console.error('Error:', err.message);
        res.status(500).send('Internal Server Error: ' + err.message);
    }
});

app.listen(3000, function () {
    console.log('Frontend server listening on port 3000!');
});